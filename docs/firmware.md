# POIDE Deck — Firmware Documentation

**Version:** v0.4 · Cardboard Edition  
**Platform:** ESP32 · Arduino / C++  
**Status:** Experimental hardware and navigation debugger

[Back to README](../README.md) | [Hardware](hardware.md) | [Serial protocol](serial-protocol.md)

## 1. Overview

The firmware detects mechanical switch presses, manages navigation pages, updates binary LED indicators and emits text events over USB serial. It does not execute desktop actions or implement USB HID keyboard functionality. Desktop automation belongs to the planned POIDE Deck Core.

Source: [`firmware/poide_deck/poide_deck.ino`](../firmware/poide_deck/poide_deck.ino).

## 2. Configuration

| Parameter | Value |
| --- | --- |
| Number of switches | 8 |
| Action switches | 6 |
| Navigation switches | 2 |
| Pages | 1–15 |
| Action identifiers | 1–90 |
| Debounce interval | 30 ms |
| Serial baud rate | 115200 |
| Initial page | 1 |

| Switch | GPIO | Function |
| --- | --- | --- |
| SW1 | 25 | Action 1 |
| SW2 | 26 | Action 2 |
| SW3 | 27 | Action 3 |
| SW4 | 32 | Action 4 |
| SW5 | 33 | Action 5 |
| SW6 | 14 | Action 6 |
| SW7 | 18 | Previous page |
| SW8 | 19 | Next page |

| LED weight | GPIO |
| --- | --- |
| 1 | 4 |
| 2 | 22 |
| 4 | 23 |
| 8 | 13 |

Switches use `INPUT_PULLUP`: HIGH is released and LOW is pressed. LEDs are active HIGH. See the hardware documentation for wiring.

## 3. Internal state

- `lastReading[]`: most recent raw input sample for each switch.
- `buttonState[]`: accepted, debounced state of each switch.
- `lastDebounce[]`: timestamp of the most recent raw transition for each switch.
- `page`: active navigation page, initialized to 1.
- `DEBOUNCE_MS`: required stable interval, set to 30 ms.

Each switch has independent state, so one switch does not reset another switch's debounce timer.

## 4. Initialization

`setup()` starts serial communication, configures the inputs and samples their initial states, configures LED outputs and sets them LOW, prints the version banner, runs `testLEDs()`, prints the current page and emits `[SYSTEM] READY`.

`testLEDs()` turns each LED on for 500 ms in ascending binary-weight order, turns all LEDs on for 1000 ms and restores the current page indication. These explicit delays total 3 seconds, excluding serial and execution overhead. Input scanning does not run during this startup test.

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

The Spanish diagnostic strings above are preserved exactly as implemented.

## 5. Main execution loop and debouncing

Mechanical contacts may produce several rapid transitions during a single press. The firmware accepts a new state only after the raw reading remains stable for at least 30 ms.

```mermaid
flowchart TD
    A[Sample millis and read switch] --> B{Raw reading changed?}
    B -->|Yes| C[Reset switch debounce timestamp]
    B -->|No| D{Stable for at least 30 ms?}
    C --> D
    D -->|No| H[Save raw reading]
    D -->|Yes| E{Different from accepted state?}
    E -->|No| H
    E -->|Yes| F[Update accepted state]
    F --> G{State LOW?}
    G -->|Yes| I[Call handlePress]
    G -->|No| H
    I --> H
    H --> J[Continue scanning switches]
```

The central condition is:

```cpp
if (now - lastDebounce[i] >= DEBOUNCE_MS) {
    if (reading != buttonState[i]) {
        buttonState[i] = reading;
        if (reading == LOW) {
            handlePress(i);
        }
    }
}
```

A held switch does not automatically repeat. A release must be accepted before another press can generate an event. A switch already held when its initial state is sampled does not automatically generate a startup press event. Unsigned elapsed-time subtraction supports normal `millis()` rollover handling. The scanning loop has no explicit delay, although serial output may introduce latency.

## 6. Navigation and action identification

`handlePress(index)` receives a zero-based switch index. Index 6 selects the previous page; index 7 selects the next page. Navigation wraps from 1 to 15 and from 15 to 1. The remaining indices generate action events.

```cpp
int actionId = (page - 1) * 6 + index + 1;
```

| Page | Switch | Action ID |
| --- | --- | --- |
| 1 | SW1 | 1 |
| 1 | SW6 | 6 |
| 2 | SW1 | 7 |
| 15 | SW6 | 90 |

The mapping is unique for every page and action-switch combination. Navigation switches do not generate action identifiers. Switches are scanned in array order; simultaneous accepted transitions are processed sequentially, not as a chord.

## 7. Binary LED representation

`updateLEDs()` extracts each bit of the current page:

```cpp
digitalWrite(ledPins[i], (page >> i) & 1);
```

The right shift moves the selected bit into the least significant position. The bitwise AND with 1 isolates that bit. The LED array is ordered from weight 1 to weight 8, while `printPage()` prints the bits from weight 8 to weight 1.

For example, page 13 is `1101`: LEDs with weights 8, 4 and 1 are on, and weight 2 is off. Page zero is not used.

## 8. Serial events

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
[ACTION] ID: 90 | PAGE: 15 | SW: 6
[NAV] NEXT
[PAGE] 01/15 | BIN: 0001
```

Action IDs and page numbers in `[PAGE]` messages are formatted with a minimum width of two digits. The page and switch fields in `[ACTION]` messages are not zero-padded. Navigation emits a direction message followed by a page message. Action events do not change the page. The firmware does not read incoming serial commands. See [Serial protocol](serial-protocol.md) for the communication contract.

## 9. Function reference

| Function | Responsibility |
| --- | --- |
| `setup()` | Configure hardware and initialize serial output |
| `loop()` | Scan and debounce all eight inputs |
| `handlePress(int index)` | Navigate or emit an action event |
| `updateLEDs()` | Write the current page bits to LED outputs |
| `printPage()` | Print the current page and binary representation |
| `testLEDs()` | Run the startup LED diagnostic |

## 10. Build and upload

1. Install Arduino IDE and ESP32 board support.
2. Open `firmware/poide_deck/poide_deck.ino`.
3. Select the board and serial port matching the physical device.
4. Compile and upload the sketch.
5. Open Serial Monitor at 115200 baud and reset the board if needed to observe startup messages.

The exact board variant and Arduino-ESP32 package version have not yet been documented. Verify GPIO availability and board-specific boot requirements before reproducing the hardware.

## 11. Verification checklist

These are proposed manual acceptance tests, not recorded test results.

| Test | Expected result |
| --- | --- |
| Reset | Startup diagnostics, page 01 and READY |
| SW1 on page 1 | Action ID 01 |
| SW6 on page 1 | Action ID 06 |
| SW7 on page 1 | Previous page, page 15 |
| SW6 on page 15 | Action ID 90 |
| SW8 on page 15 | Next page, page 01 |
| Hold an action switch | One event per accepted press, no auto-repeat |
| Release and press again | A new event after accepted release |
| Navigate through all pages | LED bits match each page |
| Press different switches | Independent debounce state; events processed in scan order |

## 12. Limitations and future work

- Startup LED testing blocks input scanning.
- Page state is not persisted across resets.
- No long-press, repeat or chord handling is implemented.
- No incoming commands, acknowledgments or protocol negotiation are implemented.
- No desktop action execution is implemented in firmware.
- Serial diagnostics and machine-readable events share the same stream.

Possible future improvements include a non-blocking startup state machine, automated tests, protocol versioning and a clearer separation of diagnostics from action events. These are proposals, not implemented features.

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

