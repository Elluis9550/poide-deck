# POIDE Deck Studio - Graphical Interface

![POIDE Deck](../assets/branding/banner.jpg)

## 1. Overview

POIDE Deck Studio implements its graphical interface using
PySide6 and Qt Quick / QML.

The interface provides a visual representation of the physical
device, configurable action slots, profile operations, serial
connection controls and runtime feedback.

The graphical layer does not implement an independent
automation engine or configuration schema.

## 2. Technology and Presentation

| Property | Implementation |
| :--- | :--- |
| Graphical framework | PySide6 6.12.1 |
| Declarative language | QML |
| Graphical controls | Qt Quick Controls |
| Production control style | Basic |
| Layout management | Qt Quick Layouts |
| Main typography | Segoe UI |
| Monospace typography | Consolas |
| Interface glyphs | Segoe MDL2 Assets |
| Validated platform | Windows 11 |

The Qt application is initialized using QApplication,
which also supports the native application icon provider.

---

## 3. Interface Layout

The main window combines the following interface regions:

```mermaid
flowchart TD
    A[Studio Window] --> B[Toolbar]
    A --> C[Navigation Panel]
    A --> D[Central Workspace]
    A --> E[Action Inspector]
    D --> F[Action Tiles]
    D --> G[Event Log]
```

| Region | Responsibility |
| :--- | :--- |
| Toolbar | Profile operations and connection indication |
| Navigation panel | Editing pages, physical state and device controls |
| Deck workspace | Visual action configuration |
| Action inspector | Parameter editing and validation |
| Event log | Device and execution history |

The layout uses adaptive Qt Quick layouts rather than
a fixed-position representation of every control.

### 3.1. Window dimensions

| Property | Logical pixels |
| :--- | ---: |
| Initial width | 1366 |
| Initial height | 768 |
| Minimum width | 1000 |
| Minimum height | 640 |
| Toolbar height | 64 |
| Navigation panel width | 210 |
| Inspector width | 300 |
| Event log reference height | 150 |

The toolbar includes a compact presentation mode when
its available width is below 1150 logical pixels.

---

## 4. Design System

The shared visual system is implemented in:

    studio/poide_studio/qml/theme/Theme.qml

Theme.qml centralizes colors, typography, spacing and
component geometry.

The graphical components consume these shared properties
to maintain visual consistency.

### 4.1. Corporate palette

| Property | Color |
| :--- | :--- |
| primary | `#C38B68` |
| secondary | `#E5BA99` |
| accent | `#C27850` |
| neutral | `#F5F2EF` |

### 4.2. Application surfaces

| Property | Color |
| :--- | :--- |
| background | `#F5F2EF` |
| surface | `#FAF8F6` |
| toolbar | `#EBE6E1` |
| selected | `#E0D7CF` |
| hover | `#EAE3DD` |

### 4.3. Borders and text

| Property | Value |
| :--- | :--- |
| border | `#C5BDB6` |
| borderStrong | `#A69C94` |
| textPrimary | `#282523` |
| textSecondary | `#6B625B` |
| textDisabled | `#A39B94` |

### 4.4. Semantic status colors

| Property | Color |
| :--- | :--- |
| success | `#467D58` |
| warning | `#B88636` |
| error | `#B84C4C` |

These properties distinguish successful operations,
warnings and error feedback throughout the interface.

### 4.5. Typography

| Property | Value |
| :--- | :--- |
| fontFamily | Segoe UI |
| monospaceFamily | Consolas |
| fontSmall | 12 px |
| fontNormal | 14 px |
| fontMedium | 16 px |
| fontLarge | 22 px |

### 4.6. Spacing and geometry

| Property | Logical pixels |
| :--- | ---: |
| spacingXs | 4 |
| spacingSm | 8 |
| spacingMd | 12 |
| spacingLg | 16 |
| spacingXl | 24 |
| radiusSmall | 4 |
| radiusMedium | 6 |

The design system implements the existing POIDE visual
identity rather than defining an independent Studio brand.

See the [branding policy](../BRANDING.md).

---

## 5. QML Components

The graphical source is located in:

    studio/poide_studio/qml/

### 5.1. Main window

`Main.qml` coordinates:

- Main application layout.
- Editing page and switch selection.
- Profile operation workflows.
- Application-level dialogs.
- Reactive connection and profile state.
- Application-close protection.

### 5.2. Panels

| Component | Responsibility |
| :--- | :--- |
| StudioToolbar.qml | Profile controls and connection status |
| NavigationPanel.qml | Page selection, LEDs and connection controls |
| DeckWorkspace.qml | Action tiles and editing navigation |
| ActionInspector.qml | Action configuration |
| EventLogPanel.qml | Timestamped application and device feedback |

### 5.3. Reusable components

| Component | Responsibility |
| :--- | :--- |
| ActionTile.qml | Visual action or navigation tile |
| ExecutablePicker.qml | Executable selection and manual path editing |
| SectionHeading.qml | Consistent section presentation |
| ProfileNameDialog.qml | Profile name entry |
| ProfileFileDialog.qml | Profile file selection |
| ProfileOperationCoordinator.qml | Profile operation state coordination |
| UnsavedChangesDialog.qml | Unsaved-change decisions |
| OverwriteConfirmationDialog.qml | Explicit overwrite authorization |

The profile components cooperate with the controller
to implement protected file and profile operations.

---

## 6. Toolbar

The production toolbar presents five profile operations:

| Operation | Behavior |
| :--- | :--- |
| New | Create an empty profile |
| Open | Load an existing JSON profile |
| Save | Save the active profile |
| Save As | Save to a selected destination |
| Duplicate | Create an independent profile copy |

### 6.1. Active profile display

The toolbar displays the actual active profile name.

An asterisk indicates unsaved applied changes.

The profile name display does not present an inactive
profile selector or imply that a persistent multi-profile
catalog exists.

### 6.2. Final interface simplification

Earlier development versions included Import and Export
toolbar operations.

The final interface removes these redundant graphical routes,
using Open and Save As for profile file operations.

The existing internal Python profile APIs remain available.

The temporary Preview and Enable/Disable Actions controls
are not part of the final interface.

---

## 7. Navigation Panel

The navigation panel presents:

- Fifteen editing pages.
- The physical device page.
- Four binary LED indicators.
- Compatible serial ports.
- Port list refresh.
- Device connection and disconnection controls.
- Firmware and readiness information.

The editing page and physical device page are
independent application states.

### 7.1. Binary LED presentation

The graphical LEDs are displayed in descending binary
weight order:

    8, 4, 2, 1

This represents the physical page in conventional
most-significant-bit-first binary order.

Examples:

| Physical page | Binary | LED 8 | LED 4 | LED 2 | LED 1 |
| ---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0001 | Off | Off | Off | On |
| 2 | 0010 | Off | Off | On | Off |
| 4 | 0100 | Off | On | Off | Off |
| 8 | 1000 | On | Off | Off | Off |
| 15 | 1111 | On | On | On | On |

Device disconnection resets the physical indicators
without clearing the active profile.

---

## 8. Deck Workspace

The central workspace represents the six action switches
of the current editing page.

Each action tile can display:

- Physical switch number.
- Unique action identifier.
- Action name.
- Action description.
- Action icon.
- Assignment state.
- Selection state.

### 8.1. Visual states

| State | Presentation |
| :--- | :--- |
| Unassigned | Addition glyph and informative label |
| Assigned | Action name, description and icon |
| Selected | Highlighted selection border |
| Hovered | Theme hover surface |
| Navigation | Previous or next page control |

Assigned tiles provide contextual tooltip information.

The workspace also presents the assigned-slot count
across the complete 90-slot profile.

### 8.2. Editing navigation

The visual navigation controls support circular navigation.

- Previous from page 1 selects page 15.
- Next from page 15 selects page 1.

Editing navigation does not change the physical
device page.

Changing the selected page does not remove existing
assignments from other pages.

### 8.3. Reactive tile updates

Action tiles consume the controller actionSlots model.

Valid assignment, replacement and removal operations
cause the interface to refresh its presentation.

The interface does not require an application restart
to display newly applied assignments.

---

## 9. Action and Keyboard Catalogs

Presentation catalogs are provided by:

    studio/poide_studio/action_catalog.py

### 9.1. Visual action catalog

| Visual option | Core identifier |
| :--- | :--- |
| Unassigned | No binding |
| Debug Log | `debug.log` |
| Keyboard Key | `keyboard.press` |
| Keyboard Shortcut | `keyboard.hotkey` |
| Launch Application | `application.launch` |
| Open Website | `browser.open` |

Unassigned is a graphical representation of the
absence of an action binding.

It is not a sixth registered action type.

### 9.2. Keyboard catalog

The keyboard catalog is derived from the supported
Core key values.

The validated catalog contained 190 unique key values.

Each entry separates its technical value from its
human-readable label.

Examples:

| Technical value | Display label |
| :--- | :--- |
| ctrl | Ctrl |
| shift | Shift |
| enter | Enter |
| c | C |
| f5 | F5 |
| volumedown | Volume Down |
| volumeup | Volume Up |

The technical value is used in the action parameters.

Display labels do not change Core validation rules.

---

## 10. Action Inspector

The action inspector represents the configuration of
the currently selected slot.

Its context includes the editing page, switch number,
action identifier, selected action type and parameters.

### 10.1. Debug Log

Displays a message editor for:

```json
{
    "message": "POIDE Deck is alive!"
}
```

### 10.2. Keyboard Key

Provides selection of an individual supported key:

```json
{
    "key": "volumedown"
}
```

### 10.3. Keyboard Shortcut

Provides editable key combinations:

```json
{
    "keys": ["ctrl", "shift", "s"]
}
```

### 10.4. Launch Application

Provides executable path selection and independent
argument fields:

```json
{
    "path": "notepad.exe",
    "args": []
}
```

Arguments are stored as separate values rather than
being combined into a shell command string.

### 10.5. Open Website

Provides a URL field:

```json
{
    "url": "https://github.com"
}
```

Core performs definitive URL validation.

### 10.6. Inspector operations

| Operation | Purpose |
| :--- | :--- |
| Apply Action | Validate and apply the current draft |
| Reset Draft | Restore the applied configuration |
| Clear Action | Remove the existing binding |

---

## 11. Draft and Applied State

The inspector explicitly separates temporary editing
state from the applied profile configuration.

```mermaid
flowchart TD
    A[Inspector Draft] --> B[Apply Action]
    B --> C{Validation}
    C -->|Valid| D[Update binding]
    C -->|Invalid| E[Keep existing binding]
    E --> F[Display error]
    F --> A
```

Editing a parameter does not immediately modify
the active action engine.

Only a successful Apply Action operation updates
the corresponding binding.

Reset Draft restores the applied configuration
without creating another binding.

Changing the selected slot discards unapplied
parameters and obsolete inspector feedback.

---

## 12. Validation and User Feedback

Validation operates at two levels.

### 12.1. Preventive interface validation

The graphical interface detects incomplete or clearly
invalid drafts before requesting assignment.

Examples include:

- Missing executable.
- Missing URL.
- Incomplete keyboard shortcut.
- Duplicate shortcut keys.

Apply Action is disabled when preventive validation
does not permit submission.

The application function also checks the validity
of the draft.

### 12.2. Definitive Core validation

Core remains responsible for accepting or rejecting:

- Action identifiers.
- Action types.
- Parameter contracts.
- Supported keyboard values.
- Executable paths and arguments.
- Supported URL protocols.

The controller returns structured operation results:

```json
{
    "ok": true,
    "message": "Action 02 assigned successfully."
}
```

The exact message depends on the completed operation.

### 12.3. Failure behavior

A rejected assignment preserves the previously
applied binding.

The invalid draft remains available for correction.

The inspector displays explanatory feedback using
the semantic presentation colors.

Invalid input does not create an apparent successful
assignment or modify the assigned-slot count.

---

## 13. Executable Picker

The reusable ExecutablePicker.qml component provides:

- Manual executable path entry.
- Native file dialog selection.
- Windows executable filtering.
- Conversion of local file URLs.
- Selection error reporting.

The native file dialog uses the filter:

    Windows executables (*.exe)

Selected file URLs are converted to native local paths
through the controller.

The selected path is a draft until the action is applied.

Cancelling the dialog preserves the previous draft.

Selections associated with a different action or inactive
picker are ignored.

---

## 14. Native Application Icons

Native executable icon retrieval is implemented in:

    studio/poide_studio/application_icons.py

ApplicationIconProvider extends QQuickImageProvider
and obtains file icons using QFileIconProvider.

### 14.1. Image provider URLs

QML requests icons through:

    image://appicons/<identifier>

Executable paths are converted to UTF-8 hexadecimal
identifiers.

This prevents path separators and reserved characters
from interfering with the image provider identifier.

Hexadecimal encoding is not encryption.

### 14.2. Executable resolution

Icon extraction supports:

- Existing local executable paths.
- Simple executable names resolvable through PATH.
- Case-insensitive executable extension checks.

Direct network paths and unsupported file types are
excluded from native icon extraction.

### 14.3. Cache behavior

| Property | Value |
| :--- | ---: |
| Default requested size | 64 x 64 |
| Maximum requested dimensions | 256 x 256 |
| Maximum cached variants | 128 |

The provider implements a bounded least-recently-used cache.

Cache keys consider the normalized path, file modification
metadata and requested icon dimensions.

Repeated requests may reuse an existing cached pixmap.

### 14.4. Fallback presentation

If native icon retrieval fails, the provider returns
a generic system file icon.

This allows an application binding to retain graphical
presentation when an executable icon is unavailable.

### 14.5. Application names

Presentation names are derived from executable filenames.

The final `.exe` extension is removed without changing
the underlying configured path.

| Executable | Display name |
| :--- | :--- |
| Code.exe | Code |
| Discord.exe | Discord |
| gimp-3.exe | gimp-3 |
| APPLICATION.EXE | APPLICATION |

Commercial names are not extracted from executable
version metadata.

### 14.6. Persistence isolation

Native image URLs are presentation metadata.

They do not become part of the Core binding parameters
or persistent JSON configuration.

---

## 15. Event Log

The Event Log presents timestamped information about:

- Serial connection lifecycle.
- Firmware startup.
- Navigation events.
- Physical button events.
- Execution results.
- Communication failures.

The event history is limited to 500 entries.

Collapsing and expanding the panel does not clear its
history.

Disconnection does not remove previously recorded events.

The log follows newly received events automatically.

---

## 16. Text Presentation and Safety

Action names and descriptions derived from configurable
parameters are presented as plain text.

This prevents user-controlled values resembling HTML
from being interpreted as rich-text markup in the tiles.

The graphical interface does not provide an operating
system execution sandbox.

Configuring or selecting an action tile does not execute
the corresponding physical action.

Physical action execution is coordinated by the runtime
when the connected device is ready.

---

## 17. Graphical Verification

The graphical interface is covered by permanent tests
for catalogs, executable selection, icon presentation,
Python-QML integration and actual QML components.

Verified scenarios include:

- Loading real graphical components.
- Reactive assignment updates.
- Inspector validation.
- Draft reset and selection changes.
- Circular editing navigation.
- Native image provider compatibility.
- Plain-text descriptions.
- Stale executable selection protection.
- Profile workflow coordination.

The final Phase 04 regression recorded 338 passing
Studio tests.

The maintainer also approved all 21 final physical
acceptance checks on December 9, 2026.

---

## 18. Interface Limitations

- Windows 11 is the formally validated graphical platform.
- Native icon availability depends on the operating system.
- Application selection is based on executable paths.
- An automatic installed-application catalog is not implemented.
- Commercial executable names are not extracted.
- Profiles may be opened individually; no persistent multi-profile
  selector is implemented.
- Standalone packaging remains pending.

## 19. Related Documentation

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Core Action Catalog](actions.md)
- [Configuration Reference](configuration.md)
- [Testing and Quality Assurance](testing.md)
- [Branding Policy](../BRANDING.md)

---

**POIDE - Building technology. Sharing knowledge.**
