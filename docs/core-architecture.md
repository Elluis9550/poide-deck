
# POIDE Deck — Core Architecture

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Architecture-Modular_Monolith-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.11-E5BA99?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Tests-680_Passed-2E7D32?style=for-the-badge">

  <p><strong>Software architecture and engineering reference</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="serial-protocol.md">Serial Protocol</a>
  </p>

</div>

---

## 1. Purpose and Scope

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="POIDE software developer">

This document describes the software architecture
of POIDE Deck Core v0.1.0 following the completion
of Phase 03.

Its purpose is to explain the responsibilities,
relationships, contracts and architectural decisions
underlying the desktop automation engine.

It is intended for developers, contributors and
students interested in understanding, maintaining
or extending POIDE Deck Core.

The architecture described here represents the
implementation completed during Phase 03, rather
than a proposed future design.

POIDE Deck Studio is discussed only as a planned
consumer of the underlying Core capabilities.

<br clear="all">

| Property | Value |
| :--- | :--- |
| Component | POIDE Deck Core |
| Version | 0.1.0 |
| Development phase | Phase 03 |
| Reference firmware | v0.4 |
| Programming language | Python |
| Validated interpreter | Python 3.11.9 |
| Validated platform | Windows 11 |
| Architectural style | Modular monolith |
| Processing model | Synchronous, event-driven |
| Persistence | Local JSON files |
| User interface | Command-line interface |
| Development status | Functionally complete within Phase 03 |

---

## 2. Architectural Objectives

The architecture was developed around the following
objectives:

- Separate physical input detection from desktop
  action execution.
- Preserve compatibility with the existing ESP32
  firmware and serial protocol.
- Interpret serial messages as structured events.
- Validate inputs before executing configured actions.
- Separate action implementations from execution logic.
- Support independent and configurable action assignments.
- Persist user configurations across application sessions.
- Provide components that can be tested independently.
- Reduce unnecessary external dependencies.
- Establish a foundation for future graphical interfaces.

The initial implementation deliberately favors
simplicity, testability and clear responsibilities
over distributed processing or advanced runtime
infrastructure.

---

## 3. Architectural Style

### 3.1. Modular monolith

POIDE Deck Core is implemented as a modular
monolithic desktop application.

Its components execute within a single Python
application process while maintaining distinct
responsibilities through modules and classes.

The current architecture does not require:

- A web server.
- A database server.
- Containers.
- Distributed services.
- A message broker.
- A remote configuration service.
- A network API.
- A graphical desktop framework.

External applications launched by Core may execute
in separate operating system processes.

These applications are external effects of action
execution and do not make Core a distributed system.

### 3.2. Event-driven processing

The physical controller generates events when
mechanical switches are pressed or navigation
state changes.

Core receives these events and determines the
appropriate application behavior.

Event-driven describes the processing model.

The implementation does not provide an asynchronous
event bus, message queue or publish-subscribe
infrastructure.

### 3.3. Synchronous execution

Events are processed sequentially.

When a configured action is executed, the current
processing flow waits for the action implementation
to return or raise an exception.

This reduces coordination complexity and makes
execution behavior easier to inspect and test.

However, a slow action may delay subsequent
serial event processing.

No concurrent action executor or worker pool
is currently implemented.

### 3.4. Local-first operation

Core stores action assignments in local JSON files.

Serial communication, configuration loading,
keyboard automation and local application launching
do not require a remote service.

Individual configured actions may depend on
Internet connectivity or external applications.

---

## 4. System Context

POIDE Deck consists of three architectural areas:

1. Physical hardware and embedded firmware.
2. Desktop automation software.
3. Host operating system and external applications.

```mermaid
flowchart LR
    User[User] --> Device[POIDE Deck Hardware]

    subgraph Embedded["Embedded System"]
        Device --> Firmware[ESP32 Firmware v0.4]
    end

    Firmware --> Serial[USB Serial]

    subgraph Desktop["Desktop System"]
        Serial --> Core[POIDE Deck Core v0.1.0]
        Config[Local JSON Configuration] --> Core
    end

    Core --> OS[Host Operating System]
    OS --> Apps[Desktop Applications]
    OS --> Browser[Web Browser]
```

The embedded system detects physical interactions.

The desktop system interprets those interactions
and executes user-configured behaviors.

The operating system provides the environment
in which those behaviors are performed.

The firmware does not receive confirmation of
desktop action execution.

---

## 5. Architectural Layers

The following layers describe the logical
organization of POIDE Deck Core.

They do not represent separately deployed services.

| Layer | Components | Responsibility |
| :--- | :--- | :--- |
| Entry point | `main.py` | CLI arguments and application startup |
| Orchestration | `PoideCore` | Lifecycle and event coordination |
| Transport | `SerialManager` | Device detection and serial reception |
| Interpretation | `EventParser` | Protocol parsing and validation |
| Event models | `events.py` | Structured representation of device events |
| Execution | `ActionEngine` | Action registration, binding and execution |
| Action contract | `BaseAction` | Common interface for executable behaviors |
| Concrete actions | `actions/` | Keyboard, launcher and diagnostic behavior |
| Configuration | `ConfigManager` | Validation, loading, saving and application |
| Configuration models | `DeckConfig` | Persistent configuration representation |
| Result models | `ActionResult`, `ActionStatus` | Execution outcomes |

These components communicate through Python
objects and method calls.

The architecture avoids unnecessary serialization
between internal components.

JSON is used for persistence rather than
internal event transport.

---

## 6. Component Architecture

```mermaid
flowchart TD
    CLI[main.py]

    subgraph Core["POIDE Deck Core"]
        PC[PoideCore]

        SM[SerialManager]
        EP[EventParser]
        AE[ActionEngine]
        CM[ConfigManager]

        EM[Event Models]
        AM[Action Models]
        DM[Configuration Models]

        BA[BaseAction]

        DBG[DebugAction]
        KP[KeyPressAction]
        HK[HotkeyAction]
        AL[ApplicationLaunchAction]
        BL[BrowserLaunchAction]

        PC --> SM
        PC --> EP
        PC --> AE
        PC --> CM

        EP --> EM
        AE --> EM
        AE --> AM
        AE --> BA

        CM --> DM
        CM --> AM
        CM --> AE

        DM --> AM

        DBG -.-> BA
        KP -.-> BA
        HK -.-> BA
        AL -.-> BA
        BL -.-> BA

        PC --> DBG
        PC --> KP
        PC --> HK
        PC --> AL
        PC --> BL
    end

    CLI --> PC

    SM --> PYSerial[PySerial]

    KP --> PYAutoGUI[PyAutoGUI]
    HK --> PYAutoGUI

    AL --> Process[subprocess]
    BL --> Browser[webbrowser]
    DBG --> Logging[logging]

    CM --> Files[Local JSON Files]
```

This diagram represents component usage and
contract relationships.

It is a logical architectural view, not an
exhaustive Python import graph.

---

## 7. Source Code Organization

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
│   ├── test_action_engine.py
│   ├── test_action_integration.py
│   ├── test_actions.py
│   ├── test_config_integration.py
│   ├── test_config_manager.py
│   ├── test_config_validation.py
│   ├── test_core.py
│   ├── test_event_integration.py
│   ├── test_event_parser.py
│   ├── test_keyboard_actions.py
│   ├── test_keyboard_integration.py
│   ├── test_launcher_actions.py
│   ├── test_launcher_integration.py
│   └── test_serial_manager.py
├── main.py
├── README.md
├── README.es.md
├── requirements.txt
└── requirements-dev.txt
```

The public source structure excludes local virtual
environments, generated caches and the default
personal configuration.

### Package responsibilities

| Module | Responsibility |
| :--- | :--- |
| `poide_core/__init__.py` | Package metadata and version |
| `core.py` | Application orchestration |
| `serial_manager.py` | Serial transport |
| `events.py` | Event data models |
| `event_parser.py` | Protocol interpretation |
| `action_models.py` | Action bindings and execution results |
| `action_engine.py` | Action registry and execution |
| `config_models.py` | Configuration models and exceptions |
| `config_manager.py` | Configuration management |
| `actions/base.py` | Abstract action contract |
| `actions/debug.py` | Diagnostic action implementation |
| `actions/keyboard.py` | Keyboard action implementations |
| `actions/launcher.py` | Application and browser launchers |

---

## 8. Application Entry Point

Source:

[`core/main.py`](../core/main.py)

The application entry point is responsible for
starting Core as a command-line application.

It uses Python's `argparse` module to interpret
execution arguments.

Its responsibilities include:

- Command-line argument definition.
- Argument validation.
- Logging configuration.
- PoideCore instantiation.
- Selection of configuration or demonstration mode.
- Application startup.
- Execution of the main listening loop.
- Application-level exception handling.
- Controlled shutdown.
- Process exit status.

The entry point does not directly parse
firmware messages or execute individual
keyboard shortcuts.

Those responsibilities are delegated to
the corresponding Core components.

### 8.1. Startup flow

```mermaid
flowchart TD
    A[Application Entry Point] --> B[Parse CLI Arguments]
    B --> C[Configure Logging]
    C --> D[Instantiate PoideCore]
    D --> E{Execution Mode}

    E -->|Demo| F[Configure Temporary Bindings]
    E -->|Custom JSON| G[Load Explicit Configuration]
    E -->|Default| H[Load Optional Default Configuration]

    F --> I{Configuration Successful?}
    G --> I
    H --> I

    I -->|No| J[Report Error]
    I -->|Yes| K[Start Core]

    K --> L[Run Listening Loop]
    L --> M[Select and Connect Serial Port]
    M --> N[Process Incoming Events]

    J --> O[Cleanup]
    N -->|Shutdown or Error| O

    O --> P[Application Exit]
```

The diagram summarizes the normal application
control flow and handled runtime failures.

Invalid command-line arguments are rejected
by argparse before Core is instantiated.

### 8.2. Configuration precedence

| Execution mode | Configuration source |
| :--- | :--- |
| `--demo` | Temporary diagnostic bindings |
| `--demo-keyboard` | Temporary keyboard bindings |
| `--demo-launcher` | Temporary launcher bindings |
| `--config PATH` | Explicit JSON file |
| No configuration argument | Optional default JSON file |

The demonstration modes and explicit configuration
argument are mutually exclusive.

The default configuration path is resolved relative
to the location of `main.py`.

A custom relative configuration path is resolved
according to the process working directory.

### 8.3. Startup validation

The selected configuration is loaded and applied
before the serial listening session begins.

An invalid persistent configuration prevents
normal startup.

A missing default configuration is tolerated.

A missing explicitly requested configuration
is not tolerated.

---

## 9. Application Orchestration — PoideCore

Source:

[`core/poide_core/core.py`](../core/poide_core/core.py)

PoideCore is the central application coordinator.

It combines the transport, event interpretation,
configuration and action execution components.

### 9.1. Composition

A new PoideCore instance contains:

- A SerialManager instance.
- An EventParser instance.
- An ActionEngine instance.
- A runtime state flag.

It registers the built-in action implementations
during initialization.

A newly created instance does not automatically
assign actions to physical identifiers.

The registry contains available action types.

Bindings are introduced through configuration
or demonstration methods.

### 9.2. Principal interface

| Method | Responsibility |
| :--- | :--- |
| `start()` | Initialize the logical running state |
| `run()` | Select a port, connect and process serial events |
| `stop()` | Stop processing and release serial resources |
| `select_port()` | Resolve the serial port to use |
| `handle_event()` | Classify, log and dispatch events |
| `load_configuration()` | Load and apply persistent configuration |
| `configure_demo_actions()` | Configure temporary diagnostic bindings |
| `configure_keyboard_demo()` | Configure temporary keyboard bindings |
| `configure_launcher_demo()` | Configure temporary launcher bindings |

### 9.3. Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Initialized

    Initialized --> Configured: Optional configuration or demo

    Initialized --> Running: start
    Configured --> Running: start

    Running --> Listening: run and connect
    Running --> Stopped: No device or handled error

    Listening --> Listening: Receive and process events
    Listening --> Stopped: stop and cleanup

    Stopped --> Running: start
    Stopped --> [*]
```

This is a conceptual lifecycle diagram.

The implementation does not contain a dedicated
state-machine framework or an enumeration for
all the illustrated states.

The running flag and serial connection state
are maintained separately.

Calling `start()` does not itself establish
the serial connection.

Configuration can be loaded without calling
`start()` or `run()`.

### 9.4. Runtime coordination

During a normal listening session, PoideCore:

1. Obtains a complete message from SerialManager.
2. Passes the message to EventParser.
3. Receives a structured event.
4. Logs the event according to its classification.
5. Dispatches valid ActionEvent objects to ActionEngine.
6. Logs the resulting execution outcome.
7. Continues processing subsequent messages.

If no complete message is available, the listening
loop waits approximately 10 ms before continuing.

This idle delay is not a guaranteed event
processing latency.

---

## 10. Serial Transport Layer

Source:

[`core/poide_core/serial_manager.py`](../core/poide_core/serial_manager.py)

SerialManager isolates serial communication
details from protocol interpretation.

It uses PySerial to enumerate ports, establish
connections and receive incoming bytes.

### 10.1. Responsibilities

- Serial port enumeration.
- Supported candidate detection.
- Connection establishment.
- Non-blocking serial reception.
- Fragmented message assembly.
- Complete line extraction.
- Text decoding.
- Basic receive buffer overflow protection.
- Connection cleanup.

### 10.2. Transport configuration

| Parameter | Value |
| :--- | :--- |
| Baud rate | 115200 |
| Serial format | 8N1 |
| Read timeout | 0 seconds |
| Receive buffer | Bytearray |
| Reference buffer threshold | 4096 bytes |
| Message delimiter | LF |
| Text decoding | UTF-8 with replacement handling |
| Reference USB VID | `0x10C4` |
| Reference USB PID | `0xEA60` |

### 10.3. Transport boundary

SerialManager produces complete decoded messages.

It does not determine whether a message is a
valid ACTION, PAGE or navigation event.

It does not know the configuration assignments
associated with the received messages.

This separation makes it possible to test message
reception independently of protocol interpretation
and desktop automation.

### 10.4. Buffer limitations

The current implementation provides basic overflow
protection for unfinished buffered messages.

The threshold does not guarantee a strict maximum
length for every complete newline-terminated message.

No comprehensive resource exhaustion protection
is currently implemented.

### 10.5. Connection limitations

The current implementation does not authenticate
serial devices or automatically reconnect after
physical disconnection.

The local connection state does not guarantee
that the device remains responsive.

For detailed transport behavior and message formats,
see the [Serial Protocol Documentation](serial-protocol.md).

---

## 11. Event Interpretation Layer

Source:

[`core/poide_core/event_parser.py`](../core/poide_core/event_parser.py)

EventParser transforms complete decoded messages
into structured event objects.

It uses regular expressions and semantic validation
to interpret the firmware protocol.

### 11.1. Parsing contract

```python
parse(message: str) -> DeckEvent
```

A valid serial action message:

```text
[ACTION] ID: 07 | PAGE: 2 | SW: 1
```

Produces the structured representation:

```python
ActionEvent(
    action_id=7,
    page=2,
    switch=1,
)
```

The parser does not communicate directly with
PySerial or the operating system.

It does not execute configured actions.

### 11.2. Validation responsibilities

The parser verifies:

- Supported message categories.
- Expected message syntax.
- Required field formats.
- Valid action identifiers.
- Valid page and switch ranges.
- Mathematical consistency between action fields.
- Consistency between decimal and binary page values.
- Supported navigation directions and system status.

The action identifier must satisfy:

```text
Action ID = (Page - 1) * 6 + Switch
```

### 11.3. Stateless interpretation

EventParser validates each message independently.

It does not maintain an authoritative host-side
navigation state.

It does not verify that an action event follows
a previous navigation event or READY message.

This design permits interpretation when Core
connects to an already running device.

It also means that temporal consistency,
event ordering verification and replay protection
are outside the current parser scope.

### 11.4. Invalid and unknown messages

Malformed messages in recognized categories are
represented using InvalidEvent.

Unrecognized messages are represented using
UnknownEvent.

Neither event type is eligible for action execution.

This allows unexpected serial input to be classified
and logged without interpreting it as an executable
instruction.

---

## 12. Event Domain Models

Source:

[`core/poide_core/events.py`](../core/poide_core/events.py)

Event models provide an explicit representation
of information received from the firmware.

The current implementation defines eight
structured event types.

| Model | Attributes | Purpose |
| :--- | :--- | :--- |
| `ActionEvent` | action_id, page, switch | Physical action input |
| `NavigationEvent` | direction | Navigation direction |
| `PageEvent` | page, total_pages, binary | Active page information |
| `SystemEvent` | status | Firmware readiness |
| `FirmwareEvent` | version | Firmware identification |
| `DiagnosticEvent` | category, message | Diagnostic information |
| `UnknownEvent` | raw | Unrecognized message |
| `InvalidEvent` | raw, reason | Malformed or inconsistent message |

Additional types:

- `EventType`: event category enumeration.
- `NavigationDirection`: NEXT and PREV enumeration.
- `DeckEvent`: union of supported event models.

### 12.1. Event model relationships

```mermaid
classDiagram
    class ActionEvent {
        +int action_id
        +int page
        +int switch
    }

    class NavigationEvent {
        +NavigationDirection direction
    }

    class PageEvent {
        +int page
        +int total_pages
        +str binary
    }

    class SystemEvent {
        +str status
    }

    class FirmwareEvent {
        +str version
    }

    class DiagnosticEvent {
        +str category
        +str message
    }

    class UnknownEvent {
        +str raw
    }

    class InvalidEvent {
        +str raw
        +str reason
    }

    class DeckEvent {
        <<type alias>>
    }

    DeckEvent ..> ActionEvent
    DeckEvent ..> NavigationEvent
    DeckEvent ..> PageEvent
    DeckEvent ..> SystemEvent
    DeckEvent ..> FirmwareEvent
    DeckEvent ..> DiagnosticEvent
    DeckEvent ..> UnknownEvent
    DeckEvent ..> InvalidEvent
```

DeckEvent is a union type alias.

It is not a shared runtime superclass inherited
by the concrete event dataclasses.

### 12.2. Immutability

The event classes are implemented using frozen
dataclasses.

This prevents ordinary modification of their
attributes after construction.

Frozen dataclasses do not automatically enforce
runtime type annotations or semantic correctness.

A manually constructed ActionEvent may still
contain invalid values.

Consequently, the execution layer performs
additional validation before dispatching actions.

---

## 13. Action Execution Engine

Source:

[`core/poide_core/action_engine.py`](../core/poide_core/action_engine.py)

ActionEngine is responsible for managing executable
action implementations and their associations
with physical action identifiers.

It operates independently of the serial protocol
transport and JSON file representation.

### 13.1. Action registry

The action registry maps action type identifiers
to concrete BaseAction implementations.

Conceptual representation:

```text
Action Registry
├── application.launch → ApplicationLaunchAction
├── browser.open       → BrowserLaunchAction
├── debug.log          → DebugAction
├── keyboard.hotkey    → HotkeyAction
└── keyboard.press     → KeyPressAction
```

Action types must be registered explicitly.

Duplicate registrations are rejected.

Registration makes an implementation available
for configuration but does not assign it to
a physical switch.

### 13.2. Action bindings

A binding associates an action identifier with
a registered action type and its parameters.

For example:

```text
Action ID: 1
Action Type: keyboard.hotkey
Parameters: {"keys": ["ctrl", "c"]}
```

The engine maintains action bindings separately
from registered implementations.

Multiple identifiers may reference the same
action type with different parameters.

A single identifier may have only one active
binding at a time.

### 13.3. Registry and binding separation

```mermaid
flowchart LR
    A1[Action ID 01] --> T1[keyboard.hotkey]
    A2[Action ID 02] --> T1
    A3[Action ID 03] --> T2[application.launch]
    A4[Action ID 04] --> T3[browser.open]
    A90[Action ID 90] --> T4[debug.log]

    T1 --> I1[HotkeyAction]
    T2 --> I2[ApplicationLaunchAction]
    T3 --> I3[BrowserLaunchAction]
    T4 --> I4[DebugAction]
```

The illustrated bindings are examples.

They do not represent the default state of
a newly instantiated ActionEngine.

### 13.4. Principal interface

| Method | Responsibility |
| :--- | :--- |
| `register_action()` | Register a concrete action implementation |
| `get_action()` | Retrieve a registered implementation |
| `list_actions()` | List registered action types |
| `bind_action()` | Create or replace an individual binding |
| `get_binding()` | Retrieve an action binding |
| `list_bindings()` | Retrieve the active bindings |
| `unbind_action()` | Remove an individual binding |
| `replace_bindings()` | Validate and replace all active bindings |
| `execute()` | Validate an event and execute its binding |

### 13.5. Binding validation

Before accepting a binding, ActionEngine checks:

- The supplied binding model.
- The action identifier type and range.
- The action type identifier.
- The existence of a registered implementation.
- The parameter mapping.
- Action-specific parameter validation.

The engine creates defensive copies of
action parameters before storing bindings.

### 13.6. Execution flow

```mermaid
flowchart TD
    A[Receive ActionEvent] --> B{Valid Event?}

    B -->|No| C[INVALID_EVENT]
    B -->|Yes| D{Binding Exists?}

    D -->|No| E[UNASSIGNED]
    D -->|Yes| F{Action Registered?}

    F -->|No| G[UNKNOWN_ACTION]
    F -->|Yes| H[Validate Parameters]

    H -->|Expected validation error| I[INVALID_PARAMETERS]
    H -->|Unexpected error| J[EXECUTION_ERROR]
    H -->|Valid| K[Execute Action]

    K -->|Exception| J
    K -->|Completed| L[SUCCESS]

    C --> M[ActionResult]
    E --> M
    G --> M
    I --> M
    J --> M
    L --> M
```

The execution flow validates event types and
semantic consistency independently of EventParser.

Parameters are validated again before execution.

The current concrete actions may also perform
their own validation within execute().

### 13.7. Synchronous execution boundary

ActionEngine invokes concrete actions directly.

It does not provide:

- A background job queue.
- Parallel action execution.
- Individual action timeouts.
- Action cancellation.
- Automatic execution retries.
- Rollback of external operating system effects.

The current model favors deterministic control
flow and explicit execution results.

---

## 14. Action Contract

Source:

[`core/poide_core/actions/base.py`](../core/poide_core/actions/base.py)

BaseAction defines a common contract that all
concrete action implementations must satisfy.

The contract is implemented using Python's
abstract base class mechanism.

### 14.1. Interface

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

### 14.2. Contract responsibilities

| Member | Responsibility |
| :--- | :--- |
| `action_type` | Identify the action implementation |
| `validate()` | Verify action-specific parameters |
| `execute()` | Perform the concrete behavior |

A concrete implementation must supply all
required abstract members.

### 14.3. Validation contract

Validation should reject unsupported parameter
structures and values.

The built-in implementations use exceptions
such as ValueError and TypeError to report
expected validation failures.

Validation must not automatically perform
the configured action.

It may inspect local system resources where
required, such as checking whether an executable
can be resolved.

### 14.4. Execution contract

The execute() method performs the actual behavior.

Concrete action implementations do not need to
manage physical action identifiers or navigation pages.

ActionEngine is responsible for resolving those
associations.

Expected action results are represented by
ActionEngine rather than returned directly
from concrete actions.

---

## 15. Concrete Action Implementations

```mermaid
classDiagram
    class BaseAction {
        <<abstract>>
        +action_type
        +validate(parameters)
        +execute(parameters)
    }

    class DebugAction
    class KeyPressAction
    class HotkeyAction
    class ApplicationLaunchAction
    class BrowserLaunchAction

    BaseAction <|-- DebugAction
    BaseAction <|-- KeyPressAction
    BaseAction <|-- HotkeyAction
    BaseAction <|-- ApplicationLaunchAction
    BaseAction <|-- BrowserLaunchAction
```

| Implementation | Action type | External behavior |
| :--- | :--- | :--- |
| `DebugAction` | `debug.log` | Application logging |
| `KeyPressAction` | `keyboard.press` | PyAutoGUI key press |
| `HotkeyAction` | `keyboard.hotkey` | PyAutoGUI key combination |
| `ApplicationLaunchAction` | `application.launch` | Operating system process launch |
| `BrowserLaunchAction` | `browser.open` | Default browser opening |

### 15.1. Diagnostic actions

Source:

[`core/poide_core/actions/debug.py`](../core/poide_core/actions/debug.py)

DebugAction provides a logging-based implementation.

It was introduced as the first concrete action to
validate the execution architecture without requiring
keyboard input or external application launching.

### 15.2. Keyboard actions

Source:

[`core/poide_core/actions/keyboard.py`](../core/poide_core/actions/keyboard.py)

Keyboard actions use PyAutoGUI.

The implementation separates individual key
presses from multi-key combinations.

Key identifiers are normalized and validated
before use.

PyAutoGUI's failsafe mechanism remains enabled.

Its failsafe does not constitute a global
emergency stop for every Core action type.

### 15.3. Application and browser actions

Source:

[`core/poide_core/actions/launcher.py`](../core/poide_core/actions/launcher.py)

ApplicationLaunchAction resolves and launches
supported Windows executables.

It uses `subprocess.Popen()` with `shell=False`.

BrowserLaunchAction validates and opens
HTTP or HTTPS URLs using Python's `webbrowser`
module.

Neither implementation requires changes to
the serial protocol.

### 15.4. External effects

The action implementations operate within
the host operating system environment.

Their success may depend on:

- Installed applications.
- Executable availability.
- Operating system permissions.
- Active application focus.
- Keyboard layout.
- Browser configuration.
- External resource availability.

Core does not provide an isolated execution sandbox.

---

## 16. Action Data Models

Source:

[`core/poide_core/action_models.py`](../core/poide_core/action_models.py)

The execution layer defines three principal
data models.

### 16.1. ActionBinding

ActionBinding represents an association between
a physical identifier and an executable behavior.

| Field | Type |
| :--- | :--- |
| `action_id` | int |
| `action_type` | str |
| `parameters` | Mapping[str, Any] |

The parameters field uses a separate default
mapping for each model instance.

ActionBinding is implemented as a frozen
dataclass.

Its nested parameters are not inherently
deeply immutable.

### 16.2. ActionStatus

ActionStatus provides a structured enumeration
of execution outcomes.

| Enum member | Meaning |
| :--- | :--- |
| `SUCCESS` | Action implementation completed without exception |
| `UNASSIGNED` | Identifier has no configured binding |
| `UNKNOWN_ACTION` | Required implementation is not registered |
| `INVALID_PARAMETERS` | Parameters failed expected validation |
| `EXECUTION_ERROR` | Unexpected validation or execution failure |
| `INVALID_EVENT` | Supplied event is invalid |

The enumeration members use uppercase Python
identifiers with lowercase string values.

### 16.3. ActionResult

ActionResult represents the outcome of an
execution attempt.

| Field | Type |
| :--- | :--- |
| `action_id` | int or None |
| `status` | ActionStatus |
| `message` | str |
| `action_type` | str or None |

It also exposes a `success` property that
indicates whether the status is SUCCESS.

An invalid event may produce a result
without a usable action identifier.

### 16.4. Result semantics

SUCCESS means that the action implementation
completed without raising an exception.

It does not guarantee independent confirmation
of every external effect.

For example:

- Launching an executable does not guarantee
  successful completion of that application.
- Opening a browser does not guarantee that
  a website loads successfully.
- Sending keyboard input does not guarantee
  that the focused application performs
  the expected operation.

---

## 17. Configuration Architecture

Source:

[`core/poide_core/config_manager.py`](../core/poide_core/config_manager.py)

Persistent configuration was introduced during
milestone 03.07.

It separates user-defined action assignments
from the application source code.

### 17.1. Configuration design

The configuration subsystem provides three
independent operations:

| Operation | Responsibility |
| :--- | :--- |
| `load()` | Convert a JSON file into a validated configuration model |
| `save()` | Serialize a configuration model into a JSON file |
| `apply()` | Apply a validated configuration to ActionEngine |

Loading a configuration does not automatically
apply its bindings to an engine.

Saving a configuration does not activate it.

Applying a configuration does not save it.

None of these operations automatically executes
the configured actions.

### 17.2. Configuration data flow

```mermaid
flowchart LR
    FILE[JSON File] -->|load| CM[ConfigManager]
    CM --> MODEL[DeckConfig]

    MODEL -->|save| CM
    CM --> FILE

    MODEL -->|apply| AE[ActionEngine]
    AE --> BINDINGS[Active Bindings]
```

Configuration persistence and runtime binding
management remain separate responsibilities.

### 17.3. Configuration schema

The current schema version is 1.

A configuration contains:

```json
{
    "schema_version": 1,
    "name": "My POIDE Workspace",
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

The format supports zero to 90 unique bindings.

Unassigned identifiers do not require explicit
entries in the configuration file.

### 17.4. Structural validation

ConfigManager validates:

- Supported schema version.
- Required and unknown fields.
- Configuration name.
- Action identifier types and ranges.
- Action type string structure.
- JSON-compatible parameter values.
- Duplicate action identifiers.
- Duplicate JSON object keys during loading.
- Non-finite numeric values.
- Configuration capacity.

Structural validation does not independently
guarantee that every action implementation is
registered or functionally available.

### 17.5. Functional validation

ActionEngine validates:

- Registered action types.
- Concrete action parameter requirements.
- Supported keyboard identifiers.
- Application executable availability.
- Supported browser URL formats.

ConfigManager delegates functional validation
to ActionEngine during apply().

### 17.6. Two-level validation model

```mermaid
flowchart TD
    A[Configuration Input] --> B[Structural Validation]

    B -->|Invalid| C[Configuration Rejected]
    B -->|Valid| D[DeckConfig]

    D --> E[Functional Validation]

    E -->|Invalid| C
    E -->|Valid| F[Prepare Complete Binding Set]

    F --> G[Replace Active Bindings]
```

The distinction enables configuration documents
to be loaded and inspected independently of
their eventual runtime application.

---

## 18. Configuration Domain Models

Source:

[`core/poide_core/config_models.py`](../core/poide_core/config_models.py)

### 18.1. DeckConfig

DeckConfig represents the contents of a
persistent configuration document.

| Field | Type | Default |
| :--- | :--- | :--- |
| `schema_version` | int | 1 |
| `name` | str | Default |
| `bindings` | tuple[ActionBinding, ...] | Empty tuple |

The model also exposes a `binding_count`
property.

DeckConfig uses a frozen dataclass and an
immutable tuple for its binding collection.

The nested parameters contained within
individual bindings remain mappings.

The frozen dataclass does not guarantee
deep immutability or automatic validation.

### 18.2. Model relationships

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

    class ActionResult {
        +action_id
        +ActionStatus status
        +str message
        +action_type
        +success
    }

    class ActionStatus {
        <<enumeration>>
        SUCCESS
        UNASSIGNED
        UNKNOWN_ACTION
        INVALID_PARAMETERS
        EXECUTION_ERROR
        INVALID_EVENT
    }

    DeckConfig "1" *-- "0..90" ActionBinding
    ActionResult --> ActionStatus
```

### 18.3. Configuration exceptions

The configuration subsystem defines a common
exception hierarchy.

```mermaid
classDiagram
    class Exception

    class ConfigError
    class ConfigValidationError
    class ConfigLoadError
    class ConfigSaveError

    Exception <|-- ConfigError
    ConfigError <|-- ConfigValidationError
    ConfigError <|-- ConfigLoadError
    ConfigError <|-- ConfigSaveError
```

| Exception | Responsibility |
| :--- | :--- |
| `ConfigError` | Common configuration error category |
| `ConfigValidationError` | Invalid configuration contents |
| `ConfigLoadError` | Configuration reading or decoding failure |
| `ConfigSaveError` | Configuration persistence failure |

These exceptions allow the application entry
point to handle configuration failures separately
from serial communication errors.

---

## 19. Configuration Application Semantics

### 19.1. Individual binding replacement

ActionEngine.bind_action() validates the supplied
binding before inserting it into the active
binding collection.

If a binding already exists for the same
identifier, the new valid binding replaces it.

### 19.2. Complete binding replacement

ActionEngine.replace_bindings() prepares a
complete temporary binding collection.

Every supplied binding must pass validation.

Duplicate identifiers are rejected.

The active collection is replaced only after
all supplied bindings have been prepared
successfully.

```mermaid
flowchart TD
    A[Existing Active Bindings] --> B[Prepare New Binding Collection]

    B --> C[Validate Each Binding]
    C --> D{All Valid?}

    D -->|No| E[Preserve Existing Bindings]
    D -->|Yes| F[Replace Active Collection]
```

This behavior provides all-or-nothing replacement
within the current synchronous runtime model.

The operation does not merge configurations.

An empty configuration replaces the existing
bindings with an empty collection.

Registered action implementations are preserved.

### 19.3. Scope of atomicity

The all-or-nothing behavior refers specifically
to replacement of the internal binding collection.

It does not provide:

- Database transactions.
- Multi-threaded synchronization.
- Distributed transactions.
- Rollback of arbitrary side effects.
- Concurrent configuration modification guarantees.

Custom action validators should avoid producing
external side effects during validation.

---

## 20. Persistent Storage

The configuration subsystem uses local JSON
files and Python's standard library.

No database or additional persistence dependency
is required.

### 20.1. File locations

| File | Purpose |
| :--- | :--- |
| `core/config/config.example.json` | Public configuration template |
| `core/config/config.json` | Personal default configuration |
| User-selected JSON file | Explicit custom configuration |

The default personal configuration is excluded
from Git.

Other custom configuration files are not
automatically excluded.

### 20.2. Atomic file replacement

ConfigManager.save() implements file persistence
through a temporary file and destination replacement.

```mermaid
flowchart TD
    A[DeckConfig] --> B[Structural Validation]
    B --> C[Serialize as JSON]
    C --> D[Create Temporary File]
    D --> E[Write UTF-8 Content]
    E --> F[Flush and Synchronize File]
    F --> G[Replace Destination]
    G --> H[Cleanup Temporary File]
```

The temporary file is created in the same
directory as the destination.

The implementation uses `os.fsync()` and
`os.replace()` as part of its persistence
procedure.

Temporary file cleanup is attempted even
when persistence fails.

### 20.3. Persistence guarantees and limitations

Atomic replacement reduces the risk of
partially written destination files.

It does not guarantee absolute durability
under all filesystem or power-loss conditions.

No locking mechanism or concurrent writer
coordination is implemented.

The destination directory must already exist.

Saving validates configuration structure,
not the functional availability of every action
on the current host.

---

## 21. Complete Runtime Sequence

The following example demonstrates execution
of a configured keyboard shortcut.

```mermaid
sequenceDiagram
    participant U as User
    participant F as ESP32 Firmware
    participant S as SerialManager
    participant P as EventParser
    participant C as PoideCore
    participant E as ActionEngine
    participant A as HotkeyAction
    participant O as Host OS

    U->>F: Press action switch
    F->>F: Debounce and calculate ID
    F->>S: Serial ACTION message

    S->>P: Complete decoded line
    P->>P: Validate syntax and semantics
    P-->>C: ActionEvent

    C->>E: execute(event)
    E->>E: Validate event
    E->>E: Resolve binding and action

    E->>A: validate(parameters)
    A-->>E: Validation completed

    E->>A: execute(parameters)
    A->>O: Send keyboard combination
    A-->>E: Return without exception

    E-->>C: ActionResult
    C->>C: Log execution outcome
```

The firmware does not participate in the
desktop execution result.

The host does not send an acknowledgment
back to the ESP32.

### Example input and binding

Received message:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

Active binding:

```json
{
    "action_id": 1,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "c"]
    }
}
```

Example output:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
[INFO] [EXECUTION] ID: 01 | SUCCESS | keyboard.hotkey
```

---

## 22. Configuration Startup Sequence

```mermaid
sequenceDiagram
    participant CLI as main.py
    participant Core as PoideCore
    participant CM as ConfigManager
    participant File as JSON File
    participant AE as ActionEngine
    participant SM as SerialManager

    CLI->>Core: Instantiate
    Core->>AE: Register built-in actions

    CLI->>Core: load_configuration(path)
    Core->>CM: load(path)
    CM->>File: Read UTF-8 content
    File-->>CM: JSON document

    CM->>CM: Structural validation
    CM-->>Core: DeckConfig

    Core->>CM: apply(config, engine)
    CM->>AE: replace_bindings(bindings)
    AE->>AE: Validate and prepare all bindings
    AE->>AE: Replace active bindings

    AE-->>CM: Completed
    CM-->>Core: Completed
    Core-->>CLI: Loaded configuration

    CLI->>Core: start()
    CLI->>Core: run()
    Core->>SM: connect(port)
```

The sequence represents a successful persistent
configuration startup.

If structural or functional validation fails,
the serial connection is not established by
the normal startup path.

The demonstration modes configure temporary
bindings instead of loading a JSON file.

---

## 23. Error Handling Architecture

POIDE Deck Core separates protocol classification,
action execution failures and application-level
exceptions.

### 23.1. Error categories

| Category | Handling mechanism |
| :--- | :--- |
| Malformed serial message | InvalidEvent |
| Unknown serial message | UnknownEvent |
| Unassigned action | ActionResult |
| Invalid action parameters | ActionResult |
| Concrete action failure | ActionResult |
| Configuration validation failure | ConfigValidationError |
| Configuration loading failure | ConfigLoadError |
| Configuration persistence failure | ConfigSaveError |
| Serial communication failure | SerialException |
| User interruption | KeyboardInterrupt |
| Invalid CLI arguments | argparse error handling |

### 23.2. Recoverable processing conditions

The following conditions do not normally
require application termination:

- Unknown serial messages.
- Invalid protocol events.
- Unassigned action identifiers.
- Expected action parameter errors.
- Handled concrete action execution errors.

The execution loop can continue processing
subsequent events.

This behavior does not guarantee recovery
from every possible internal Python exception
or external system failure.

### 23.3. Startup and connection failures

Configuration failures are handled by the
application entry point.

Serial communication exceptions are also
handled at the application level.

The current implementation releases serial
resources through its shutdown and cleanup
mechanisms.

Automatic reconnection is not implemented.

### 23.4. Exit statuses

| Exit code | Meaning |
| ---: | :--- |
| 0 | Normal termination, including an unavailable automatic device selection |
| 1 | Handled configuration, serial or unexpected application error |
| 2 | Invalid command-line arguments |

Individual action failures do not automatically
determine the final process exit code.

These statuses describe the current CLI behavior,
not a formal operating system service contract.

---

## 24. Logging and Observability

Core uses Python's standard logging module.

The default CLI logging level is INFO.

Logging provides visibility into:

- Application initialization.
- Configuration loading.
- Serial connection establishment.
- Firmware event interpretation.
- Navigation events.
- Action execution.
- Invalid messages.
- Execution failures.
- Application shutdown.

### Event logging

| Event classification | Level |
| :--- | :--- |
| Recognized events | INFO |
| Invalid events | WARNING |
| Unknown events | DEBUG |

Unknown events are normally filtered by
the default INFO logging configuration.

### Example execution log

```text
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Example unassigned action:

```text
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

Logs represent observations made by the
software during processing.

They do not provide independent confirmation
of all external action effects.

No dedicated log persistence, telemetry
service or metrics collection system is
currently implemented by the Core CLI.

---

## 25. Architectural Design Decisions

The following summaries describe the principal
decisions made during Phase 03.

They are consolidated architectural records,
not separately maintained ADR files.

### Decision 01 — Separate firmware from desktop automation

**Decision:** Keep action interpretation and
execution on the host computer.

**Rationale:** Preserve firmware compatibility
while allowing desktop behaviors to evolve
independently.

**Consequence:** The controller requires a
running desktop application for automation.

### Decision 02 — Use a modular monolith

**Decision:** Implement Core as a single Python
application with independent modules.

**Rationale:** Reduce deployment and coordination
complexity during initial development.

**Consequence:** Components are logically separated
but share the same application runtime.

### Decision 03 — Use non-blocking serial reception

**Decision:** Use non-blocking reads and a persistent
message buffer.

**Rationale:** Assemble fragmented messages without
requiring long blocking serial reads.

**Consequence:** The application needs an explicit
listening loop and idle polling behavior.

### Decision 04 — Represent messages as structured events

**Decision:** Convert serial text into typed event
models before execution.

**Rationale:** Separate transport syntax from
application-level behavior.

**Consequence:** New protocol categories may
require parser and model changes.

### Decision 05 — Use a common action contract

**Decision:** Introduce BaseAction and an explicit
action registry.

**Rationale:** Add executable behaviors without
rewriting the central execution algorithm.

**Consequence:** New action types require a concrete
implementation and explicit registration.

### Decision 06 — Separate registry from bindings

**Decision:** Maintain available action implementations
independently from configured physical assignments.

**Rationale:** Allow the same implementation to
serve multiple action identifiers.

**Consequence:** A registered action may exist
without any active binding.

### Decision 07 — Use synchronous execution

**Decision:** Process individual events and actions
sequentially.

**Rationale:** Simplify execution order, error handling
and initial validation.

**Consequence:** Slow actions can delay processing
of subsequent events.

### Decision 08 — Store configurations as JSON

**Decision:** Use local, human-readable JSON files
with a versioned schema.

**Rationale:** Enable editable persistent assignments
without introducing a database.

**Consequence:** Configuration validation, migration
and write coordination must be handled explicitly.

### Decision 09 — Separate structural and functional validation

**Decision:** Validate document structure in
ConfigManager and action-specific requirements
through ActionEngine.

**Rationale:** Keep persistence independent of
concrete operating system actions.

**Consequence:** A structurally valid configuration
may still fail when applied.

### Decision 10 — Replace configurations completely

**Decision:** Validate the complete binding set
before replacing active assignments.

**Rationale:** Prevent partially applied configurations.

**Consequence:** Applying a configuration replaces
existing assignments rather than merging them.

### Decision 11 — Use atomic file replacement

**Decision:** Write configuration content to
a temporary file before replacing the destination.

**Rationale:** Reduce the risk of incomplete
configuration files.

**Consequence:** Persistence requires access to
the destination directory and suitable filesystem
replacement behavior.

### Decision 12 — Prioritize Windows validation

**Decision:** Develop and validate the initial Core
implementation on Windows 11.

**Rationale:** Establish a working reference platform
before expanding operating system compatibility.

**Consequence:** Linux and macOS compatibility
are not established.

### Decision 13 — Defer graphical configuration

**Decision:** Establish a functioning CLI and
configuration architecture before developing Studio.

**Rationale:** Validate the underlying automation
capabilities independently of graphical interface
complexity.

**Consequence:** Users currently configure actions
by editing JSON files or using Python interfaces.

---

## 26. Software Design Principles

The implementation reflects several software
engineering principles.

These principles describe the architectural
intent and observed design characteristics.

They do not constitute a claim of complete
formal compliance with every design pattern.

### 26.1. Separation of concerns

Serial communication, event interpretation,
configuration and action execution are assigned
to separate components.

Each area can evolve without unnecessarily
modifying unrelated responsibilities.

### 26.2. Single responsibility

SerialManager focuses on transport.

EventParser focuses on protocol interpretation.

ActionEngine focuses on registration, binding
management and action execution.

ConfigManager focuses on persistent configuration
and its application to the execution engine.

PoideCore coordinates these components.

### 26.3. Composition

PoideCore combines specialized components
rather than implementing all behavior directly
inside a single application class.

### 26.4. Abstraction

BaseAction establishes a shared interface
between ActionEngine and concrete executable
behaviors.

The engine does not need to implement the
internal logic of each action type.

### 26.5. Polymorphism

Different BaseAction implementations provide
their own validation and execution methods.

ActionEngine invokes those methods through
the common contract.

### 26.6. Extensibility

The action registry allows additional concrete
behaviors to be incorporated without redesigning
the central execution algorithm.

The keyboard and launcher milestones demonstrate
this extensibility.

However, adding a new built-in action still requires
changes to the appropriate registration code.

No automatic plugin discovery system exists.

### 26.7. Defensive validation

Inputs are validated at multiple architectural
boundaries.

The parser validates serial events.

The execution engine validates action events
and bindings.

The configuration subsystem validates persistent
document structure.

This deliberate repetition reduces reliance
on any single upstream validation step.

### 26.8. Explicit results

ActionResult provides structured outcomes
instead of relying exclusively on log messages
or unhandled exceptions.

This creates a useful foundation for future
higher-level interfaces.

---

## 27. Dependencies and Infrastructure

### 27.1. Production dependencies

| Dependency | Architectural role |
| :--- | :--- |
| PySerial | USB serial communication |
| PyAutoGUI | Keyboard automation |

### 27.2. Development dependencies

| Dependency | Architectural role |
| :--- | :--- |
| pytest | Automated testing |

Development requirements include the
production requirements.

Dependency versions are not currently pinned.

### 27.3. Standard library usage

| Module | Responsibility |
| :--- | :--- |
| `abc` | Abstract action contract |
| `argparse` | Command-line interface |
| `collections.abc` | Collection and mapping interfaces |
| `copy` | Defensive copying |
| `dataclasses` | Structured data models |
| `enum` | Event categories and execution statuses |
| `json` | Configuration serialization |
| `logging` | Diagnostic and execution logging |
| `math` | Finite numeric value validation |
| `os` | File synchronization and replacement |
| `pathlib` | Filesystem paths |
| `re` | Protocol parsing |
| `shutil` | Executable resolution |
| `subprocess` | Application launching |
| `tempfile` | Temporary configuration files |
| `time` | Idle polling delay |
| `typing` | Type annotations |
| `webbrowser` | Browser launching |
| `unittest.mock` | Simulated dependencies during testing |

The configuration subsystem was introduced
without additional external dependencies.

---

## 28. Security Boundaries

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE software debugging">

Core is designed to validate incoming information
before resolving and executing configured actions.

Validation reduces unintended behavior caused
by malformed input.

It does not establish a comprehensive
security boundary.

<br clear="all">

### 28.1. Trust boundaries

```mermaid
flowchart TD
    A[External Serial Input] --> B[Transport and Event Validation]

    C[External JSON Configuration] --> D[Structural Validation]

    D --> E[Functional Validation]
    E --> F[Active Action Bindings]

    B --> G[ActionEngine]
    F --> G

    G --> H[Concrete Action]
    H --> I[Host Operating System]
```

Both serial input and configuration files
can originate outside Core.

Their contents must be treated as inputs
requiring validation.

### 28.2. Device trust

VID and PID matching does not authenticate
the device.

A different device capable of producing valid
serial events could trigger previously configured
actions.

The startup banner and READY message do not
establish device identity.

### 28.3. Configuration trust

A valid configuration can define actions that:

- Launch applications.
- Send keyboard input.
- Open websites.
- Include executable arguments.

Structural and functional validity do not
determine whether an action is desirable
or safe for the user.

Only trusted and reviewed configurations
should be loaded.

### 28.4. Execution trust

Concrete action implementations execute
with the permissions of the Core process.

The application launcher uses `shell=False`.

However, this does not prevent configurations
from explicitly launching powerful executable
programs or command interpreters.

Executable resolution through the system
search environment should not be treated
as a security guarantee.

Trusted absolute executable paths are
recommended where appropriate.

### 28.5. Current security limitations

Core does not implement:

- Device authentication.
- Message integrity verification.
- Individual event authorization.
- Configuration signing.
- Configuration encryption.
- Action execution sandboxing.
- Operating system privilege isolation.
- Dynamic plugin permission management.
- Comprehensive resource exhaustion protection.

The implementation should not be treated as
a security-sensitive automation platform.

---

## 29. Testability and Validation Architecture

The modular design enables individual components
to be tested independently.

The project combines unit tests, integration
tests and physical hardware acceptance checks.

### 29.1. Testing boundaries

| Component | Testing approach |
| :--- | :--- |
| SerialManager | Simulated ports and serial connections |
| EventParser | Deterministic input and expected event models |
| ActionEngine | Registered test actions and structured results |
| Keyboard actions | Simulated PyAutoGUI calls |
| Launcher actions | Simulated process and browser operations |
| ConfigManager | Temporary JSON files and filesystem error simulation |
| PoideCore | Component coordination and event integration |
| CLI | Startup argument and configuration behavior |
| Physical controller | Manual hardware acceptance |

### 29.2. Full pipeline integration

A configuration integration test validates
the combined behavior of:

```text
JSON Configuration
        |
        v
ConfigManager
        |
        v
PoideCore
        |
        +-- SerialManager
        |
        +-- EventParser
        |
        +-- ActionEngine
                |
                v
        Concrete Actions
```

The test uses an actual temporary JSON file
and the real internal Core components.

Serial communication and external operating
system effects are simulated.

This enables verification of the complete
logical processing pipeline without opening
applications or sending real keyboard input.

### 29.3. Recorded results

| Milestone | New automated tests | Cumulative tests |
| :--- | ---: | ---: |
| 03.01 — Python desktop core | 4 | 4 |
| 03.02 — Serial communication | 15 | 19 |
| 03.03 — Event parsing and validation | 150 | 169 |
| 03.04 — Action execution engine | 94 | 263 |
| 03.05 — Keyboard shortcuts | 107 | 370 |
| 03.06 — Application and browser launchers | 143 | 513 |
| 03.07 — Persistent JSON configuration | 167 | 680 |

Recorded final regression:

```text
680 passed in 1.49s
```

Validation date: November 30, 2026.

The final configuration milestone also completed
25 out of 25 physical acceptance checks,
as reported by the project maintainer.

The recorded tests demonstrate functional
validation within their defined scope.

They do not represent complete code coverage,
independent certification or formal performance
benchmarking.

---

## 30. Extending the Architecture

New functionality should preserve the
existing separation of responsibilities.

For example, adding a new concrete action
does not normally require modifications to:

- ESP32 firmware.
- Serial protocol.
- SerialManager.
- EventParser.
- Action event models.
- The central execution algorithm.

A new action should implement BaseAction,
define its parameter validation requirements
and register its implementation with the engine.

### 30.1. Example custom action

The following is an illustrative extension
using the existing action contract.

It is not an additional built-in action
included in Core v0.1.0.

```python
import logging
from typing import Any, Mapping

from poide_core.actions.base import BaseAction


class CustomNotificationAction(BaseAction):

    @property
    def action_type(self) -> str:
        return "custom.notify"

    def validate(
        self,
        parameters: Mapping[str, Any],
    ) -> None:
        if set(parameters) != {"message"}:
            raise ValueError(
                "Expected exactly one message parameter"
            )

        message = parameters["message"]

        if not isinstance(message, str):
            raise TypeError(
                "Message must be a string"
            )

        if not message.strip():
            raise ValueError(
                "Message cannot be empty"
            )

    def execute(
        self,
        parameters: Mapping[str, Any],
    ) -> None:
        self.validate(parameters)

        logging.getLogger(__name__).info(
            "[CUSTOM NOTIFICATION] %s",
            parameters["message"],
        )
```

This example writes a log message.

It does not create a graphical notification.

### 30.2. Register and test the action

```python
from poide_core.core import PoideCore
from poide_core.action_models import ActionBinding
from poide_core.events import ActionEvent

# CustomNotificationAction is defined in the
# preceding example.

core = PoideCore()

core.action_engine.register_action(
    CustomNotificationAction()
)

core.action_engine.bind_action(
    ActionBinding(
        action_id=1,
        action_type="custom.notify",
        parameters={
            "message": "Custom action executed!"
        },
    )
)

result = core.action_engine.execute(
    ActionEvent(
        action_id=1,
        page=1,
        switch=1,
    )
)

assert result.success
```

This example can exercise the action engine
without connecting physical hardware.

To make the custom action available through
the standard CLI, its implementation must
be included in the application's registration
process.

Adding a new action type should also introduce
appropriate validation and integration tests.

### 30.3. Recommended extension process

1. Define the action's responsibility.
2. Establish a unique action type identifier.
3. Define the accepted parameter structure.
4. Implement the BaseAction contract.
5. Implement parameter validation.
6. Implement the concrete behavior.
7. Register the action explicitly.
8. Add unit tests.
9. Add integration tests.
10. Verify configuration compatibility.
11. Run the complete regression suite.
12. Perform physical acceptance testing when applicable.
13. Update the documentation.

---

## 31. Future Integration with POIDE Deck Studio

POIDE Deck Studio is planned as the graphical
desktop interface introduced during Phase 04.

The current Core architecture provides
components that may support this integration.

Studio has not yet been implemented.

### 31.1. Conceptual integration

```mermaid
flowchart TD
    subgraph Future["Planned POIDE Deck Studio"]
        UI[Graphical Interface]
        UI --> Editor[Action Assignment Editor]
        UI --> Device[Device Connection Controls]
        UI --> Profiles[Profile Management]
    end

    Editor -.-> CM[ConfigManager]
    Profiles -.-> CM
    Device -.-> PC[PoideCore]

    CM --> AE[ActionEngine]
    PC --> AE
    PC --> SM[SerialManager]
```

Dotted connections represent proposed
future integration points.

They do not describe implemented Studio
components.

### 31.2. Existing reusable capabilities

| Planned Studio capability | Existing Core foundation |
| :--- | :--- |
| Action catalog | ActionEngine registry |
| Action assignment | ActionBinding |
| Configuration validation | ConfigManager and ActionEngine |
| Configuration persistence | ConfigManager.save() |
| Configuration loading | ConfigManager.load() |
| Configuration application | ConfigManager.apply() |
| Profile representation | DeckConfig |
| Device discovery | SerialManager |
| Device connection state | SerialManager |
| Execution feedback | ActionResult |
| Firmware event representation | DeckEvent |

These capabilities may reduce the amount of
underlying functionality that Studio needs
to implement from scratch.

### 31.3. Integration challenges

The current implementation was designed
for synchronous CLI operation.

A graphical application may require further
architectural work involving:

- Background serial processing.
- Thread-safe communication.
- Graphical interface responsiveness.
- Runtime state notifications.
- Device connection lifecycle management.
- Structured execution feedback.
- Configuration editing state.
- Coordination between saving and applying configurations.

These are architectural considerations for
future development.

They are not implemented features or changes
to the official Phase 04 roadmap.

The final Studio architecture will be
determined during its development phase.

---

## 32. Architectural Limitations and Technical Debt

The current implementation satisfies the
functional objectives of Phase 03.

Nevertheless, several limitations and areas
for future evaluation remain.

| Area | Current limitation |
| :--- | :--- |
| Execution | Synchronous processing |
| Device recovery | No automatic reconnection |
| Device identity | No authentication |
| Event ordering | No temporal consistency validation |
| Event delivery | No replay protection or acknowledgment |
| Buffer management | Basic incomplete-message overflow protection |
| Action execution | No individual cancellation or timeout |
| Configuration | No automatic reload |
| Configuration schema | No migration mechanism |
| Persistence | No concurrent writer coordination |
| Data models | Nested parameters are not deeply immutable |
| Security | No execution sandbox |
| Extensibility | No dynamic plugin discovery |
| Logging | No dedicated persistent log infrastructure |
| Dependencies | Versions are not pinned |
| Platform | Windows 11 is the only validated platform |
| Distribution | No standalone installer |
| Performance | No formal benchmark |
| Testing | No formal coverage percentage |

### 32.1. Duplicated device constants

The current page count, action identifier
range and switches-per-page constraints
appear in multiple components.

Centralizing these values may improve
maintainability when supporting alternative
hardware configurations.

### 32.2. Repeated validation and copying

Certain configuration and execution operations
repeat validation and defensive copying.

This prioritizes integrity and separation
of responsibilities.

The associated performance costs have not
been formally measured.

### 32.3. Runtime interfaces

The current components provide Python
interfaces suitable for the implemented CLI.

They have not been declared a stable,
versioned public SDK.

Future Studio integration may require changes
to lifecycle management or component contracts.

### 32.4. Compatibility constraints

The current application launcher is
specifically oriented toward Windows executables.

Supporting additional operating systems
may require platform-specific adaptations.

### 32.5. Technical debt policy

Identifying an architectural limitation
does not automatically create a new
roadmap commitment.

Future improvements should be evaluated
against project requirements, development
priorities and compatibility considerations.

---

## 33. Architectural Evolution During Phase 03

The Core architecture was established
incrementally through seven milestones.

### 03.01 — Python desktop core

Introduced the Python package, application
entry point, development environment
and initial lifecycle.

### 03.02 — Serial device communication

Introduced device detection, serial connection
management, non-blocking reception and
fragmented message assembly.

### 03.03 — Event parsing and validation

Introduced structured event models,
protocol interpretation and semantic validation.

### 03.04 — Action execution engine

Introduced the abstract action contract,
action registry, binding management
and structured execution outcomes.

### 03.05 — Built-in keyboard shortcuts

Introduced individual key presses and
keyboard combinations through PyAutoGUI.

### 03.06 — Application and browser launchers

Introduced Windows executable launching
and HTTP/HTTPS browser actions.

### 03.07 — Persistent JSON configuration

Introduced versioned configuration models,
structural validation, atomic file replacement,
complete binding replacement and persistent
configuration startup behavior.

The original firmware remained unchanged
throughout these milestones.

The incremental development process allowed
new capabilities to be integrated while
maintaining regression tests from previous stages.

---

## 34. Development Status

### Phase 03 — POIDE Deck Core

- [x] Python desktop core
- [x] Serial device communication
- [x] Event parsing and validation
- [x] Action execution engine
- [x] Built-in keyboard shortcuts
- [x] Application and browser launchers
- [x] Persistent JSON configuration

All seven functional milestones are complete.

POIDE Deck Core v0.1.0 provides the automation
foundation for the next planned development
phase: POIDE Deck Studio.

The architecture will continue evolving as
new project requirements are introduced.

---

## 35. AI-Assisted Architecture and Development

Artificial intelligence tools were used
during Phase 03 to assist with:

- Architectural proposals.
- Component responsibility definitions.
- Interface and data model design.
- Code generation and review.
- Validation mechanisms.
- Test design and implementation.
- Troubleshooting.
- Technical documentation.

The project maintainer established the
development objectives, approved architectural
decisions, integrated implementations and
performed local software and physical
hardware validation.

Architectural proposals and generated
implementations were evaluated incrementally
through manual checks and automated tests.

AI assistance does not constitute independent
certification of architectural quality,
software security or authorship.

For more information, see the
[AI Usage Declaration](../AI-USAGE.md).

---

## 36. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [Getting Started](getting-started.md) | Installation and initial setup |
| [Hardware Documentation](hardware.md) | Physical architecture |
| [Firmware Documentation](firmware.md) | Embedded implementation |
| [Serial Protocol](serial-protocol.md) | Device communication contract |
| [Changelog](../CHANGELOG.md) | Project development history |
| [AI Usage Declaration](../AI-USAGE.md) | Development transparency |
| [Project Licensing](../LICENSING.md) | Licensing conditions |

The source code is provided under the
project's [MIT License](../LICENSE),
subject to applicable licensing conditions
and available contributor rights.

---

<div align="center">

  <img src="../assets/mascot/developer.png"
       width="180"
       alt="POIDE software developer">

  <p>
    <strong>
      Design. Implement. Validate. Document.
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
