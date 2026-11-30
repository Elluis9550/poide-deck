<div align="center">
  <img src="assets/branding/banner.jpg"

       alt="POIDE Deck"

       width="100%">

  <br>
  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Hardware-ESP32-C38B68?style=for-the-badge&logo=espressif&logoColor=white">
  <img src="https://img.shields.io/badge/License-MIT-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-In_Development-C27850?style=for-the-badge">
  <p>
    <strong>English</strong> |
    <a href="README.es.md">Español</a>
  </p>
</div>

---

## What is POIDE Deck?

<img align="right" src="assets/mascot/welcome.png" width="180" alt="POIDE mascot welcoming you">

**POIDE Deck** is an open-source, ESP32-based programmable
macro controller built from recycled hardware.

The project explores how affordable electronic components
and open-source software can transform everyday physical
interactions into customizable digital automation.

Born as an experimental cardboard prototype, POIDE Deck
aims to provide an accessible and extensible alternative
to commercial macro controllers.

<br clear="all">

---

## Key Features

<table>
  <tr>
    <td align="center" width="25%">
      <h1>8</h1>
      Mechanical switches
    </td>
    <td align="center" width="25%">
      <h1>15</h1>
      Navigation pages
    </td>
    <td align="center" width="25%">
      <h1>90</h1>
      Action slots
    </td>
    <td align="center" width="25%">
      <h1>4</h1>
      Binary LED indicators
    </td>
  </tr>
</table>

### Currently implemented

- ESP32-based hardware controller.
- Eight recycled mechanical switches.
- Six action buttons and two navigation buttons.
- Fifteen selectable pages.
- Four-bit binary page indication.
- Independent software debouncing.
- USB serial communication.
- Ninety unique action identifiers.

### Planned software features

- Customizable action assignments.
- Built-in keyboard shortcuts.
- Default browser launcher.
- Visual Studio Code launcher.
- Application launching.
- Persistent local configuration.
- POIDE Deck Studio desktop interface.

---

## Hardware & Cardboard Edition

<img align="right" src="assets/mascot/engineer.png" width="200" alt="POIDE hardware engineer">

POIDE Deck started as an experiment in hardware recycling,

electronics and programmable automation.

The first functional prototype, known as the **Cardboard Edition**,

was assembled using recovered mechanical keyboard switches,

an ESP32 development board and a handmade cardboard enclosure.

### Hardware components

| Component | Quantity |
| :--- | :---: |
| ESP32 development board | 1 |
| Recycled mechanical switches | 8 |
| Red LEDs | 4 |
| 220 Ω resistors | 4 |
| USB cable | 1 |
| Cardboard enclosure | 1 |

<br clear="all">
<div align="center">
  <img src="docs/images/cardboard-edition.jpg" width="65%" alt="Prototipo POIDE Deck Cardboard Edition">
  <p><em>POIDE Deck v0.4 — Cardboard Edition</em></p>
</div>


For wiring diagrams and GPIO assignments, see the

[Hardware Documentation](docs/hardware.md).

---

## Binary Navigation System

POIDE Deck uses four LEDs to represent the active page
as a four-bit binary number, eliminating the need for
a dedicated display.

Two mechanical switches allow users to navigate between

15 available pages.

| Page | LED 8 | LED 4 | LED 2 | LED 1 | Binary |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1  | ⚫ | ⚫ | ⚫ | 🔴 | `0001` |
| 2  | ⚫ | ⚫ | 🔴 | ⚫ | `0010` |
| 3  | ⚫ | ⚫ | 🔴 | 🔴 | `0011` |
| 4  | ⚫ | 🔴 | ⚫ | ⚫ | `0100` |
| 5  | ⚫ | 🔴 | ⚫ | 🔴 | `0101` |
| 6  | ⚫ | 🔴 | 🔴 | ⚫ | `0110` |
| 7  | ⚫ | 🔴 | 🔴 | 🔴 | `0111` |
| 8  | 🔴 | ⚫ | ⚫ | ⚫ | `1000` |
| 9  | 🔴 | ⚫ | ⚫ | 🔴 | `1001` |
| 10 | 🔴 | ⚫ | 🔴 | ⚫ | `1010` |
| 11 | 🔴 | ⚫ | 🔴 | 🔴 | `1011` |
| 12 | 🔴 | 🔴 | ⚫ | ⚫ | `1100` |
| 13 | 🔴 | 🔴 | ⚫ | 🔴 | `1101` |
| 14 | 🔴 | 🔴 | 🔴 | ⚫ | `1110` |
| 15 | 🔴 | 🔴 | 🔴 | 🔴 | `1111` |

The binary state `0000` is intentionally reserved
and is not used as a navigation page.

### Action identification

Each page contains six action slots.

The firmware calculates a unique action identifier using:

```text
Action ID = (Page - 1) × 6 + Button
```

This provides a total of:

**15 pages × 6 buttons = 90 unique action slots.**

Navigation is circular: moving forward from page 15
returns to page 1, and moving backward from page 1
returns to page 15.

---

## Software Architecture

<img align="right" src="assets/mascot/developer.png" width="200" alt="POIDE software developer">

POIDE Deck follows a modular architecture that separates
physical input detection from software action execution.

The ESP32 is responsible for detecting button presses,

managing navigation pages and transmitting action identifiers
through a USB serial connection.

The planned desktop software will interpret these events
and execute the actions assigned by the user.

<br clear="all">

### Architecture overview

```mermaid
flowchart TD
    A[POIDE Deck Hardware] --> B[USB Serial]
    B --> C[POIDE Deck Core]
    C --> D[Action Engine]
    D --> E[Application Launcher]
    D --> F[Keyboard Shortcuts]
    D --> G[Browser Launcher]
    H[POIDE Deck Studio] --> I[Local Configuration]
    I --> D
```

### Technology stack

| Layer | Technology | Status |
| :--- | :--- | :--- |
| Hardware | ESP32 | Implemented |
| Firmware | C++ / Arduino | Implemented |
| Communication | USB Serial | Implemented |
| Desktop core | Python | Planned |
| Configuration | JSON | Planned |
| Desktop interface | POIDE Deck Studio | Planned |

### Planned built-in actions

| Action | Description |
| :--- | :--- |
| Open VS Code | Launch Visual Studio Code |
| Open Browser | Launch the default web browser |
| Copy | Execute Ctrl + C |
| Paste | Execute Ctrl + V |
| Cut | Execute Ctrl + X |
| Undo | Execute Ctrl + Z |
| Open Application | Launch a configured application |
| Open URL | Open a configured website |

The architecture is designed to allow users to customize
action assignments without modifying or reflashing the firmware.

---

## Getting Started

<img align="right" src="assets/mascot/deck-user.png" width="200" alt="POIDE mascot using the Deck">

The current version of POIDE Deck provides a functional
hardware prototype and firmware.

Desktop automation software is currently under development.

### Prerequisites

- ESP32 development board.
- Arduino IDE.
- ESP32 board support package.
- USB data cable.
- Hardware assembled according to the documentation.

<br clear="all">

### 1. Clone the repository

```bash
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck
```

### 2. Assemble the hardware

Follow the wiring instructions available in the

[Hardware Documentation](docs/hardware.md).

### 3. Upload the firmware

Open the following file using Arduino IDE:

```text
firmware/poide_deck/poide_deck.ino
```

Select the appropriate ESP32 board and serial port,

then upload the firmware.

### 4. Test the device

Open the Arduino IDE Serial Monitor and configure
the baud rate to `115200`.

Press an action button to verify that the device
generates an event.

Example output:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 02 | PAGE: 1 | SW: 2
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
```

Use the navigation buttons to change pages and verify
that the LED indicators update accordingly.

For additional information, see the

[Firmware Documentation](docs/firmware.md).

---

## Repository Structure

```text
poide-deck/
├── assets/
│   ├── branding/
│   └── mascot/
├── docs/
│   ├── images/
│   ├── firmware.md
│   └── hardware.md
├── firmware/
│   └── poide_deck/
│       └── poide_deck.ino
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── README.md
└── README.es.md
```

| Directory | Purpose |
| :--- | :--- |
| `assets/branding/` | Official project visual identity |
| `assets/mascot/` | POIDE mascot illustrations |
| `docs/` | Technical documentation |
| `docs/images/` | Hardware photographs and visual references |
| `firmware/` | ESP32 firmware source code |

The repository structure will evolve as the desktop
software and additional features are implemented.

---

## Development Roadmap

<img align="right" src="assets/mascot/success.png" width="180" alt="POIDE mascot celebrating">

### Phase 01 — Hardware & Firmware

- [x] Hardware recycling and component recovery
- [x] Mechanical switch integration
- [x] Binary LED navigation system
- [x] Independent button debouncing
- [x] USB serial communication
- [x] Functional Cardboard Edition prototype

### Phase 02 — Documentation & Open Source

- [x] Public repository creation
- [x] Institutional visual identity
- [x] Official banner and logo
- [x] Mascot illustration collection
- [ ] Bilingual documentation
- [ ] Hardware and firmware documentation
- [ ] Branding usage policy
- [ ] Initial public release

<br clear="all">

### Phase 03 — POIDE Deck Core

- [ ] Python desktop core
- [ ] Serial device communication
- [ ] Event parsing and validation
- [ ] Action execution engine
- [ ] Built-in keyboard shortcuts
- [ ] Application and browser launchers
- [ ] Persistent JSON configuration

### Phase 04 — POIDE Deck Studio

- [ ] Graphical desktop interface
- [ ] Visual action assignment
- [ ] Page and button management
- [ ] Device connection management
- [ ] Configuration import and export
- [ ] User profiles

### Phase 05 — Distribution & Expansion

- [ ] Desktop application packaging
- [ ] Installation and distribution
- [ ] Automated testing
- [ ] Community feedback
- [ ] Additional built-in actions
- [ ] Extensible action architecture

---

## Troubleshooting

<img align="right" src="assets/mascot/debugger.png" width="180" alt="POIDE mascot debugging hardware">

| Problem | Possible solution |
| :--- | :--- |
| ESP32 is not detected | Check the USB cable and serial drivers |
| No serial output | Verify the selected port and 115200 baud rate |
| Button does not respond | Check wiring, GPIO assignments and solder joints |
| Unexpected button events | Inspect connections and debounce configuration |
| Incorrect LED indication | Verify LED polarity and GPIO assignments |
| Firmware upload fails | Check board selection and boot mode |

For detailed information, consult the

[Hardware Documentation](docs/hardware.md) and

[Firmware Documentation](docs/firmware.md).

<br clear="all">

## Frequently Asked Questions

<img align="right" src="assets/mascot/question.png" width="160" alt="Curious POIDE mascot">

### Why does POIDE Deck use binary LEDs?

Binary representation allows four LEDs to display

15 usable navigation pages without requiring a screen.

### Why is the enclosure made of cardboard?

The Cardboard Edition was designed as an accessible
experimental prototype using recycled materials.

### Do I need to reflash the ESP32 to change an action?

The planned desktop software will allow users to
modify action assignments without reflashing the firmware.

### Can I build my own POIDE Deck?

Yes. The project is intended to provide open-source
firmware and documentation for independent hardware builds.

### Is desktop automation currently available?

Not yet. The hardware and firmware are functional,

while the desktop software remains under development.

<br clear="all">

---

## Contributing

<img align="right" src="assets/mascot/happy.png" width="180" alt="Happy POIDE mascot">

At POIDE, we believe that building technology is also
an opportunity to learn, experiment and share knowledge.

POIDE Deck welcomes developers, students, electronics
enthusiasts, makers and anyone interested in exploring
programmable automation and hardware recycling.

Contributions may include:

- Firmware improvements.
- Software development.
- Bug reports and feature suggestions.
- Alternative hardware designs.
- Technical documentation and educational resources.
- Translations.
- Testing, experimentation and feedback.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement, test and document your changes.
4. Submit a pull request.

Contributors are encouraged to explain not only what
they changed, but also why and how it works.

Every contribution helps improve the project while
building knowledge that others can learn from,
reproduce and extend.

**Build. Learn. Document. Share.**

<br clear="all">

---


## License

POIDE Deck adopts a licensing model that encourages
open-source development and knowledge sharing.

| Resource | License or Policy |
| :--- | :--- |
| Source code | [MIT License](LICENSE) |
| Technical documentation | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Branding and visual assets | [Branding Policy](BRANDING.md) |
| AI-assisted materials | [AI Usage Declaration](AI-USAGE.md) |

All licensing permissions apply only to rights
that contributors are legally entitled to grant.

For further information, see [Project Licensing](LICENSING.md).


---

## About POIDE

<div align="center">

  <img src="assets/branding/logo-poide.png"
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
