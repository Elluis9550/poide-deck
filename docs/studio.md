# POIDE Deck Studio

![POIDE Deck](../assets/branding/banner.jpg)

POIDE Deck Studio is the graphical desktop application for
configuring, managing and operating the POIDE Deck device.

It reuses the existing POIDE Deck Core components while providing
an independent graphical interface, background serial communication
and background action execution.

## Component Versions

| Component | Version |
| :--- | :--- |
| POIDE Deck Studio | v0.1.0 |
| POIDE Deck Core | v0.1.0 |
| Firmware | v0.4 |
| Python | 3.11.9 |
| PySide6 | 6.12.1 |
| Qt | 6.12.1 |
| Configuration schema | 1 |

Windows 11 is the formally validated desktop platform.

## Installation

Clone the project repository and execute the following commands
from its root directory:

```powershell
py -3.11 -m venv studio/.venv

& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt

& .\studio\.venv\Scripts\python.exe studio/main.py
```

Studio integrates Core directly from the repository.

Running the independent Core CLI alongside Studio is not required.
Only one application should access the device serial port at a time.

Standalone packaging and installation remain planned for Phase 05.

## Graphical Interface

### Toolbar

| Operation | Purpose |
| :--- | :--- |
| New | Create an empty profile |
| Open | Open an existing JSON profile |
| Save | Save the current profile |
| Save As | Save the profile to a selected destination |
| Duplicate | Create an independent copy of the active profile |

The toolbar displays the active profile name and connection status.

An asterisk indicates that the profile contains unsaved changes.

### Navigation Panel

The navigation panel provides:

- Access to all 15 editing pages.
- Physical device page indication.
- Four binary LED indicators.
- Compatible serial port selection and refresh.
- Device connection and disconnection controls.
- Firmware version and readiness information.

### Deck Workspace

The workspace represents six configurable action switches per page.

The complete configuration contains 90 action slots:

- 15 pages.
- 6 action switches per page.
- Action identifiers from 1 to 90.

The graphical editing page is independent of the physical device page.

Selecting a graphical action tile opens its configuration in the
Action Inspector. It does not execute the assigned action.

### Action Inspector

The inspector provides visual configuration of supported action types
and their parameters.

Available operations include:

- Apply Action.
- Reset Draft.
- Clear Action.

Unapplied inspector changes are not part of the active profile.
Changing the selected action discards the pending inspector draft.

### Event Log

The Event Log displays timestamped device and execution information.

Recorded information includes:

- Serial connection and disconnection events.
- Firmware startup messages.
- Navigation events.
- Physical action events.
- Execution results.
- Communication errors.

The event history is limited to 500 entries and remains available
when the panel is collapsed or the device is disconnected.

## Supported Actions

Studio supports the five action types implemented by Core.

| Action type | Description | Parameters |
| :--- | :--- | :--- |
| `debug.log` | Write a diagnostic message | `message` |
| `keyboard.press` | Press an individual key | `key` |
| `keyboard.hotkey` | Execute a keyboard shortcut | `keys` |
| `application.launch` | Launch an application | `path`, `args` |
| `browser.open` | Open a website | `url` |

Application assignments support executable selection and native
application icons.

The original executable path is preserved in the configuration.
The executable extension is omitted from the displayed action name.

Core remains responsible for validating action parameters.

See the [Core configuration reference](configuration.md)
for the persistent JSON format.

## Profile Management

Studio uses the existing Core JSON configuration schema.

Example:

```json
{
    "schema_version": 1,
    "name": "My Workspace",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "POIDE Deck is alive!"
            }
        }
    ]
}
```

Profiles support empty, partial and complete configurations.

Visual presentation metadata, including native application icon
sources, is derived by Studio and is not stored in action parameters.

Applied assignment changes take effect without restarting Studio.

The original profile is preserved when a replacement operation fails.

Studio protects unsaved changes when replacing a profile or closing
the application. Existing destination files are protected against
unauthorized overwriting.

## Device Connection

1. Connect the POIDE Deck device through USB.
2. Close any other application using the same serial port.
3. Refresh the available port list.
4. Select the compatible device port.
5. Click Connect.
6. Wait for the firmware to reach the Ready state.

The device communicates at 115200 baud using the existing
POIDE Deck serial protocol.

Studio displays the firmware version, physical page and binary
LED state received from the device.

See the [serial protocol specification](serial-protocol.md).

## Runtime Action Execution

Studio automatically enables action execution when the device
is connected and the firmware reaches Ready.

No separate manual activation is required.

Physical action switches execute their corresponding assignments
from the active profile.

The NEXT and PREV navigation switches do not execute programmable
actions.

An unassigned action produces an UNASSIGNED execution result.

Editing the active profile updates subsequent action executions.
Changing the visual editing page does not alter physical navigation.

Firmware restart and device disconnection prevent new executions
until the connection and readiness conditions are restored.

## Software Architecture

```mermaid
flowchart TD
    A[QML Interface] <--> B[Studio Controller]
    B <--> C[Profile Services]
    B <--> D[Serial Service]
    B --> E[Runtime Service]
    D <--> F[ESP32 Device]
    E --> G[Core Action Engine]
    G --> H[Operating System]
```

Studio separates interface management, persistent configuration,
serial communication and runtime execution.

### Serial Communication

Serial communication runs in a background QThread.

Studio reuses the Core SerialManager and EventParser for compatible
device discovery, communication and structured event validation.

### Action Execution

Action execution runs independently of the graphical interface.

The runtime maintains:

- An independent Core action engine.
- FIFO execution ordering.
- A maximum of 16 pending actions.
- Isolated binding snapshots.
- Structured execution results.
- Pending action cancellation.
- Controlled worker shutdown.

Relevant profile changes and device disconnection cancel pending
actions. An already running action cannot be forcibly interrupted
by pending queue cancellation.

## Error Handling and Responsible Use

Studio provides validation and error feedback for invalid assignments,
profile operations, connection failures and execution failures.

Only use profiles and devices that you trust.

Valid configurations can launch applications, open websites and
send keyboard input to the host operating system.

Keyboard actions operate on the currently focused application.

Configuration validation does not constitute device authentication
or a security sandbox.

## Troubleshooting

| Symptom | Recommended action |
| :--- | :--- |
| No compatible ports | Check USB connection and drivers, then refresh |
| Connection failed | Close other applications using the serial port |
| Device not ready | Inspect firmware startup events |
| Actions do not execute | Verify readiness and physical action assignment |
| Application icon unavailable | Check the executable path |
| Profile cannot be opened | Validate the JSON document and its parameters |
| Profile cannot be saved | Check destination path and permissions |
| Unexpected disconnection | Reconnect USB, refresh ports and click Connect |

Unexpected device disconnection does not remove the active profile
or its action assignments.

## Testing and Validation

Install the development requirements and execute the Studio suite
from the repository root:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements-dev.txt

& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests -q
```

Latest recorded component regression results:

| Component | Passed tests |
| :--- | ---: |
| POIDE Deck Core | 680 |
| POIDE Deck Studio | 338 |
| Total | 1018 |

The Studio regression was recorded on December 9, 2026.

Physical acceptance covered all five built-in action types,
profile management, navigation, device synchronization,
disconnection recovery and automatic runtime activation.

Final Phase 04 functional acceptance was completed successfully on December 9, 2026.

- Core automated tests: 680/680 passed.
- Studio automated tests: 338/338 passed.
- Combined automated tests: 1018/1018 passed.
- Final physical acceptance: 21/21 checks passed.
- Dependency verification and Python compilation passed.

See [Testing and Quality Assurance](testing.md).

## Known Limitations

- Windows 11 is the only formally validated desktop platform.
- Standalone application distribution remains pending.
- Serial port reconnection requires user intervention.
- Externally modified JSON profiles are not automatically reloaded.
- Running actions cannot be forcibly interrupted by queue cancellation.
- Serial device and configuration authentication are not implemented.
- Desktop actions are not sandboxed.
- Formal performance and code coverage measurements remain pending.

## Related Documentation

- [Studio Architecture](studio-architecture.md).
- [Studio Graphical Interface](studio-interface.md).
- [Studio Profile Management](studio-profiles.md).
- [Studio Device Integration](studio-device.md).
- [Studio Runtime Execution](studio-runtime.md).
- [Studio Application README](../studio/README.md).

- [Project README](../README.md)
- [POIDE Deck Core](../core/README.md)
- [Getting Started](getting-started.md)
- [Persistent Configuration](configuration.md)
- [Serial Protocol](serial-protocol.md)
- [Testing and Quality Assurance](testing.md)
- [Troubleshooting](troubleshooting.md)

---

**POIDE - Building technology. Sharing knowledge.**
