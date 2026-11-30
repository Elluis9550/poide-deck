# POIDE Deck — Hardware Documentation

<img align="right" src="../assets/mascot/engineer.png" width="180" alt="POIDE hardware engineer">

**Version:** v0.4 — Cardboard Edition  
**Status:** Experimental prototype

POIDE Deck explores hardware recycling and programmable automation using an ESP32 and recovered mechanical keyboard switches.

<br clear="all">

## Components

| Component | Quantity |
| :--- | :---: |
| ESP32 development board | 1 |
| Normally open mechanical switches | 8 |
| Red LEDs | 4 |
| 220 Ω resistors | 4 |
| USB data cable | 1 |
| Cardboard enclosure | 1 |
| Connecting wires | As required |

The component list follows the project README. The exact ESP32 board model has not yet been documented.

## GPIO assignments

### Switches

| Switch | GPIO | Function |
| :--- | :---: | :--- |
| SW1 | 25 | Action slot 1 |
| SW2 | 26 | Action slot 2 |
| SW3 | 27 | Action slot 3 |
| SW4 | 32 | Action slot 4 |
| SW5 | 33 | Action slot 5 |
| SW6 | 14 | Action slot 6 |
| SW7 | 18 | Previous page |
| SW8 | 19 | Next page |

Each switch uses `INPUT_PULLUP`. Connect one terminal to its assigned GPIO and the other to GND. An open switch reads HIGH; a pressed switch reads LOW. The firmware applies independent 30 ms software debouncing and generates an event on a stable press.

```text
GPIO ---- normally open switch ---- GND
```

### LED indicators

| LED | GPIO | Binary weight |
| :--- | :---: | :---: |
| LED 1 | 4 | 1 |
| LED 2 | 22 | 2 |
| LED 3 | 23 | 4 |
| LED 4 | 13 | 8 |

Connect each GPIO to its own 220 Ω series resistor and LED anode. Connect the LED cathode to GND. The resistor may also be placed on the cathode side. HIGH turns the LED on.

```text
GPIO ---- 220 Ω ---- LED anode |>| cathode ---- GND
```

## Power and electrical precautions

- Power the development board through its USB connector using a suitable USB data cable.
- Use a common ground for all switches and LEDs.
- ESP32 GPIO signals operate at 3.3 V; do not apply 5 V to GPIO inputs.
- Disconnect power before changing wiring.
- Verify the board pinout and GPIO availability before assembly. GPIO4 is a strapping pin on the classic ESP32; check startup behavior with the LED connected.
- Insulate exposed connections and avoid shorts. The cardboard enclosure is an experimental housing, not a certified protective enclosure.

## Binary navigation

Four LEDs represent pages 1–15. The displayed bit order is 8, 4, 2, 1. Page 0 is not used. Navigation wraps from 15 to 1 and from 1 to 15.

| Page | LED 8 | LED 4 | LED 2 | LED 1 | Binary |
| :---: | :---: | :---: | :---: | :---: | :---: |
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

Six action switches per page provide 90 unique action identifiers. The firmware transmits identifiers over USB serial; desktop action execution is not implemented in v0.4.

## Assembly and verification

1. Identify the GPIO labels on the actual board and check the recovered switches for continuity.
2. With USB disconnected, wire all eight switches and four LEDs as described above.
3. Check LED polarity, resistor values, ground continuity and possible shorts.
4. Upload `firmware/poide_deck/poide_deck.ino` using Arduino IDE.
5. Open the serial monitor at 115200 baud and reset the board if needed.
6. Verify the startup LED test: each LED lights individually for 500 ms, then all LEDs light for 1000 ms, followed by page 1.
7. Verify SW7 wraps page 1 to 15 and SW8 wraps page 15 to 1.
8. Test SW1–SW6 on page 1 (IDs 01–06) and page 15 (IDs 85–90).

Expected startup output:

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

## Cardboard Edition

<div align="center">
  <img src="images/cardboard-edition.jpg" width="65%" alt="POIDE Deck Cardboard Edition prototype">
  <p><em>POIDE Deck v0.4 — Cardboard Edition</em></p>
</div>

The enclosure demonstrates the use of recovered components and accessible materials. Dimensions, mechanical layout and mounting details remain to be documented.

## Troubleshooting

| Symptom | Check |
| :--- | :--- |
| Switch does not respond | GPIO assignment, switch continuity and common ground |
| LED does not illuminate | Polarity, series resistor and GPIO assignment |
| Wrong page indication | Binary weights and LED wiring |
| Board fails to boot | Shorts, power and board-specific strapping pins |
| No serial output | USB data cable, serial port and 115200 baud |

## Documentation scope

GPIO assignments and expected behavior are derived from firmware v0.4. The wiring is a reference design inferred from the firmware and README component list; it has not been independently checked against the physical prototype. Exact board model, enclosure dimensions and physical wiring photographs remain pending verification.

---

[Back to README](../README.md) · [Español](../README.es.md)

**POIDE — Building technology. Sharing knowledge.**
