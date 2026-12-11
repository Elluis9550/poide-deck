
<div align="center">
  <img src="assets/branding/banner.jpg"
       alt="POIDE Deck"
       width="100%">

  <br>

  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Hardware-ESP32-C38B68?style=for-the-badge&logo=espressif&logoColor=white">
  <img src="https://img.shields.io/badge/Python-3.11-E5BA99?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Windows_11_x64-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Distribution-Windows_Installer-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Installer-33.55_MiB-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Distribution_Checks-38_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-1474_Passed-2E7D32?style=for-the-badge">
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
macro controller built from recycled hardware and powered
by a modular desktop automation engine.

The project explores how affordable electronic components
and open-source software can transform everyday physical
interactions into customizable digital automation.

Born as an experimental cardboard prototype, POIDE Deck
aims to provide an accessible and extensible alternative
to commercial macro controllers.

The project currently combines three complementary components:

- **POIDE Deck Hardware:** the physical input controller.
- **POIDE Deck Core:** the desktop automation and action
  execution engine.
- **POIDE Deck Studio:** graphical configuration and device
  management application with integrated action execution.

All three components are functional.

Studio v0.1.0 has successfully completed functional
acceptance, background operation integration, persistent
application settings, standalone packaging and Windows
installer validation.

The project has evolved from a physical experimental
prototype into an integrated desktop automation system
with an independently deployable Windows application.

The optimized Windows installer candidate occupies
approximately 33.55 MiB and does not require a separate
Python or PySide6 installation.

Public binary publication remains subject to final
release preparation.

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

### Hardware and firmware

- ESP32-based hardware controller.
- Eight recycled mechanical switches.
- Six action buttons and two navigation buttons.
- Fifteen selectable pages.
- Four-bit binary page indication.
- Independent software debouncing.
- Circular page navigation.
- USB serial communication.
- Ninety unique action identifiers.

### Desktop automation

- Modular Python desktop core.
- Automatic detection of supported USB serial candidates.
- Manual and interactive serial port selection.
- Non-blocking serial communication.
- Structured event parsing and validation.
- Extensible action execution engine.
- Individual keyboard presses.
- Multi-key keyboard shortcuts.
- Configurable application launching.
- HTTP and HTTPS website launching.
- Diagnostic logging actions.
- Persistent JSON configuration.
- Command-line interface.
- Independent demonstration modes.
- Controlled application shutdown.

### Configuration and reliability

- Up to 90 configurable action assignments.
- Partial and empty configurations supported.
- Versioned JSON configuration format.
- Structural and functional configuration validation.
- Duplicate identifier and JSON key rejection.
- All-or-nothing replacement of active action bindings.
- Atomic file replacement when saving configurations.
- Defensive copying of action parameters.
- Structured action execution results.
- Error handling and diagnostic logging.
- Automated unit and integration testing.
- Physical hardware acceptance testing.

### POIDE Deck Studio

- PySide6 / Qt Quick graphical interface.
- Visual editing of all 90 action slots.
- Executable selection and native application icons.
- JSON profiles: New, Open, Save, Save As and Duplicate.
- Unsaved-change and overwrite protection.
- Serial device discovery and connection management.
- Firmware readiness, physical page and binary LED indication.
- Timestamped event log and execution feedback.
- Automatic action execution when connected and ready.
- Editing page independent of physical navigation.

### Autonomous desktop operation

- Native Windows system tray integration.
- Background action execution.
- Single instance application protection.
- Restoration of an existing application instance.
- Unsaved profile protection during application exit.
- Orderly serial and runtime shutdown.
- Optional automatic Windows startup.
- Optional background startup.

### Persistent application preferences

- Dedicated application settings interface.
- Versioned JSON application settings.
- Atomic preference persistence.
- Independent application and profile storage.
- Empty, last-used or explicitly selected startup profiles.
- Persistent USB device identity.
- Automatic startup device connection.
- Progressive automatic reconnection.
- Intentional disconnection protection.
- Recovery after COM port reassignment.

### Windows distribution

- Standalone Windows x64 application.
- Bundled Python and Qt runtime.
- Native Windows installer generated with Inno Setup.
- Per-user installation without requiring administrative
  privileges for the default installation directory.
- English and Spanish installation languages.
- Institutional installer branding.
- Windows Start Menu integration.
- Optional desktop shortcut.
- Existing startup registration migration.
- Native uninstaller.
- Personal settings and profile preservation.
- Offline installation.
- Optimized runtime dependency collection.
- Third-party licensing materials and source support package.

### Future development

- Additional built-in action implementations.
- Further expansion of the action architecture.
- Additional physical hardware compatibility testing.
- Community feedback and contributions.
- Improved distribution and release management.
- Project-level executable signing.

---

## Hardware & Cardboard Edition

<img align="right" src="assets/mascot/engineer.png" width="200" alt="POIDE hardware engineer">

POIDE Deck started as an experiment in hardware recycling,
electronics and programmable automation.

The first functional prototype, known as the **Cardboard Edition**,
was assembled using recovered mechanical keyboard switches,
an ESP32 development board and a handmade cardboard enclosure.

The original hardware remains compatible with POIDE Deck Core
without requiring changes to its firmware or physical design.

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
  <img src="docs/images/cardboard-edition.jpg"
       width="65%"
       alt="POIDE Deck Cardboard Edition prototype">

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

| Page | Available action identifiers |
| :---: | :---: |
| 1 | 01–06 |
| 2 | 07–12 |
| 3 | 13–18 |
| ... | ... |
| 14 | 79–84 |
| 15 | 85–90 |

Navigation is circular: moving forward from page 15
returns to page 1, and moving backward from page 1
returns to page 15.

Each action identifier can be associated with a different
software behavior through the desktop configuration.

Changing an action assignment does not require reflashing
the ESP32.

---

## Software Architecture

<img align="right" src="assets/mascot/developer.png" width="200" alt="POIDE software developer">

POIDE Deck follows a modular architecture that separates
physical input detection from software action execution.

The ESP32 is responsible for detecting button presses,
managing navigation pages and transmitting action identifiers
through a USB serial connection.

POIDE Deck Core receives these messages, interprets them
as structured events, validates their contents and executes
the actions assigned by the user.

The device does not need to know which applications,
keyboard shortcuts or websites are configured.

All software action assignments are managed by the host
computer.

<br clear="all">

### Architecture overview

```mermaid
flowchart TD
    A[POIDE Deck Hardware] --> B[USB Serial]

    subgraph Core["POIDE Deck Core v0.1.0"]
        B --> C[SerialManager]
        C --> D[EventParser]
        D --> E[PoideCore]
        E --> F[ActionEngine]

        G[JSON Configuration] --> H[ConfigManager]
        H --> E

        F --> I[Diagnostic Logging]
        F --> J[Keyboard Press]
        F --> K[Keyboard Hotkey]
        F --> L[Application Launcher]
        F --> M[Browser Launcher]
    end

    J --> N[Host Operating System]
    K --> N
    L --> N
    M --> N

```

Studio reuses Core components through its own controller,
background serial communication service and execution worker.

The graphical application and standalone CLI must not access
the same serial port simultaneously.

### Architectural principles

- Separation of hardware and software responsibilities.
- Modular monolithic desktop architecture.
- Independent firmware and software versioning.
- Structured event representation.
- Explicit registration of executable action types.
- Separation of configuration validation and action execution.
- Independent configuration persistence.
- Extensibility through a common action contract.
- Testable components with simulated external dependencies.

### Technology stack

| Layer | Technology | Status |
| :--- | :--- | :--- |
| Hardware | ESP32 | Implemented |
| Firmware | C++ / Arduino | Implemented |
| Communication | USB Serial | Implemented |
| Desktop core | Python | Implemented |
| Serial communication | PySerial | Implemented |
| Event parsing | Python / Regular expressions | Implemented |
| Keyboard automation | PyAutoGUI | Implemented |
| Application launching | Python subprocess | Implemented |
| Browser launching | Python webbrowser | Implemented |
| Configuration | JSON | Implemented |
| Automated testing | pytest / unittest.mock | Implemented |
| Desktop interface | PySide6 / Qt Quick (QML) | Implemented |
| Application preferences | Versioned JSON | Implemented |
| Background operation | Qt system tray | Implemented |
| Single instance communication | QLockFile / QLocalServer / QLocalSocket | Implemented |
| Automatic recovery | Qt timers and USB identity | Implemented |
| Windows startup | Per-user Windows registry | Implemented |
| Standalone distribution | PyInstaller 6.22.3 | Implemented |
| Windows installer | Inno Setup 6.7.3 | Implemented |
| Distribution validation | Windows Sandbox | Passed |

### Platform support

| Platform | Status |
| :--- | :--- |
| Windows 11 x64 | Developed and validated |
| Windows ARM64 | Native distribution not provided |
| Windows x86 | Distribution not provided |
| Linux | Not validated; future complementary work |
| macOS | Not validated |

POIDE Deck Core was developed and tested using Python 3.11.9
on Windows 11.

Compatibility with other Python versions and operating
systems has not been formally established.

---

## Built-in Actions

POIDE Deck Core currently provides five registered action types.

| Action type | Description |
| :--- | :--- |
| `debug.log` | Write a diagnostic message to the application log |
| `keyboard.press` | Execute an individual keyboard key |
| `keyboard.hotkey` | Execute a combination of keyboard keys |
| `application.launch` | Launch a configured Windows executable |
| `browser.open` | Open an HTTP or HTTPS URL using the system browser |

These action types can be reused across the 90 available
action slots with different parameters.

### Example use cases

| Use case | Action type | Example parameters |
| :--- | :--- | :--- |
| Copy | `keyboard.hotkey` | `{"keys": ["ctrl", "c"]}` |
| Paste | `keyboard.hotkey` | `{"keys": ["ctrl", "v"]}` |
| Cut | `keyboard.hotkey` | `{"keys": ["ctrl", "x"]}` |
| Undo | `keyboard.hotkey` | `{"keys": ["ctrl", "z"]}` |
| Show desktop | `keyboard.hotkey` | `{"keys": ["win", "d"]}` |
| Volume up | `keyboard.press` | `{"key": "volumeup"}` |
| Volume down | `keyboard.press` | `{"key": "volumedown"}` |
| Open Notepad | `application.launch` | `{"path": "notepad.exe"}` |
| Open VS Code | `application.launch` | `{"path": "Code.exe"}` |
| Open GitHub | `browser.open` | `{"url": "https://github.com"}` |
| Diagnostic message | `debug.log` | `{"message": "POIDE Deck is alive!"}` |

Application launching requires the executable to be installed
and resolvable by the system, or configured using a valid
absolute executable path.

Keyboard actions interact with the currently focused
application and may depend on the operating system,
keyboard layout and application context.

Users can configure their own action assignments without
modifying the Python source code or the ESP32 firmware.

---

## Getting Started

<img align="right" src="assets/mascot/deck-user.png" width="200" alt="POIDE mascot using the Deck">

POIDE Deck currently provides a functional hardware
prototype, ESP32 firmware and a configurable desktop
automation engine.

The desktop core is distributed as Python source code
during the current development stage.

Studio supports three execution methods:

| Execution method | Intended audience |
| :--- | :--- |
| Windows installer | Regular desktop users |
| Standalone distribution | Portable execution and testing |
| Source execution | Developers and contributors |

The independent Core CLI remains available as Python
source code.

Users of the packaged Studio application do not need
to install or execute the Core CLI separately.

### Prerequisites

**Hardware:**

- ESP32 development board.
- USB data cable.
- Hardware assembled according to the documentation.
- Arduino IDE and ESP32 board support package if firmware
  installation is required.

**Packaged Studio:**

- Windows 11 x64, the validated desktop platform.
- Complete Windows installer or standalone distribution.
- Appropriate USB serial drivers when connecting hardware.

**Source development and independent Core CLI:**

- Windows 11.
- Python 3.11, with Python 3.11.9 as the validated version.
- Git.
- Appropriate USB serial drivers.

Python, Git and development tools are not required
for execution of the complete packaged Studio application.

Studio can also be used to prepare and manage profiles
without an attached physical device.

<br clear="all">

### Quick installation — POIDE Deck Studio

<div align="center">

  <img src="https://img.shields.io/badge/Installer-33.55_MiB-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-Not_Required-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Installation-Offline_Supported-E5BA99?style=for-the-badge">

  <p>
    <a href="https://github.com/Elluis9550/poide-deck/releases">
      <strong>View Project Releases</strong>
    </a>
  </p>

</div>

The Windows installer is named:

```text
POIDE-Deck-Setup.exe
```

When an appropriate public release artifact is available:

1. Obtain the installer from the project release repository.
2. Verify its SHA-256 checksum against the release information.
3. Execute the installer.
4. Select English or Spanish.
5. Review the project license.
6. Select the installation directory.
7. Optionally create a desktop shortcut.
8. Complete installation and launch Studio.

The default installation directory is:

```text
%LOCALAPPDATA%\Programs\POIDE Deck Studio\
```

The installer contains the required Python and Qt
runtime components.

Installation does not require Internet connectivity
once the complete setup executable is available.

The installer does not install USB serial drivers
or upload firmware to the ESP32.

The current installer candidate is unsigned.

Verify the artifact origin before executing it.

The release repository link does not imply that
a final public Windows installer has already
been published.

### Standalone execution

The standalone distribution can also be executed
without conventional installation.

```text
POIDE Deck Studio/
|-- POIDE Deck Studio.exe
`-- _internal/
```

Keep the executable and its internal runtime
directory together.

### First Studio session

1. Launch POIDE Deck Studio.
2. Create or open a JSON profile.
3. Configure an action using the visual editor.
4. Apply the action and save the profile.
5. Connect the programmed ESP32 using a USB data cable.
6. Select its communication port.
7. Click Connect and wait for Ready.
8. Press the corresponding physical action switch.

Application preferences are accessible through
Settings in the Studio toolbar.

Users may optionally enable Windows startup,
background startup, profile restoration, automatic
connection and automatic reconnection.

Close applications already using the device's
serial port before connecting Studio.

### Installation documentation

- [Getting Started](docs/getting-started.md)
- [Windows Installer](docs/windows-installer.md)
- [Studio Application Settings](docs/studio-settings.md)
- [Studio Background Operation](docs/studio-background.md)
- [Automatic Device Connection and Recovery](docs/device-connection.md)

### Hardware reproduction and source execution

The following numbered instructions apply to hardware
reproduction, firmware development and execution
from the project source code.

They are not required to install an already packaged
Studio distribution.

### 1. Clone the repository

```powershell
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck
```

### 2. Assemble the hardware

Follow the wiring instructions available in the
[Hardware Documentation](docs/hardware.md).

If you already have a functional POIDE Deck v0.4 device,
you can continue to the desktop software installation.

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

Close the Serial Monitor before starting POIDE Deck Core
to avoid serial port access conflicts.

For additional information, see the
[Firmware Documentation](docs/firmware.md).

### 5. Install POIDE Deck Core

From the repository root:

```powershell
cd core

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

The desktop core uses the following external dependencies:

- PySerial.
- PyAutoGUI.

### 6. Connect and test POIDE Deck

Connect the ESP32 using a USB data cable.

Run the diagnostic demonstration:

```powershell
python main.py --demo
```

The application automatically searches for supported
USB serial candidates.

If necessary, specify the port manually:

```powershell
python main.py --demo --port COM5
```

Replace `COM5` with the serial port assigned to your device.

Press the first action button on page 1 to execute
the demonstration action.

Example application output:

```text
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Press `Ctrl+C` in the terminal to stop Core.

### 7. Create a personal configuration

POIDE Deck includes a public configuration template.

From the `core/` directory:

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

This command creates a personal configuration without
overwriting an existing one.

Start POIDE Deck Core:

```powershell
python main.py
```

Core automatically loads `config/config.json` when it exists.

If the file does not exist, Core starts without configured
action assignments.

### 8. Explore the example configuration

You can also load the public template directly:

```powershell
python main.py --config config/config.example.json
```

The template provides the following action assignments:

| Page | Switch | Action ID | Behavior |
| :---: | :---: | :---: | :--- |
| 1 | SW1 | 01 | Open Notepad |
| 1 | SW2 | 02 | Copy |
| 1 | SW3 | 03 | Paste |
| 1 | SW4 | 04 | Open the POIDE Deck repository |
| 1 | SW5 | 05 | Decrease volume |
| 1 | SW6 | 06 | Increase volume |
| 15 | SW6 | 90 | Diagnostic logging |

The remaining 83 action slots are unassigned.

For additional instructions, see:

- [Getting Started Guide](docs/getting-started.md).
- [POIDE Deck Core Documentation](core/README.md).
- [Serial Protocol Documentation](docs/serial-protocol.md).

---

### 9. Run POIDE Deck Studio from source

This procedure is intended for developers and
contributors using the Python development environment.

From the repository root:

```powershell
py -3.11 -m venv studio/.venv
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt
& .\studio\.venv\Scripts\python.exe studio/main.py
```

Configure an action in the inspector and apply it. Save or
open a JSON profile using the toolbar. Refresh the port list,
select the device, click Connect and wait for Ready.

Physical action switches execute assigned actions automatically
once the device is ready. The editing page does not change
the physical page.

Close Core CLI or Arduino Serial Monitor before connecting
Studio to the same port.

---

## Persistent JSON Configuration

POIDE Deck Core separates action assignments from
the application source code.

Configurations are stored as JSON documents using
a versioned schema.

### Example configuration

```json
{
    "schema_version": 1,
    "name": "My POIDE Workspace",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "c"]
            }
        },
        {
            "action_id": 2,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "v"]
            }
        },
        {
            "action_id": 3,
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe",
                "args": []
            }
        },
        {
            "action_id": 4,
            "action_type": "browser.open",
            "parameters": {
                "url": "https://github.com"
            }
        }
    ]
}
```

### Configuration files

| File | Purpose |
| :--- | :--- |
| `core/config/config.example.json` | Public configuration template |
| `core/config/config.json` | Personal local configuration |

The personal configuration is excluded from Git through
the repository's `.gitignore` rules.

Users can also create and load separate configuration files.

### Configuration behavior

- The current schema version is `1`.
- Action identifiers must be integers between 1 and 90.
- Each identifier can have only one assignment.
- Empty and partial configurations are supported.
- Action types must be registered in the execution engine.
- Action parameters must pass structural and functional validation.
- Invalid configurations are rejected before serial communication starts.
- Actions are not executed when a configuration is loaded.
- Configuration changes require restarting Core or explicitly
  loading the configuration through its Python interface.

POIDE Deck Core includes an atomic configuration-saving
mechanism for programmatic use.

Studio provides visual editing and saving of Core-compatible JSON
profiles. Applied assignments take effect without restarting Studio.

> **Security note:** Only load configurations that you
> created or reviewed. A valid configuration can launch
> applications, open websites and send keyboard input
> to the host operating system. Configuration validation
> does not constitute a security sandbox.

---

## Command-Line Interface

POIDE Deck Core currently operates through a
command-line interface.

All commands below are executed from the `core/` directory.

| Command | Description |
| :--- | :--- |
| `python main.py` | Load the default configuration |
| `python main.py --config PATH` | Load a custom configuration |
| `python main.py --port COM5` | Manually select a serial port |
| `python main.py --demo` | Run the diagnostic demonstration |
| `python main.py --demo-keyboard` | Run the keyboard demonstration |
| `python main.py --demo-launcher` | Run the application and browser demonstration |
| `python main.py --help` | Display available arguments |

Custom configurations and demonstration modes are
mutually exclusive.

The `--port` argument can be combined with any of
these execution modes.

Demonstration modes ignore the default configuration
and use temporary action assignments.

To stop the application, press `Ctrl+C` in its terminal.

---

## Repository Structure

```text
poide-deck/
├── assets/
│   ├── branding/
│   └── mascot/
├── core/
│   ├── config/
│   │   └── config.example.json
│   ├── poide_core/
│   │   ├── actions/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── debug.py
│   │   │   ├── keyboard.py
│   │   │   └── launcher.py
│   │   ├── __init__.py
│   │   ├── action_engine.py
│   │   ├── action_models.py
│   │   ├── config_manager.py
│   │   ├── config_models.py
│   │   ├── core.py
│   │   ├── event_parser.py
│   │   ├── events.py
│   │   └── serial_manager.py
│   ├── tests/
│   ├── main.py
│   ├── README.md
│   ├── requirements.txt
│   └── requirements-dev.txt
├── docs/
│   ├── images/
│   ├── firmware.md
│   ├── getting-started.md
│   ├── hardware.md
│   ├── serial-protocol.md
│   ├── studio-background.md
│   ├── studio-settings.md
│   ├── device-connection.md
│   ├── distribution.md
│   ├── windows-installer.md
│   ├── distribution-validation.md
│   └── Additional technical documentation
├── studio/
│   ├── poide_studio/
│   ├── tests/
│   ├── main.py
│   ├── pytest.ini
│   ├── poide-deck-studio.spec
│   ├── windows_version_info.txt
│   ├── requirements.txt
│   ├── requirements-build.txt
│   └── requirements-dev.txt
├── installer/
│   ├── assets/
│   └── poide-deck.iss
├── licenses/
│   ├── qt/
│   ├── THIRD-PARTY-NOTICES.md
│   ├── QT-LGPL-COMPLIANCE.md
│   └── Upstream licensing resources
├── firmware/
│   └── poide_deck/
│       └── poide_deck.ino
├── .gitignore
├── AI-USAGE.md
├── BRANDING.md
├── CHANGELOG.md
├── LICENSE
├── LICENSING.md
├── README.md
└── README.es.md
```

| Directory | Purpose |
| :--- | :--- |
| `assets/branding/` | Official project visual identity |
| `assets/mascot/` | POIDE mascot illustrations |
| `core/` | Desktop automation software |
| `core/config/` | Local configuration files and public template |
| `core/poide_core/` | Desktop core implementation |
| `core/poide_core/actions/` | Built-in action implementations |
| `core/tests/` | Automated unit and integration tests |
| `studio/` | Graphical application, services and automated tests |
| `studio/poide-deck-studio.spec` | Standalone distribution specification |
| `studio/windows_version_info.txt` | Windows executable metadata |
| `studio/requirements-build.txt` | Dependencies required for standalone application generation |
| `installer/` | Windows installation configuration and branding resources |
| `installer/poide-deck.iss` | Inno Setup installation and lifecycle specification |
| `licenses/` | Third-party licensing, attributions and source availability documentation |
| `docs/` | Technical documentation |
| `docs/images/` | Hardware photographs and visual references |
| `firmware/` | ESP32 firmware source code |

Local virtual environments, Python caches, test caches,
generated build outputs, generated distribution artifacts
and the default personal configuration are excluded from
the public repository.

Application preferences and personal Studio profiles
are maintained independently of distribution files.

The repository structure will continue to evolve in later phases.

---

## Testing & Validation

POIDE Deck follows an incremental development process
supported by manual verification, automated testing and
physical hardware acceptance testing.

Each desktop core milestone was implemented and validated
before proceeding to the next development stage.

### Automated test suite

<table>
  <tr>
    <td align="center" width="25%">
      <h1>680</h1>
      Automated tests passed
    </td>
    <td align="center" width="25%">
      <h1>0</h1>
      Failures in final run
    </td>
    <td align="center" width="25%">
      <h1>7/7</h1>
      Core milestones
    </td>
    <td align="center" width="25%">
      <h1>25/25</h1>
      Final hardware acceptance checks
    </td>
  </tr>
</table>

### Phase 03 test progression

| Milestone | New tests | Cumulative tests |
| :--- | ---: | ---: |
| Python desktop core | 4 | 4 |
| Serial device communication | 15 | 19 |
| Event parsing and validation | 150 | 169 |
| Action execution engine | 94 | 263 |
| Built-in keyboard shortcuts | 107 | 370 |
| Application and browser launchers | 143 | 513 |
| Persistent JSON configuration | 167 | 680 |

### Running the tests

From the `core/` directory, using the configured
Python virtual environment:

```powershell
python -m pip install -r requirements-dev.txt

python -m pytest -q
```

Recorded final regression result:

```text
680 passed in 1.49s
```

**Validation date:** November 30, 2026.

**Environment:** Windows 11, Python 3.11.9.

### Studio testing

The Phase 04 Studio regression recorded 338 passing
tests on December 9, 2026.

Phase 05 expanded this baseline to 794 Studio tests
while preserving the 680-test Core baseline.

Combined Phase 05 regression baseline:
**1474 passing tests**.

From the repository root, using the Studio virtual environment:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements-dev.txt
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests -q
```

Physical verification covered the five built-in action types,
page navigation, profile changes, disconnection and recovery.

Final Phase 04 acceptance was completed successfully:

- Core: 680/680 automated tests passed.
- Studio: 338/338 automated tests passed.
- Combined baseline: 1018/1018 automated tests passed.
- Final physical acceptance: 21/21 checks passed.
- Dependency and Python compilation checks passed.

### Phase 05 regression progression

| Milestone | Studio tests | Core tests | Combined |
| :--- | ---: | ---: | ---: |
| Phase 04 baseline | 338 | 680 | 1018 |
| Background operation | 391 | 680 | 1071 |
| Application settings and session persistence | 683 | 680 | 1363 |
| Standalone packaging | 727 | 680 | 1407 |
| Windows installer | 794 | 680 | 1474 |

The previous Phase 04 results are preserved above
as historical development evidence.

### Distribution validation

<table>
  <tr>
    <td align="center" width="25%">
      <h1>1474</h1>
      Automated regression tests
    </td>
    <td align="center" width="25%">
      <h1>38/38</h1>
      Distribution checks passed
    </td>
    <td align="center" width="25%">
      <h1>33.55 MiB</h1>
      Optimized installer
    </td>
    <td align="center" width="25%">
      <h1>70.91%</h1>
      Installer size reduction
    </td>
  </tr>
</table>

| Validation group | Result |
| :--- | ---: |
| Original Windows Sandbox installation | 15/15 |
| Minimal standalone distribution | 11/11 |
| Graphics rendering compatibility | 2/2 |
| Optimized Windows Sandbox installation | 10/10 |
| **Total** | **38/38** |

Both original and optimized installer candidates
were successfully evaluated using isolated Windows
environments.

Offline installation was verified without requiring
separate installations of Python or PySide6.

The optimized distribution also passed Windows Sandbox
validation with virtual GPU acceleration disabled.

### Distribution optimization

| Metric | Original | Optimized candidate | Reduction |
| :--- | ---: | ---: | ---: |
| Standalone distribution | 427.54 MiB | 137.47 MiB | 67.85% |
| Windows installer | 115.32 MiB | 33.55 MiB | 70.91% |
| Installer compilation | 80.24 s | 22.28 s | 72.23% |

The optimization preserves the tested Studio functionality
while excluding unnecessary Python dependencies, Qt modules,
native plugins and the legacy software OpenGL renderer.

The recorded measurements describe the inspected release
candidate and may change during final artifact preparation.

All validation results were reported by the project
maintainer within the documented test environments.

See [Distribution Validation](docs/distribution-validation.md)
for detailed evidence, artifact hashes, runtime inventories,
source collection and release publication considerations.

### Physical hardware validation

The desktop core was validated using the original
POIDE Deck v0.4 Cardboard Edition prototype.

Physical acceptance checks included:

- Device detection and serial communication.
- Firmware event reception and interpretation.
- Page navigation and binary LED indication.
- Individual keyboard presses and keyboard shortcuts.
- Application and browser launching.
- Persistent configuration loading.
- Configuration changes between executions.
- Rejection of invalid configurations.
- Controlled shutdown.
- Physical disconnection and recovery through a new session.

The final configuration milestone passed 25 out of 25
physical acceptance checks, as reported by the project
maintainer.

Automated tests use simulated serial connections and
external operating system interactions where appropriate.

The reported results do not represent independent
certification, formal performance benchmarking or
complete code coverage.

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
- [x] Bilingual documentation
- [x] Hardware and firmware documentation
- [x] Branding usage policy
- [x] Initial public release

<br clear="all">

### Phase 03 — POIDE Deck Core

- [x] Python desktop core
- [x] Serial device communication
- [x] Event parsing and validation
- [x] Action execution engine
- [x] Built-in keyboard shortcuts
- [x] Application and browser launchers
- [x] Persistent JSON configuration


### Phase 04 — POIDE Deck Studio

- [x] Graphical user interface
- [x] Visual action assignment
- [x] Persistent configuration and profile management
- [x] Device connection and serial integration
- [x] Runtime action execution
- [x] Final integration and release


### Phase 05 — Distribution & Expansion

- [x] Background operation and system tray integration
- [x] Application settings and session persistence
- [x] Standalone application packaging
- [x] Windows installer
- [x] Distribution validation
- [x] Technical documentation

**Status:** Completed.

### Current development status

| Phase | Status |
| :--- | :--- |
| Phase 01 — Hardware & Firmware | Completed |
| Phase 02 — Documentation & Open Source | Completed |
| Phase 03 — POIDE Deck Core | Completed |
| Phase 04 — POIDE Deck Studio | Completed |
| Phase 05 — Distribution & Expansion | Completed |

### Roadmap Evolution

The development roadmap was revised on December 10, 2026,
following the completion of POIDE Deck Studio v0.1.0.

Several objectives originally planned for Phase 05 were
introduced during earlier development phases, including
automated testing and action extensibility.

Phase 05 established autonomous desktop operation,
persistent application settings, standalone packaging
and native Windows distribution.

The implementation and functional distribution validation
milestones have been completed.

Documentation closure and final release preparation
remain separate from the completed implementation work.

Public binary distribution remains subject to finalized
artifact preparation and applicable third-party
redistribution requirements.

Additional actions and further extensibility remain
planned for subsequent development phases.

Community feedback continues throughout project development.

---

## Known Limitations

POIDE Deck remains an experimental open-source project
under active development.

Current limitations include:

- Windows 11 x64 is the validated desktop distribution platform.
- Independent Core CLI execution requires a Python environment.
- Packaged Studio does not require an external Python installation.
- Native Windows ARM64 and x86 distributions are not provided.
- The Studio executable and installer are currently unsigned.
- Compatible USB serial drivers must be available independently.
- Testing on a second independent physical Windows computer
  has not yet been performed.
- Windows Sandbox validation does not establish physical USB
  compatibility across additional computers.
- Core CLI requires manual serial reconnection.
- Studio supports automatic recovery when enabled, but reliable
  identity-based recovery depends on usable USB metadata.
- Ambiguous USB device identities require manual selection.
- No automatic application update service.
- Final public binary redistribution review remains pending.
- USB serial candidate detection does not authenticate the device.
- Core CLI executes actions synchronously; Studio uses a
  background execution worker and bounded queue.
- No automatic reload of externally modified JSON files.
- No configuration schema migration mechanism.
- No built-in configuration signing or encryption.
- No action execution sandbox.
- No formal code coverage measurement.
- No formal performance or stress testing.

Application launch results and keyboard interactions may
depend on the operating system environment.

Atomic configuration replacement reduces the risk of
partially written files but does not guarantee absolute
durability during power loss or concurrent modifications.

These limitations will be evaluated as the project
continues to evolve.

---

## Troubleshooting

<img align="right" src="assets/mascot/debugger.png" width="180" alt="POIDE mascot debugging hardware">

### Hardware and firmware

| Problem | Possible solution |
| :--- | :--- |
| ESP32 is not detected | Check the USB cable and serial drivers |
| No serial output | Verify the selected port and 115200 baud rate |
| Button does not respond | Check wiring, GPIO assignments and solder joints |
| Unexpected button events | Inspect connections and debounce configuration |
| Incorrect LED indication | Verify LED polarity and GPIO assignments |
| Firmware upload fails | Check board selection and boot mode |

### Desktop software

| Problem | Possible solution |
| :--- | :--- |
| Python is not available during source execution | Install Python and verify its PATH configuration |
| Missing Python dependencies | Activate the virtual environment and install requirements |
| No supported device detected | Check the connection or specify `--port` manually |
| Serial port access denied | Close Arduino Serial Monitor and other serial applications |
| Configuration error | Verify JSON syntax, schema version and action parameters |
| Action is unassigned | Add a binding for the corresponding action identifier |
| Application cannot be launched | Verify the executable path or system availability |
| Keyboard shortcut does not work | Check the focused application and keyboard context |
| Device disconnected | Studio: check automatic reconnection or reconnect manually; Core CLI: reconnect and restart |
| Studio window disappears | Check the Windows system tray |
| Serial port remains occupied after closing Studio | Use Exit from the system tray to terminate Studio completely |
| Automatic device connection is skipped | Review startup profile recovery, settings validity and preferred device identity |
| Preferred device cannot be selected | Check USB identity availability and ambiguity |
| Windows starts an unexpected Studio version | Inspect the Windows startup registration |
| Standalone executable fails when moved | Ensure the complete internal runtime directory is present |
| Installer checksum does not match | Do not execute the artifact; verify the download source |
| Keyboard automation failsafe triggered | Move the cursor away from the screen corner and retry |

For detailed information, consult the:

- [Hardware Documentation](docs/hardware.md).
- [Firmware Documentation](docs/firmware.md).
- [Getting Started Guide](docs/getting-started.md).
- [Core Documentation](core/README.md).

<br clear="all">

---

## Frequently Asked Questions

<img align="right" src="assets/mascot/question.png" width="160" alt="Curious POIDE mascot">

### Why does POIDE Deck use binary LEDs?

Binary representation allows four LEDs to display
15 usable navigation pages without requiring a screen.

### Why is the enclosure made of cardboard?

The Cardboard Edition was designed as an accessible
experimental prototype using recycled materials.

### Do I need to reflash the ESP32 to change an action?

No. Action assignments are managed by POIDE Deck Core
through local JSON configuration files.

The ESP32 only transmits physical input events and
action identifiers.

### Can I build my own POIDE Deck?

Yes. The project provides open-source firmware,
desktop software and documentation for independent
hardware builds.

### Is desktop automation currently available?

Yes. POIDE Deck Core v0.1.0 supports keyboard actions,
application launching, browser launching, diagnostic
logging and persistent JSON configuration.

### Does POIDE Deck have a graphical interface?

Yes. Studio v0.1.0 supports visual configuration of all 90 slots,
JSON profiles, device connection and physical action execution.
Core retains its independent command-line interface.

### Do I need Python to use Studio?

No, not when using the complete packaged Windows
distribution.

The standalone application and Windows installer
include the required Python and Qt runtime resources.

Python remains necessary for source development and
independent Core CLI execution.

### Can Studio run without keeping its window open?

Yes. Studio supports native Windows system tray
integration and background action execution.

When the system tray is available, closing the
main window hides the application.

Use Exit from the system tray to terminate Studio
completely.

### Can Studio start automatically with Windows?

Yes. Windows startup and background startup are
available through application preferences.

Both are disabled by default in a clean settings
environment.

### Does Studio reconnect automatically?

Studio supports configurable automatic reconnection
after unexpected serial disconnection.

Recovery respects the preferred persistent USB
identity and avoids ambiguous device selection.

Intentional disconnection suppresses automatic recovery.

The independent Core CLI does not provide automatic
reconnection.

### Will uninstalling Studio delete my profiles?

The standard Windows uninstaller preserves the
dedicated application settings directory and
personal profiles stored outside the installation
directory.

Maintaining independent backups of important
profiles is recommended.

### Can I configure all 90 action slots?

Yes. The JSON configuration format supports up to
90 unique action assignments.

Users can also leave any number of slots unassigned.

### Does POIDE Deck support Linux or macOS?

Windows 11 is currently the only validated platform.

Linux compatibility is considered future complementary
work. macOS compatibility has not been validated.

### Does POIDE Deck require an internet connection?

The core serial communication, keyboard automation,
local application launching and configuration mechanisms
operate locally.

The complete Windows installer supports offline installation.

Internet access may be required to obtain application
artifacts, install source development dependencies
or execute actions involving online resources.

### Can I create my own action types?

Yes. The action engine provides a common BaseAction
contract that developers can extend with additional
implementations.

New action types require Python development and explicit
registration in the application.

Dynamic third-party plugin loading is not currently
implemented.

### Are configurations from other users safe?

Not necessarily. Configurations can define actions
that launch programs, send keyboard input or open websites.

Only use configurations that you trust and have reviewed.

<br clear="all">

---

## Documentation

| Document | Description |
| :--- | :--- |
| [Getting Started](docs/getting-started.md) | Installation and initial setup |
| [Hardware Documentation](docs/hardware.md) | Components, wiring and GPIO assignments |
| [Firmware Documentation](docs/firmware.md) | Firmware implementation and behavior |
| [Serial Protocol](docs/serial-protocol.md) | Communication format and device events |
| [POIDE Deck Core](core/README.md) | Desktop software documentation |
| [Changelog](CHANGELOG.md) | Project development history |
| [AI Usage Declaration](AI-USAGE.md) | Transparency regarding AI-assisted development |
| [Project Licensing](LICENSING.md) | Licensing scope and conditions |
| [Branding Policy](BRANDING.md) | Project identity and branding guidelines |


### Studio Technical Documentation

| Document | Description |
| :--- | :--- |
| [POIDE Deck Studio](studio/README.md) | Studio application overview and development setup |
| [Studio User Guide](docs/studio.md) | Graphical configuration and daily operation |
| [Studio Architecture](docs/studio-architecture.md) | Application architecture and Core integration |
| [Studio Interface](docs/studio-interface.md) | Graphical interface and interaction model |
| [Studio Profiles](docs/studio-profiles.md) | Profile management and persistent configuration |
| [Studio Device Integration](docs/studio-device.md) | Serial connection and physical device synchronization |
| [Studio Runtime](docs/studio-runtime.md) | Automatic action execution and runtime lifecycle |
| [Studio Background Operation](docs/studio-background.md) | System tray integration and application lifecycle |
| [Studio Application Settings](docs/studio-settings.md) | Persistent preferences and startup configuration |
| [Automatic Device Connection and Recovery](docs/device-connection.md) | Persistent USB identity, automatic connection and progressive recovery |
| [Testing & Quality Assurance](docs/testing.md) | Automated testing and physical acceptance |
| [Troubleshooting](docs/troubleshooting.md) | Diagnostic procedures and recovery strategies |

### Distribution and Installation Documentation

| Document | Description |
| :--- | :--- |
| [Windows Application Distribution](docs/distribution.md) | PyInstaller packaging, runtime resources and dependency optimization |
| [Windows Installer](docs/windows-installer.md) | Native installation, startup migration and uninstallation |
| [Distribution Validation](docs/distribution-validation.md) | Clean environment testing, optimization metrics and artifact verification |
| [Third-Party Notices](licenses/THIRD-PARTY-NOTICES.md) | Third-party runtime and distribution component notices |
| [Qt LGPL Compliance](licenses/QT-LGPL-COMPLIANCE.md) | Source availability and library replacement documentation |

### Core Technical Documentation

The following documents provide detailed technical
and operational references for POIDE Deck Core v0.1.0.

| Document | Description |
| :--- | :--- |
| [Core Architecture](docs/core-architecture.md) | Software architecture, component responsibilities, design decisions and internal execution flow. |
| [Persistent Configuration](docs/configuration.md) | JSON schema, configuration validation, persistence and action binding management. |
| [Action Engine & Built-in Actions](docs/actions.md) | Built-in action catalog, parameter contracts, execution behavior and extensibility. |
| [Command-Line Interface](docs/cli.md) | Available arguments, execution modes, serial port selection and application lifecycle. |
| [Testing & Quality Assurance](docs/testing.md) | Automated testing, regression results, physical acceptance and validation methodology. |
| [Troubleshooting](docs/troubleshooting.md) | Diagnostic procedures, known limitations, development incidents and recovery strategies. |

These documents describe the implementation completed
during Phase 03 — POIDE Deck Core.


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
- Desktop software development.
- New action implementations.
- Automated tests and regression testing.
- Bug reports and feature suggestions.
- Alternative hardware designs.
- Technical documentation and educational resources.
- Translations.
- Testing, experimentation and feedback.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement, test and document your changes.
4. Run the relevant automated tests.
5. Submit a pull request.

Contributors are encouraged to explain not only what
they changed, but also why and how it works.

Software contributions should preserve the separation
between hardware communication, event parsing,
configuration management and action execution.

Contributors should also avoid publishing personal
configuration files, private executable paths or
sensitive local information.

Every contribution helps improve the project while
building knowledge that others can learn from,
reproduce and extend.

**Build. Learn. Document. Share.**

<br clear="all">

---

## AI-Assisted Development

POIDE Deck is developed through a collaborative process
involving the project maintainer and artificial
intelligence tools.

AI tools have been used to assist with:

- Software architecture proposals.
- Firmware and desktop code generation.
- Test design and implementation.
- Technical explanations.
- Documentation and translations.
- Visual asset generation.
- Troubleshooting and development support.

The project maintainer defines the project direction,
approves technical decisions, integrates implementations,
assembles the hardware and performs local software and
physical hardware validation.

AI-generated and AI-assisted materials are documented
according to the project's transparency policies.

AI assistance does not constitute independent
certification of software quality, security or authorship.

For more information, see the
[AI Usage Declaration](AI-USAGE.md).

---

## License

POIDE Deck adopts a licensing model that encourages
open-source development and knowledge sharing.

| Resource | License or Policy |
| :--- | :--- |
| Firmware and desktop source code | [MIT License](LICENSE) |
| Technical documentation | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Branding and visual assets | [Branding Policy](BRANDING.md) |
| AI-assisted materials | [AI Usage Declaration](AI-USAGE.md) |

All licensing permissions apply only to rights
that contributors are legally entitled to grant.

Third-party dependencies remain subject to their
respective licenses.

The packaged Windows distribution includes independently
licensed Python, Qt and other runtime components.

Third-party licensing materials are maintained separately
from the project's original MIT-licensed source code.

The distribution uses a one-directory layout that
retains separate Qt runtime libraries.

Upstream attribution documents, collected source materials,
software bills of materials and library replacement
instructions are documented in:

- [Third-Party Notices](licenses/THIRD-PARTY-NOTICES.md).
- [Qt LGPL Compliance](licenses/QT-LGPL-COMPLIANCE.md).

Technical distribution acceptance does not independently
establish final legal redistribution compliance.

For further information, see
[Project Licensing](LICENSING.md).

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
