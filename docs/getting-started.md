# Getting Started with POIDE Deck

<div align="center">
  <img src="../assets/branding/logo-poide.png" width="180" alt="POIDE">
  <p><strong>Build. Learn. Document. Share.</strong></p>
</div>

**Firmware:** v0.4 · **Edition:** Cardboard Edition · **Status:** Experimental prototype

This guide explains how to reproduce the POIDE Deck hardware, upload its firmware and verify its serial events. Desktop automation is not yet implemented.

## 1. Requirements

| Component | Quantity |
| --- | ---: |
| Compatible ESP32 development board | 1 |
| Normally open mechanical switches | 8 |
| Red LEDs | 4 |
| 220 Ω resistors | 4 |
| USB data cable | 1 |
| Cardboard enclosure | 1 |
| Connecting wires | As needed |

You will also need Arduino IDE, the Espressif ESP32 board package, and optionally Git and a multimeter. Use a breadboard for initial testing if available. Verify that your board exposes all required GPIOs; not every ESP32 variant is compatible with this pin assignment.

## 2. Obtain the source code

```bash
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck
```

Alternatively, download the repository ZIP from GitHub and extract it.

## 3. Assemble the hardware

Disconnect USB power before wiring. Identify the switch contacts with a continuity test if necessary.

| Switch | GPIO | Function |
| --- | ---: | --- |
| SW1 | 25 | Action 1 |
| SW2 | 26 | Action 2 |
| SW3 | 27 | Action 3 |
| SW4 | 32 | Action 4 |
| SW5 | 33 | Action 5 |
| SW6 | 14 | Action 6 |
| SW7 | 18 | Previous page |
| SW8 | 19 | Next page |

Connect each switch between its assigned GPIO and GND. The firmware enables internal pull-up resistors; a press produces a LOW reading.

| LED weight | GPIO |
| ---: | ---: |
| 1 | 4 |
| 2 | 22 |
| 4 | 23 |
| 8 | 13 |

Connect each GPIO through its own 220 Ω resistor to the LED anode, and connect the cathode to GND.

```text
GPIO ---- switch ---- GND
GPIO ---- 220 Ω ---- LED (anode to cathode) ---- GND
```

Use a common ground. Never apply 5 V to an ESP32 GPIO. Check the board pinout and LED polarity before powering the circuit. See [Hardware Documentation](hardware.md).

<div align="center">
  <img src="images/cardboard-edition.jpg" width="65%" alt="POIDE Deck Cardboard Edition">
  <p><em>Cardboard Edition prototype</em></p>
</div>

## 4. Configure Arduino IDE

1. Install Arduino IDE from https://www.arduino.cc/en/software.
2. In Preferences, add the Espressif board manager URL if required: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`.
3. Open Boards Manager and install **esp32 by Espressif Systems**.
4. Connect the ESP32 with a USB data cable.
5. Select the board matching your actual hardware and its serial port under Tools.

The exact board model and tested board-package version have not yet been recorded. No additional third-party Arduino libraries are required by the supplied v0.4 sketch.

## 5. Upload the firmware

Open `firmware/poide_deck/poide_deck.ino` in Arduino IDE. Verify (compile) the sketch, then select Upload. If the board requires manual bootloader entry, follow its manufacturer instructions. Open Serial Monitor at **115200 baud** after upload. Reset the board if you need to observe the complete startup sequence.

## 6. Verify startup

The firmware tests the four LEDs individually for 500 ms each, then illuminates all four for one second. It restores the page indication and reports readiness.

Expected startup messages:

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

Page 1 should be active, with only the LED of weight 1 illuminated. The Spanish diagnostic strings are intentional and match the current firmware.

## 7. Test actions and navigation

Press SW1 and SW6 on page 1:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 06 | PAGE: 1 | SW: 6
```

Press SW8, then SW1:

```text
[NAV] NEXT
[PAGE] 02/15 | BIN: 0010
[ACTION] ID: 07 | PAGE: 2 | SW: 1
```

Press SW7 twice to return to page 1 and wrap to page 15. Press SW6:

```text
[NAV] PREV
[PAGE] 01/15 | BIN: 0001
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

Press SW8 to wrap back to page 1. Holding an action switch should not generate repeated events; release it before pressing again. The debounce interval is 30 ms.

See [Serial Protocol](serial-protocol.md) and [Firmware Documentation](firmware.md) for implementation details.

## 8. Acceptance checklist

- [ ] Firmware compiles and uploads successfully.
- [ ] All four LEDs pass the startup test.
- [ ] Page 1 is displayed after reset.
- [ ] All six action switches produce their expected IDs.
- [ ] Both navigation switches work in both directions.
- [ ] Navigation wraps between pages 1 and 15.
- [ ] LED states match the binary page number.
- [ ] All 90 action slots can be verified across the 15 pages.
- [ ] A held switch does not repeatedly emit actions.

These are proposed reproduction tests, not a record of completed testing.

## 9. Mount the Cardboard Edition

After testing, disconnect power and mount the switches, LEDs and board securely. Insulate exposed connections, avoid conductive debris and provide strain relief for the USB cable. Keep the prototype dry and away from heat. Cardboard is an experimental enclosure, not a certified product housing. Dimensions and a cutting template are not yet available.

## 10. Troubleshooting

| Symptom | Suggested check |
| --- | --- |
| No serial port | USB data cable, board drivers and port selection |
| Upload fails | Board selection, bootloader mode and occupied serial port |
| Unreadable serial output | Set monitor to 115200 baud |
| Switch does not respond | GPIO assignment, continuity and common ground |
| LED does not illuminate | Polarity, resistor and wiring |
| Incorrect page indication | LED weight and GPIO mapping |
| Repeated or missing events | Switch condition, wiring and debounce behavior |

Disconnect power before changing wiring. Do not bypass current-limiting resistors.

## 11. What comes next?

The current prototype emits serial events; it does not directly act as a USB keyboard or execute desktop shortcuts. POIDE Deck Core and POIDE Deck Studio are planned components. No desktop application installation is required for the tests in this guide.

Share reproducible observations, hardware improvements and documented test results through the repository. Avoid publishing personal information in logs or photographs.

[Return to README](../README.md) · [Español](../README.es.md)

---

**POIDE — Building technology. Sharing knowledge.**
