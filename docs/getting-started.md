
# POIDE Deck — Getting Started

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_11_x64-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Distribution-Windows_Installer-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Regression_Tests-1474_Passed-2E7D32?style=for-the-badge">

  <p><strong>Build. Learn. Document. Share.</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="studio.md">Studio Documentation</a> |
    <a href="windows-installer.md">Windows Installer</a> |
    <a href="../README.es.md">Español</a>
  </p>

</div>

---

## Overview

<img align="right" src="../assets/mascot/welcome.png"
     width="160" alt="POIDE mascot welcoming you">

Welcome to POIDE Deck!

This guide explains how to reproduce the Cardboard Edition
hardware, upload the ESP32 firmware and configure desktop
automation actions using Studio or the independent Core CLI.

Studio is available as a standalone Windows application
and as a conventional Windows installer.

Regular Studio users do not need to configure a Python
development environment when using a complete packaged
distribution.

Developers and contributors may continue to execute
Studio and Core directly from the project source code.

POIDE Deck combines a physical input controller with a
Python-based desktop automation engine.

The ESP32 detects button presses and manages navigation
pages, while Core executes configurable actions on the
host operating system.

No programming experience is required to edit action assignments
using Studio. Manual JSON configuration remains available through
the independent Core workflow.

Basic electronics knowledge is recommended when assembling
the physical device.

<br clear="all">

| Component | Current version or status |
| :--- | :--- |
| Hardware edition | Cardboard Edition |
| Firmware | v0.4 |
| Desktop Core | v0.1.0 |
| Configuration schema | Version 1 |
| Validated platform | Windows 11 x64 |
| Validated Python version | 3.11.9 |
| Studio distribution | Standalone and Windows installer |
| Application settings | JSON, schema version 1 |
| Background operation | Supported |
| Automatic device connection | Supported |
| Automatic device recovery | Supported |
| Graphical interface | Studio v0.1.0 |
| Project status | Experimental, under active development |

If you already have a functional POIDE Deck v0.4 device,
proceed directly to [Install and Run Studio](#install-and-run-studio)
or the independent Core installation section.

Studio can also be installed, opened and used to prepare
profiles without a connected physical device.

---

## 1. Requirements

### 1.1. Hardware

| Component | Quantity |
| :--- | ---: |
| Compatible ESP32 development board | 1 |
| Normally open mechanical switches | 8 |
| Red LEDs | 4 |
| 220 Ω resistors | 4 |
| USB data cable | 1 |
| Cardboard enclosure | 1 |
| Connecting wires | As needed |

Recovered mechanical keyboard switches can be used
to reproduce the original Cardboard Edition.

Recommended tools:

- Multimeter.
- Breadboard for initial testing.
- Soldering equipment for permanent assembly.
- Suitable electrical insulation.
- Basic cutting and mounting tools.

Verify that your ESP32 board exposes all required GPIOs.

Not every ESP32 variant is compatible with the
original pin assignment.

### 1.2. Firmware development software

- Arduino IDE.
- Espressif ESP32 board support package.
- Appropriate USB serial drivers.

These tools are required when uploading or modifying
the firmware.

They are not required for everyday use of an already
programmed POIDE Deck device.

### 1.3. Desktop software

Desktop software requirements depend on the selected
execution method.

#### Installed or standalone Studio

- Windows 11 x64, the validated Windows platform.
- Complete POIDE Deck Studio distribution.
- Available disk space for installation and application data.
- Compatible USB serial drivers when using physical hardware.
- A functional graphical desktop environment.

The Windows installer includes the required Python,
Qt, PySide6 and application runtime resources.

Regular users do not need to install:

- Python.
- PySide6.
- PyInstaller.
- Inno Setup.
- Git.
- A Python virtual environment.

The same runtime independence applies to the complete
standalone application distribution.

The physical POIDE Deck device is not required for
application installation or profile editing.

#### Source development and independent Core CLI

- Windows 11.
- Python 3.11.
- Git, recommended for obtaining the source code.
- PowerShell or another compatible terminal.
- A text editor for source code or manual configuration editing.

POIDE Deck Core and Studio were validated using
Python 3.11.9 on Windows 11.

Studio uses PySide6 / Qt Quick 6.12.1.

Distribution generation additionally requires the
documented packaging tools.

Linux, macOS and native Windows ARM64 distributions
have not been validated.

For distribution architecture and build requirements,
see [Windows Application Distribution](distribution.md).

### 1.4. Internet access

Internet access may be required to:

- Download a published application distribution.
- Download the repository.
- Install Arduino IDE and board packages.
- Install Python development dependencies.
- Obtain compatible USB serial drivers.
- Execute actions involving online resources.

Once the complete Windows installer has been obtained,
application installation does not require Internet access.

Offline installation and execution were validated
within Windows Sandbox.

Core communication, profile management, persistent
application settings, local application launching and
keyboard automation operate locally.

Online actions remain subject to normal network
connectivity requirements.

---

## 2. Obtain the Source Code

This section is required for hardware reproduction,
firmware development, source execution and contribution
to the project.

Users of an existing programmed POIDE Deck device may
skip repository acquisition when installing Studio
through its packaged Windows distribution.

Open PowerShell and execute:

```powershell
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck
```

Alternatively, download the repository ZIP from GitHub
and extract its contents into a local directory.

Repository:

https://github.com/Elluis9550/poide-deck

The repository contains the firmware, desktop software,
configuration template and technical documentation.

The firmware and desktop core use independent
version numbers.

A firmware release archive may not contain the latest
desktop software. Use a repository revision that includes
Core v0.1.0 when following the desktop instructions.

---

## 3. Assemble the Hardware

<img align="right" src="../assets/mascot/engineer.png"
     width="180" alt="POIDE hardware engineer">

Disconnect USB power before wiring or modifying
the circuit.

Identify the normally open switch contacts using
a continuity test if necessary.

The original Cardboard Edition uses six action switches,
two navigation switches and four binary LED indicators.

<br clear="all">

### 3.1. Mechanical switch connections

| Switch | GPIO | Function |
| :--- | ---: | :--- |
| SW1 | 25 | Action slot 1 |
| SW2 | 26 | Action slot 2 |
| SW3 | 27 | Action slot 3 |
| SW4 | 32 | Action slot 4 |
| SW5 | 33 | Action slot 5 |
| SW6 | 14 | Action slot 6 |
| SW7 | 18 | Previous page |
| SW8 | 19 | Next page |

Connect each switch between its assigned GPIO and GND.

The firmware enables internal pull-up resistors.

A switch press produces a LOW reading, while a released
switch normally produces a HIGH reading.

```text
GPIO ---- Switch ---- GND
```

### 3.2. Binary LED connections

| LED weight | GPIO |
| ---: | ---: |
| 1 | 4 |
| 2 | 22 |
| 4 | 23 |
| 8 | 13 |

Connect each GPIO through its own 220 Ω resistor
to the LED anode.

Connect the LED cathode to GND.

```text
GPIO ---- 220 Ω ---- LED ---- GND
                     A   K
```

Each LED must have its own current-limiting resistor.

### 3.3. Electrical precautions

- Disconnect power before changing wiring.
- Use a common ground.
- Verify the ESP32 board pinout.
- Check LED polarity.
- Never apply 5 V directly to an ESP32 GPIO.
- Inspect solder joints and exposed connections.
- Check for accidental short circuits.
- Do not bypass current-limiting resistors.

Use a breadboard to verify the circuit before
permanent assembly when possible.

<div align="center">

  <img src="images/cardboard-edition.jpg"
       width="65%"
       alt="POIDE Deck Cardboard Edition">

  <p><em>POIDE Deck v0.4 — Cardboard Edition</em></p>

</div>

For detailed hardware information, see:

[Hardware Documentation](hardware.md).

---

## 4. Configure Arduino IDE

1. Install Arduino IDE from:

   https://www.arduino.cc/en/software

2. Open Preferences.

3. Add the Espressif board manager URL if required:

   ```text
   https://espressif.github.io/arduino-esp32/package_esp32_index.json
   ```

4. Open Boards Manager.

5. Install **esp32 by Espressif Systems**.

6. Connect the ESP32 using a USB data cable.

7. Select the board corresponding to your actual
   hardware.

8. Select its serial port under Tools.

The exact board model and tested ESP32 board-package
version have not yet been formally recorded.

No additional third-party Arduino libraries are
required by the supplied v0.4 sketch.

---

## 5. Upload the Firmware

Open the following file in Arduino IDE:

```text
firmware/poide_deck/poide_deck.ino
```

Verify that the selected board and serial port
are correct.

Compile the sketch using the Verify command.

Upload the firmware to the ESP32.

If your board requires manual bootloader entry,
follow its manufacturer's instructions.

After uploading, open Arduino IDE Serial Monitor
and configure the baud rate to:

```text
115200
```

Reset the board if necessary to observe the
complete startup sequence.

---

## 6. Verify Firmware Startup

The firmware tests the four LEDs individually
for 500 ms each.

It then illuminates all four LEDs for one second
before restoring the active page indication.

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

Page 1 should be active after startup.

Only the LED corresponding to weight 1 should
remain illuminated.

The Spanish diagnostic strings are intentional
and match the current firmware.

The ESP32 bootloader may produce additional
messages before the application startup sequence.

---

## 7. Test Actions and Navigation

### 7.1. Verify action switches

While page 1 is active, press SW1 and SW6.

Expected output:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 06 | PAGE: 1 | SW: 6
```

### 7.2. Verify forward navigation

Press SW8, then SW1.

Expected output:

```text
[NAV] NEXT
[PAGE] 02/15 | BIN: 0010
[ACTION] ID: 07 | PAGE: 2 | SW: 1
```

Page 2 should be represented by the LED of weight 2.

### 7.3. Verify backward navigation

Press SW7 twice to return to page 1 and wrap
to page 15.

Then press SW6.

Expected output:

```text
[NAV] PREV
[PAGE] 01/15 | BIN: 0001
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

All four LEDs should be illuminated on page 15.

Press SW8 to wrap back to page 1.

### 7.4. Verify button debouncing

Hold an action switch for several seconds.

A held switch should not continuously generate
repeated action events.

Release it before pressing again.

The firmware uses an independent debounce interval
of 30 ms for each switch.

### 7.5. Understand action identifiers

Each page provides six configurable action slots.

The identifier is calculated using:

```text
Action ID = (Page - 1) * 6 + Switch
```

| Page | Available action identifiers |
| ---: | :--- |
| 1 | 01–06 |
| 2 | 07–12 |
| 3 | 13–18 |
| ... | ... |
| 14 | 79–84 |
| 15 | 85–90 |

The identifiers represent physical input positions.

Their actual software behavior is defined by
POIDE Deck Core.

For more information, see:

- [Serial Protocol](serial-protocol.md)
- [Firmware Documentation](firmware.md)

---

## 8. Hardware Acceptance Checklist

Before proceeding to desktop automation, verify
the following conditions:

- [ ] Firmware compiles and uploads successfully.
- [ ] All four LEDs pass the startup test.
- [ ] Page 1 is displayed after reset.
- [ ] All six action switches produce their expected IDs.
- [ ] Both navigation switches work correctly.
- [ ] Navigation wraps between pages 1 and 15.
- [ ] LED states match the binary page number.
- [ ] All 90 action slots can be verified.
- [ ] A held switch does not repeatedly emit actions.

This checklist is intended for reproducing and testing
an individual hardware build.

It is not a record of completed testing.

---

## Install and Run Studio

<img align="right" src="../assets/mascot/deck-user.png"
     width="160" alt="POIDE Deck user">

Studio is the graphical desktop application for
configuring and operating POIDE Deck.

It integrates the Core automation engine directly
and does not require a separate Core CLI process.

Three execution methods are supported:

| Execution method | Intended audience |
| :--- | :--- |
| Windows installer | Regular users |
| Standalone distribution | Portable execution and distribution testing |
| Source execution | Developers and contributors |

The Windows installer is the recommended installation
method for regular users when an appropriate release
artifact is available.

<br clear="all">

### Install Studio using the Windows installer

The Windows installation artifact is named:

```text
POIDE-Deck-Setup.exe
```

Published application releases and their associated
verification information are made available through
the project release repository:

https://github.com/Elluis9550/poide-deck/releases

Only use artifacts corresponding to an actual published
release or an explicitly identified trusted test build.

A generated development or release candidate artifact
does not automatically represent a published release.

#### Verify the installation artifact

Compare the downloaded installer's SHA-256 checksum
with the corresponding checksum provided for that
specific release artifact.

```powershell
Get-FileHash ".\POIDE-Deck-Setup.exe" -Algorithm SHA256
```

The current project distribution does not include
a project-level Authenticode signature.

Windows may display publisher verification or
reputation-related warnings.

Review the artifact origin and integrity before
proceeding with installation.

Do not execute an installer obtained from an
unverified distribution source.

#### Installation procedure

1. Execute POIDE-Deck-Setup.exe.
2. Select English or Spanish.
3. Review the installation welcome screen.
4. Review the project license.
5. Select the desired installation directory.
6. Optionally enable desktop shortcut creation.
7. Confirm the installation configuration.
8. Complete the installation process.
9. Launch POIDE Deck Studio.

The default installation directory is:

```text
%LOCALAPPDATA%\Programs\POIDE Deck Studio\
```

Studio uses a per-user installation model.

Administrative privileges are not normally required
for installation into the default directory.

The installer creates a Start Menu shortcut and
registers the application within Windows installed
applications.

Python and PySide6 do not need to be installed
separately.

Installation does not require Internet connectivity
once the complete installer is available.

For installer architecture, lifecycle management
and detailed configuration, see:

[Windows Installer](windows-installer.md).

### Run the standalone distribution

Studio may also be executed directly from the
complete standalone application directory.

The expected distribution structure is:

```text
POIDE Deck Studio/
|-- POIDE Deck Studio.exe
`-- _internal/
```

Keep the executable and the complete internal
runtime directory together.

Do not move or distribute the executable by itself.

Launch:

```text
POIDE Deck Studio.exe
```

The standalone distribution does not require the
project repository or a Python virtual environment.

### Run Studio from source

Source execution remains available for developers
and contributors.

From the repository root, with Python 3.11 installed:

```powershell
py -3.11 -m venv studio/.venv

& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt

& .\studio\.venv\Scripts\python.exe studio/main.py
```

Studio loads Core components directly from the repository.

A separate Core process is not required.

### First application startup

On a clean installation, Studio starts with:

- An empty initial profile.
- Default application preferences.
- Automatic Windows startup disabled.
- Background startup disabled.
- Automatic connection disabled.
- Automatic reconnection disabled.

Previously stored application preferences may be
recovered when Studio is launched by the same
Windows user.

The main interface remains available even when
no compatible physical device is connected.

### Connect the physical device

Connect the programmed ESP32 using a USB data cable.

The current Cardboard Edition prototype uses a
Silicon Labs CP210x USB-to-UART bridge.

| Property | Value |
| :--- | :--- |
| USB vendor ID | 10C4 |
| USB product ID | EA60 |
| Communication rate | 115200 baud |

Windows must expose the USB device as an accessible
serial communication port.

The Studio installer does not install USB serial
drivers or upload firmware to the ESP32.

If the required driver is unavailable, obtain the
appropriate driver from the hardware manufacturer.

Close Arduino Serial Monitor, Core CLI or other
applications that may already be using the port.

Refresh the Studio device list, select the appropriate
COM port and click Connect.

Wait until the firmware reaches the Ready state.

A serial connection alone does not indicate that
firmware initialization has completed.

### Configure and test your first action in Studio

1. Select New and create a profile, or open an existing JSON profile.
2. Select editing page 1 and action switch SW1.
3. Choose Debug Log and enter a diagnostic message.
4. Click Apply Action.
5. Save the profile using the toolbar.
6. Close Core CLI or Arduino Serial Monitor if either is using the port.
7. Connect the ESP32 to the computer.
8. Refresh the compatible port list, select the device and click Connect.
9. Wait until the device reaches Ready.
10. With the physical device on page 1, press SW1.
11. Verify the execution result in Event Log.

Actions execute automatically once the device is connected and Ready.

The editing page does not change the physical device page.
Use the physical navigation switches to select the desired page.

To manage profiles, configure other actions or troubleshoot Studio,
consult the [Studio documentation](studio.md).

### Configure application preferences

Open Settings from the Studio toolbar.

Application preferences include:

| Preference | Purpose |
| :--- | :--- |
| Start with Windows | Launches Studio when the current Windows user signs in. |
| Start in background | Starts Studio in the system tray when available. |
| Automatic connection | Attempts to connect the appropriate device during startup. |
| Automatic reconnection | Attempts recovery after unexpected disconnection. |
| Startup profile | Determines which profile is loaded during initialization. |

The startup profile may be configured to:

- Start with an empty profile.
- Restore the last remembered profile.
- Restore an explicitly selected default profile.

Select Save to apply the modified preferences.

Cancel discards unapplied modifications.

Application preferences are stored separately from
personal profile files:

```text
%LOCALAPPDATA%\POIDE\POIDE Deck Studio\settings.json
```

The stored preferences may be shared between source,
standalone and installed application executions
within the same Windows user environment.

For the complete settings reference, see:

[Studio Application Settings](studio-settings.md).

### Enable automatic device connection

First establish a successful manual connection
to the intended physical device.

Wait until the firmware reaches Ready.

Studio remembers the recognized communication
port and persistent USB identity when available.

Enable automatic connection through Settings.

When Studio is restarted, it attempts to recognize
the preferred physical device independently of its
previous COM port assignment.

An ambiguous or unavailable preferred device is
not silently replaced with another device.

Automatic startup connection is skipped if required
application settings or startup profile recovery fails.

### Enable automatic reconnection

Automatic reconnection can be enabled independently
of automatic startup connection.

After an unexpected serial disconnection, Studio
may schedule reconnection attempts using progressive
retry intervals.

Intentional disconnection suppresses automatic
recovery until a subsequent eligible connection.

Persistent USB identification is required for reliable
identity-based device recovery.

For the complete connection architecture, see:

[Automatic Device Connection and Recovery](device-connection.md).

### Use Studio in the background

When the native system tray is available, closing
the main window hides Studio instead of terminating
the application.

The physical device and action runtime remain
operational while Studio is hidden.

Use the tray icon to:

- Restore the main Studio window.
- Review device connection status.
- Exit the application completely.

Minimizing the application retains normal taskbar
minimization behavior.

Complete termination respects unsaved profile changes
and releases the device communication port.

Opening Studio again while an existing supported
instance is running restores that instance rather
than intentionally creating another runtime session.

For additional information, see:

[Studio Background Operation](studio-background.md).

### Update or reinstall Studio

Before replacing application installation files,
exit Studio completely using the system tray.

Execute the appropriate replacement installer.

The application uses a stable installation identity
and keeps personal preferences outside the normal
installation payload.

Existing startup registration may be migrated to
the installed executable.

No automatic application update service is currently
provided.

Maintain independent backups of important personal
profiles before replacing application files.

### Uninstall Studio

Studio can be removed using:

- Windows installed applications.
- The Start Menu uninstall shortcut.
- The generated application uninstaller.

The standard uninstaller removes the application
and installer-created Windows integration.

The personal application settings directory and
profiles stored outside the installation directory
are preserved.

An existing Windows startup entry is removed when
it belongs to the installation being uninstalled.

Uninstalling Studio does not upload or remove
firmware from the physical ESP32 device.

The following numbered sections describe the independent Core CLI
workflow. Installing and running the CLI is not necessary to use Studio.

---

## 9. Install POIDE Deck Core

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

POIDE Deck Core is the desktop automation engine
responsible for receiving firmware events and
executing configured software actions.

The current version is distributed as Python
source code.

Studio provides a graphical alternative to the independent Core CLI.

Standalone Studio execution and native Windows installation
are now implemented and functionally validated.

The following instructions remain specific to the independent
Core command-line application and its Python environment.

Regular users of the packaged Studio application do not need
to complete the Core CLI installation procedure.

<br clear="all">

### 9.1. Install Python

Download Python from:

https://www.python.org/downloads/

Python 3.11.9 is the validated interpreter version.

If using the Windows installer, ensure that Python
is available from the terminal.

Verify the installation:

```powershell
python --version
```

Reference output:

```text
Python 3.11.9
```

Other Python versions may work, but compatibility
has not been formally established.

### 9.2. Open the Core directory

From the repository root:

```powershell
cd core
```

All subsequent desktop commands in this guide
assume that the working directory is `core/`.

### 9.3. Create a virtual environment

```powershell
python -m venv .venv
```

This creates an isolated Python environment for
POIDE Deck Core and its dependencies.

### 9.4. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

PowerShell should normally display the virtual
environment name before the command prompt:

```text
(.venv) PS ...
```

### 9.5. Install production dependencies

```powershell
python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

The current production dependencies are:

| Dependency | Purpose |
| :--- | :--- |
| PySerial | Communication with the ESP32 |
| PyAutoGUI | Keyboard automation |

Dependency versions are not currently pinned.

The actual versions installed may therefore vary.

### 9.6. PowerShell activation alternative

If PowerShell prevents virtual environment activation,
you can use the environment's Python executable directly.

This avoids changing the system execution policy.

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run Core:

```powershell
.\.venv\Scripts\python.exe main.py --help
```

If using this alternative, replace `python` in the
remaining commands with:

```text
.\.venv\Scripts\python.exe
```

### 9.7. Verify the installation

```powershell
python main.py --help
```

Expected usage:

```text
usage: main.py [-h] [--port PORT]
               [--config CONFIG | --demo |
                --demo-keyboard | --demo-launcher]
```

If the command displays the available arguments
without import errors, the desktop environment
is ready for initial testing.

---

## 10. Connect POIDE Deck Core

### 10.1. Prepare the device

Connect the ESP32 using a USB data cable.

Close Arduino IDE Serial Monitor and any other
application that may be using the serial port.

Only one application should access the device's
serial port at a time.

### 10.2. Start the diagnostic demonstration

```powershell
python main.py --demo
```

Core searches for supported serial candidates.

The reference device uses a Silicon Labs CP210x
USB-to-UART bridge.

| Identifier | Value |
| :--- | :--- |
| VID | `0x10C4` |
| PID | `0xEA60` |

When exactly one supported candidate is detected,
Core selects its serial port automatically.

When multiple candidates are detected, Core provides
interactive port selection.

Candidate detection does not authenticate the
connected device.

### 10.3. Specify a serial port manually

If automatic detection does not identify your device,
use the `--port` argument:

```powershell
python main.py --demo --port COM5
```

Replace `COM5` with the serial port assigned
to your ESP32.

COM5 was used during development and is not a
fixed requirement.

### 10.4. Verify the first software action

Ensure that page 1 is active.

Press SW1.

Expected application output includes:

```text
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Press SW2.

Expected output includes:

```text
[INFO] [DEBUG ACTION] Second action executed!
[INFO] [EXECUTION] ID: 02 | SUCCESS | debug.log
```

Press SW7 from page 1 to navigate to page 15.

Press SW6.

Expected output includes:

```text
[INFO] [DEBUG ACTION] POIDE Deck is alive!
[INFO] [EXECUTION] ID: 90 | SUCCESS | debug.log
```

The diagnostic demonstration only writes messages
to the application log.

It does not send keyboard input or launch applications.

### 10.5. Stop Core

Press:

```text
Ctrl+C
```

in the terminal running Core.

The application should close its serial connection
and finalize its execution.

---

## 11. Explore Desktop Automation

<img align="right" src="../assets/mascot/deck-user.png"
     width="180" alt="POIDE mascot using the Deck">

POIDE Deck Core provides three independent
demonstration modes.

These modes create temporary action assignments
without modifying persistent configuration files.

They ignore the default personal configuration.

Stop the current Core session before starting
another demonstration.

<br clear="all">

### 11.1. Keyboard demonstration

```powershell
python main.py --demo-keyboard
```

Page 1 assignments:

| Switch | Action ID | Behavior |
| :---: | ---: | :--- |
| SW1 | 1 | Ctrl+A |
| SW2 | 2 | Ctrl+C |
| SW3 | 3 | Ctrl+V |
| SW4 | 4 | Enter |
| SW5 | 5 | Decrease volume |
| SW6 | 6 | Increase volume |

To verify the keyboard actions:

1. Open Notepad.
2. Type a short test message.
3. Keep Notepad focused.
4. Press SW1 to select the text.
5. Press SW2 to copy the selected text.
6. Press SW4 to insert a line break.
7. Press SW3 to paste the copied content.
8. Verify the volume controls using SW5 and SW6.

Depending on the active selection, pressing Enter
may replace the selected text. The copied content
remains available for the paste operation.

Keyboard actions affect the currently focused
application.

Do not test shortcuts while sensitive documents,
administrative tools or important applications
are focused.

### 11.2. Application and browser demonstration

Stop the keyboard demonstration and execute:

```powershell
python main.py --demo-launcher
```

Page 1 assignments:

| Switch | Action ID | Behavior |
| :---: | ---: | :--- |
| SW1 | 1 | Open Notepad |
| SW2 | 2 | Open Calculator |
| SW3 | 3 | Open File Explorer |
| SW4 | 4 | Open GitHub |
| SW5 | 5 | Open the POIDE Deck repository |
| SW6 | 6 | Open the POIDE Instagram page |

The application launchers require the corresponding
Windows executables to be available.

If a required executable cannot be resolved,
the launcher demonstration may fail during
configuration rather than execution.

An Internet connection is required to access
the online destinations.

### 11.3. Available action types

Core currently supports:

| Action type | Purpose |
| :--- | :--- |
| `debug.log` | Write diagnostic messages |
| `keyboard.press` | Execute individual keyboard presses |
| `keyboard.hotkey` | Execute keyboard combinations |
| `application.launch` | Launch Windows executables |
| `browser.open` | Open HTTP or HTTPS URLs |

These action types can be assigned to any
of the 90 available action identifiers.

---

## 12. Load the Public Example Configuration

POIDE Deck Core includes a public JSON configuration
template:

```text
config/config.example.json
```

Stop any running demonstration.

Start Core using the template:

```powershell
python main.py --config config/config.example.json
```

Expected configuration log:

```text
[INFO] Configuration loaded: 'POIDE Deck Example' | Bindings: 7
```

The example configuration contains:

| Page | Switch | Action ID | Behavior |
| ---: | :---: | ---: | :--- |
| 1 | SW1 | 1 | Open Notepad |
| 1 | SW2 | 2 | Copy |
| 1 | SW3 | 3 | Paste |
| 1 | SW4 | 4 | Open the POIDE Deck repository |
| 1 | SW5 | 5 | Decrease volume |
| 1 | SW6 | 6 | Increase volume |
| 15 | SW6 | 90 | Diagnostic logging |

The remaining 83 action identifiers are unassigned.

To verify an unassigned action, navigate to page 2
and press SW1.

Expected output includes:

```text
[INFO] [EXECUTION] ID: 07 | UNASSIGNED
```

An unassigned action is a normal condition,
not an application error.

---

## 13. Create a Personal Configuration

The public template should remain available
as a reference configuration.

Create a separate personal configuration file:

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

This command creates the personal configuration
only when it does not already exist.

The resulting file is:

```text
config/config.json
```

The repository excludes this default personal
configuration through its `.gitignore` rules.

Other custom configuration files are not
automatically excluded.

### 13.1. Start Core with the personal configuration

```powershell
python main.py
```

Core automatically loads the default configuration
when it exists.

If the default configuration does not exist,
Core starts without action assignments.

If the default configuration exists but is invalid,
Core rejects startup before serial communication begins.

---

## 14. Configure Your First Custom Action

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="POIDE engineer">

Action assignments are stored in JSON files.

Changing an action does not require modifying
the firmware or Python source code.

For this exercise, create a separate configuration
instead of overwriting your personal profile.

<br clear="all">

### 14.1. Create a new profile

Create the following file using a text editor:

```text
config/first-profile.json
```

Add the following content:

```json
{
    "schema_version": 1,
    "name": "My First POIDE Profile",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "My first custom action!"
            }
        },
        {
            "action_id": 2,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "c"]
            }
        },
        {
            "action_id": 3,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "v"]
            }
        },
        {
            "action_id": 4,
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe",
                "args": []
            }
        },
        {
            "action_id": 5,
            "action_type": "browser.open",
            "parameters": {
                "url": "https://github.com/Elluis9550/poide-deck"
            }
        },
        {
            "action_id": 6,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "volumeup"
            }
        }
    ]
}
```

Save the file using UTF-8 encoding without a BOM.

This profile demonstrates all five currently
supported action types.

### 14.2. Understand the configuration structure

| Field | Description |
| :--- | :--- |
| `schema_version` | Configuration format version |
| `name` | Descriptive configuration name |
| `bindings` | Array of action assignments |
| `action_id` | Unique identifier from 1 to 90 |
| `action_type` | Registered action type |
| `parameters` | Action-specific settings |

Each binding associates one action identifier
with one registered action type and its parameters.

### 14.3. Load the custom profile

Stop Core if it is running.

Execute:

```powershell
python main.py --config config/first-profile.json
```

Expected output includes:

```text
[INFO] Configuration loaded: 'My First POIDE Profile' | Bindings: 6
```

Ensure that page 1 is active.

Press SW1.

Expected output:

```text
[INFO] [DEBUG ACTION] My first custom action!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

You have now configured and executed your first
custom POIDE Deck action.

### 14.4. Modify an existing action

Stop Core using Ctrl+C.

In `first-profile.json`, change the diagnostic message to:

```json
"parameters": {
    "message": "My configuration has been updated!"
}
```

Save the file.

Restart Core:

```powershell
python main.py --config config/first-profile.json
```

Press SW1 again.

Expected output:

```text
[INFO] [DEBUG ACTION] My configuration has been updated!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

This verifies that action behavior can be modified
through persistent configuration without recompiling
or reflashing the firmware.

Core does not automatically reload modified files.

Restart the application after changing a configuration.

---

## 15. Configuration Rules

The current JSON configuration format uses
schema version 1.

The following rules apply:

- The root object must contain exactly
  `schema_version`, `name` and `bindings`.
- The schema version must be the integer 1.
- The configuration name must not be empty.
- Each binding must contain exactly
  `action_id`, `action_type` and `parameters`.
- Action identifiers must be integers between 1 and 90.
- Each identifier can appear only once.
- Action types must be registered in Core.
- Parameters must be valid JSON objects.
- Action-specific parameters must pass validation.
- Duplicate JSON keys are rejected.
- Non-finite numeric values are rejected.
- Empty and partial configurations are supported.

For example, the following configuration
is valid and contains no assigned actions:

```json
{
    "schema_version": 1,
    "name": "Empty Profile",
    "bindings": []
}
```

### Configuration validation

Core performs two levels of validation:

1. Structural validation of the JSON document.
2. Functional validation of each configured action.

All assignments must pass validation before the
configuration is applied to the action engine.

A configuration with a single invalid binding
is rejected rather than partially applied.

Loading a configuration does not automatically
execute its actions.

For advanced configuration usage, see:

[POIDE Deck Core Documentation](../core/README.md).

---

## 16. Command-Line Reference

All commands assume that the working
directory is `core/`.

| Command | Purpose |
| :--- | :--- |
| `python main.py` | Load the default personal configuration |
| `python main.py --demo` | Run the diagnostic demonstration |
| `python main.py --demo-keyboard` | Run the keyboard demonstration |
| `python main.py --demo-launcher` | Run the launcher demonstration |
| `python main.py --config PATH` | Load a custom JSON configuration |
| `python main.py --port COM5` | Manually specify the serial port |
| `python main.py --help` | Display available arguments |

The `--port` argument can be combined
with any execution mode.

Example:

```powershell
python main.py --config config/first-profile.json --port COM5
```

The `--config` argument and demonstration modes
are mutually exclusive.

Only one configuration or demonstration mode
can be selected during startup.

### Exit codes

| Code | Meaning |
| ---: | :--- |
| 0 | Normal termination |
| 1 | Configuration, serial or unexpected application error |
| 2 | Invalid command-line arguments |

In PowerShell, the most recent process exit code
can be inspected using:

```powershell
$LASTEXITCODE
```

An individual action execution error does not
necessarily terminate Core.

The absence of a serial device may also result
in normal application termination.

---

## 17. Desktop Acceptance Checklist

After installing Core and testing a configuration,
verify the following conditions.

### Installation and communication

- [ ] Python is available in the terminal.
- [ ] The virtual environment was created.
- [ ] Production dependencies were installed.
- [ ] The help command works.
- [ ] Core detects or connects to the selected device.
- [ ] Firmware events are received correctly.

### Action execution

- [ ] Diagnostic messages appear in the terminal.
- [ ] Keyboard shortcuts work in a test application.
- [ ] Individual keyboard presses work.
- [ ] Application launching works.
- [ ] Browser launching works.
- [ ] Page navigation does not trigger desktop actions.
- [ ] Unassigned actions are handled normally.

### Configuration

- [ ] The public example configuration loads successfully.
- [ ] A personal configuration can be created.
- [ ] A custom configuration can be selected using `--config`.
- [ ] Configuration changes take effect after restarting Core.
- [ ] Invalid configurations are rejected.
- [ ] Demonstration modes ignore the default configuration.

### Shutdown and recovery

- [ ] Core stops correctly using Ctrl+C.
- [ ] The serial port is released after shutdown.
- [ ] The device can reconnect in a new Core session.
- [ ] Persistent configuration remains available after restart.

These checkboxes are intended for individual
installation and reproduction testing.

They are not pre-completed records of the
maintainer's validation results.

---

## 18. Run the Automated Tests

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE mascot performing software tests">

This section is optional for regular users.

It is recommended for developers and contributors
who want to verify the desktop software independently.

Physical hardware is not required for the
automated test suite.

<br clear="all">

Install development dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Run the complete test suite:

```powershell
python -m pytest -q
```

The recorded final regression result for
Phase 03 was:

```text
680 passed in 1.49s
```

Validation environment:

| Property | Value |
| :--- | :--- |
| Operating system | Windows 11 |
| Python | 3.11.9 |
| Core | 0.1.0 |
| Firmware reference | v0.4 |
| Validation date | November 30, 2026 |
| Automated cases passed | 680 |
| Failures in recorded final run | 0 |
| Final configuration acceptance checks | 25/25 |

The acceptance results were reported by
the project maintainer.

Automated tests simulate serial communication
and external operating system interactions
where appropriate.

Execution times may vary between computers
and dependency versions.

These results do not represent independent
certification, formal code coverage measurement
or performance benchmarking.

---

## Phase 05 Distribution Regression Reference

The Phase 03 Core regression results above are retained
as historical validation evidence.

The subsequent Studio distribution phase established
the following recorded regression baseline:

| Test suite | Passed | Failed |
| :--- | ---: | ---: |
| Studio | 794 | 0 |
| Core | 680 | 0 |
| Total | 1474 | 0 |

Studio tests were executed from the Studio directory:

```powershell
Push-Location .\studio

try {
    & .\.venv\Scripts\python.exe -m pytest -q
}
finally {
    Pop-Location
}
```

These commands assume that the Studio testing environment
and its development dependencies have already been prepared.

The recorded Studio execution completed in 50.29 seconds.

The corresponding Core regression completed in 1.97 seconds.

Distribution validation was performed separately:

| Acceptance group | Result |
| :--- | ---: |
| Original Windows Sandbox installation | 15/15 |
| Minimal standalone distribution | 11/11 |
| Graphics rendering compatibility | 2/2 |
| Optimized Windows Sandbox installation | 10/10 |
| Total | 38/38 |

The optimized installer was reduced from 115.32 MiB
to 33.55 MiB.

These measurements describe the recorded development
and release-candidate artifacts.

The final publication artifact may differ after
additional release preparation.

The results establish technical acceptance within
the documented validation scope.

For detailed evidence, limitations and artifact
identification, see:

[Distribution Validation](distribution-validation.md).

---

## 19. Mount the Cardboard Edition

After completing hardware and software testing,
disconnect USB power before final assembly.

Mount the switches, LEDs and ESP32 board securely.

Recommended precautions:

- Insulate exposed electrical connections.
- Avoid contact between solder joints.
- Remove conductive debris.
- Provide strain relief for the USB cable.
- Prevent movement of the ESP32 board.
- Keep the prototype dry.
- Keep the enclosure away from heat sources.
- Avoid excessive mechanical pressure on the wiring.

Cardboard Edition is an experimental enclosure,
not a certified commercial product housing.

Standardized dimensions and a cutting template
are not currently available.

---

## 20. Troubleshooting

### 20.1. Hardware and firmware

| Symptom | Suggested check |
| :--- | :--- |
| No serial port | USB data cable, board drivers and port selection |
| Firmware upload fails | Board selection, bootloader mode and occupied serial port |
| Unreadable serial output | Set Serial Monitor to 115200 baud |
| Switch does not respond | GPIO assignment, continuity and common ground |
| LED does not illuminate | Polarity, resistor and wiring |
| Incorrect page indication | LED weight and GPIO mapping |
| Repeated or missing events | Switch condition, wiring and debounce behavior |

Disconnect power before modifying the circuit.

Do not bypass current-limiting resistors.

### 20.2. Python environment

| Symptom | Suggested check |
| :--- | :--- |
| Python command not found | Verify Python installation and PATH |
| ModuleNotFoundError | Install production dependencies in the correct environment |
| pytest not available | Install requirements-dev.txt |
| Virtual environment activation blocked | Use the environment's Python executable directly |

### 20.3. Serial communication

| Symptom | Suggested check |
| :--- | :--- |
| No supported candidate detected | Check USB connection, drivers and device identifiers |
| Automatic selection unavailable | Specify the correct serial port manually |
| Access denied | Close Arduino Serial Monitor and other serial applications |
| Device stops responding | Check the USB connection and restart Core |
| Device physically disconnected | Reconnect and start a new Core session |

Core does not currently implement automatic
serial reconnection.

### 20.4. Configuration errors

| Symptom | Suggested check |
| :--- | :--- |
| Configuration file not found | Verify the file path |
| Invalid JSON | Check commas, braces and quotation marks |
| Encoding error | Save the file as UTF-8 without a BOM |
| Unsupported schema version | Set schema_version to the integer 1 |
| Duplicate action ID | Ensure identifiers are unique |
| Unknown action type | Verify the action type spelling |
| Invalid action parameters | Check the required parameter names and values |
| Changes do not take effect | Save the file and restart Core |

If the default configuration is invalid,
the diagnostic demonstration can be used
to test hardware communication independently:

```powershell
python main.py --demo
```

### 20.5. Action execution

| Symptom | Suggested check |
| :--- | :--- |
| UNASSIGNED | Verify the page, switch and configured identifier |
| Keyboard shortcut does not work | Check the focused application and keyboard context |
| Application does not launch | Verify the executable name or absolute path |
| Browser does not open | Verify the URL and default browser configuration |
| Website does not load | Check network access and the destination |
| PyAutoGUI failsafe triggered | Move the pointer away from the screen corner |
| EXECUTION_ERROR | Inspect the application log for additional details |

A successful action result indicates that
the corresponding implementation completed
without raising an exception.

It does not guarantee every external effect
was successfully completed.

For example, a successful browser launch does
not guarantee that the requested website loads.

---

## Studio Installation and Runtime Troubleshooting

### Windows installation

| Symptom | Suggested check |
| :--- | :--- |
| Installer cannot be obtained | Verify that the intended release artifact is available. |
| Unexpected installer checksum | Do not execute the artifact; verify the download source. |
| Publisher verification warning | Review the trusted artifact source and signature status. |
| Installation destination unavailable | Select a directory accessible to the current Windows user. |
| Application cannot be updated | Exit the existing Studio instance completely. |
| Application executable fails when moved | Verify that its complete internal runtime directory is present. |

### Studio initialization

| Symptom | Suggested check |
| :--- | :--- |
| No visible main window | Check whether Studio started in the system tray. |
| Opening Studio activates another window | An existing primary instance may already be running. |
| Profile is not restored | Review the startup profile mode and configured file path. |
| Preferences cannot be loaded | Inspect the application settings file and reported errors. |
| Settings do not change | Confirm that Save was selected successfully. |

### Device connection and recovery

| Symptom | Suggested check |
| :--- | :--- |
| No compatible device available | Check the USB cable, driver and USB device identifiers. |
| Serial port access denied | Close Core CLI, Arduino Serial Monitor and competing serial applications. |
| Device connected but not Ready | Wait for firmware initialization and inspect reported events. |
| Automatic connection skipped | Review settings validity and startup profile recovery. |
| Preferred device not selected | Verify its persistent USB identity and device availability. |
| Multiple devices share one identity | Select the intended device manually. |
| Device does not reconnect automatically | Review the automatic reconnection preference and connection state. |
| Intentional disconnect does not recover | This is expected behavior; connect the device manually when required. |

### Background operation

| Symptom | Suggested check |
| :--- | :--- |
| Closing Studio does not terminate it | Use Exit from the system tray. |
| Device continues executing actions while hidden | Background operation is active. |
| Windows startup does not work | Review Studio Settings and the Windows startup registration. |
| Windows starts an unexpected Studio version | Verify the executable referenced by the startup registration. |
| Serial port remains occupied after closing the window | Exit Studio completely rather than hiding its window. |

These troubleshooting procedures apply to Studio.

The independent Core CLI retains its own connection
and shutdown behavior.

For further information, see:

- [Troubleshooting](troubleshooting.md).
- [Studio Application Settings](studio-settings.md).
- [Studio Background Operation](studio-background.md).
- [Automatic Device Connection and Recovery](device-connection.md).
- [Windows Installer](windows-installer.md).

---

## 21. Security and Responsible Usage

POIDE Deck is capable of interacting with the
host operating system through configurable actions.

Only use devices and configurations that
you trust and have reviewed.

Recommended practices:

- Review every action before loading shared configurations.
- Use trusted executable paths.
- Test keyboard shortcuts in a safe application.
- Keep the PyAutoGUI failsafe mechanism enabled.
- Avoid unnecessary administrative privileges.
- Do not publish personal configuration files.
- Avoid including sensitive arguments or local paths.
- Review diagnostic logs before sharing them publicly.
- Stop Core or disconnect Studio before modifying hardware connections.

Core validates configuration structure and action
parameters, but does not determine whether an
otherwise valid action is safe or desirable.

The application launcher uses `shell=False`.

However, this does not prevent explicitly launching
command interpreters or other powerful executables.

The current implementation does not provide
device authentication, configuration signing,
configuration encryption or execution sandboxing.

---

## 22. What Comes Next?

POIDE Deck combines the physical controller, ESP32 firmware,
Core desktop automation engine and Studio graphical application.

The firmware detects physical input and manages navigation.

It does not directly emulate a USB keyboard.

Desktop automation is performed on the host computer using Core,
either through its independent CLI or through Studio.

Studio provides visual action assignment, JSON profiles, live
device status and automatic execution when the physical device
is connected and ready.

### Current Development Status

| Milestone | Status |
| :--- | :--- |
| Cardboard Edition hardware prototype | Implemented |
| ESP32 firmware v0.4 | Implemented |
| Core desktop automation engine v0.1.0 | Implemented |
| Studio graphical application v0.1.0 | Implemented |
| Native system tray integration | Implemented |
| Background application operation | Implemented |
| Persistent application preferences | Implemented |
| Automatic startup profile recovery | Implemented |
| Persistent USB device identification | Implemented |
| Automatic connection and recovery | Implemented |
| Windows startup integration | Implemented |
| Standalone Windows packaging | Implemented |
| Native Windows installer | Implemented |
| Distribution optimization | Implemented |
| Clean environment distribution validation | Passed |
| Project-level code signing | Not implemented |

### Distribution and Expansion — Phase 05

The Windows distribution implementation has completed
functional validation within the recorded development
and Windows Sandbox environments.

The optimized standalone distribution measures
approximately 137.47 MiB.

The optimized installer candidate measures
approximately 33.55 MiB.

Final release preparation remains separate from
technical distribution acceptance.

Publication artifacts must incorporate finalized
licensing resources, corresponding source availability
and appropriate distribution verification.

### Future Development

Potential future development areas include:

- Additional built-in action implementations.
- Further expansion of the action architecture.
- Community feedback and independent validation.
- Additional physical computer compatibility testing.
- Future hardware revisions.
- Improved distribution and release management.
- Project-level executable signing.

These areas describe potential development directions
rather than functionality already available.

---

## 23. Additional Documentation

| Document | Purpose |
| :--- | :--- |
| [Main Project](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [POIDE Deck Studio](studio.md) | Graphical installation, profiles and operation |
| [Studio Background Operation](studio-background.md) | System tray integration and application lifecycle |
| [Studio Application Settings](studio-settings.md) | Persistent preferences and startup configuration |
| [Automatic Device Connection and Recovery](device-connection.md) | Persistent USB identity and automatic recovery |
| [Windows Application Distribution](distribution.md) | Standalone packaging and runtime architecture |
| [Windows Installer](windows-installer.md) | Installation, migration and uninstallation |
| [Distribution Validation](distribution-validation.md) | Functional acceptance and artifact verification |
| [Testing Reference](testing.md) | Automated regression and testing architecture |
| [Hardware Documentation](hardware.md) | Hardware components and GPIO assignments |
| [Firmware Documentation](firmware.md) | Firmware behavior and implementation |
| [Serial Protocol](serial-protocol.md) | Device communication format |
| [Changelog](../CHANGELOG.md) | Project development history |
| [AI Usage Declaration](../AI-USAGE.md) | Transparency about AI-assisted development |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |
| [Third-Party Notices](../licenses/THIRD-PARTY-NOTICES.md) | Distributed third-party component notices |
| [Qt LGPL Compliance](../licenses/QT-LGPL-COMPLIANCE.md) | Source availability and library replacement information |
| [Branding Policy](../BRANDING.md) | Project identity guidelines |

Share reproducible observations, hardware improvements,
documented test results and constructive feedback
through the repository.

Avoid publishing personal information in
configuration files, logs or photographs.

---

<div align="center">

  <img src="../assets/mascot/success.png"
       width="160"
       alt="POIDE mascot celebrating">

  <h3>Your POIDE Deck is ready!</h3>

  <p>
    You have assembled, programmed, connected and
    configured your own desktop automation controller.
  </p>

  <p><strong>Build. Learn. Document. Share.</strong></p>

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
