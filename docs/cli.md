
# POIDE Deck — Command-Line Interface

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Interface-CLI-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_11-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.11-C27850?style=for-the-badge&logo=python&logoColor=white">

  <p><strong>Command-line operation and runtime reference</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="configuration.md">Configuration</a> |
    <a href="actions.md">Action Catalog</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

POIDE Deck Core v0.1.0 provides a command-line
interface for operating the desktop automation engine.

The CLI allows users to start Core, select a serial
device, load persistent configurations and execute
independent demonstration modes.

It also provides diagnostic information through
application logs and process exit statuses.

The command-line interface was developed incrementally
throughout Phase 03 and currently represents the
primary interaction interface for POIDE Deck Core.

POIDE Deck Studio, the planned graphical interface,
has not yet been implemented.

<br clear="all">

| Property | Value |
| :--- | :--- |
| Core version | 0.1.0 |
| Entry point | `core/main.py` |
| Argument parser | Python argparse |
| Validated operating system | Windows 11 |
| Validated Python version | 3.11.9 |
| Reference firmware | v0.4 |
| Configuration schema | Version 1 |
| Default logging level | INFO |
| Default serial baud rate | 115200 |
| Execution model | Synchronous |
| Installation format | Python source code |

---

## 2. CLI Responsibilities

The command-line interface is responsible for:

- Parsing execution arguments.
- Validating argument compatibility.
- Configuring application logging.
- Creating the PoideCore instance.
- Selecting the configuration source.
- Configuring temporary demonstration bindings.
- Loading persistent action assignments.
- Passing serial port preferences to Core.
- Starting the event-processing session.
- Handling application-level exceptions.
- Coordinating controlled shutdown.
- Returning a process exit status.

The CLI does not directly implement keyboard
automation, application launching or serial
message parsing.

These responsibilities belong to the corresponding
internal Core components.

For the software architecture, see:

[Core Architecture](core-architecture.md).

---

## 3. Requirements

Before running the command-line interface,
ensure that the following requirements are met:

- POIDE Deck source code is available locally.
- A compatible Python environment is installed.
- Production dependencies are installed.
- The ESP32 uses compatible firmware.
- The physical device is connected through USB
  when hardware interaction is required.

The validated environment uses Windows 11
and Python 3.11.9.

The current desktop implementation depends on:

| Dependency | Purpose |
| :--- | :--- |
| PySerial | Serial communication |
| PyAutoGUI | Keyboard automation |

Dependency versions are not currently pinned.

Linux and macOS compatibility have not been
formally validated.

The CLI is currently distributed as Python
source code rather than a standalone executable
or system-wide installed command.

---

## 4. Prepare the Python Environment

The following instructions use Windows PowerShell.

If the environment has already been configured,
virtual environment creation and dependency
installation can be skipped.

### 4.1. Open the Core directory

From the repository root:

```powershell
cd core
```

### 4.2. Verify Python

```powershell
python --version
```

Reference output:

```text
Python 3.11.9
```

### 4.3. Create a virtual environment

```powershell
python -m venv .venv
```

This creates an isolated Python environment
inside the Core directory.

### 4.4. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

A normally activated PowerShell environment
displays a prompt similar to:

```text
(.venv) PS ...
```

### 4.5. Install production dependencies

```powershell
python -m pip install -r requirements.txt
```

Development dependencies are not required
for regular Core operation.

### 4.6. Alternative without activation

If PowerShell prevents virtual environment
activation, use its Python interpreter directly.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Then execute:

```powershell
.\.venv\Scripts\python.exe main.py --help
```

This alternative does not require changing
PowerShell execution policies.

### 4.7. Environment scope

The virtual environment isolates Python
dependencies.

It does not sandbox desktop automation actions
or restrict their operating system permissions.

The Python process retains the permissions
of the account executing it.

For complete installation instructions, see
the [Getting Started Guide](getting-started.md).

---

## 5. Command Syntax

The general CLI syntax is:

```text
python main.py [OPTIONS]
```

The complete argument structure is:

```text
usage: main.py [-h] [--port PORT]
               [--config CONFIG | --demo |
                --demo-keyboard | --demo-launcher]
```

Square brackets represent optional arguments.

The vertical bar represents mutually exclusive
execution modes.

These notation characters are not intended
to be entered literally into PowerShell.

The CLI provides one application entry point
with optional arguments.

It does not currently implement subcommands.

---

## 6. Argument Reference

| Argument | Value required | Description |
| :--- | :---: | :--- |
| `-h` | No | Display command help |
| `--help` | No | Display command help |
| `--port` | Yes | Manually specify a serial port |
| `--config` | Yes | Load a custom JSON configuration |
| `--demo` | No | Enable diagnostic demonstration bindings |
| `--demo-keyboard` | No | Enable keyboard demonstration bindings |
| `--demo-launcher` | No | Enable application and browser demonstration bindings |

The absence of configuration or demonstration
arguments activates the default persistent
configuration behavior.

### 6.1. Argument values

Examples of arguments requiring values:

```powershell
python main.py --port COM5
```

```powershell
python main.py --config config/config.example.json
```

Demonstration arguments do not require
additional values.

Correct:

```powershell
python main.py --demo
```

Incorrect:

```powershell
python main.py --demo true
```

---

## 7. Help Command

To inspect the available CLI arguments:

```powershell
python main.py --help
```

Alternatively:

```powershell
python main.py -h
```

Recorded help output:

```text
usage: main.py [-h] [--port PORT] [--config CONFIG | --demo | --demo-keyboard | --demo-launcher]

POIDE Deck Core

options:
  -h, --help       show this help message and exit
  --port PORT      Manually specify a serial port
  --config CONFIG  Load a custom JSON configuration
  --demo           Enable temporary diagnostic demonstration actions
  --demo-keyboard  Enable temporary keyboard demonstration actions
  --demo-launcher  Enable temporary application and browser launcher actions
```

The help command terminates without starting
a Core listening session.

It does not require a connected ESP32.

However, the Python environment must contain
the dependencies imported by the application.

The exact line wrapping of the help output
may vary depending on terminal width.

---

## 8. Execution Modes

POIDE Deck Core provides five execution modes.

| Mode | Configuration source | Persistent |
| :--- | :--- | :---: |
| Default | Personal config.json, when present | Yes |
| Custom configuration | Explicit JSON file | Yes |
| Diagnostic demo | Predefined diagnostic bindings | No |
| Keyboard demo | Predefined keyboard bindings | No |
| Launcher demo | Predefined launcher bindings | No |

Persistent indicates that the configuration
originates from a file that remains available
between application sessions.

It does not mean that the CLI automatically
saves runtime modifications.

The standard CLI does not provide interactive
configuration editing.

### Execution mode selection

```mermaid
flowchart TD
    A[Start CLI] --> B{Selected mode}

    B -->|--demo| C[Diagnostic Bindings]
    B -->|--demo-keyboard| D[Keyboard Bindings]
    B -->|--demo-launcher| E[Launcher Bindings]
    B -->|--config| F[Explicit JSON File]
    B -->|No mode argument| G[Optional Default JSON]

    C --> H[Prepare Active Bindings]
    D --> H
    E --> H

    F --> I[Load and Validate Configuration]
    G --> I

    I --> H

    H --> J[Start Core]
    J --> K[Connect Serial Device]
    K --> L[Process Events]
```

The mode is selected before establishing
the normal serial listening session.

---

## 9. Default Execution Mode

<img align="right" src="../assets/mascot/deck-user.png"
     width="170" alt="POIDE mascot using the Deck">

The default mode is activated by running
Core without a configuration or demonstration
argument.

```powershell
python main.py
```

Core attempts to load the personal default
configuration.

The expected default file is:

```text
core/config/config.json
```

<br clear="all">

### 9.1. Existing valid configuration

If the personal configuration exists and
passes validation, Core loads and applies
its bindings before opening the serial
connection.

An example configuration log is:

```text
[INFO] Configuration loaded: 'My Workspace' | Bindings: 6
```

The actual name and binding count depend
on the selected file.

### 9.2. Missing default configuration

If the default configuration does not exist,
a new Core instance continues without
configured action assignments.

Serial communication and event interpretation
remain available.

Valid action events produce UNASSIGNED
results until assignments are configured.

Core does not automatically create a
personal configuration file.

### 9.3. Invalid default configuration

If the default configuration exists but
contains invalid contents, startup is rejected.

Examples include:

- Malformed JSON.
- Unsupported schema version.
- Invalid binding structure.
- Duplicate action identifiers.
- Unknown action type.
- Invalid action-specific parameters.
- Unavailable configured executable.
- File reading or encoding failure.

A missing configuration and an invalid
configuration are handled differently.

Only the missing default file is optional.

### 9.4. Default configuration location

The default path is derived from the
location of the application entry point.

Conceptual definition:

```python
DEFAULT_CONFIG_PATH = (
    Path(__file__).resolve().parent
    / "config"
    / "config.json"
)
```

The default file is therefore located
relative to main.py rather than relative
to the current terminal directory.

---

## 10. Explicit Configuration Mode

The `--config` argument selects a specific
JSON configuration file.

```powershell
python main.py --config config/config.example.json
```

The selected configuration replaces the
default configuration source for that
application session.

Core does not merge the explicit profile
with the personal default profile.

### 10.1. Public example profile

The repository provides:

```text
core/config/config.example.json
```

To load it from the Core directory:

```powershell
python main.py --config config/config.example.json
```

Expected configuration log:

```text
[INFO] Configuration loaded: 'POIDE Deck Example' | Bindings: 7
```

The public example contains the following
assignments:

| Page | Switch | Action ID | Behavior |
| ---: | :---: | ---: | :--- |
| 1 | SW1 | 1 | Open Notepad |
| 1 | SW2 | 2 | Copy |
| 1 | SW3 | 3 | Paste |
| 1 | SW4 | 4 | Open the POIDE Deck repository |
| 1 | SW5 | 5 | Decrease volume |
| 1 | SW6 | 6 | Increase volume |
| 15 | SW6 | 90 | Diagnostic logging |

The remaining 83 action identifiers
are unassigned.

### 10.2. Custom profiles

Users can create additional configuration
files and select them explicitly.

For example:

```powershell
python main.py --config config/productivity.json
```

```powershell
python main.py --config config/development.json
```

```powershell
python main.py --config config/multimedia.json
```

These filenames are examples.

They are not additional files distributed
by Core v0.1.0.

The files must be created locally before
executing the corresponding commands.

### 10.3. Absolute configuration paths

An explicit configuration path can also
be absolute.

```powershell
python main.py --config "C:\POIDE\Profiles\workspace.json"
```

This path is illustrative.

Replace it with the actual location of
the desired configuration.

### 10.4. Paths containing spaces

Enclose paths containing spaces in
quotation marks.

```powershell
python main.py --config "C:\My Profiles\Work Profile.json"
```

The quotation marks group the filesystem
path into a single command-line argument.

They are interpreted by the terminal
rather than stored as part of the path.

### 10.5. Missing explicit configuration

Unlike the default configuration, an
explicitly requested file is required.

For example:

```powershell
python main.py --config config/missing.json
```

If the specified file does not exist,
Core rejects startup.

It does not fall back to the default
personal profile or a demonstration mode.

### 10.6. Invalid explicit configuration

A malformed or functionally invalid
explicit configuration also prevents
normal startup.

The configuration must satisfy both:

1. Structural validation through ConfigManager.
2. Functional validation through ActionEngine.

See [Persistent Configuration](configuration.md)
for the complete configuration contract.

---

## 11. Diagnostic Demonstration

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE diagnostic tools">

The diagnostic demonstration provides a
controlled way to verify the communication
and action execution pipeline.

It uses temporary diagnostic bindings
without launching applications or sending
keyboard input.

<br clear="all">

### 11.1. Command

```powershell
python main.py --demo
```

With an explicitly selected serial port:

```powershell
python main.py --demo --port COM5
```

### 11.2. Demonstration assignments

| ID | Page | Switch | Message |
| ---: | ---: | :---: | :--- |
| 1 | 1 | SW1 | Hello from POIDE Deck! |
| 2 | 1 | SW2 | Second action executed! |
| 90 | 15 | SW6 | POIDE Deck is alive! |

All three bindings use:

```text
debug.log
```

The other 87 identifiers remain unassigned
in a new CLI demonstration session.

### 11.3. Verify the first action

Ensure that page 1 is active.

Press SW1.

Expected output:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

### 11.4. Verify an unassigned action

Press SW3 on page 1.

Expected output:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=3, page=1, switch=3)
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

An unassigned identifier is not an error.

### 11.5. Verify the final action

Press SW7 from page 1.

The device navigates to page 15.

All four binary LEDs should illuminate.

Press SW6.

Expected output:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=90, page=15, switch=6)
[INFO] [DEBUG ACTION] POIDE Deck is alive!
[INFO] [EXECUTION] ID: 90 | SUCCESS | debug.log
```

### 11.6. Recommended diagnostic use

Use this mode when:

- Testing a newly assembled device.
- Verifying serial communication.
- Checking physical switch assignments.
- Investigating navigation behavior.
- Diagnosing persistent configuration problems.
- Confirming recovery after disconnection.

The mode ignores the default persistent
configuration.

It remains available even when the personal
configuration file is malformed.

---

## 12. Keyboard Demonstration

The keyboard demonstration validates
desktop input automation.

### 12.1. Command

```powershell
python main.py --demo-keyboard
```

With manual serial port selection:

```powershell
python main.py --demo-keyboard --port COM5
```

### 12.2. Demonstration assignments

All assignments are located on page 1.

| ID | Switch | Action type | Behavior |
| ---: | :---: | :--- | :--- |
| 1 | SW1 | keyboard.hotkey | Ctrl+A |
| 2 | SW2 | keyboard.hotkey | Ctrl+C |
| 3 | SW3 | keyboard.hotkey | Ctrl+V |
| 4 | SW4 | keyboard.press | Enter |
| 5 | SW5 | keyboard.press | Volume down |
| 6 | SW6 | keyboard.press | Volume up |

The other 84 action identifiers
remain unassigned.

### 12.3. Recommended test procedure

1. Start the keyboard demonstration.
2. Ensure that page 1 is active.
3. Open Notepad.
4. Type a disposable test message.
5. Press SW1 to select the message.
6. Press SW2 to copy the selection.
7. Clear the selection or move the caret
   to a suitable insertion position.
8. Press SW4 to insert a line break.
9. Press SW3 to paste the copied message.
10. Verify volume controls using SW5 and SW6.

Keyboard actions operate on the currently
focused application.

The resulting behavior depends on the
application's input context.

### 12.4. Expected execution results

Successful keyboard combination:

```text
[INFO] [EXECUTION] ID: 02 | SUCCESS | keyboard.hotkey
```

Successful individual key press:

```text
[INFO] [EXECUTION] ID: 04 | SUCCESS | keyboard.press
```

### 12.5. Safety considerations

Before testing keyboard automation:

- Use an expendable document.
- Verify the currently focused application.
- Avoid sensitive forms and administrative tools.
- Keep the PyAutoGUI failsafe enabled.

A valid keyboard action does not guarantee
that the operating system or application
interprets the input as intended.

### 12.6. Failsafe recovery

If PyAutoGUI's failsafe is triggered,
ActionEngine reports EXECUTION_ERROR.

Move the pointer away from the designated
failsafe corner before testing again.

The failsafe does not automatically terminate
the complete Core session.

It is not a global emergency stop mechanism.

---

## 13. Application and Browser Demonstration

The launcher demonstration verifies
application and browser integration.

### 13.1. Command

```powershell
python main.py --demo-launcher
```

With manual serial port selection:

```powershell
python main.py --demo-launcher --port COM5
```

### 13.2. Demonstration assignments

All assignments are located on page 1.

| ID | Switch | Action type | Destination |
| ---: | :---: | :--- | :--- |
| 1 | SW1 | application.launch | notepad.exe |
| 2 | SW2 | application.launch | calc.exe |
| 3 | SW3 | application.launch | explorer.exe |
| 4 | SW4 | browser.open | GitHub |
| 5 | SW5 | browser.open | POIDE Deck repository |
| 6 | SW6 | browser.open | POIDE Instagram |

Configured browser destinations:

```text
https://github.com
https://github.com/Elluis9550/poide-deck
https://www.instagram.com/poide.co/
```

The remaining 84 action identifiers
are unassigned.

### 13.3. Verify executable availability

The application launcher requires the
configured executables to be available.

Useful PowerShell checks:

```powershell
Get-Command notepad.exe
Get-Command calc.exe
Get-Command explorer.exe
```

These commands provide preliminary
information about command availability.

Core performs its own executable validation.

For example:

```powershell
python -c "from poide_core.actions.launcher import resolve_executable; print(resolve_executable('notepad.exe'))"
```

This command resolves the configured
executable without launching it.

### 13.4. Expected execution output

Application launcher:

```text
[INFO] [EXECUTION] ID: 01 | SUCCESS | application.launch
```

Browser launcher:

```text
[INFO] [EXECUTION] ID: 04 | SUCCESS | browser.open
```

A successful application launch does
not guarantee that its window appears
or that initialization completes.

A successful browser action does not
guarantee that the requested website
loads successfully.

### 13.5. Startup limitations

Executable availability is checked during
binding validation.

If a required demonstration executable
cannot be resolved, launcher demonstration
startup may fail before serial communication
begins.

This mode does not skip unavailable
demonstration applications automatically.

---

## 14. Argument Compatibility

The following four arguments form a
mutually exclusive argparse group:

```text
--config
--demo
--demo-keyboard
--demo-launcher
```

Only one of these modes may be selected
during a standard CLI invocation.

Selecting none activates the default
configuration behavior.

### 14.1. Valid command combinations

| Command | Valid |
| :--- | :---: |
| `python main.py` | Yes |
| `python main.py --port COM5` | Yes |
| `python main.py --demo` | Yes |
| `python main.py --demo-keyboard` | Yes |
| `python main.py --demo-launcher` | Yes |
| `python main.py --config config/custom.json` | Yes |
| `python main.py --demo --port COM5` | Yes |
| `python main.py --demo-keyboard --port COM5` | Yes |
| `python main.py --demo-launcher --port COM5` | Yes |
| `python main.py --config config/custom.json --port COM5` | Yes |

A syntactically valid command can still
fail during configuration validation
or device connection.

### 14.2. Invalid command combinations

```powershell
python main.py --demo --demo-keyboard
```

```powershell
python main.py --demo-keyboard --demo-launcher
```

```powershell
python main.py --config config/custom.json --demo
```

```powershell
python main.py --config config/custom.json --demo-keyboard
```

```powershell
python main.py --config config/custom.json --demo-launcher
```

The argument parser rejects incompatible
execution modes before normal Core
initialization.

Example:

```text
main.py: error: argument --demo: not allowed with argument --config
```

The resulting process exit status is 2.

### 14.3. Argument ordering

The serial port argument can appear
before or after the selected execution mode.

These commands are equivalent:

```powershell
python main.py --port COM5 --demo
```

```powershell
python main.py --demo --port COM5
```

---

## 15. Configuration Selection and Isolation

Configuration selection occurs once
during application startup.

The default configuration, explicit
configuration and demonstrations are
independent configuration sources.

### 15.1. Selection behavior

| Situation | CLI behavior |
| :--- | :--- |
| Valid default configuration | Load and apply default bindings |
| Missing default configuration | Continue without assignments |
| Invalid default configuration | Reject startup |
| Valid explicit configuration | Load and apply selected bindings |
| Missing explicit configuration | Reject startup |
| Invalid explicit configuration | Reject startup |
| Demonstration selected | Use predefined temporary bindings |
| Invalid default file with valid explicit file | Use explicit configuration |
| Invalid default file with demonstration selected | Ignore default file |

An invalid explicit profile does not
cause Core to attempt the default profile.

### 15.2. Configuration selection flow

```mermaid
flowchart TD
    A[Parse execution arguments] --> B{Demo selected?}

    B -->|Yes| C[Prepare demo bindings]
    B -->|No| D{Explicit config?}

    D -->|Yes| E[Load explicit file]
    D -->|No| F[Load optional default file]

    E --> G{Valid configuration?}

    F --> H{File missing?}
    H -->|Yes| I[Continue without bindings]
    H -->|No| G

    G -->|Yes| J[Apply configuration]
    G -->|No| K[Configuration error]

    C --> L[Start Core]
    I --> L
    J --> L

    K --> M[Exit code 1]
```

The diagram represents the expected
configuration selection behavior.

Demonstration initialization may also
fail if its own bindings cannot pass
functional validation.

### 15.3. Demonstration persistence

Demonstration bindings exist only in
the active Core instance.

Starting a demonstration does not:

- Modify config.json.
- Modify config.example.json.
- Save demonstration bindings.
- Merge demonstration and persistent profiles.
- Permanently replace the personal configuration.

### 15.4. Switching profiles

To switch between profiles:

1. Stop the current Core session.
2. Select the desired configuration file.
3. Start a new Core session with --config.

Example:

```powershell
python main.py --config config/productivity.json
```

After stopping that session:

```powershell
python main.py --config config/development.json
```

Runtime profile switching is not
currently available through the CLI.

The ESP32 navigation buttons change
physical pages, not configuration files.

---

## 16. Serial Port Selection

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="POIDE hardware engineer">

The CLI supports automatic and manual
serial port selection.

The default behavior uses the candidate
detection capabilities of SerialManager.

<br clear="all">

### 16.1. Automatic selection

Run Core without the --port argument:

```powershell
python main.py --demo
```

Core enumerates available serial ports
and identifies supported candidates.

The reference hardware uses:

| Identifier | Value |
| :--- | :--- |
| USB-to-UART bridge | Silicon Labs CP210x |
| VID | `0x10C4` |
| PID | `0xEA60` |
| Reference development port | COM5 |

COM5 is not a fixed application requirement.

### 16.2. Single supported candidate

When exactly one supported candidate
is available, Core selects it automatically.

This simplifies normal operation with
one connected POIDE Deck device.

### 16.3. Multiple supported candidates

When multiple supported candidates
are available, Core provides interactive
port selection.

Select the port corresponding to the
intended physical device.

Candidate matching is based on supported
USB identifiers.

It does not establish unique device
identity or authenticate the firmware.

Multiple devices using compatible
USB-to-UART bridges may appear as
supported candidates.

The current CLI does not operate multiple
POIDE Deck devices simultaneously.

### 16.4. No supported candidates

If automatic detection finds no supported
candidate, Core cannot establish an
automatically selected listening session.

Possible causes include:

- No connected ESP32.
- USB power-only cable.
- Missing USB serial drivers.
- Unsupported USB-to-UART identifiers.
- Device connection failure.

The application may terminate normally
after reporting that no suitable device
was detected.

This condition does not necessarily
produce a nonzero exit status.

### 16.5. Manual port selection

The --port argument specifies a serial
port explicitly.

```powershell
python main.py --port COM5
```

With diagnostic mode:

```powershell
python main.py --demo --port COM5
```

With an explicit configuration:

```powershell
python main.py --config config/config.example.json --port COM5
```

Replace COM5 with the actual serial
port assigned by the operating system.

Manual selection bypasses the normal
automatic candidate selection process.

It does not guarantee that the selected
port belongs to a compatible POIDE Deck.

Only select devices that you trust.

---

## 17. Inspect Available Serial Ports

The standard Core CLI does not currently
provide a dedicated --list-ports argument.

Available ports can be inspected using
the installed PySerial package.

From the configured Python environment:

```powershell
python -m serial.tools.list_ports
```

For additional device information:

```powershell
python -m serial.tools.list_ports -v
```

An illustrative port listing is:

```text
COM3
COM4
COM5
```

The existence of a COM port does not
indicate that it belongs to the ESP32.

Bluetooth interfaces and other serial
devices may also be listed.

### 17.1. Python-based inspection

```python
from serial.tools import list_ports

for port in list_ports.comports():
    print(
        port.device,
        port.description,
        port.vid,
        port.pid,
    )
```

This diagnostic example enumerates
serial ports without starting the Core
listening loop.

### 17.2. Windows Device Manager

Serial interfaces may also be inspected
through Windows Device Manager.

Locate the Ports (COM & LPT) category,
when present, and identify the port
associated with the ESP32 USB bridge.

Disconnecting and reconnecting the device
can help identify which port corresponds
to the physical controller.

Stop Core before intentionally disconnecting
the device during normal operation.

---

## 18. Working Directory and Path Resolution

CLI commands in most project documentation
assume that the terminal is located
inside the `core/` directory.

However, the application can also be
invoked using an explicit script path.

### 18.1. Execution from Core

```powershell
cd core

python main.py --demo
```

Explicit configuration:

```powershell
python main.py --config config/config.example.json
```

### 18.2. Execution from repository root

Using an appropriately configured Python
interpreter:

```powershell
python core/main.py --demo
```

Explicit configuration from repository root:

```powershell
python core/main.py --config core/config/config.example.json
```

### 18.3. Direct virtual environment execution

From the repository root:

```powershell
.\core\.venv\Scripts\python.exe .\core\main.py --demo
```

With an explicit configuration:

```powershell
.\core\.venv\Scripts\python.exe .\core\main.py --config .\core\config\config.example.json
```

These examples assume the virtual
environment was created inside core/.

### 18.4. Default versus explicit paths

| Path type | Resolution basis |
| :--- | :--- |
| Default personal configuration | Directory containing main.py |
| Explicit relative configuration | Current process working directory |
| Explicit absolute configuration | Supplied absolute path |

This distinction is important when
creating shortcuts or scripts that
launch Core from different directories.

### 18.5. Common path mistake

From the repository root:

```powershell
python core/main.py --config config/config.example.json
```

This attempts to load a configuration
relative to the repository root.

The intended file is normally:

```powershell
python core/main.py --config core/config/config.example.json
```

Alternatively, provide its absolute path.

---

## 19. Application Startup Lifecycle

The entry point coordinates the
complete Core startup sequence.

### 19.1. Successful startup

```mermaid
sequenceDiagram
    participant U as User
    participant CLI as main.py
    participant C as PoideCore
    participant CM as ConfigManager
    participant AE as ActionEngine
    participant S as SerialManager

    U->>CLI: Execute command
    CLI->>CLI: Parse arguments
    CLI->>CLI: Configure logging
    CLI->>C: Instantiate
    C->>AE: Register built-in actions

    alt Persistent configuration selected
        CLI->>C: load_configuration(path)
        C->>CM: Load and validate
        CM->>AE: Apply bindings
    else Demonstration selected
        CLI->>C: Configure demo
        C->>AE: Prepare temporary bindings
    end

    CLI->>C: start()
    CLI->>C: run(port)
    C->>S: Connect serial device
    C->>C: Process incoming events
```

The sequence is a conceptual representation
of successful startup.

Optional default configuration loading
may continue without bindings when
the file is missing.

### 19.2. Startup stages

| Stage | Responsibility |
| :--- | :--- |
| Argument parsing | Validate command syntax and compatibility |
| Logging initialization | Configure default console logging |
| Core instantiation | Create the internal components |
| Action registration | Register the five built-in action types |
| Configuration selection | Choose the persistent or temporary source |
| Binding preparation | Validate and establish active assignments |
| Logical startup | Mark Core as running |
| Serial connection | Select and open the device port |
| Event loop | Receive, parse and process incoming messages |

### 19.3. Configuration before communication

The selected configuration is loaded
and applied before entering the normal
serial listening session.

This prevents invalid persistent bindings
from becoming partially active during
device communication.

It also allows configuration failures
to be diagnosed independently of the
connected hardware.

### 19.4. No automatic action execution

Configuration loading and application
do not automatically execute actions.

A configured action is executed when
the engine processes an eligible
ActionEvent or when invoked explicitly
through a programmatic interface.

---

## 20. Runtime Behavior

During a normal listening session,
Core continuously processes incoming
serial messages.

### 20.1. Serial communication settings

| Parameter | Value |
| :--- | :--- |
| Baud rate | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Read timeout | 0 seconds |
| Idle polling delay | Approximately 10 ms |

These settings are defined by the
current implementation.

The CLI does not expose a custom
baud-rate argument.

### 20.2. Event processing

The runtime pipeline is:

```text
USB Serial
    |
    v
SerialManager
    |
    v
EventParser
    |
    v
PoideCore
    |
    v
ActionEngine
    |
    v
Registered Action
```

Only valid ActionEvent objects are
eligible for action execution.

Navigation, page, system, firmware
and diagnostic events are processed
without executing configured actions.

### 20.3. Idle behavior

When no complete serial message is
available, the listening loop waits
approximately 10 milliseconds before
continuing.

This is an idle polling delay.

It is not a guaranteed device response
time or measured end-to-end latency.

### 20.4. Synchronous action processing

Actions are executed sequentially
within the processing flow.

A slow action may delay subsequent
event handling.

Application launchers use Popen and
do not wait for the launched application
to terminate.

However, this does not establish
parallel action execution.

### 20.5. Firmware startup messages

Opening the serial port may reset
some ESP32 development boards.

The device may then transmit its
startup diagnostics and READY event.

The startup LED test introduces
approximately three seconds of
explicit firmware delays.

Core does not require a complete
startup handshake before interpreting
valid action events.

---

## 21. Logging Reference

The standard CLI configures Python
logging with an INFO threshold.

The configured log format is:

```python
"[%(levelname)s] %(message)s"
```

### 21.1. Log levels

| Level | Typical information |
| :--- | :--- |
| DEBUG | Unrecognized protocol messages |
| INFO | Startup, valid events, normal execution and shutdown |
| WARNING | Invalid events and action execution failures |
| ERROR | Configuration and communication failures |

The DEBUG level is normally hidden
under the default CLI configuration.

### 21.2. Initialization messages

Examples:

```text
[INFO] Demo actions configured
[INFO] POIDE Deck Core v0.1.0 initialized
```

Persistent configuration example:

```text
[INFO] Configuration loaded: 'POIDE Deck Example' | Bindings: 7
```

### 21.3. Recognized event messages

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
```

```text
[INFO] [EVENT:PAGE] PageEvent(page=15, total_pages=15, binary='1111')
```

```text
[INFO] [EVENT:SYSTEM] SystemEvent(status='READY')
```

### 21.4. Successful action result

```text
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

### 21.5. Unassigned action result

```text
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

### 21.6. Failed action result

Illustrative output:

```text
[WARNING] [EXECUTION] ID: 04 | EXECUTION_ERROR | ...
```

The remaining message depends on the
exception or validation failure.

### 21.7. Configuration errors

Illustrative output:

```text
[ERROR] Configuration error: ...
```

The exact error message depends on
the configuration failure.

### 21.8. Serial communication errors

Illustrative output:

```text
[ERROR] Serial communication error: ...
```

The detailed error may depend on
the operating system and USB serial
driver.

---

## 22. Action Execution Statuses

ActionEngine provides six structured
execution statuses.

| Status | Meaning | Typical log level |
| :--- | :--- | :--- |
| SUCCESS | Action completed without raising an exception | INFO |
| UNASSIGNED | No binding exists for the identifier | INFO |
| UNKNOWN_ACTION | Required action implementation is not registered | WARNING |
| INVALID_PARAMETERS | Parameters failed expected validation | WARNING |
| EXECUTION_ERROR | Unexpected validation or execution failure | WARNING |
| INVALID_EVENT | Supplied action event is invalid | WARNING |

These statuses describe individual
execution attempts.

They are not application process
exit codes.

### 22.1. Recoverable action errors

A handled action execution failure
does not normally terminate the
complete Core session.

For example, a PyAutoGUI failsafe
exception can produce EXECUTION_ERROR,
after which Core continues processing
subsequent events.

### 22.2. Successful execution limitations

SUCCESS means that the implementation
returned without raising an exception.

It does not independently confirm
all external operating system effects.

An application may reject a keyboard
shortcut even when PyAutoGUI returns
normally.

---

## 23. Controlled Shutdown

To terminate a normal Core session,
focus the terminal where it is running
and press:

```text
Ctrl+C
```

The application entry point handles
KeyboardInterrupt and invokes the
Core shutdown procedure.

### 23.1. Expected shutdown information

Typical messages include:

```text
[INFO] Shutdown requested
[INFO] POIDE Deck Core stopped
```

Additional serial cleanup messages
may appear.

### 23.2. Shutdown responsibilities

The shutdown procedure is responsible for:

- Ending the Core running state.
- Closing the serial connection.
- Clearing buffered serial data through
  the transport cleanup mechanism.
- Returning control to the terminal.

### 23.3. Keyboard focus considerations

Ctrl+C must be delivered to the
terminal running Core.

If another application has focus,
the shortcut may be interpreted
as a normal copy operation instead.

When testing keyboard automation,
return to the Core terminal before
attempting shutdown.

### 23.4. PowerShell terminal selection

During early development, an apparent
shutdown issue was associated with
interaction in the PowerShell terminal.

Leaving the selection state restored
normal operation in the observed session.

The exact cause was not conclusively
established.

If a terminal appears unresponsive,
check whether text selection or another
terminal interaction is interfering
with normal execution.

### 23.5. Shutdown limitations

Controlled shutdown does not automatically
terminate applications launched by
POIDE Deck.

It also does not automatically save
temporary demonstration assignments.

Persistent configuration files remain
available independently of the running
Core process.

---

## 24. Physical Disconnection and Recovery

If the ESP32 is disconnected while
Core is running, serial communication
may fail.

During Windows development, a physical
disconnection produced a serial error
associated with ClearCommError and
PermissionError 13.

The exact error representation depends
on the operating system and driver.

### 24.1. Recovery procedure

1. Stop Core if the session remains active.
2. Reconnect the ESP32.
3. Verify that its serial port is available.
4. Start a new Core session.

For diagnostic recovery:

```powershell
python main.py --demo
```

If the serial port changed:

```powershell
python main.py --demo --port COM6
```

COM6 is illustrative.

Use the actual port assigned to the
reconnected device.

### 24.2. Persistent configuration recovery

A physical disconnection does not
normally require recreating the
configuration file.

Restart Core using the same profile:

```powershell
python main.py --config config/config.example.json
```

### 24.3. Reconnection limitations

Core v0.1.0 does not currently
implement automatic reconnection.

A new listening session is required
after physical communication loss.

Events generated while the device
is disconnected are not recovered
or replayed by the CLI.

---

## 25. Process Exit Codes

Process exit codes describe the
termination status of the CLI.

They are separate from the ActionStatus
values produced by individual actions.

| Exit code | Meaning |
| ---: | :--- |
| 0 | Normal termination |
| 1 | Handled configuration, serial or unexpected application error |
| 2 | Invalid command-line arguments |

These codes describe the normal
application control paths.

External termination or an unhandled
failure outside those paths may
produce different results.

### 25.1. Exit code 0

Typical situations include:

- Displaying command help.
- Controlled shutdown through KeyboardInterrupt.
- Normal return from the Core listening routine.
- No automatically selectable device, when
  handled as a normal return.

A zero exit code does not prove that
every configured action executed successfully.

### 25.2. Exit code 1

Typical situations include:

- Missing explicitly requested configuration.
- Malformed configuration JSON.
- Unsupported configuration schema.
- Invalid action binding.
- Serial communication exception.
- Unexpected application error handled
  by the entry point.

The exact cause should be identified
through the preceding error logs.

### 25.3. Exit code 2

This code is produced by argparse
for invalid CLI argument usage.

Examples:

```powershell
python main.py --config
```

```powershell
python main.py --port
```

```powershell
python main.py --demo --demo-keyboard
```

```powershell
python main.py --unsupported-option
```

These commands are intentionally invalid.

### 25.4. Inspect exit status in PowerShell

Immediately after Core terminates:

```powershell
$LASTEXITCODE
```

Example:

```powershell
python main.py --config config/missing.json

$LASTEXITCODE
```

Expected exit code when the file
does not exist:

```text
1
```

The value should be inspected before
another native process changes it.

### 25.5. Exit status and execution results

The following are independent concepts:

```text
ActionStatus.EXECUTION_ERROR
```

```text
Process exit code 1
```

An individual EXECUTION_ERROR does
not necessarily terminate Core.

Likewise, a normal process exit does
not establish that every preceding
action was successful.

---

## 26. Application-Level Exception Handling

The entry point distinguishes several
runtime termination conditions.

### 26.1. Exception categories

| Exception | Normal handling |
| :--- | :--- |
| KeyboardInterrupt | Report requested shutdown |
| ConfigError | Report configuration error and return 1 |
| SerialException | Report serial error and return 1 |
| Other Exception | Report unexpected application error and return 1 |
| argparse argument error | Terminate with exit code 2 |

The configuration exception hierarchy
includes:

- ConfigValidationError.
- ConfigLoadError.
- ConfigSaveError.

These exceptions derive from ConfigError.

### 26.2. Cleanup mechanism

The main execution block uses a
finally clause to invoke Core shutdown.

Conceptual representation:

```python
try:
    # Configure the selected execution mode.
    # Start Core.
    # Run the serial listening session.

except KeyboardInterrupt:
    # Report requested shutdown.

except ConfigError:
    # Report configuration failure.
    # Return 1.

except serial.SerialException:
    # Report serial communication failure.
    # Return 1.

except Exception:
    # Report unexpected application failure.
    # Return 1.

finally:
    core.stop()
```

This is an explanatory representation,
not a replacement for the actual
application entry point.

The cleanup guarantee applies to
control paths entering the protected
execution block.

It does not guarantee cleanup after
forced process termination, operating
system failure or an exception occurring
before the protected block.

### 26.3. Entry point reference

The authoritative implementation is:

[`core/main.py`](../core/main.py)

---

## 27. Command-Line Usage Recipes

<img align="right" src="../assets/mascot/deck-user.png"
     width="170" alt="POIDE workflow examples">

The following recipes demonstrate
common ways to operate POIDE Deck Core.

All commands assume the working
directory is core/ unless otherwise
specified.

<br clear="all">

### 27.1. First hardware connection

```powershell
python main.py --demo
```

Use the diagnostic demonstration
before introducing operating system
automation.

### 27.2. Connect a specific device

```powershell
python main.py --demo --port COM5
```

Use when automatic selection does
not identify the intended serial port.

### 27.3. Test keyboard shortcuts

```powershell
python main.py --demo-keyboard
```

Use with a controlled test application.

### 27.4. Test application launching

```powershell
python main.py --demo-launcher
```

Verify the configured applications
are available before startup.

### 27.5. Load the public configuration

```powershell
python main.py --config config/config.example.json
```

Use to verify all five built-in
action types through persistent
configuration.

### 27.6. Operate a personal profile

```powershell
python main.py
```

The personal config.json file is
loaded when present.

### 27.7. Load a separate workspace

```powershell
python main.py --config config/workspace.json
```

The workspace file must already
exist and pass validation.

### 27.8. Diagnose an invalid personal profile

```powershell
python main.py --demo
```

The diagnostic demonstration ignores
the invalid default configuration.

### 27.9. Use an explicit profile and port

```powershell
python main.py --config config/workspace.json --port COM5
```

### 27.10. Inspect supported options

```powershell
python main.py --help
```

### 27.11. Run directly through the virtual environment

```powershell
.\.venv\Scripts\python.exe main.py --demo
```

This command does not require prior
virtual environment activation.

---

## 28. Validate Configuration Without Hardware

The current CLI does not implement
a dedicated --validate-config argument.

However, developers can use the
existing Python interfaces to validate
configuration files without opening
a serial connection.

### 28.1. Structural validation

```python
from poide_core.config_manager import ConfigManager

config = ConfigManager.load(
    "config/config.example.json"
)

print(config.name)
print(config.binding_count)
```

This performs structural validation.

It does not validate the functional
availability of every registered action.

### 28.2. Structural and functional validation

```python
from poide_core.core import PoideCore
from poide_core.config_models import ConfigError

core = PoideCore()

try:
    config = core.load_configuration(
        "config/config.example.json"
    )

except ConfigError as error:
    print("Configuration rejected:", error)

else:
    print("Configuration:", config.name)
    print("Bindings:", config.binding_count)
    print("Validation successful")
```

This validates the configuration against
the registered Core action catalog.

It does not execute the configured actions
or open the serial connection.

The selected configuration's application
launchers must still be resolvable in
the current operating system environment.

### 28.3. Basic JSON syntax inspection

Python also provides:

```powershell
python -m json.tool config/config.example.json
```

This can help identify malformed JSON.

It does not enforce the POIDE Deck
configuration schema, action parameter
requirements or every strict decoding rule.

Use the actual configuration subsystem
for authoritative validation.

---

## 29. Optional PowerShell Usage

The following examples use PowerShell
capabilities rather than additional
POIDE Deck CLI arguments.

They are illustrative shell workflows.

### 29.1. Create the default personal configuration

From the Core directory:

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item `
        .\config\config.example.json `
        .\config\config.json
}
```

The conditional check avoids overwriting
an existing personal configuration.

### 29.2. Back up a personal profile

Stop Core before editing or replacing
the active configuration file.

```powershell
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"

Copy-Item `
    .\config\config.json `
    ".\config\config-$timestamp.backup.json"
```

The personal configuration must exist.

Custom backup filenames are not automatically
excluded by the default Git ignore rule.

### 29.3. Capture terminal logs

From the Core directory:

```powershell
python main.py --demo 2>&1 |
    Tee-Object -FilePath .\poide-session.log
```

This uses PowerShell to capture console
output while displaying it in the terminal.

It is not a built-in Core logging feature.

The resulting file may contain local
paths, configuration information and
diagnostic messages.

Review it before publishing or sharing.

### 29.4. Append diagnostic logs

```powershell
python main.py --demo 2>&1 |
    Tee-Object -FilePath .\poide-session.log -Append
```

Appending can combine multiple sessions
into the same file.

Be aware that the CLI does not currently
provide automatic log rotation.

### 29.5. Limitations of shell wrappers

Shell scripts and shortcuts can simplify
Core startup.

However, they do not introduce:

- A system service.
- Automatic device recovery.
- A configuration editor.
- Background action processing.
- A graphical system tray interface.

Those capabilities require separate
implementation.

---

## 30. Troubleshooting

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE runtime debugging">

The following reference covers common
command-line operation problems.

Begin with the simplest execution mode
that can reproduce the issue.

The diagnostic demonstration is normally
the preferred starting point.

<br clear="all">

### 30.1. Environment problems

| Symptom | Suggested check |
| :--- | :--- |
| Python command not found | Verify Python installation and PATH |
| main.py not found | Verify the current working directory |
| ModuleNotFoundError | Install dependencies using the intended interpreter |
| Virtual environment activation blocked | Use its Python executable directly |
| Incorrect Python version | Inspect python --version |

### 30.2. Argument problems

| Symptom | Suggested check |
| :--- | :--- |
| Unrecognized argument | Inspect python main.py --help |
| Expected one argument | Supply the required port or configuration path |
| Arguments not allowed together | Select only one configuration or demo mode |
| Path split into multiple arguments | Enclose paths containing spaces in quotes |

### 30.3. Configuration problems

| Symptom | Suggested check |
| :--- | :--- |
| Configuration not found | Verify the supplied path |
| Default profile not loaded | Verify core/config/config.json |
| Invalid configuration | Inspect the detailed validation message |
| Unknown action type | Check the registered action catalog |
| Changes do not take effect | Save the configuration and restart Core |
| All actions are unassigned | Verify whether a configuration was loaded |
| Demo ignores personal assignments | Expected demonstration isolation |

### 30.4. Serial communication problems

| Symptom | Suggested check |
| :--- | :--- |
| No supported device | Check USB connection, drivers and VID/PID |
| Wrong device selected | Specify the intended port manually |
| Access denied | Close Serial Monitor and competing applications |
| No serial events | Verify firmware and USB data connection |
| Startup messages missing | Reset the device if necessary |
| Physical disconnection | Reconnect and start a new Core session |

### 30.5. Runtime action problems

| Symptom | Suggested check |
| :--- | :--- |
| UNASSIGNED | Verify the active binding and physical page |
| INVALID_EVENT | Verify the protocol event fields |
| INVALID_PARAMETERS | Inspect the configured action parameters |
| EXECUTION_ERROR | Inspect the detailed execution log |
| Keyboard input affects the wrong program | Verify application focus |
| Browser opens but page does not load | Verify network access and destination |
| Application does not launch | Verify executable resolution and permissions |

### 30.6. Shutdown problems

| Symptom | Suggested check |
| :--- | :--- |
| Ctrl+C does not stop Core | Focus the running terminal |
| Terminal appears paused | Check terminal selection state |
| Port remains unavailable | Check for another running process |
| Launched application remains open | Expected process lifecycle behavior |

For a complete diagnostic reference,
see the project troubleshooting documentation.

---

## 31. Security and Responsible Operation

The CLI provides access to an automation
engine that operates with the permissions
of its Python process.

Only trusted configurations and serial
devices should be used.

### Recommended practices

- Avoid unnecessary administrative privileges.
- Review configurations before loading them.
- Verify executable paths and arguments.
- Review configured browser destinations.
- Test keyboard automation in safe applications.
- Keep the PyAutoGUI failsafe enabled.
- Do not include credentials in configuration files.
- Do not publish personal configuration files.
- Review captured logs before sharing them.
- Stop Core before modifying hardware wiring.

### Configuration validation is not sandboxing

A structurally and functionally valid
configuration can still perform unwanted
or potentially harmful operations.

The launcher uses shell=False, but
this does not prevent explicitly
launching powerful executable programs.

The CLI does not restrict the actions
to a dedicated operating system sandbox.

### Serial device trust

Automatic VID/PID detection identifies
candidate devices.

It does not authenticate them.

A device capable of generating valid
action messages could trigger existing
configured bindings.

---

## 32. CLI Testing and Validation

The command-line interface was developed
incrementally throughout Phase 03.

Configuration selection was expanded
during milestone 03.07.

### 32.1. Configuration integration suite

The relevant automated test suite is:

```text
core/tests/test_config_integration.py
```

Its final recorded distribution is:

| Test group | Cases |
| :--- | ---: |
| Engine binding replacement | 7 |
| ConfigManager application | 11 |
| PoideCore configuration loading | 7 |
| CLI integration | 15 |
| Complete logical pipeline | 1 |
| **Total** | **41** |

The 15 CLI integration cases form
a subset of this suite.

### 32.2. CLI integration scenarios

The automated integration tests cover:

- Missing default configuration.
- Valid default configuration.
- Malformed default configuration.
- Default configuration with invalid actions.
- Explicit configuration overriding an invalid default.
- Valid explicit configuration.
- Missing explicit configuration.
- Empty explicit configuration.
- Invalid explicit configuration.
- Manual serial port argument forwarding.
- Diagnostic demonstration independence.
- Keyboard demonstration independence.
- Launcher demonstration independence.
- Incompatible configuration and demonstration arguments.

Some scenarios are combined within
individual test cases.

The test suite uses temporary configurations
and simulated application execution where
appropriate.

### 32.3. Run configuration integration tests

From the Core directory:

```powershell
python -m pip install -r requirements-dev.txt
```

Then execute:

```powershell
python -m pytest tests/test_config_integration.py -q
```

Recorded result:

```text
41 passed in 0.52s
```

### 32.4. Complete regression

```powershell
python -m pytest -q
```

Recorded final Phase 03 result:

```text
680 passed in 1.49s
```

Validation date: November 30, 2026.

### 32.5. Validation scope

The recorded automated results describe
the tested Python implementation.

Physical device integration was validated
separately by the project maintainer.

The test results do not establish:

- Formal code coverage percentages.
- Cross-platform compatibility.
- Guaranteed execution latency.
- Independent security certification.
- Commercial hardware certification.

---

## 33. CLI Acceptance Checklist

The following checklist is intended
for users and developers reproducing
the command-line environment.

It is not a pre-completed acceptance
record.

### Environment

- [ ] Python is available.
- [ ] Production dependencies are installed.
- [ ] The intended Python interpreter is selected.
- [ ] The application entry point is available.
- [ ] The help command works.

### Execution modes

- [ ] The diagnostic demonstration starts.
- [ ] The keyboard demonstration starts.
- [ ] The launcher demonstration starts.
- [ ] The public JSON configuration loads.
- [ ] The default configuration loads when present.
- [ ] A missing default configuration is tolerated.
- [ ] An invalid configuration prevents normal startup.

### Argument handling

- [ ] Manual serial port selection works.
- [ ] Explicit relative configuration paths work.
- [ ] Explicit absolute configuration paths work.
- [ ] Paths containing spaces are handled correctly.
- [ ] Incompatible execution modes are rejected.
- [ ] Missing required argument values are rejected.

### Runtime operation

- [ ] Recognized serial events appear in the log.
- [ ] Assigned actions execute their expected behavior.
- [ ] Unassigned identifiers are handled normally.
- [ ] Navigation does not execute desktop actions.
- [ ] Handled action failures permit subsequent processing.

### Shutdown and recovery

- [ ] Ctrl+C terminates the session normally.
- [ ] The serial connection is released.
- [ ] A new session can reconnect to the device.
- [ ] Persistent configurations remain available.
- [ ] Process exit statuses can be inspected.

---

## 34. Current CLI Limitations

POIDE Deck Core v0.1.0 provides
a functional but deliberately limited
command-line interface.

| Area | Current limitation |
| :--- | :--- |
| Distribution | No standalone CLI executable |
| Configuration editing | No interactive editor |
| Configuration validation | No dedicated validation command |
| Configuration saving | No CLI save command |
| Profile switching | Requires a new session |
| Serial discovery | No dedicated list-ports argument |
| Serial recovery | No automatic reconnection |
| Multiple devices | One selected listening device |
| Serial settings | No CLI baud-rate configuration |
| Logging | Fixed default INFO level |
| Log persistence | No built-in log file argument |
| Version information | No dedicated version argument |
| Execution | Synchronous event handling |
| Background operation | No service or daemon mode |
| Graphical interface | Not implemented |
| Platform | Windows 11 is the only validated environment |

### 34.1. Unsupported argument examples

The following options are not implemented
by the current CLI:

```text
--version
--verbose
--debug
--log-level
--log-file
--list-ports
--baud-rate
--validate-config
--save-config
--profile
--watch
--reconnect
--daemon
```

These names are illustrative examples
of unsupported capabilities.

They must not be interpreted as
available commands.

### 34.2. Programmatic alternatives

Some capabilities not exposed by the
CLI remain accessible through Python
interfaces.

| Capability | Existing Python interface |
| :--- | :--- |
| Structural configuration validation | ConfigManager.load() |
| Functional configuration validation | ConfigManager.apply() |
| Configuration persistence | ConfigManager.save() |
| Action registration | ActionEngine.register_action() |
| Binding inspection | ActionEngine.list_bindings() |
| Device enumeration | SerialManager |
| Execution result inspection | ActionResult |

These interfaces describe Core v0.1.0.

They are not a separately versioned
public SDK.

---

## 35. Future CLI Evolution

Possible future CLI improvements
include:

- Dedicated version reporting.
- Configurable logging levels.
- Serial port listing.
- Configuration validation commands.
- Profile inspection commands.
- Improved device diagnostics.
- Additional platform-specific options.
- Packaging and installation improvements.

These are potential improvements,
not implemented functionality or
additional official roadmap commitments.

The CLI will remain subject to the
requirements of future project phases.

POIDE Deck Studio is planned to provide
a graphical alternative for interacting
with the underlying Core architecture.

The final relationship between Studio
and the CLI will be determined during
future development.

---

## 36. Development Status

The command-line interface supports
the completed functional scope of
Phase 03 — POIDE Deck Core.

Current capabilities include:

- [x] Application startup and shutdown.
- [x] Command-line help.
- [x] Automatic serial device selection.
- [x] Interactive candidate selection.
- [x] Manual serial port selection.
- [x] Diagnostic demonstration.
- [x] Keyboard demonstration.
- [x] Application and browser demonstration.
- [x] Default persistent configuration.
- [x] Explicit persistent configuration.
- [x] Mutually exclusive execution modes.
- [x] Structured application logging.
- [x] Configuration error handling.
- [x] Serial communication error handling.
- [x] Process exit status reporting.

These capabilities were integrated
without requiring changes to firmware
v0.4.

---

## 37. AI-Assisted Development

Artificial intelligence tools were used
to assist with the development of
the command-line interface, including:

- Argument design.
- Application startup architecture.
- Error-handling logic.
- Configuration integration.
- Automated test design.
- Technical explanations.
- Troubleshooting.
- Documentation.

The project maintainer established
the functional requirements, approved
the implementation decisions, integrated
the source code and performed local
software and hardware validation.

AI assistance does not constitute
independent certification of quality,
security or authorship.

For additional information, see the
[AI Usage Declaration](../AI-USAGE.md).

---

## 38. Quick Command Reference

| Objective | Command |
| :--- | :--- |
| Display help | `python main.py --help` |
| Start normally | `python main.py` |
| Select a specific port | `python main.py --port COM5` |
| Diagnostic demonstration | `python main.py --demo` |
| Keyboard demonstration | `python main.py --demo-keyboard` |
| Launcher demonstration | `python main.py --demo-launcher` |
| Load public example | `python main.py --config config/config.example.json` |
| Load custom profile | `python main.py --config config/custom.json` |
| Combine profile and port | `python main.py --config config/custom.json --port COM5` |
| Enumerate ports with PySerial | `python -m serial.tools.list_ports -v` |
| Run automated tests | `python -m pytest -q` |
| Inspect process exit status | `$LASTEXITCODE` |
| Stop a running session | Ctrl+C in the Core terminal |

The PySerial, pytest and PowerShell
commands are supporting tools rather
than POIDE Deck CLI arguments.

---

## 39. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [Getting Started](getting-started.md) | Installation and first execution |
| [Core Architecture](core-architecture.md) | Internal software design |
| [Persistent Configuration](configuration.md) | JSON schema and configuration API |
| [Action Catalog](actions.md) | Built-in actions and extensibility |
| [Serial Protocol](serial-protocol.md) | Firmware-to-host communication |
| [Example Configuration](../core/config/config.example.json) | Public configuration template |
| [Application Entry Point](../core/main.py) | CLI implementation |
| [Changelog](../CHANGELOG.md) | Development history |
| [AI Usage Declaration](../AI-USAGE.md) | Development transparency |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |

The command-line interface is part of
POIDE Deck Core, distributed under
the project's [MIT License](../LICENSE),
subject to applicable licensing conditions
and available contributor rights.

---

<div align="center">

  <img src="../assets/mascot/developer.png"
       width="180"
       alt="POIDE software developer">

  <p>
    <strong>
      Configure. Connect. Execute.
    </strong>
  </p>

  <p>
    Your terminal.<br>
    Your configuration.<br>
    Your POIDE Deck.
  </p>

  <a href="../README.md">Main Project</a> |
  <a href="../core/README.md">Core Documentation</a> |
  <a href="../core/README.es.md">Español</a>

</div>

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
