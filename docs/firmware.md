
# POIDE Deck — Firmware Documentation

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Hardware-ESP32-C38B68?style=for-the-badge&logo=espressif&logoColor=white">
  <img src="https://img.shields.io/badge/Language-C++-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">

  <p><strong>Cardboard Edition — Embedded firmware reference</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="hardware.md">Hardware</a> |
    <a href="serial-protocol.md">Serial Protocol</a> |
    <a href="../core/README.md">Core Documentation</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/engineer.png"
     width="180" alt="POIDE hardware engineer">

The POIDE Deck firmware is responsible for detecting
physical input events, managing navigation pages,
controlling binary LED indicators and transmitting
structured text messages over USB serial.

The firmware was originally developed as a hardware
and navigation debugger for the experimental
Cardboard Edition prototype.

With the completion of POIDE Deck Core, the same
firmware now serves as the embedded input layer
of a functional desktop automation system.

The firmware remains independent of desktop
action assignments.

It does not execute keyboard shortcuts, launch
applications, open websites or interpret JSON
configuration files.

These responsibilities belong to POIDE Deck Core
on the host computer.

<br clear="all">

| Property | Value |
| :--- | :--- |
| Firmware version | v0.4 |
| Hardware edition | Cardboard Edition |
| Microcontroller platform | ESP32 |
| Programming language | C++ |
| Development framework | Arduino |
| Communication | USB Serial |
| Validated desktop Core | v0.1.0 |
| Project status | Experimental, under active development |

Source code:

[`firmware/poide_deck/poide_deck.ino`](../firmware/poide_deck/poide_deck.ino)

The firmware version and desktop Core version
are maintained independently.

No firmware changes were required during
Phase 03 — POIDE Deck Core.

---

## 2. Firmware Responsibilities

The firmware implements:

- Mechanical switch input detection.
- Independent software debouncing.
- Active LOW switch handling.
- Circular navigation across 15 pages.
- Four-bit binary LED indication.
- Generation of 90 unique action identifiers.
- Startup LED diagnostics.
- Human-readable serial event transmission.

The firmware does not implement:

- Desktop automation.
- USB HID keyboard emulation.
- Local action assignments.
- Persistent configuration storage.
- Host command reception.
- Device authentication.
- Protocol negotiation.

### Hardware and software separation

```mermaid
flowchart TD
    subgraph Device["ESP32 Firmware v0.4"]
        A[Mechanical Switches] --> B[Input Scanning]
        B --> C[Independent Debouncing]
        C --> D{Switch Function}

        D -->|Action| E[Calculate Action ID]
        D -->|Navigation| F[Update Active Page]

        F --> G[Update Binary LEDs]
        F --> H[Navigation and Page Events]
        E --> I[Action Event]
    end

    H --> J[USB Serial]
    I --> J

    J --> K[POIDE Deck Core]
    L[Local JSON Configuration] --> K

    K --> M[Desktop Automation]
```

The firmware communicates physical input positions.

Core determines the software behavior associated
with those positions.

This separation allows users to modify action
assignments without recompiling or reflashing
the ESP32.

---

## 3. Firmware Configuration

### 3.1. General parameters

| Parameter | Value |
| :--- | :--- |
| Number of switches | 8 |
| Action switches | 6 |
| Navigation switches | 2 |
| Binary LED indicators | 4 |
| Navigation pages | 1–15 |
| Action identifiers | 1–90 |
| Debounce interval | 30 ms |
| Serial baud rate | 115200 |
| Initial page | 1 |
| Individual LED test duration | 500 ms |
| Combined LED test duration | 1000 ms |

The firmware configuration is defined directly
in the C++ source code.

It is not loaded from an external configuration
file.

### 3.2. Mechanical switch GPIO assignments

The switch array is defined as:

```cpp
const uint8_t NUM_BUTTONS = 8;

const uint8_t buttonPins[NUM_BUTTONS] = {
  25, 26, 27, 32, 33, 14, 18, 19
};
```

| Switch | Array index | GPIO | Function |
| :--- | ---: | ---: | :--- |
| SW1 | 0 | 25 | Action slot 1 |
| SW2 | 1 | 26 | Action slot 2 |
| SW3 | 2 | 27 | Action slot 3 |
| SW4 | 3 | 32 | Action slot 4 |
| SW5 | 4 | 33 | Action slot 5 |
| SW6 | 5 | 14 | Action slot 6 |
| SW7 | 6 | 18 | Previous page |
| SW8 | 7 | 19 | Next page |

All switch inputs are configured using:

```cpp
pinMode(buttonPins[i], INPUT_PULLUP);
```

The switches are connected between their assigned
GPIO and GND.

| Physical state | Electrical reading |
| :--- | :--- |
| Released | HIGH |
| Pressed | LOW |

The inputs therefore use active LOW logic.

### 3.3. Binary LED GPIO assignments

The LED array is defined in ascending
binary-weight order:

```cpp
const uint8_t ledPins[4] = {
  4, 22, 23, 13
};
```

| LED weight | Array index | GPIO |
| ---: | ---: | ---: |
| 1 | 0 | 4 |
| 2 | 1 | 22 |
| 4 | 2 | 23 |
| 8 | 3 | 13 |

The LED outputs use active HIGH logic.

Each LED must be connected through its own
current-limiting resistor.

For complete wiring instructions and electrical
precautions, see the
[Hardware Documentation](hardware.md).

---

## 4. Internal State

The firmware maintains a small set of variables
representing the current input and navigation state.

```cpp
bool lastReading[NUM_BUTTONS];
bool buttonState[NUM_BUTTONS];

unsigned long lastDebounce[NUM_BUTTONS];

const unsigned long DEBOUNCE_MS = 30;

uint8_t page = 1;
```

| Variable | Responsibility |
| :--- | :--- |
| `lastReading[]` | Most recent raw reading of each switch |
| `buttonState[]` | Accepted debounced state of each switch |
| `lastDebounce[]` | Timestamp of the most recent observed raw transition |
| `DEBOUNCE_MS` | Required debounce interval |
| `page` | Currently active navigation page |

Each physical switch has its own raw reading,
accepted state and debounce timestamp.

A transition on one switch does not reset
another switch's debounce timer.

### State persistence

All runtime state is maintained in memory.

The active page is initialized to 1 when
the firmware starts.

Navigation state is not written to flash
or restored after a reset.

The JSON configuration used by Core is stored
on the host computer, not on the ESP32.

---

## 5. Initialization

The `setup()` function initializes the firmware
and its hardware interfaces.

### Initialization sequence

1. Start serial communication at 115200 baud.
2. Configure the eight switches using INPUT_PULLUP.
3. Sample their initial electrical states.
4. Initialize their debounce timestamps.
5. Configure the four LED output pins.
6. Set all LED outputs LOW.
7. Print the firmware version banner.
8. Execute the startup LED test.
9. Print the current navigation page.
10. Emit the system readiness message.
11. Enter the normal input scanning loop.

### Initialization flow

```mermaid
flowchart TD
    A[ESP32 Startup] --> B[Initialize Serial]
    B --> C[Configure Switch Inputs]
    C --> D[Sample Initial Switch States]
    D --> E[Configure LED Outputs]
    E --> F[Print Firmware Banner]
    F --> G[Run LED Diagnostics]
    G --> H[Restore Page 1 Indication]
    H --> I[Print Current Page]
    I --> J[Emit SYSTEM READY]
    J --> K[Normal Input Scanning]
```

### Startup switch behavior

The initial raw and accepted switch states
are sampled before the LED test begins.

A switch that is already held when its initial
state is sampled does not automatically generate
a press event merely because initialization
has completed.

Input scanning does not run during the
startup LED test.

Switch transitions occurring entirely during
this interval may therefore go undetected.

---

## 6. Startup LED Diagnostics

The `testLEDs()` function provides a visual
diagnostic of the four LED outputs.

It begins by transmitting:

```text
[TEST] Probando LEDs
```

Each LED is then tested individually:

```cpp
for (int i = 0; i < 4; i++) {
  Serial.printf(
    "[LED] Valor %d | GPIO %d\n",
    1 << i, ledPins[i]
  );

  digitalWrite(ledPins[i], HIGH);
  delay(500);
  digitalWrite(ledPins[i], LOW);
}
```

After the individual tests, all four LEDs
are illuminated:

```cpp
for (int i = 0; i < 4; i++) {
  digitalWrite(ledPins[i], HIGH);
}

delay(1000);

updateLEDs();
```

### Startup timing

| Stage | Explicit delay |
| :--- | ---: |
| LED weight 1 | 500 ms |
| LED weight 2 | 500 ms |
| LED weight 4 | 500 ms |
| LED weight 8 | 500 ms |
| All LEDs | 1000 ms |
| **Total** | **3000 ms** |

The explicit delays total three seconds.

Actual startup duration also includes
hardware initialization, serial output
and instruction execution overhead.

The LED test is blocking.

Normal input scanning begins only after
the complete setup procedure finishes.

### Expected startup messages

```text
=== POIDE DECK v0.4 ===
[TEST] Probando LEDs
[LED] Valor 1 | GPIO 4
[LED] Valor 2 | GPIO 22
[LED] Valor 4 | GPIO 23
[LED] Valor 8 | GPIO 13
[PAGE] 01/15 | BIN: 0001
[SYSTEM] READY
```

A leading blank line precedes the firmware banner.

The Spanish diagnostic strings are intentional
and match the current source code.

These messages indicate that the firmware
executed its initialization procedure.

They do not constitute automatic electrical
verification of the LEDs or wiring.

The user must visually confirm that each
LED behaves correctly.

---

## 7. Main Execution Loop

The main execution loop continuously scans
the eight mechanical switches.

The firmware does not introduce an explicit
delay between scanning iterations.

At the beginning of each iteration, the current
time is sampled:

```cpp
unsigned long now = millis();
```

The switches are then processed in array order.

```cpp
for (int i = 0; i < NUM_BUTTONS; i++) {
  bool reading = digitalRead(buttonPins[i]);

  if (reading != lastReading[i]) {
    lastDebounce[i] = now;
  }

  if (now - lastDebounce[i] >= DEBOUNCE_MS) {

    if (reading != buttonState[i]) {
      buttonState[i] = reading;

      if (reading == LOW) {
        handlePress(i);
      }
    }
  }

  lastReading[i] = reading;
}
```

### Processing stages

For each switch, the firmware:

1. Reads its current electrical state.
2. Compares the reading with the previous raw sample.
3. Updates the debounce timestamp if a transition
   is detected.
4. Checks whether the debounce interval has elapsed.
5. Compares the raw reading with the accepted state.
6. Updates the accepted state when necessary.
7. Dispatches an accepted LOW transition.
8. Stores the current reading for the next iteration.

Serial output and other firmware operations may
introduce processing delays.

The absence of an explicit loop delay does not
establish a guaranteed scanning frequency
or input response time.

---

## 8. Independent Software Debouncing

Mechanical switches may generate multiple rapid
electrical transitions during a single press
or release.

Without debouncing, these transitions could
produce unintended action events.

POIDE Deck uses independent time-based
debouncing for every switch.

The debounce interval is defined as:

```cpp
const unsigned long DEBOUNCE_MS = 30;
```

A newly observed state is accepted only
after the elapsed interval reaches at least
30 milliseconds without another observed
raw transition.

### Debounce logic

```mermaid
flowchart TD
    A[Read Switch] --> B{Raw reading changed?}

    B -->|Yes| C[Update debounce timestamp]
    B -->|No| D{Debounce interval elapsed?}

    C --> D

    D -->|No| H[Store raw reading]
    D -->|Yes| E{Different from accepted state?}

    E -->|No| H
    E -->|Yes| F[Update accepted state]

    F --> G{Accepted state LOW?}

    G -->|Yes| I[Call handlePress]
    G -->|No| H

    I --> H
    H --> J[Continue scanning]
```

### Example behavior

| Situation | Firmware behavior |
| :--- | :--- |
| Brief electrical transition | May be rejected by the debounce logic |
| Accepted HIGH-to-LOW transition | Dispatch a press event |
| Switch remains LOW | No automatic repeated press events |
| Accepted LOW-to-HIGH transition | Update state without transmitting a release event |
| Another accepted press | Dispatch a new press event |

The debounce interval does not represent a
formal end-to-end action latency measurement.

It defines the required observed stability
interval before accepting a state transition.

### Timer rollover

The elapsed-time comparison uses unsigned
subtraction:

```cpp
now - lastDebounce[i]
```

This approach supports normal `millis()` rollover
handling for the short debounce interval.

### Simultaneous switch presses

Switches are processed sequentially according
to their position in the input array.

There is no dedicated simultaneous-input
or chord recognition mechanism.

If action and navigation switches are accepted
during the same scanning iteration, the action
switches are processed before the navigation
switches because of their array order.

Keyboard combinations executed by Core are
software actions associated with individual
action identifiers, not physical firmware chords.

---

## 9. Press Handling

The `handlePress(int index)` function determines
whether an accepted press represents navigation
or an action event.

The function receives a zero-based array index.

| Index | Behavior |
| :--- | :--- |
| 0–5 | Generate an action event |
| 6 | Select the previous page |
| 7 | Select the next page |

### Press handling flow

```mermaid
flowchart TD
    A[handlePress index] --> B{Index equals 6?}

    B -->|Yes| C[Select previous page]
    B -->|No| D{Index equals 7?}

    D -->|Yes| E[Select next page]
    D -->|No| F[Calculate action identifier]

    C --> G[Emit NAV PREV]
    E --> H[Emit NAV NEXT]

    G --> I[Update LED outputs]
    H --> I

    I --> J[Print PAGE message]
    F --> K[Print ACTION message]
```

The function does not contain desktop
automation logic.

Action presses generate identifiers for
the host software.

Navigation presses update the firmware's
active page and LED indication.

---

## 10. Circular Navigation

POIDE Deck supports 15 navigation pages.

The active page is initialized using:

```cpp
uint8_t page = 1;
```

### Previous page

SW7 corresponds to array index 6.

```cpp
if (index == 6) {
  page = page == 1 ? 15 : page - 1;

  Serial.println("[NAV] PREV");

  updateLEDs();
  printPage();
}
```

When page 1 is active, selecting the previous
page wraps to page 15.

### Next page

SW8 corresponds to array index 7.

```cpp
else if (index == 7) {
  page = page == 15 ? 1 : page + 1;

  Serial.println("[NAV] NEXT");

  updateLEDs();
  printPage();
}
```

When page 15 is active, selecting the next
page wraps to page 1.

### Navigation examples

| Current page | Input | New page |
| ---: | :--- | ---: |
| 1 | SW7 — PREV | 15 |
| 2 | SW7 — PREV | 1 |
| 8 | SW7 — PREV | 7 |
| 1 | SW8 — NEXT | 2 |
| 14 | SW8 — NEXT | 15 |
| 15 | SW8 — NEXT | 1 |

Navigation events do not generate action
identifiers.

The navigation switches remain dedicated
to page management.

---

## 11. Action Identifier Generation

Each page contains six action positions.

The firmware calculates an action identifier
using:

```cpp
int actionId = (page - 1) * 6 + index + 1;
```

Because the switch array uses zero-based
indices, `index + 1` produces the physical
action-switch number.

The general formula is:

```text
Action ID = (Page - 1) * 6 + Switch
```

The available capacity is:

**15 pages × 6 action switches = 90 action identifiers.**

### Complete identifier mapping

| Page | SW1 | SW2 | SW3 | SW4 | SW5 | SW6 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 01 | 02 | 03 | 04 | 05 | 06 |
| 2 | 07 | 08 | 09 | 10 | 11 | 12 |
| 3 | 13 | 14 | 15 | 16 | 17 | 18 |
| 4 | 19 | 20 | 21 | 22 | 23 | 24 |
| 5 | 25 | 26 | 27 | 28 | 29 | 30 |
| 6 | 31 | 32 | 33 | 34 | 35 | 36 |
| 7 | 37 | 38 | 39 | 40 | 41 | 42 |
| 8 | 43 | 44 | 45 | 46 | 47 | 48 |
| 9 | 49 | 50 | 51 | 52 | 53 | 54 |
| 10 | 55 | 56 | 57 | 58 | 59 | 60 |
| 11 | 61 | 62 | 63 | 64 | 65 | 66 |
| 12 | 67 | 68 | 69 | 70 | 71 | 72 |
| 13 | 73 | 74 | 75 | 76 | 77 | 78 |
| 14 | 79 | 80 | 81 | 82 | 83 | 84 |
| 15 | 85 | 86 | 87 | 88 | 89 | 90 |

### Serial transmission

Action events are transmitted using:

```cpp
Serial.printf(
  "[ACTION] ID: %02d | PAGE: %d | SW: %d\n",
  actionId, page, index + 1
);
```

Example:

```text
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

This identifier is independent of the
configured desktop action.

Pressing SW6 on page 15 always generates
identifier 90 under the current firmware
mapping.

Core determines what identifier 90 actually
does on the host computer.

---

## 12. Binary LED Representation

POIDE Deck uses four LEDs to represent
the active page without requiring a display.

Each LED corresponds to a binary weight.

The `updateLEDs()` function extracts
the appropriate bit from the active page:

```cpp
void updateLEDs() {
  for (int i = 0; i < 4; i++) {
    digitalWrite(ledPins[i], (page >> i) & 1);
  }
}
```

The expression:

```cpp
(page >> i) & 1
```

Performs two operations:

1. Shift the selected bit into the least
   significant position.
2. Isolate that bit using a bitwise AND with 1.

The resulting value determines whether the
corresponding LED is HIGH or LOW.

### Binary page mapping

| Page | LED 8 | LED 4 | LED 2 | LED 1 | Binary |
| ---: | :---: | :---: | :---: | :---: | :---: |
| 1 | ⚫ | ⚫ | ⚫ | 🔴 | `0001` |
| 2 | ⚫ | ⚫ | 🔴 | ⚫ | `0010` |
| 3 | ⚫ | ⚫ | 🔴 | 🔴 | `0011` |
| 4 | ⚫ | 🔴 | ⚫ | ⚫ | `0100` |
| 5 | ⚫ | 🔴 | ⚫ | 🔴 | `0101` |
| 6 | ⚫ | 🔴 | 🔴 | ⚫ | `0110` |
| 7 | ⚫ | 🔴 | 🔴 | 🔴 | `0111` |
| 8 | 🔴 | ⚫ | ⚫ | ⚫ | `1000` |
| 9 | 🔴 | ⚫ | ⚫ | 🔴 | `1001` |
| 10 | 🔴 | ⚫ | 🔴 | ⚫ | `1010` |
| 11 | 🔴 | ⚫ | 🔴 | 🔴 | `1011` |
| 12 | 🔴 | 🔴 | ⚫ | ⚫ | `1100` |
| 13 | 🔴 | 🔴 | ⚫ | 🔴 | `1101` |
| 14 | 🔴 | 🔴 | 🔴 | ⚫ | `1110` |
| 15 | 🔴 | 🔴 | 🔴 | 🔴 | `1111` |

Legend:

- 🔴 LED illuminated.
- ⚫ LED not illuminated.

Page zero is not used.

The all-off state `0000` is not a valid
navigation page, although it may occur
temporarily during initialization or testing.

### Serial binary representation

The `printPage()` function prints the
current page and its four-bit representation.

```cpp
void printPage() {
  Serial.printf("[PAGE] %02d/15 | BIN: ", page);

  for (int i = 3; i >= 0; i--) {
    Serial.print((page >> i) & 1);
  }

  Serial.println();
}
```

The physical LED array is ordered from
weight 1 to weight 8.

The serial binary representation is printed
from weight 8 to weight 1.

For example, page 13 produces:

```text
[PAGE] 13/15 | BIN: 1101
```

This corresponds to illuminated LEDs with
weights 8, 4 and 1.

---

## 13. Serial Communication

The firmware initializes serial communication
using:

```cpp
Serial.begin(115200);
```

### Communication settings

| Parameter | Value |
| :--- | :--- |
| Transport | USB Serial |
| Baud rate | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Message format | Human-readable text |
| Direction | ESP32 to host |

The firmware transmits messages using
`Serial.print()`, `Serial.println()`
and `Serial.printf()`.

Messages are terminated by LF, with CRLF
also possible depending on the serial
output function.

### Message categories

| Category | Purpose |
| :--- | :--- |
| Firmware banner | Report firmware version |
| TEST | Indicate startup diagnostic activity |
| LED | Report the LED currently being tested |
| PAGE | Report the current navigation page |
| SYSTEM | Report firmware readiness |
| NAV | Report navigation direction |
| ACTION | Report an action-switch press |

### Example sequence

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
[ACTION] ID: 90 | PAGE: 15 | SW: 6
[NAV] NEXT
[PAGE] 01/15 | BIN: 0001
```

Action identifiers and page numbers in PAGE
messages are formatted with a minimum width
of two decimal digits.

Page numbers and switch numbers in ACTION
messages are not zero-padded.

Navigation messages are followed by a
corresponding page message.

Action events do not modify the active page.

The firmware does not read incoming
serial commands.

For detailed communication formats and
host-side validation rules, see the
[Serial Protocol Documentation](serial-protocol.md).

---

## 14. Function Reference

| Function | Responsibility |
| :--- | :--- |
| `setup()` | Configure hardware and initialize the firmware |
| `loop()` | Continuously scan and debounce the eight inputs |
| `handlePress(int index)` | Navigate between pages or emit an action event |
| `updateLEDs()` | Write the current page bits to LED outputs |
| `printPage()` | Transmit the current page and binary value |
| `testLEDs()` | Execute the startup LED diagnostic |

### Function relationships

```mermaid
flowchart TD
    A[setup] --> B[testLEDs]
    B --> C[updateLEDs]
    A --> D[printPage]

    E[loop] --> F[handlePress]
    F -->|Navigation| C
    F -->|Navigation| D
    F -->|Action| G[Serial Output]
```

The current implementation is contained
in a single Arduino sketch.

No additional third-party Arduino libraries
are required by the supplied firmware.

---

## 15. Integration with POIDE Deck Core

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

POIDE Deck Core v0.1.0 provides the desktop
implementation of the firmware's serial
communication contract.

The completion of Phase 03 introduced
desktop automation without requiring
changes to the firmware v0.4 implementation.

<br clear="all">

### Responsibility comparison

| Responsibility | Firmware | Core |
| :--- | :---: | :---: |
| Physical switch detection | Yes | No |
| Mechanical debouncing | Yes | No |
| Navigation page management | Yes | No |
| Binary LED indication | Yes | No |
| Action identifier generation | Yes | No |
| Serial event transmission | Yes | No |
| Serial event reception | No | Yes |
| Structured event parsing | No | Yes |
| Event validation | No | Yes |
| Action assignment | No | Yes |
| Keyboard automation | No | Yes |
| Application launching | No | Yes |
| Browser launching | No | Yes |
| Persistent JSON configuration | No | Yes |

### Complete action flow

```mermaid
sequenceDiagram
    participant U as User
    participant F as ESP32 Firmware
    participant S as SerialManager
    participant P as EventParser
    participant C as PoideCore
    participant A as ActionEngine
    participant O as Host OS

    U->>F: Press SW1
    F->>F: Accept debounced press
    F->>F: Calculate action identifier
    F->>S: ACTION event
    S->>P: Complete decoded message
    P->>C: Validated ActionEvent
    C->>A: Execute configured binding
    A->>O: Perform desktop action
    O-->>A: API-level result where available
    A-->>C: ActionResult
```

This example represents the logical flow of
a configured operating system action.

Not every action communicates with the
operating system in the same way.

The firmware does not receive an
acknowledgment of action execution.

It does not know whether an action
was assigned, executed successfully
or rejected by Core.

### Configuration independence

For example, the following firmware event:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

Can represent a keyboard shortcut:

```json
{
    "action_id": 1,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "c"]
    }
}
```

Or an application launcher:

```json
{
    "action_id": 1,
    "action_type": "application.launch",
    "parameters": {
        "path": "notepad.exe"
    }
}
```

Both examples represent individual bindings
within a Core JSON configuration.

Changing between these assignments does not
require altering the firmware.

The ESP32 continues transmitting the same
action identifier.

For more information, see:

[POIDE Deck Core Documentation](../core/README.md).

---

## 16. Firmware Build and Upload

### Requirements

- Compatible ESP32 development board.
- Arduino IDE.
- Espressif ESP32 board support package.
- Appropriate USB serial drivers.
- USB data cable.

The exact development board variant and
tested Arduino-ESP32 package version have
not yet been formally documented.

Verify GPIO availability and board-specific
requirements before reproducing the hardware.

### Build procedure

1. Install Arduino IDE.
2. Install the ESP32 board support package.
3. Open the firmware sketch:

   ```text
   firmware/poide_deck/poide_deck.ino
   ```

4. Connect the ESP32 using a USB data cable.
5. Select the appropriate board.
6. Select the corresponding serial port.
7. Compile the sketch.
8. Upload the firmware.
9. Open Serial Monitor at 115200 baud.
10. Reset the device if necessary to observe
    the complete startup sequence.

If the board requires manual bootloader
entry, follow its manufacturer instructions.

For detailed installation instructions, see
the [Getting Started Guide](getting-started.md).

### Firmware update requirements

Reflashing the firmware may be necessary
when changing:

- GPIO assignments.
- Physical switch configuration.
- Debounce behavior.
- Navigation logic.
- Binary LED behavior.
- Serial message formats.

Reflashing is not required when changing
desktop action assignments through Core's
JSON configuration files.

---

## 17. Testing with POIDE Deck Core

After verifying the firmware independently,
the device can be connected to Core.

Close Arduino IDE Serial Monitor before
starting the desktop application.

From the repository root:

```powershell
cd core
```

Activate the previously configured
Python environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the diagnostic demonstration:

```powershell
python main.py --demo
```

If necessary, specify the serial port:

```powershell
python main.py --demo --port COM5
```

Replace COM5 with the actual device port.

### Verify the first action identifier

Press SW1 on page 1.

Core should receive a message corresponding
to:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

Example Core output:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

### Verify the last action identifier

Navigate backward from page 1 using SW7.

Page 15 should become active.

All four LEDs should illuminate.

Press SW6.

Example Core output:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=90, page=15, switch=6)
[INFO] [DEBUG ACTION] POIDE Deck is alive!
[INFO] [EXECUTION] ID: 90 | SUCCESS | debug.log
```

This verifies the communication path
between the physical device and Core.

Press Ctrl+C in the terminal to stop
the application.

---

## 18. Verification Checklist

The following tests are intended for users
and developers reproducing the firmware.

They are proposed verification procedures,
not pre-completed test results.

### Startup verification

- [ ] Firmware compiles successfully.
- [ ] Firmware uploads successfully.
- [ ] The firmware banner is transmitted.
- [ ] Each LED illuminates individually.
- [ ] All four LEDs illuminate together.
- [ ] Page 1 is restored after the test.
- [ ] The PAGE message contains `0001`.
- [ ] The SYSTEM READY message appears.

### Action switch verification

| Test | Expected result |
| :--- | :--- |
| SW1 on page 1 | Action ID 01 |
| SW6 on page 1 | Action ID 06 |
| SW1 on page 2 | Action ID 07 |
| SW1 on page 15 | Action ID 85 |
| SW6 on page 15 | Action ID 90 |
| Hold an action switch | No automatic repetition |
| Release an action switch | No serial release event |
| Release and press again | New event after accepted release |

### Navigation verification

| Test | Expected result |
| :--- | :--- |
| SW7 on page 1 | Navigate to page 15 |
| SW8 on page 15 | Navigate to page 1 |
| Navigate forward | Emit NAV NEXT and PAGE |
| Navigate backward | Emit NAV PREV and PAGE |
| Navigate through all pages | LED states match binary page values |
| Press an action switch | Active page remains unchanged |

### Combined behavior

- [ ] Switches maintain independent debounce states.
- [ ] Consecutive presses generate their expected events.
- [ ] Navigation does not emit action identifiers.
- [ ] Action identifiers remain consistent with
      the current page and switch.
- [ ] All 90 action identifier combinations can be verified.

### Desktop integration

- [ ] Core establishes serial communication.
- [ ] Valid action events are interpreted correctly.
- [ ] Navigation and diagnostic events are recognized.
- [ ] Configured action identifiers execute their bindings.
- [ ] Unassigned action identifiers do not execute actions.
- [ ] Changing a JSON binding changes desktop behavior
      without reflashing the firmware.

---

## 19. Development Validation

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE testing and debugging">

The Cardboard Edition firmware was validated
during the original hardware development
and subsequently reused throughout
Phase 03 — POIDE Deck Core.

The desktop implementation was tested
against the existing firmware protocol.

<br clear="all">

### Physical acceptance during Phase 03

| Milestone | Acceptance checks passed |
| :--- | ---: |
| Serial device communication | 9/9 |
| Event parsing and validation | 11/11 |
| Action execution engine | 13/13 |
| Built-in keyboard shortcuts | 19/19 |
| Application and browser launchers | 20/20 |
| Persistent JSON configuration | 25/25 |

These figures represent separate milestone
acceptance sessions reported by the project
maintainer.

Some scenarios were repeated during
multiple milestones.

They should not be interpreted as unique,
non-overlapping firmware test cases.

### Automated desktop validation

The final Core regression recorded:

```text
680 passed in 1.49s
```

The dedicated EventParser tests include
all 90 valid action identifier combinations
and all 15 valid page representations.

These tests verify the desktop interpretation
of the firmware protocol.

They do not constitute automated tests of
the embedded C++ firmware itself.

### Validation scope

| Area | Status |
| :--- | :--- |
| Firmware and hardware functional testing | Performed |
| Physical integration with Core | Performed |
| Automated Core testing | Implemented |
| Dedicated automated firmware test suite | Not implemented |
| Formal firmware code coverage | Not measured |
| Formal timing and latency benchmarking | Not performed |
| Commercial hardware certification | Not performed |

The reported results do not represent
independent certification.

---

## 20. Troubleshooting

### Hardware and input detection

| Symptom | Suggested check |
| :--- | :--- |
| Switch does not respond | GPIO assignment, continuity and GND connection |
| Switch remains active | Check for shorts and incorrect switch contacts |
| Repeated or missing events | Inspect mechanical contacts and wiring |
| LED does not illuminate | Check polarity, resistor and GPIO assignment |
| Incorrect binary indication | Verify LED weights and physical connections |
| Unexpected initial page | Reset the ESP32 and observe startup |

Disconnect USB power before changing
hardware connections.

### Firmware and serial communication

| Symptom | Suggested check |
| :--- | :--- |
| Firmware does not compile | Verify Arduino-ESP32 installation and board selection |
| Firmware upload fails | Check the serial port and board boot requirements |
| No serial messages | Verify USB cable, drivers and serial port |
| Unreadable output | Set the serial monitor to 115200 baud |
| Startup banner is missing | Reset the ESP32 if necessary |
| Device does not respond immediately after reset | Allow the startup LED test to finish |
| Core cannot open the serial port | Close Arduino Serial Monitor |

### Desktop integration

If valid firmware messages appear in
Arduino Serial Monitor but desktop
automation does not work, the problem
may be located in the desktop layer.

Check:

- Core installation.
- Serial port selection.
- Event validation.
- Active JSON configuration.
- Action identifier assignments.
- Action parameters.
- Host operating system conditions.

A functional firmware event does not
guarantee that a desktop action has
been configured for that identifier.

Use the diagnostic demonstration to
verify communication independently of
personal action assignments:

```powershell
python main.py --demo
```

---

## 21. Security and Reliability Considerations

The firmware transmits physical input events
rather than arbitrary operating system commands.

The host resolves these events using
explicitly registered action implementations
and user-defined configuration bindings.

This separation reduces the need to
implement desktop behavior directly
inside the microcontroller.

However, the serial protocol does not
authenticate its sender.

A different serial device capable of producing
valid action messages could trigger configured
desktop actions.

The firmware does not implement:

- Device authentication.
- Cryptographic message integrity.
- Event authorization.
- Replay protection.
- Message acknowledgments.
- Communication handshakes.

Only trusted devices should be connected
to POIDE Deck Core.

Users should review their desktop action
assignments before enabling automation.

Electrical precautions remain necessary
when reproducing or modifying the
Cardboard Edition hardware.

---

## 22. Current Limitations

Firmware v0.4 remains an experimental
embedded implementation.

### Input processing limitations

- Startup LED testing blocks input scanning.
- Switch transitions occurring entirely during
  initialization may not be detected.
- No long-press recognition.
- No automatic press repetition.
- No physical chord recognition.
- No dedicated release events.
- Simultaneous transitions are processed sequentially.
- No formal scanning frequency or latency guarantees.

### Navigation and storage limitations

- Page state is not persisted across resets.
- The initial page is always 1.
- The number of pages is fixed at 15.
- The number of action switches is fixed at six.
- GPIO assignments are compiled into the firmware.
- Hardware behavior cannot be configured
  dynamically through Core.

### Communication limitations

- No incoming host commands.
- No message acknowledgments or retransmission.
- No checksums or sequence numbers.
- No periodic heartbeat.
- No device authentication.
- No protocol version negotiation.
- Diagnostics and action events share the same stream.
- No firmware-level knowledge of desktop
  action execution results.

### Development limitations

- The firmware is contained in a single Arduino sketch.
- No dedicated automated embedded test suite.
- No formal firmware code coverage measurement.
- No formal stress or performance benchmarks.
- Exact tested board-package version is not recorded.

These limitations do not prevent the current
firmware from operating with Core v0.1.0
within the validated project scope.

---

## 23. Firmware Evolution

Possible future firmware improvements include:

- Non-blocking startup diagnostics.
- Configurable input processing behavior.
- Additional hardware configurations.
- Expanded device identification.
- Protocol versioning.
- Improved communication reliability.
- Automated embedded firmware testing.
- Formal input latency measurement.
- Further separation of diagnostic and
  machine-readable messages.

These are potential improvements, not
implemented features or additional
commitments in the official roadmap.

Future firmware changes should preserve
the separation between physical input
detection and desktop automation.

Changes affecting the serial protocol
must be coordinated with the desktop
event parser and corresponding tests.

### Compatibility policy

When modifying the firmware:

1. Identify the affected hardware behavior.
2. Determine whether the serial contract changes.
3. Evaluate compatibility with existing Core versions.
4. Update relevant documentation.
5. Validate the firmware independently.
6. Perform desktop integration testing.
7. Record physical acceptance results.
8. Update version information when appropriate.

New desktop action implementations do
not necessarily require a firmware update.

---

## 24. AI-Assisted Development

Artificial intelligence tools were used
during the original firmware development
to assist with implementation, experimentation,
hardware diagnostics and documentation.

The project maintainer defined the device
concept, assembled the physical prototype,
integrated the firmware and performed
hardware validation.

The firmware began as an experimental
hardware and navigation debugging sketch.

Its continued use within POIDE Deck Core
was supported by subsequent integration
testing performed during Phase 03.

For more information about AI assistance
and the project's transparency policies,
see the [AI Usage Declaration](../AI-USAGE.md).

---

## 25. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [Getting Started](getting-started.md) | Hardware and software installation |
| [Hardware Documentation](hardware.md) | Components, wiring and GPIO assignments |
| [Serial Protocol](serial-protocol.md) | Firmware and desktop communication contract |
| [POIDE Deck Core](../core/README.md) | Desktop automation engine |
| [Changelog](../CHANGELOG.md) | Project development history |
| [AI Usage Declaration](../AI-USAGE.md) | AI-assisted development transparency |
| [Project Licensing](../LICENSING.md) | Licensing conditions |

The firmware source code is provided under
the project's [MIT License](../LICENSE),
subject to the corresponding licensing
conditions and available contributor rights.

---

## About POIDE

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="220"
       alt="POIDE">

  <p>
    POIDE is an independent technology initiative
    based in Colombia, focused on software development,
    technological products, research and knowledge sharing.
  </p>

  <p>
    Our work is built around three complementary pillars:
    services, products and knowledge.
  </p>

  <p>
    We believe technology should not only solve real
    problems, but also create opportunities to learn,
    experiment, document and share knowledge.
  </p>

  <p>
    POIDE Deck is part of our open-source research
    and experimentation efforts, exploring hardware
    recycling, software engineering and programmable
    automation.
  </p>

  <p>
    <strong>Building technology. Sharing knowledge.</strong>
  </p>

  <sub>Designed and developed in Colombia.</sub>

</div>
