# POIDE Deck Studio - Runtime Action Execution

![POIDE Deck](../assets/branding/banner.jpg)

## 1. Overview

POIDE Deck Studio v0.1.0 integrates physical device events
with the desktop automation capabilities implemented in
Core v0.1.0.

The runtime architecture executes configured actions
outside the graphical application thread.

Physical actions become available automatically when the
device is connected and the firmware reaches Ready.

## 2. Design Objectives

- Reuse the existing Core action engine.
- Preserve graphical application responsiveness.
- Execute physical actions in FIFO order.
- Isolate execution from mutable configuration state.
- Control pending execution capacity.
- Prevent execution before firmware readiness.
- Cancel obsolete pending actions.
- Recover from individual execution failures.
- Coordinate controlled application shutdown.

---

## 3. Source Files

| File | Responsibility |
| :--- | :--- |
| runtime_service.py | Background action execution |
| core_bridge.py | Action engine initialization |
| controllers/studio_controller.py | Physical event dispatch and runtime synchronization |
| device_service.py | Background serial communication |
| qml/panels/EventLogPanel.qml | Execution feedback presentation |

The principal runtime integration tests are located in:

    studio/tests/test_runtime_integration.py

---

## 4. Execution Pipeline

```mermaid
flowchart TD
    A[Physical Action Switch] --> B[Firmware Action Event]
    B --> C[Serial Worker]
    C --> D[Core EventParser]
    D --> E[StudioController]
    E --> F[RuntimeService]
    F --> G[Runtime ActionEngine]
    G --> H[Host Operating System]
```

The firmware generates an action identifier based
on the physical page and pressed action switch.

Studio receives the message, interprets the event,
resolves its active binding and submits the action
for background execution.

The firmware does not directly perform desktop
automation operations.

### 4.1. Physical event example

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

A valid event is interpreted as an ActionEvent by
the existing Core event parser.

The controller obtains the binding corresponding
to action identifier 1.

The graphical editing page is not used to replace
or reinterpret this identifier.

---

## 5. Independent Action Engines

Studio maintains two separate action engine instances.

| Engine | Responsibility |
| :--- | :--- |
| Configuration engine | Active profile bindings and validation |
| Runtime engine | Background execution of submitted actions |

Both engines reuse the same Core action implementations.

### 5.1. Configuration engine

The configuration engine is shared by StudioController
and ConfigurationService.

It represents the applied assignments of the active
profile.

The current configuration is used when resolving
physical action events.

### 5.2. Runtime engine

RuntimeService uses an independently initialized action
engine for execution.

The runtime engine receives isolated binding information
rather than directly operating on the graphical
configuration engine.

### 5.3. Isolation rationale

```mermaid
flowchart TD
    A[Profile Editor] --> B[Configuration Engine]
    C[Physical Event] --> D[StudioController]
    B --> D
    D -->|Binding snapshot| E[Runtime Queue]
    E --> F[Runtime Engine]
```

The separation prevents execution from depending on
mutable inspector fields or graphical selection state.

An unapplied inspector draft does not change the
binding used by the runtime.

---

## 6. Runtime Availability

The final Studio implementation derives runtime
availability from the actual device lifecycle.

The effective conditions are:

    runtime_available =
        not shutting_down
        and device_connected
        and device_ready

### 6.1. Execution availability

| Device condition | New actions |
| :--- | :--- |
| Disconnected | Unavailable |
| Connecting | Unavailable |
| Connected but not ready | Unavailable |
| Connected and ready | Available |
| Firmware restarting | Unavailable until Ready |
| Disconnecting | Unavailable |
| Application shutting down | Unavailable |

The controller exposes runtimeEnabled as a reactive
representation of runtime availability.

The runtimeEnabledChanged signal reports changes to
that state.

### 6.2. Internal synchronization

The controller synchronizes availability when:

- Connection state changes.
- Firmware readiness changes.
- A firmware restart is detected.
- Application shutdown begins.

The public manual runtime activation operation was
removed during final integration.

Studio no longer requires the user to click
Enable Actions before using the physical device.

### 6.3. Reconnection distinction

Runtime availability is recovered automatically after
a successful reconnection and firmware readiness.

The serial port itself is not automatically reopened
after an unexpected disconnection.

---

## 7. Physical Action Dispatch

The controller dispatches actions through its runtime
event handling workflow.

Before submitting an execution request, the controller
checks:

- Runtime availability.
- Active device connection.
- Firmware readiness.
- Whether the parsed event is an ActionEvent.

Page events, firmware messages, diagnostics, invalid
events and unknown messages are not executable requests.

### 7.1. Binding resolution

Physical action identifiers are resolved against the
currently active configuration engine.

Example:

```text
Physical action: 01
Active binding: keyboard.hotkey
Parameters: {"keys": ["ctrl", "c"]}
```

The runtime receives the physical event and its
corresponding binding.

### 7.2. Unassigned actions

An action identifier may have no configured binding.

Unassigned actions produce an UNASSIGNED execution
result without executing an unintended host action.

### 7.3. Physical navigation

NEXT and PREV are dedicated navigation controls.

They change the physical page and do not trigger
programmable action execution.

---

## 8. RuntimeService Interface

RuntimeService is implemented in:

    studio/poide_studio/runtime_service.py

Its verified interface includes:

| Property or operation | Purpose |
| :--- | :--- |
| submit(event, binding) | Submit an execution request |
| resultReady | Notify consumers of an execution result |
| busy | Indicate whether runtime work is active |
| pending_count | Number of pending requests |
| MAX_PENDING_ACTIONS | Maximum pending queue capacity |
| cancel_pending() | Remove waiting execution requests |
| shutdown() | Stop runtime processing |

A binding may be omitted for an unassigned action.

### 8.1. Submission validation

The runtime rejects:

- Non-action events.
- Bindings whose action identifier does not match the event.
- Requests exceeding pending queue capacity.
- New requests after runtime shutdown.

A rejected submission does not become an executable
queued request.

---

## 9. Execution Queue

The runtime provides sequential FIFO execution.

| Property | Value |
| :--- | :--- |
| Concurrent executing actions | 1 |
| Maximum pending actions | 16 |
| Ordering | FIFO |
| Overflow handling | Reject new submission |
| Pending cancellation | Supported |

The active execution is distinct from the pending queue.

### 9.1. Ordering example

```mermaid
flowchart LR
    A[Action 01] --> B[Action 02]
    B --> C[Action 03]
    C --> D[Action 04]
```

Accepted requests are processed in their submission order.

A long-running action may delay subsequent requests.

### 9.2. Queue capacity

When one action is already executing, up to sixteen
additional actions can wait in the pending queue.

Once the pending capacity is reached, additional
execution requests are rejected.

The controller records rejected submissions in Event Log.

Example:

```text
[RUNTIME] ID: 03 | Queue rejected
```

Queue rejection prevents unbounded accumulation
of pending runtime work.

### 9.3. Pending cancellation

The cancel_pending operation removes waiting requests.

It returns the number of cancelled requests.

Cancellation does not forcibly interrupt an action
that has already started execution.

---

## 10. Binding Snapshots

Each submitted action uses isolated binding information.

This is important because Studio allows profile and
assignment changes while the application is running.

### 10.1. Snapshot example

A Debug Log binding initially contains:

```json
{
    "message": "Original message"
}
```

After submission, the original binding may be modified.

The previously accepted execution retains its
independent snapshot.

This behavior was verified by modifying the original
binding parameters while a simulated execution worker
was blocked.

### 10.2. Configuration synchronization

When relevant active assignments change, Studio
cancels obsolete pending execution requests.

Subsequent physical events resolve bindings from
the updated active configuration.

An executing action continues using the information
already accepted by the runtime.

This guarantees configuration isolation without
requiring the graphical application to restart.

---

## 11. Supported Actions

Studio reuses all five built-in Core action types.

| Identifier | Behavior |
| :--- | :--- |
| debug.log | Record a diagnostic message |
| keyboard.press | Generate an individual key press |
| keyboard.hotkey | Generate a keyboard combination |
| application.launch | Launch an executable with optional arguments |
| browser.open | Open a configured website |

### 11.1. Debug Log

```json
{
    "message": "POIDE Deck is alive!"
}
```

The Debug Log action provides a useful initial
runtime verification without launching an application
or sending keyboard input.

### 11.2. Keyboard Press

```json
{
    "key": "a"
}
```

The generated input is handled by the currently
focused operating system application.

### 11.3. Keyboard Shortcut

```json
{
    "keys": ["ctrl", "v"]
}
```

The result depends on the current application context
and operating system state.

### 11.4. Launch Application

```json
{
    "path": "notepad.exe",
    "args": []
}
```

Core validates the executable path and arguments.

The process is launched without implicit shell execution.

A successful launch result indicates that the launch
operation succeeded, not that the launched application
has completed its own initialization.

### 11.5. Open Website

```json
{
    "url": "https://github.com/Elluis9550/poide-deck"
}
```

Core accepts supported HTTP and HTTPS URLs.

A successful browser launch does not establish that
the destination website is reachable.

See the [Core action catalog](actions.md) for complete
action contracts.

---

## 12. Execution Feedback

RuntimeService provides structured Core ActionResult
objects through its resultReady signal.

StudioController converts these results into
diagnostic feedback for the graphical Event Log
and application console.

Execution feedback includes:

- Action identifier.
- Execution status.
- Result message.
- Action type, when available.

### 12.1. Successful execution

Example observed during physical acceptance:

```text
[EXECUTION] ID: 04 | SUCCESS | Action executed successfully | application.launch
```

### 12.2. Unassigned execution

```text
[EXECUTION] ID: 06 | UNASSIGNED | No action assigned
```

### 12.3. Failed execution

Runtime execution failures are represented using
structured Core result statuses.

The automated failure-recovery scenario verified
the EXECUTION_ERROR status.

A failed action does not necessarily indicate a
serial communication failure.

The graphical application remains available for
subsequent valid execution requests.

### 12.4. Runtime lifecycle feedback

The controller also records runtime state transitions
and pending request cancellation.

Examples:

```text
[RUNTIME] Enabled
[RUNTIME] Disabled
[RUNTIME] Cancelled 3 pending actions
```

The numerical cancellation example is illustrative.

---

## 13. Runtime Failure Isolation

Studio handles runtime failures independently
from persistent profile management.

Examples of potential execution failures include:

- Runtime engine initialization failure.
- Application launch failure.
- Invalid execution submission.
- Operating system automation failure.
- Unexpected action implementation exceptions.

The runtime reports execution results without
removing the active profile configuration.

The permanent tests verify recovery from a simulated
engine creation failure followed by successful execution.

---

## 14. Profile Changes During Runtime

Changing the active profile does not require manually
disabling and re-enabling action execution.

The final automatic runtime design separates:

- Configuration synchronization.
- Runtime availability.

### 14.1. Assignment modification

After a valid assignment change:

- The configuration engine contains the updated binding.
- The visual action model is updated.
- Obsolete pending executions are cancelled.
- New physical events use the updated binding.
- Runtime remains available if the device is ready.

### 14.2. Profile replacement

Successful New, Open and Duplicate operations
replace the active profile state.

Subsequent execution uses the resulting configuration.

The internal Import operation also participates in
configuration synchronization.

An unsuccessful profile replacement preserves the
previous valid configuration.

---

## 15. Device Lifecycle Coordination

### 15.1. Firmware restart

A newly detected firmware banner invalidates
previous readiness.

New execution requests are blocked.

Pending execution requests are cancelled.

When the firmware reports Ready again, runtime
availability is restored automatically.

### 15.2. Device disconnection

Intentional disconnection and unexpected device
removal make runtime execution unavailable.

Pending requests are removed.

Existing profile assignments remain intact.

### 15.3. Reconnection

After manually reconnecting the serial device,
the runtime waits for firmware readiness.

No manual activation control is necessary.

---

## 16. Runtime Shutdown

During actual application shutdown, the controller
marks the runtime as shutting down and prevents
new execution requests.

Pending execution requests are cancelled.

The serial service and runtime service are stopped
through the controlled application lifecycle.

Runtime shutdown is coordinated with the existing
unsaved-profile protection workflow.

Pending cancellation is not a mechanism for forcibly
terminating an operating system operation already
in progress.

---

## 17. Security Considerations

Runtime availability is a device lifecycle condition,
not a security authentication mechanism.

Only trusted devices and configuration profiles
should be used.

Configured actions may:

- Generate keyboard input.
- Launch executable programs.
- Open network resources.

Studio preserves the existing Core validation and
PyAutoGUI failsafe mechanisms.

The active application receives generated keyboard input.

Desktop action execution is not sandboxed.

The runtime does not verify that every valid configured
action is appropriate for the current operating system context.

---

## 18. Automated Verification

The permanent runtime integration module is:

    studio/tests/test_runtime_integration.py

It contains 24 automated test cases.

### 18.1. Runtime service coverage

- Actual Core action execution.
- Unassigned action handling.
- Non-action event rejection.
- Mismatched binding rejection.
- Background worker execution.
- FIFO ordering.
- Binding snapshot isolation.
- Queue capacity and cancellation.
- Execution failure and recovery.
- Shutdown request rejection.

### 18.2. Controller integration coverage

- Initial runtime unavailable state.
- Automatic activation requiring firmware readiness.
- Navigation event isolation.
- Invalid event rejection.
- Assignment changes preserving runtime availability.
- Firmware restart and automatic runtime recovery.
- Device disconnection and reconnection.
- Execution feedback.
- Profile change synchronization.
- Active profile binding resolution.
- Pending cancellation after assignment changes.

The profile synchronization test is parameterized
across New, Duplicate, Open and internal Import operations.

### 18.3. Final regression

| Component | Passed | Failed |
| :--- | ---: | ---: |
| Runtime integration module | 24 | 0 |
| Complete Studio suite | 338 | 0 |

The 24 runtime cases are included in the 338 Studio
tests and must not be counted again.

---

## 19. Physical Runtime Acceptance

The maintainer verified all five built-in actions
using the physical POIDE Deck prototype.

The runtime acceptance profile included:

| Physical switch | Configured behavior |
| :--- | :--- |
| SW1 | Debug Log |
| SW2 | Keyboard Key |
| SW3 | Keyboard Shortcut |
| SW4 | Launch Notepad |
| SW5 | Open repository URL |
| SW6 | Unassigned |

Physical acceptance also verified:

- Automatic action availability after Ready.
- Independent graphical editing navigation.
- Profile replacement during runtime.
- Assignment modification without manual reactivation.
- Firmware restart recovery.
- Disconnection protection.
- Controlled application shutdown.

All 21 final physical checks across the complete
Studio application were approved.

---

## 20. Runtime Limitations

- Actions execute sequentially.
- The pending queue has a capacity of sixteen requests.
- Queue overflow does not add another pending action.
- Cancelling pending work does not forcibly interrupt
  an already executing action.
- Serial port reconnection requires user intervention.
- Keyboard execution depends on the focused application.
- Successful launching does not establish the internal
  behavior of the launched application.
- Formal execution latency and stress benchmarks
  have not been established.
- Device authentication and execution sandboxing
  are not implemented.

## 21. Related Documentation

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Interface](studio-interface.md)
- [Studio Profiles](studio-profiles.md)
- [Studio Device Integration](studio-device.md)
- [Core Action Catalog](actions.md)
- [Testing and Quality Assurance](testing.md)

---

**POIDE - Building technology. Sharing knowledge.**
