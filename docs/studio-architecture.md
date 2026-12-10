# POIDE Deck Studio - Software Architecture

![POIDE Deck](../assets/branding/banner.jpg)

## 1. Overview

POIDE Deck Studio v0.1.0 is the graphical application layer
of the POIDE Deck ecosystem.

Studio integrates Core v0.1.0 and firmware v0.4 without
replacing their existing implementations or communication
contracts.

Its architecture separates graphical presentation,
configuration management, serial communication and
runtime action execution.

## 2. Architectural Objectives

- Reuse the existing Core components.
- Avoid duplicating action validation and execution logic.
- Maintain compatibility with configuration schema version 1.
- Keep graphical presentation independent of persistent data.
- Prevent serial communication from blocking the graphical interface.
- Execute host operating system actions outside the GUI thread.
- Preserve profile integrity during unsuccessful operations.
- Provide controlled connection and application lifecycles.
- Preserve independent development of Core, Studio and firmware.

---

## 3. System Architecture

```mermaid
flowchart TD
    A[ESP32 Firmware] <-->|USB Serial| B[Studio Serial Service]
    B --> C[Studio Controller]
    D[QML Interface] <--> C
    C <--> E[Configuration Layer]
    C --> F[Runtime Execution Service]
    F --> G[Host Operating System]
```

Studio acts as the application orchestration layer.

Core remains responsible for the underlying serial manager,
event parser, action engine, action implementations and
configuration infrastructure.

The firmware remains responsible for detecting physical
switches and managing physical navigation.

### 3.1. Component responsibilities

| Component | Responsibility |
| :--- | :--- |
| Firmware | Physical input, navigation and serial events |
| Core | Communication, parsing, validation, configuration and automation primitives |
| Studio | Graphical interaction, profile lifecycle, connection lifecycle and runtime orchestration |
| Host operating system | Execution of application, browser and keyboard operations |

Studio does not emulate a separate firmware protocol.

---

## 4. Application Initialization

The graphical application entry point is:

    studio/main.py

Application initialization includes:

1. Creation of QApplication.
2. Application identity and window icon configuration.
3. Qt Quick Controls style selection.
4. Creation of QQmlApplicationEngine.
5. Initialization of StudioController.
6. Exposure of the controller to the QML context.
7. Registration of the native application icon provider.
8. Loading of Main.qml.
9. Execution of the Qt application event loop.

Initialization failures prevent normal application startup.

Studio uses QApplication because its graphical environment
also requires Qt Widgets facilities for native icon retrieval.

### 4.1. QML context

The Python controller is exposed as:

    studioController

This object provides the interface used by QML to read
application state and request application operations.

The graphical interface does not need to instantiate
the Core action engine directly.

---

## 5. Core Integration

The Core integration layer is implemented in:

    studio/poide_studio/core_bridge.py

The bridge locates the Core directory within the project
repository and exposes reusable Core functionality.

Core components used by Studio include:

- ActionEngine.
- ActionBinding.
- Built-in action implementations.
- DeckConfig.
- ConfigManager.
- Configuration exceptions.
- SerialManager.
- EventParser.
- Structured event and action result models.

### 5.1. Action engine initialization

The bridge constructs action engines with the five
registered built-in action types:

- debug.log.
- keyboard.press.
- keyboard.hotkey.
- application.launch.
- browser.open.

Studio does not require the independent Core CLI process
to initialize or execute these actions.

### 5.2. Shared contracts

The existing Core contracts remain authoritative for:

- Action identifiers and registered actions.
- Parameter validation.
- Configuration structure.
- Action execution.
- Serial event interpretation.
- Structured execution results.

This allows Studio to inherit existing Core behavior
without introducing a separate configuration schema.

---

## 6. Controller Layer

The central application controller is implemented in:

    studio/poide_studio/controllers/studio_controller.py

StudioController is a QObject-based application coordinator
that exposes reactive properties, signals and slots to QML.

Its responsibilities include:

- Maintaining the current configuration engine.
- Exposing the action and keyboard catalogs.
- Building the visual action slot model.
- Validating assignment requests.
- Coordinating profile operations.
- Maintaining active profile state.
- Coordinating serial port discovery.
- Managing device connection state.
- Processing structured device events.
- Dispatching physical action events.
- Maintaining runtime execution availability.
- Reporting device and execution feedback.

### 6.1. Reactive data flow

```mermaid
sequenceDiagram
    participant UI as QML
    participant SC as StudioController
    participant CE as Configuration Engine

    UI->>SC: Request assignment
    SC->>CE: Validate and bind action
    CE-->>SC: Operation result
    SC-->>UI: Result and model notification
    UI->>SC: Read updated action slots
```

QML receives operation results and reacts to state
notifications rather than maintaining its own independent
persistent action configuration.

An invalid assignment does not replace a valid existing binding.

---

## 7. Configuration Engine and Runtime Engine

Studio uses two separate action engine instances.

```mermaid
flowchart TD
    A[QML Interface] --> B[StudioController]
    B <--> C[Configuration ActionEngine]
    D[ConfigurationService] <--> C
    B -->|Binding snapshot| E[Runtime Queue]
    E --> F[Runtime ActionEngine]
    F --> G[Operating System]
```

### 7.1. Configuration engine

The configuration action engine represents the currently
applied action assignments of the active profile.

StudioController and ConfigurationService share this engine.

This avoids maintaining competing configuration states
between the controller and the persistence layer.

### 7.2. Runtime engine

The runtime service owns an independently initialized
action engine.

Execution requests use independent binding snapshots
derived from the active configuration.

The runtime engine does not serve as the source of truth
for graphical profile editing.

### 7.3. Separation rationale

The separate engines prevent the execution worker from
depending on mutable graphical configuration state.

Relevant configuration changes cancel pending execution
requests that would otherwise refer to obsolete bindings.

An action already executing is not forcibly interrupted
by pending queue cancellation.

---

## 8. Visual Action Model

The firmware supports fifteen pages and six programmable
action switches per page.

Studio exposes a visual model containing all ninety slots.

### 8.1. Identifier mapping

The relationship between physical page, switch number
and action identifier is:

    action_id = (page - 1) * 6 + switch_number

The reverse relationship is:

    page = ((action_id - 1) // 6) + 1
    switch_number = ((action_id - 1) % 6) + 1

Valid ranges:

| Property | Range |
| :--- | :--- |
| Page | 1-15 |
| Programmable switch | 1-6 |
| Action identifier | 1-90 |

### 8.2. Visual slot structure

The controller exposes the actionSlots property.

Each slot contains presentation information derived from
the configuration engine:

| Field | Purpose |
| :--- | :--- |
| actionId | Unique action identifier |
| page | Corresponding page |
| switchNumber | Position within the page |
| assigned | Whether the slot has a binding |
| actionType | Registered action type |
| parameters | Configured action parameters |
| iconSource | Native application icon source, if applicable |

The visual slot model is derived from existing bindings.

It is not a second persistent configuration format.

### 8.3. Presentation metadata

Native application icon URLs are presentation metadata.

They are generated from executable paths and are not stored
inside Core action parameters.

This preserves compatibility with existing JSON profiles.

---

## 9. Graphical Interface

The QML interface resides in:

    studio/poide_studio/qml/

Its principal components are:

| Component | Responsibility |
| :--- | :--- |
| Main.qml | Main window and application-level coordination |
| StudioToolbar.qml | Profile operations and connection status |
| NavigationPanel.qml | Editing pages and physical device controls |
| DeckWorkspace.qml | Visual action slots and editing navigation |
| ActionInspector.qml | Action-specific configuration |
| EventLogPanel.qml | Device and execution history |
| ActionTile.qml | Reusable action presentation |
| ExecutablePicker.qml | Native executable selection |
| Theme.qml | Shared presentation values |

### 9.1. Presentation catalogs

The action_catalog.py module provides presentation information
for registered Core actions and supported keyboard keys.

Catalogs convert underlying identifiers into values suitable
for presentation and selection in the graphical interface.

The catalog layer does not implement alternative action
validation rules.

### 9.2. Native application icons

The application_icons.py module implements native executable
icon presentation through a Qt Quick image provider.

The icon provider is registered under:

    image://appicons/

Icon retrieval uses executable path identifiers, bounded
image sizes, a bounded cache and fallback presentation.

The provider does not execute selected applications.

### 9.3. Independent navigation states

Studio distinguishes:

- Editing page.
- Physical device page.
- Selected graphical switch.

The editing page and selected switch determine which action
is presented in the inspector.

The physical device page determines the action identifiers
generated by firmware.

Editing navigation does not send physical navigation commands.

---

## 10. Profile Persistence

Studio integrates the Core configuration infrastructure
through ConfigurationService.

The service is responsible for:

- Constructing configurations from current bindings.
- Loading JSON profiles.
- Saving JSON profiles.
- Reusing Core validation.
- Applying validated configurations to the shared engine.
- Preserving existing bindings when operations fail.

### 10.1. Profile state

The controller exposes reactive properties for:

- profileName.
- profilePath.
- hasProfileFile.
- isDirty.

The dirty state is derived by comparing the active
configuration with its reference state.

Successfully saving or restoring the reference configuration
updates the dirty state accordingly.

### 10.2. Profile operation coordination

The QML application coordinates operations requiring names,
file destinations, unsaved-change decisions or overwrite
authorization.

The ProfileOperationCoordinator and associated dialogs
prevent conflicting profile operations and permit cancellation.

Existing Core-compatible JSON documents remain the
persistent representation of profiles.

### 10.3. Persistence boundaries

Applied assignments belong to the active profile.

Unapplied inspector drafts are temporary interface state.

Application icons, editing selection, physical device state
and event history are not additional action parameters.

---

## 11. Serial Communication Architecture

Compatible serial port discovery is implemented in:

    studio/poide_studio/serial_ports.py

Background device communication is implemented in:

    studio/poide_studio/device_service.py

The device service manages a SerialWorker based on QThread.

### 11.1. Worker responsibilities

The serial worker:

- Creates and uses the Core SerialManager.
- Opens the selected serial port.
- Reads serial messages outside the GUI thread.
- Emits connection and received-line notifications.
- Reports communication failures.
- Releases serial resources when the worker stops.

The graphical controller receives these notifications
and processes device state accordingly.

### 11.2. Connection lifecycle

```mermaid
stateDiagram-v2
    [*] --> Disconnected
    Disconnected --> Connecting
    Connecting --> Connected: Port opened
    Connecting --> Disconnected: Connection failed
    Connected --> Disconnecting: Disconnect requested
    Connecting --> Disconnecting: Stop requested
    Disconnecting --> Disconnected: Worker finished
    Connected --> Disconnected: Communication failure
```

A connected serial port does not by itself establish
firmware readiness.

Readiness is determined separately from parsed system events.

### 11.3. Structured event processing

Received serial lines are interpreted by Core EventParser.

The controller uses parsed events to update:

- Firmware version.
- Firmware readiness.
- Physical page.
- Binary LED indication.
- Event history.
- Physical action dispatch.

Invalid and unknown events do not trigger configurable actions.

---

## 12. Runtime Execution Architecture

The runtime service is implemented in:

    studio/poide_studio/runtime_service.py

It provides background execution of validated physical
action events.

### 12.1. Physical execution flow

```mermaid
sequenceDiagram
    participant ESP as Firmware
    participant SW as Serial Worker
    participant SC as StudioController
    participant RT as Runtime Service
    participant OS as Host OS

    ESP->>SW: Serial action message
    SW-->>SC: Received line
    SC->>SC: Parse and resolve binding

    alt Connected and ready
        SC->>RT: Submit event and binding snapshot
        RT->>OS: Execute assigned Core action
        RT-->>SC: Structured result
    else Not ready
        SC->>SC: Do not dispatch action
    end
```

Unassigned events are reported without generating
unintended operating system actions.

### 12.2. Execution queue

The runtime provides:

- One active action at a time.
- FIFO processing.
- Up to sixteen pending actions.
- Queue capacity protection.
- Independent binding snapshots.
- Pending action cancellation.
- Structured execution results.

### 12.3. Automatic availability

Studio v0.1.0 automatically permits action execution
when connected and firmware-ready.

No manual activation control is required.

Disconnection and firmware restart prevent new executions
until the required device state is restored.

Profile and assignment changes are synchronized with
subsequent runtime requests.

---

## 13. Threading and Ownership

Studio separates three principal execution contexts:

| Context | Responsibility |
| :--- | :--- |
| GUI thread | QML, controller and graphical application state |
| Serial worker | Serial connection and line reception |
| Runtime worker | Action processing and host automation |

The serial worker owns its communication resources.

The configuration layer manages the shared configuration engine.

The runtime service owns its independent execution engine.

This separation reduces interference between serial reception,
profile editing and action execution.

Communication across execution contexts uses structured
requests, binding snapshots and notifications.

---

## 14. Application Lifecycle

Studio coordinates the lifecycle of:

- The active profile.
- Pending graphical operations.
- Serial communication.
- Runtime execution.
- The graphical application window.

The application-close workflow protects unsaved applied
configuration changes.

Closing is coordinated with background service shutdown.

A confirmed close must not leave a serial connection or
background worker active indefinitely.

The physical acceptance procedure verified closing Studio
while connected to the device.

---

## 15. Error Isolation

The architecture distinguishes failure categories:

| Failure | Handling responsibility |
| :--- | :--- |
| Invalid binding | Core validation and controller |
| Invalid inspector input | Graphical validation and controller |
| Invalid configuration file | Configuration layer |
| Failed profile save | Configuration layer and profile workflow |
| Serial discovery failure | Serial discovery and controller |
| Connection failure | Device service |
| Unexpected USB removal | Device service and controller |
| Invalid serial event | Core EventParser |
| Action execution failure | Runtime service and Core |
| Missing application icon | Native icon provider fallback |

A failed configuration operation must not partially replace
the active configuration.

A communication failure must not remove valid profile assignments.

Recoverable execution failures are reported without requiring
the complete application to be restarted.

---

## 16. Architectural Decisions

| Decision | Rationale |
| :--- | :--- |
| Reuse Core | Preserve existing behavior and contracts |
| Derived visual model | Avoid duplicate persistent assignments |
| Shared configuration engine | Preserve one configuration source of truth |
| Independent runtime engine | Isolate background execution |
| Binding snapshots | Prevent mutable configuration interference |
| Background serial worker | Maintain GUI responsiveness |
| Bounded execution queue | Limit pending runtime work |
| Separate physical and editing pages | Preserve device navigation behavior |
| Automatic runtime availability | Remove unnecessary manual activation |
| Core-compatible JSON | Preserve interoperability |
| Presentation-only icon metadata | Avoid modifying the Core schema |

---

## 17. Architectural Limitations

Studio v0.1.0 does not implement:

- Automatic serial port reconnection.
- Automatic reload of externally modified profile files.
- A persistent catalog of multiple profiles.
- Dynamic plugin loading.
- Configuration authentication.
- Serial device authentication.
- Sandboxed desktop action execution.
- Forced interruption of already executing actions.

Standalone packaging and distribution remain outside
the completed Phase 04 functional scope.

---

## 18. Verification

The architectural layers are covered by permanent
automated controller, QML, profile, device and runtime tests.

Final regression evidence:

| Component | Passed | Failed |
| :--- | ---: | ---: |
| Core | 680 | 0 |
| Studio | 338 | 0 |
| Total | 1018 | 0 |

Physical acceptance: 21/21 final checks passed.

The final regression was recorded on December 9, 2026.

## 19. Related Documentation

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Core Architecture](core-architecture.md)
- [Persistent Configuration](configuration.md)
- [Action Catalog](actions.md)
- [Serial Protocol](serial-protocol.md)
- [Testing and Quality Assurance](testing.md)

---

**POIDE - Building technology. Sharing knowledge.**
