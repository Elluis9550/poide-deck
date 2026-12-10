# POIDE Deck Studio - Configuration and Profile Management

![POIDE Deck](../assets/branding/banner.jpg)

## 1. Overview

POIDE Deck Studio provides graphical configuration and
persistent profile management using the configuration
infrastructure implemented in Core v0.1.0.

The profile system supports visual action editing,
configuration validation, JSON persistence and protection
against accidental data loss.

Studio does not introduce a separate configuration schema.

## 2. Design Objectives

- Preserve compatibility with existing Core configurations.
- Maintain a single active configuration source of truth.
- Support all ninety configurable action identifiers.
- Separate temporary inspector drafts from applied assignments.
- Detect unsaved changes accurately.
- Preserve existing profiles during unsuccessful operations.
- Protect destination files against unauthorized overwriting.
- Coordinate profile operations and application closure.
- Synchronize applied configuration changes with runtime execution.

---

## 3. Configuration Infrastructure

Studio reuses the following Core components:

| Component | Responsibility |
| :--- | :--- |
| DeckConfig | Complete configuration representation |
| ActionBinding | Individual action assignment |
| ConfigManager | JSON loading, validation and persistence |
| ActionEngine | Active action binding management |
| Configuration exceptions | Structured configuration failure reporting |

Studio integrates these components through ConfigurationService.

### 3.1. Configuration ownership

```mermaid
flowchart TD
    A[QML Profile Controls] --> B[StudioController]
    B <--> C[ConfigurationService]
    B <--> D[Configuration ActionEngine]
    C <--> D
    C <--> E[Core ConfigManager]
    E <--> F[JSON Profile]
```

StudioController and ConfigurationService share the same
configuration action engine.

This prevents the controller and persistence layer from
maintaining conflicting copies of the active configuration.

The independent runtime action engine is not responsible
for persistent configuration management.

---

## 4. Persistent JSON Format

Studio uses configuration schema version 1.

A profile document contains:

| Field | Type | Purpose |
| :--- | :--- | :--- |
| schema_version | Integer | Configuration schema version |
| name | String | Profile name |
| bindings | Array | Configured action assignments |

### 4.1. Example profile

```json
{
    "schema_version": 1,
    "name": "Productivity Workspace",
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
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe",
                "args": []
            }
        }
    ]
}
```

### 4.2. Empty profiles

An empty configuration is valid:

```json
{
    "schema_version": 1,
    "name": "New Profile",
    "bindings": []
}
```

Unassigned slots do not require individual JSON entries.

Studio derives the complete visual model of ninety slots
from the bindings contained in the active configuration.

### 4.3. Validation rules

Core remains responsible for validating:

- Supported configuration schema.
- Configuration structure.
- Profile name.
- Action identifier ranges.
- Duplicate action identifiers.
- Registered action types.
- Action-specific parameter contracts.
- Duplicate JSON keys and unsupported configuration fields.

See the [Core configuration reference](configuration.md)
for the complete schema and validation requirements.

---

## 5. Active Profile State

The controller exposes reactive profile properties to QML.

| Property | Meaning |
| :--- | :--- |
| profileName | Name of the active profile |
| profilePath | Associated configuration file path |
| hasProfileFile | Whether the profile has an associated file |
| isDirty | Whether the active configuration differs from its reference state |

The initial Studio profile is named Default Studio.

It starts with no configured actions, no associated
file and a clean state.

### 5.1. Associated file

An associated file identifies the destination used by
the ordinary Save operation.

A new or duplicated profile may exist in memory
before receiving its own persistent destination.

The profile name and file path are distinct properties.

### 5.2. Configuration source of truth

Applied action bindings are maintained by the
configuration action engine.

The graphical action slot model is derived from those
bindings.

Visual presentation fields, icon sources, selection state
and device information do not become additional persistent
action parameters.

---

## 6. Dirty Tracking

Dirty tracking determines whether the active configuration
differs from its reference state.

It is based on configuration comparison rather than an
unconditional flag set by every user interaction.

### 6.1. State transitions

| Operation | Expected behavior |
| :--- | :--- |
| Initial profile creation | Clean reference state |
| Valid assignment | Recalculate dirty state |
| Invalid assignment | Preserve existing state |
| Identical assignment | No unnecessary dirty-state transition |
| Valid binding replacement | Recalculate dirty state |
| Binding removal | Recalculate dirty state |
| Restore original configuration | Return to clean state |
| Successful save | Update reference state |
| Failed save | Preserve existing dirty state |

A profile can return to a clean state by restoring
its original configuration without saving.

This behavior prevents unnecessary unsaved-change prompts.

### 6.2. Reactive notifications

The interface receives profile-state notifications
when the relevant state changes.

The toolbar displays an asterisk when the active
profile is dirty.

Redundant operations do not produce unnecessary
dirty-state notifications.

### 6.3. Draft isolation

The Action Inspector maintains temporary editing state.

Unapplied drafts are not part of the active profile.

Consequently:

- Editing draft fields does not immediately modify bindings.
- Apply Action validates and commits a draft.
- Reset Draft restores applied parameters.
- Changing the selected slot discards unapplied edits.

The unsaved-profile protection workflow concerns applied
configuration changes.

---

## 7. Available Graphical Operations

The final Studio toolbar provides five profile operations:

| Operation | Purpose |
| :--- | :--- |
| New | Create an independent empty profile |
| Open | Load an existing JSON profile |
| Save | Save the current profile |
| Save As | Save to a selected destination |
| Duplicate | Create an independent copy of the active profile |

The final toolbar does not expose separate Import and
Export actions.

Their graphical routes were removed during final
integration to simplify the user workflow.

---

## 8. New Profile

New creates an independent profile with a user-selected name.

### 8.1. Workflow

1. Request creation of a new profile.
2. Enter a profile name.
3. Resolve unsaved changes when required.
4. Create the new empty configuration.
5. Update the active profile state and graphical model.

### 8.2. Result

A successfully created profile contains:

- The accepted profile name.
- No associated destination file.
- No action bindings.
- Ninety unassigned visual slots.
- A clean initial reference state.

New does not immediately create a JSON file.

The first Save operation requests a destination.

Invalid names are rejected without replacing the
active configuration.

---

## 9. Open Profile

Open loads an existing Core-compatible JSON profile.

### 9.1. Workflow

```mermaid
flowchart TD
    A[Open request] --> B[Select JSON file]
    B --> C[Resolve unsaved changes]
    C --> D[Load and validate]
    D --> E{Valid configuration}
    E -->|Yes| F[Replace active profile]
    E -->|No| G[Preserve active profile]
```

The workflow coordinates file selection and any required
unsaved-change authorization before profile replacement.

### 9.2. Successful loading

A successful operation restores:

- Profile name.
- Associated file path.
- Configured action bindings.
- Assigned-slot count.
- Derived action presentation.
- Native application icon sources.

The restored profile becomes the new reference state.

### 9.3. Failed loading

If loading or validation fails, Studio preserves the
previous valid configuration.

Failure must not leave a partially loaded set of bindings.

---

## 10. Save Profile

Save persists the active applied configuration.

### 10.1. Existing associated file

If a profile has an associated destination, Save updates
that file using the existing Core persistence mechanism.

A successful save updates the profile reference state.

### 10.2. No associated file

If no destination is associated, the controller reports
that a file path is required.

The graphical workflow requests a destination through
the Save As dialog.

The operation result supports the requiresPath field
for this purpose.

### 10.3. Failed save

A failed save does not mark the profile as clean.

The active configuration and its unsaved changes remain
available for correction or another save attempt.

---

## 11. Save As

Save As stores the current configuration in a selected
destination file.

A successful Save As operation associates that destination
with the active profile.

Future ordinary Save operations use the newly associated file.

### 11.1. Existing destinations

When a selected destination requires overwrite authorization,
the operation reports that requirement instead of silently
replacing the existing file.

The controller result supports the requiresOverwrite field.

The graphical workflow requests an explicit overwrite decision.

Cancelling that decision preserves the destination file
and the active profile state.

### 11.2. Persistence reliability

Studio reuses the atomic file replacement mechanism
implemented in Core.

A successful operation updates profile metadata and
the clean reference state only after persistence succeeds.

---

## 12. Duplicate Profile

Duplicate creates an independent copy of the active
configuration under a new profile name.

### 12.1. Behavior

- Retain the existing action assignments.
- Use the accepted duplicate profile name.
- Create an independent active profile.
- Do not modify the original associated file.
- Allow the duplicate to be saved independently.

The original profile file remains unchanged when the
duplicate is edited.

### 12.2. Suggested name

The profile naming dialog suggests the current profile
name followed by Copy.

For example:

    Productivity Workspace Copy

The user may replace the suggested name before confirming.

---

## 13. Internal Import and Export Operations

The Python controller retains the internal operations
implemented during profile management development:

- importProfile.
- exportProfile.

These operations are not exposed as separate controls
in the final graphical toolbar.

### 13.1. Import semantics

Import loads a compatible configuration into an independent
profile without retaining the source file as the normal
save destination.

### 13.2. Export semantics

Export writes the current configuration to a destination
without changing the associated active profile path
or its dirty-state reference.

### 13.3. Final interface decision

The ordinary user workflow relies on Open, Save, Save As
and Duplicate instead of separate Import and Export buttons.

The internal APIs were retained to preserve existing
backend functionality.

---

## 14. Profile Name Dialog

The reusable naming dialog is implemented in:

    ProfileNameDialog.qml

The dialog supports New and Duplicate operations.

Validated behavior includes:

- Suggested profile names.
- Whitespace normalization.
- Empty-name rejection.
- Whitespace-only-name rejection.
- Prevention of invalid submission.
- Prevention of repeated confirmation.
- Cancellation without submission.
- Reset of obsolete draft input when reopened.
- Reuse across supported operations.

The dialog returns an accepted name to the profile
workflow rather than directly modifying persistent files.

---

## 15. Profile File Dialog

The reusable profile file selection component is:

    ProfileFileDialog.qml

The final graphical workflow supports Open and Save As.

Its file filter is:

    POIDE Deck profiles (*.json)

The default save suffix is json.

The component distinguishes selection completion from
selection cancellation.

An accepted destination does not bypass the controller's
configuration or overwrite validation.

Overwrite authorization is managed by the Studio profile
operation workflow.

---

## 16. Unsaved-Change Protection

Actions that may replace the current profile or close
Studio require an unsaved-change decision when applicable.

The available decisions are:

| Decision | Behavior |
| :--- | :--- |
| Save | Save the current configuration before continuing |
| Discard | Continue with authorization to discard applied changes |
| Cancel | Abort the pending operation |

### 16.1. Save decision

If an associated file exists, the profile can be
saved directly.

If no associated file exists, the workflow opens
the Save As dialog.

The pending operation continues only after successful
completion of the required save.

### 16.2. Discard decision

Discard authorizes the pending replacement or close
operation without saving the current changes.

This authorization is associated with the pending
operation and is not a permanent application setting.

### 16.3. Cancel decision

Cancel preserves:

- Active profile name.
- Associated profile path.
- Applied bindings.
- Dirty state.

The pending operation is aborted.

---

## 17. Profile Operation Coordination

ProfileOperationCoordinator.qml coordinates the
multi-stage graphical workflow.

A profile operation may require:

- Profile name entry.
- File selection.
- Unsaved-change confirmation.
- Saving the current configuration.
- Overwrite authorization.
- Execution of the requested operation.
- Error reporting.

### 17.1. Concurrency protection

The workflow prevents conflicting profile operations
while another protected operation is pending.

Cancellation returns the workflow to an available state.

Authorization from a previous operation must not
silently authorize a subsequent operation.

### 17.2. Workflow overview

```mermaid
flowchart TD
    A[Profile operation requested] --> B{Required input or decision}
    B -->|Required| C[Request user decision]
    B -->|Complete| D[Perform operation]
    C -->|Cancelled| E[Abort]
    C -->|Accepted| D
    D --> F{Successful}
    F -->|Yes| G[Update active state]
    F -->|No| H[Report failure]
```

This diagram represents the logical coordination workflow,
not an exhaustive implementation of every dialog transition.

---

## 18. Application-Close Protection

The main application window intercepts close requests
when the active profile contains unsaved changes.

### 18.1. Clean profile

A clean profile can close without an unsaved-change
confirmation.

### 18.2. Dirty profile

A dirty profile requires a Save, Discard or Cancel decision.

If saving requires a new destination, the close operation
remains pending until Save As succeeds.

### 18.3. Failure and cancellation

The application remains open when:

- The user cancels closing.
- Save As is cancelled.
- The required save fails.
- Another protected profile operation prevents closing.

Repeated close requests do not create duplicated pending
confirmation workflows.

### 18.4. Close authorization

An approved close operation uses temporary authorization
to permit the subsequent window-close event.

The authorization is not reusable for later close requests.

Closing also coordinates the shutdown of serial and
runtime services.

---

## 19. Runtime Synchronization

Configuration changes affect subsequent physical action
execution.

Relevant binding and profile changes cancel pending
execution requests associated with previous configuration
state.

Studio uses isolated runtime binding snapshots and
an independent execution engine.

An action that is already executing is not forcibly
interrupted by pending queue cancellation.

The final application does not require runtime
reactivation after changing profiles or assignments.

Physical execution remains available whenever the device
is connected and firmware-ready.

---

## 20. Error Handling and Integrity

| Failure scenario | Expected behavior |
| :--- | :--- |
| Invalid profile name | Reject without replacing profile |
| Invalid assignment parameters | Preserve previous binding |
| Malformed JSON document | Reject without partial application |
| Unsupported schema | Reject configuration |
| Invalid destination | Preserve active configuration |
| Missing destination directory | Report save failure |
| Unauthorized overwrite | Preserve existing file |
| Cancelled file selection | Preserve active profile |
| Cancelled name entry | Preserve active profile |
| Failed save during close | Keep application open |

Configuration failures are communicated to the
graphical workflow through structured operation results.

Unexpected failures may also be recorded through
application logging.

---

## 21. Verification

The profile management implementation is covered by:

    studio/tests/test_profile_management.py

The permanent test suite verifies profile operations,
persistence, dirty-state transitions, file protections
and graphical workflow coordination.

Recorded development acceptance included:

| Verification group | Passed |
| :--- | ---: |
| Profile state and dirty tracking | 15 |
| Profile naming dialog | 15 |
| Integrated profile workflow | 24 |
| Application-close protection | 17 |

These are separate recorded acceptance sessions.

The permanent profile management module initially
contributed 43 automated test cases.

Following final graphical route simplification, the
module contributes 42 cases to the final Studio suite.

The final Studio regression recorded 338 passing tests.

The complete final Core and Studio regression recorded
1018 passing tests, with no failures.

---

## 22. Limitations

Studio v0.1.0 does not implement:

- A persistent catalog of multiple profiles.
- Automatic recovery of the most recently used profile.
- Automatic reload of externally modified JSON files.
- Configuration schema migration infrastructure.
- Profile encryption.
- Profile signing or authentication.
- Sandboxed execution of configured actions.

Users must save applied changes before closing if they
intend to retain them.

Only trusted configuration files should be opened,
because valid actions may interact with the host
operating system.

## 23. Related Documentation

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Interface](studio-interface.md)
- [Core Configuration Reference](configuration.md)
- [Core Action Catalog](actions.md)
- [Testing and Quality Assurance](testing.md)

---

**POIDE - Building technology. Sharing knowledge.**
