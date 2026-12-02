
# POIDE Deck — Action Engine & Built-in Actions

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Built--in_Actions-5-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Action_Slots-90-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-680_Passed-2E7D32?style=for-the-badge">

  <p><strong>Action catalog, execution contracts and extensibility reference</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="core-architecture.md">Core Architecture</a> |
    <a href="configuration.md">Configuration</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/deck-user.png"
     width="180" alt="POIDE mascot using the Deck">

POIDE Deck Core transforms physical input events
into configurable desktop automation actions.

The action execution architecture separates the
physical action identifier from the software behavior
associated with that identifier.

The ESP32 firmware detects button presses and
transmits action events over USB serial.

The desktop engine determines which registered
implementation should execute and which parameters
should be supplied.

Core v0.1.0 provides five built-in action types
that can be assigned across 90 physical action slots.

Users can modify these assignments through persistent
JSON configurations without changing the firmware
or the application source code.

<br clear="all">

| Property | Value |
| :--- | :--- |
| Core version | 0.1.0 |
| Reference firmware | v0.4 |
| Built-in action types | 5 |
| Maximum action bindings | 90 |
| Action switches per page | 6 |
| Navigation pages | 15 |
| Execution model | Synchronous |
| Configuration format | JSON, schema version 1 |
| Validated platform | Windows 11 |
| Extension mechanism | BaseAction and explicit registration |

---

## 2. Terminology

Understanding the following concepts is important
when configuring or extending the action engine.

| Concept | Description |
| :--- | :--- |
| Action event | Structured representation of a physical switch press |
| Action identifier | Integer identifying a physical action slot |
| Action type | String identifying a registered software behavior |
| Action implementation | Concrete Python class implementing BaseAction |
| Action binding | Association between an identifier, action type and parameters |
| Action registry | Collection of available action implementations |
| Action result | Structured outcome of an execution attempt |
| Configuration profile | Persistent collection of action bindings |

An action identifier is not an executable command.

For example, the firmware message:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

Identifies the first action switch on page 1.

It does not indicate whether the user wants to copy
text, launch an application or open a website.

The configured binding determines that behavior.

---

## 3. Built-in Action Catalog

The standard PoideCore instance registers the
following implementations during initialization.

| Action type | Implementation | Required parameters | Optional parameters |
| :--- | :--- | :--- | :--- |
| `debug.log` | DebugAction | message | None |
| `keyboard.press` | KeyPressAction | key | None |
| `keyboard.hotkey` | HotkeyAction | keys | None |
| `application.launch` | ApplicationLaunchAction | path | args |
| `browser.open` | BrowserLaunchAction | url | None |

### Source files

| File | Responsibility |
| :--- | :--- |
| `actions/base.py` | Abstract action contract |
| `actions/debug.py` | Diagnostic logging |
| `actions/keyboard.py` | Keyboard automation |
| `actions/launcher.py` | Application and browser launching |
| `action_engine.py` | Registration, bindings and execution |
| `action_models.py` | Binding and result models |

All paths are relative to:

```text
core/poide_core/
```

Action registration does not automatically create
physical action assignments.

A newly instantiated PoideCore contains five
registered action types but no active bindings.

---

## 4. Action Execution Architecture

```mermaid
flowchart TD
    HW[Physical Switch] --> FW[ESP32 Firmware]
    FW --> SM[SerialManager]
    SM --> EP[EventParser]
    EP --> PC[PoideCore]

    PC -->|Valid ActionEvent| AE[ActionEngine]

    CFG[JSON Configuration] --> CM[ConfigManager]
    CM --> AE

    AE --> REG[Action Registry]
    AE --> BIND[Action Bindings]
    AE --> VALIDATE[Parameter Validation]

    VALIDATE --> ACTION[Concrete Action]

    ACTION --> DBG[Diagnostic Logging]
    ACTION --> KEY[Keyboard Automation]
    ACTION --> APP[Application Launch]
    ACTION --> WEB[Browser Launch]

    ACTION --> RESULT[ActionResult]
    RESULT --> PC
```

The execution engine receives structured events
rather than raw serial commands.

Action implementations do not need to understand
the serial protocol or the physical button layout.

They receive validated parameter mappings and
perform their corresponding behaviors.

---

## 5. Action Identifiers and Assignments

Firmware v0.4 provides 15 navigation pages with
six action switches per page.

The identifier is calculated using:

```text
Action ID = (Page - 1) * 6 + Switch
```

| Page | SW1 | SW2 | SW3 | SW4 | SW5 | SW6 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | 3 | 4 | 5 | 6 |
| 2 | 7 | 8 | 9 | 10 | 11 | 12 |
| 3 | 13 | 14 | 15 | 16 | 17 | 18 |
| 4 | 19 | 20 | 21 | 22 | 23 | 24 |
| 5 | 25 | 26 | 27 | 28 | 29 | 30 |
| 6 | 31 | 32 | 33 | 34 | 35 | 36 |
| 7 | 37 | 38 | 39 | 40 | 41 | 42 |
| 8 | 43 | 44 | 45 | 46 | 47 | 48 |
| 9 | 49 | 50 | 51 | 52 | 53 | 54 |
| 10 | 55 | 56 | 57 | 58 | 59 | 60 |
| 11 | 61 | 62 | 63 | 64 | 65 | 66 |
| 12 | 67 | 68 | 69 | 70 | 71 | 72 |
| 13 | 73 | 74 | 75 | 76 | 77 | 78 |
| 14 | 79 | 80 | 81 | 82 | 83 | 84 |
| 15 | 85 | 86 | 87 | 88 | 89 | 90 |

Each identifier supports one active binding.

Multiple identifiers may reference the same
action type with different parameters.

SW7 and SW8 are reserved for page navigation
and are not configurable action slots.

An identifier without a binding produces an
UNASSIGNED result.

This is a normal runtime condition.

---

## 6. Action Binding Format

An individual JSON action binding contains
exactly three fields:

```json
{
    "action_id": 1,
    "action_type": "debug.log",
    "parameters": {
        "message": "Hello POIDE!"
    }
}
```

| Field | Responsibility |
| :--- | :--- |
| `action_id` | Identify the physical action slot |
| `action_type` | Select a registered implementation |
| `parameters` | Define the action-specific behavior |

A binding must be included inside the `bindings`
array of a complete configuration document.

For example:

```json
{
    "schema_version": 1,
    "name": "My First Action",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "Hello POIDE!"
            }
        }
    ]
}
```

Action type identifiers are case-sensitive.

Unknown action-specific parameter fields are
rejected by the built-in implementations.

For complete schema and persistence rules, see
the [Configuration Documentation](configuration.md).

---

## 7. Diagnostic Logging — debug.log

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE software debugger">

The diagnostic logging action was the first
concrete implementation introduced during
milestone 03.04.

Its primary purpose is to verify the action
execution pipeline without launching applications
or sending keyboard input.

<br clear="all">

### 7.1. Implementation

| Property | Value |
| :--- | :--- |
| Action type | `debug.log` |
| Class | `DebugAction` |
| Module | `poide_core.actions.debug` |
| Dependency | Python logging module |
| External behavior | Diagnostic log output |

Source:

[`core/poide_core/actions/debug.py`](../core/poide_core/actions/debug.py)

### 7.2. Parameters

| Parameter | Type | Required |
| :--- | :--- | :---: |
| `message` | String | Yes |

The parameters object must contain exactly
the `message` field.

### 7.3. Validation rules

The message must:

- Be a string.
- Not be empty.
- Not consist exclusively of whitespace.

Additional parameters are rejected.

The action validates its parameters again
before executing its behavior.

### 7.4. JSON example

```json
{
    "action_id": 90,
    "action_type": "debug.log",
    "parameters": {
        "message": "POIDE Deck is alive!"
    }
}
```

### 7.5. Expected execution output

```text
[INFO] [DEBUG ACTION] POIDE Deck is alive!
[INFO] [EXECUTION] ID: 90 | SUCCESS | debug.log
```

The execution result is generated by ActionEngine.

The diagnostic message is generated by DebugAction.

### 7.6. Valid and invalid parameters

| Parameters | Result |
| :--- | :--- |
| `{"message": "Hello"}` | Accepted |
| `{"message": "Hola, POIDE"}` | Accepted |
| `{"message": ""}` | Rejected |
| `{"message": "   "}` | Rejected |
| `{"message": 123}` | Rejected |
| `{"message": null}` | Rejected |
| `{}` | Rejected |
| `{"message": "Hello", "level": "debug"}` | Rejected |

The action type name does not mean that messages
are emitted at the DEBUG logging level.

The current implementation writes its diagnostic
messages using INFO logging.

### 7.7. Direct Python usage

```python
import logging

from poide_core.actions.debug import DebugAction

logging.basicConfig(level=logging.INFO)

action = DebugAction()

action.validate({
    "message": "Validation example"
})

action.execute({
    "message": "Direct diagnostic action"
})
```

Direct execution does not require an ESP32 or
an ActionEngine instance.

However, it does not produce an ActionResult
automatically.

### 7.8. Use cases

- Verify physical switch mappings.
- Diagnose communication problems.
- Confirm configuration changes.
- Test navigation between action pages.
- Validate action engine integration.
- Develop additional action implementations.

Avoid including passwords, tokens or other
sensitive information in diagnostic messages.

---

## 8. Keyboard Automation

Keyboard automation was introduced during
milestone 03.05.

The implementation uses PyAutoGUI to interact
with the host operating system.

Two independent action types are available:

- `keyboard.press`
- `keyboard.hotkey`

Source:

[`core/poide_core/actions/keyboard.py`](../core/poide_core/actions/keyboard.py)

### 8.1. Reference environment

| Property | Recorded value |
| :--- | :--- |
| Operating system | Windows 11 |
| Python | 3.11.9 |
| PyAutoGUI | 0.9.54 |
| PyAutoGUI FAILSAFE | True |
| PyAutoGUI PAUSE | 0.1 seconds |
| KEYBOARD_KEYS entries | 194 |

These values describe the validated development
environment.

Dependency versions are not currently pinned.

Other installed versions may expose different
keyboard behavior or supported identifiers.

### 8.2. Supported key identifiers

The module defines a collection named:

```python
SUPPORTED_KEYS
```

It is constructed as a frozenset from the key
identifiers provided by PyAutoGUI.

The collection contains the identifiers
recognized by the validation layer.

Membership in this collection does not guarantee
that a key produces the intended effect on every
operating system or application.

### 8.3. Key normalization

The helper function:

```python
normalize_key(key)
```

Performs the following operations:

1. Verify that the value is a string.
2. Remove surrounding whitespace.
3. Convert the identifier to lowercase.
4. Reject empty identifiers.
5. Verify membership in SUPPORTED_KEYS.
6. Return the normalized identifier.

Examples:

| Input | Normalized value |
| :--- | :--- |
| `"CTRL"` | `"ctrl"` |
| `" Enter "` | `"enter"` |
| `"F5"` | `"f5"` |
| `"VolumeUp"` | `"volumeup"` |

Incorrect input types produce TypeError.

Empty or unsupported identifiers produce ValueError.

Normalization does not modify the original
configuration parameter object.

### 8.4. Inspect available identifiers

From the `core/` directory, with the Python
environment configured:

```powershell
python -c "from poide_core.actions.keyboard import SUPPORTED_KEYS; print(sorted(SUPPORTED_KEYS))"
```

To inspect the number of unique supported identifiers:

```powershell
python -c "from poide_core.actions.keyboard import SUPPORTED_KEYS; print(len(SUPPORTED_KEYS))"
```

The number of unique identifiers should not be
confused with the recorded number of entries
in PyAutoGUI's original KEYBOARD_KEYS collection.

### 8.5. Selected keyboard identifiers

| Category | Examples |
| :--- | :--- |
| Modifier keys | `ctrl`, `alt`, `shift`, `win` |
| General keys | `enter`, `esc`, `tab`, `space` |
| Navigation keys | `left`, `right`, `up`, `down` |
| Function keys | `f1`, `f5`, `f12` |
| Volume controls | `volumeup`, `volumedown`, `volumemute` |
| Media controls | `playpause` |

This table is illustrative rather than an
exhaustive catalog of physically validated keys.

Inspect SUPPORTED_KEYS in the installed
environment for the actual validator's collection.

---

## 9. Individual Key Press — keyboard.press

### 9.1. Implementation

| Property | Value |
| :--- | :--- |
| Action type | `keyboard.press` |
| Class | `KeyPressAction` |
| Module | `poide_core.actions.keyboard` |
| Dependency | PyAutoGUI |
| Execution API | `pyautogui.press()` |

### 9.2. Parameters

| Parameter | Type | Required |
| :--- | :--- | :---: |
| `key` | String | Yes |

The parameters object must contain exactly
the `key` field.

### 9.3. Validation rules

The key must:

- Be a string.
- Contain a non-empty identifier.
- Normalize to a supported keyboard key.

Additional parameters are rejected.

### 9.4. Example: Enter

```json
{
    "action_id": 1,
    "action_type": "keyboard.press",
    "parameters": {
        "key": "enter"
    }
}
```

### 9.5. Example: Refresh

```json
{
    "action_id": 2,
    "action_type": "keyboard.press",
    "parameters": {
        "key": "f5"
    }
}
```

The behavior of F5 depends on the focused
application.

### 9.6. Example: Volume control

```json
{
    "action_id": 3,
    "action_type": "keyboard.press",
    "parameters": {
        "key": "volumeup"
    }
}
```

To decrease the volume:

```json
{
    "action_id": 4,
    "action_type": "keyboard.press",
    "parameters": {
        "key": "volumedown"
    }
}
```

The operating system determines the actual
volume change produced by each key press.

Core does not implement a custom volume
adjustment percentage.

### 9.7. Execution behavior

The implementation:

1. Validates the parameter mapping.
2. Normalizes the key identifier.
3. Calls the PyAutoGUI press operation.

The principal operation is equivalent to:

```python
pyautogui.press(normalized_key)
```

The action generates a single key press.

It does not hold the key for the duration of
the physical POIDE Deck button press.

### 9.8. Invalid parameters

| Parameters | Reason |
| :--- | :--- |
| `{"key": ""}` | Empty key |
| `{"key": 5}` | Incorrect type |
| `{"key": "not_a_real_key"}` | Unsupported identifier |
| `{"key": ["enter"]}` | Incorrect type |
| `{"keys": ["enter"]}` | Incorrect parameter field |
| `{"key": "ctrl+c"}` | A combination is not a single key identifier |
| `{"key": "enter", "presses": 3}` | Unsupported additional parameter |

Repeated presses and configurable intervals
are not exposed by this action.

---

## 10. Keyboard Combination — keyboard.hotkey

<img align="right" src="../assets/mascot/developer.png"
     width="160" alt="POIDE software developer">

Keyboard combinations allow a physical action
identifier to trigger multiple keyboard keys
through a single action implementation.

They are intended for shortcuts such as copying,
pasting, saving and navigating applications.

<br clear="all">

### 10.1. Implementation

| Property | Value |
| :--- | :--- |
| Action type | `keyboard.hotkey` |
| Class | `HotkeyAction` |
| Module | `poide_core.actions.keyboard` |
| Dependency | PyAutoGUI |
| Execution API | `pyautogui.hotkey()` |

### 10.2. Parameters

| Parameter | Type | Required |
| :--- | :--- | :---: |
| `keys` | Array of strings in JSON | Yes |

Direct Python usage also supports tuples.

Persistent JSON configurations must use arrays.

### 10.3. Hotkey normalization

The helper function:

```python
normalize_hotkey(keys)
```

Validates the collection and returns a tuple
of normalized key identifiers.

The following rules apply:

- The input must be a list or tuple.
- At least two keys must be provided.
- Every key must pass individual normalization.
- Duplicate normalized identifiers are rejected.
- The original collection is not modified.

Example:

```python
from poide_core.actions.keyboard import normalize_hotkey

keys = normalize_hotkey([
    "CTRL",
    " SHIFT ",
    "ESC"
])

print(keys)
```

Expected output:

```text
('ctrl', 'shift', 'esc')
```

### 10.4. Example: Copy

```json
{
    "action_id": 1,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "c"]
    }
}
```

### 10.5. Example: Paste

```json
{
    "action_id": 2,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "v"]
    }
}
```

### 10.6. Example: Three-key combination

```json
{
    "action_id": 3,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "shift", "esc"]
    }
}
```

On a standard Windows environment, this
combination normally requests Task Manager.

Actual behavior depends on operating system
conditions and permissions.

### 10.7. Common shortcut examples

| Intended behavior | JSON keys value |
| :--- | :--- |
| Select all | `["ctrl", "a"]` |
| Copy | `["ctrl", "c"]` |
| Paste | `["ctrl", "v"]` |
| Cut | `["ctrl", "x"]` |
| Undo | `["ctrl", "z"]` |
| Save | `["ctrl", "s"]` |
| Find | `["ctrl", "f"]` |
| Switch application | `["alt", "tab"]` |
| Show desktop | `["win", "d"]` |

These are common configuration examples.

Not every example has undergone individual
physical acceptance testing.

Application-specific shortcuts may behave
differently depending on the active window.

### 10.8. Execution behavior

The normalized combination is passed to PyAutoGUI
using argument unpacking:

```python
pyautogui.hotkey(*keys)
```

During normal execution, PyAutoGUI presses
the keys in the supplied order and releases
them in reverse order.

For example:

```text
Configured combination: ctrl + shift + esc

Normal press order:
    ctrl
    shift
    esc

Normal release order:
    esc
    shift
    ctrl
```

This represents one keyboard combination.

It does not represent a sequence of independent
macros or actions.

### 10.9. Invalid parameters

| Parameters | Reason |
| :--- | :--- |
| `{"keys": []}` | Insufficient keys |
| `{"keys": ["ctrl"]}` | Insufficient keys |
| `{"keys": "ctrl+c"}` | Incorrect collection type |
| `{"keys": ["ctrl", 5]}` | Incorrect key type |
| `{"keys": ["ctrl", "ctrl"]}` | Duplicate identifier |
| `{"keys": ["CTRL", " ctrl "]}` | Duplicate after normalization |
| `{"keys": ["ctrl", "unknown_key"]}` | Unsupported key |
| `{"keys": ["ctrl", "c"], "delay": 1}` | Unsupported additional parameter |

The duplicate check compares normalized
identifiers.

It does not resolve every possible key alias
to a unique physical keyboard key.

No separate application-defined maximum
combination length is currently enforced.

---

## 11. Keyboard Safety and Runtime Behavior

Keyboard actions interact with the operating
system's active input context.

They are not automatically restricted to a
specific application or window.

### 11.1. Application focus

A shortcut may produce different effects
depending on the currently focused application.

For example:

- Ctrl+C may copy selected text.
- Ctrl+S may save an open document.
- Enter may insert a line break or submit a form.
- F5 may refresh a browser or perform a
  different application-specific operation.

Core does not verify the target application's
focus before executing a keyboard action.

Test new shortcuts using an expendable document
or a controlled test application.

### 11.2. PyAutoGUI failsafe

The validated environment preserves:

```python
pyautogui.FAILSAFE = True
```

PyAutoGUI can raise FailSafeException when
its safety mechanism is triggered by the
mouse pointer reaching a designated corner.

Core catches the exception through ActionEngine
and returns EXECUTION_ERROR.

During physical validation, the following
behavior was confirmed:

1. Move the pointer to a failsafe corner.
2. Trigger a configured keyboard action.
3. Observe the execution error.
4. Move the pointer away from the corner.
5. Trigger the keyboard action again.
6. Observe successful execution.

Recovery occurred without restarting Core
or reconnecting the ESP32.

### 11.3. Failsafe limitations

The PyAutoGUI failsafe is not a global
emergency stop mechanism.

It does not automatically stop:

- Diagnostic logging.
- Application launchers.
- Browser launchers.
- Serial communication.
- Previously launched processes.

The current implementation also does not
guarantee release of every keyboard key if
an exceptional interruption occurs during
a multi-key combination.

Keep the failsafe mechanism enabled.

### 11.4. Keyboard latency

The validated PyAutoGUI environment reported:

```python
pyautogui.PAUSE == 0.1
```

This is a library-level pause setting.

It should not be interpreted as a measured
end-to-end POIDE Deck response time.

No formal keyboard automation latency
benchmark has been performed.

---

## 12. Application and Browser Launchers

Application and browser launching were introduced
during milestone 03.06.

Both implementations are contained in:

```text
poide_core/actions/launcher.py
```

The module provides:

| Component | Responsibility |
| :--- | :--- |
| `ALLOWED_EXECUTABLE_EXTENSIONS` | Supported executable extensions |
| `ALLOWED_URL_SCHEMES` | Supported browser URL schemes |
| `resolve_executable()` | Validate and resolve executable paths |
| `normalize_arguments()` | Validate executable arguments |
| `normalize_url()` | Validate browser addresses |
| `ApplicationLaunchAction` | Launch executable processes |
| `BrowserLaunchAction` | Request browser navigation |

The helpers separate validation logic from
concrete action execution.

Both launcher implementations use Python's
standard library.

No new external dependencies were required
during the launcher milestone.

---

## 13. Application Launch — application.launch

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="POIDE engineer">

The application launcher starts supported
Windows executable files using explicitly
configured paths and arguments.

<br clear="all">

### 13.1. Implementation

| Property | Value |
| :--- | :--- |
| Action type | `application.launch` |
| Class | `ApplicationLaunchAction` |
| Module | `poide_core.actions.launcher` |
| Executable resolution | shutil.which and filesystem validation |
| Process creation | subprocess.Popen |
| Allowed extension | `.exe` |
| Shell execution | False |

### 13.2. Parameters

| Parameter | Type | Required |
| :--- | :--- | :---: |
| `path` | String | Yes |
| `args` | Array of strings in JSON | No |

No additional parameter fields are accepted.

When args is omitted, an empty argument
collection is used.

### 13.3. Minimal configuration

```json
{
    "action_id": 1,
    "action_type": "application.launch",
    "parameters": {
        "path": "notepad.exe"
    }
}
```

### 13.4. Configuration with explicit arguments

```json
{
    "action_id": 1,
    "action_type": "application.launch",
    "parameters": {
        "path": "notepad.exe",
        "args": []
    }
}
```

These configurations describe equivalent
launcher behavior.

### 13.5. Executable resolution

The helper function:

```python
resolve_executable(path)
```

Performs the following operations:

1. Verify that the path is a string.
2. Remove surrounding whitespace.
3. Reject an empty path.
4. Reject remaining control characters below ASCII 32.
5. Verify the executable extension.
6. Determine whether the input is an absolute
   path or a bare executable name.
7. Resolve executable names using shutil.which().
8. Reject directory-relative executable paths.
9. Verify that the resolved path corresponds
   to an existing file.
10. Verify the resolved file extension.
11. Return an absolute path.

The current allowed extension collection is:

```python
ALLOWED_EXECUTABLE_EXTENSIONS = frozenset({
    ".exe"
})
```

Extension comparison is case-insensitive.

### 13.6. Supported path representations

The following examples may be accepted when
the corresponding executable exists and can
be resolved:

```text
notepad.exe
calc.exe
explorer.exe
NOTEPAD.EXE
C:\Windows\System32\notepad.exe
```

An absolute path must refer to an existing
file with the supported extension.

A bare executable name must be resolvable
through the host's executable search behavior.

### 13.7. Unsupported path representations

| Input | Reason |
| :--- | :--- |
| `notepad` | Missing .exe extension |
| `script.bat` | Unsupported extension |
| `script.cmd` | Unsupported extension |
| `script.ps1` | Unsupported extension |
| `document.txt` | Unsupported extension |
| `folder\program.exe` | Directory-relative path |
| `..\program.exe` | Directory-relative path |
| `missing-program.exe` | Executable cannot be resolved |
| Empty string | Invalid path |
| Null | Invalid type |

The extension requirement does not establish
that a file is a genuine or safe executable.

### 13.8. Verify executable resolution

PowerShell can help identify installed commands:

```powershell
Get-Command notepad.exe

Get-Command calc.exe

Get-Command explorer.exe
```

These commands are useful diagnostic tools.

The authoritative resolution behavior for
Core is provided by its own resolve_executable()
helper.

From the `core/` directory:

```powershell
python -c "from poide_core.actions.launcher import resolve_executable; print(resolve_executable('notepad.exe'))"
```

This example resolves the executable without
launching it.

### 13.9. Absolute paths in JSON

Windows paths containing backslashes must
be escaped correctly inside JSON strings.

```json
{
    "action_id": 2,
    "action_type": "application.launch",
    "parameters": {
        "path": "C:\\Windows\\System32\\notepad.exe"
    }
}
```

The example path is illustrative.

Actual executable locations may differ
between Windows installations.

Do not assume that every Windows application
is located in System32.

### 13.10. Executable arguments

The optional args field provides additional
arguments to the executable.

Example:

```json
{
    "action_id": 3,
    "action_type": "application.launch",
    "parameters": {
        "path": "notepad.exe",
        "args": [
            "C:\\Users\\Example\\Documents\\notes.txt"
        ]
    }
}
```

The document path is fictional and should be
replaced with an appropriate local path.

The launcher validates the executable itself.

It does not independently verify the existence
or meaning of every argument supplied to it.

### 13.11. Argument normalization

The helper function:

```python
normalize_arguments(args)
```

Accepts a list or tuple of strings.

It returns a tuple while preserving:

- Argument order.
- Uppercase and lowercase characters.
- Spaces within arguments.
- Other significant argument contents.

Arguments containing null characters are
rejected.

The original collection is not modified.

An empty list is valid.

### 13.12. Invalid argument examples

| Value of args | Reason |
| :--- | :--- |
| `"example.txt"` | String instead of collection |
| `null` | Invalid collection type |
| `[123]` | Non-string argument |
| `[true]` | Non-string argument |
| `[null]` | Non-string argument |
| `{"file": "notes.txt"}` | Invalid collection type |

A tuple is supported for direct Python usage.

Persistent JSON profiles must use arrays.

### 13.13. Process creation

The principal launch operation is:

```python
subprocess.Popen(
    [executable, *arguments],
    shell=False
)
```

The executable and its arguments are passed
as individual elements.

Core does not manually concatenate them into
a shell command string.

Popen was selected instead of subprocess.run()
so Core does not wait for the launched
application to terminate.

The action engine remains synchronous,
but successfully launched applications
can continue running independently.

### 13.14. Process lifecycle limitations

Core does not currently:

- Retain the returned Popen object.
- Maintain a registry of launched processes.
- Monitor the launched application's exit code.
- Wait for application initialization.
- Verify that an application window appears.
- Automatically focus the launched application.
- Terminate launched applications during Core shutdown.

Repeated physical presses may start multiple
processes or trigger application-specific
instance reuse behavior.

Core does not enforce single-instance launching.

### 13.15. Validation and execution failures

Executable availability is checked when a
binding is configured.

It is also checked before execution.

If an executable becomes unavailable after
its binding was configured, the action may
return INVALID_PARAMETERS during pre-execution
validation.

If process creation fails after validation,
the engine returns EXECUTION_ERROR.

A successfully created process does not
guarantee successful application startup
or completion.

### 13.16. Launcher security

Using shell=False avoids implicit shell
interpretation by the subprocess launcher.

It is not an execution sandbox.

A configuration may explicitly reference
powerful executables, including command
interpreters.

Executable validation does not inspect:

- Binary contents.
- Digital signatures.
- Publisher identity.
- Malware reputation.
- Application behavior.
- The safety of supplied arguments.

Name-based resolution depends on the host's
search environment and may include the
current working directory.

Use trusted absolute executable paths
where appropriate.

---

## 14. Browser Launch — browser.open

BrowserLaunchAction requests that the host
browser open a configured HTTP or HTTPS
address.

### 14.1. Implementation

| Property | Value |
| :--- | :--- |
| Action type | `browser.open` |
| Class | `BrowserLaunchAction` |
| Module | `poide_core.actions.launcher` |
| URL parsing | urllib.parse.urlsplit |
| Browser integration | webbrowser.open |
| Allowed schemes | HTTP and HTTPS |

### 14.2. Parameters

| Parameter | Type | Required |
| :--- | :--- | :---: |
| `url` | String | Yes |

The parameters object must contain exactly
the url field.

### 14.3. JSON example

```json
{
    "action_id": 4,
    "action_type": "browser.open",
    "parameters": {
        "url": "https://github.com/Elluis9550/poide-deck"
    }
}
```

### 14.4. URL normalization

The helper function:

```python
normalize_url(url)
```

Performs structural validation using
urllib.parse.urlsplit().

The validation procedure includes:

- String type verification.
- Removal of surrounding whitespace.
- Rejection of empty URLs.
- Rejection of internal whitespace.
- Rejection of control characters.
- Rejection of backslashes.
- Scheme validation.
- Hostname presence validation.
- Rejection of embedded credentials.
- Port format and range validation.

The allowed schemes are:

```python
ALLOWED_URL_SCHEMES = frozenset({
    "http",
    "https"
})
```

### 14.5. Supported URL structures

The validator supports structurally compatible
HTTP and HTTPS addresses containing:

- Public domain names.
- Localhost.
- IPv4 addresses.
- Bracketed IPv6 addresses.
- Explicit ports.
- URL paths.
- Query parameters.
- Fragments.
- Percent-encoded characters.

Examples:

```text
https://github.com
https://example.com/documentation
https://example.com/search?q=poide
https://example.com/docs#configuration
http://localhost:3000
http://127.0.0.1:8080
http://[::1]:8080
```

These examples illustrate accepted address
structures.

They do not establish that the corresponding
websites or local services are available.

### 14.6. Invalid URL examples

| Input | Reason |
| :--- | :--- |
| `github.com` | Missing supported scheme |
| `https://` | Missing hostname |
| `ftp://example.com` | Unsupported scheme |
| `file:///example.txt` | Unsupported scheme |
| `mailto:user@example.com` | Unsupported scheme |
| `javascript:example` | Unsupported scheme |
| `https://user:password@example.com` | Embedded credentials |
| `https://example.com:99999` | Invalid port range |
| `https://example.com:abc` | Invalid port format |
| `https://example.com/my page` | Internal whitespace |

### 14.7. Browser execution

The principal browser operation is:

```python
opened = webbrowser.open(
    url,
    new=2,
    autoraise=True
)
```

| Argument | Requested behavior |
| :--- | :--- |
| `new=2` | Open the URL in a new browser tab if possible |
| `autoraise=True` | Raise the browser window if possible |

These parameters express requested behavior.

The operating system and browser determine
the actual result.

### 14.8. Negative browser result

If webbrowser.open() returns False,
the implementation raises:

```python
RuntimeError(
    "Unable to open URL in the default browser"
)
```

ActionEngine converts this execution failure
into an EXECUTION_ERROR result.

This avoids treating an explicitly reported
browser-opening failure as successful.

### 14.9. Validation limitations

URL validation does not perform:

- DNS resolution.
- HTTP requests.
- Availability checks.
- Certificate inspection.
- Website reputation analysis.
- Redirect inspection.
- Malware detection.
- Content validation.

A successful browser launch does not
guarantee that the requested page loads.

HTTP and HTTPS validation is not a guarantee
that the destination is trustworthy.

---

## 15. Complete Example Profile

The following educational profile demonstrates
all five built-in action types.

It is not an additional file distributed
with Core v0.1.0.

```json
{
    "schema_version": 1,
    "name": "Action Catalog Example",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "Diagnostic action executed!"
            }
        },
        {
            "action_id": 2,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "enter"
            }
        },
        {
            "action_id": 3,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "c"]
            }
        },
        {
            "action_id": 4,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "v"]
            }
        },
        {
            "action_id": 5,
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe",
                "args": []
            }
        },
        {
            "action_id": 6,
            "action_type": "browser.open",
            "parameters": {
                "url": "https://github.com/Elluis9550/poide-deck"
            }
        },
        {
            "action_id": 90,
            "action_type": "debug.log",
            "parameters": {
                "message": "Final action slot reached!"
            }
        }
    ]
}
```

Save the file locally as:

```text
core/config/action-catalog.json
```

From the `core/` directory:

```powershell
python main.py --config config/action-catalog.json
```

### Physical mapping

| Page | Switch | ID | Behavior |
| ---: | :---: | ---: | :--- |
| 1 | SW1 | 1 | Diagnostic logging |
| 1 | SW2 | 2 | Enter |
| 1 | SW3 | 3 | Copy |
| 1 | SW4 | 4 | Paste |
| 1 | SW5 | 5 | Open Notepad |
| 1 | SW6 | 6 | Open the POIDE Deck repository |
| 15 | SW6 | 90 | Diagnostic logging |

The other 83 identifiers remain unassigned.

---

## 16. Action Engine Reference

Source:

[`core/poide_core/action_engine.py`](../core/poide_core/action_engine.py)

ActionEngine maintains two independent
internal collections.

```text
ActionEngine
├── Action Registry
│   ├── application.launch
│   ├── browser.open
│   ├── debug.log
│   ├── keyboard.hotkey
│   └── keyboard.press
│
└── Action Bindings
    ├── Action ID 1
    ├── Action ID 2
    ├── ...
    └── Action ID 90
```

The registry illustration represents the
standard PoideCore catalog.

The binding illustration represents possible
identifiers, not automatically assigned actions.

A standalone ActionEngine starts with an empty
registry and an empty binding collection.

PoideCore populates the standard registry
during its initialization.

### 16.1. Public interface

| Method | Responsibility |
| :--- | :--- |
| `register_action(action)` | Register an action implementation |
| `get_action(action_type)` | Retrieve a registered implementation |
| `list_actions()` | List registered action identifiers |
| `bind_action(binding)` | Create or replace a binding |
| `get_binding(action_id)` | Retrieve an individual binding |
| `list_bindings()` | Retrieve all active bindings |
| `unbind_action(action_id)` | Remove a binding |
| `replace_bindings(bindings)` | Validate and replace the complete binding collection |
| `execute(event)` | Validate and execute an action event |

### 16.2. Registration rules

A registered implementation must:

- Be an instance of BaseAction.
- Provide a non-empty string identifier.
- Not contain surrounding whitespace
  in its action type identifier.
- Not duplicate an existing registered identifier.

Action identifiers are case-sensitive.

The namespace-style naming convention, such as
`keyboard.press`, is recommended.

The engine does not formally enforce a
particular namespace structure.

### 16.3. Registry queries

get_action() returns the registered implementation
or None when the requested type is not registered.

list_actions() returns a tuple of registered
action types sorted by identifier.

Registered implementations are reusable.

Multiple bindings may refer to the same
registered instance.

### 16.4. Binding validation

Before storing a binding, the engine verifies:

- ActionBinding model compatibility.
- Integer action identifier.
- Identifier range from 1 to 90.
- Action type validity.
- Existence of a registered implementation.
- Parameter mapping compatibility.
- Concrete action parameter validity.

A defensive copy of the parameters is created
before storing the binding.

### 16.5. Individual replacement

bind_action() replaces an existing binding
when a new valid binding uses the same ID.

An invalid replacement does not remove
the previously valid binding.

### 16.6. Complete replacement

replace_bindings() was introduced during
milestone 03.07.

It validates and prepares a complete temporary
binding collection before replacing the active
collection.

Duplicate action identifiers are rejected.

If preparation fails, the previous active
binding collection remains unchanged.

This operation replaces all assignments.

It does not merge profiles.

### 16.7. Binding retrieval

get_binding() returns a defensive copy
of the requested binding or None.

list_bindings() returns a tuple containing
defensive copies of active bindings ordered
by action identifier.

### 16.8. Binding removal

unbind_action() removes the assignment
associated with a valid action identifier.

It returns True when a binding was removed.

It returns False when the identifier had
no existing binding.

Removing an assignment does not remove
the registered action implementation.

---

## 17. Execution Validation

ActionEngine performs defensive event validation
before resolving the configured action.

A valid event must:

- Be an ActionEvent instance.
- Contain integer action_id, page and switch fields.
- Use an action identifier between 1 and 90.
- Use a page between 1 and 15.
- Use a switch between 1 and 6.
- Satisfy the expected identifier formula.

```text
action_id = (page - 1) * 6 + switch
```

Boolean values are not accepted as integer
event fields.

For example:

```python
ActionEvent(
    action_id=90,
    page=1,
    switch=1,
)
```

Is invalid because the action identifier
does not correspond to the supplied page
and switch.

The engine rejects this event even when it
was constructed directly in Python rather
than received through EventParser.

---

## 18. Execution Flow and Error Handling

```mermaid
flowchart TD
    A[Action Event] --> B{Event Valid?}

    B -->|No| C[INVALID_EVENT]
    B -->|Yes| D{Binding Exists?}

    D -->|No| E[UNASSIGNED]
    D -->|Yes| F{Implementation Registered?}

    F -->|No| G[UNKNOWN_ACTION]
    F -->|Yes| H[Validate Parameters]

    H -->|ValueError or TypeError| I[INVALID_PARAMETERS]
    H -->|Other Exception| J[EXECUTION_ERROR]
    H -->|Valid| K[Execute Implementation]

    K -->|Exception| J
    K -->|Normal Return| L[SUCCESS]

    C --> M[ActionResult]
    E --> M
    G --> M
    I --> M
    J --> M
    L --> M
```

The engine validates the parameters before
calling the concrete execution method.

The built-in implementations also perform
their own defensive validation.

An expected ValueError or TypeError during
the engine's validation stage produces
INVALID_PARAMETERS.

An exception raised during concrete execution
produces EXECUTION_ERROR.

Other ordinary exceptions during validation
also produce EXECUTION_ERROR.

KeyboardInterrupt is not converted into a
normal action execution failure.

It can propagate to the application-level
shutdown handling.

---

## 19. Action Data Models

Source:

[`core/poide_core/action_models.py`](../core/poide_core/action_models.py)

### 19.1. ActionBinding

```python
@dataclass(frozen=True)
class ActionBinding:
    action_id: int
    action_type: str
    parameters: Mapping[str, Any] = field(
        default_factory=dict
    )
```

ActionBinding associates one physical identifier
with an action type and parameter mapping.

The frozen dataclass prevents ordinary field
reassignment.

It does not provide deep immutability of
nested parameter objects.

Constructing a binding does not automatically
validate its contents.

Validation occurs when the binding is prepared
by the execution or configuration subsystem.

### 19.2. ActionStatus

The execution engine defines six statuses.

| Enum member | String value | Meaning |
| :--- | :--- | :--- |
| `SUCCESS` | `success` | Action returned without exception |
| `UNASSIGNED` | `unassigned` | No binding exists for the identifier |
| `UNKNOWN_ACTION` | `unknown_action` | Required implementation is not registered |
| `INVALID_PARAMETERS` | `invalid_parameters` | Parameters failed expected validation |
| `EXECUTION_ERROR` | `execution_error` | Unexpected validation or execution failure |
| `INVALID_EVENT` | `invalid_event` | Supplied event is invalid |

The UNKNOWN_ACTION result represents a
defensive execution outcome.

Under normal registration and binding validation,
an unknown action type is rejected before it
becomes an active binding.

### 19.3. ActionResult

```python
@dataclass(frozen=True)
class ActionResult:
    action_id: int | None
    status: ActionStatus
    message: str
    action_type: str | None = None

    @property
    def success(self) -> bool:
        return self.status == ActionStatus.SUCCESS
```

The action_id field may be None when the
supplied event is invalid.

The action_type field may be None when no
concrete implementation was resolved.

The success property is True only when
the status equals SUCCESS.

### 19.4. Result interpretation

SUCCESS indicates that the concrete action
implementation returned without raising
an exception.

It does not independently verify every
external operating system effect.

For example, Core cannot guarantee that
a focused application accepted a shortcut
or that a browser successfully loaded
its requested destination.

---

## 20. Execution Logging

PoideCore logs the execution results produced
by ActionEngine.

### Logging levels

| Status | Logging level |
| :--- | :--- |
| SUCCESS | INFO |
| UNASSIGNED | INFO |
| UNKNOWN_ACTION | WARNING |
| INVALID_PARAMETERS | WARNING |
| EXECUTION_ERROR | WARNING |
| INVALID_EVENT | WARNING |

### Successful diagnostic action

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

### Successful keyboard action

```text
[INFO] [EXECUTION] ID: 04 | SUCCESS | keyboard.press
```

### Unassigned action

```text
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

### Execution failure

```text
[WARNING] [EXECUTION] ID: 04 | EXECUTION_ERROR | ...
```

The final message depends on the detected error.

When no valid action identifier is available,
the execution logger uses N/A instead of attempting
numeric formatting of a None value.

This behavior addresses an issue identified
during the action engine development milestone.

---

## 21. Using ActionEngine Programmatically

The following examples assume that the
working directory is `core/` and the
Python environment is configured.

### 21.1. Inspect the standard registry

```python
from poide_core.core import PoideCore

core = PoideCore()

print(core.action_engine.list_actions())
```

Expected output:

```text
('application.launch', 'browser.open', 'debug.log', 'keyboard.hotkey', 'keyboard.press')
```

The initial binding collection remains empty.

### 21.2. Create a standalone engine

```python
from poide_core.action_engine import ActionEngine
from poide_core.actions.debug import DebugAction

engine = ActionEngine()

engine.register_action(DebugAction())

assert engine.list_actions() == ("debug.log",)
```

A standalone engine does not automatically
register the standard built-in catalog.

### 21.3. Create a binding

```python
from poide_core.action_models import ActionBinding

engine.bind_action(
    ActionBinding(
        action_id=1,
        action_type="debug.log",
        parameters={
            "message": "First programmatic binding"
        },
    )
)
```

This example continues from the preceding
standalone engine setup.

### 21.4. Execute a synthetic event

```python
import logging

from poide_core.events import ActionEvent

logging.basicConfig(level=logging.INFO)

event = ActionEvent(
    action_id=1,
    page=1,
    switch=1,
)

result = engine.execute(event)

assert result.success

print(result.status)
print(result.message)
```

A physical ESP32 is not required.

The event is constructed directly in Python.

This example executes only the diagnostic
logging action.

### 21.5. Replace an individual binding

```python
engine.bind_action(
    ActionBinding(
        action_id=1,
        action_type="debug.log",
        parameters={
            "message": "Updated binding"
        },
    )
)
```

The previous binding for identifier 1
is replaced.

### 21.6. Inspect and remove a binding

```python
binding = engine.get_binding(1)

print(binding)

removed = engine.unbind_action(1)

assert removed
assert engine.get_binding(1) is None
```

### 21.7. Replace all active bindings

```python
engine.replace_bindings([
    ActionBinding(
        action_id=1,
        action_type="debug.log",
        parameters={
            "message": "Page one"
        },
    ),
    ActionBinding(
        action_id=90,
        action_type="debug.log",
        parameters={
            "message": "Final page"
        },
    ),
])

assert len(engine.list_bindings()) == 2
```

### 21.8. Clear all bindings

```python
engine.replace_bindings([])

assert engine.list_bindings() == ()
assert engine.list_actions() == ("debug.log",)
```

Clearing bindings preserves the action registry.

These operations modify the in-memory engine
state.

They do not automatically update any persistent
configuration file.

---

## 22. Persistent Action Assignments

ConfigManager integrates JSON persistence
with the action execution architecture.

The configuration subsystem performs
structural validation.

ActionEngine performs functional validation
and complete binding replacement.

### Load and apply a persistent profile

```python
from poide_core.core import PoideCore

core = PoideCore()

config = core.load_configuration(
    "config/config.example.json"
)

print(config.name)
print(config.binding_count)
```

Loading and applying a configuration does
not automatically execute its actions.

### Save active bindings

```python
from poide_core.config_models import DeckConfig
from poide_core.config_manager import ConfigManager

snapshot = DeckConfig(
    name="Action Snapshot",
    bindings=core.action_engine.list_bindings(),
)

ConfigManager.save(
    snapshot,
    "config/action-snapshot.json",
)
```

All parameters must satisfy the persistent
JSON representation rules.

The destination directory must exist.

Saving replaces an existing destination
file.

The detailed persistence contract is described
in [Persistent Configuration](configuration.md).

---

## 23. Demonstration Modes

Core provides three independent demonstration
modes for testing built-in actions.

The following commands assume the working
directory is `core/`.

### 23.1. Diagnostic demonstration

```powershell
python main.py --demo
```

| ID | Page | Switch | Behavior |
| ---: | ---: | :---: | :--- |
| 1 | 1 | SW1 | Hello from POIDE Deck! |
| 2 | 1 | SW2 | Second action executed! |
| 90 | 15 | SW6 | POIDE Deck is alive! |

### 23.2. Keyboard demonstration

```powershell
python main.py --demo-keyboard
```

| ID | Switch | Action type | Behavior |
| ---: | :---: | :--- | :--- |
| 1 | SW1 | keyboard.hotkey | Ctrl+A |
| 2 | SW2 | keyboard.hotkey | Ctrl+C |
| 3 | SW3 | keyboard.hotkey | Ctrl+V |
| 4 | SW4 | keyboard.press | Enter |
| 5 | SW5 | keyboard.press | Volume down |
| 6 | SW6 | keyboard.press | Volume up |

All six assignments are located on page 1.

### 23.3. Application and browser demonstration

```powershell
python main.py --demo-launcher
```

| ID | Switch | Type | Destination |
| ---: | :---: | :--- | :--- |
| 1 | SW1 | application.launch | notepad.exe |
| 2 | SW2 | application.launch | calc.exe |
| 3 | SW3 | application.launch | explorer.exe |
| 4 | SW4 | browser.open | GitHub |
| 5 | SW5 | browser.open | POIDE Deck repository |
| 6 | SW6 | browser.open | POIDE Instagram |

Browser destinations:

```text
https://github.com
https://github.com/Elluis9550/poide-deck
https://www.instagram.com/poide.co/
```

The demonstration requires its configured
executables to be available.

A launcher validation failure may prevent
the demonstration from starting.

### 23.4. Demonstration isolation

All demonstration modes:

- Use temporary in-memory bindings.
- Ignore the default persistent configuration.
- Do not modify configuration files.
- Leave unlisted action identifiers unassigned
  when started through the standard CLI.

The demonstration modes and the explicit
--config argument are mutually exclusive.

Stop the current session before starting
another demonstration.

---

## 24. Extending the Action Catalog

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

The execution architecture is designed to
support additional action implementations
without changing the central execution
algorithm.

New actions are introduced through the
BaseAction contract.

The firmware does not need to be modified
when the new behavior can be associated
with an existing action identifier.

<br clear="all">

### 24.1. BaseAction contract

Source:

[`core/poide_core/actions/base.py`](../core/poide_core/actions/base.py)

The abstract contract is:

```python
from abc import ABC, abstractmethod
from typing import Any, Mapping


class BaseAction(ABC):

    @property
    @abstractmethod
    def action_type(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def validate(
        self,
        parameters: Mapping[str, Any],
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    def execute(
        self,
        parameters: Mapping[str, Any],
    ) -> None:
        raise NotImplementedError
```

BaseAction cannot be instantiated directly.

Concrete implementations must provide all
required abstract members.

### 24.2. Contract responsibilities

| Member | Responsibility |
| :--- | :--- |
| `action_type` | Provide a unique action type identifier |
| `validate()` | Verify parameter compatibility |
| `execute()` | Perform the configured behavior |

Validation should not automatically execute
the configured behavior.

Some validation operations may inspect local
resources, such as executable availability.

The execution method should raise an appropriate
exception when its behavior cannot be completed.

ActionEngine generates the corresponding
structured execution result.

### 24.3. Naming convention

A namespace-style identifier is recommended:

```text
category.behavior
```

Illustrative identifiers:

```text
custom.report
audio.mute
workspace.open
```

These identifiers are examples only.

They are not registered built-in actions
in Core v0.1.0.

The engine requires a valid unique identifier,
but does not enforce this naming convention.

---

## 25. Example Custom Action

The following implementation demonstrates
how to develop an additional action using
the existing contract.

It is educational code, not an included
sixth built-in action.

The example calculates a numeric total and
writes the result to the application log.

It does not require an additional external
dependency or physical hardware.

### 25.1. Implementation

```python
import logging

from typing import Any, Mapping

from poide_core.actions.base import BaseAction


logger = logging.getLogger(__name__)


class CustomTotalAction(BaseAction):

    @property
    def action_type(self) -> str:
        return "custom.total"

    def validate(
        self,
        parameters: Mapping[str, Any],
    ) -> None:

        if set(parameters) != {"values"}:
            raise ValueError(
                "Expected exactly the values parameter"
            )

        values = parameters["values"]

        if not isinstance(values, list):
            raise TypeError(
                "Values must be a list"
            )

        if not values:
            raise ValueError(
                "Values cannot be empty"
            )

        if any(type(value) is not int for value in values):
            raise TypeError(
                "Every value must be an integer"
            )

    def execute(
        self,
        parameters: Mapping[str, Any],
    ) -> None:

        self.validate(parameters)

        total = sum(parameters["values"])

        logger.info(
            "[CUSTOM TOTAL] %d",
            total,
        )
```

### 25.2. Parameter contract

| Parameter | Type | Required |
| :--- | :--- | :---: |
| `values` | Non-empty list of integers | Yes |

Boolean values are intentionally rejected.

Additional fields are rejected.

The implementation validates the parameters
again before execution.

### 25.3. Register the implementation

Continuing in the same Python module or
interactive environment:

```python
from poide_core.action_engine import ActionEngine

engine = ActionEngine()

engine.register_action(
    CustomTotalAction()
)
```

The registry now contains the custom action.

No physical identifier has been assigned yet.

### 25.4. Create an action binding

```python
from poide_core.action_models import ActionBinding

engine.bind_action(
    ActionBinding(
        action_id=1,
        action_type="custom.total",
        parameters={
            "values": [10, 20, 30]
        },
    )
)
```

### 25.5. Execute the custom action

```python
import logging

from poide_core.events import ActionEvent

logging.basicConfig(level=logging.INFO)

result = engine.execute(
    ActionEvent(
        action_id=1,
        page=1,
        switch=1,
    )
)

assert result.success
```

Expected diagnostic message:

```text
[CUSTOM TOTAL] 60
```

### 25.6. Persistent representation

The custom action can be represented
structurally using schema version 1:

```json
{
    "schema_version": 1,
    "name": "Custom Action Profile",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "custom.total",
            "parameters": {
                "values": [10, 20, 30]
            }
        }
    ]
}
```

The document is structurally compatible
with the persistent configuration format.

However, functional application requires
CustomTotalAction to be registered with
the target engine.

The standard Core CLI does not recognize
this action unless its implementation
is explicitly integrated into the
application registration process.

### 25.7. Integrating an additional built-in action

If the custom implementation is accepted
as part of the project, the integration
process should include:

1. Create the corresponding action module.
2. Implement the BaseAction contract.
3. Define parameter validation rules.
4. Add the concrete execution behavior.
5. Import the implementation into PoideCore.
6. Register it through the existing
   action registration mechanism.
7. Add unit and integration tests.
8. Update catalog-related test expectations.
9. Verify persistent configuration compatibility.
10. Update the relevant documentation.
11. Run the complete regression suite.
12. Perform physical acceptance testing
    when applicable.

Adding a built-in action does not normally
require changing ActionEngine itself.

### 25.8. Plugin limitations

The current architecture supports explicit
registration of Python implementations.

It does not implement:

- Automatic plugin discovery.
- Dynamic plugin loading from configuration files.
- Third-party plugin installation.
- Plugin permission management.
- Plugin execution isolation.
- Plugin API version negotiation.

Extensibility should not be confused with
a complete plugin ecosystem.

---

## 26. Testing New Actions

Every additional action should be tested
independently of serial communication.

The existing architecture permits external
dependencies to be simulated.

### 26.1. Example unit tests

The following illustrative pytest tests
assume CustomTotalAction has been defined
in the same test module or imported
from its implementation module.

```python
import logging

import pytest


def test_custom_total_action_type():
    action = CustomTotalAction()

    assert action.action_type == "custom.total"


def test_custom_total_valid_parameters():
    action = CustomTotalAction()

    action.validate({
        "values": [10, 20, 30]
    })


def test_custom_total_missing_parameters():
    action = CustomTotalAction()

    with pytest.raises(ValueError):
        action.validate({})


def test_custom_total_empty_values():
    action = CustomTotalAction()

    with pytest.raises(ValueError):
        action.validate({
            "values": []
        })


def test_custom_total_invalid_value():
    action = CustomTotalAction()

    with pytest.raises(TypeError):
        action.validate({
            "values": [10, "20"]
        })


def test_custom_total_execution(caplog):
    action = CustomTotalAction()

    with caplog.at_level(logging.INFO):
        action.execute({
            "values": [10, 20, 30]
        })

    assert "[CUSTOM TOTAL] 60" in caplog.text
```

These examples are not part of the recorded
680-test Phase 03 suite.

They demonstrate the recommended approach
for testing additional implementations.

### 26.2. Engine integration example

```python
from poide_core.action_engine import ActionEngine
from poide_core.action_models import ActionBinding
from poide_core.action_models import ActionStatus
from poide_core.events import ActionEvent


def test_custom_total_engine_integration():

    engine = ActionEngine()

    engine.register_action(
        CustomTotalAction()
    )

    engine.bind_action(
        ActionBinding(
            action_id=1,
            action_type="custom.total",
            parameters={
                "values": [1, 2, 3]
            },
        )
    )

    result = engine.execute(
        ActionEvent(
            action_id=1,
            page=1,
            switch=1,
        )
    )

    assert result.status == ActionStatus.SUCCESS
    assert result.success
```

### 26.3. Recommended validation scenarios

New action tests should consider:

- Correct action type identifier.
- Required parameters.
- Unexpected parameter fields.
- Incorrect parameter types.
- Empty or unsupported values.
- Boundary conditions.
- Successful execution.
- Validation failures.
- Unexpected execution failures.
- Defensive parameter copying.
- Registration and binding integration.
- Persistent configuration compatibility.
- Preservation of previous bindings after
  invalid replacement.
- Recovery after an execution failure.

External operating system effects should
be simulated during automated testing
where appropriate.

---

## 27. Development Validation

The action subsystem was developed
incrementally through milestones 03.04,
03.05 and 03.06.

### 27.1. Automated test distribution

| Test file | Cases |
| :--- | ---: |
| `test_actions.py` | 18 |
| `test_action_engine.py` | 56 |
| `test_action_integration.py` | 20 |
| `test_keyboard_actions.py` | 75 |
| `test_keyboard_integration.py` | 32 |
| `test_launcher_actions.py` | 107 |
| `test_launcher_integration.py` | 36 |
| **Total** | **344** |

These are the seven dedicated suites
introduced across the three action milestones.

The configuration milestone introduced
additional tests involving the action engine,
binding replacement and complete integration.

### 27.2. Milestone results

| Milestone | New automated tests | Manual checks | Physical acceptance |
| :--- | ---: | ---: | :---: |
| 03.04 — Action execution engine | 94 | 34 | 13/13 |
| 03.05 — Built-in keyboard shortcuts | 107 | 31 | 19/19 |
| 03.06 — Application and browser launchers | 143 | 53 | 20/20 |

Some physical scenarios were repeated
during multiple milestone acceptance sessions.

These figures should not be interpreted
as non-overlapping physical test cases.

### 27.3. Automated testing techniques

The action tests use techniques including:

- Synthetic ActionEvent instances.
- Mock action implementations.
- Simulated PyAutoGUI calls.
- Simulated subprocess creation.
- Simulated browser-opening results.
- Temporary filesystem resources.
- Simulated serial communication.
- Exception injection.
- Logging assertions.

Launcher resolution tests include temporary
files with an .exe extension.

These temporary files are used to verify
path validation behavior.

They are not functional executables
and are not launched.

### 27.4. Run action-related tests

From the `core/` directory:

```powershell
python -m pip install -r requirements-dev.txt
```

Action contract and engine:

```powershell
python -m pytest tests/test_actions.py tests/test_action_engine.py tests/test_action_integration.py -q
```

Keyboard actions:

```powershell
python -m pytest tests/test_keyboard_actions.py tests/test_keyboard_integration.py -q
```

Application and browser launchers:

```powershell
python -m pytest tests/test_launcher_actions.py tests/test_launcher_integration.py -q
```

### 27.5. Complete regression

```powershell
python -m pytest -q
```

Recorded final Phase 03 result:

```text
680 passed in 1.49s
```

Validation date: November 30, 2026.

The results were obtained in the maintainer's
Windows 11 development environment using
Python 3.11.9.

They do not represent independent certification,
formal code coverage measurement or performance
benchmarking.

---

## 28. Physical Action Verification

The following checklist is intended for
users reproducing the action behavior.

It is not a pre-completed validation record.

### Diagnostic actions

- [ ] Load the diagnostic demonstration.
- [ ] Verify action identifier 1.
- [ ] Verify action identifier 2.
- [ ] Navigate to page 15.
- [ ] Verify action identifier 90.
- [ ] Verify unassigned identifier behavior.

### Keyboard actions

- [ ] Open a safe test application.
- [ ] Verify Select All.
- [ ] Verify Copy.
- [ ] Verify Paste.
- [ ] Verify Enter.
- [ ] Verify volume down.
- [ ] Verify volume up.
- [ ] Verify consecutive presses.
- [ ] Verify no firmware-generated automatic
      repetition while holding a switch.
- [ ] Verify failsafe handling and recovery.

### Application launchers

- [ ] Verify executable resolution.
- [ ] Verify Notepad launching.
- [ ] Verify Calculator launching.
- [ ] Verify File Explorer launching.
- [ ] Verify that Core continues processing
      subsequent events.
- [ ] Verify behavior when an executable
      becomes unavailable.

### Browser launchers

- [ ] Verify opening a trusted HTTPS address.
- [ ] Verify browser action execution logs.
- [ ] Verify that unsupported URL schemes
      are rejected.
- [ ] Verify that configured destinations
      match their physical identifiers.

### Configuration integration

- [ ] Load a profile containing all five
      built-in action types.
- [ ] Verify assigned identifiers.
- [ ] Verify unassigned identifiers.
- [ ] Modify a binding and restart Core.
- [ ] Verify the updated action behavior.
- [ ] Verify rejection of invalid bindings.
- [ ] Verify that navigation does not
      execute desktop actions.

---

## 29. Troubleshooting

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE action debugging">

When an action does not produce its expected
behavior, begin by identifying the failing
architectural layer.

Use the diagnostic demonstration to separate
serial communication problems from concrete
operating system action failures.

<br clear="all">

### 29.1. General execution problems

| Symptom | Suggested check |
| :--- | :--- |
| UNASSIGNED | Verify the active profile and action ID |
| INVALID_EVENT | Verify event field consistency |
| INVALID_PARAMETERS | Review the action-specific parameter contract |
| UNKNOWN_ACTION | Verify the registered implementation |
| EXECUTION_ERROR | Inspect the detailed execution message |
| No action event | Check the hardware and serial connection |
| Unexpected behavior | Verify the current page and configured binding |

### 29.2. Keyboard problems

| Symptom | Suggested check |
| :--- | :--- |
| Unsupported key | Inspect SUPPORTED_KEYS |
| Shortcut rejected | Verify at least two valid keys |
| Duplicate key error | Check normalized key identifiers |
| Shortcut affects wrong application | Verify the currently focused window |
| No visible keyboard effect | Check operating system and application behavior |
| Failsafe triggered | Move the pointer away from the designated corner |
| Volume key has no effect | Check platform support and audio settings |

### 29.3. Application launcher problems

| Symptom | Suggested check |
| :--- | :--- |
| Executable not found | Verify installation and resolution |
| Invalid extension | Use a supported .exe file |
| Relative path rejected | Use an absolute path or bare executable name |
| Invalid arguments | Use an array of strings |
| Permission error | Inspect executable permissions and host restrictions |
| Process starts but no window appears | Check application-specific behavior |
| Multiple application instances | Review the application's instance handling |

### 29.4. Browser launcher problems

| Symptom | Suggested check |
| :--- | :--- |
| Unsupported URL scheme | Use HTTP or HTTPS |
| Missing hostname | Provide a complete URL |
| Invalid port | Correct the URL port |
| URL contains spaces | Use a correctly encoded URL |
| Browser does not open | Check default browser configuration |
| Website does not load | Check network access and destination availability |
| Wrong browser tab behavior | Review browser-specific behavior |

### 29.5. Validate without physical hardware

From the `core/` directory:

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
    print(
        "Validated bindings:",
        config.binding_count
    )
```

This validates the configuration against
the standard registered action catalog
without opening the serial connection
or executing its bindings.

For additional diagnostic procedures,
see the [Getting Started Guide](getting-started.md).

---

## 30. Security Considerations

POIDE Deck Core can perform actions with
the permissions of its host process.

A valid action may still produce undesired
or potentially harmful operating system effects.

Structural and functional validation are
not substitutes for reviewing the behavior
of a configuration.

### 30.1. Trusted configuration requirements

Users should:

- Review every action before loading a profile.
- Verify executable paths and arguments.
- Review browser destinations.
- Test shortcuts using controlled applications.
- Avoid unnecessary administrative privileges.
- Keep the PyAutoGUI failsafe enabled.
- Avoid storing credentials in configurations.
- Review logs before sharing them publicly.

### 30.2. Serial input trust

The firmware protocol does not authenticate
the connected serial device.

An untrusted device capable of transmitting
valid action events could trigger bindings
already configured in Core.

Protocol validation does not establish
the sender's identity.

### 30.3. Action execution boundaries

The current execution architecture does
not provide:

- Sandboxing.
- Per-action permission prompts.
- Operating system privilege isolation.
- Configuration signing.
- Application reputation checks.
- Browser destination reputation checks.
- Global emergency stop functionality.

Custom action implementations execute as
Python code within the Core process.

Only trusted implementations should be
registered.

---

## 31. Current Limitations

| Area | Limitation |
| :--- | :--- |
| Execution | Synchronous action processing |
| Assignment | One action binding per identifier |
| Keyboard | Depends on application focus |
| Keyboard support | Not every recognized key is physically validated |
| Keyboard safety | No guaranteed key cleanup after every exceptional interruption |
| Hotkeys | No explicit application-defined maximum length |
| Macros | No sequence execution |
| Timing | No configurable action delays |
| Mouse | No built-in mouse actions |
| Text | No dedicated automated text-writing action |
| Application launching | Windows .exe files only |
| Process management | No retained process registry |
| Application arguments | No action-specific interpretation by Core |
| Browser | HTTP and HTTPS addresses only |
| Browser feedback | No verification of page loading |
| Runtime | No action cancellation or individual timeout |
| Extensibility | Explicit registration only |
| Security | No execution sandbox |
| Platform | Windows 11 is the only validated platform |

The current architecture supports individual
action execution rather than a general-purpose
macro sequencing system.

A JSON binding cannot currently contain a
sequence of different action types.

Long-running synchronous actions may delay
the processing of subsequent serial events.

These limitations do not prevent the
implementation from satisfying the defined
functional objectives of Phase 03.

---

## 32. Future Action Development

The action contract provides a foundation
for evaluating additional behaviors.

Potential areas of future development include:

- Automated text entry.
- Mouse automation.
- Configurable action sequences.
- Delayed execution.
- Expanded multimedia controls.
- Platform-specific launchers.
- Application-aware shortcuts.
- Structured action metadata for Studio.
- Improved execution cancellation.
- Additional action-level validation.

These are possible extensions.

They are not implemented features or additional
commitments in the official development roadmap.

Future extensions should preserve the separation
between hardware input events, action assignments
and concrete desktop behavior.

---

## 33. Integration with POIDE Deck Studio

POIDE Deck Studio is planned as the graphical
interface introduced during Phase 04.

The existing action architecture provides
reusable foundations for that interface.

```mermaid
flowchart TD
    subgraph Future["POIDE Deck Studio - Planned"]
        UI[Graphical Interface]
        CAT[Action Catalog]
        EDITOR[Parameter Editor]

        UI --> CAT
        UI --> EDITOR
    end

    CAT -.-> REG[ActionEngine Registry]
    EDITOR -.-> BIND[ActionBinding]

    BIND --> CONFIG[DeckConfig]
    CONFIG --> CM[ConfigManager]
    CM --> AE[ActionEngine]
```

### Existing reusable components

| Planned interface capability | Current foundation |
| :--- | :--- |
| List available actions | ActionEngine.list_actions() |
| Inspect an implementation | ActionEngine.get_action() |
| Assign an action | ActionBinding |
| Validate parameters | Concrete action validators |
| Inspect active assignments | ActionEngine.list_bindings() |
| Apply a complete profile | ConfigManager.apply() |
| Report an execution outcome | ActionResult |

The current BaseAction contract does not
provide a complete machine-readable
description of its parameters.

Studio may require additional metadata
for:

- Human-readable action names.
- Action descriptions.
- Graphical parameter fields.
- Default values.
- Supported parameter choices.
- Validation feedback.
- Action categories and icons.

These are architectural considerations
for future graphical development.

Studio has not yet been implemented.

---

## 34. Development Status

The following official functional milestones
are complete:

- [x] 03.04 — Action execution engine.
- [x] 03.05 — Built-in keyboard shortcuts.
- [x] 03.06 — Application and browser launchers.
- [x] 03.07 — Persistent JSON configuration.

The completed Core architecture provides:

- Five built-in action types.
- A reusable abstract action contract.
- Explicit action registration.
- Up to 90 configurable bindings.
- Structured execution results.
- Defensive validation.
- Persistent configuration integration.
- Complete binding replacement.
- Automated and physical validation.

No firmware changes were required to introduce
these desktop action capabilities.

---

## 35. AI-Assisted Development

Artificial intelligence tools were used
during the development of the action
subsystem to assist with:

- Action contract design.
- Execution engine architecture.
- Concrete action implementation.
- Parameter validation.
- Error-handling mechanisms.
- Test generation.
- Technical explanations.
- Troubleshooting.
- Documentation.

The project maintainer approved the
architectural decisions, integrated the
implementation and performed local
software and hardware validation.

AI assistance does not constitute independent
certification of quality, security or authorship.

For additional information, see the
[AI Usage Declaration](../AI-USAGE.md).

---

## 36. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [Core Architecture](core-architecture.md) | Internal software design |
| [Persistent Configuration](configuration.md) | JSON schema and configuration API |
| [Getting Started](getting-started.md) | Installation and first automation |
| [Serial Protocol](serial-protocol.md) | Physical action events |
| [Example Configuration](../core/config/config.example.json) | Public configuration template |
| [Changelog](../CHANGELOG.md) | Development history |
| [AI Usage Declaration](../AI-USAGE.md) | Development transparency |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |

### Implementation references

- [BaseAction](../core/poide_core/actions/base.py)
- [DebugAction](../core/poide_core/actions/debug.py)
- [Keyboard Actions](../core/poide_core/actions/keyboard.py)
- [Application and Browser Launchers](../core/poide_core/actions/launcher.py)
- [ActionEngine](../core/poide_core/action_engine.py)
- [Action Models](../core/poide_core/action_models.py)

The action subsystem is part of POIDE Deck Core,
distributed under the project's
[MIT License](../LICENSE), subject to the
applicable licensing conditions and available
contributor rights.

---

<div align="center">

  <img src="../assets/mascot/deck-user.png"
       width="180"
       alt="POIDE mascot using the Deck">

  <p>
    <strong>
      One physical input. Endless possibilities for development.
    </strong>
  </p>

  <p>
    Five built-in action types.<br>
    Ninety configurable action slots.<br>
    One extensible execution architecture.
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
