
<div align="center">

  <img src="../assets/branding/banner.jpg"
       alt="POIDE Deck"
       width="100%">

  <h1>POIDE Deck Core</h1>

  <p>
    Modular desktop automation engine for POIDE Deck.
  </p>

  <img src="https://img.shields.io/badge/Version-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.11-E5BA99?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Windows_11-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-680_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-E5BA99?style=for-the-badge">

  <p>
    <strong>English</strong> |
    <a href="README.es.md">Español</a> |
    <a href="../README.md">Main Project</a>
  </p>

</div>

---

## Overview

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

**POIDE Deck Core** is the desktop automation engine
responsible for transforming physical input events from
POIDE Deck into configurable software actions.

It establishes communication with the ESP32, validates
incoming events, resolves action assignments and executes
the corresponding behaviors on the host operating system.

Core is implemented as a modular Python application
and operates independently of the planned POIDE Deck
Studio graphical interface.

Action assignments are stored locally using JSON,
allowing users to customize the device without modifying
the Python source code or reflashing the firmware.

<br clear="all">

| Property | Value |
| :--- | :--- |
| Core version | 0.1.0 |
| Reference firmware | v0.4 — Cardboard Edition |
| Validated operating system | Windows 11 |
| Validated Python version | 3.11.9 |
| Architecture | Modular monolith |
| User interface | Command-line interface |
| Communication | USB Serial |
| Configuration | JSON, schema version 1 |
| Action capacity | 90 assignments |
| Built-in action types | 5 |
| Automated tests | 680 passed |

---

## Features

- Automatic detection of supported serial candidates.
- Manual and interactive serial port selection.
- Non-blocking serial communication.
- Structured event parsing and validation.
- Extensible action execution engine.
- Individual keyboard presses and keyboard shortcuts.
- Application and browser launching.
- Diagnostic logging.
- Persistent JSON configurations.
- Structural and functional configuration validation.
- All-or-nothing replacement of active action bindings.
- Atomic configuration file replacement.
- Independent demonstration modes.
- Structured execution results and error handling.
- Automated unit and integration testing.

---

## Requirements

### System requirements

- Windows 11.
- Python 3.11, with version 3.11.9 validated.
- Git for cloning the repository.
- Appropriate USB serial drivers.
- A compatible POIDE Deck device with firmware v0.4.
- A USB data cable.

Hardware is not required to run the automated test suite.

Linux and macOS have not been validated.

### Dependencies

| Dependency | Purpose |
| :--- | :--- |
| PySerial | Serial device communication |
| PyAutoGUI | Keyboard automation |
| pytest | Automated testing and development |

Production dependencies are defined in
`requirements.txt`.

Development dependencies are defined in
`requirements-dev.txt`, which includes the production
requirements.

Dependency versions are not currently pinned.

---

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck/core
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install production dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Verify the installation

```powershell
python main.py --help
```

Expected usage:

```text
usage: main.py [-h] [--port PORT]
               [--config CONFIG | --demo |
                --demo-keyboard | --demo-launcher]
```

All subsequent commands in this document assume
that the working directory is `core/`.

---

## Quick Start

<img align="right" src="../assets/mascot/deck-user.png"
     width="180" alt="POIDE mascot using the Deck">

Connect POIDE Deck to the computer using a USB data cable.

Close Arduino Serial Monitor and any other application
that may be using the device's serial port.

Start the diagnostic demonstration:

```powershell
python main.py --demo
```

Core automatically searches for supported USB serial
candidates.

Press SW1 on page 1.

Expected action output:

```text
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Press `Ctrl+C` in the terminal to stop Core.

If automatic detection is unavailable, specify the
serial port manually:

```powershell
python main.py --demo --port COM5
```

Replace `COM5` with the port assigned to your device.

<br clear="all">

---

## Serial Communication

The reference Cardboard Edition uses a Silicon Labs
CP210x USB-to-UART bridge.

| Parameter | Value |
| :--- | :--- |
| Transport | USB Serial |
| Baud rate | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Read timeout | 0 |
| Encoding | UTF-8 |
| Message delimiter | LF |
| Candidate VID | `0x10C4` |
| Candidate PID | `0xEA60` |
| Idle polling delay | 10 ms |

Core automatically selects the port when exactly one
supported candidate is detected.

When multiple candidates are detected, Core provides
interactive port selection.

VID and PID matching identifies candidate USB serial
devices. It does not authenticate the connected firmware.

Example action event:

```text
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

For the complete message format, see the
[Serial Protocol Documentation](../docs/serial-protocol.md).

---

## Command-Line Interface

| Argument | Description |
| :--- | :--- |
| `--port PORT` | Manually specify the serial port |
| `--config PATH` | Load a custom JSON configuration |
| `--demo` | Enable diagnostic demonstration actions |
| `--demo-keyboard` | Enable keyboard demonstration actions |
| `--demo-launcher` | Enable application and browser demonstrations |
| `--help` | Display available arguments |

### Default execution

```powershell
python main.py
```

Core loads `config/config.json` when the file exists.

If the default file does not exist, Core starts without
action assignments.

If the file exists but is invalid, startup is rejected
before serial communication begins.

### Custom configuration

```powershell
python main.py --config config/config.example.json
```

A custom configuration must exist and pass both
structural and functional validation.

### Custom configuration with manual port selection

```powershell
python main.py --config config/config.example.json --port COM5
```

The `--config` argument and all demonstration modes
are mutually exclusive.

The `--port` argument can be combined with any
execution mode.

### Exit codes

| Code | Meaning |
| ---: | :--- |
| 0 | Normal application termination |
| 1 | Configuration, serial or unexpected application error |
| 2 | Invalid command-line arguments |

An individual action failure does not necessarily
terminate Core.

The application can also terminate normally when no
serial device is available.

---

## Demonstration Modes

Demonstration modes use temporary in-memory assignments
and ignore the default personal configuration.

They do not modify persistent configuration files.

### Diagnostic demonstration

```powershell
python main.py --demo
```

| ID | Page | Switch | Behavior |
| ---: | ---: | :---: | :--- |
| 1 | 1 | SW1 | Hello from POIDE Deck! |
| 2 | 1 | SW2 | Second action executed! |
| 90 | 15 | SW6 | POIDE Deck is alive! |

### Keyboard demonstration

```powershell
python main.py --demo-keyboard
```

| ID | Switch | Behavior |
| ---: | :---: | :--- |
| 1 | SW1 | Ctrl+A |
| 2 | SW2 | Ctrl+C |
| 3 | SW3 | Ctrl+V |
| 4 | SW4 | Enter |
| 5 | SW5 | Volume down |
| 6 | SW6 | Volume up |

Use a test application such as Notepad to verify
keyboard shortcuts safely.

### Application and browser demonstration

```powershell
python main.py --demo-launcher
```

| ID | Switch | Behavior |
| ---: | :---: | :--- |
| 1 | SW1 | Open Notepad |
| 2 | SW2 | Open Calculator |
| 3 | SW3 | Open File Explorer |
| 4 | SW4 | Open GitHub |
| 5 | SW5 | Open the POIDE Deck repository |
| 6 | SW6 | Open the POIDE Instagram page |

Required executables must be available on the system.

All unlisted action identifiers remain unassigned.

---

## Built-in Actions

Core registers five action implementations during
initialization.

Registering an action type does not automatically
assign it to a physical button.

| Action type | Parameters |
| :--- | :--- |
| `debug.log` | `message` |
| `keyboard.press` | `key` |
| `keyboard.hotkey` | `keys` |
| `application.launch` | `path`, optional `args` |
| `browser.open` | `url` |

### Diagnostic logging

```json
{
    "message": "POIDE Deck is alive!"
}
```

Action type: `debug.log`.

Writes a non-empty message to the application log.

### Individual keyboard press

```json
{
    "key": "enter"
}
```

Action type: `keyboard.press`.

Executes one supported PyAutoGUI key.

Key names are normalized before execution.

### Keyboard shortcut

```json
{
    "keys": ["ctrl", "shift", "esc"]
}
```

Action type: `keyboard.hotkey`.

Requires at least two valid keys.

Duplicate normalized key names are rejected.

### Application launching

```json
{
    "path": "notepad.exe",
    "args": []
}
```

Action type: `application.launch`.

Supports Windows `.exe` executables identified through
a valid absolute path or a resolvable executable name.

Arguments are optional and represented as a JSON array
of strings.

Applications are launched using `subprocess.Popen()`
with `shell=False`.

This does not constitute an execution sandbox.

### Browser launching

```json
{
    "url": "https://github.com/Elluis9550/poide-deck"
}
```

Action type: `browser.open`.

Requests the opening of an HTTP or HTTPS URL using
the system browser.

Unsupported URL schemes and embedded credentials
are rejected.

Browser launching does not verify that the requested
website successfully loads.

---

## Persistent Configuration

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="POIDE engineer">

POIDE Deck Core stores configurable action assignments
using local JSON files.

The current configuration schema version is `1`.

### Configuration files

| File | Purpose |
| :--- | :--- |
| `config/config.example.json` | Public example configuration |
| `config/config.json` | Personal default configuration |

The personal default configuration is excluded from
Git through the root `.gitignore` file.

Other custom configurations are not automatically
excluded.

<br clear="all">

### Create a personal configuration

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

This command preserves an existing personal profile.

Edit `config/config.json` using a text editor and
restart Core to apply changes.

### Example profile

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
            "action_id": 90,
            "action_type": "debug.log",
            "parameters": {
                "message": "POIDE Deck is alive!"
            }
        }
    ]
}
```

### Action identifier mapping

```text
Action ID = (Page - 1) * 6 + Switch
```

| Page | Switch | Action ID |
| ---: | ---: | ---: |
| 1 | 1 | 1 |
| 1 | 6 | 6 |
| 2 | 1 | 7 |
| 15 | 1 | 85 |
| 15 | 6 | 90 |

SW7 and SW8 are reserved for page navigation.

### Validation rules

- The root object must contain exactly `schema_version`,
  `name` and `bindings`.
- Only schema version 1 is supported.
- Configuration names must not be empty.
- Each binding must contain exactly `action_id`,
  `action_type` and `parameters`.
- Action identifiers must be integers from 1 to 90.
- Boolean values are not accepted as action identifiers.
- Duplicate action identifiers and JSON keys are rejected.
- Parameters must be valid JSON objects.
- Non-finite numeric values are rejected.
- Action types must be registered before application.
- Action-specific parameters must pass functional validation.
- Empty and partial configurations are supported.

Invalid configurations do not partially replace the
active action bindings.

### Public example profile

Run the included template directly:

```powershell
python main.py --config config/config.example.json
```

| ID | Page | Switch | Action |
| ---: | ---: | :---: | :--- |
| 1 | 1 | SW1 | Open Notepad |
| 2 | 1 | SW2 | Copy |
| 3 | 1 | SW3 | Paste |
| 4 | 1 | SW4 | Open the POIDE Deck repository |
| 5 | 1 | SW5 | Volume down |
| 6 | 1 | SW6 | Volume up |
| 90 | 15 | SW6 | Diagnostic logging |

---

## Internal Architecture

Core follows a modular monolithic architecture.

The serial transport, event interpretation, configuration
management and action execution layers have independent
responsibilities.

```mermaid
flowchart TD
    HW[ESP32 Firmware] --> USB[USB Serial]
    USB --> SM[SerialManager]
    SM --> EP[EventParser]
    EP --> PC[PoideCore]
    PC --> AE[ActionEngine]

    JSON[JSON Configuration] --> CM[ConfigManager]
    CM --> PC

    AE --> Registry[Registered Action Types]
    AE --> Bindings[Action Bindings]
    AE --> Action[Concrete Action]
    Action --> Result[ActionResult]
    Result --> Log[Application Logging]
```

### Components

| Component | Responsibility |
| :--- | :--- |
| `main.py` | CLI arguments, startup and exception handling |
| `PoideCore` | Application lifecycle and event coordination |
| `SerialManager` | Device detection and serial transport |
| `EventParser` | Protocol interpretation and validation |
| `DeckEvent` | Structured event representation |
| `ActionEngine` | Action registration, assignments and execution |
| `BaseAction` | Common action implementation contract |
| `ActionBinding` | Association between an ID and an action |
| `ActionResult` | Structured execution result |
| `ConfigManager` | Configuration validation and persistence |
| `DeckConfig` | Configuration data model |

### Execution results

| Status | Meaning |
| :--- | :--- |
| `SUCCESS` | The action completed without raising an exception |
| `UNASSIGNED` | No action is assigned to the identifier |
| `UNKNOWN_ACTION` | The required action implementation is not registered |
| `INVALID_PARAMETERS` | Action parameters failed validation |
| `EXECUTION_ERROR` | An unexpected validation or execution error occurred |
| `INVALID_EVENT` | The event is not a valid action event |

A successful result does not constitute independent
confirmation of every external operating system effect.

---

## Programmatic Usage

Core components can also be used directly from Python.

These interfaces support future integration with
higher-level applications such as POIDE Deck Studio.

### Load a configuration without connecting hardware

```python
from poide_core.config_manager import ConfigManager

config = ConfigManager.load(
    "config/config.example.json"
)

print(config.name)
print(config.binding_count)
```

Expected output:

```text
POIDE Deck Example
7
```

### Load and apply a configuration

```python
from poide_core.core import PoideCore

core = PoideCore()

config = core.load_configuration(
    "config/config.example.json"
)

print(core.action_engine.list_bindings())
```

Loading a configuration does not open the serial port
or execute its assigned actions.

### Create and save a configuration

```python
from poide_core.action_models import ActionBinding
from poide_core.config_models import DeckConfig
from poide_core.config_manager import ConfigManager

config = DeckConfig(
    name="Custom Workspace",
    bindings=(
        ActionBinding(
            action_id=1,
            action_type="debug.log",
            parameters={"message": "Hello POIDE!"},
        ),
    ),
)

ConfigManager.save(config, "config/custom.json")
```

The save operation validates the structure, writes a
temporary file and replaces the destination atomically.

An existing destination file is replaced.

Saving does not activate the configuration, and
structural validation does not guarantee that every
action is functionally valid.

### Apply a configuration to an existing engine

```python
ConfigManager.apply(config, core.action_engine)
```

The entire set of action bindings is replaced only
after functional validation succeeds.

An empty configuration clears the active bindings
without removing registered action types.

### Extending the action engine

New action implementations must inherit from
`BaseAction` and implement:

- `action_type`
- `validate(parameters)`
- `execute(parameters)`

They must be explicitly registered with `ActionEngine`.

Dynamic third-party plugin loading is not currently
implemented.

---

## Project Structure

```text
core/
├── config/
│   └── config.example.json
├── poide_core/
│   ├── actions/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── debug.py
│   │   ├── keyboard.py
│   │   └── launcher.py
│   ├── __init__.py
│   ├── action_engine.py
│   ├── action_models.py
│   ├── config_manager.py
│   ├── config_models.py
│   ├── core.py
│   ├── event_parser.py
│   ├── events.py
│   └── serial_manager.py
├── tests/
├── main.py
├── README.md
├── README.es.md
├── requirements.txt
└── requirements-dev.txt
```

Local environments, caches and the default personal
configuration are omitted from the public source tree.

---

## Testing

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE testing and debugging">

Core is supported by automated unit tests, integration
tests and physical hardware acceptance checks.

Install the development dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Run the complete suite:

```powershell
python -m pytest -q
```

Recorded final result:

```text
680 passed in 1.49s
```

<br clear="all">

### Test distribution

| Test area | Cases |
| :--- | ---: |
| Core lifecycle | 4 |
| Serial communication | 15 |
| Event parsing and integration | 150 |
| Action engine and integration | 94 |
| Keyboard actions and integration | 107 |
| Application and browser launchers | 143 |
| Persistent configuration | 167 |
| **Total** | **680** |

The persistent configuration tests include:

| Test file | Cases |
| :--- | ---: |
| `test_config_validation.py` | 64 |
| `test_config_manager.py` | 62 |
| `test_config_integration.py` | 41 |

### Run an individual test suite

```powershell
python -m pytest tests/test_config_manager.py -v
```

Automated tests simulate serial communication and
external operating system interactions where appropriate.

### Hardware acceptance

The final configuration milestone passed 25 out of 25
acceptance checks using the physical Cardboard Edition
prototype, as reported by the project maintainer.

Validation environment:

- Windows 11.
- Python 3.11.9.
- Firmware v0.4.
- USB serial communication at 115200 baud.

Validation date: November 30, 2026.

The results do not represent independent certification,
formal code coverage or performance benchmarking.

---

## Troubleshooting

| Problem | Recommended action |
| :--- | :--- |
| Missing dependencies | Activate the virtual environment and install requirements |
| PowerShell activation blocked | Use the virtual environment's Python executable directly |
| No supported device detected | Check the USB connection and try `--port` |
| Serial access denied | Close applications using the serial port |
| Invalid configuration | Verify JSON syntax, schema and action parameters |
| Unassigned action | Add a binding for the corresponding action ID |
| Application launch failure | Check the executable name or absolute path |
| Keyboard shortcut failure | Check the focused application |
| Keyboard failsafe triggered | Move the cursor away from the screen corner |
| Physical disconnection | Reconnect the device and restart Core |

If PowerShell blocks virtual environment activation,
Core can be started without changing the execution policy:

```powershell
.\.venv\Scripts\python.exe main.py --demo
```

Dependencies can also be installed using that interpreter:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## Security Considerations

Only load configurations that you trust and have
reviewed.

Configured actions can launch applications, open
websites and send keyboard input to the operating system.

Core does not implement:

- Device authentication.
- Configuration signing or encryption.
- Action execution sandboxing.
- Operating system privilege isolation.

Application launchers use `shell=False`, but can
still explicitly launch executable command interpreters
when configured to do so.

Prefer trusted absolute executable paths when appropriate.

PyAutoGUI's failsafe mechanism remains enabled.

Loading or applying a configuration does not
automatically execute its actions.

Avoid publishing personal configurations, sensitive
arguments and private local paths.

---

## Known Limitations

- Windows 11 is the only validated platform.
- Dependency versions are not pinned.
- No graphical configuration interface.
- No standalone installer or application package.
- No automatic device reconnection.
- No automatic configuration reload.
- No schema migration mechanism.
- No concurrent action execution.
- No concurrency control for configuration writes.
- No explicit JSON document size or nesting limit.
- No formal code coverage measurement.
- No formal stress or performance benchmarks.

Atomic file replacement reduces the risk of partially
written configurations but does not guarantee absolute
durability during power loss or concurrent modifications.

These limitations will be considered as development
continues.

---

## Development Status

Phase 03 — POIDE Deck Core is functionally complete.

- [x] Python desktop core
- [x] Serial device communication
- [x] Event parsing and validation
- [x] Action execution engine
- [x] Built-in keyboard shortcuts
- [x] Application and browser launchers
- [x] Persistent JSON configuration

The next planned development phase is
POIDE Deck Studio.

Studio will introduce graphical configuration
capabilities while preserving the separation between
the desktop interface and the underlying automation engine.

---

## Related Documentation

| Document | Description |
| :--- | :--- |
| [POIDE Deck](../README.md) | Main project documentation |
| [Getting Started](../docs/getting-started.md) | Installation and initial setup |
| [Hardware](../docs/hardware.md) | Hardware construction and wiring |
| [Firmware](../docs/firmware.md) | ESP32 firmware documentation |
| [Serial Protocol](../docs/serial-protocol.md) | Device communication protocol |
| [Changelog](../CHANGELOG.md) | Project development history |

---


### Specialized Technical Documentation

| Document | Description |
| :--- | :--- |
| [Core Architecture](../docs/core-architecture.md) | Internal architecture, component responsibilities and design decisions. |
| [Persistent Configuration](../docs/configuration.md) | JSON schema, configuration validation and persistence API. |
| [Action Catalog](../docs/actions.md) | Built-in actions, parameter contracts and extensibility. |
| [CLI Reference](../docs/cli.md) | Command-line arguments, execution modes and runtime behavior. |
| [Testing & Quality Assurance](../docs/testing.md) | Automated tests, regression history and physical acceptance. |
| [Troubleshooting](../docs/troubleshooting.md) | Diagnostic procedures, known issues and recovery strategies. |


---

## AI-Assisted Development

Artificial intelligence tools were used to assist
with architecture proposals, code generation, testing,
technical explanations and documentation.

The project maintainer defined the scope, approved
technical decisions, integrated the implementation
and performed local software and hardware validation.

AI assistance does not constitute independent
certification of quality, security or authorship.

See the [AI Usage Declaration](../AI-USAGE.md)
for additional information.

---

## License

POIDE Deck Core source code is distributed under the
[MIT License](../LICENSE), subject to the project's
licensing conditions and the rights available to
contributors.

Technical documentation is provided under CC BY 4.0
to the extent that the corresponding rights can be granted.

Third-party dependencies remain subject to their
respective licenses.

See:

- [Project Licensing](../LICENSING.md)
- [Branding Policy](../BRANDING.md)
- [AI Usage Declaration](../AI-USAGE.md)

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
