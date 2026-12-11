
# POIDE Deck — Troubleshooting

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Firmware-v0.4-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_11-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Distribution-Windows_x64-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-1474_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Guide-Troubleshooting-C27850?style=for-the-badge">

  <p><strong>Identify. Diagnose. Resolve. Verify.</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="getting-started.md">Getting Started</a> |
    <a href="testing.md">Testing</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/debugger.png"
     width="180" alt="POIDE software debugger">

This document provides diagnostic procedures for
POIDE Deck Cardboard Edition, POIDE Deck Core and
POIDE Deck Studio.

It covers common issues involving the physical
controller, firmware, Python environment, serial
communication, event interpretation, persistent
configuration and desktop action execution.

It also covers autonomous Studio operation, application
preferences, startup profile recovery, automatic device
connection, Windows startup integration, standalone
application packaging and Windows installation.

Diagnostic procedures distinguish between Core CLI,
Studio source execution and packaged Studio execution.

The recommended troubleshooting strategy is to
identify the affected architectural layer before
modifying components or reinstalling software.

The guide also documents selected incidents encountered
during Phase 03, Phase 04 and Phase 05 development,
together with their corresponding resolutions.

<br clear="all">

| Property | Reference |
| :--- | :--- |
| Hardware edition | Cardboard Edition |
| Firmware version | v0.4 |
| Core version | 0.1.0 |
| Studio version | 0.1.0 |
| Studio graphical framework | PySide6 6.12.1 / Qt Quick |
| Validated operating system | Windows 11 |
| Validated Python version | 3.11.9 |
| Serial baud rate | 115200 |
| Configuration schema | Version 1 |
| Diagnostic execution mode | `--demo` |
| Automatic reconnection | Optional in Studio; unavailable in Core CLI |
| Standalone distribution | Windows x64 / PyInstaller |
| Windows installer | Inno Setup |
| Application preferences | Versioned JSON schema 1 |
| Windows startup | Optional per-user registration |
| Background operation | Native system tray integration |

The commands in this document use Windows
PowerShell unless otherwise specified.

Linux and macOS compatibility have not been
formally established.

---

## Studio Troubleshooting - Phase 04

### 1. Diagnostic Scope

This section addresses problems specific to the
POIDE Deck Studio graphical application.

The following numbered sections of this document
retain the existing hardware, firmware and Core
diagnostic procedures.

During Phase 04, Studio integrated Core directly
from the repository.

Phase 05 introduced standalone execution with Core
included in the packaged application.

The following procedures primarily describe the
original Studio source execution environment.
Packaged execution differences are documented
in the Phase 05 troubleshooting section.

The independent Core CLI does not need to be running
when using Studio.

### 2. Identify the Affected Layer

| Symptom | First layer to investigate |
| :--- | :--- |
| Studio does not start | Python environment or QML initialization |
| Missing application icons | Native icon provider |
| Invalid assignment | Inspector or Core validation |
| Profile cannot be opened | Configuration loading |
| Profile cannot be saved | Destination or persistence |
| No available ports | USB connection or serial discovery |
| Connected but not ready | Firmware communication |
| Incorrect physical page | Serial event processing |
| Physical action does nothing | Runtime availability or binding |
| Keyboard input reaches wrong window | Operating system focus |
| Runtime queue rejected | Pending execution capacity |
| Application refuses to close | Profile protection or worker lifecycle |

Isolating the affected layer helps avoid unnecessary
reinstallation or modification of unrelated components.

### 3. Studio Does Not Start

Execute Studio from the repository root:

```powershell
& .\studio\.venv\Scripts\python.exe .\studio\main.py
```

Starting the application from a terminal makes
initialization errors visible.

A successful startup normally reports:

```text
[INFO] POIDE Deck Core v0.1.0 integrated
[INFO] Registered action types: 5
[INFO] Application icon provider registered
[INFO] POIDE Deck Studio initialized
```

If startup stops before the last message, inspect
the preceding error output.

### 4. Python Environment Problems

Verify that the Studio virtual environment exists:

```powershell
Test-Path .\studio\.venv\Scripts\python.exe
```

Verify the Python version:

```powershell
& .\studio\.venv\Scripts\python.exe --version
```

Verify PySide6:

```powershell
& .\studio\.venv\Scripts\python.exe -c "import PySide6; print(PySide6.__version__)"
```

The validated versions are Python 3.11.9 and
PySide6 6.12.1.

Inspect dependency integrity:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip check
```

If required dependencies are missing, install them
using the Studio requirements file:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt
```

Avoid mixing unrelated global Python packages with
the Studio virtual environment.

### 5. Core Initialization Failure

Studio imports the existing Core source code.

Verify that the repository contains both:

```text
core/poide_core/
studio/poide_studio/
```

Copying only the studio directory to another location
does not provide all required source components.

Confirm that the underlying Core installation and
repository structure remain intact.

Do not start another Core process merely to resolve
a Studio import failure.

### 6. QML Loading Errors

A QML initialization error may produce:

```text
QQmlApplicationEngine failed to load component
```

The following diagnostic lines identify the affected
QML file and usually a line number.

A component reported as unavailable may depend
on another component containing the actual error.

Inspect the deepest reported component error first.

Typical causes include:

- Invalid QML syntax.
- Incorrect property declarations.
- Duplicate property assignments.
- Missing reusable components.
- Invalid component references.

Python compilation alone does not validate QML source.

### 7. Windows DPI Awareness Warning

The following warning appeared during development:

```text
qt.qpa.window: SetProcessDpiAwarenessContext() failed:
Access denied.
```

The runtime service acceptance continued successfully
after the warning.

Its presence alone does not establish that Studio
initialization or runtime execution has failed.

Determine whether an actual display or application
failure accompanies the warning before making changes.

### 8. Missing Native Application Icons

The native application icon provider uses the executable
path to retrieve operating system file icons.

A generic fallback icon is expected when extraction
cannot produce a valid icon.

Check:

1. Whether the configured executable still exists.
2. Whether its extension is supported.
3. Whether the executable name can be resolved.
4. Whether the path identifies a local file.
5. Whether the assignment has been applied.

Native icon extraction does not support direct
network executable paths.

An unavailable icon does not automatically indicate
that the corresponding profile has become invalid.

### 9. Unexpected Application Display Names

Studio derives displayed application names from
executable filenames.

For example:

```text
Code.exe    -> Code
Discord.exe -> Discord
gimp-3.exe  -> gimp-3
```

The final executable extension is omitted visually.

The configured executable path remains unchanged.

Commercial product names are not derived from
Windows executable version metadata.

### 10. Executable Picker Does Not Update the Action

Selecting an executable only updates the inspector draft.

Click Apply Action to validate and commit the assignment.

Cancelling executable selection preserves the previous
draft.

If the selected action changes while a file dialog is
pending, an obsolete selection may be ignored intentionally.

The executable picker is not a persistent catalog
of installed applications.

### 11. Apply Action Is Disabled

The inspector performs preventive input validation.

Check for:

- Missing executable paths.
- Empty website addresses.
- Incomplete keyboard shortcuts.
- Duplicate shortcut keys.
- Missing required parameters.

For final parameter requirements, consult the
[Core action catalog](actions.md).

Preventive interface validation does not replace
definitive Core validation.

### 12. An Assignment Is Rejected

The inspector may display an error returned by Core.

Check the selected action type and its parameters.

A rejected assignment preserves the previously
applied binding.

The invalid draft remains available for correction.

Use Reset Draft to restore the applied parameters.

Do not interpret an unchanged action tile as evidence
that a rejected operation was successfully applied.

### 13. Edits Disappear When Selecting Another Action

Unapplied inspector fields are temporary drafts.

Changing the selected slot discards the previous
unapplied draft.

Click Apply Action before changing the selected slot
if the modification should become part of the profile.

Saving a profile stores applied bindings, not
unapplied inspector drafts.

### 14. Profile Displays an Asterisk

The asterisk indicates that the active configuration
differs from its reference state.

The indication is not itself an error.

To retain the changes, use Save or Save As.

Restoring the original applied configuration may
also return the profile to a clean state.

### 15. JSON Profile Cannot Be Opened

Possible causes include:

- Invalid JSON syntax.
- Unsupported schema version.
- Missing required configuration fields.
- Duplicate action identifiers.
- Invalid action identifiers.
- Unsupported action types.
- Invalid action parameters.
- File access failure.

Validate JSON syntax without executing its actions:

```powershell
& .\studio\.venv\Scripts\python.exe -m json.tool "path\to\profile.json"
```

The json.tool command checks JSON syntax only.

It does not establish compatibility with the POIDE
Deck configuration schema or validate action parameters.

Studio preserves the previously active profile
when loading fails.

### 16. Profile Cannot Be Saved

Check:

- Whether the destination directory exists.
- Whether the destination file is accessible.
- Whether write permissions are available.
- Whether overwrite authorization is required.
- Whether another application is preventing file access.

Use Save As to select another valid destination when
appropriate.

A failed save does not mark a dirty profile as clean.

Do not remove the existing destination file
as a routine recovery procedure.

### 17. Save Opens a File Selection Dialog

A profile without an associated file requires a
destination before it can be persisted.

This is expected for a newly created profile.

Complete the Save As workflow and confirm the required
destination.

A cancelled file selection does not create a file.

### 18. Duplicate Does Not Modify the Original File

Duplicate creates an independent active profile
containing the previous assignments.

Changes to the duplicate do not modify the original
profile file.

Save the duplicate to its own destination.

### 19. Import and Export Buttons Are Missing

This is expected in Studio v0.1.0.

The final toolbar contains:

- New.
- Open.
- Save.
- Save As.
- Duplicate.

Separate graphical Import and Export routes were
removed during final interface simplification.

Their existing internal Python operations were retained.

### 20. No Compatible Serial Ports

Check the physical USB connection first:

1. Verify that the device is powered.
2. Verify that the USB cable supports data transfer.
3. Inspect Windows Device Manager.
4. Verify the USB-to-UART driver.
5. Refresh the Studio port list.

Inspect detected serial ports:

```powershell
& .\studio\.venv\Scripts\python.exe -m serial.tools.list_ports -v
```

The reference device was detected as:

```text
Silicon Labs CP210x USB to UART Bridge
USB VID:PID=10C4:EA60
```

COM5 was assigned during development, but another
computer may assign a different port.

Studio filters candidates using the existing Core
compatibility rules.

Bluetooth and unrelated serial ports may be omitted
from the Studio candidate list.

### 21. Serial Connection Fails

Possible causes include:

- Arduino Serial Monitor occupying the port.
- Core CLI occupying the port.
- Another serial application occupying the port.
- Physical USB disconnection.
- Driver failure.
- A stale port selection.

Close competing serial applications, refresh the
available candidates and retry the connection.

Do not run Core CLI and Studio against the same
serial port simultaneously.

### 22. Connected but Firmware Is Not Ready

Opening a serial port and receiving firmware readiness
are separate conditions.

The expected firmware startup includes:

```text
=== POIDE DECK v0.4 ===
[PAGE] 01/15 | BIN: 0001
[SYSTEM] READY
```

Inspect Event Log for startup activity.

If Ready does not appear:

1. Verify that the correct device is connected.
2. Inspect received firmware and diagnostic events.
3. Disconnect Studio if independent firmware inspection is required.
4. Verify the firmware using the existing diagnostic procedures.
5. Reconnect Studio after resolving the underlying issue.

Do not interpret connection status alone as proof
that physical action execution is available.

### 23. Unknown or Corrupted Serial Messages

Studio may report unrecognized startup messages:

```text
[UNKNOWN] mode:DIO, clock div:1
```

ESP32 bootloader messages are not necessarily POIDE
Deck application protocol events.

Malformed or corrupted serial messages may also appear
as unknown or invalid events.

An isolated unknown message was observed during
development together with corrupted serial content.

No specific hardware or software root cause was
established for that individual observation.

If malformed messages recur:

- Verify baud rate compatibility.
- Inspect USB connection stability.
- Check the firmware output independently.
- Inspect the physical device and cable.
- Preserve the relevant diagnostic messages.

Unknown and invalid events must not trigger
configured desktop actions.

### 24. Physical Page and Editing Page Differ

This is expected behavior.

Studio intentionally separates:

- Physical device page.
- Graphical editing page.
- Selected graphical switch.

Use NEXT and PREV on the physical device to change
the physical execution page.

Use the graphical navigation controls to edit a
different page without changing physical execution.

### 25. Binary LED Indicators Appear Incorrect

The expected graphical indicator order is:

    8, 4, 2, 1

For example:

```text
Page 1  = 0001
Page 5  = 0101
Page 8  = 1000
Page 15 = 1111
```

Compare:

1. The physical LED representation.
2. The received PageEvent.
3. The displayed physical page.
4. The four graphical LED positions.

Disconnection intentionally turns off the
virtual indicators.

If the physical LEDs are incorrect but serial events
are valid, investigate the hardware or firmware layer.

### 26. Physical Switch Does Not Execute an Action

Check the complete execution chain:

```mermaid
flowchart TD
    A[Physical switch] --> B{Event received}
    B -->|No| C[Inspect device communication]
    B -->|Yes| D{Connected and ready}
    D -->|No| E[Inspect firmware readiness]
    D -->|Yes| F{Binding assigned}
    F -->|No| G[Configure physical action ID]
    F -->|Yes| H[Inspect execution result]
```

Confirm that the assignment has been applied
and corresponds to the physical page and switch.

Studio v0.1.0 automatically permits execution
when connected and firmware-ready.

There is no separate Enable Actions control.

### 27. Event Log Reports UNASSIGNED

Example:

```text
[EXECUTION] ID: 06 | UNASSIGNED | No action assigned
```

The physical event was processed, but the active
profile has no binding for that identifier.

This does not establish a serial communication failure.

Select the corresponding editing page and action
slot, configure an action and click Apply Action.

### 28. Keyboard Action Affects the Wrong Application

Keyboard actions interact with the currently
focused operating system window.

Bring the intended application to the foreground
before operating the physical switch.

Studio does not automatically manage target-window
focus.

Use a harmless text editor to verify individual
keyboard input and shortcuts.

Retain the existing PyAutoGUI failsafe mechanism.

### 29. Action Reports SUCCESS but Expected Result Is Missing

A successful execution result establishes that
the corresponding action operation reported success.

It does not necessarily establish the resulting
application-level behavior.

Examples:

- A launched process may not display a window immediately.
- A browser may open a URL that is unreachable.
- A keyboard shortcut may not be applicable in the focused window.

Investigate the target application separately.

### 30. Runtime Queue Rejects an Action

Example:

```text
[RUNTIME] ID: 03 | Queue rejected
```

Studio processes one action at a time.

Up to sixteen additional actions can wait in
the pending queue.

When the queue is full, additional submissions
are rejected.

Wait for existing execution work to complete
and inspect the preceding execution results.

Repeatedly pressing the same switch does not
increase the queue capacity.

### 31. Pending Actions Are Cancelled

Studio may report:

```text
[RUNTIME] Cancelled 3 pending actions
```

The cancellation count in this example is illustrative.

Pending requests may be cancelled after:

- Relevant assignment changes.
- Active profile replacement.
- Firmware restart.
- Device disconnection.
- Application shutdown.

This protects against executing obsolete queued
bindings.

An action that has already started is not forcibly
interrupted by pending queue cancellation.

### 32. Unexpected Device Disconnection

If the USB device is removed unexpectedly:

- Studio should report the communication error.
- Connection state returns to Disconnected.
- Firmware state returns to Unknown.
- Virtual LED indicators turn off.
- New executions become unavailable.
- Active profile assignments remain intact.

To recover:

1. Reconnect the USB device.
2. Refresh the serial port list.
3. Select the appropriate candidate.
4. Click Connect.
5. Wait for Ready.
6. Verify a known physical action.

In the Phase 04 implementation, serial port
reconnection required user intervention.

Phase 05 introduced optional automatic reconnection
for recognizable preferred devices.

The manual procedure above remains available when
automatic reconnection is disabled or cannot safely
identify the preferred device.

Runtime availability is restored automatically after
successful reconnection and firmware readiness.

### 33. Firmware Restarts While Studio Is Open

A new firmware banner invalidates previous readiness
and physical page state.

Wait for the firmware to report Ready again.

Action execution becomes available automatically.

A firmware restart does not require recreating
the active profile.

### 34. Event Log Does Not Contain Older Messages

The event log retains a maximum of 500 entries.

Older entries are removed when capacity is exceeded.

Collapsing the panel or disconnecting the device
does not itself clear the history.

The event log is not a persistent history file.

Capture relevant output before closing the application
when investigating a reproducible issue.

### 35. Application-Close Problems

Studio protects unsaved applied configuration changes.

If the application requests an unsaved-change decision,
choose Save, Discard or Cancel as appropriate.

Closing may remain pending if Save As is required.

A cancelled or failed save keeps the application open.

If another protected operation is active, complete
or cancel that operation before attempting to close.

An executing background action may also affect
shutdown completion.

Forced process termination should not be the routine
method of closing Studio, because unsaved changes
may be lost.

### 36. Recorded Studio Development Incidents

The following incidents occurred during Phase 04
development and were resolved before final acceptance.

#### 36.1. Duplicate QML font assignment

Observed error:

```text
ProfileNameDialog.qml:
Property has already been assigned a value
```

The affected label assigned its complete font property
and subsequently assigned font.weight again.

The conflicting duplicate assignment was corrected.

The fifteen profile naming dialog acceptance
scenarios subsequently passed.

#### 36.2. Invalid application-close property declaration

Observed error:

```text
Main.qml:31:40: Expected token ','
```

The affected property declaration contained unintended
trailing quotation marks.

The invalid declaration was:

```qml
property bool closeScheduled: false""
```

The corrected declaration was:

```qml
property bool closeScheduled: false
```

Studio initialized successfully after the correction.

All seventeen application-close acceptance scenarios
subsequently passed.

#### 36.3. Profile identity test setup

A profile identity test required existing files
to perform the intended comparison.

The test setup was corrected to create its
temporary JSON files before checking identity.

Production profile functionality was not changed
by that test correction.

#### 36.4. Native dialog interference during tests

Native Windows dialogs interfered with the
automated profile integration environment.

The tests were isolated using Qt-managed dialogs
through the AA_DontUseNativeDialogs application attribute.

The correction was restricted to the test environment.

Native production dialog behavior remained available.

#### 36.5. Reversed graphical LED order

Physical acceptance identified incorrect graphical
binary LED ordering.

The virtual indicators were corrected to display
weights in the order 8, 4, 2, 1.

The reference firmware and physical LED wiring did
not require modification for this presentation fix.

### 37. Studio Diagnostic Evidence

When reporting a Studio issue, preserve:

- Studio and Core versions.
- Firmware version.
- Python and PySide6 versions.
- Operating system version.
- Connection and readiness states.
- Physical and editing page numbers.
- Affected action identifier and action type.
- Relevant Event Log entries.
- Terminal error messages.
- Reproduction steps.
- Expected and actual behavior.

Inspect the application console using:

```powershell
& .\studio\.venv\Scripts\python.exe .\studio\main.py
```

Avoid publishing private profile names, personal file
paths, sensitive arguments or private diagnostic data.

### 38. Complete Studio Recovery Procedure

Use the following sequence when the affected layer
is not immediately apparent:

1. Preserve the current profile.
2. Verify that Studio starts correctly.
3. Verify dependency integrity.
4. Open or create a minimal valid profile.
5. Configure a harmless Debug Log action.
6. Verify compatible serial port discovery.
7. Connect the physical device.
8. Confirm firmware readiness.
9. Select the corresponding physical page.
10. Press the configured action switch.
11. Inspect Event Log and application console output.
12. Disconnect and reconnect if required.
13. Restore the intended personal profile.

This sequence verifies each principal application
layer without unnecessarily modifying hardware
or reinstalling the complete environment.

### 39. Studio Regression Diagnostics

If application source code has changed or an automated
regression is suspected:

```powershell
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests -q
```

To isolate a particular runtime regression:

```powershell
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests/test_runtime_integration.py -v
```

The historical Phase 04 Studio v0.1.0 baseline
consists of 338 passing automated tests.

The final Phase 04 Core and Studio regressions recorded
1018 passing tests with zero failures.

The subsequent Phase 05 cumulative regression
recorded 794 Studio tests and 680 Core tests,
for a combined baseline of 1474 passing tests.

All 21 final physical acceptance checks were approved
by the maintainer.

See [Testing and Quality Assurance](testing.md)
for complete verification evidence.

### 40. Related Studio Documentation

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Interface](studio-interface.md)
- [Studio Profiles](studio-profiles.md)
- [Studio Device Integration](studio-device.md)
- [Studio Runtime](studio-runtime.md)

---

## Studio Troubleshooting — Phase 05

Phase 05 introduced persistent application preferences,
autonomous desktop operation, automatic device recovery,
standalone packaging and Windows installation.

These features introduce diagnostic conditions that
differ from the original source-based Studio environment.

---

### 1. Identify the execution mode

Before investigating an application problem, determine
which execution mode is being used.

| Execution mode | Entry point | Python installation required |
| :--- | :--- | :---: |
| Core CLI | `core/main.py` | Yes |
| Studio source | `studio/main.py` | Yes |
| Standalone Studio | `POIDE Deck Studio.exe` | No |
| Installed Studio | `POIDE Deck Studio.exe` | No |

The standalone and installed applications include
the required Python and Qt runtime resources.

Installing Python does not normally resolve missing
resources in a damaged packaged distribution.

Do not start Core CLI while Studio is using the same
physical serial device.

---

### 2. Studio appears to start but no window is displayed

**Possible causes:**

- Start-in-background preference is enabled.
- Studio is already running in the background.
- The main window is hidden in the system tray.
- An existing application instance is being activated.
- Application initialization failed.

**Diagnostic procedure:**

1. Inspect the Windows notification area.
2. Expand the hidden system tray icons.
3. Locate the POIDE Deck Studio icon.
4. Restore Studio using its tray interaction.
5. If necessary, launch Studio again to activate
   the existing application instance.
6. Inspect Task Manager if no window or tray icon appears.

A hidden window does not necessarily indicate
an application startup failure.

When background startup is enabled, the application
can continue handling physical device actions
without displaying its main window.

---

### 3. Closing Studio does not terminate the application

This is expected when native system tray integration
and background operation are available.

Closing the main window normally hides Studio
instead of terminating its runtime.

To exit completely:

1. Locate the POIDE icon in the system tray.
2. Select the explicit application exit action.
3. Resolve any unsaved-profile confirmation.
4. Wait for the application to finish shutting down.

A complete exit releases the serial connection
and terminates the background execution workers.

Do not use Task Manager to force termination unless
the application is genuinely unresponsive.

Forced termination may prevent normal profile
and resource cleanup.

See [Background Operation](studio-background.md).

---

### 4. Launching Studio does not create a second window

Studio intentionally enforces a single application instance.

Launching another instance normally activates the
already running application.

This behavior applies to the supported source,
standalone and installed execution modes.

If the wrong distribution appears to be running:

1. Restore the existing Studio instance.
2. Save any unsaved profile changes.
3. Exit Studio completely through the system tray.
4. Launch the desired executable.
5. Inspect the executable location if necessary.

Running a new standalone build while the installed
application remains active may activate the installed
instance instead of starting the new build.

Avoid interpreting this behavior as a packaging failure.

---

### 5. The settings dialog cannot save preferences

Application preferences are stored separately
from the installed application directory.

The default settings location is:

```text
%LOCALAPPDATA%\POIDE\POIDE Deck Studio\settings.json
```

Inspect the settings directory using PowerShell:

```powershell
$settingsDirectory = Join-Path `
    $env:LOCALAPPDATA "POIDE\POIDE Deck Studio"

Get-Item -LiteralPath $settingsDirectory

Get-ChildItem -LiteralPath $settingsDirectory
```

Possible causes include:

- Invalid preference values.
- An unavailable application data directory.
- Insufficient filesystem permissions.
- Failure to create or replace the settings file.
- Windows startup registration failure.
- External modification of the settings file.

Review the error reported by the settings dialog.

Do not modify registry entries or persistent settings
while a preference operation is in progress.

---

### 6. Application settings contain invalid JSON

First exit Studio completely.

Inspect the current preferences:

```powershell
$settings = Join-Path `
    $env:LOCALAPPDATA "POIDE\POIDE Deck Studio\settings.json"

Get-Content -LiteralPath $settings -Raw -Encoding UTF8
```

Perform a preliminary JSON parsing check:

```powershell
Get-Content -LiteralPath $settings -Raw -Encoding UTF8 |
    ConvertFrom-Json -ErrorAction Stop
```

Successful JSON parsing does not establish
application-specific schema validity.

Studio additionally validates schema version,
field types and accepted preference values.

When recovery is required, preserve the existing file
before resetting application preferences.

```powershell
$backup = "$settings.backup-$(Get-Date -Format yyyyMMdd-HHmmss)"

Copy-Item -LiteralPath $settings -Destination $backup
```

Prefer the application's Restore Defaults operation
when the settings interface is available.

Do not delete personal profile JSON files merely
because application preferences are invalid.

Application settings and action profiles have
different responsibilities and schemas.

---

### 7. A preference change does not take effect

The graphical settings dialog uses staged editing.

Changes remain provisional until Save succeeds.

Check whether:

- Save was selected instead of Cancel.
- A validation or persistence error was reported.
- The selected preference is applied at startup.
- Studio was terminated and started again when necessary.
- An existing instance was activated instead of restarted.

Automatic startup profile recovery and background startup
are evaluated when Studio initializes.

Changing these preferences does not necessarily
reinitialize the current session.

See [Application Settings](studio-settings.md).

---

### 8. Startup profile recovery fails

Studio supports three startup profile modes:

| Mode | Expected startup behavior |
| :--- | :--- |
| Empty | Start without recovering a persistent profile |
| Last used | Recover the remembered profile when available |
| Default | Recover the selected default profile |

Possible failure conditions include:

- The selected JSON file was moved.
- The file was renamed or deleted.
- The stored path is invalid.
- The file is inaccessible.
- The profile contains invalid configuration data.

Inspect the relevant preferences:

```powershell
$settingsPath = Join-Path `
    $env:LOCALAPPDATA "POIDE\POIDE Deck Studio\settings.json"

$preferences = Get-Content `
    -LiteralPath $settingsPath `
    -Raw -Encoding UTF8 | ConvertFrom-Json

$preferences | Select-Object `
    profile_mode,
    default_profile_path,
    last_profile_path
```

If a stored profile path is no longer valid,
select a valid local profile in Studio Settings.

Alternatively, select the empty startup profile mode.

A failed startup profile recovery prevents
automatic startup connection.

This behavior avoids initializing an unintended
automation session.

---

### 9. A default profile cannot be selected

The native profile selector requires:

- A local file.
- An absolute filesystem path.
- An existing regular file.
- A JSON file extension.

Remote URLs, directories, missing files and
unsupported file extensions are rejected.

The profile selector does not modify the selected file.

Selecting a profile path does not guarantee that
the selected JSON document contains valid action data.

Complete profile validation occurs when the
profile is loaded.

---

### 10. Studio does not connect automatically

Check the following:

1. Automatic connection is enabled.
2. Application settings were loaded successfully.
3. Startup profile recovery completed successfully.
4. The ESP32 is physically connected.
5. The USB cable supports data communication.
6. The corresponding USB serial driver is available.
7. A compatible device is discoverable.
8. Another application is not holding the serial port.

Studio may require manual selection when several
compatible devices are present and no unambiguous
preferred device can be identified.

Use the serial port selector and connect manually
when automatic selection cannot be performed safely.

See [Automatic Device Connection](device-connection.md).

---

### 11. The preferred COM port has changed

Windows can assign a different COM port after
hardware relocation or reconnection.

Studio stores both the preferred port and
persistent USB identification metadata.

Inspect the preferences:

```powershell
$preferences = Get-Content `
    "$env:LOCALAPPDATA\POIDE\POIDE Deck Studio\settings.json" `
    -Raw -Encoding UTF8 | ConvertFrom-Json

$preferences | Select-Object `
    preferred_port,
    preferred_device_id,
    auto_connect,
    auto_reconnect
```

A recorded device identity may resemble:

```text
10C4:EA60:0001
```

This representation combines USB vendor identifier,
product identifier and serial number.

The example is not a universal device identity.

Studio can recover a recognizable preferred device
after serial port reassignment.

When firmware readiness is achieved, the recovered
device information can be persisted.

If device identity is missing or ambiguous, use
manual device selection.

---

### 12. Automatic reconnection does not occur

Automatic reconnection is independent of
automatic startup connection.

Enabling one preference does not enable the other.

Possible reasons for an absent recovery attempt:

- Automatic reconnection is disabled.
- The connection was intentionally closed.
- The preferred USB identity is unavailable.
- Several devices share an ambiguous identity.
- The compatible device is not discoverable.
- Studio is shutting down.
- Recovery was cancelled by a preference change.

Recovery uses progressive retry intervals.

An immediate successful connection should not be
expected while the device remains unavailable.

If automatic recovery cannot proceed safely:

1. Reconnect the ESP32.
2. Refresh the available serial ports.
3. Select the appropriate compatible device.
4. Establish a manual connection.
5. Wait for firmware readiness.

---

### 13. Studio repeatedly attempts to reconnect

Repeated attempts may occur when the preferred
device cannot establish a usable connection.

Possible causes include:

- An unstable USB cable.
- Intermittent USB power.
- Serial port contention.
- Driver problems.
- Firmware repeatedly restarting.
- Failure to reach the expected Ready state.

Disconnect intentionally through Studio if
recovery attempts must be stopped.

Automatic recovery can also be disabled
from the application preferences.

Do not repeatedly reset or reconnect the physical
device without allowing the current connection
attempt to complete.

---

### 14. The serial connection opens but actions do not execute

A successfully opened serial port does not
necessarily mean the device is ready.

Inspect the firmware state and event log.

The expected functional sequence includes:

```text
Serial connection established
Firmware version received
Physical page received
System status: READY
```

This is a conceptual sequence, not an exact
transcription of the application log.

The ESP32 may emit bootloader or diagnostic
messages immediately after serial connection.

Such messages can appear as unknown events
without indicating a connection failure.

Wait for firmware readiness before testing actions.

Also verify:

- The intended profile is active.
- The physical action identifier is assigned.
- The action configuration is valid.
- Runtime execution is enabled.
- The correct application window has keyboard focus.

---

### 15. Studio does not start automatically with Windows

Check the Start with Windows preference.

Verify whether Windows has registered Studio
as a startup application.

The application uses the per-user Run registry key.

```powershell
Get-ItemProperty `
    -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run" `
    -Name "POIDE Deck Studio" `
    -ErrorAction SilentlyContinue
```

The registration should reference the intended
source or installed application entry point.

Also inspect the Startup Apps section
of Windows Task Manager.

A registered startup command may still be disabled
through Windows startup management.

Avoid manually creating duplicate startup entries.

Use Studio Settings to manage registration
whenever possible.

---

### 16. A console window appears during Windows startup

Source-based registration is expected to use
the windowless `pythonw.exe` entry point.

Installed and standalone execution use the
windowed Studio executable.

If an additional console appears:

- Inspect the registered startup command.
- Confirm that the intended entry point is registered.
- Verify that unrelated scripts or shortcuts are not
  starting another copy of the application.
- Disable and re-enable startup through Studio Settings
  when the existing registration needs correction.

---

### 17. Windows startup registration references development files

Installing Studio can migrate an existing startup
registration to the installed executable.

Inspect the startup value using the registry
diagnostic procedure above.

A source-based command may contain:

```text
pythonw.exe ...\studio\main.py
```

An installed command should reference the
installed `POIDE Deck Studio.exe`.

If an existing registration was not migrated,
verify the intended installed instance is running
and manage the startup preference from that instance.

Do not delete source development files until any
registration referencing those files has been corrected.

---

### 18. Windows startup preference cannot be changed

Windows startup integration modifies a per-user
registry value and persistent application preferences.

Possible failure conditions include:

- Registry access restrictions.
- Windows administrative policies.
- An unavailable settings directory.
- Failure to persist the updated preferences.

The settings controller coordinates registration
and preference persistence.

If preference persistence fails after changing
startup registration, the controller attempts
to restore the previous registration state.

Review the reported error before retrying.

Do not disable Windows security controls
to resolve a registry access failure.

---

### 19. A standalone executable does not start

Verify that the complete one-directory
distribution is present.

The expected structure is:

```text
POIDE Deck Studio/
    POIDE Deck Studio.exe
    _internal/
        assets/
        studio/
        PySide6/
        licenses/
        ...
```

The executable is not designed to operate
independently of its internal resource directory.

Possible causes include:

- Copying only the executable.
- Missing internal DLLs or Python extensions.
- Missing QML resources.
- Incomplete extraction.
- Security software quarantining a required file.
- Unsupported operating system or architecture.

Restore the complete distribution from a trusted
artifact rather than downloading individual DLLs
from unrelated websites.

Do not install global Python packages to repair
a frozen application distribution.

---

### 20. The packaged interface is incomplete

Missing interface components may indicate
an incomplete or damaged Qt runtime.

Check for the main QML resource:

```powershell
$installation = Join-Path `
    $env:LOCALAPPDATA "Programs\POIDE Deck Studio"

Test-Path (
    Join-Path $installation `
        "_internal\studio\poide_studio\qml\Main.qml"
)
```

For installations using a custom directory,
substitute the corresponding installation path.

Also verify the required Qt platform plugins
and packaged QML modules.

Do not mix DLLs or QML plugins from unrelated
Qt versions.

Reinstall or restore the complete compatible
distribution when required.

See [Standalone Distribution](distribution.md).

---

### 21. Institutional logos are missing

Studio's packaged branding resources are located
under the internal resource directory.

```powershell
$branding = Join-Path $installation "_internal\assets\branding"

Test-Path (Join-Path $branding "logo-deck.png")

Test-Path (Join-Path $branding "logo-poide.png")
```

Both checks should return True for the expected
complete distribution.

Source and packaged execution use different resource
roots while retaining compatible relative QML paths.

Missing files should be restored from the corresponding
original distribution.

---

### 22. Studio reports rendering problems

The optimized Windows distribution retains
Direct3D-compatible Qt rendering resources.

The legacy Mesa and LLVM software OpenGL renderer
is intentionally excluded.

For diagnostic execution, Direct3D 11 can be requested
through the environment of the current PowerShell session:

```powershell
$exe = Join-Path $installation "POIDE Deck Studio.exe"

$env:QSG_RHI_BACKEND = "d3d11"

try {
    Start-Process -FilePath $exe
}
finally {
    Remove-Item Env:QSG_RHI_BACKEND `
        -ErrorAction SilentlyContinue
}
```

For a software rendering diagnostic using WARP:

```powershell
$env:QSG_RHI_BACKEND = "d3d11"
$env:QSG_RHI_PREFER_SOFTWARE_RENDERER = "1"

try {
    Start-Process -FilePath $exe
}
finally {
    Remove-Item Env:QSG_RHI_BACKEND `
        -ErrorAction SilentlyContinue

    Remove-Item Env:QSG_RHI_PREFER_SOFTWARE_RENDERER `
        -ErrorAction SilentlyContinue
}
```

Exit any existing Studio instance before each
diagnostic launch.

Otherwise single-instance activation may restore
an existing process without applying the new
rendering environment.

Direct3D and WARP were verified during development.

These results do not establish universal graphics
hardware compatibility.

---

### 23. Windows reports an unknown publisher

Project-generated executables currently do not
include an Authenticode digital signature.

Windows may therefore display publisher or
reputation-based warnings.

Inspect the artifact:

```powershell
Get-AuthenticodeSignature `
    -FilePath ".\POIDE-Deck-Setup.exe" |
    Format-List Status, StatusMessage
```

Verify its SHA256 digest:

```powershell
Get-FileHash `
    -LiteralPath ".\POIDE-Deck-Setup.exe" `
    -Algorithm SHA256
```

Compare the digest against the checksum published
for that exact artifact.

A matching checksum establishes file correspondence
with the supplied reference.

It does not provide independent publisher
authentication or malware certification.

Do not disable SmartScreen, Microsoft Defender
or other security protections to install an
unverified artifact.

---

### 24. Installation fails on Windows

Verify the following:

- The installer matches the supported architecture.
- The downloaded file is complete.
- The SHA256 digest matches its expected value.
- The destination is accessible.
- Sufficient storage is available.
- Studio is not preventing replacement of program files.

The installer is configured for per-user installation.

Its default destination is:

```text
%LOCALAPPDATA%\Programs\POIDE Deck Studio
```

Administrative privileges are not normally required.

Record the installer error before attempting
another installation.

Avoid manually deleting personal settings or
profiles during installation troubleshooting.

See [Windows Installer](windows-installer.md).

---

### 25. The installer cannot replace application files

An existing Studio process may continue operating
from the system tray after its main window closes.

Before upgrading or reinstalling:

1. Save the active profile.
2. Exit Studio through the system tray.
3. Confirm that the application has terminated.
4. Retry the installation.

Closing the graphical window alone is insufficient
when background operation remains enabled.

Do not manually replace DLLs while Studio
is running.

---

### 26. Studio retains settings after reinstallation

This behavior is intentional.

Application preferences are stored outside
the program installation directory.

Personal profiles are also preserved when
stored in separate user-controlled locations.

Reinstalling Studio does not automatically
restore application defaults.

Use Restore Defaults from Studio Settings
when a preference reset is explicitly intended.

Back up important personal profiles before
performing any destructive maintenance operation.

---

### 27. Startup registration remains after uninstallation

The uninstaller removes an existing startup
registration only when it corresponds to
the installed executable.

A registration associated with a development
or another standalone execution environment
may intentionally remain.

Inspect its command before deciding whether
it should be removed.

Prefer managing registration through the
corresponding Studio instance.

Do not delete unrelated Windows startup entries.

---

### 28. No serial device is available on a new Windows installation

The standalone Studio distribution includes
its Python serial communication library.

It does not replace the operating system's
USB serial driver.

Inspect Device Manager for:

- Ports (COM & LPT).
- Unrecognized USB devices.
- Driver warning indicators.
- The corresponding USB-to-UART bridge.

A CP210x-based device may appear as:

```text
Silicon Labs CP210x USB to UART Bridge
```

Other compatible hardware revisions must be
evaluated according to their actual USB components.

Use the corresponding trusted hardware vendor
driver when installation is required.

Do not assume that installing Studio also
installs a device driver.

---

### 29. The packaged application cannot execute keyboard actions

The optimized distribution excludes optional
PyAutoGUI dependencies that are unnecessary
for the currently implemented keyboard actions.

Keyboard press and hotkey execution were
verified with the reduced dependency inventory.

If keyboard actions fail:

1. Confirm that firmware readiness was achieved.
2. Verify the active profile and action assignment.
3. Inspect the execution result in Studio.
4. Confirm that the intended target window has focus.
5. Check whether the PyAutoGUI failsafe was triggered.
6. Check whether Windows privilege boundaries interfere
   with interaction with the target application.

Do not remove the PyAutoGUI failsafe to resolve
an unrelated execution problem.

---

### 30. Build failures in the development environment

This procedure applies to maintainers rebuilding Studio.

It is not required for ordinary users of
the installed application.

Verify the development environment:

```powershell
& .\studio\.venv\Scripts\python.exe --version

& .\studio\.venv\Scripts\python.exe -m pip check

& .\studio\.venv\Scripts\python.exe -m PyInstaller --version
```

The recorded packaging environment used:

| Component | Version |
| :--- | :--- |
| Python | 3.11.9 |
| PySide6 | 6.12.1 |
| PyInstaller | 6.22.3 |
| PyInstaller hooks contrib | 2026.11 |
| Inno Setup | 6.7.3 |

Inspect the build specification and recorded
build messages before modifying dependency exclusions.

QML and native plugin exclusions must preserve
the required interface and dialog functionality.

A smaller distribution is not necessarily
a correctly functioning distribution.

---

### 31. Inno Setup compiler cannot be located

The compiler may be installed system-wide
or within the current user's application directory.

The following procedure locates the previously
supported installation locations:

```powershell
$compiler = @(
    "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
    "$env:ProgramFiles\Inno Setup 6\ISCC.exe"
    "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
) | Where-Object {
    Test-Path $_
} | Select-Object -First 1

if (-not $compiler) {
    throw "Inno Setup compiler not found."
}

Write-Host $compiler
```

The installer specification can be validated
without generating output:

```powershell
& $compiler /O- .\installer\poide-deck.iss
```

The corresponding distribution and installer
resources must be available.

---

### 32. License resources are missing from the distribution

The packaged application includes collected
third-party licensing materials under:

```text
_internal\licenses\
```

Important references include:

- THIRD-PARTY-NOTICES.md
- QT-LGPL-COMPLIANCE.md
- Qt license texts and component attribution materials.
- Python and other runtime license materials.
- Upstream software bills of materials.

Missing materials should be corrected at the
distribution preparation level.

The separate corresponding-source archive
is intended to accompany applicable public
binary distributions.

See [Project Licensing](../LICENSING.md).

---

### 33. Windows Sandbox does not detect the physical ESP32

Windows Sandbox was used to validate installation
and application operation in an isolated environment.

It was not used to establish physical USB
communication compatibility.

The recorded distribution checks covered
offline installation, interface loading,
preferences, profiles, background operation
and uninstallation without a physical device.

Physical ESP32 communication and automatic recovery
were verified on the development host.

An absent physical serial device inside the sandbox
does not invalidate the recorded installation results.

---

### 34. Phase 05 diagnostic reference

| Symptom | First diagnostic area |
| :--- | :--- |
| No visible Studio window | Background startup and system tray |
| Studio appears already open | Single-instance activation |
| Closing the window does not exit | Background application lifecycle |
| Settings cannot be saved | Application data directory and validation |
| Startup profile is missing | Stored profile path |
| Device does not connect automatically | Startup recovery and device discovery |
| Reconnection does not occur | Recovery preference and preferred USB identity |
| Device connects but actions do not execute | Firmware readiness and active profile |
| Startup with Windows fails | Per-user startup registration |
| Installed executable does not start | Complete distribution and native dependencies |
| QML interface is incomplete | Packaged Qt and QML resources |
| Logos are missing | Branding resource directory |
| Window rendering fails | Graphics runtime and rendering backend |
| Unknown publisher warning | Artifact provenance and signature status |
| Installer cannot replace files | Existing background process |
| Preferences remain after uninstall | Intentional personal data preservation |

---

### 35. Recorded verification baseline

The latest cumulative source-level regression
recorded during Phase 05 contains:

| Component | Passing tests |
| :--- | ---: |
| POIDE Deck Core | 680 |
| POIDE Deck Studio | 794 |
| **Combined** | **1474** |

Distribution-specific manual acceptance recorded
38 successful checks out of 38.

These results represent the maintainer's
recorded verification environment.

They are not a guarantee of compatibility
with every Windows installation or every
physical hardware configuration.

For complete evidence and verification boundaries:

- [Testing and Quality Assurance](testing.md).
- [Distribution Validation](distribution-validation.md).

---

### 36. Related Phase 05 documentation

- [Background Operation](studio-background.md).
- [Application Settings](studio-settings.md).
- [Automatic Device Connection](device-connection.md).
- [Standalone Distribution](distribution.md).
- [Windows Installer](windows-installer.md).
- [Distribution Validation](distribution-validation.md).
- [Project Licensing](../LICENSING.md).

---

## 2. Troubleshooting Principles

Before attempting to resolve an issue:

1. Identify the observable symptom.
2. Record relevant error messages.
3. Determine the affected architectural layer.
4. Reproduce the issue using the simplest available mode.
5. Change one relevant variable at a time.
6. Verify the result.
7. Record the resolution when applicable.

Avoid modifying multiple unrelated components
simultaneously.

For example, an invalid JSON configuration
does not normally require reflashing the ESP32.

Similarly, incorrect LED wiring cannot be
corrected by reinstalling Python dependencies.

### 2.1. Preserve existing configurations

Before modifying persistent configurations,
create a backup when appropriate.

Do not overwrite an existing personal profile
with the public example merely to troubleshoot
an unrelated issue.

### 2.2. Preserve the original evidence

Record the error message before restarting
the application.

An exception message may identify the affected
component more accurately than the visible symptom.

### 2.3. Electrical precautions

Disconnect USB power before:

- Changing hardware connections.
- Soldering components.
- Performing continuity measurements.
- Inspecting suspected short circuits.
- Replacing switches or LED indicators.

Do not repeatedly power a circuit with a suspected
electrical short.

---

## 3. Diagnostic Architecture

POIDE Deck consists of multiple functional layers.

A failure in one layer may prevent behavior
in subsequent layers.

```mermaid
flowchart TD
    A[Physical Input] --> B[ESP32 Firmware]
    B --> C[USB Serial Transport]
    C --> D[SerialManager]
    D --> E[EventParser]
    E --> F[PoideCore]
    F --> G[ActionEngine]

    JSON[JSON Configuration] --> CM[ConfigManager]
    CM --> G

    G --> H[Concrete Action]
    H --> I[Host Operating System]
    I --> J[Observable Result]
```

### Diagnostic boundaries

| Layer | Primary verification |
| :--- | :--- |
| Python environment | Python version and installed dependencies |
| Hardware | Electrical inspection and physical response |
| Firmware | LED diagnostics and serial messages |
| Transport | Port discovery and connection |
| Event interpretation | Recognized event logs |
| Configuration | Structural and functional validation |
| Action engine | Binding and execution results |
| Operating system | Observable desktop behavior |

The complete architecture is described in
[Core Architecture](core-architecture.md).

---

## 4. Quick Diagnostic Workflow

The diagnostic demonstration is the recommended
starting point for investigating most runtime
problems.

From the repository root:

```powershell
cd core
```

Activate the existing Python environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the diagnostic demonstration:

```powershell
python main.py --demo
```

If automatic device selection fails, inspect
the available ports:

```powershell
python -m serial.tools.list_ports -v
```

Then select the appropriate port:

```powershell
python main.py --demo --port COM5
```

Replace COM5 with the actual device port.

### Diagnostic decision flow

```mermaid
flowchart TD
    A[Start Diagnostic Demo] --> B{Application starts?}

    B -->|No| C[Inspect Python environment]
    B -->|Yes| D{Serial connection established?}

    D -->|No| E[Inspect USB cable, drivers and ports]
    D -->|Yes| F{Valid events received?}

    F -->|No| G[Inspect hardware and firmware]
    F -->|Yes| H{Assigned diagnostic action executes?}

    H -->|No| I[Inspect event ID and action binding]
    H -->|Yes| J[Diagnostic pipeline operational]

    J --> K[Test persistent configuration]
    K --> L{Configuration accepted?}

    L -->|No| M[Inspect JSON and action parameters]
    L -->|Yes| N[Test concrete desktop behavior]
```

A successful diagnostic demonstration establishes
that the tested communication and execution path
is operational.

It does not independently verify keyboard,
application launcher or browser functionality.

---

## 5. Quick Symptom Reference

| Symptom | Initial investigation |
| :--- | :--- |
| ESP32 does not power on | USB cable and power connection |
| Board fails to boot | Wiring, shorts and board-specific restrictions |
| Switch does not respond | GPIO assignment and switch continuity |
| Multiple switches respond together | Unintended signal connections |
| Incorrect LED indication | Binary weights and LED wiring |
| Python command not found | Python installation |
| ModuleNotFoundError | Virtual environment and dependencies |
| No serial port detected | USB cable, drivers and operating system |
| Access denied when opening port | Competing serial applications |
| Unreadable firmware messages | Baud rate and firmware |
| Core reports invalid event | Protocol syntax and field consistency |
| Configuration error | JSON structure and action validation |
| UNASSIGNED | Missing action binding |
| INVALID_PARAMETERS | Concrete action parameter requirements |
| EXECUTION_ERROR | Detailed execution failure |
| Keyboard action affects another program | Application focus |
| Executable cannot be resolved | Installation and executable path |
| Browser does not open | Browser configuration and URL |
| Ctrl+C appears ineffective | Terminal focus and selection state |
| Device disconnects during operation | USB connection and new Core session |
| Configuration changes have no effect | Saved file and application restart |
| Automated tests fail | Environment, dependency or implementation regression |

The following sections provide detailed
diagnostic procedures for these conditions.

---

## 6. Python Environment Problems

<img align="right" src="../assets/mascot/developer.png"
     width="160" alt="POIDE software developer">

Core requires a compatible Python environment
with its production dependencies installed.

Environment problems should be resolved before
investigating serial communication or hardware
integration.

<br clear="all">

### 6.1. Python command not recognized

**Symptom**

```text
python is not recognized ...
```

Verify Python availability:

```powershell
python --version
```

Inspect the executable selected by PowerShell:

```powershell
Get-Command python
```

If Python is unavailable, install an appropriate
Python distribution and verify its command
availability.

The reference development version is Python 3.11.9.

### 6.2. Incorrect Python interpreter

Multiple Python installations may exist on
the same computer.

Inspect the interpreter being used:

```powershell
python -c "import sys; print(sys.executable)"
```

When using the project virtual environment,
the resulting executable should correspond
to that environment.

From core/:

```powershell
.\.venv\Scripts\python.exe --version
```

Using the environment interpreter directly
avoids ambiguity about the active Python
installation.

### 6.3. Virtual environment does not exist

From the Core directory:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install production dependencies:

```powershell
python -m pip install -r requirements.txt
```

### 6.4. PowerShell blocks environment activation

PowerShell may restrict the execution of
Activate.ps1.

Changing system-wide execution policies
is not required to operate Core.

Use the virtual environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe main.py --demo
```

To install dependencies without activation:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 6.5. Missing Python dependencies

Possible symptoms include:

```text
ModuleNotFoundError: No module named 'serial'
```

Or:

```text
ModuleNotFoundError: No module named 'pyautogui'
```

Install dependencies using the intended interpreter:

```powershell
python -m pip install -r requirements.txt
```

Verify the installed packages:

```powershell
python -m pip show pyserial pyautogui
```

The PySerial package is installed under the
distribution name pyserial and imported
through the serial module.

Do not substitute an unrelated package
solely because its distribution name is serial.

### 6.6. Verify production imports

```powershell
python -c "import serial; import pyautogui; print('Production imports OK')"
```

Verify the Core package version:

```powershell
python -c "import poide_core; print(poide_core.__version__)"
```

Expected Core version:

```text
0.1.0
```

These commands verify imports without
starting serial communication.

### 6.7. PyAutoGUI import failure

PyAutoGUI interacts with the host graphical
desktop environment.

An import failure may occur in an unsupported
or incorrectly configured environment.

Verify:

- The Python interpreter.
- Installed dependencies.
- Availability of a graphical desktop session.
- Compatibility of the operating system.

Headless operation and cross-platform
compatibility have not been formally
validated for Core v0.1.0.

---

## 7. Working Directory Problems

Most project commands assume the terminal
is located in the Core directory.

### 7.1. main.py cannot be found

Inspect the current directory:

```powershell
Get-Location
```

Inspect its contents:

```powershell
Get-ChildItem
```

From the repository root:

```powershell
cd core

python main.py --help
```

Alternatively, run Core directly from
the repository root:

```powershell
python core/main.py --help
```

### 7.2. Python cannot import poide_core

When executing programmatic examples,
ensure that Python can locate the Core package.

The recommended working directory
for these examples is:

```text
poide-deck/core/
```

Verify package availability:

```powershell
python -c "import poide_core; print(poide_core.__file__)"
```

Do not create duplicate package directories
or modify import paths before confirming
that the intended environment and working
directory are being used.

### 7.3. Explicit configuration path cannot be found

From core/:

```powershell
python main.py --config config/config.example.json
```

From the repository root:

```powershell
python core/main.py --config core/config/config.example.json
```

Explicit relative paths are resolved from
the current process working directory.

The default personal configuration path
is resolved relative to main.py.

See [CLI Reference](cli.md) for additional
path resolution examples.

---

## 8. Physical Hardware Problems

<img align="right" src="../assets/mascot/engineer.png"
     width="180" alt="POIDE hardware engineer">

Physical hardware problems should first
be investigated independently of the
desktop automation software.

The reference device contains eight
normally open mechanical switches and
four binary LED indicators.

<br clear="all">

### 8.1. Board does not power on

Inspect:

- USB cable condition.
- USB connector condition.
- Host USB port.
- Development board power requirements.
- Unintended electrical shorts.

Try a known functional USB data cable.

Disconnect the board immediately if
components become unusually hot or
show signs of damage.

A powered board does not necessarily
indicate that USB data communication
is available.

### 8.2. Board fails to boot

With power disconnected:

1. Inspect the wiring.
2. Check for short circuits.
3. Verify GPIO assignments.
4. Verify board-specific boot restrictions.
5. Inspect connected components.

A compatible ESP32 board must expose
the GPIOs used by the reference firmware.

Different ESP32 variants may have
different pin restrictions.

The exact reference development board
model has not yet been formally recorded.

See [Hardware Documentation](hardware.md)
for the reference wiring and precautions.

### 8.3. Switch does not respond

Verify that the switch uses the
correct normally open contacts.

The reference circuit is:

```text
GPIO ---- Normally Open Switch ---- GND
```

The firmware uses INPUT_PULLUP.

| Physical state | Expected GPIO reading |
| :--- | :--- |
| Released | HIGH |
| Pressed | LOW |

With power disconnected, verify the
switch using a multimeter in continuity mode.

A released switch should be open.

A pressed switch should establish continuity.

### 8.4. Reference switch assignments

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

These assignments correspond to firmware v0.4.

### 8.5. Multiple switches activate together

Possible causes include:

- Solder bridges.
- Connected GPIO signal wires.
- Incorrect switch terminals.
- Unintended conductive contact.

The reference design shares GND between
the switches.

The individual GPIO signal connections
must remain electrically independent.

Disconnect power before inspecting
or correcting the circuit.

### 8.6. Switch remains active

Inspect for:

- A short between the GPIO and GND.
- Damaged mechanical contacts.
- Incorrectly connected switch terminals.
- Mechanical pressure from the enclosure.

The firmware generates an action on
an accepted transition to LOW.

A permanently LOW input may prevent
normal subsequent press detection.

### 8.7. Repeated or missing switch events

The reference firmware uses an independent
30 ms software debounce interval for
each switch.

Inspect:

- Mechanical switch condition.
- Loose or intermittent connections.
- Incorrect signal wiring.
- Whether the switch was released
  before the next press.
- Whether the startup LED test
  is still running.

The firmware does not implement
automatic repetition while a switch
is held.

It also does not transmit release events.

### 8.8. No action while holding a switch

This may be expected behavior.

A physical press produces one action
event after debounce acceptance.

Keeping the switch pressed does not
produce a continuous stream of actions.

Release the switch and press it again.

---

## 9. LED and Navigation Problems

### 9.1. An LED does not illuminate

Inspect:

- LED polarity.
- Series resistor placement.
- GPIO assignment.
- Ground connection.
- LED condition.

The reference circuit is:

```text
GPIO ---- 220 Ω ---- LED ---- GND
```

Each LED must have its own
current-limiting resistor.

Do not bypass the resistor to
investigate a nonfunctional LED.

### 9.2. Reference LED assignments

| Binary weight | GPIO |
| ---: | ---: |
| 1 | 4 |
| 2 | 22 |
| 4 | 23 |
| 8 | 13 |

The LEDs use active HIGH logic.

### 9.3. Incorrect page representation

Compare the illuminated LED weights
with the expected page number.

Examples:

| Page | Binary | Illuminated weights |
| ---: | :---: | :--- |
| 1 | 0001 | 1 |
| 2 | 0010 | 2 |
| 3 | 0011 | 2, 1 |
| 8 | 1000 | 8 |
| 13 | 1101 | 8, 4, 1 |
| 15 | 1111 | 8, 4, 2, 1 |

If the firmware reports the correct
page and binary value but the physical
LEDs display something different,
inspect LED wiring and weight assignments.

The full binary mapping is available
in [Hardware Documentation](hardware.md).

### 9.4. All LEDs illuminate simultaneously

During startup, all four LEDs are
illuminated together for approximately
one second.

This is expected diagnostic behavior.

During normal navigation, all four
LEDs also illuminate when page 15
is active.

### 9.5. All LEDs are off

The all-off state may occur temporarily
during firmware initialization or
individual LED testing.

Page zero is not a valid navigation page.

If all LEDs remain off during normal
operation, inspect the power supply,
ground connections, firmware startup
and LED circuit.

### 9.6. Navigation wraps unexpectedly

Circular navigation is intentional.

| Current page | Input | Result |
| ---: | :--- | ---: |
| 1 | SW7 — PREV | 15 |
| 15 | SW8 — NEXT | 1 |

This is not a navigation error.

### 9.7. Navigation does not execute a desktop action

SW7 and SW8 are dedicated navigation switches.

They are not included in the 90 configurable
action identifiers.

Core v0.1.0 does not support assigning
desktop actions to these switches.

---

## 10. Firmware Problems

### 10.1. Firmware fails to compile

Verify:

- Arduino IDE installation.
- Espressif ESP32 board package installation.
- Selected development board.
- Availability of required GPIOs.
- Correct sketch location.

Reference source:

```text
firmware/poide_deck/poide_deck.ino
```

No additional third-party Arduino
libraries are required by the
supplied v0.4 sketch.

### 10.2. Firmware upload fails

Inspect:

- Selected serial port.
- Selected board.
- USB data cable.
- Required serial drivers.
- Board-specific bootloader procedure.
- Whether another application occupies the port.

Close Core before uploading firmware.

Close other serial monitoring tools
when necessary.

Follow the manufacturer's instructions
if manual bootloader entry is required.

### 10.3. Device does not respond immediately after reset

Firmware v0.4 performs a blocking
startup LED diagnostic.

| Operation | Explicit delay |
| :--- | ---: |
| Four individual LED tests | 2000 ms |
| Combined LED test | 1000 ms |
| Total | 3000 ms |

Normal button scanning begins after
the initialization procedure completes.

Wait for the READY message or completion
of the visual startup sequence.

### 10.4. Expected startup messages

Open Arduino Serial Monitor at
115200 baud.

Reset the ESP32 if necessary.

Expected firmware output:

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

The Spanish diagnostic strings are
intentional.

They correspond to the current
firmware implementation.

### 10.5. Missing startup banner

The ESP32 may already be running
when the serial connection opens.

The host may therefore miss some
or all startup messages.

Some development boards may reset
when the serial port opens.

Core does not require a complete
startup handshake before interpreting
valid action events.

A missing banner alone does not
establish a firmware failure.

### 10.6. Firmware reports valid events but Core does not

If Arduino Serial Monitor receives
correct messages, the physical input
and firmware path may be operational.

Close Serial Monitor before starting
Core.

Investigate the desktop environment,
serial transport and event interpretation
instead of immediately reflashing
the microcontroller.

---

## 11. Serial Device Detection

The reference prototype was detected
through a Silicon Labs CP210x
USB-to-UART interface.

| Identifier | Reference value |
| :--- | :--- |
| Vendor ID | `0x10C4` |
| Product ID | `0xEA60` |
| Recorded port | COM5 |
| Baud rate | 115200 |

These identifiers describe the
observed USB serial bridge.

They do not uniquely authenticate
a POIDE Deck device.

### 11.1. Enumerate serial devices

From the configured Python environment:

```powershell
python -m serial.tools.list_ports -v
```

This uses PySerial rather than an
additional POIDE Deck CLI argument.

For more detailed programmatic inspection:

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

### 11.2. No serial ports appear

Possible causes:

- USB data cable failure.
- Power-only USB cable.
- Missing serial driver.
- Damaged USB connector.
- Operating system detection problem.
- Disconnected development board.

Inspect Windows Device Manager.

Reconnect the device and compare
the available port list.

### 11.3. Serial port exists but automatic detection fails

Automatic candidate detection depends
on supported USB identifiers.

An alternative USB-to-UART bridge
may expose a valid serial port
without matching the reference
VID/PID combination.

Use manual port selection:

```powershell
python main.py --demo --port COM5
```

Use the actual port assigned to
the connected device.

### 11.4. Bluetooth serial ports appear

Windows may expose serial interfaces
associated with Bluetooth or other
devices.

The presence of COM3, COM4 or another
serial port does not establish that
the ESP32 is connected through it.

Inspect descriptions and USB identifiers
before selecting a port.

### 11.5. Multiple supported candidates

Core provides interactive selection
when multiple supported candidates
are detected.

Identify the intended device before
selecting its port.

VID/PID matching is candidate detection,
not device authentication.

The interactive selection mechanism
is implemented, but its behavior with
multiple physical candidate devices
was not formally validated during
the original serial milestone.

---

## 12. Serial Connection Problems

### 12.1. Access denied when opening a port

An access-related serial exception
may indicate that another application
is using the port.

Common competing applications include:

- Arduino Serial Monitor.
- Another Core instance.
- Serial terminal utilities.
- Development tools with an active connection.

Close the competing application.

Then restart Core.

Do not use administrative privileges
as the first troubleshooting measure.

### 12.2. Port does not exist

The assigned port may change after
disconnecting and reconnecting
the device.

Inspect the current port list:

```powershell
python -m serial.tools.list_ports -v
```

Update the manual port argument
when necessary.

COM5 is a reference value rather
than a fixed application requirement.

### 12.3. Unreadable serial output

The reference serial settings are:

| Parameter | Value |
| :--- | :--- |
| Baud rate | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |

Verify that external serial monitors
use the correct baud rate.

The current Core CLI does not expose
a custom baud-rate argument.

### 12.4. Partial serial messages

USB serial communication may deliver
a message in multiple fragments.

SerialManager uses a persistent
receive buffer to assemble messages
before returning complete lines.

Fragmentation does not necessarily
indicate corrupted data.

Incomplete messages are retained
until a complete line is available,
subject to the implementation's
buffer handling.

### 12.5. Oversized unfinished messages

SerialManager provides basic overflow
protection for unfinished buffered
messages.

The reference threshold is 4096 bytes.

This does not establish a strict
maximum size for every complete
newline-terminated message.

Resynchronization after overflow
also remains a potential area
for improvement.

If unexpected oversized messages
continue to appear, inspect:

- Firmware compatibility.
- Selected serial device.
- Baud rate.
- Communication integrity.
- Whether unrelated data is being
  transmitted over the selected port.

### 12.6. Connection state appears active after disconnection

The is_connected property represents
the local serial connection state.

It does not independently guarantee
that the physical device remains
available or responsive.

A subsequent serial operation may
be required to detect the communication
failure.

---

## 13. Physical Disconnection and Recovery

Core v0.1.0 does not implement
automatic device reconnection.

### 13.1. Recorded Windows disconnection error

During Phase 03 physical validation,
disconnecting the USB cable produced
the following error:

```text
Serial communication error: ClearCommError failed (PermissionError(13, 'Acceso denegado.', None, 5))
```

The application subsequently reported
serial connection closure and Core
shutdown.

This error was observed during an
intentional disconnection test.

It does not independently establish
that every occurrence of PermissionError
13 is caused by physical disconnection.

### 13.2. Recovery procedure

1. Stop the existing Core session if necessary.
2. Reconnect the ESP32.
3. Verify the assigned serial port.
4. Start a new Core session.
5. Verify communication using the diagnostic demonstration.

```powershell
python main.py --demo
```

If necessary:

```powershell
python main.py --demo --port COM5
```

### 13.3. Restore normal operation

After verifying diagnostic communication,
stop the demonstration.

Restart Core with the desired profile:

```powershell
python main.py
```

Or:

```powershell
python main.py --config config/config.example.json
```

Persistent configurations normally remain
available after physical disconnection.

They do not need to be recreated
solely because the serial connection
was interrupted.

### 13.4. Recovery limitations

The Core CLI implementation does not provide:

- Automatic reconnection.
- Automatic device replacement.
- Replay of missed events.
- Event retransmission.
- Communication acknowledgments.

Events generated while disconnected
should not be expected to execute
after reconnection.

---

## 14. Event Interpretation Problems

EventParser transforms firmware
messages into structured event models.

A serial connection alone does not
guarantee protocol compatibility.

### 14.1. Valid action message

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

The expected relationship is:

```text
Action ID = (Page - 1) * 6 + Switch
```

Supported ranges:

| Field | Range |
| :--- | :--- |
| Action ID | 1–90 |
| Page | 1–15 |
| Action switch | 1–6 |

### 14.2. Inconsistent action identifiers

Example:

```text
[ACTION] ID: 90 | PAGE: 1 | SW: 1
```

The individual values are within
their respective ranges.

However, the expected identifier
for page 1 and switch 1 is 1.

The event is therefore invalid.

This is an intentional validation rule.

### 14.3. Inconsistent binary representation

Example:

```text
[PAGE] 03/15 | BIN: 1000
```

Page 3 corresponds to binary 0011,
not 1000.

The parser rejects inconsistent
page representations.

### 14.4. Unknown firmware messages

Bootloader output and unrelated
serial text may be classified
as UnknownEvent.

Unknown events are normally logged
at DEBUG level.

The standard CLI uses INFO as its
default logging threshold.

Consequently, unknown event logs
may not appear in the terminal.

Unknown messages do not execute
configured desktop actions.

### 14.5. Invalid events

Malformed messages belonging to
recognized protocol categories
may be represented as InvalidEvent.

These events are normally logged
as warnings.

They are not dispatched as valid
desktop action events.

### 14.6. Inspect the parser without hardware

From the Core directory:

```python
from poide_core.event_parser import EventParser

parser = EventParser()

messages = [
    "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
    "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
    "[PAGE] 03/15 | BIN: 0011",
    "[PAGE] 03/15 | BIN: 1000",
    "Unrecognized message",
]

for message in messages:
    print(parser.parse(message))
```

This example exercises protocol
interpretation without opening a
serial port or executing actions.

See [Serial Protocol](serial-protocol.md)
for the complete message contract.

---

## 15. Persistent Configuration Problems

<img align="right" src="../assets/mascot/developer.png"
     width="170" alt="POIDE configuration debugging">

Persistent configuration failures
must be distinguished from serial
and operating system failures.

Core loads and applies the selected
configuration before establishing
the normal listening session.

<br clear="all">

### 15.1. Configuration exception categories

| Exception | Meaning |
| :--- | :--- |
| ConfigError | Common configuration failure category |
| ConfigLoadError | Reading, encoding or JSON decoding failure |
| ConfigValidationError | Invalid structure or functional configuration |
| ConfigSaveError | Configuration persistence failure |

The standard CLI reports handled
configuration failures and normally
returns exit code 1.

### 15.2. Configuration file not found

Inspect the expected default file
from core/:

```powershell
Test-Path .\config\config.json
```

Inspect the public example:

```powershell
Test-Path .\config\config.example.json
```

For a custom profile:

```powershell
Test-Path .\config\workspace.json
```

A missing default configuration
is tolerated.

A missing explicitly requested
configuration causes startup failure.

### 15.3. Missing default configuration

A new Core session without a personal
configuration continues without
assigned actions.

This may produce UNASSIGNED results.

To create a personal configuration
from the public example without
overwriting an existing profile:

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

Review the copied assignments
before using them.

### 15.4. Malformed JSON

Common syntax problems include:

- Missing commas.
- Trailing commas.
- Missing quotation marks.
- Incorrectly escaped backslashes.
- Missing closing braces or brackets.
- Unsupported JSON comments.

Inspect basic syntax using:

```powershell
python -m json.tool config/config.json
```

This utility does not enforce the
POIDE Deck schema or all strict
decoder requirements.

A successful json.tool result is
not sufficient to establish complete
configuration validity.

### 15.5. Invalid encoding

The loader expects UTF-8 text.

Save configuration files using
UTF-8 without a byte order mark.

Encoding failures may occur when
a file is created using an editor
or shell with a different default
text encoding.

### 15.6. Unsupported schema version

The current supported version is:

```json
"schema_version": 1
```

The value must be an integer.

The following are invalid:

```json
"schema_version": "1"
```

```json
"schema_version": 1.0
```

```json
"schema_version": true
```

Core does not implement automatic
schema migration.

### 15.7. Missing or unknown fields

The root object requires exactly:

```json
{
    "schema_version": 1,
    "name": "My Workspace",
    "bindings": []
}
```

Each individual binding requires exactly:

```json
{
    "action_id": 1,
    "action_type": "debug.log",
    "parameters": {
        "message": "Hello POIDE!"
    }
}
```

Additional unsupported fields are rejected.

The parameters field must be present,
even when an action accepts an empty
parameter object.

### 15.8. Duplicate action identifiers

Each action identifier may appear
only once within a configuration.

If two bindings use action ID 1,
remove or reassign the duplicate.

The configuration format supports
a maximum of 90 unique bindings.

### 15.9. Duplicate JSON keys

Example:

```json
{
    "schema_version": 1,
    "name": "First",
    "name": "Second",
    "bindings": []
}
```

Core rejects duplicate object keys
rather than silently choosing the
last value.

This rule also applies to nested
parameter objects.

### 15.10. Invalid numeric constants

Core rejects unsupported numeric
constants such as:

```text
NaN
Infinity
-Infinity
```

Non-finite floating-point values
are also rejected during structural
validation.

### 15.11. Unknown action type

The standard registered catalog contains:

```text
application.launch
browser.open
debug.log
keyboard.hotkey
keyboard.press
```

Action type identifiers are
case-sensitive.

Surrounding whitespace is not accepted.

Verify that the configured identifier
matches the registered implementation.

A structurally valid configuration
may contain an unknown action type
and still fail during functional
application.

### 15.12. Invalid action parameters

Review the concrete action contract.

| Action type | Required parameters |
| :--- | :--- |
| debug.log | message |
| keyboard.press | key |
| keyboard.hotkey | keys |
| application.launch | path |
| browser.open | url |

Application launching also accepts
the optional args field.

The complete parameter reference
is available in [Action Catalog](actions.md).

---

## 16. Validate a Configuration Without Hardware

Configuration diagnosis does not
require an attached ESP32.

### 16.1. Structural validation

From the Core directory:

```python
from poide_core.config_manager import ConfigManager

config = ConfigManager.load(
    "config/config.example.json"
)

print("Name:", config.name)
print("Bindings:", config.binding_count)
```

Expected reference values:

```text
Name: POIDE Deck Example
Bindings: 7
```

This verifies the document structure.

It does not establish that every
configured action can execute on
the current host.

### 16.2. Structural and functional validation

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
    print("Configuration accepted")
    print("Name:", config.name)
    print("Bindings:", config.binding_count)
    print("Core running:", core.running)
    print("Serial connected:", core.serial_manager.is_connected)
```

Expected successful reference state:

```text
Configuration accepted
Name: POIDE Deck Example
Bindings: 7
Core running: False
Serial connected: False
```

The configured executables must
still be available for functional
validation to succeed.

### 16.3. Inspect active assignments

After loading the profile:

```python
for binding in core.action_engine.list_bindings():
    print(
        binding.action_id,
        binding.action_type,
        binding.parameters,
    )
```

This allows the active binding
collection to be inspected without
executing any configured action.

### 16.4. Isolate an invalid personal profile

If normal startup fails due to
the personal configuration, use:

```powershell
python main.py --demo
```

The diagnostic demonstration
ignores persistent configuration.

If diagnostic communication succeeds,
investigate the selected profile
rather than reinstalling the firmware.

---

## 17. Configuration Persistence Problems

### 17.1. Modified assignments do not take effect

Core loads its configuration during startup.

It does not automatically monitor
the configuration file for changes.

To apply a manual modification:

1. Stop Core.
2. Edit the intended JSON file.
3. Save the file.
4. Restart Core using that file.

Verify that the execution mode is
not a demonstration.

Demonstration modes ignore persistent
assignments.

### 17.2. Incorrect configuration file was modified

The following files serve different purposes:

| File | Purpose |
| :--- | :--- |
| config.example.json | Public reference template |
| config.json | Personal default profile |
| Custom JSON file | Explicitly selected configuration |

Changing config.example.json does
not change an existing config.json
automatically.

Verify the configuration path
reported during startup.

### 17.3. Existing bindings disappeared

Configuration application performs
complete replacement rather than merging.

For example:

```text
Previous bindings: 1, 2, 3
New profile: 7, 90
Active bindings after application: 7, 90
```

The previous identifiers become
unassigned.

Applying an empty configuration
clears all active assignments.

This is expected behavior.

### 17.4. Configuration fails to save programmatically

ConfigManager.save() requires the
destination directory to exist.

Inspect:

- Destination directory availability.
- Filesystem permissions.
- Destination filename.
- Whether the destination is a directory.
- File locks or competing access.
- Validity of the configuration model.

The standard CLI does not provide
a dedicated save command.

Programmatic persistence is described
in [Persistent Configuration](configuration.md).

### 17.5. Temporary file remains after save failure

ConfigManager uses a temporary file
and attempts cleanup after saving.

If cleanup itself fails, a warning
may be logged.

Inspect the destination directory
and the reported filesystem error.

Do not delete files indiscriminately
while another configuration operation
may be active.

### 17.6. Original file integrity after failed saving

The atomic replacement procedure
reduces the risk of partially written
destination files.

The recorded tests verify preservation
of existing contents in tested
failure scenarios.

This does not guarantee absolute
durability under every power-loss,
filesystem or concurrent-write condition.

Maintain independent backups of
important configuration files.

---

## 18. Action Execution Statuses

ActionEngine returns structured
results for execution attempts.

Understanding these results helps
identify the affected component.

| Status | Interpretation |
| :--- | :--- |
| SUCCESS | Action implementation returned without exception |
| UNASSIGNED | No active binding exists for the identifier |
| UNKNOWN_ACTION | Required action implementation is not registered |
| INVALID_PARAMETERS | Expected validation failure before execution |
| EXECUTION_ERROR | Unexpected validation or execution failure |
| INVALID_EVENT | Invalid action event supplied to the engine |

### 18.1. SUCCESS without visible behavior

SUCCESS does not independently confirm
every external operating system effect.

For example:

- The focused application may ignore a shortcut.
- A launched process may fail after creation.
- A browser may open without loading the website.
- A media key may not affect the expected device.

Investigate the concrete action and
host operating system conditions.

### 18.2. UNASSIGNED

Example:

```text
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

This is normally an expected result
for a valid identifier without
an active assignment.

Verify:

- Current physical page.
- Action identifier.
- Selected profile.
- Presence of the corresponding binding.
- Whether a demonstration is active.

### 18.3. UNKNOWN_ACTION

This is a defensive execution result.

Normally, unknown implementations
are rejected during binding validation.

If this result appears, inspect the
engine registry and any programmatic
extensions or modifications.

### 18.4. INVALID_PARAMETERS

The binding may no longer satisfy
the requirements of its implementation.

For example, a configured executable
may have been removed after the
profile was applied.

Review the action-specific error
message.

### 18.5. EXECUTION_ERROR

The action encountered an unexpected
validation failure or an exception
during execution.

Inspect the detailed error message.

Possible causes include:

- PyAutoGUI failsafe.
- Operating system permission failure.
- Process creation failure.
- Browser-opening failure.
- Unexpected implementation error.

Handled execution errors do not
normally terminate the Core session.

### 18.6. INVALID_EVENT

The engine rejected an invalid event
before resolving its configured action.

Inspect the event type, identifier,
page, switch and mathematical consistency.

Events rejected by EventParser are
normally filtered before reaching
action execution.

---

## 19. Physical Page and Action ID Problems

The current page determines which
six action identifiers are accessible.

```text
Action ID = (Page - 1) * 6 + Switch
```

### Common examples

| Page | SW1 | SW2 | SW3 | SW4 | SW5 | SW6 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | 3 | 4 | 5 | 6 |
| 2 | 7 | 8 | 9 | 10 | 11 | 12 |
| 15 | 85 | 86 | 87 | 88 | 89 | 90 |

### 19.1. Correct switch executes an unexpected action

Verify the current page indication.

SW1 does not always correspond
to action ID 1.

On page 2, it corresponds to ID 7.

On page 15, it corresponds to ID 85.

Inspect the active binding for
the identifier reported in Core.

### 19.2. Restarting Core does not necessarily reset the page

Navigation state belongs to the ESP32.

Restarting only the desktop application
does not explicitly command the device
to return to page 1.

Opening a serial connection may reset
some development boards, but this
behavior should not be assumed
for every session.

Inspect the physical binary LEDs
or reset the ESP32 when necessary.

### 19.3. Simultaneous action and navigation presses

The firmware processes switches
sequentially in array order.

Action switches appear before
navigation switches.

There is no dedicated simultaneous
physical chord recognition mechanism.

Avoid assuming that pressing multiple
physical buttons creates a configured
keyboard combination.

A keyboard hotkey is a desktop action
assigned to one physical identifier.

---

## 20. Keyboard Automation Problems

### 20.1. Unsupported key identifier

Inspect the key collection used
by the installed implementation.

```powershell
python -c "import pyautogui; print(sorted(set(pyautogui.KEYBOARD_KEYS)))"
```

Examples of common identifiers:

```text
enter
ctrl
shift
alt
esc
volumeup
volumedown
```

The validator normalizes key names
by removing surrounding whitespace
and converting them to lowercase.

Not every recognized identifier
is guaranteed to produce the same
physical effect on every platform.

### 20.2. Keyboard combination rejected

Correct representation:

```json
{
    "keys": ["ctrl", "c"]
}
```

Incorrect representation:

```json
{
    "keys": "ctrl+c"
}
```

A combination requires at least
two supported key identifiers.

Duplicate normalized identifiers
are rejected.

For example:

```json
{
    "keys": ["CTRL", " ctrl "]
}
```

### 20.3. Shortcut affects the wrong application

Keyboard actions operate on the
currently focused application.

Core does not automatically select
or verify the target window.

Before triggering an action:

1. Open the intended application.
2. Focus the appropriate window.
3. Confirm the expected input context.
4. Press the configured POIDE Deck switch.

Use an expendable document during testing.

### 20.4. Keyboard action reports SUCCESS but nothing happens

Possible causes include:

- Incorrect application focus.
- Unsupported application shortcut.
- Operating system restrictions.
- Different keyboard layout.
- Media key behavior.
- Target application permissions.

Test a simple action such as Enter
inside Notepad.

Then investigate more complex shortcuts.

### 20.5. Volume controls do not work

Verify the exact configured key:

```json
{
    "key": "volumeup"
}
```

Or:

```json
{
    "key": "volumedown"
}
```

Inspect:

- Operating system audio settings.
- Selected audio output device.
- Media key support.
- Active application behavior.

Core sends a keyboard event.

It does not directly implement
an audio volume API.

### 20.6. Holding a switch does not repeat a key

This is expected.

The firmware emits a single action
event for an accepted press.

The keyboard implementation executes
the configured key operation once.

Continuous key holding and repeated
execution are not implemented.

---

## 21. PyAutoGUI Failsafe

PyAutoGUI provides a library-level
failsafe mechanism.

The reference development environment
preserves:

```python
pyautogui.FAILSAFE == True
```

### 21.1. Verify failsafe settings

```powershell
python -c "import pyautogui; print('FAILSAFE:', pyautogui.FAILSAFE); print('PAUSE:', pyautogui.PAUSE)"
```

Recorded reference values:

```text
FAILSAFE: True
PAUSE: 0.1
```

### 21.2. Failsafe-triggered execution error

A keyboard action may fail when
the mouse pointer reaches a designated
failsafe corner.

The resulting FailSafeException
is handled by ActionEngine and
reported as EXECUTION_ERROR.

### 21.3. Recovery

1. Move the pointer away from the failsafe corner.
2. Verify the intended application focus.
3. Trigger the keyboard action again.
4. Inspect the resulting execution log.

During physical validation, recovery
was confirmed without restarting Core
or reconnecting the ESP32.

### 21.4. Do not disable failsafe as a routine fix

Disabling the failsafe removes an
existing library-level protection.

The recommended approach is to
identify and resolve the condition
that triggered it.

### 21.5. Failsafe limitations

The mechanism does not globally stop:

- Serial reception.
- Diagnostic logging.
- Application launchers.
- Browser launchers.
- Previously launched processes.

It is not a complete emergency-stop
system for POIDE Deck.

---

## 22. Application Launcher Problems

The application launcher is oriented
toward Windows executable files.

It accepts an existing absolute
executable path or a resolvable
bare executable name.

### 22.1. Executable cannot be found

Inspect command availability:

```powershell
Get-Command notepad.exe
```

Inspect resolution through the
actual Core helper:

```powershell
python -c "from poide_core.actions.launcher import resolve_executable; print(resolve_executable('notepad.exe'))"
```

This command does not launch the
application.

### 22.2. Unsupported file extension

Core v0.1.0 supports the .exe
extension for application launching.

The following are not directly
supported executable targets:

```text
.bat
.cmd
.ps1
.txt
.lnk
```

Do not rename an unsupported file
to .exe as a workaround.

Changing a filename extension
does not create a valid executable.

### 22.3. Relative executable path rejected

Examples of unsupported paths:

```text
folder\program.exe
..\program.exe
```

Use a valid absolute path or a
resolvable bare executable name.

Examples:

```text
notepad.exe
C:\Windows\System32\notepad.exe
```

The absolute path is illustrative
and must exist on the actual host.

### 22.4. Incorrect Windows path escaping

Within a JSON string, backslashes
must be escaped correctly.

Correct example:

```json
{
    "path": "C:\\Windows\\System32\\notepad.exe"
}
```

This differs from ordinary PowerShell
path notation.

### 22.5. Invalid executable arguments

The args field must be an array
of strings in a persistent profile.

Correct:

```json
{
    "path": "notepad.exe",
    "args": [
        "C:\\Example\\notes.txt"
    ]
}
```

Incorrect:

```json
{
    "path": "notepad.exe",
    "args": "C:\\Example\\notes.txt"
}
```

Null characters inside arguments
are rejected.

The launcher does not independently
validate the meaning or existence
of every supplied argument.

### 22.6. Application no longer exists

Executable availability is checked
during configuration and execution
validation.

Removing or relocating a configured
application may cause a later
validation failure.

Update the executable path and
reload the configuration.

### 22.7. Process starts but no application window appears

The application launcher uses
subprocess.Popen().

It does not wait for application
initialization or monitor window creation.

A successful process-launch request
does not guarantee a visible window.

Inspect the application independently.

### 22.8. Application launches multiple instances

Repeated physical action events may
produce repeated process-launch requests.

The launched application may create
multiple instances or reuse an
existing instance.

Core does not enforce single-instance
application behavior.

### 22.9. Application remains open after Core shutdown

This is expected.

Core does not retain a process
registry or terminate previously
launched applications during shutdown.

Close external applications using
their normal operating system controls.

---

## 23. Browser Launcher Problems

### 23.1. Unsupported URL scheme

Only HTTP and HTTPS addresses
are supported.

Correct:

```json
{
    "url": "https://github.com"
}
```

Unsupported examples:

```text
ftp://example.com
file:///example.txt
mailto:user@example.com
```

### 23.2. Missing URL scheme or hostname

Incorrect:

```text
github.com
https://
```

Correct:

```text
https://github.com
```

The URL validator requires a
supported scheme and a hostname.

### 23.3. Invalid port

Examples of invalid URLs:

```text
https://example.com:99999
https://example.com:abc
```

Use a valid port when one is
required by the destination.

### 23.4. Internal whitespace

URLs containing unencoded spaces
are rejected.

Incorrect:

```text
https://example.com/my page
```

Illustrative encoded representation:

```text
https://example.com/my%20page
```

### 23.5. Embedded credentials rejected

URLs containing embedded usernames
or passwords are not supported.

Do not include credentials or
access tokens in shared configuration
files.

### 23.6. Default browser does not open

Inspect:

- Default browser configuration.
- Browser installation.
- Operating system permissions.
- Whether the address can be opened manually.

BrowserLaunchAction uses Python's
webbrowser module.

If webbrowser.open() returns False,
the action raises an execution error.

### 23.7. Browser opens but page does not load

Core validates the URL structure
and requests browser navigation.

It does not verify:

- DNS resolution.
- Internet connectivity.
- HTTP responses.
- Website availability.
- Certificate validity.
- Destination content.

A successful browser-opening request
does not guarantee successful page loading.

### 23.8. Website opens in an unexpected window

The implementation requests:

```python
webbrowser.open(
    url,
    new=2,
    autoraise=True,
)
```

These parameters request a new tab
and raised browser window where
possible.

The actual behavior depends on
the browser and host environment.

---

## 24. CLI Argument Problems

### 24.1. Unrecognized argument

Inspect the supported CLI options:

```powershell
python main.py --help
```

Core v0.1.0 does not implement
additional arguments merely because
they are common in other applications.

Unsupported examples include:

```text
--version
--list-ports
--validate-config
--save-config
--reconnect
--log-level
```

### 24.2. Mutually exclusive execution modes

The following arguments cannot
be combined with one another:

```text
--config
--demo
--demo-keyboard
--demo-launcher
```

Incorrect:

```powershell
python main.py --demo --config config/config.json
```

Correct:

```powershell
python main.py --demo
```

Or:

```powershell
python main.py --config config/config.json
```

### 24.3. Manual port with an execution mode

The --port argument remains compatible
with every execution mode.

Example:

```powershell
python main.py --demo-keyboard --port COM5
```

### 24.4. Required argument value missing

Incorrect:

```powershell
python main.py --config
```

Correct:

```powershell
python main.py --config config/config.example.json
```

### 24.5. Inspect exit status

Immediately after application termination:

```powershell
$LASTEXITCODE
```

| Exit code | Meaning |
| ---: | :--- |
| 0 | Normal application termination |
| 1 | Handled configuration, serial or unexpected application error |
| 2 | Invalid command-line arguments |

These describe the normal CLI
control paths.

Individual action execution results
are separate from process exit codes.

---

## 25. Shutdown Problems

### 25.1. Ctrl+C does not stop Core

Verify that the terminal running
Core currently has focus.

If another application has focus,
Ctrl+C may perform a normal copy
operation instead.

Return to the terminal and attempt
controlled shutdown.

### 25.2. Terminal appears paused

Inspect whether text selection or
another terminal interaction is
preventing normal operation.

During Phase 03 development, an
apparent shutdown failure was
associated with a PowerShell window
that was not updating normally.

Leaving the problematic terminal
state restored normal operation.

The exact internal mechanism was
not conclusively established.

### 25.3. Inspect active Python processes

If necessary, inspect running
Python processes:

```powershell
Get-Process python -ErrorAction SilentlyContinue
```

Multiple Python processes may exist
for unrelated applications.

Do not terminate every Python process
indiscriminately.

Identify the process associated
with the affected Core session.

Forced process termination should
be reserved for situations where
controlled shutdown is unavailable.

### 25.4. Expected shutdown messages

A normal interrupted session may report:

```text
[INFO] Shutdown requested
[INFO] Serial connection closed
[INFO] POIDE Deck Core stopped
```

The exact output depends on the
state of the connection.

### 25.5. Serial port remains unavailable

Possible causes:

- Another Core instance remains active.
- Arduino Serial Monitor is open.
- A different application occupies the port.
- The USB driver has not recovered normally.

Inspect competing applications and
the current device connection.

Reconnect the device if necessary.

---

## 26. Logging and Diagnostic Evidence

Core uses Python's standard logging
module.

The default CLI threshold is INFO.

### 26.1. Log interpretation

| Level | Diagnostic relevance |
| :--- | :--- |
| DEBUG | Unknown messages and lower-level information |
| INFO | Startup, recognized events and normal results |
| WARNING | Invalid events and execution failures |
| ERROR | Configuration or communication failures |

The standard CLI does not currently
expose a configurable log-level argument.

### 26.2. Capture a diagnostic session

PowerShell can capture console
output while displaying it:

```powershell
python main.py --demo 2>&1 |
    Tee-Object -FilePath .\poide-diagnostic.log
```

This is an external shell workflow.

It is not built-in Core log persistence.

### 26.3. Information to preserve

Useful diagnostic evidence includes:

- Exact execution command.
- Core version.
- Firmware version.
- Selected serial port.
- Configuration mode.
- Reported action identifier.
- Execution status.
- Relevant exception message.
- Steps required to reproduce the issue.

### 26.4. Privacy considerations

Before publishing logs, inspect them
for sensitive information.

Remove:

- Personal filesystem paths.
- Credentials.
- Access tokens.
- Private configuration contents.
- Sensitive executable arguments.
- Personal browser destinations.

Diagnostic logs and configuration
backups should not be committed
without review.

---

## 27. Version Control and Personal Configuration

The default personal configuration
is excluded from Git using the
repository's root .gitignore rule:

```gitignore
/core/config/config.json
```

### 27.1. Verify the ignore rule

From the repository root:

```powershell
git check-ignore core/config/config.json
```

Expected output:

```text
core/config/config.json
```

### 27.2. Verify tracked state

```powershell
git ls-files -- core/config/config.json
```

No output indicates that the file
is not currently listed as tracked.

An ignore rule does not automatically
remove a file that was already tracked.

### 27.3. Public example configuration

The public example must remain
available to repository users.

Verify that it is not excluded:

```powershell
git check-ignore core/config/config.example.json
```

For the intended configuration,
no matching ignore rule is expected.

### 27.4. Ignore rule appears ineffective

Inspect:

- Whether .gitignore was saved.
- Whether the rule is located
  in the intended .gitignore file.
- Whether the path matches the file.
- Whether the file is already tracked.
- Whether a conflicting ignore rule exists.

Useful diagnostic command:

```powershell
git check-ignore -v core/config/config.json
```

During configuration development,
an unsaved .gitignore modification
temporarily caused an expected
exclusion to be absent.

Saving the file and repeating
the verification resolved the issue.

This was an operational incident,
not a ConfigManager defect.

### 27.5. Additional profiles and backups

Custom profiles and configuration
backups are not automatically
excluded by the specific default
configuration rule.

Inspect Git status before committing:

```powershell
git status --short
```

Do not assume that all JSON files
inside the configuration directory
are ignored.

---

## 28. Recorded Development Incidents

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE incident investigation">

The following incidents were
recorded during Phase 03 development.

They are retained to document
observed failures, diagnostic
decisions and corrective actions.

<br clear="all">

### 28.1. BUG-001 — Apparent graceful shutdown failure

| Property | Recorded information |
| :--- | :--- |
| Milestone | 03.02 |
| Symptom | Ctrl+C appeared ineffective |
| Affected area | Serial communication and terminal interaction |
| Exact root cause | Not conclusively established |
| Observed resolution | Normal terminal operation restored |
| Status | Closed |

During development, the relationship
between serial reception, Python
processes and terminal behavior
was investigated.

The following improvements were
retained in the serial architecture:

- Non-blocking serial reception.
- Persistent byte buffering.
- Fragmented message assembly.
- Basic overflow protection.
- Approximately 10 ms idle polling delay.

The apparent shutdown problem
stopped reproducing after the
terminal condition was resolved.

Controlled shutdown was subsequently
validated using physical hardware.

This incident is not evidence of
a confirmed PySerial defect.

### 28.2. BUG-002 — Invalid action identifier logging

| Property | Recorded information |
| :--- | :--- |
| Milestone | 03.04 |
| Component | PoideCore |
| File | poide_core/core.py |
| Detection | Automated integration test |
| Root cause | Numeric formatting of an optional identifier |
| Status | Resolved |

The affected integration test was:

```text
test_invalid_action_event_is_rejected
```

The test supplied an intentionally
inconsistent ActionEvent.

```python
ActionEvent(90, 1, 1)
```

ActionEngine correctly returned
INVALID_EVENT with action_id
set to None.

The original logging implementation
attempted to format the missing
identifier using %02d.

Recorded error:

```text
TypeError: %d format: a real number is required, not NoneType
```

The correction introduced conditional
identifier formatting:

```python
action_id = (
    f"{result.action_id:02d}"
    if result.action_id is not None
    else "N/A"
)
```

The defect was located in the
representation of the execution
result, not in the engine's event
validation logic.

The affected integration test and
complete regression passed after
the correction.

### 28.3. Configuration development incidents

| Incident | Classification | Resolution |
| :--- | :--- | :--- |
| Unexpected pasted character in Python REPL | Interactive input error | Corrected the pasted expression |
| Incorrect indentation in REPL helper | Interactive input error | Re-entered the helper correctly |
| Existing personal profile differed from example | Expected configuration independence | Preserved and validated both files |
| Unsaved Git ignore rule | Operational mistake | Saved and verified the rule |

These incidents do not all represent
production software defects.

### 28.4. Intentional failure scenarios

The following conditions were
introduced deliberately during
validation:

- Invalid event construction.
- Malformed JSON.
- Invalid configuration bindings.
- Simulated filesystem failures.
- Physical USB disconnection.
- PyAutoGUI failsafe activation.

Expected failures in these scenarios
were used to verify the application's
defensive behavior.

They should not automatically be
classified as newly discovered defects.

---

## 29. Automated Regression Problems

The complete Phase 03 baseline
contains 680 automated test cases
across 14 test modules.

### 29.1. Install development dependencies

From core/:

```powershell
python -m pip install -r requirements-dev.txt
```

### 29.2. Run the complete regression

```powershell
python -m pytest -q
```

Recorded final Phase 03 result:

```text
680 passed in 1.49s
```

This result was recorded on
November 30, 2026.

The execution duration may differ
between environments and individual runs.

### 29.3. Inspect test collection

```powershell
python -m pytest --collect-only -q
```

This helps determine whether the
expected tests are being discovered.

### 29.4. Investigate a failing test

```powershell
python -m pytest -x -v --tb=long
```

Inspect:

- Failing test identifier.
- Expected value.
- Actual value.
- Exception traceback.
- Environment dependencies.
- Relevant implementation changes.

### 29.5. Run the affected suite independently

Serial communication:

```powershell
python -m pytest tests/test_serial_manager.py -v
```

Event parsing:

```powershell
python -m pytest tests/test_event_parser.py -v
```

Action execution:

```powershell
python -m pytest tests/test_action_engine.py -v
```

Keyboard actions:

```powershell
python -m pytest tests/test_keyboard_actions.py -v
```

Launcher actions:

```powershell
python -m pytest tests/test_launcher_actions.py -v
```

Configuration integration:

```powershell
python -m pytest tests/test_config_integration.py -v
```

### 29.6. Real external effects during automated testing

If an automated test unexpectedly
launches an application, opens a
browser or sends real keyboard input,
stop the test.

Inspect the mocked dependency
and its patch location.

The appropriate test boundary should
simulate external operating system
effects when physical execution
is not part of the test objective.

### 29.7. Do not conceal a regression

Do not modify expected assertions
solely to make a failing test pass.

Determine whether the failure
represents:

- An implementation defect.
- An outdated test expectation.
- An approved functional change.
- An environment incompatibility.
- A test implementation error.

See [Testing & Quality Assurance](testing.md)
for the complete verification strategy.

---

## 30. Complete Recovery Procedure

The following procedure provides
a structured recovery sequence
when the affected layer is unclear.

It is intended to avoid unnecessary
reinstallation or firmware changes.

### Stage A — Preserve current state

1. Stop Core if it is running.
2. Record relevant errors.
3. Preserve the personal configuration.
4. Close external serial monitoring applications.

### Stage B — Verify the software environment

```powershell
python --version

python -m pip show pyserial pyautogui

python main.py --help
```

If these checks fail, resolve the
Python environment before continuing.

### Stage C — Verify device detection

```powershell
python -m serial.tools.list_ports -v
```

Confirm that the expected device
port exists.

### Stage D — Verify firmware independently

Open Arduino Serial Monitor at
115200 baud.

Verify:

- Startup messages when available.
- Action messages.
- Navigation messages.
- Binary page representation.

Close Serial Monitor after testing.

### Stage E — Verify diagnostic execution

```powershell
python main.py --demo
```

Confirm diagnostic action execution
on pages 1 and 15.

Stop the session using Ctrl+C.

### Stage F — Verify keyboard integration

```powershell
python main.py --demo-keyboard
```

Use a controlled test application.

Stop the session after verification.

### Stage G — Verify launcher integration

```powershell
python main.py --demo-launcher
```

Confirm the required executables
and trusted browser destinations
before triggering their actions.

### Stage H — Verify the public configuration

```powershell
python main.py --config config/config.example.json
```

Confirm the seven reference bindings.

### Stage I — Restore personal operation

```powershell
python main.py
```

Verify that the intended personal
configuration is loaded.

### Stage J — Run automated regression if code changed

```powershell
python -m pytest -q
```

If the issue persists, preserve
the diagnostic evidence and prepare
a reproducible issue report.

---

## 31. Known Limitations That Are Not Necessarily Defects

Some observed behavior corresponds
to the intentionally limited scope
of Core v0.1.0.

| Observed behavior | Current explanation |
| :--- | :--- |
| Device does not act as a native USB keyboard | Desktop automation requires Core |
| Held switch does not repeatedly execute | Firmware emits one accepted press event |
| Navigation switches cannot be assigned actions | SW7 and SW8 are reserved |
| Action ID changes with page | Identifiers depend on page and switch |
| Missing personal profile produces unassigned actions | Default file is optional |
| Demo ignores personal configuration | Demonstration isolation |
| Profile application removes previous assignments | Complete replacement semantics |
| JSON edits require restart | No automatic reload |
| Multiple simultaneous actions are not supported | Synchronous execution |
| No automatic reconnection in Core CLI | Start a new Core session; Studio provides optional automatic recovery |
| Applications remain open after Core stops | External process lifecycle is independent |
| Browser SUCCESS does not verify page loading | No network or page-content verification |
| Keyboard shortcuts depend on application focus | No automatic target-window management |
| Core CLI has no graphical profile editor | Use Studio for visual profile editing |
| No dynamic plugin installation | Explicit Python registration only |
| Core CLI requires Python | Studio additionally provides standalone and installed execution |
| Linux or macOS behavior may differ | Windows 11 is the validated platform |

These limitations remain relevant
when reporting defects.

A request for a capability that is
not currently implemented may be
more appropriately classified as
a feature proposal.

---

## 32. Reporting an Issue

POIDE Deck encourages reproducible
technical observations.

A useful issue report should explain
the environment, expected behavior
and actual result.

Repository:

[POIDE Deck on GitHub](https://github.com/Elluis9550/poide-deck)

### 32.1. Recommended issue report template

```markdown
## Summary

Describe the observed problem.

## Environment

- Core version:
- Firmware version:
- Operating system:
- Python version:
- ESP32 board model:
- USB serial bridge:
- Serial port:

## Execution Mode

Default configuration, custom configuration,
diagnostic demo, keyboard demo or launcher demo.

## Command

Provide the command used to start Core.

## Steps to Reproduce

1.
2.
3.

## Expected Behavior

Describe the expected result.

## Actual Behavior

Describe what occurred.

## Relevant Logs

Include sanitized error messages.

## Diagnostic Checks Performed

Describe the troubleshooting steps already tried.

## Reproducibility

Always, intermittent or observed once.

## Additional Observations

Include relevant hardware or configuration details.
```

This is a recommended reporting
format.

It does not imply that a dedicated
GitHub issue template has already
been added to the repository.

### 32.2. Issue classification

Suggested classifications include:

- Hardware issue.
- Firmware issue.
- Serial communication issue.
- Event interpretation issue.
- Configuration issue.
- Action execution issue.
- Operating system compatibility issue.
- Documentation issue.
- Test regression.
- Feature request.

These are descriptive categories,
not a claim that corresponding
GitHub labels already exist.

### 32.3. Collect environment information

```powershell
python --version

python -m pip show pyserial pyautogui pytest

git rev-parse HEAD

git status --short
```

A Git commit identifier alone does
not completely describe an environment
with uncommitted modifications.

Review all collected information
before sharing it publicly.

---

## 33. Security During Troubleshooting

Troubleshooting should not remove
existing protections unnecessarily.

### Recommended practices

- Keep the PyAutoGUI failsafe enabled.
- Avoid running Core as administrator without need.
- Use trusted serial devices.
- Review configuration files before loading them.
- Avoid executing unknown programs.
- Inspect executable arguments.
- Verify browser destinations.
- Preserve important configuration backups.
- Disconnect power before changing hardware wiring.
- Avoid publishing sensitive diagnostic information.

### 33.1. Device identity

VID/PID matching does not authenticate
the connected serial device.

Only trusted devices should be
connected to Core.

A different device capable of
generating valid action events
could trigger configured behaviors.

### 33.2. Configuration validity

A valid configuration is not
necessarily a safe configuration.

Review the actual behavior associated
with each binding.

### 33.3. Application launching

The launcher uses shell=False.

This does not establish an execution
sandbox or prevent a profile from
explicitly launching a command
interpreter.

### 33.4. Diagnostic boundaries

The current troubleshooting procedures
provide functional diagnosis.

They do not constitute formal
penetration testing, malware analysis
or commercial safety certification.

---

## 34. Post-Recovery Verification Checklist

Use the following checklist after
resolving an issue.

These are proposed verification steps,
not pre-completed test results.

### Environment

- [ ] Intended Python interpreter is available.
- [ ] Production dependencies import successfully.
- [ ] CLI help works.

### Physical device

- [ ] ESP32 powers on normally.
- [ ] Startup LED behavior is correct.
- [ ] Switches generate their expected messages.
- [ ] Navigation and binary indication agree.

### Communication

- [ ] The intended serial device is detected.
- [ ] Core establishes a connection.
- [ ] Valid events are recognized.
- [ ] Invalid or unknown events do not execute actions.

### Configuration

- [ ] The intended profile loads successfully.
- [ ] Expected assignments are present.
- [ ] Personal configuration contents are preserved.
- [ ] Configuration modifications take effect after restart.

### Action execution

- [ ] Diagnostic logging works.
- [ ] Relevant keyboard actions work.
- [ ] Relevant application launchers work.
- [ ] Relevant browser actions work.
- [ ] Unassigned identifiers produce no unintended action.

### Recovery

- [ ] Ctrl+C terminates the session.
- [ ] Serial resources are released.
- [ ] A new session reconnects successfully.
- [ ] Relevant regression tests pass after code changes.
- [ ] The issue and its resolution are documented.

The required verification scope
depends on the original issue.

Not every troubleshooting operation
requires repeating every physical
acceptance scenario.

---

## 35. AI-Assisted Troubleshooting

Artificial intelligence tools were
used throughout Phase 03 to assist
with:

- Interpretation of error messages.
- Diagnostic procedure design.
- Architectural analysis.
- Proposed software corrections.
- Automated test generation.
- Hardware troubleshooting guidance.
- Development documentation.

The project maintainer performed
the local software execution,
physical hardware inspection,
manual verification and acceptance
testing.

The documented historical incidents
correspond to observations made
during development.

Suggested diagnostic commands and
procedures should be evaluated in
the actual user's environment.

AI assistance does not constitute
independent technical certification.

For additional information, see
the [AI Usage Declaration](../AI-USAGE.md).

---

## 36. Related Documentation

| Document | Diagnostic relevance |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and current scope |
| [POIDE Deck Core](../core/README.md) | Desktop software operation |
| [POIDE Deck Studio](../studio/README.md) | Graphical application reference |
| [Studio User Guide](studio.md) | Graphical setup and operation |
| [Studio Architecture](studio-architecture.md) | Application component responsibilities |
| [Studio Interface](studio-interface.md) | QML, validation and presentation |
| [Studio Profiles](studio-profiles.md) | Profile persistence and protection |
| [Studio Device Integration](studio-device.md) | Serial communication and recovery |
| [Studio Runtime](studio-runtime.md) | Action execution and queue behavior |
| [Background Operation](studio-background.md) | System tray, instance activation and shutdown |
| [Application Settings](studio-settings.md) | Persistent preferences and startup profiles |
| [Automatic Device Connection](device-connection.md) | Automatic connection and recovery |
| [Standalone Distribution](distribution.md) | Packaged resources and runtime dependencies |
| [Windows Installer](windows-installer.md) | Installation and uninstallation procedures |
| [Distribution Validation](distribution-validation.md) | Distribution verification and known limitations |
| [Getting Started](getting-started.md) | Initial installation and assembly |
| [Hardware Documentation](hardware.md) | Electrical connections and components |
| [Firmware Documentation](firmware.md) | Embedded input and navigation behavior |
| [Serial Protocol](serial-protocol.md) | Message formats and interpretation |
| [Core Architecture](core-architecture.md) | Component responsibilities |
| [Persistent Configuration](configuration.md) | Configuration validation and persistence |
| [Action Catalog](actions.md) | Action-specific parameter requirements |
| [CLI Reference](cli.md) | Commands and runtime behavior |
| [Testing & Quality Assurance](testing.md) | Regression and physical acceptance |
| [Changelog](../CHANGELOG.md) | Recorded project changes |
| [AI Usage Declaration](../AI-USAGE.md) | Development transparency |
| [Project Licensing](../LICENSING.md) | Licensing conditions |

---

<div align="center">

  <img src="../assets/mascot/debugger.png"
       width="180"
       alt="POIDE software debugger">

  <p>
    <strong>
      Understand the problem before changing the solution.
    </strong>
  </p>

  <p>
    Every reproducible issue is an opportunity<br>
    to improve the implementation and share knowledge.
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
