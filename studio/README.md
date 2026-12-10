# POIDE Deck Studio

<div align="center">

  <img src="../assets/branding/banner.jpg"
       alt="POIDE Deck"
       width="100%">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Firmware-v0.4-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio_Tests-338_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_11-C38B68?style=for-the-badge">

  <p><strong>Configure. Connect. Execute.</strong></p>

</div>

---

## Overview

POIDE Deck Studio is the graphical desktop application of the
POIDE Deck project.

It enables users to configure physical action assignments, manage
persistent JSON profiles, monitor device communication and execute
desktop automation actions without manually editing configuration
files or operating the independent Core command-line interface.

Studio integrates the existing POIDE Deck Core functionality
rather than implementing a separate automation engine.

## Features

### Visual configuration

- Fifteen configurable pages.
- Ninety action slots.
- Six action switches per page.
- Visual action inspector.
- Action-specific parameter editors.
- Keyboard key and shortcut selection.
- Executable file selection.
- Native application icons and fallback presentation.
- Assignment validation and error feedback.

### Profile management

- Core-compatible JSON profiles.
- New, Open, Save, Save As and Duplicate operations.
- Unsaved-change tracking.
- Profile replacement protection.
- Existing-file overwrite confirmation.
- Application-close protection.

### Device management

- Compatible serial port discovery.
- Interactive port selection.
- Connection and disconnection controls.
- Background serial communication.
- Firmware version and readiness information.
- Physical page synchronization.
- Binary LED indicators.
- Timestamped event history.
- Recovery after unexpected device disconnection.

### Runtime execution

- Automatic execution when connected and ready.
- Background action processing.
- Independent runtime action engine.
- Bounded FIFO execution queue.
- Isolated action binding snapshots.
- Pending action cancellation.
- Structured execution results.
- Controlled application shutdown.

---

## Technology Stack

| Component | Technology |
| :--- | :--- |
| Programming language | Python 3.11 |
| Graphical framework | PySide6 6.12.1 |
| User interface | Qt Quick / QML |
| Serial communication | Core SerialManager / pyserial |
| Event processing | Core EventParser |
| Action execution | Core ActionEngine |
| Configuration format | JSON, schema version 1 |
| Background serial worker | QThread |
| Automated testing | pytest |
| Validated platform | Windows 11 |

## Component Compatibility

| Component | Version |
| :--- | :--- |
| POIDE Deck Studio | v0.1.0 |
| POIDE Deck Core | v0.1.0 |
| POIDE Deck firmware | v0.4 |
| Validated Python | 3.11.9 |
| PySide6 | 6.12.1 |

Studio requires the Core source code distributed with the
POIDE Deck repository.

The independent Core CLI does not need to be running.

---

## Installation

### Requirements

- Windows 11.
- Python 3.11.
- The complete POIDE Deck repository.
- Compatible POIDE Deck hardware for physical operation.
- Appropriate USB serial drivers.

Studio can be opened and used for profile configuration
without connecting physical hardware.

### Create the virtual environment

Execute the following commands from the repository root:

```powershell
py -3.11 -m venv studio/.venv
```

### Install dependencies

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt
```

Studio requirements include the existing Core production
dependencies and the pinned PySide6 dependency.

### Start Studio

```powershell
& .\studio\.venv\Scripts\python.exe studio/main.py
```

Standalone installers and packaged distributions are not
included in Studio v0.1.0.

---

## Quick Start

1. Launch Studio.
2. Create a new profile or open an existing JSON profile.
3. Select an editing page.
4. Select an action switch.
5. Choose an action type and configure its parameters.
6. Click Apply Action.
7. Save the profile.
8. Connect the POIDE Deck device through USB.
9. Refresh the serial port list and select the device.
10. Click Connect and wait until the firmware reaches Ready.
11. Press the corresponding physical action switch.

Physical actions execute automatically when the device
is connected and ready.

The graphical editing page is independent of the physical
device page.

Do not run Studio, Core CLI or Arduino Serial Monitor
against the same serial port simultaneously.

## Supported Actions

| Action | Identifier |
| :--- | :--- |
| Debug Log | `debug.log` |
| Keyboard Key | `keyboard.press` |
| Keyboard Shortcut | `keyboard.hotkey` |
| Launch Application | `application.launch` |
| Open Website | `browser.open` |

Studio delegates action validation and execution to Core.

See the [action catalog](../docs/actions.md) for the
underlying action contracts and supported parameters.

---

## Project Structure

```text
studio/
├── poide_studio/
│   ├── controllers/
│   ├── qml/
│   │   ├── components/
│   │   ├── panels/
│   │   ├── theme/
│   │   └── Main.qml
│   ├── __init__.py
│   ├── action_catalog.py
│   ├── application_icons.py
│   ├── core_bridge.py
│   ├── device_service.py
│   ├── runtime_service.py
│   └── serial_ports.py
├── tests/
├── main.py
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

The tree highlights the principal entry points and modules.
It is not an exhaustive inventory of every source file.

| Component | Responsibility |
| :--- | :--- |
| `main.py` | Application initialization |
| `controllers/` | Coordination between QML and Python services |
| `qml/` | Graphical interface |
| `core_bridge.py` | Core integration |
| `action_catalog.py` | Action and keyboard presentation catalogs |
| `application_icons.py` | Native executable icon presentation |
| `serial_ports.py` | Compatible port discovery |
| `device_service.py` | Background serial communication |
| `runtime_service.py` | Background action execution |
| `tests/` | Automated verification |

---

## Automated Testing

Install development dependencies:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements-dev.txt
```

Execute the complete Studio test suite:

```powershell
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests -q
```

### Final Phase 04 regression

Recorded on December 9, 2026:

| Component | Passed | Failed | Duration |
| :--- | ---: | ---: | ---: |
| Studio | 338 | 0 | 25.23 s |
| Core | 680 | 0 | 1.41 s |
| Total | 1018 | 0 | 26.64 s |

Additional verification:

- Dependency integrity: passed.
- Python compilation: passed.
- Final physical acceptance: 21/21 checks passed.

Physical acceptance results were reported by the maintainer.

These results establish acceptance within the defined
Phase 04 scope, not independent product certification.

---

## Security and Responsible Usage

Only load profiles that you trust and have reviewed.

Configured actions can interact with the host operating
system, launch applications, open websites and generate
keyboard input.

Core validates configuration structure and action parameters.

Neither Core nor Studio provides an execution sandbox,
configuration authentication or serial device authentication.

Keyboard actions operate on the currently focused application.

Avoid including personal information in shared configuration
files or diagnostic logs.

## Known Limitations

- Windows 11 is the only formally validated platform.
- Serial reconnection requires user intervention.
- External JSON changes are not automatically reloaded.
- Pending action cancellation does not interrupt an already
  running action.
- Standalone packaging and installation remain pending.
- Formal code coverage and performance benchmarks have not
  been established.

---

## Documentation

| Document | Description |
| :--- | :--- |
| [Studio User Guide](../docs/studio.md) | Graphical application usage |
| [Studio Architecture](../docs/studio-architecture.md) | Architecture and component responsibilities |
| [Studio Interface](../docs/studio-interface.md) | Graphical interface and interaction model |
| [Studio Profiles](../docs/studio-profiles.md) | Profile management and persistence |
| [Studio Device Integration](../docs/studio-device.md) | Serial communication and device synchronization |
| [Studio Runtime](../docs/studio-runtime.md) | Automatic action execution and runtime lifecycle |
| [Core Documentation](../core/README.md) | Automation engine reference |
| [Getting Started](../docs/getting-started.md) | Hardware and software setup |
| [Configuration](../docs/configuration.md) | Persistent JSON schema |
| [Action Catalog](../docs/actions.md) | Supported actions |
| [Serial Protocol](../docs/serial-protocol.md) | Device communication |
| [Testing](../docs/testing.md) | Verification and acceptance evidence |
| [Troubleshooting](../docs/troubleshooting.md) | Project diagnostics |
| [Changelog](../CHANGELOG.md) | Development history |

## Licensing

POIDE Deck Studio source code is distributed under the
project's [MIT License](../LICENSE).

See the [project licensing policy](../LICENSING.md) for
the applicable conditions governing documentation, branding
and visual assets.

---

<div align="center">

  <img src="../assets/mascot/developer.png"
       alt="POIDE software developer"
       width="160">

  <p><strong>POIDE - Building technology. Sharing knowledge.</strong></p>

  <a href="../README.md">Main Project</a> |
  <a href="../README.es.md">Espanol</a> |
  <a href="../core/README.md">Core Documentation</a>

</div>
