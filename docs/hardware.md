
# POIDE Deck — Hardware Documentation

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Edition-Cardboard-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Hardware-ESP32-C38B68?style=for-the-badge&logo=espressif&logoColor=white">
  <img src="https://img.shields.io/badge/Firmware-v0.4-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">

  <p><strong>Recycled hardware. Programmable automation.</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="firmware.md">Firmware</a> |
    <a href="serial-protocol.md">Serial Protocol</a> |
    <a href="getting-started.md">Getting Started</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/engineer.png"
     width="180" alt="POIDE hardware engineer">

POIDE Deck explores hardware recycling, electronics
and programmable automation using accessible
electronic components.

The original prototype, known as the **Cardboard Edition**,
was assembled using recovered mechanical keyboard switches,
an ESP32 development board and a handmade cardboard
enclosure.

The hardware provides a physical interface for
POIDE Deck Core, allowing users to trigger configurable
desktop automation actions.

Instead of using an integrated display, the device
represents navigation pages through four binary
LED indicators.

The hardware remains compatible with firmware v0.4
and POIDE Deck Core v0.1.0.

<br clear="all">

<table>
  <tr>
    <td align="center" width="25%">
      <h1>8</h1>
      Mechanical switches
    </td>
    <td align="center" width="25%">
      <h1>4</h1>
      Binary LEDs
    </td>
    <td align="center" width="25%">
      <h1>15</h1>
      Navigation pages
    </td>
    <td align="center" width="25%">
      <h1>90</h1>
      Action slots
    </td>
  </tr>
</table>

| Property | Value |
| :--- | :--- |
| Hardware edition | Cardboard Edition |
| Microcontroller platform | ESP32 |
| Reference firmware | v0.4 |
| Compatible desktop Core | v0.1.0 |
| Host communication | USB Serial |
| Input logic | Active LOW |
| LED logic | Active HIGH |
| GPIO logic voltage | 3.3 V |
| Power source | USB connection |
| Enclosure | Handmade cardboard |
| Status | Experimental prototype |

---

## 2. Hardware Design Principles

POIDE Deck was designed around the following
principles:

- Reuse of available electronic components.
- Low component count.
- Accessible assembly.
- Independent physical input detection.
- Separation between hardware and software.
- Configurable desktop behavior.
- Reproducibility through technical documentation.
- Progressive hardware expansion.

The original prototype prioritizes functionality,
experimentation and knowledge sharing over
commercial product presentation.

The physical controller does not need to store
desktop application paths, keyboard shortcuts
or website addresses.

These assignments are managed by POIDE Deck Core
on the host computer.

---

## 3. Components

### 3.1. Bill of materials

| Component | Quantity | Purpose |
| :--- | ---: | :--- |
| Compatible ESP32 development board | 1 | Input processing and serial communication |
| Normally open mechanical switches | 8 | Action and navigation input |
| Red LEDs | 4 | Binary page indication |
| 220 Ω resistors | 4 | LED current limitation |
| USB data cable | 1 | Board power and serial communication |
| Cardboard enclosure | 1 | Experimental mechanical housing |
| Connecting wires | As required | Electrical interconnections |

The original component list follows the project
README and reference firmware.

No specific mechanical switch manufacturer,
LED model or ESP32 development board model
has been formally established as a requirement.

### 3.2. Recommended tools

| Tool | Purpose |
| :--- | :--- |
| Multimeter | Continuity and resistance checks |
| Breadboard | Temporary circuit verification |
| Soldering iron | Permanent electrical connections |
| Solder | Component and wire attachment |
| Wire cutter and stripper | Wire preparation |
| Electrical insulation | Protection against accidental contact |
| Cutting tools | Cardboard enclosure construction |
| Suitable mounting materials | Secure component placement |

A breadboard is recommended for initial testing
before permanently soldering the circuit.

---

## 4. ESP32 Development Board

The ESP32 performs the embedded processing
required by POIDE Deck.

Its responsibilities include:

- Reading mechanical switch inputs.
- Applying software debouncing.
- Maintaining the active navigation page.
- Controlling binary LED outputs.
- Calculating action identifiers.
- Transmitting serial messages to the host.

### 4.1. Board compatibility

A compatible development board must expose
all GPIOs used by firmware v0.4.

It must also provide a suitable USB serial
communication interface.

The exact ESP32 development board model used
by the original prototype has not yet been
formally recorded.

Different ESP32 variants may expose different
GPIOs and have different electrical or
boot-related restrictions.

Do not assume that every ESP32-family
development board is directly compatible
with the original pin assignment.

### 4.2. USB-to-UART interface

The reference prototype was detected during
Core development through a Silicon Labs
CP210x USB-to-UART interface.

| Identifier | Value |
| :--- | :--- |
| USB bridge | Silicon Labs CP210x |
| Vendor ID | `0x10C4` |
| Product ID | `0xEA60` |
| Development environment port | COM5 |

These identifiers describe the observed
USB serial interface.

They do not uniquely identify the ESP32
development board model.

Other compatible boards may use different
USB serial interfaces and require manual
port selection in POIDE Deck Core.

---

## 5. Hardware Architecture

```mermaid id="he54km"
flowchart TD
    USB[USB Data and Power Connection]

    subgraph Device["POIDE Deck Hardware"]
        ESP[ESP32 Development Board]

        SW[Six Action Switches]
        NAV[Two Navigation Switches]

        LED[Four Binary LEDs]
        RES[Four 220 Ohm Resistors]

        SW --> ESP
        NAV --> ESP

        ESP --> RES
        RES --> LED
    end

    USB --- ESP
    USB --- HOST[Host Computer]

    HOST --> CORE[POIDE Deck Core]
    JSON[Local JSON Configuration] --> CORE

    CORE --> OS[Desktop Automation]
```

The USB connection supplies power to
the development board and provides
serial communication with the host.

The switches and LED indicators use
the ESP32 GPIO interface.

All switches and LEDs share a common
ground reference.

The diagram represents the logical
hardware architecture rather than an
exact physical wiring layout.

---

## 6. GPIO Assignments

The following assignments have been
verified against the supplied firmware
v0.4 source code.

### 6.1. Mechanical switches

| Switch | GPIO | Firmware index | Function |
| :--- | ---: | ---: | :--- |
| SW1 | 25 | 0 | Action slot 1 |
| SW2 | 26 | 1 | Action slot 2 |
| SW3 | 27 | 2 | Action slot 3 |
| SW4 | 32 | 3 | Action slot 4 |
| SW5 | 33 | 4 | Action slot 5 |
| SW6 | 14 | 5 | Action slot 6 |
| SW7 | 18 | 6 | Previous page |
| SW8 | 19 | 7 | Next page |

Firmware definition:

```cpp id="jmjwf5"
const uint8_t NUM_BUTTONS = 8;

const uint8_t buttonPins[NUM_BUTTONS] = {
  25, 26, 27, 32, 33, 14, 18, 19
};
```

### 6.2. Binary LED indicators

| Indicator | GPIO | Binary weight | Firmware index |
| :--- | ---: | ---: | ---: |
| LED 1 | 4 | 1 | 0 |
| LED 2 | 22 | 2 | 1 |
| LED 3 | 23 | 4 | 2 |
| LED 4 | 13 | 8 | 3 |

Firmware definition:

```cpp id="pyw7l9"
const uint8_t ledPins[4] = {
  4, 22, 23, 13
};
```

### 6.3. Complete connection reference

| GPIO | Connected component | Configuration |
| ---: | :--- | :--- |
| 25 | SW1 | INPUT_PULLUP |
| 26 | SW2 | INPUT_PULLUP |
| 27 | SW3 | INPUT_PULLUP |
| 32 | SW4 | INPUT_PULLUP |
| 33 | SW5 | INPUT_PULLUP |
| 14 | SW6 | INPUT_PULLUP |
| 18 | SW7 | INPUT_PULLUP |
| 19 | SW8 | INPUT_PULLUP |
| 4 | LED weight 1 | OUTPUT |
| 22 | LED weight 2 | OUTPUT |
| 23 | LED weight 4 | OUTPUT |
| 13 | LED weight 8 | OUTPUT |
| GND | Switches and LEDs | Common ground |

These GPIO numbers are logical ESP32 pin
identifiers, not physical connector
position numbers.

Always verify the labels on the actual
development board.

---

## 7. Mechanical Switch Circuit

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="POIDE hardware engineer">

The original Cardboard Edition uses
mechanical switches recovered from
a keyboard.

Each switch is connected as a normally
open input between its assigned GPIO
and GND.

The firmware enables the ESP32 internal
pull-up resistors.

<br clear="all">

### 7.1. Reference circuit

```text id="qf72fw"
        ESP32
          |
    Internal pull-up
          |
        GPIO
          |
         SW
          |
         GND
```

The external connection is:

```text id="2y614w"
GPIO ---- Normally Open Switch ---- GND
```

The internal pull-up is provided by
the ESP32 when the input is configured
using `INPUT_PULLUP`.

External pull-up resistors are not
required by the reference design.

### 7.2. Electrical behavior

| Switch condition | GPIO reading | Interpretation |
| :--- | :---: | :--- |
| Open | HIGH | Released |
| Closed | LOW | Pressed |

This arrangement is known as active LOW
input logic.

Closing the switch connects the GPIO
to the common ground reference.

Do not connect a switch input directly
to an external voltage supply.

### 7.3. Software debouncing

Mechanical switches may generate several
rapid electrical transitions during
a single press or release.

The firmware applies an independent
30 ms debounce interval to each switch.

A press event is generated only when
the firmware accepts a transition
to the LOW state.

Holding a switch does not generate
automatic repeated action events.

A release must be accepted before
another press can generate a new event.

See the [Firmware Documentation](firmware.md)
for implementation details.

### 7.4. Recovered switch inspection

Before using a recovered switch:

1. Inspect the terminals for physical damage.
2. Identify its normally open contacts.
3. Use a multimeter in continuity mode.
4. Confirm that the contacts are open
   when released.
5. Confirm continuity when pressed.
6. Release the switch and verify that
   the contacts open again.

Perform continuity measurements with
the circuit disconnected from power.

Recovered switches with damaged
contacts or inconsistent behavior
should be replaced.

### 7.5. Individual switch wiring

```text id="z4t4ah"
GPIO 25 ---- SW1 ----+
GPIO 26 ---- SW2 ----+
GPIO 27 ---- SW3 ----+
GPIO 32 ---- SW4 ----+
GPIO 33 ---- SW5 ----+---- GND
GPIO 14 ---- SW6 ----+
GPIO 18 ---- SW7 ----+
GPIO 19 ---- SW8 ----+
```

Each switch must connect to its own
assigned GPIO.

Only the ground connections should
be shared in this reference circuit.

Accidental connections between independent
GPIO signal wires may produce incorrect
or simultaneous input readings.

---

## 8. Binary LED Circuit

The four LEDs provide visual feedback
about the active navigation page.

Each LED is controlled by an independent
ESP32 GPIO output.

### 8.1. Reference LED connection

```text id="zs3x7a"
GPIO ---- 220 Ω ---- LED ---- GND
                     A   K
```

Where:

- A represents the LED anode.
- K represents the LED cathode.

The current-limiting resistor can
be installed on either side of the LED,
provided it remains in series.

Every LED must have its own resistor.

### 8.2. Electrical behavior

| GPIO output | LED condition |
| :---: | :--- |
| HIGH | Illuminated |
| LOW | Not illuminated |

The reference circuit uses active HIGH
LED output logic.

Verify LED polarity before powering
the circuit.

The longer terminal of a new conventional
through-hole LED generally identifies
the anode.

However, recovered LEDs may have shortened
terminals, so polarity should be verified
using a suitable multimeter function
or the component markings.

### 8.3. Current-limiting resistor

The original design uses a 220 Ω
resistor for each LED.

The approximate LED current can be
estimated using:

```text id="t84veq"
I = (VGPIO - VF) / R
```

Where:

| Symbol | Meaning |
| :--- | :--- |
| I | Approximate LED current |
| VGPIO | GPIO output voltage |
| VF | LED forward voltage |
| R | Series resistance |

For illustration, assume:

```text id="39s2vc"
VGPIO = 3.3 V
VF    = 2.0 V
R     = 220 Ω
```

The estimated current is:

```text id="9f931n"
I = (3.3 - 2.0) / 220

I ≈ 0.0059 A

I ≈ 5.9 mA
```

With four LEDs illuminated, the estimated
combined LED current would be:

```text id="p012t6"
4 × 5.9 mA ≈ 23.6 mA
```

These calculations are illustrative
engineering estimates.

The actual LED forward voltage,
GPIO output voltage and current have
not been formally measured on the
reference prototype.

The calculated combined LED current
does not represent total device
power consumption.

Verify the electrical characteristics
of the actual components and board
before reproducing or modifying
the circuit.

### 8.4. Complete LED wiring

```text id="tw3opb"
GPIO 4  ---- 220 Ω ---- LED 1 ----+
GPIO 22 ---- 220 Ω ---- LED 2 ----+
GPIO 23 ---- 220 Ω ---- LED 4 ----+---- GND
GPIO 13 ---- 220 Ω ---- LED 8 ----+
```

In this diagram, the LED labels
represent binary weights.

They correspond to physical indicators
1, 2, 3 and 4 respectively.

Do not connect multiple independently
controlled LEDs through a single
shared current-limiting resistor.

---

## 9. Power and Electrical Precautions

The reference development board is
powered through its USB connector.

The USB connection also provides
communication with the host computer.

### 9.1. Power requirements

- Use a suitable USB data cable.
- Power the board according to its
  manufacturer specifications.
- Maintain a common ground between
  the board, switches and LEDs.
- Do not apply external voltages
  to the GPIO inputs.
- Do not apply 5 V directly to an
  ESP32 GPIO.

The reference circuit uses the ESP32
3.3 V GPIO logic level.

The USB supply voltage must not be
confused with the GPIO logic voltage.

Total device current consumption
has not been formally measured.

### 9.2. Board-specific restrictions

ESP32 development boards may expose
pins with additional functions or
boot-related restrictions.

For the classic ESP32, the documented
strapping pins are:

- GPIO0.
- GPIO2.
- GPIO5.
- GPIO12 (MTDI).
- GPIO15 (MTDO).

GPIO4 is not listed as a strapping pin
for the classic ESP32.

Other ESP32-family devices may have
different pin restrictions.

Consult the documentation for the
actual microcontroller and development
board before connecting components.

Official reference:

[Espressif — ESP32 GPIO and RTC GPIO](https://docs.espressif.com/projects/esp-idf/en/v5.5.1/esp32/api-reference/peripherals/gpio.html)

### 9.3. Assembly precautions

- Disconnect USB power before wiring.
- Disconnect power before soldering.
- Check for accidental short circuits.
- Inspect all solder joints.
- Use suitable electrical insulation.
- Prevent conductive objects from
  contacting exposed connections.
- Keep the device dry.
- Keep the enclosure away from
  heat sources.
- Do not bypass LED current-limiting
  resistors.
- Stop using the device if components
  become unusually hot or damaged.

The Cardboard Edition is a low-voltage
experimental prototype.

Its enclosure is not a certified
protective or fire-resistant housing.

---

## 10. Binary Navigation System

POIDE Deck uses four binary LED indicators
instead of a dedicated display.

Each LED represents a different
binary weight.

| LED weight | GPIO |
| ---: | ---: |
| 8 | 13 |
| 4 | 23 |
| 2 | 22 |
| 1 | 4 |

The active page is represented by
the combined value of illuminated LEDs.

### 10.1. Complete page representation

| Page | LED 8 | LED 4 | LED 2 | LED 1 | Binary |
| ---: | :---: | :---: | :---: | :---: | :---: |
| 1 | OFF | OFF | OFF | ON | `0001` |
| 2 | OFF | OFF | ON | OFF | `0010` |
| 3 | OFF | OFF | ON | ON | `0011` |
| 4 | OFF | ON | OFF | OFF | `0100` |
| 5 | OFF | ON | OFF | ON | `0101` |
| 6 | OFF | ON | ON | OFF | `0110` |
| 7 | OFF | ON | ON | ON | `0111` |
| 8 | ON | OFF | OFF | OFF | `1000` |
| 9 | ON | OFF | OFF | ON | `1001` |
| 10 | ON | OFF | ON | OFF | `1010` |
| 11 | ON | OFF | ON | ON | `1011` |
| 12 | ON | ON | OFF | OFF | `1100` |
| 13 | ON | ON | OFF | ON | `1101` |
| 14 | ON | ON | ON | OFF | `1110` |
| 15 | ON | ON | ON | ON | `1111` |

The binary state `0000` is not used
as a navigation page.

It may appear temporarily during
firmware initialization or LED testing.

### 10.2. Navigation switches

| Switch | GPIO | Function |
| :--- | ---: | :--- |
| SW7 | 18 | Previous page |
| SW8 | 19 | Next page |

Navigation is circular.

Pressing SW7 on page 1 selects page 15.

Pressing SW8 on page 15 selects page 1.

### 10.3. Action capacity

Six switches are available for
desktop actions on each page.

The total capacity is:

```text id="je8n0h"
15 pages × 6 action switches = 90 action slots
```

Each action slot has an independent
identifier.

Its software behavior is configured
through POIDE Deck Core.

The two navigation switches are not
included in the 90 action slots.

---

## 11. Cardboard Edition

<div align="center">

  <img src="images/cardboard-edition.jpg"
       width="65%"
       alt="POIDE Deck Cardboard Edition prototype">

  <p><em>POIDE Deck v0.4 — Cardboard Edition</em></p>

</div>

The Cardboard Edition represents
the first functional hardware prototype
of POIDE Deck.

Its enclosure was constructed using
accessible materials and recovered
electronic components.

The project demonstrates how a
programmable automation controller
can be prototyped without requiring
a commercial enclosure or custom
printed circuit board.

### 11.1. Physical construction

The enclosure must accommodate:

- Six action switches.
- Two navigation switches.
- Four LED indicators.
- An ESP32 development board.
- Internal electrical connections.
- Access to the USB connector.

These requirements describe the
functional components of the enclosure.

They do not establish a standardized
mechanical layout.

### 11.2. Mechanical mounting

Recommended practices:

- Mount switches securely.
- Prevent switch movement during use.
- Keep LED indicators visible.
- Protect the ESP32 from mechanical
  pressure.
- Prevent solder joints from contacting
  each other.
- Keep internal wiring organized.
- Provide strain relief for the USB cable.
- Avoid excessive bending of wires.
- Preserve access to the development
  board's USB connector.

The enclosure should not place pressure
on exposed electronic components
or electrical connections.

### 11.3. Mechanical documentation status

| Resource | Status |
| :--- | :--- |
| Prototype photograph | Available |
| Component list | Available |
| GPIO mapping | Available |
| Reference wiring | Available |
| Exact enclosure dimensions | Not documented |
| Standardized cutting template | Not available |
| Mechanical CAD model | Not available |
| Complete internal wiring photographs | Pending documentation |
| Custom PCB design | Not available |

The physical layout can be adapted
by users according to the available
materials and components.

A modified enclosure must preserve
appropriate electrical and mechanical
precautions.

---

## 12. Assembly Procedure

<img align="right" src="../assets/mascot/engineer.png"
     width="170" alt="POIDE hardware engineer">

The following procedure describes
a reproducible reference assembly.

It does not require modifying
the supplied firmware when the
original GPIO assignments are used.

<br clear="all">

### 12.1. Prepare the components

1. Identify the development board's GPIO labels.
2. Verify that all required pins are available.
3. Inspect the eight mechanical switches.
4. Verify LED polarity.
5. Confirm the four resistor values.
6. Prepare the connecting wires.
7. Disconnect all power sources.

### 12.2. Test the first switch

Before connecting the complete input
system, test a single normally open
switch.

Connect SW1 between GPIO25 and GND.

Upload the reference firmware and
verify its behavior through the
Arduino Serial Monitor.

On page 1, pressing SW1 should
produce:

```text id="vb6grs"
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

Disconnect power before expanding
the circuit.

### 12.3. Connect the remaining switches

Connect SW2 through SW8 according
to the GPIO assignment table.

Verify that the signal connections
remain electrically independent.

Connect the ground terminals to
the common ground reference.

### 12.4. Connect the LED indicators

Connect each LED through its own
220 Ω series resistor.

Verify the binary weight associated
with each GPIO.

Check polarity before applying power.

### 12.5. Inspect the completed circuit

With power disconnected:

- Inspect wire connections.
- Check ground continuity.
- Verify switch contact behavior.
- Check for unintended connections
  between signal wires.
- Inspect LED polarity.
- Verify resistor placement.
- Inspect solder joints.

Continuity measurements on an assembled
circuit may be influenced by connected
components.

Isolate individual components or
connections when necessary to diagnose
unexpected readings.

### 12.6. Upload the firmware

Open:

```text id="v1m92e"
firmware/poide_deck/poide_deck.ino
```

Compile and upload using Arduino IDE
and the corresponding ESP32 board
support package.

For detailed instructions, see the
[Getting Started Guide](getting-started.md).

---

## 13. Initial Hardware Verification

Open Arduino Serial Monitor using:

```text id="6d62fq"
115200 baud
```

Reset the ESP32 if necessary.

### 13.1. Startup LED test

The firmware performs the following
visual test:

| Stage | Expected behavior | Duration |
| :--- | :--- | ---: |
| 1 | LED weight 1 illuminated | 500 ms |
| 2 | LED weight 2 illuminated | 500 ms |
| 3 | LED weight 4 illuminated | 500 ms |
| 4 | LED weight 8 illuminated | 500 ms |
| 5 | All four LEDs illuminated | 1000 ms |
| 6 | Page 1 indication restored | Until navigation |

The explicit delays total three seconds,
excluding initialization and execution
overhead.

### 13.2. Expected serial output

```text id="yk89up"
=== POIDE DECK v0.4 ===
[TEST] Probando LEDs
[LED] Valor 1 | GPIO 4
[LED] Valor 2 | GPIO 22
[LED] Valor 4 | GPIO 23
[LED] Valor 8 | GPIO 13
[PAGE] 01/15 | BIN: 0001
[SYSTEM] READY
```

The diagnostic messages identify the
LED outputs being tested.

They do not automatically detect
incorrect wiring, LED damage or
electrical current.

Observe the physical LEDs to confirm
correct behavior.

### 13.3. Verify the action switches

While page 1 is active:

| Switch | Expected action identifier |
| :--- | ---: |
| SW1 | 01 |
| SW2 | 02 |
| SW3 | 03 |
| SW4 | 04 |
| SW5 | 05 |
| SW6 | 06 |

### 13.4. Verify navigation

Press SW7 from page 1.

Expected output:

```text id="3un3gj"
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
```

All four LEDs should illuminate.

Press SW8.

Expected output:

```text id="gr64h2"
[NAV] NEXT
[PAGE] 01/15 | BIN: 0001
```

Only the LED corresponding to
weight 1 should remain illuminated.

### 13.5. Verify the final action page

Navigate to page 15.

| Switch | Expected action identifier |
| :--- | ---: |
| SW1 | 85 |
| SW2 | 86 |
| SW3 | 87 |
| SW4 | 88 |
| SW5 | 89 |
| SW6 | 90 |

Verify that the emitted identifiers
match the corresponding physical
switches.

---

## 14. Integration with POIDE Deck Core

<img align="right" src="../assets/mascot/deck-user.png"
     width="180" alt="POIDE mascot using the Deck">

The physical controller provides
input events over USB serial.

POIDE Deck Core transforms these
events into configurable desktop
actions.

The original Cardboard Edition
operates with Core v0.1.0 without
requiring hardware or firmware
modifications.

<br clear="all">

### 14.1. Connect the device

1. Verify the hardware independently.
2. Connect the ESP32 using a USB data cable.
3. Close Arduino Serial Monitor.
4. Open the Core directory.
5. Activate the previously configured
   Python environment.

From the repository root:

```powershell id="8ysprm"
cd core

.\.venv\Scripts\Activate.ps1
```

### 14.2. Diagnostic demonstration

```powershell id="6k79o1"
python main.py --demo
```

If necessary, select the serial port
manually:

```powershell id="q4x5m2"
python main.py --demo --port COM5
```

Replace COM5 with the port assigned
to your device.

Press SW1 on page 1.

Example output:

```text id="mpp6sc"
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

This verifies the path from a physical
switch press to a configured desktop
action.

### 14.3. Configurable desktop behavior

Stop the diagnostic demonstration
using Ctrl+C.

Load the public example profile:

```powershell id="6r93u4"
python main.py --config config/config.example.json
```

The example profile provides:

| Page | Switch | Action |
| ---: | :--- | :--- |
| 1 | SW1 | Open Notepad |
| 1 | SW2 | Copy |
| 1 | SW3 | Paste |
| 1 | SW4 | Open the POIDE Deck repository |
| 1 | SW5 | Decrease volume |
| 1 | SW6 | Increase volume |
| 15 | SW6 | Diagnostic logging |

These assignments are managed by
the desktop software.

The physical switches continue
generating the same identifiers.

Users can modify their configured
actions without changing the wiring
or reflashing the firmware.

For installation, configuration
and additional software instructions,
see the [Core Documentation](../core/README.md).

---

## 15. Hardware Acceptance Checklist

The following checklists are intended
for users reproducing the hardware.

They are not pre-completed records
of the maintainer's validation.

### Electrical inspection

- [ ] The actual ESP32 board is compatible.
- [ ] All required GPIOs are available.
- [ ] Switch contacts have been identified.
- [ ] All eight switch connections are correct.
- [ ] All four LEDs have the correct polarity.
- [ ] Every LED has its own series resistor.
- [ ] All components share a common ground.
- [ ] No unintended short circuits are present.
- [ ] Exposed electrical connections are insulated.

### Firmware and physical behavior

- [ ] The firmware compiles and uploads.
- [ ] Each LED illuminates during startup.
- [ ] All LEDs illuminate during the combined test.
- [ ] Page 1 is restored after startup.
- [ ] SW1–SW6 generate their expected identifiers.
- [ ] SW7 selects the previous page.
- [ ] SW8 selects the next page.
- [ ] Navigation wraps correctly.
- [ ] All 15 page representations are correct.
- [ ] All 90 action slots can be verified.
- [ ] Held switches do not generate automatic repeats.

### Mechanical assembly

- [ ] Switches are securely mounted.
- [ ] The development board is secured.
- [ ] Internal wiring is organized.
- [ ] Solder joints cannot contact each other.
- [ ] The USB cable has suitable strain relief.
- [ ] The enclosure does not place pressure
      on electronic components.

### Desktop integration

- [ ] Core detects or connects to the device.
- [ ] Firmware events are received.
- [ ] The diagnostic demonstration works.
- [ ] Navigation does not trigger desktop actions.
- [ ] Configured action identifiers execute correctly.
- [ ] The device can be disconnected and reconnected
      through a new Core session.

---

## 16. Development Validation

The Cardboard Edition prototype was
functionally tested during the original
hardware and firmware development.

The same prototype was subsequently
used to validate POIDE Deck Core.

### Physical validation during Phase 03

| Milestone | Acceptance checks passed |
| :--- | ---: |
| Serial device communication | 9/9 |
| Event parsing and validation | 11/11 |
| Action execution engine | 13/13 |
| Built-in keyboard shortcuts | 19/19 |
| Application and browser launchers | 20/20 |
| Persistent JSON configuration | 25/25 |

These results were reported by
the project maintainer.

Some scenarios were repeated across
different development milestones.

They do not represent unique,
non-overlapping hardware tests.

### Validation scope

| Area | Status |
| :--- | :--- |
| Physical switch operation | Functionally validated |
| Binary LED navigation | Functionally validated |
| USB serial communication | Functionally validated |
| Desktop integration | Functionally validated |
| Complete electrical characterization | Not performed |
| Device power consumption measurement | Not recorded |
| Mechanical endurance testing | Not recorded |
| Commercial safety certification | Not performed |

The desktop Core regression recorded
680 passing automated tests.

Those results concern the Python
software implementation and do not
constitute 680 physical hardware tests.

The project does not claim independent
hardware certification.

---

## 17. Troubleshooting

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE hardware debugging">

Hardware diagnosis should begin with
the simplest possible configuration.

Separate electrical, firmware and
desktop software problems before
replacing components.

Disconnect power before performing
physical modifications.

<br clear="all">

### 17.1. Mechanical switch problems

| Symptom | Suggested check |
| :--- | :--- |
| Switch does not respond | GPIO assignment and switch continuity |
| Switch remains pressed | Short to GND or damaged contacts |
| Multiple switches activate together | Accidental connections between GPIO signal wires |
| Unexpected identifier | Switch assignment and active page |
| Missing presses | Mechanical contacts, wiring and debounce behavior |
| Intermittent operation | Loose connections and solder joints |

#### Multiple switches producing unexpected events

Disconnect USB power.

Inspect the signal connections
for unintended bridges.

Verify that each switch uses its
own GPIO.

Confirm that the common connection
is GND rather than another input.

Use continuity measurements to
locate unintended connections,
isolating components when necessary.

Do not assume that every unexpected
event is caused by a firmware defect.

### 17.2. LED indicator problems

| Symptom | Suggested check |
| :--- | :--- |
| LED does not illuminate | Polarity, resistor and GPIO |
| LED remains illuminated | Wiring and output behavior |
| Incorrect page representation | Binary weight assignment |
| Several LEDs behave incorrectly | Common ground and wiring |
| LED appears unusually dim | Component condition and electrical characteristics |

Run the startup LED test to verify
the four outputs independently.

A valid LED diagnostic message does
not guarantee that the physical
indicator illuminated correctly.

### 17.3. Power and startup problems

| Symptom | Suggested check |
| :--- | :--- |
| Board does not power on | USB cable and board power connection |
| Board fails to boot | Shorts and board-specific boot restrictions |
| Unexpected resets | Power connection, shorts and board condition |
| USB cable disconnects easily | Connector condition and cable strain relief |
| Component becomes unusually hot | Disconnect power and inspect the circuit |

Do not repeatedly power a circuit
with a suspected electrical short.

### 17.4. Serial communication problems

| Symptom | Suggested check |
| :--- | :--- |
| No serial port appears | USB data cable and serial drivers |
| No serial output | Port selection and firmware installation |
| Unreadable output | Verify 115200 baud |
| Core cannot connect | Close Arduino Serial Monitor |
| Device disconnects | Cable, connector and physical connection |

### 17.5. Desktop automation problems

If the device produces valid serial
messages but the expected desktop
action does not occur, inspect the
software configuration.

Possible causes include:

- Incorrect active configuration.
- Unassigned action identifier.
- Invalid action parameters.
- Missing executable.
- Incorrect application focus.
- Unsupported keyboard behavior.
- Browser or operating system error.

Use the diagnostic demonstration
to isolate hardware communication
from personalized desktop actions.

See the [Serial Protocol Documentation](serial-protocol.md)
and [Core Documentation](../core/README.md).

---

## 18. Hardware Modification and Expansion

The Cardboard Edition provides a
reference platform for future
hardware experimentation.

Possible modifications include:

- Alternative enclosure materials.
- Improved mechanical mounting.
- Reorganized internal wiring.
- Alternative compatible switches.
- Different indicator arrangements.
- Improved USB cable management.
- Standardized enclosure dimensions.
- Custom printed circuit boards.

These are possible improvements,
not implemented features or
additional roadmap commitments.

### 18.1. Changes that do not normally require firmware changes

- Replacing a compatible mechanical switch.
- Improving enclosure mounting.
- Reorganizing wiring while preserving
  the GPIO assignments.
- Replacing LEDs with electrically
  compatible components.
- Improving insulation and cable management.

Electrical compatibility must still
be verified.

### 18.2. Changes requiring technical review

- Changing GPIO assignments.
- Increasing the number of physical switches.
- Adding another input detection method.
- Introducing a keyboard matrix.
- Changing the number of navigation pages.
- Replacing binary LEDs with a display.
- Introducing additional electronic peripherals.
- Changing the power supply architecture.

Depending on the modification,
changes may be required in the firmware,
serial protocol, event parser or
configuration system.

Hardware expansion must not assume
that the current 90-action architecture
supports additional capacity automatically.

### 18.3. Compatibility considerations

When proposing a hardware revision:

1. Document the intended modification.
2. Verify electrical compatibility.
3. Review GPIO availability.
4. Evaluate firmware changes.
5. Evaluate serial protocol compatibility.
6. Evaluate Core event validation.
7. Perform independent hardware testing.
8. Perform desktop integration testing.
9. Record the results.
10. Update the relevant documentation.

---

## 19. Current Limitations

The Cardboard Edition remains an
experimental hardware prototype.

Current limitations include:

- Exact development board model
  not formally recorded.
- Recovered components may vary
  in physical condition.
- No standardized mechanical dimensions.
- No standardized cutting template.
- No mechanical CAD model.
- No custom PCB.
- No formal electrical characterization.
- No recorded total power consumption.
- No formal mechanical endurance testing.
- No dedicated display.
- Fixed reference GPIO assignments.
- No documented environmental resistance.
- No certified commercial enclosure.

The device should be treated as
an experimental low-voltage
electronics project.

These limitations do not prevent
the reference prototype from
operating within its validated
functional scope.

---

## 20. Documentation Scope

The GPIO assignments, navigation
behavior and startup sequence
described in this document have
been compared against the supplied
firmware v0.4 source code.

The reference wiring follows the
firmware configuration and original
project component list.

It has not been independently
verified against every physical
connection of the original prototype.

Electrical calculations are
illustrative estimates rather than
recorded component measurements.

The exact ESP32 board model,
internal wiring photographs,
component specifications and
enclosure dimensions remain
pending documentation.

The project encourages reproducible
hardware builds and documented
experimental observations.

Users should verify their actual
components and development board
before applying power.

---

## 21. Contributing Hardware Improvements

POIDE Deck welcomes contributions
from developers, students, electronics
enthusiasts and makers.

Hardware contributions may include:

- Alternative mechanical designs.
- Reproducible wiring diagrams.
- Component compatibility reports.
- Assembly photographs.
- Enclosure dimensions and templates.
- Improved electrical documentation.
- Hardware test procedures.
- Documented electrical measurements.
- Alternative compatible development boards.

Contributions should clearly
distinguish between:

- Proposed designs.
- Reference implementations.
- Physically tested implementations.
- Recorded measurements.
- Estimated electrical behavior.

When reporting hardware results,
include relevant component details
and test conditions.

Avoid publishing personal information
in photographs or diagnostic logs.

---

## 22. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [Getting Started](getting-started.md) | Hardware assembly and software installation |
| [Firmware Documentation](firmware.md) | Embedded implementation and behavior |
| [Serial Protocol](serial-protocol.md) | Firmware-to-host communication |
| [POIDE Deck Core](../core/README.md) | Desktop automation reference |
| [Changelog](../CHANGELOG.md) | Project development history |
| [AI Usage Declaration](../AI-USAGE.md) | AI-assisted development transparency |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |
| [Branding Policy](../BRANDING.md) | Project identity guidelines |

### External technical reference

- [Espressif — ESP32 GPIO and RTC GPIO](https://docs.espressif.com/projects/esp-idf/en/v5.5.1/esp32/api-reference/peripherals/gpio.html)
- [Espressif — ESP32 Hardware Design Guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/)

---

<div align="center">

  <img src="../assets/mascot/engineer.png"
       width="160"
       alt="POIDE hardware engineer">

  <p>
    <strong>
      Recycle hardware. Build technology. Share knowledge.
    </strong>
  </p>

  <a href="../README.md">Return to README</a> |
  <a href="../README.es.md">Español</a> |
  <a href="../core/README.md">Core Documentation</a>

</div>

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
