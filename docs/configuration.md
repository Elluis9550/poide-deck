
# POIDE Deck — Persistent Configuration

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Configuration-JSON-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Schema-v1-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Configuration_Tests-167_Passed-2E7D32?style=for-the-badge">

  <p><strong>Persistent action assignments and configuration reference</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="core-architecture.md">Core Architecture</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

POIDE Deck Core provides a persistent configuration system
that allows users to customize the behavior of their devices
without modifying Python source code or reflashing the ESP32.

Action assignments are stored locally in human-readable
JSON files using a versioned configuration format.

The configuration subsystem was introduced during
milestone 03.07 — Persistent JSON Configuration.

It completes the transition from temporary, programmatically
defined action assignments to persistent, user-editable profiles.

The implementation also establishes a foundation for the
future graphical configuration interface, POIDE Deck Studio.

<br clear="all">

| Property | Value |
| :--- | :--- |
| Core version | 0.1.0 |
| Configuration format | JSON |
| Schema version | 1 |
| File encoding | UTF-8 |
| Storage | Local filesystem |
| Minimum bindings | 0 |
| Maximum bindings | 90 |
| Built-in action types | 5 |
| Configuration application | Complete replacement |
| Persistence mechanism | Atomic file replacement |
| Automatic reload | Not implemented |
| Graphical editor | Planned |

---

## 2. Design Objectives

The persistent configuration system was designed to:

- Separate user preferences from application source code.
- Preserve compatibility with firmware v0.4.
- Support partial and complete action assignments.
- Provide a versioned configuration format.
- Reject malformed and ambiguous configurations.
- Separate structural validation from functional validation.
- Prevent partially applied configurations.
- Reduce the risk of partially written files.
- Preserve the existing demonstration modes.
- Support future graphical configuration tools.
- Avoid introducing additional external dependencies.

Configuration loading, saving and application are
independent operations.

The subsystem does not automatically execute actions
when reading, writing or applying a configuration.

---

## 3. Configuration Architecture

```mermaid
flowchart TD
    FILE[JSON Configuration File]
    CM[ConfigManager]
    DC[DeckConfig]
    AE[ActionEngine]
    AB[Active Action Bindings]

    FILE -->|load| CM
    CM -->|Structural validation| DC

    DC -->|save| CM
    CM -->|Atomic replacement| FILE

    DC -->|apply| CM
    CM -->|Functional validation| AE
    AE --> AB
```

### Component responsibilities

| Component | Responsibility |
| :--- | :--- |
| `DeckConfig` | Represent a configuration profile |
| `ActionBinding` | Associate an action identifier with a behavior |
| `ConfigManager` | Validate, load, serialize, save and apply configurations |
| `ActionEngine` | Validate executable bindings and manage active assignments |
| `PoideCore` | Coordinate configuration loading and application startup |
| `main.py` | Select the configuration source through CLI arguments |

### Principal operations

| Operation | Input | Output or effect |
| :--- | :--- | :--- |
| `load()` | File path | DeckConfig |
| `to_dict()` | DeckConfig | JSON-compatible dictionary |
| `save()` | DeckConfig and file path | Persistent JSON file |
| `apply()` | DeckConfig and ActionEngine | Replacement of active bindings |

Saving a configuration does not activate it.

Applying a configuration does not save it.

Loading a configuration does not automatically apply it.

For the complete architectural context, see
[Core Architecture](core-architecture.md).

---

## 4. Configuration Files

The default directory is:

```text
core/config/
```

### File responsibilities

| File | Purpose | Version control |
| :--- | :--- | :--- |
| `config.example.json` | Public example configuration | Tracked |
| `config.json` | Personal default configuration | Ignored |
| Other JSON files | User-defined profiles | Not automatically ignored |

The public example file should remain available as
a reproducible reference for new users.

The personal configuration can contain local executable
paths, personalized shortcuts and private preferences.

### Personal configuration exclusion

The repository's root `.gitignore` excludes:

```gitignore
/core/config/config.json
```

This rule does not automatically exclude other custom
configuration files or backup files.

Users and contributors must review additional profiles
before committing them to a public repository.

From the repository root, verify the default exclusion:

```powershell
git check-ignore core/config/config.json
```

Expected output:

```text
core/config/config.json
```

---

## 5. Quick Start

<img align="right" src="../assets/mascot/deck-user.png"
     width="170" alt="POIDE mascot using the Deck">

The following commands assume that POIDE Deck Core
and its Python environment have already been installed.

For installation instructions, see the
[Getting Started Guide](getting-started.md).

<br clear="all">

From the repository root:

```powershell
cd core

.\.venv\Scripts\Activate.ps1
```

### 5.1. Run the public example

```powershell
python main.py --config config/config.example.json
```

### 5.2. Create a personal configuration

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

This command preserves an existing personal configuration.

### 5.3. Load the personal configuration

```powershell
python main.py
```

Core automatically loads the default configuration
when it exists.

### 5.4. Modify an assignment

1. Stop Core using Ctrl+C.
2. Open the configuration file in a text editor.
3. Modify the desired binding.
4. Save the document as UTF-8 without a BOM.
5. Restart Core.

The configuration is loaded during startup.

Automatic file monitoring and hot reload are not
implemented in Core v0.1.0.

---

## 6. Configuration Schema Version 1

Every persistent configuration must contain a JSON
object with exactly three root-level fields.

```json
{
    "schema_version": 1,
    "name": "POIDE Workspace",
    "bindings": []
}
```

### 6.1. Root fields

| Field | JSON type | Required | Description |
| :--- | :--- | :---: | :--- |
| `schema_version` | Integer | Yes | Configuration format version |
| `name` | String | Yes | Descriptive profile name |
| `bindings` | Array | Yes | Collection of action assignments |

Unknown root-level fields are rejected.

All three fields are required, even when the
configuration contains no bindings.

### 6.2. Schema version

The current supported version is:

```json
"schema_version": 1
```

The version must be an integer.

The following values are invalid:

```text
0
2
-1
1.0
"1"
true
null
```

Boolean values are rejected even though Python
represents bool as a subclass of int.

Changing the version number manually does not
perform a configuration migration.

No schema migration mechanism is currently
implemented.

### 6.3. Configuration name

The name must be a non-empty string.

Surrounding whitespace is removed during
structural validation.

| Input | Result |
| :--- | :--- |
| `"Default"` | Accepted |
| `"My Workspace"` | Accepted |
| `"  Development  "` | Normalized to `"Development"` |
| `"Configuración personal"` | Accepted |
| `""` | Rejected |
| `"   "` | Rejected |
| `123` | Rejected |
| `null` | Rejected |

The configuration name is descriptive metadata.

It is not a unique identifier, filesystem path
or profile selection command.

Multiple files may use the same configuration name.

---

## 7. Action Binding Schema

Each element of the `bindings` array must contain
exactly the following fields:

```json
{
    "action_id": 1,
    "action_type": "debug.log",
    "parameters": {
        "message": "Hello POIDE!"
    }
}
```

| Field | JSON type | Description |
| :--- | :--- | :--- |
| `action_id` | Integer | Physical action identifier |
| `action_type` | String | Registered action type |
| `parameters` | Object | Action-specific configuration |

Missing and unknown binding fields are rejected.

The configuration does not store explicit GPIO numbers,
navigation pages or physical switch numbers.

The action identifier establishes the relationship
between the firmware event and the configured behavior.

### 7.1. Action identifiers

Action identifiers must:

- Be integers.
- Be between 1 and 90 inclusive.
- Appear at most once in a configuration.
- Not be represented as booleans or decimal values.

Examples:

| Value | Valid |
| :--- | :---: |
| `1` | Yes |
| `45` | Yes |
| `90` | Yes |
| `0` | No |
| `91` | No |
| `1.0` | No |
| `"1"` | No |
| `true` | No |
| `null` | No |

### 7.2. Action type

The action type must be a non-empty string.

Unlike configuration names, action type identifiers
are not normalized by removing surrounding whitespace.

For example:

| Action type | Structural validation |
| :--- | :--- |
| `"debug.log"` | Accepted |
| `"keyboard.hotkey"` | Accepted |
| `"custom.action"` | Accepted |
| `" debug.log "` | Rejected |
| `""` | Rejected |
| `"   "` | Rejected |
| `null` | Rejected |

Structural acceptance does not mean that an action
type is registered.

For example, `custom.action` satisfies the structural
string requirements but cannot be applied unless a
corresponding implementation has been registered.

Action type identifiers are case-sensitive.

---

## 8. Hardware and Configuration Mapping

The configuration uses the action identifiers
generated by firmware v0.4.

### Calculate an action identifier

```text
Action ID = (Page - 1) * 6 + Switch
```

### Recover the page and switch

```python
page = (action_id - 1) // 6 + 1

switch = (action_id - 1) % 6 + 1
```

These formulas apply to valid action identifiers
between 1 and 90.

### Complete mapping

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

SW7 and SW8 are dedicated navigation switches.

They cannot be assigned desktop actions through
the current configuration schema.

Navigation does not change the stored configuration.

It changes which six action identifiers are currently
accessible from the physical action switches.

---

## 9. JSON Parameter Compatibility

The `parameters` field must be a JSON object.

Its contents depend on the corresponding action
implementation.

The structural validator recursively checks
nested parameter values.

### 9.1. Supported value types

| JSON type | Python representation |
| :--- | :--- |
| String | str |
| Integer | int |
| Finite decimal number | float |
| Boolean | bool |
| Null | None |
| Array | list |
| Object | dict with string keys |

An example of structurally compatible parameters:

```json
{
    "message": "Hello",
    "enabled": true,
    "count": 3,
    "delay": 0.5,
    "optional": null,
    "items": ["a", "b"],
    "metadata": {
        "category": "example"
    }
}
```

This object is an illustration of JSON-compatible
data types.

It is not the accepted parameter structure of any
particular built-in action.

Concrete action validators may reject fields or
values that are otherwise valid JSON.

### 9.2. Unsupported values

The programmatic structural validator rejects:

- Python tuples used as parameter values.
- Sets.
- Bytes.
- Arbitrary Python objects.
- Dictionaries with non-string keys.
- Non-finite floating-point values.
- Circular parameter references.
- Excessively nested structures that exceed
  the interpreter's recursion limits.

The JSON loader also rejects:

```text
NaN
Infinity
-Infinity
```

Numeric values such as `1e999` are rejected
when they produce non-finite floating-point values.

### 9.3. Direct Python usage and persistent JSON

Some concrete actions accept additional Python
representations when configured directly through
ActionEngine.

For example, keyboard combinations and executable
arguments may accept tuples.

The persistent configuration format requires
JSON-compatible lists instead.

Valid persistent representation:

```json
{
    "keys": ["ctrl", "c"]
}
```

Python tuples must be converted to lists before
using them as persistent configuration parameters.

---

## 10. Configuration Capacity and Ordering

A configuration supports a maximum of 90 bindings.

It is not necessary to define all 90 identifiers.

### Empty configuration

```json
{
    "schema_version": 1,
    "name": "Empty Profile",
    "bindings": []
}
```

Applying this profile removes all active bindings.

It does not remove registered action implementations.

### Partial configuration

```json
{
    "schema_version": 1,
    "name": "Partial Profile",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "First action"
            }
        },
        {
            "action_id": 90,
            "action_type": "debug.log",
            "parameters": {
                "message": "Last action"
            }
        }
    ]
}
```

Only identifiers 1 and 90 are assigned.

The remaining 88 identifiers are unassigned.

### Ordering

ConfigManager preserves the order of bindings
when validating and serializing configurations.

The ActionEngine listing interface returns bindings
ordered by their action identifiers.

Configuration array order does not determine
physical switch priority or action execution order.

Actions are resolved by their unique identifiers.

---

## 11. Built-in Action Configuration

POIDE Deck Core v0.1.0 registers five action types.

| Action type | Required parameters | Optional parameters |
| :--- | :--- | :--- |
| `debug.log` | message | None |
| `keyboard.press` | key | None |
| `keyboard.hotkey` | keys | None |
| `application.launch` | path | args |
| `browser.open` | url | None |

### 11.1. Diagnostic logging

```json
{
    "action_id": 1,
    "action_type": "debug.log",
    "parameters": {
        "message": "POIDE Deck is alive!"
    }
}
```

The message must be a non-empty string.

### 11.2. Individual keyboard press

```json
{
    "action_id": 2,
    "action_type": "keyboard.press",
    "parameters": {
        "key": "enter"
    }
}
```

The key must be supported by the keyboard
action implementation.

Key names are normalized before execution.

### 11.3. Keyboard combination

```json
{
    "action_id": 3,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "shift", "esc"]
    }
}
```

A keyboard combination must contain at least
two supported key identifiers.

Duplicate normalized key names are rejected.

### 11.4. Launching an application

```json
{
    "action_id": 4,
    "action_type": "application.launch",
    "parameters": {
        "path": "notepad.exe",
        "args": []
    }
}
```

The executable must be a supported Windows
`.exe` file.

It may be specified using a resolvable executable
name or a valid absolute path.

The optional arguments must be strings.

### Windows path escaping

Backslashes in JSON strings must be escaped.

Example:

```json
{
    "action_id": 4,
    "action_type": "application.launch",
    "parameters": {
        "path": "C:\\Windows\\System32\\notepad.exe"
    }
}
```

This path is illustrative.

Executable locations may differ between Windows
installations.

The configured executable must actually exist
when functional validation is performed.

### Executable arguments

```json
{
    "action_id": 4,
    "action_type": "application.launch",
    "parameters": {
        "path": "notepad.exe",
        "args": [
            "C:\\Users\\Example\\Documents\\notes.txt"
        ]
    }
}
```

Each argument is represented by a separate
array element.

The launcher does not automatically split
a single string into multiple command-line
arguments.

The example document path is fictional.

### 11.5. Opening a website

```json
{
    "action_id": 5,
    "action_type": "browser.open",
    "parameters": {
        "url": "https://github.com/Elluis9550/poide-deck"
    }
}
```

The URL must use HTTP or HTTPS.

Unsupported schemes and embedded credentials
are rejected.

URL validation does not guarantee that the
destination is trustworthy or available.

---

## 12. Public Example Configuration

Source:

[`core/config/config.example.json`](../core/config/config.example.json)

The public template is named:

```text
POIDE Deck Example
```

It contains seven bindings and demonstrates
all five built-in action types.

```json
{
    "schema_version": 1,
    "name": "POIDE Deck Example",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe",
                "args": []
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
            "action_type": "browser.open",
            "parameters": {
                "url": "https://github.com/Elluis9550/poide-deck"
            }
        },
        {
            "action_id": 5,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "volumedown"
            }
        },
        {
            "action_id": 6,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "volumeup"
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

### Physical assignments

| Page | Switch | ID | Behavior |
| ---: | :---: | ---: | :--- |
| 1 | SW1 | 1 | Open Notepad |
| 1 | SW2 | 2 | Copy |
| 1 | SW3 | 3 | Paste |
| 1 | SW4 | 4 | Open the POIDE Deck repository |
| 1 | SW5 | 5 | Decrease volume |
| 1 | SW6 | 6 | Increase volume |
| 15 | SW6 | 90 | Diagnostic logging |

The remaining 83 action identifiers are unassigned.

---

## 13. Example Custom Profiles

The following profiles are educational examples.

They are not additional configuration files
distributed with Core v0.1.0.

Users can create these files locally and load
them using the `--config` argument.

### 13.1. Productivity profile

Suggested filename:

```text
config/productivity.json
```

```json
{
    "schema_version": 1,
    "name": "Productivity",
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
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "x"]
            }
        },
        {
            "action_id": 4,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "z"]
            }
        },
        {
            "action_id": 5,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "s"]
            }
        },
        {
            "action_id": 6,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "a"]
            }
        }
    ]
}
```

Run the profile:

```powershell
python main.py --config config/productivity.json
```

Keyboard actions operate on the currently
focused application.

### 13.2. Multimedia profile

Suggested filename:

```text
config/multimedia.json
```

```json
{
    "schema_version": 1,
    "name": "Multimedia Controls",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "playpause"
            }
        },
        {
            "action_id": 2,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "volumedown"
            }
        },
        {
            "action_id": 3,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "volumeup"
            }
        },
        {
            "action_id": 4,
            "action_type": "keyboard.press",
            "parameters": {
                "key": "volumemute"
            }
        }
    ]
}
```

Media key availability depends on the operating
system and active applications.

A supported key identifier does not guarantee
the intended system-level effect.

### 13.3. Multi-page profile

```json
{
    "schema_version": 1,
    "name": "Multi-page Workspace",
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
            "action_id": 7,
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe"
            }
        },
        {
            "action_id": 13,
            "action_type": "browser.open",
            "parameters": {
                "url": "https://github.com"
            }
        },
        {
            "action_id": 90,
            "action_type": "debug.log",
            "parameters": {
                "message": "Last page reached!"
            }
        }
    ]
}
```

| Page | Purpose | Configured IDs |
| ---: | :--- | :--- |
| 1 | Clipboard shortcuts | 1, 2 |
| 2 | Application launching | 7 |
| 3 | Web access | 13 |
| 15 | Diagnostics | 90 |

Pages without bindings remain accessible through
the firmware navigation system.

They simply contain unassigned action identifiers.

---

## 14. Configuration Data Models

Source:

[`core/poide_core/config_models.py`](../core/poide_core/config_models.py)

The configuration subsystem reuses ActionBinding
and introduces the DeckConfig model.

### 14.1. DeckConfig

Conceptual definition:

```python
from dataclasses import dataclass, field

from poide_core.action_models import ActionBinding


CURRENT_SCHEMA_VERSION = 1


@dataclass(frozen=True)
class DeckConfig:
    schema_version: int = CURRENT_SCHEMA_VERSION
    name: str = "Default"
    bindings: tuple[ActionBinding, ...] = field(
        default_factory=tuple
    )

    @property
    def binding_count(self) -> int:
        return len(self.bindings)
```

| Attribute | Type | Default |
| :--- | :--- | :--- |
| `schema_version` | int | 1 |
| `name` | str | Default |
| `bindings` | tuple | Empty tuple |
| `binding_count` | int | Derived property |

### 14.2. ActionBinding

Source:

[`core/poide_core/action_models.py`](../core/poide_core/action_models.py)

| Attribute | Type |
| :--- | :--- |
| `action_id` | int |
| `action_type` | str |
| `parameters` | Mapping[str, Any] |

Each configuration binding corresponds to an
ActionBinding object.

### 14.3. Model relationships

```mermaid
classDiagram
    class DeckConfig {
        +int schema_version
        +str name
        +tuple bindings
        +binding_count
    }

    class ActionBinding {
        +int action_id
        +str action_type
        +Mapping parameters
    }

    class ConfigManager {
        +load(path)
        +to_dict(config)
        +save(config, path)
        +apply(config, engine)
    }

    class ActionEngine {
        +bind_action(binding)
        +replace_bindings(bindings)
        +list_bindings()
    }

    DeckConfig "1" --> "0..90" ActionBinding : contains
    ConfigManager ..> DeckConfig
    ConfigManager ..> ActionEngine
    ActionEngine --> ActionBinding
```

### 14.4. Immutability considerations

DeckConfig and ActionBinding use frozen dataclasses.

This prevents ordinary reassignment of their fields.

However, nested parameter dictionaries and lists
may remain mutable.

Frozen dataclasses do not automatically provide
deep immutability or runtime validation.

Constructing a DeckConfig object does not
guarantee that it is valid.

For example, an invalid schema version can be
supplied directly to the dataclass constructor.

ConfigManager validates model contents before
serialization, persistence and application.

---

## 15. Structural Validation

Source:

[`core/poide_core/config_manager.py`](../core/poide_core/config_manager.py)

Structural validation is independent of the
registered action implementations.

### Validator reference

| Method | Responsibility |
| :--- | :--- |
| `validate_schema_version()` | Verify the supported integer schema version |
| `validate_name()` | Validate and normalize the profile name |
| `validate_action_id()` | Validate identifier type and range |
| `validate_action_type()` | Validate the action type string |
| `validate_json_value()` | Recursively validate JSON-compatible values |
| `validate_parameters()` | Validate and copy parameter objects |
| `validate_binding()` | Validate a complete action binding |
| `validate_config()` | Validate the complete configuration |

### Structural validation flow

```mermaid
flowchart TD
    A[Configuration Dictionary] --> B{Required root fields?}

    B -->|No| X[ConfigValidationError]
    B -->|Yes| C[Validate Schema Version]

    C --> D[Validate Name]
    D --> E[Validate Bindings Array]
    E --> F[Validate Each Binding]

    F --> G[Validate ID and Type]
    G --> H[Validate Parameters]
    H --> I[Check Duplicate IDs]

    I --> J{All bindings valid?}

    J -->|No| X
    J -->|Yes| K[Return DeckConfig]
```

The diagram summarizes the successful validation
path. Any validation step can reject the input.

### Structural validation guarantees

A structurally valid configuration satisfies
the current document schema.

It contains no duplicate action identifiers
or unsupported parameter value types.

However, structural validity does not establish:

- Whether an action type is registered.
- Whether a keyboard key is supported.
- Whether an executable is installed.
- Whether action-specific parameter names are valid.
- Whether the configuration is safe to execute.

These requirements belong to functional validation
and user trust decisions.

---

## 16. Functional Validation

Functional validation is delegated to ActionEngine
and the concrete action implementations.

When applying a configuration, every binding must
satisfy both structural and functional requirements.

### Comparison

| Requirement | Structural | Functional |
| :--- | :---: | :---: |
| Schema version | Yes | No |
| Required JSON fields | Yes | No |
| JSON-compatible parameter values | Yes | No |
| Duplicate identifiers | Yes | Yes |
| Valid action identifier range | Yes | Yes |
| Registered action type | No | Yes |
| Required action-specific parameters | No | Yes |
| Supported keyboard keys | No | Yes |
| Executable availability | No | Yes |
| Supported browser URL format | No | Yes |

### Example: structurally valid but functionally invalid

```json
{
    "schema_version": 1,
    "name": "Unknown Action Example",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "unknown.action",
            "parameters": {}
        }
    ]
}
```

The document satisfies the structural schema.

ConfigManager.load() can therefore return a DeckConfig.

However, applying it to the standard Core engine
fails because `unknown.action` is not registered.

### Example: invalid action parameters

```json
{
    "schema_version": 1,
    "name": "Invalid Hotkey Example",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl"]
            }
        }
    ]
}
```

The parameters object is structurally valid JSON.

Functional validation rejects the binding because
a keyboard combination requires at least two keys.

---

## 17. Loading Configurations

The principal loading interface is:

```python
ConfigManager.load(path)
```

The path may be a string or pathlib.Path.

### Loading procedure

1. Resolve the supplied path as a Path object.
2. Read the file using UTF-8.
3. Deserialize the JSON document.
4. Reject duplicate JSON keys.
5. Reject unsupported numeric constants.
6. Validate the complete document structure.
7. Return a DeckConfig instance.

### Strict JSON decoding

The loader uses custom decoding callbacks:

```text
_reject_duplicate_keys()
_reject_non_finite_constant()
```

These mechanisms prevent ambiguous documents and
unsupported numeric values from silently entering
the configuration subsystem.

### Duplicate JSON keys

The following document is rejected:

```json
{
    "schema_version": 1,
    "name": "First",
    "name": "Second",
    "bindings": []
}
```

Duplicate key detection also applies to objects
nested inside individual binding parameters.

A normal JSON parser may silently preserve only
the last occurrence of a repeated key.

Core explicitly rejects this ambiguity.

### Loading behavior

Loading a configuration:

- Does not establish serial communication.
- Does not start the Core listening loop.
- Does not modify an existing ActionEngine.
- Does not execute any configured action.
- Does not modify the source file.

Repeated loads produce independent configuration
objects.

---

## 18. Configuration Serialization

The serialization interface is:

```python
ConfigManager.to_dict(config)
```

This method converts a DeckConfig into a
JSON-compatible dictionary.

Before returning the dictionary, it verifies:

- The object is a DeckConfig instance.
- Its bindings collection is a tuple.
- Every binding is an ActionBinding instance.
- The resulting document satisfies schema version 1.
- All parameter values are JSON-compatible.

The serialization procedure reuses structural
validation rather than maintaining separate
schema rules.

### Example

```python
from poide_core.config_manager import ConfigManager

config = ConfigManager.load(
    "config/config.example.json"
)

data = ConfigManager.to_dict(config)

print(data["name"])
print(len(data["bindings"]))
```

Expected output:

```text
POIDE Deck Example
7
```

The returned dictionary contains independent
parameter structures.

Modifying it does not automatically modify
the original configuration.

---

## 19. Atomic Configuration Saving

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="POIDE engineer">

The configuration-saving interface is:

```python
ConfigManager.save(config, path)
```

The operation uses a temporary file and atomic
destination replacement.

This approach reduces the risk of leaving a
partially written configuration at the destination.

<br clear="all">

### 19.1. Persistence procedure

```mermaid
flowchart TD
    A[DeckConfig] --> B[Structural Validation]
    B --> C[Convert to Dictionary]
    C --> D[Serialize JSON]
    D --> E[Create Temporary File]
    E --> F[Write UTF-8 Content]
    F --> G[Flush File Buffer]
    G --> H[os.fsync]
    H --> I[Close Temporary File]
    I --> J[os.replace]
    J --> K[Cleanup Remaining Temporary File]
```

The temporary file is created in the destination
directory.

This avoids intentionally placing the temporary
file on a different filesystem.

### 19.2. JSON output format

The current serialization settings include:

| Setting | Value |
| :--- | :--- |
| Indentation | 4 spaces |
| Encoding | UTF-8 |
| Unicode preservation | Enabled |
| Non-finite numbers | Rejected |
| Final newline | Included |

The serialization uses the equivalent settings:

```python
json.dumps(
    data,
    indent=4,
    ensure_ascii=False,
    allow_nan=False,
) + "\n"
```

### 19.3. File replacement

The persistence implementation uses:

- `tempfile.NamedTemporaryFile()`
- `flush()`
- `os.fsync()`
- `os.replace()`

If the destination already exists, a successful
save replaces it.

The operation does not automatically create
missing parent directories.

### 19.4. Temporary file cleanup

Temporary filenames are derived from the
destination filename and use a `.tmp` suffix.

Cleanup is attempted when the operation succeeds
or fails.

If temporary file removal fails, a warning is logged.

### 19.5. Integrity and durability

The save implementation was tested against
simulated synchronization and replacement failures.

The tested failure scenarios preserved existing
destination contents and permitted subsequent
successful saves.

Atomic replacement does not guarantee:

- Absolute durability during power loss.
- Recovery from every filesystem failure.
- Coordination between concurrent writers.
- Preservation of all destination file metadata.
- Historical backup generation.

Users should maintain backups of important
configurations independently.

---

## 20. Applying Configurations

The application interface is:

```python
ConfigManager.apply(config, engine)
```

The supplied engine must be an ActionEngine instance.

The configuration is structurally revalidated
before being applied.

Functional validation is delegated to the engine.

### Application flow

```mermaid
flowchart TD
    A[DeckConfig] --> B[Validate Structure]
    B --> C[ActionEngine.replace_bindings]
    C --> D[Prepare Temporary Binding Collection]
    D --> E[Validate All Bindings]

    E --> F{Validation Successful?}

    F -->|No| G[Preserve Existing Bindings]
    F -->|Yes| H[Replace Active Bindings]

    G --> I[Raise Configuration Error]
    H --> J[Configuration Applied]
```

### Complete replacement

Applying a configuration replaces the entire
active binding collection.

It does not merge the new profile with previously
configured bindings.

For example:

```text
Existing bindings: 1, 2, 3
New configuration: 7, 90

Resulting bindings: 7, 90
```

Identifiers 1, 2 and 3 become unassigned.

### Empty configuration behavior

Applying a profile with an empty bindings array
clears all existing assignments.

The registered action implementations remain
available.

### Failure behavior

If one binding fails validation, the complete
replacement is rejected.

Previously active assignments remain unchanged
within the normal synchronous runtime model.

This behavior does not constitute a general-purpose
transaction system or provide rollback of arbitrary
external side effects.

---

## 21. Defensive Copying

The configuration subsystem and execution engine
create defensive copies of mutable parameters.

This reduces accidental sharing of dictionaries
and lists between components.

Defensive copying is used during:

- Structural parameter validation.
- Configuration serialization.
- Preparation of action bindings.
- Retrieval of individual bindings.
- Listing active bindings.

### Example

```python
from poide_core.action_models import ActionBinding
from poide_core.core import PoideCore

core = PoideCore()

parameters = {
    "message": "Original message"
}

core.action_engine.bind_action(
    ActionBinding(
        action_id=1,
        action_type="debug.log",
        parameters=parameters,
    )
)

parameters["message"] = "Modified externally"

binding = core.action_engine.get_binding(1)

assert binding.parameters["message"] == "Original message"
```

The original mapping can be modified without
changing the stored action binding.

### Copying limitations

Defensive copying does not establish complete
immutability or thread safety.

The persistent configuration validator restricts
parameter values to JSON-compatible structures.

Custom Python objects used through programmatic
interfaces may introduce additional copying
or validation considerations.

---

## 22. CLI Configuration Integration

The standard application entry point selects
one configuration source during startup.

All commands below assume the working directory
is `core/`.

### Default configuration

```powershell
python main.py
```

Default file:

```text
core/config/config.json
```

Its location is determined relative to `main.py`,
not the process working directory.

### Explicit configuration

```powershell
python main.py --config config/custom.json
```

Relative custom paths are interpreted according
to the current working directory.

### Explicit configuration and serial port

```powershell
python main.py --config config/custom.json --port COM5
```

### Configuration selection rules

| Condition | Behavior |
| :--- | :--- |
| Default file exists and is valid | Load and apply it |
| Default file is missing | Continue without assignments |
| Default file is invalid | Reject startup |
| Explicit file is valid | Load and apply it |
| Explicit file is missing | Reject startup |
| Explicit file is invalid | Reject startup |
| Demonstration mode selected | Ignore persistent configuration |

The missing-default-file behavior applies
to a newly instantiated Core with no existing bindings.

### Mutually exclusive arguments

The following arguments cannot be combined:

```text
--config
--demo
--demo-keyboard
--demo-launcher
```

For example, this command is invalid:

```powershell
python main.py --config config/custom.json --demo
```

The `--port` argument remains compatible
with every execution mode.

### Exit status

| Situation | Exit code |
| :--- | ---: |
| Handled configuration error | 1 |
| Incompatible CLI arguments | 2 |

An invalid configuration is rejected before
normal serial communication begins.

---

## 23. Optional Configuration Loading

PoideCore exposes the following interface:

```python
load_configuration(
    path,
    *,
    optional=False,
)
```

Its responsibilities are to:

1. Load the specified file using ConfigManager.
2. Apply the configuration to the active ActionEngine.
3. Log the configuration name and binding count.
4. Return the loaded DeckConfig.

### Optional behavior

When `optional=True`, only a missing file
is tolerated.

The implementation checks whether a ConfigLoadError
was caused by FileNotFoundError.

The method returns None in that case.

It does not ignore:

- Permission failures.
- Invalid file encoding.
- Malformed JSON.
- Unsupported schema versions.
- Invalid binding structures.
- Unknown registered action types.
- Functional parameter errors.

If the optional file does not exist, previously
active bindings remain unchanged.

This is different from applying an explicitly
empty configuration, which clears the bindings.

---

## 24. Programmatic Usage

The following examples use the existing Python
interfaces provided by Core v0.1.0.

They assume the working directory is `core/`
and the Python environment is configured.

### 24.1. Inspect a configuration

```python
from poide_core.config_manager import ConfigManager

config = ConfigManager.load(
    "config/config.example.json"
)

print(config.schema_version)
print(config.name)
print(config.binding_count)

for binding in config.bindings:
    print(
        binding.action_id,
        binding.action_type,
        binding.parameters,
    )
```

No serial device is required for this operation.

### 24.2. Create an empty configuration

```python
from poide_core.config_models import DeckConfig

config = DeckConfig(
    name="Empty Workspace"
)

assert config.binding_count == 0
```

### 24.3. Create a configuration programmatically

```python
from poide_core.action_models import ActionBinding
from poide_core.config_models import DeckConfig

config = DeckConfig(
    name="Developer Workspace",
    bindings=(
        ActionBinding(
            action_id=1,
            action_type="debug.log",
            parameters={
                "message": "Developer profile active"
            },
        ),
        ActionBinding(
            action_id=2,
            action_type="keyboard.hotkey",
            parameters={
                "keys": ["ctrl", "c"]
            },
        ),
    ),
)
```

The bindings collection is represented as a tuple.

Nested persistent parameters must still use
JSON-compatible values.

### 24.4. Save the configuration

Continuing from the previous example:

```python
from poide_core.config_manager import ConfigManager

ConfigManager.save(
    config,
    "config/developer.json",
)
```

The destination directory must already exist.

This operation replaces an existing destination file.

### 24.5. Load and apply independently

```python
from poide_core.core import PoideCore
from poide_core.config_manager import ConfigManager

core = PoideCore()

config = ConfigManager.load(
    "config/developer.json"
)

ConfigManager.apply(
    config,
    core.action_engine,
)

print(core.action_engine.list_bindings())
```

The engine now contains the configured assignments.

The serial connection has not been opened.

### 24.6. Load and apply through PoideCore

```python
from poide_core.core import PoideCore

core = PoideCore()

config = core.load_configuration(
    "config/config.example.json"
)

assert config.binding_count == 7
assert len(core.action_engine.list_bindings()) == 7
assert not core.running
assert not core.serial_manager.is_connected
```

### 24.7. Validate a profile without hardware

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
        f"Valid profile: {config.name} "
        f"({config.binding_count} bindings)"
    )
```

This performs structural and functional validation
against the standard registered actions.

It does not execute those actions or establish
serial communication.

### 24.8. Create an updated profile

```python
from dataclasses import replace

from poide_core.config_manager import ConfigManager

original = ConfigManager.load(
    "config/config.example.json"
)

updated = replace(
    original,
    name="My Updated Profile",
)

ConfigManager.save(
    updated,
    "config/updated-profile.json",
)
```

Using a separate destination preserves the
original configuration file.

The dataclasses.replace() operation itself
does not perform deep copying.

ConfigManager revalidates and copies parameter
structures during serialization.

### 24.9. Export the active bindings

```python
from poide_core.core import PoideCore
from poide_core.config_models import DeckConfig
from poide_core.config_manager import ConfigManager

core = PoideCore()

core.load_configuration(
    "config/config.example.json"
)

snapshot = DeckConfig(
    name="Exported Profile",
    bindings=core.action_engine.list_bindings(),
)

ConfigManager.save(
    snapshot,
    "config/exported-profile.json",
)
```

This creates a persistent snapshot of the
engine's current binding collection.

All active parameters must satisfy the
persistent JSON schema.

### API stability

These examples describe the interfaces available
in Core v0.1.0.

They are not a separately versioned public SDK
or a guarantee of permanent API compatibility.

---

## 25. Configuration Exception Hierarchy

The configuration subsystem defines a common
exception hierarchy.

```mermaid
classDiagram
    Exception <|-- ConfigError
    ConfigError <|-- ConfigValidationError
    ConfigError <|-- ConfigLoadError
    ConfigError <|-- ConfigSaveError
```

| Exception | Meaning |
| :--- | :--- |
| `ConfigError` | Base configuration exception |
| `ConfigValidationError` | Invalid configuration structure or functional application |
| `ConfigLoadError` | File reading, decoding or deserialization failure |
| `ConfigSaveError` | Serialization or persistent writing failure |

### Common loading errors

| Situation | Exception |
| :--- | :--- |
| File does not exist | ConfigLoadError |
| Directory supplied instead of a file | ConfigLoadError |
| File permission failure | ConfigLoadError |
| Invalid UTF-8 encoding | ConfigLoadError |
| Empty file | ConfigLoadError |
| Malformed JSON | ConfigLoadError |
| Duplicate JSON keys | ConfigValidationError |
| Unsupported numeric constants | ConfigValidationError |
| Unsupported schema version | ConfigValidationError |
| Duplicate action identifiers | ConfigValidationError |
| Missing required fields | ConfigValidationError |

### Common application and saving errors

| Situation | Exception |
| :--- | :--- |
| Unknown action type during application | ConfigValidationError |
| Invalid action-specific parameters | ConfigValidationError |
| Invalid configuration model during saving | ConfigValidationError |
| Missing destination directory | ConfigSaveError |
| File synchronization failure | ConfigSaveError |
| File replacement failure | ConfigSaveError |
| Incorrect engine instance supplied to apply() | TypeError |

The exception hierarchy covers the expected
configuration failure scenarios.

Unexpected programming errors or extreme input
conditions may produce other exceptions.

### Exception handling example

```python
from poide_core.config_manager import ConfigManager

from poide_core.config_models import (
    ConfigLoadError,
    ConfigValidationError,
)

try:
    config = ConfigManager.load(
        "config/custom.json"
    )

except ConfigLoadError as error:
    print("Unable to read configuration:", error)

except ConfigValidationError as error:
    print("Invalid configuration:", error)
```

JSON syntax errors include available line
and column information from the decoder.

---

## 26. Invalid Configuration Examples

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE software debugger">

The following examples illustrate common
configuration errors.

Each example is intentionally invalid.

<br clear="all">

### 26.1. Unsupported schema version

```json
{
    "schema_version": 2,
    "name": "Invalid Version",
    "bindings": []
}
```

Reason: only schema version 1 is supported.

### 26.2. Unknown root field

```json
{
    "schema_version": 1,
    "name": "Invalid Structure",
    "bindings": [],
    "description": "Unsupported field"
}
```

Reason: unknown root-level fields are rejected.

### 26.3. Missing binding parameter object

```json
{
    "schema_version": 1,
    "name": "Missing Parameters",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log"
        }
    ]
}
```

Reason: every binding must contain parameters.

### 26.4. Duplicate action identifiers

```json
{
    "schema_version": 1,
    "name": "Duplicate Bindings",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "First assignment"
            }
        },
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {
                "message": "Second assignment"
            }
        }
    ]
}
```

Reason: each identifier may appear only once.

### 26.5. Out-of-range identifier

```json
{
    "schema_version": 1,
    "name": "Invalid Identifier",
    "bindings": [
        {
            "action_id": 91,
            "action_type": "debug.log",
            "parameters": {
                "message": "Invalid slot"
            }
        }
    ]
}
```

Reason: the supported identifier range is 1–90.

### 26.6. Incorrect parameter container

```json
{
    "schema_version": 1,
    "name": "Invalid Parameters",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": [
                "Hello POIDE"
            ]
        }
    ]
}
```

Reason: parameters must be a JSON object,
not an array.

### 26.7. Incorrect action type whitespace

```json
{
    "schema_version": 1,
    "name": "Invalid Action Type",
    "bindings": [
        {
            "action_id": 1,
            "action_type": " debug.log ",
            "parameters": {
                "message": "Hello"
            }
        }
    ]
}
```

Reason: surrounding whitespace in action type
identifiers is not permitted.

---

## 27. Testing and Validation

The persistent configuration subsystem was
validated through manual checks, automated
tests and physical hardware acceptance testing.

### 27.1. Automated test suites

| Test file | Cases |
| :--- | ---: |
| `test_config_validation.py` | 64 |
| `test_config_manager.py` | 62 |
| `test_config_integration.py` | 41 |
| **Total** | **167** |

### 27.2. Structural validation tests

| Category | Cases |
| :--- | ---: |
| Configuration models | 2 |
| Schema versions | 6 |
| Configuration names | 6 |
| Action identifiers | 9 |
| Action types | 7 |
| JSON parameter values | 15 |
| Individual bindings | 6 |
| Complete configurations | 13 |
| **Total** | **64** |

### 27.3. Persistence tests

| Category | Cases |
| :--- | ---: |
| Serialization | 13 |
| JSON loading | 25 |
| Configuration saving | 10 |
| Invalid configurations | 6 |
| Filesystem errors | 7 |
| Maximum capacity | 1 |
| **Total** | **62** |

### 27.4. Integration tests

| Category | Cases |
| :--- | ---: |
| Complete engine binding replacement | 7 |
| ConfigManager application | 11 |
| PoideCore configuration loading | 7 |
| CLI integration | 15 |
| Complete logical pipeline | 1 |
| **Total** | **41** |

### 27.5. Run configuration tests

From the `core/` directory:

```powershell
python -m pip install -r requirements-dev.txt
```

Run the three configuration suites:

```powershell
python -m pytest tests/test_config_validation.py tests/test_config_manager.py tests/test_config_integration.py -q
```

The recorded suite contains 167 cases.

### Complete regression

```powershell
python -m pytest -q
```

Recorded final Phase 03 result:

```text
680 passed in 1.49s
```

Validation date: November 30, 2026.

### 27.6. Physical acceptance

The final configuration milestone completed
25 out of 25 physical acceptance checks,
as reported by the project maintainer.

| Group | Passed |
| :--- | ---: |
| Initialization | 4/4 |
| Action execution | 8/8 |
| Navigation | 4/4 |
| Persistence and execution modes | 6/6 |
| Recovery | 3/3 |
| **Total** | **25/25** |

These checks included loading the public
template, executing configured actions,
modifying persistent assignments, rejecting
invalid configurations and recovering through
a new connection session.

### 27.7. Validation scope

The milestone also recorded 154 successful
manual checks and one non-applicable check.

The results correspond to the maintainer's
development and validation environment.

They do not establish independent certification,
complete code coverage or formal performance
guarantees.

---

## 28. Configuration Verification Checklist

The following checklist is intended for users
and contributors verifying their own profiles.

### Document verification

- [ ] File is valid JSON.
- [ ] File uses UTF-8 without a BOM.
- [ ] Schema version is the integer 1.
- [ ] Configuration name is not empty.
- [ ] All required root fields are present.
- [ ] No unsupported root fields are included.
- [ ] Every action ID is between 1 and 90.
- [ ] No action identifiers are duplicated.
- [ ] No JSON object keys are duplicated.
- [ ] Every parameters field is an object.

### Functional verification

- [ ] All action types are registered.
- [ ] Keyboard identifiers are supported.
- [ ] Executables are installed and resolvable.
- [ ] Executable arguments are valid.
- [ ] Browser URLs use HTTP or HTTPS.
- [ ] All configured assignments are expected.

### Runtime verification

- [ ] The selected configuration loads successfully.
- [ ] Expected actions execute on the correct pages.
- [ ] Unassigned identifiers produce no desktop action.
- [ ] Configuration changes take effect after restart.
- [ ] Demonstration modes ignore persistent assignments.
- [ ] Important configuration files are backed up.

These are proposed verification steps,
not pre-completed acceptance records.

---

## 29. Troubleshooting

### Common configuration problems

| Symptom | Suggested check |
| :--- | :--- |
| Configuration file not found | Verify the path and working directory |
| JSON decoding failure | Check commas, braces and quotation marks |
| Encoding error | Save as UTF-8 without a BOM |
| Unsupported schema version | Verify schema_version is the integer 1 |
| Empty configuration name | Supply a non-empty name |
| Duplicate action identifier | Assign each identifier only once |
| Duplicate JSON key | Remove repeated object keys |
| Unknown action type | Verify the registered identifier and spelling |
| Invalid action parameters | Review action-specific requirements |
| Executable not found | Verify the installation and executable path |
| Changes not applied | Save the file and restart Core |
| Existing bindings disappear | Configuration application replaces all bindings |
| Default profile not loaded | Verify the expected config.json location |
| Configuration save fails | Check destination directory and permissions |

### Inspect JSON syntax

Python provides a basic JSON inspection tool:

```powershell
python -m json.tool config/config.json
```

This can help identify malformed JSON.

However, it does not enforce the POIDE Deck
configuration schema or detect every condition
rejected by ConfigManager.

Use ConfigManager or PoideCore for authoritative
configuration validation within the current Core
implementation.

### Separate hardware from configuration problems

If an invalid personal configuration prevents
Core from starting, use:

```powershell
python main.py --demo
```

The diagnostic demonstration ignores the
default persistent configuration.

If the demonstration succeeds, review the
personal profile and its assigned actions.

---

## 30. Security Considerations

Configuration validation does not guarantee
that a configuration is trustworthy.

A valid profile can define actions that launch
applications, send keyboard input and open
websites.

Only use configurations that you created
or reviewed.

### Recommended practices

- Review every binding before loading shared profiles.
- Prefer trusted absolute executable paths.
- Verify executable arguments.
- Review configured website addresses.
- Test keyboard actions in a controlled application.
- Keep the PyAutoGUI failsafe mechanism enabled.
- Avoid unnecessary administrative privileges.
- Do not include passwords or access tokens in profiles.
- Do not publish private executable or document paths.
- Review personal and custom configuration files before
  adding them to version control.

### Application launching

Application launchers use:

```python
shell=False
```

This avoids implicit shell interpretation by
the subprocess launcher.

It does not prevent a configuration from explicitly
launching a command interpreter or another powerful
executable.

Executable resolution by name depends on the
host operating system's search behavior.

### Configuration protection

The current configuration files are:

- Unencrypted.
- Unsigned.
- Human-readable.
- Accessible according to local filesystem permissions.

The project does not implement a secure credential
store or configuration authenticity verification.

The configuration system is not an execution sandbox.

---

## 31. Configuration Limitations

The persistent configuration subsystem currently
has the following limitations:

| Area | Limitation |
| :--- | :--- |
| Schema | Only version 1 supported |
| Migration | No automatic migration |
| Schema definition | No separate JSON Schema file |
| Editing | Manual JSON editing or Python interfaces |
| Graphical editing | Not implemented |
| Profile switching | No interactive runtime profile selector |
| Reload | No automatic configuration reload |
| Persistence | No concurrent writer coordination |
| Backup | No automatic historical backups |
| File size | No explicit JSON document size limit |
| Nesting | No explicit application-defined depth limit |
| Metadata | File metadata preservation is not guaranteed |
| Security | No encryption or signing |
| Execution | No action sandbox |

Certain extreme inputs involving recursive
structures, custom Python objects or encoding
may require additional exception-handling
hardening.

Atomic replacement does not guarantee absolute
durability under every filesystem or power-loss
condition.

The standard CLI does not currently provide
commands for creating, editing or saving profiles.

Programmatic saving is available through
ConfigManager.save().

---

## 32. Future Integration with POIDE Deck Studio

POIDE Deck Studio is planned as the graphical
configuration interface introduced during Phase 04.

The current configuration subsystem provides
reusable capabilities for that future interface.

```mermaid
flowchart TD
    subgraph Studio["POIDE Deck Studio - Planned"]
        UI[Graphical Interface]
        EDITOR[Action Editor]
        PROFILES[Profile Management]

        UI --> EDITOR
        UI --> PROFILES
    end

    EDITOR -.-> DC[DeckConfig]
    PROFILES -.-> CM[ConfigManager]

    DC --> CM
    CM --> AE[ActionEngine]
    CM --> FILE[JSON Configuration]
```

The dotted relationships represent potential
future integration points.

### Existing foundations

| Planned capability | Existing component |
| :--- | :--- |
| Profile representation | DeckConfig |
| Action assignment | ActionBinding |
| Document validation | ConfigManager |
| Functional validation | ActionEngine |
| Configuration loading | ConfigManager.load() |
| Configuration saving | ConfigManager.save() |
| Configuration application | ConfigManager.apply() |
| Active assignment inspection | ActionEngine.list_bindings() |

Future graphical development may require
additional interfaces for:

- Editing state management.
- User-facing validation feedback.
- Unsaved change detection.
- Profile selection and lifecycle.
- Coordination between saving and application.
- Thread-safe interaction with the listening loop.

These are architectural considerations,
not implemented features or additional
official roadmap commitments.

---

## 33. Development Status

Milestone 03.07 — Persistent JSON Configuration
is functionally complete.

The subsystem provides:

- [x] Versioned configuration format.
- [x] Configuration data models.
- [x] Structural validation.
- [x] Strict JSON decoding.
- [x] Configuration serialization.
- [x] Atomic file replacement.
- [x] Complete binding replacement.
- [x] Functional action validation.
- [x] Integration with PoideCore.
- [x] CLI configuration selection.
- [x] Public example configuration.
- [x] Automated configuration tests.
- [x] Physical hardware acceptance.

This capability was implemented without modifying
firmware v0.4 or introducing new external dependencies.

It completes the seven official functional
milestones of Phase 03 — POIDE Deck Core.

---

## 34. AI-Assisted Development

Artificial intelligence tools were used to assist
with configuration architecture, implementation,
validation design, test generation, technical
explanations and documentation.

The project maintainer approved the architectural
decisions, integrated the implementation and performed
local software and physical hardware validation.

AI assistance does not constitute independent
certification of quality, security or authorship.

See the [AI Usage Declaration](../AI-USAGE.md)
for additional information.

---

## 35. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [Getting Started](getting-started.md) | Installation and initial configuration |
| [Core Architecture](core-architecture.md) | Internal software design |
| [Serial Protocol](serial-protocol.md) | Physical action identifiers and events |
| [Example Configuration](../core/config/config.example.json) | Public configuration template |
| [Changelog](../CHANGELOG.md) | Development history |
| [AI Usage Declaration](../AI-USAGE.md) | AI-assisted development transparency |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |

The configuration subsystem is part of the
POIDE Deck Core source code distributed under
the project's [MIT License](../LICENSE), subject
to applicable licensing conditions and available
contributor rights.

---

<div align="center">

  <img src="../assets/mascot/deck-user.png"
       width="180"
       alt="POIDE mascot using the Deck">

  <p>
    <strong>
      Your device. Your configuration. Your workflow.
    </strong>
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
