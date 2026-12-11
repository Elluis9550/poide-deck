
# POIDE Deck — Testing & Quality Assurance

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Core-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-1474_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Distribution_Validation-38_of_38-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core_Test_Suites-14-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Framework-pytest-E5BA99?style=for-the-badge&logo=pytest&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Windows_11-C27850?style=for-the-badge">

  <p><strong>Software verification, regression testing and physical acceptance</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="core-architecture.md">Core Architecture</a> |
    <a href="cli.md">CLI Reference</a>
  </p>

</div>

---

## 1. Overview

<img align="right" src="../assets/mascot/debugger.png"
     width="180" alt="POIDE testing and debugging">

POIDE Deck uses an incremental verification strategy.

Phase 03 established the Core baseline, Phase 04 expanded verification
to the graphical Studio application, and Phase 05 extended quality
assurance to autonomous desktop operation, application persistence,
automatic device recovery, standalone packaging and Windows distribution.

The latest recorded cumulative regression comprises:

- POIDE Deck Core: **680 passing tests**.
- POIDE Deck Studio: **794 passing tests**.
- Combined automated regression: **1474 passing tests**.
- Distribution-specific manual validation: **38/38 checks passed**.

Historical regression results remain documented independently
from the current cumulative baseline.

The following Phase 03 results are retained as historical evidence.

Each functional milestone introduced new software
capabilities together with manual verification,
automated tests and, where applicable, physical
acceptance procedures.

The testing strategy was designed to verify
individual components while preserving the
behavior established during previous milestones.

The completed Phase 03 implementation contains
680 passing automated test cases distributed
across 14 test modules.

The original Cardboard Edition prototype was
also used throughout development to validate
the interaction between the physical controller
and the desktop automation engine.

<br clear="all">

<table>
  <tr>
    <td align="center" width="25%">
      <h1>680</h1>
      Passing automated tests
    </td>
    <td align="center" width="25%">
      <h1>14</h1>
      Test modules
    </td>
    <td align="center" width="25%">
      <h1>7/7</h1>
      Functional milestones
    </td>
    <td align="center" width="25%">
      <h1>25/25</h1>
      Final physical acceptance
    </td>
  </tr>
</table>

| Property | Value |
| :--- | :--- |
| Core version | 0.1.0 |
| Reference firmware | v0.4 |
| Development phase | Phase 03 |
| Automated testing framework | pytest |
| Validated operating system | Windows 11 |
| Validated Python version | 3.11.9 |
| Final automated regression | 680/680 |
| Final recorded regression duration | 1.49 seconds |
| Final regression date | November 30, 2026 |
| Formal code coverage | Not measured |
| Independent certification | Not performed |

---

## Studio Testing - Phase 04

### 1. Scope

Phase 04 extended the POIDE Deck verification strategy
to the graphical Studio application.

Studio testing covers:

- Core integration.
- Visual action configuration.
- Graphical components and reactive state.
- Native executable icon extraction.
- Persistent profile management.
- Serial communication.
- Physical device synchronization.
- Background action execution.
- Application lifecycle and error recovery.

The existing Core regression suite was preserved
throughout Studio development.

### 2. Validated Environment

| Property | Value |
| :--- | :--- |
| Studio version | v0.1.0 |
| Core version | v0.1.0 |
| Firmware | v0.4 |
| Operating system | Windows 11 |
| Python | 3.11.9 |
| PySide6 | 6.12.1 |
| Qt | 6.12.1 |
| Testing framework | pytest 9.2.0 |
| Reference hardware | Cardboard Edition |

### 3. Verification Strategy

Studio uses complementary verification approaches:

- Manual component verification.
- Automated Python unit tests.
- Automated Python integration tests.
- Real QML component tests.
- Simulated serial communication.
- Background runtime execution tests.
- Isolated temporary configuration files.
- Manual graphical acceptance.
- Physical hardware acceptance.
- Complete component regression testing.

Automated and physical verification address different
aspects of the application.

Simulated communication tests do not replace physical
hardware acceptance.

### 4. Permanent Studio Test Modules

The final module distribution is reconstructed from
the recorded development and regression results.

| Module | Test cases |
| :--- | ---: |
| test_studio_controller.py | 69 |
| test_action_catalog.py | 28 |
| test_executable_picker.py | 28 |
| test_application_icons.py | 57 |
| test_qml_integration.py | 24 |
| test_qml_components.py | 30 |
| test_profile_management.py | 42 |
| test_device_integration.py | 36 |
| test_runtime_integration.py | 24 |
| **Total** | **338** |

Nine permanent test modules cover the Studio implementation.

### 5. Controller Verification

Module:

    studio/tests/test_studio_controller.py

Recorded test cases: 69.

Principal verification areas:

- Controller initialization.
- Core integration.
- Registered action types.
- Action slot identifiers.
- Page and switch mapping.
- Assignment validation.
- Binding replacement.
- Assignment removal.
- Assigned-slot count.
- Invalid-operation protection.
- Reactive model notifications.

### 6. Action Catalog Verification

Module:

    studio/tests/test_action_catalog.py

Recorded test cases: 28.

Principal verification areas:

- Catalog structure.
- Registered action compatibility.
- Unique action identifiers.
- Friendly action labels.
- Keyboard catalog consistency.
- Supported key validation.
- Deterministic ordering.
- Independent catalog snapshots.
- Catalog-based assignment compatibility.

### 7. Executable Picker Verification

Module:

    studio/tests/test_executable_picker.py

Recorded test cases: 28.

Principal verification areas:

- Local file URL conversion.
- Native path separators.
- Whitespace and special characters.
- Unicode filenames.
- Nested directories.
- Empty and invalid URLs.
- Non-local URL rejection.
- Assignment isolation.
- Invalid path protection.

### 8. Native Application Icon Verification

Module:

    studio/tests/test_application_icons.py

Recorded test cases: 57.

Principal verification areas:

- Image provider identifiers.
- UTF-8 path encoding.
- Identifier round trips.
- Requested-size normalization.
- Native icon retrieval.
- Cache reuse.
- Independent cached variants.
- File modification invalidation.
- Bounded LRU cache behavior.
- Cache clearing.
- Missing executable handling.
- Unsupported file extensions.
- Direct network path rejection.
- Invalid identifier handling.
- Generic fallback presentation.
- Real Windows executable icons.

### 9. Python-QML Integration Verification

Module:

    studio/tests/test_qml_integration.py

Recorded test cases: 24.

Principal verification areas:

- Controller property exposure.
- Action and keyboard catalogs.
- Reactive action slot updates.
- Assignment and removal operations.
- QVariant parameter conversion.
- Core validation feedback.
- Local executable path conversion.
- Native image provider integration.
- Fallback image loading.
- Invalid replacement protection.

### 10. Real QML Component Verification

Module:

    studio/tests/test_qml_components.py

Recorded test cases: 30.

Principal verification areas:

- Loading real graphical components.
- Shared theme availability.
- Inspector validation.
- Keyboard shortcut editing.
- Invalid draft submission protection.
- Applied configuration restoration.
- Selection and draft isolation.
- Action removal.
- Visible tile creation.
- Circular editing navigation.
- Reactive tile presentation.
- Plain-text action descriptions.
- Native application icon presentation.
- Executable picker filtering.
- Stale selection protection.
- File selection cancellation.

### 11. Profile Management Verification

Module:

    studio/tests/test_profile_management.py

Final recorded test cases: 42.

The module initially contributed 43 cases.

One redundant graphical profile-operation scenario
was removed during final interface simplification.

Existing internal profile operations were retained.

Principal verification areas:

- Profile initialization.
- Dirty-state transitions.
- Profile creation and loading.
- Save and Save As.
- Profile duplication.
- Internal Import and Export operations.
- File identity comparison.
- Overwrite protection.
- Unsaved-change handling.
- Invalid configuration recovery.
- Operation cancellation.
- Graphical profile coordination.

Qt-managed dialogs are used where appropriate to
avoid interference from native Windows dialogs
during automated verification.

### 12. Device Integration Verification

Module:

    studio/tests/test_device_integration.py

Recorded test cases: 36.

Principal verification areas:

- Compatible serial port discovery.
- Natural ordering and duplicate removal.
- Selection preservation.
- Discovery failure and recovery.
- Background device connection.
- Concurrent connection rejection.
- Unexpected device removal.
- Reconnection.
- Physical page synchronization across pages 1-15.
- Firmware restart handling.
- Structured action events.
- Invalid and unknown serial events.
- Event log timestamps.
- Bounded history capacity.
- Independent history snapshots.
- Controlled shutdown.

Communication dependencies are simulated so that
the test module does not require physical hardware.

### 13. Runtime Integration Verification

Module:

    studio/tests/test_runtime_integration.py

Recorded test cases: 24.

Principal verification areas:

- Actual Core action execution.
- Unassigned action handling.
- Non-action event rejection.
- Binding identifier consistency.
- Background worker execution.
- FIFO ordering.
- Binding snapshot isolation.
- Pending queue capacity.
- Pending execution cancellation.
- Failure recovery.
- Runtime shutdown.
- Automatic availability after firmware readiness.
- Navigation event isolation.
- Assignment synchronization.
- Firmware restart recovery.
- Disconnection and reconnection.
- Profile replacement.
- Execution feedback.

### 14. Studio Regression Progression

| Development stage | Passing tests |
| :--- | ---: |
| Controller baseline | 69 |
| Action catalog and executable picker | 125 |
| Native application icon provider | 182 |
| Python-QML integration | 206 |
| Real QML components | 236 |
| Profile management | 279 |
| Device integration | 315 |
| Runtime integration | 339 |
| Final interface simplification | 338 |

These values represent successive regression baselines.

They must not be added together.

The reduction from 339 to 338 reflects removal of
a redundant graphical test following interface
simplification, not a failed regression.

### 15. Selected Development Acceptance Sessions

| Verification session | Reported passed checks |
| :--- | ---: |
| Visual model and icon acceptance | 10 |
| Inspector validation and feedback | 15 |
| Adverse inspector scenarios | 12 |
| Integral visual assignment acceptance | 16 |
| Profile state and dirty tracking | 15 |
| Profile naming dialog | 15 |
| Integrated profile workflow | 24 |
| Application-close protection | 17 |

These are selected development verification sessions.

They include manual and scripted acceptance procedures
and may revisit previously verified functionality.

They are not additional permanent pytest test counts.

### 16. Final Component Regression

The final Phase 04 regression was executed on
December 9, 2026.

| Component | Passed | Failed | Duration |
| :--- | ---: | ---: | ---: |
| Core v0.1.0 | 680 | 0 | 1.41 s |
| Studio v0.1.0 | 338 | 0 | 25.23 s |
| **Total** | **1018** | **0** | **26.64 s** |

The combined duration represents the sum of the
reported component test durations.

It is not an independently measured end-to-end
application performance benchmark.

Additional verification:

- Dependency integrity: PASSED.
- Python source compilation: PASSED.

Recorded Core output:

```text
680 passed in 1.41s
```

Recorded Studio output:

```text
338 passed in 25.23s
```

Dependency verification output:

```text
No broken requirements found.
```

### 17. Final Physical Acceptance

The project maintainer approved all 21 final physical
acceptance checks.

#### 17.1. Interface and profiles

- [x] Studio starts without errors.
- [x] Final toolbar presents the five supported profile operations.
- [x] Profile creation, saving and opening work correctly.
- [x] Unsaved configuration changes are protected.
- [x] Native application icons display correctly.

#### 17.2. Hardware and communication

- [x] The physical device is detected and connected.
- [x] Firmware v0.4 reaches Ready.
- [x] NEXT and PREV operate correctly.
- [x] Physical and virtual LED indicators match.
- [x] The editing page remains independent.

#### 17.3. Action execution

- [x] Debug Log executes correctly.
- [x] Individual keyboard input executes correctly.
- [x] Keyboard shortcuts execute correctly.
- [x] Application launching works correctly.
- [x] Browser launching works correctly.
- [x] Unassigned switches report UNASSIGNED.
- [x] Actions execute automatically without manual activation.

#### 17.4. Recovery and shutdown

- [x] Profile changes update subsequent action execution.
- [x] Disconnection prevents new executions.
- [x] Reconnection restores execution after Ready.
- [x] Studio closes correctly.

| Acceptance group | Passed | Failed |
| :--- | ---: | ---: |
| Interface and profiles | 5 | 0 |
| Hardware and communication | 5 | 0 |
| Action execution | 7 | 0 |
| Recovery and shutdown | 4 | 0 |
| **Total** | **21** | **0** |

### 18. Reproducing Studio Tests

From the repository root:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements-dev.txt

& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests -q
```

To collect tests without executing them:

```powershell
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests --collect-only -q
```

To execute an individual test module:

```powershell
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests/test_runtime_integration.py -v
```

Dependency verification:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip check
```

These commands are provided for future reproducibility.

### 19. Verification Limitations

The recorded results establish functional acceptance
within the defined Phase 04 scope.

They do not establish:

- Complete absence of software defects.
- Formal code coverage percentages.
- Cross-platform compatibility.
- Long-duration serial reliability.
- Formal execution latency benchmarks.
- Comprehensive stress-test results.
- Independent security certification.
- Independent hardware certification.

All automated execution results were reported by
the project maintainer.

Physical acceptance was performed using the actual
reference prototype.

### 20. Phase 04 Quality Assessment

```text
Studio test modules:       9
Studio automated tests:  338
Core automated tests:    680
Combined passing tests: 1018
Failed tests:              0

Final physical checks: 21/21
Dependency integrity: PASSED
Python compilation:  PASSED

PHASE 04 TECHNICAL ACCEPTANCE: COMPLETED
```

Related documentation:

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Interface](studio-interface.md)
- [Studio Profiles](studio-profiles.md)
- [Studio Device Integration](studio-device.md)
- [Studio Runtime](studio-runtime.md)

---

## Studio Testing — Phase 05

Phase 05 extended the existing Studio verification infrastructure
to cover application lifecycle management, persistent preferences,
automatic device recovery and Windows distribution.

Previously validated Core and firmware production components
remained unchanged.

### Verification objectives

- Preserve existing Studio and Core behavior.
- Validate autonomous desktop operation.
- Verify controlled application shutdown.
- Prevent duplicate application instances.
- Validate application settings persistence.
- Verify startup profile recovery.
- Validate automatic device connection and reconnection.
- Verify Windows startup registration.
- Validate standalone resource resolution.
- Verify installer configuration and lifecycle behavior.
- Evaluate distribution integrity and dependency optimization.
- Confirm installation in an isolated Windows environment.

---

### Background operation and application lifecycle

The application lifecycle was extended beyond the visibility
of the graphical window.

Verification covered:

- Native system tray initialization.
- System tray availability handling.
- Device status synchronization.
- Closing the main window without terminating Studio.
- Continued execution of physical actions while hidden.
- Restoration of hidden and minimized windows.
- Single-instance enforcement.
- Activation of the existing application instance.
- Protection of unsaved profile changes.
- Explicit application exit.
- Serial connection and runtime worker shutdown.

Physical acceptance confirmed that POIDE Deck remained
operational while Studio was hidden.

The application released its serial connection when
the user explicitly terminated Studio.

Recorded regression baseline:

| Component | Passing tests |
| :--- | ---: |
| Core | 680 |
| Studio | 391 |
| **Combined** | **1071** |

---

### Application paths and persistent preferences

Application settings were separated from the installation
directory and packaged resources.

The default Windows settings location is:

```text
%LOCALAPPDATA%\POIDE\POIDE Deck Studio\settings.json
```

Permanent tests cover:

- Application data directory resolution.
- Application data directory creation.
- Absolute path enforcement.
- Preservation of existing directories.
- Unavailable application data locations.
- Directory creation failures.
- Settings schema validation.
- Invalid setting values and unsupported schema versions.
- Missing and malformed settings files.
- Atomic settings persistence.
- Preservation of previous preferences after failed operations.
- Controller notifications and error handling.
- Restoration of application defaults.

Temporary directories are used to isolate settings tests
from the maintainer's personal application preferences.

---

### Startup profile recovery

Session recovery verification covers the three supported
startup profile modes:

| Mode | Expected behavior |
| :--- | :--- |
| Empty | Initialize without recovering a persistent profile |
| Last used | Recover the last successfully remembered profile |
| Default | Recover the explicitly configured default profile |

Additional verification includes:

- Missing startup profile files.
- Invalid profile paths.
- Failed profile loading.
- Preservation of active profile state.
- Remembering successfully opened or saved profiles.
- Avoiding persistence of unsaved profile modifications.
- Prevention of automatic device connection when startup
  recovery fails.

Native profile selection was evaluated separately.

The controller rejects remote URLs, relative paths,
directories, missing files and unsupported file extensions.

Profile selection does not modify the selected file
or persist preferences before confirmation.

The recorded profile-path acceptance contained
12 successful scenarios.

---

### Automatic device connection

Automatic device connection uses compatible serial device
discovery together with persistent USB metadata.

Verification covered:

- Empty device discovery.
- Selection of a single compatible device.
- Selection of a previously identified device.
- Ambiguous device discovery.
- Multiple unknown devices.
- USB identity matching.
- Serial port reassignment.
- Disabled automatic connection.
- Discovery exceptions.
- Connection request failures.
- Connection feedback.
- Persistence following successful device readiness.

The preliminary automatic connection acceptance
completed 21 scenarios successfully.

Temporary preferences and simulated serial services
were used without opening physical serial connections.

Physical verification subsequently confirmed:

- Automatic connection to the available ESP32.
- Firmware readiness.
- Recovery of the configured startup profile.
- Execution of physical action assignments.
- Persistence of the preferred USB identity.
- Successful recovery after restarting Studio.

---

### Automatic device reconnection

Automatic reconnection is independent of the startup
automatic connection preference.

Verification covered:

- Disabled automatic reconnection.
- Unexpected serial disconnection.
- Progressive retry intervals.
- Maximum retry delay enforcement.
- Rejection of unrelated hardware.
- Rejection of ambiguous device identity matches.
- Preferred device recovery after COM port reassignment.
- Retry scheduling after connection failures.
- Recovery completion following firmware readiness.
- Persistence of the recovered serial port.
- Intentional disconnection.
- Cancellation of pending recovery.
- Recovery eligibility following manual connection.
- Application shutdown protection.

The preliminary automatic reconnection acceptance
completed 17 scenarios successfully.

An intentional disconnection must not initiate
automatic reconnection.

USB identity matching improves device selection but
does not constitute cryptographic device authentication.

---

### Windows startup integration

Windows startup registration is managed per user under:

```text
HKCU\Software\Microsoft\Windows\CurrentVersion\Run
```

Automated verification uses simulated registry operations
to prevent unintended modifications to the host computer.

Verification covers:

- Windows startup service availability.
- Development startup command generation.
- Packaged executable startup command generation.
- Startup registration creation and removal.
- Preservation of unrelated preferences.
- Registry operation failures.
- Preference persistence failures.
- Registration rollback.
- Settings reset behavior.
- Unsupported platform handling.

Physical acceptance confirmed:

- Successful creation of Windows startup registration.
- Visibility in Windows startup applications.
- Startup using the windowless Python executable.
- Automatic execution after Windows sign-in.
- Optional startup with the main window hidden.
- Absence of an additional console window.
- Session and device recovery after startup.
- Activation of the existing Studio instance.
- Successful removal of startup registration.

---

### Graphical settings verification

The graphical settings dialog integrates the persistent
settings controller with the Studio main window.

Verification covers:

- Loading existing preference values.
- Staged preference editing.
- Saving updated preferences.
- Cancelling pending preference changes.
- Restoring default preferences.
- Native startup profile file selection.
- Preferred device information presentation.
- Error feedback.
- Interaction with concurrent profile operations.
- Window lifecycle protection.

The permanent settings GUI test module recorded:

```text
28 passed in 12.06s
```

The application settings and session persistence milestone
concluded with the following cumulative regression:

| Component | Passing tests |
| :--- | ---: |
| Core | 680 |
| Studio | 683 |
| **Combined** | **1363** |

---

### Permanent Phase 05 test modules

The following modules were added to the Studio
test infrastructure during Phase 05:

| Test module | Verification responsibility |
| :--- | :--- |
| `test_application_paths.py` | Application data paths and directory handling |
| `test_application_settings.py` | Settings model validation |
| `test_application_settings_service.py` | JSON persistence and atomic file operations |
| `test_settings_controller.py` | Settings updates, rollback and profile selection |
| `test_session_service.py` | Profile recovery and session persistence |
| `test_serial_devices.py` | Compatible USB serial device metadata |
| `test_device_connection_service.py` | Automatic connection and recovery |
| `test_windows_startup_service.py` | Windows startup registration |
| `test_settings_gui.py` | Graphical settings integration |
| `test_runtime_paths.py` | Source and packaged resource paths |
| `test_packaging_integration.py` | Standalone application integration |
| `test_installer_configuration.py` | Installer specification |
| `test_installer_lifecycle.py` | Installation and uninstallation lifecycle |

This inventory identifies the new settings, packaging
and installer verification modules.

Existing Phase 04 tests and background lifecycle tests
remain part of the complete Studio regression suite.

Recorded grouped verification results include:

| Test group | Passing tests |
| :--- | ---: |
| Application paths | 9 |
| Settings service and controller | 67 |
| Device connection and Windows startup | 66 |
| Graphical settings | 28 |

These grouped results are included in the cumulative
Studio regression and must not be added to it again.

---

### Standalone application packaging

The standalone Windows application uses PyInstaller's
one-directory distribution layout.

The build environment includes:

| Component | Version |
| :--- | :--- |
| Python | 3.11.9 |
| PySide6 / Qt | 6.12.1 |
| PyInstaller | 6.22.3 |
| PyInstaller hooks contrib | 2026.11 |

Resource verification covers:

- Source execution mode.
- Simulated packaged execution mode.
- Packaged resource root resolution.
- Main QML entry point.
- Institutional branding assets.
- Existing QML relative resource paths.
- Missing packaged resource root detection.
- Core integration in frozen execution mode.

Preliminary resource verification completed
12 successful scenarios.

Core packaging integration completed 10 successful
scenarios, including source execution, simulated frozen
execution and independent action engine initialization.

These preliminary checks were followed by physical
standalone application verification outside the
source repository.

Confirmed standalone behavior included:

- Application initialization.
- Complete QML interface loading.
- Branding resource availability.
- Preferences and profile recovery.
- Automatic device connection.
- Physical action execution.
- Background operation and controlled shutdown.

Recorded cumulative regression:

| Component | Passing tests |
| :--- | ---: |
| Core | 680 |
| Studio | 727 |
| **Combined** | **1407** |

---

### Windows installer verification

The Windows installer was developed using
Inno Setup 6.7.3.

Automated installer verification covers configuration
and lifecycle requirements, including:

- Permanent application identifier.
- Application metadata.
- Per-user installation.
- Windows x64 architecture.
- English and Spanish language configuration.
- Institutional installer assets.
- Complete standalone distribution inclusion.
- Application shortcuts.
- Uninstallation configuration.
- Existing startup command migration.
- Preservation of disabled startup registration.
- Ownership-aware startup cleanup.
- Preservation of personal application data.

Compiler validation confirmed that the installer
specification and lifecycle code were accepted
by the Inno Setup compiler.

The first installer was generated successfully
with a recorded size of 115.32 MiB.

Physical installer verification confirmed installation,
application execution, Windows integration,
preference recovery and automatic device connection.

---

### Final cumulative automated regression

The final recorded full regression for the installer
development baseline produced:

| Component | Passed | Failed | Execution time |
| :--- | ---: | ---: | ---: |
| POIDE Deck Studio | 794 | 0 | 50.29 s |
| POIDE Deck Core | 680 | 0 | 1.97 s |
| **Combined** | **1474** | **0** | **52.26 s** |

Additional verification confirmed:

- No broken Python package requirements.
- Successful Python source compilation.
- No Git whitespace errors.
- Preservation of Core production source code.
- Preservation of firmware production source code.

The reported execution times are specific to the
maintainer's development environment.

They are not application performance benchmarks.

---

### Phase 05 regression progression

| Development baseline | Studio | Core | Combined |
| :--- | ---: | ---: | ---: |
| Phase 04 final regression | 338 | 680 | 1018 |
| Background operation | 391 | 680 | 1071 |
| Application settings and session persistence | 683 | 680 | 1363 |
| Standalone packaging | 727 | 680 | 1407 |
| Windows installer | 794 | 680 | 1474 |

Studio gained 456 passing automated tests relative
to the final Phase 04 baseline.

The existing 680-test Core baseline remained unchanged.

---

### Reproducing the cumulative regression

The following commands are provided for future maintenance.

They do not represent an additional test execution
beyond the recorded regression results.

From the repository root using Windows PowerShell:

```powershell
Push-Location .\studio

try {
    & .\.venv\Scripts\python.exe -m pytest -q

    if ($LASTEXITCODE -ne 0) {
        throw "Studio regression failed."
    }

    & .\.venv\Scripts\python.exe -m pip check

    if ($LASTEXITCODE -ne 0) {
        throw "Studio dependency verification failed."
    }

    & .\.venv\Scripts\python.exe -m compileall -q poide_studio tests main.py

    if ($LASTEXITCODE -ne 0) {
        throw "Studio compilation failed."
    }
}
finally {
    Pop-Location
}

Push-Location .\core

try {
    & .\.venv\Scripts\python.exe -m pytest -q

    if ($LASTEXITCODE -ne 0) {
        throw "Core regression failed."
    }
}
finally {
    Pop-Location
}

git diff --check
```

The corresponding Python virtual environments and development
dependencies must already be installed.

---

### Distribution artifact verification

Distribution inspection was performed independently
from automated source-level regression testing.

Verification included:

- Standalone executable existence.
- Internal runtime resource availability.
- Complete QML interface resources.
- Institutional branding assets.
- Executable version metadata.
- Installer version metadata.
- Distribution file inventory.
- SHA256 artifact integrity.
- Authenticode signature inspection.
- Exclusion of unnecessary native libraries.
- Preservation of required license materials.
- Correspondence of recorded Qt runtime and source versions.

The optimized executable identifies:

| Metadata | Value |
| :--- | :--- |
| Product name | POIDE Deck Studio |
| Product version | 0.1.0 |
| Company | POIDE |
| Original filename | POIDE Deck Studio.exe |

Project-generated executables remain unsigned.

File hashes establish integrity against a known reference,
not independent publisher authentication.

---

### Windows Sandbox validation

Because a second physical computer was unavailable,
the maintainer used Windows Sandbox to evaluate installation
in an isolated Windows environment.

The original installer acceptance covered:

- Offline installer execution.
- Successful installation.
- No requirement for a preinstalled Python environment.
- Execution from the installed location.
- Complete graphical interface loading.
- Institutional branding.
- Empty initial profile.
- Default application preferences.
- Disabled startup registration by default.
- Operation without a connected device.
- Profile creation and saving.
- System tray operation.
- Controlled application exit.
- Successful uninstallation.
- Preservation of personal profiles and preferences.

Recorded result:

**15/15 checks passed.**

Windows Sandbox complements the physical host testing
but does not establish compatibility with independent
physical USB or graphics hardware configurations.

---

### Distribution optimization verification

The initial distribution included Qt modules and Python
dependencies that were unnecessary for the implemented
Studio functionality.

Optimization verification evaluated:

- Optional PyAutoGUI dependency exclusions.
- Keyboard press and hotkey compatibility.
- Required QML module retention.
- Native dialog dependencies.
- Qt Quick control styles.
- Exclusion of unnecessary Qt libraries and plugins.
- Preserved application behavior.
- Direct3D 11 rendering.
- WARP software rendering.

The legacy Mesa and LLVM software OpenGL renderer
was excluded after successful Direct3D and WARP verification.

The original distribution was preserved while experimental
optimized distributions were evaluated.

Recorded acceptance results:

- Minimal standalone distribution: **11/11**.
- Direct3D and WARP rendering: **2/2**.

---

### Optimized installer acceptance

The optimized standalone distribution incorporated:

- Reduced Python dependency inventory.
- Restricted Qt and QML module collection.
- Removal of unused native plugins.
- Windows executable version metadata.
- Third-party license resources.
- Preserved application branding.

The optimized installer was compiled and evaluated
in Windows Sandbox.

Recorded result:

**10/10 checks passed.**

The complete distribution-specific validation record is:

| Validation | Passed | Total |
| :--- | ---: | ---: |
| Original installer in Windows Sandbox | 15 | 15 |
| Minimal standalone distribution | 11 | 11 |
| Direct3D and WARP verification | 2 | 2 |
| Optimized installer in Windows Sandbox | 10 | 10 |
| **Combined** | **38** | **38** |

These 38 manual distribution checks are separate
from the 1474 automated regression tests.

They must not be presented as automated pytest cases.

---

### Distribution optimization results

| Metric | Original | Optimized |
| :--- | ---: | ---: |
| Standalone distribution | 427.54 MiB | 137.47 MiB |
| Installer | 115.32 MiB | 33.55 MiB |
| Distribution files | 2987 | 2161 |
| Installer compilation time | 80.24 s | 22.28 s |

The standalone distribution was reduced by approximately
67.85%, while the installer was reduced by approximately
70.91%.

Installer compilation time was reduced by approximately
72.23% in the recorded development environment.

The values correspond to the inspected release candidate
before subsequent documentation integration.

---

### Third-party materials verification

Distribution support verification included:

- Collection of upstream license texts.
- Preservation of Qt component attribution materials.
- Collection of upstream software bills of materials.
- Verification of required license resources.
- Byte-for-byte comparison of bundled license files.
- Qt runtime version correspondence.
- Integrity testing of the third-party source archive.
- SHA256 source archive manifest generation.
- Native runtime file inventory.
- Authenticode inspection of Microsoft runtime files.
- Integrity verification of added LGPL documentation.

The separate Qt source archive measured 107.90 MiB.

The results establish the recorded inventory and integrity
of collected materials.

They do not constitute independent legal certification
or establish that all redistribution obligations
have been fulfilled.

---

### Phase 05 verification boundaries

The completed verification established the observed
functionality of the tested development, standalone
and installed application environments.

Remaining boundaries include:

- Independent physical computer acceptance was not performed.
- Physical ESP32 communication was verified on the host.
- Windows Sandbox was not used to establish USB compatibility.
- Linux and macOS were not validated.
- Additional hardware and graphics configurations remain untested.
- Project executables do not currently have digital signatures.
- Formal coverage and stress testing were not performed.
- Public binary redistribution remains subject to
  applicable third-party licensing requirements.

---

### Phase 05 consolidated quality record

| Quality indicator | Recorded result |
| :--- | :--- |
| Core automated regression | 680/680 |
| Studio automated regression | 794/794 |
| Combined automated regression | 1474/1474 |
| Distribution-specific manual verification | 38/38 |
| Dependency verification | Passed |
| Python compilation | Passed |
| Installer compilation | Passed |
| Offline Windows Sandbox installation | Passed |
| Physical host device operation | Passed |
| Original Core compatibility | Preserved |
| Original firmware compatibility | Preserved |

The documented results correspond to executions performed
and observations reported by the project maintainer.

No additional regression or physical acceptance is claimed
by this documentation update.

For detailed distribution evidence, see:

- [Background Operation](studio-background.md).
- [Application Settings](studio-settings.md).
- [Automatic Device Connection](device-connection.md).
- [Standalone Distribution](distribution.md).
- [Windows Installer](windows-installer.md).
- [Distribution Validation](distribution-validation.md).

---

## 2. Quality Assurance Objectives

The testing strategy was established around
the following objectives:

- Verify the behavior of individual software components.
- Reject invalid and inconsistent input.
- Validate the firmware communication contract.
- Verify action registration and binding management.
- Confirm correct keyboard and launcher integration.
- Prevent partially applied configurations.
- Protect existing configuration files during tested failures.
- Verify controlled application startup and shutdown.
- Detect regressions introduced by new functionality.
- Confirm physical interaction using the actual prototype.
- Document limitations and unresolved technical risks.
- Preserve reproducible development evidence.

The project prioritizes functional verification
within an explicitly defined development scope.

Passing tests do not establish that the software
is free from all defects.

---

## 3. Testing Philosophy

POIDE Deck Core uses several complementary
verification approaches.

### 3.1. Manual component verification

During development, individual methods,
classes and validation rules were exercised
directly through the Python interpreter.

These checks provided immediate feedback
before expanding the automated test suite.

### 3.2. Automated unit testing

Unit tests verify focused behavior within
individual components.

They cover valid inputs, invalid inputs,
boundary conditions, exception handling
and expected state changes.

### 3.3. Automated integration testing

Integration tests verify collaboration
between multiple Core components.

They establish that independently implemented
modules operate correctly when combined
through their existing interfaces.

### 3.4. Regression testing

Previously implemented tests are retained
and executed again after introducing
additional functionality.

This provides protection against detected
and anticipated regressions.

### 3.5. Physical acceptance testing

Physical acceptance checks use the actual
POIDE Deck Cardboard Edition prototype.

They verify behavior that cannot be established
solely through simulated serial communication
or mocked operating system actions.

### 3.6. Complementary verification

```mermaid
flowchart TD
    A[Functional Requirement]

    A --> B[Manual Component Verification]
    B --> C[Automated Unit Tests]
    C --> D[Automated Integration Tests]
    D --> E[Complete Regression]

    E --> F{Regression Successful?}

    F -->|No| G[Investigate and Correct]
    G --> C

    F -->|Yes| H[Physical Acceptance When Applicable]
    H --> I{Acceptance Successful?}

    I -->|No| G
    I -->|Yes| J[Document Results]
    J --> K[Milestone Completion]
```

This diagram summarizes the verification
approach used throughout development.

It is not an automated release pipeline.

---

## 4. Reference Testing Environment

The recorded Phase 03 results were obtained
in the project maintainer's local development
environment.

### 4.1. Software environment

| Component | Recorded version or configuration |
| :--- | :--- |
| Operating system | Windows 11 |
| Python | 3.11.9 |
| pytest | 9.2.0 |
| PyAutoGUI | 0.9.54 |
| Python environment | Local virtual environment |
| Terminal | PowerShell |
| PyAutoGUI FAILSAFE | Enabled |
| PyAutoGUI PAUSE | 0.1 seconds |

Production dependencies are declared in
`core/requirements.txt`.

Development dependencies are declared in
`core/requirements-dev.txt`.

Dependency versions are not currently pinned.

The recorded versions describe the development
environment and do not guarantee identical
behavior with every future dependency version.

### 4.2. Hardware environment

| Component | Reference configuration |
| :--- | :--- |
| Hardware edition | Cardboard Edition |
| Microcontroller | ESP32 |
| Firmware | v0.4 |
| Mechanical switches | 8 |
| Binary LEDs | 4 |
| Navigation pages | 15 |
| Action identifiers | 90 |
| USB-to-UART interface | Silicon Labs CP210x |
| USB vendor ID | `0x10C4` |
| USB product ID | `0xEA60` |
| Recorded serial port | COM5 |
| Serial baud rate | 115200 |

COM5 corresponds to the development environment.

Other installations may use different
serial port identifiers.

The exact ESP32 development board model
has not yet been formally recorded.

---

## 5. Testing Dependencies

The automated test suite uses pytest
as its primary testing framework.

### 5.1. Production dependencies

| Dependency | Testing relevance |
| :--- | :--- |
| PySerial | Serial device enumeration and transport interfaces |
| PyAutoGUI | Keyboard automation interfaces |

### 5.2. Development dependencies

| Dependency | Testing relevance |
| :--- | :--- |
| pytest | Test discovery, assertions, fixtures and execution |

The development requirements include
the production dependencies.

### 5.3. Standard library testing utilities

The tests also use capabilities from
Python's standard library, including:

- `unittest.mock`.
- `MagicMock`.
- Temporary filesystem resources.
- Path handling.
- JSON serialization.
- Exception simulation.

The persistent configuration milestone
did not introduce additional external
testing dependencies.

### 5.4. Test isolation

Automated tests simulate external
dependencies where appropriate.

This reduces reliance on:

- Connected physical hardware.
- Real keyboard input.
- Installed external applications.
- Browser availability.
- External websites.
- Personal configuration files.

Although a physical ESP32 is not required
for the automated suite, the Python
environment must still support the
dependencies imported by Core.

PyAutoGUI may require an appropriate
desktop environment.

Headless execution has not been
formally validated.

---

## 6. Test Directory Structure

The automated tests are located in:

```text
core/tests/
```

The final Phase 03 test structure is:

```text
core/
├── tests/
│   ├── test_core.py
│   ├── test_serial_manager.py
│   ├── test_event_parser.py
│   ├── test_event_integration.py
│   ├── test_actions.py
│   ├── test_action_engine.py
│   ├── test_action_integration.py
│   ├── test_keyboard_actions.py
│   ├── test_keyboard_integration.py
│   ├── test_launcher_actions.py
│   ├── test_launcher_integration.py
│   ├── test_config_validation.py
│   ├── test_config_manager.py
│   └── test_config_integration.py
├── requirements.txt
└── requirements-dev.txt
```

Each test module focuses on a specific
component or integration boundary.

The filenames are descriptive rather
than ordered by execution priority.

---

## 7. Automated Test Inventory

The following table consolidates the
14 test modules introduced throughout
Phase 03.

| Test module | Milestone | Cases |
| :--- | :---: | ---: |
| `test_core.py` | 03.01 | 4 |
| `test_serial_manager.py` | 03.02 | 15 |
| `test_event_parser.py` | 03.03 | 145 |
| `test_event_integration.py` | 03.03 | 5 |
| `test_actions.py` | 03.04 | 18 |
| `test_action_engine.py` | 03.04 | 56 |
| `test_action_integration.py` | 03.04 | 20 |
| `test_keyboard_actions.py` | 03.05 | 75 |
| `test_keyboard_integration.py` | 03.05 | 32 |
| `test_launcher_actions.py` | 03.06 | 107 |
| `test_launcher_integration.py` | 03.06 | 36 |
| `test_config_validation.py` | 03.07 | 64 |
| `test_config_manager.py` | 03.07 | 62 |
| `test_config_integration.py` | 03.07 | 41 |
| **Total** | | **680** |

These figures represent collected pytest
test cases.

Parameterized tests may generate multiple
individual test cases from a single
Python test function.

Consequently, 680 collected cases does
not necessarily mean that 680 separate
test functions were written.

---

## 8. Evolution of the Regression Suite

New tests were incorporated incrementally
without discarding the established regression
suite.

| Milestone | New tests | Accumulated tests |
| :--- | ---: | ---: |
| 03.01 — Python desktop core | 4 | 4 |
| 03.02 — Serial device communication | 15 | 19 |
| 03.03 — Event parsing and validation | 150 | 169 |
| 03.04 — Action execution engine | 94 | 263 |
| 03.05 — Built-in keyboard shortcuts | 107 | 370 |
| 03.06 — Application and browser launchers | 143 | 513 |
| 03.07 — Persistent JSON configuration | 167 | 680 |

### Regression growth

```mermaid
xychart-beta
    title "Phase 03 - Accumulated Automated Tests"
    x-axis ["03.01", "03.02", "03.03", "03.04", "03.05", "03.06", "03.07"]
    y-axis "Test cases" 0 --> 700
    bar [4, 19, 169, 263, 370, 513, 680]
```

The increase in test cases reflects the
addition of new functional capabilities
and validation scenarios.

Test quantity alone is not a formal
measurement of software quality or
test completeness.

---

## 9. Running the Automated Tests

<img align="right" src="../assets/mascot/developer.png"
     width="160" alt="POIDE software developer">

The following instructions use the
validated Windows PowerShell environment.

A connected ESP32 is not required
to run the automated test suite.

Close active Core sessions and other
unnecessary automation processes before
beginning development verification.

<br clear="all">

### 9.1. Open the Core directory

From the repository root:

```powershell
cd core
```

### 9.2. Create a virtual environment

If a development environment has not
already been created:

```powershell
python -m venv .venv
```

### 9.3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 9.4. Install development dependencies

```powershell
python -m pip install -r requirements-dev.txt
```

### 9.5. Verify Python and pytest

```powershell
python --version

python -m pytest --version
```

### 9.6. Run the complete regression

```powershell
python -m pytest -q
```

Recorded final Phase 03 output:

```text
680 passed in 1.49s
```

The execution duration may differ between
computers and individual runs.

### 9.7. Run with verbose output

```powershell
python -m pytest tests/ -v
```

Verbose mode displays individual collected
test cases and their outcomes.

### 9.8. Inspect collected tests

```powershell
python -m pytest --collect-only -q
```

This command collects tests without
executing their test bodies.

Test collection still imports relevant
Python modules.

The Phase 03 baseline contains 680 cases.

### 9.9. Stop after the first failure

```powershell
python -m pytest -x -v
```

This can be useful when investigating
a newly introduced regression.

### 9.10. Display detailed failure information

```powershell
python -m pytest -v --tb=long
```

### 9.11. Run without environment activation

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

This uses the interpreter inside the
virtual environment directly.

---

## 10. Running Individual Test Suites

Individual suites can be executed to
investigate a specific architectural area.

All commands in this section assume
the working directory is core/.

### Core lifecycle

```powershell
python -m pytest tests/test_core.py -v
```

### Serial communication

```powershell
python -m pytest tests/test_serial_manager.py -v
```

### Event parsing and integration

```powershell
python -m pytest tests/test_event_parser.py tests/test_event_integration.py -q
```

### Action contract and execution engine

```powershell
python -m pytest tests/test_actions.py tests/test_action_engine.py tests/test_action_integration.py -q
```

### Keyboard automation

```powershell
python -m pytest tests/test_keyboard_actions.py tests/test_keyboard_integration.py -q
```

### Application and browser launchers

```powershell
python -m pytest tests/test_launcher_actions.py tests/test_launcher_integration.py -q
```

### Configuration validation

```powershell
python -m pytest tests/test_config_validation.py -v
```

### Configuration persistence

```powershell
python -m pytest tests/test_config_manager.py -v
```

### Configuration integration

```powershell
python -m pytest tests/test_config_integration.py -v
```

### Complete configuration subsystem

```powershell
python -m pytest tests/test_config_validation.py tests/test_config_manager.py tests/test_config_integration.py -q
```

The final configuration subsystem contains
167 automated test cases.

A successful individual suite does not
replace the complete regression procedure.

---

## 11. Milestone 03.01 — Python Desktop Core

The first milestone established the
Python development environment,
application package and basic lifecycle.

### 11.1. Test module

[`test_core.py`](../core/tests/test_core.py)

### 11.2. Automated test distribution

| Test | Verified behavior |
| :--- | :--- |
| `test_initial_state` | Initial Core running state |
| `test_start` | Logical startup |
| `test_stop` | Logical shutdown |
| `test_restart` | Restart after stopping |

### 11.3. Recorded result

| Indicator | Result |
| :--- | ---: |
| Automated tests | 4 |
| Passed | 4 |
| Failed | 0 |
| Recorded duration | 0.03 seconds |

### 11.4. Validation scope

The original milestone verified the
basic application lifecycle.

Serial communication, event parsing,
action execution and persistence were
introduced during subsequent milestones.

The original lifecycle tests were
retained as part of the cumulative
regression suite.

---

## 12. Milestone 03.02 — Serial Device Communication

The second milestone introduced serial
device discovery, connection management
and non-blocking message reception.

### 12.1. Test module

[`test_serial_manager.py`](../core/tests/test_serial_manager.py)

### 12.2. Automated test distribution

| Category | Cases |
| :--- | ---: |
| Initial SerialManager state | 1 |
| Device detection | 2 |
| Connection establishment | 3 |
| Disconnection and cleanup | 3 |
| Serial reception | 3 |
| Fragmented message assembly | 2 |
| Buffer overflow handling | 1 |
| **Total** | **15** |

### 12.3. Verified behaviors

The serial tests verify:

- Initial connection state.
- Supported USB device candidate detection.
- Connection establishment.
- Connection-related error handling.
- Resource cleanup during disconnection.
- Reception of complete messages.
- Reception when no complete message is available.
- Assembly of fragmented messages.
- Handling of oversized unfinished messages.

### 12.4. Serial simulation

Automated verification uses simulated
serial devices and connections.

This allows transport behavior to
be exercised without requiring an
attached ESP32.

The simulations verify software behavior
at the serial interface boundary.

They do not reproduce every USB
driver or hardware failure condition.

### 12.5. Recorded regression

```text
19 passed in 0.13s
```

| Indicator | Result |
| :--- | ---: |
| New automated tests | 15 |
| Previous tests | 4 |
| Accumulated tests | 19 |
| Failed | 0 |

### 12.6. Physical acceptance

Nine physical acceptance checks
were completed:

| Verification | Result |
| :--- | :---: |
| Automatic device detection | PASS |
| Behavior when the device is absent | PASS |
| Manual port selection | PASS |
| Reception of startup messages | PASS |
| Reception of action identifiers | PASS |
| Reception of navigation events | PASS |
| Controlled shutdown using Ctrl+C | PASS |
| Physical disconnection during execution | PASS |
| Recovery through a new session | PASS |

Recorded physical result: 9/9.

---

## 13. Milestone 03.03 — Event Parsing and Validation

The third milestone introduced structured
event models and semantic validation of
the firmware communication protocol.

### 13.1. Test modules

- [`test_event_parser.py`](../core/tests/test_event_parser.py)
- [`test_event_integration.py`](../core/tests/test_event_integration.py)

### 13.2. Parser unit test distribution

| Category | Cases |
| :--- | ---: |
| Valid action events | 90 |
| Invalid action events | 10 |
| Valid page events | 15 |
| Invalid page events | 6 |
| Navigation events | 6 |
| System events | 2 |
| Firmware events | 2 |
| Diagnostic events | 6 |
| Unknown messages | 5 |
| Additional parser behaviors | 3 |
| **Total** | **145** |

### 13.3. Complete valid action mapping

The parser suite verifies all 90 valid
action identifier combinations.

The required relationship is:

```text
Action ID = (Page - 1) * 6 + Switch
```

The automated cases include every valid
combination of:

- Pages 1 through 15.
- Action switches 1 through 6.
- Corresponding identifiers 1 through 90.

This establishes exhaustive testing of
the valid identifier combinations within
the defined firmware mapping.

It does not establish exhaustive testing
of every possible malformed serial string.

### 13.4. Valid page representation

The parser suite verifies all 15 valid
page values and their corresponding
four-bit binary representations.

For example:

```text
[PAGE] 01/15 | BIN: 0001
[PAGE] 08/15 | BIN: 1000
[PAGE] 15/15 | BIN: 1111
```

Inconsistent binary values are rejected.

### 13.5. Invalid action representation

Example:

```text
[ACTION] ID: 90 | PAGE: 1 | SW: 1
```

Although the individual numbers fall
within their supported ranges, their
relationship is inconsistent.

The parser classifies the message
as invalid.

This prevents the supplied identifier
from being accepted solely because it
falls within the numeric range.

### 13.6. Event integration tests

Five integration tests verify:

1. Logging recognized valid events.
2. Logging invalid events.
3. Logging unknown events.
4. Hiding unknown DEBUG-level messages
   under the default INFO threshold.
5. Integrated serial reception, interpretation
   and event processing.

The tests use simulated serial transport
and pytest's logging capture capabilities.

### 13.7. Recorded results

| Suite | Passed | Duration |
| :--- | ---: | ---: |
| Event parser unit tests | 145 | 0.19 s |
| Event integration tests | 5 | 0.10 s |
| Complete regression | 169 | 0.24 s |

### 13.8. Preliminary manual verification

Five manual checks were completed
before the automated parser suite.

They verified:

- A valid action event.
- A mathematically inconsistent action.
- A valid binary page representation.
- An inconsistent binary representation.
- An unrecognized bootloader message.

Recorded result: 5/5.

### 13.9. Physical acceptance

| Verification | Result |
| :--- | :---: |
| Firmware version recognition | PASS |
| Recognition of five diagnostic messages | PASS |
| READY status recognition | PASS |
| Interpretation of six action switches | PASS |
| NEXT and PREV interpretation | PASS |
| Page and binary representation | PASS |
| Circular navigation | PASS |
| Action identifier 90 | PASS |
| Ctrl+C shutdown | PASS |
| Physical disconnection | PASS |
| Recovery through a new session | PASS |

Recorded physical result: 11/11.

---

## 14. Milestone 03.04 — Action Execution Engine

The fourth milestone introduced the
abstract action contract, action registry,
binding management and execution results.

### 14.1. Test modules

- [`test_actions.py`](../core/tests/test_actions.py)
- [`test_action_engine.py`](../core/tests/test_action_engine.py)
- [`test_action_integration.py`](../core/tests/test_action_integration.py)

### 14.2. Automated test distribution

| Suite | Cases |
| :--- | ---: |
| Action contract and diagnostic implementation | 18 |
| ActionEngine | 56 |
| Action integration | 20 |
| **Total** | **94** |

### 14.3. Action contract verification

The action contract tests verify
behaviors including:

- BaseAction abstractness.
- Concrete implementation inheritance.
- Action type identification.
- Valid diagnostic parameters.
- Missing or unexpected parameters.
- Incorrect parameter types.
- Empty diagnostic messages.
- Diagnostic execution behavior.

### 14.4. ActionEngine verification

The engine tests cover:

- Initial registry and binding state.
- Registration of valid implementations.
- Rejection of invalid implementations.
- Rejection of duplicate action types.
- Action lookup and listing.
- Valid action binding.
- Replacement of existing bindings.
- Invalid action identifiers.
- Unknown action types.
- Invalid parameter mappings.
- Concrete parameter validation.
- Defensive parameter copying.
- Binding retrieval and removal.
- Valid event execution.
- Unassigned action handling.
- Invalid event handling.
- Structured execution failures.

The engine performs its own event
validation independently of EventParser.

### 14.5. Execution result verification

The test strategy distinguishes the
following execution statuses:

| Status | Verified condition |
| :--- | :--- |
| SUCCESS | Action implementation returns normally |
| UNASSIGNED | No binding exists |
| UNKNOWN_ACTION | Required implementation is unavailable |
| INVALID_PARAMETERS | Expected parameter validation failure |
| EXECUTION_ERROR | Unexpected validation or execution failure |
| INVALID_EVENT | Invalid action event |

These statuses allow failures to be
verified without relying exclusively
on exceptions or console messages.

### 14.6. Manual verification

| Component | Passed checks |
| :--- | ---: |
| BaseAction contract | 2 |
| DebugAction | 5 |
| Binding and result models | 4 |
| Action registration | 6 |
| Binding management | 10 |
| Execution engine | 7 |
| **Total** | **34** |

### 14.7. Recorded regression

```text
263 passed in 0.70s
```

The final regression includes all
169 cases established during the
previous milestones.

### 14.8. Physical acceptance

| Verification | Result |
| :--- | :---: |
| Automatic device detection | PASS |
| Firmware and Core initialization | PASS |
| Execution of action ID 01 | PASS |
| Execution of action ID 02 | PASS |
| Unassigned button handling | PASS |
| Navigation without unintended execution | PASS |
| Execution of action ID 90 | PASS |
| Demo assignments absent after normal restart on page 1 | PASS |
| Demo assignment 90 absent in normal mode | PASS |
| Consecutive presses without observable loss | PASS |
| Controlled Ctrl+C shutdown | PASS |
| Physical disconnection | PASS |
| Recovery through a new session | PASS |

Recorded physical result: 13/13.

The normal-mode behavior listed here
describes the historical milestone
before persistent configuration was
introduced.

In the completed Core implementation,
normal mode loads a personal configuration
when one exists.

---

## 15. Milestone 03.05 — Built-in Keyboard Shortcuts

The fifth milestone introduced keyboard
automation through PyAutoGUI.

### 15.1. Test modules

- [`test_keyboard_actions.py`](../core/tests/test_keyboard_actions.py)
- [`test_keyboard_integration.py`](../core/tests/test_keyboard_integration.py)

### 15.2. Unit test distribution

| Category | Cases |
| :--- | ---: |
| Key normalization | 19 |
| Hotkey normalization | 20 |
| KeyPressAction | 17 |
| HotkeyAction | 19 |
| **Total** | **75** |

### 15.3. Integration test distribution

| Category | Cases |
| :--- | ---: |
| Registration and configuration | 11 |
| Action execution | 8 |
| Validation and error handling | 7 |
| PoideCore integration | 6 |
| **Total** | **32** |

### 15.4. Validation boundaries

The keyboard tests verify:

- Supported key identifiers.
- Case normalization.
- Removal of surrounding whitespace.
- Rejection of incorrect key types.
- Rejection of empty or unsupported keys.
- Minimum hotkey length.
- Duplicate normalized key rejection.
- Correct parameter field names.
- Preservation of original parameters.
- Expected calls to PyAutoGUI.
- Exception propagation to ActionEngine.
- Failsafe handling.
- Recovery after an execution failure.
- Integration with the existing action registry.

### 15.5. Simulated keyboard execution

Automated keyboard tests replace
the relevant PyAutoGUI functions
with mocked implementations.

This allows the tests to verify
the requested keys and argument
ordering without sending real
keyboard input.

Mocked keyboard execution does
not establish that every supported
key behaves identically on every
operating system.

### 15.6. Manual verification

| Category | Passed checks |
| :--- | ---: |
| Valid key normalization | 4 |
| Valid hotkey normalization | 4 |
| Invalid key rejection | 3 |
| Invalid hotkey rejection | 5 |
| Original parameter preservation | 1 |
| Action contract and identification | 4 |
| Valid parameter structures | 2 |
| Invalid parameter structures | 6 |
| Simulated execution | 2 |
| **Total** | **31** |

### 15.7. Recorded results

| Suite | Passed | Duration |
| :--- | ---: | ---: |
| Keyboard unit tests | 75 | 0.44 s |
| Keyboard integration tests | 32 | 0.58 s |
| Complete regression | 370 | 1.22 s |

### 15.8. Physical acceptance

| Verification | Result |
| :--- | :---: |
| Detection and initialization | PASS |
| Ctrl+A | PASS |
| Ctrl+C | PASS |
| Ctrl+V | PASS |
| Enter key | PASS |
| Volume down | PASS |
| Volume up | PASS |
| Consecutive presses | PASS |
| Held switch without automatic repetition | PASS |
| Navigation without keyboard input | PASS |
| Unassigned action on another page | PASS |
| Correct behavior after returning to page 1 | PASS |
| Physical failsafe activation | PASS |
| Recovery after failsafe | PASS |
| Controlled shutdown | PASS |
| Historical normal mode without assignments | PASS |
| Diagnostic demonstration preservation | PASS |
| Physical disconnection | PASS |
| Recovery through a new session | PASS |

Recorded physical result: 19/19.

---

## 16. Milestone 03.06 — Application and Browser Launchers

The sixth milestone introduced Windows
executable launching and HTTP/HTTPS
browser actions.

### 16.1. Test modules

- [`test_launcher_actions.py`](../core/tests/test_launcher_actions.py)
- [`test_launcher_integration.py`](../core/tests/test_launcher_integration.py)

### 16.2. Unit test distribution

| Category | Cases |
| :--- | ---: |
| Executable validation | 25 |
| Argument validation | 22 |
| URL validation | 36 |
| ApplicationLaunchAction | 12 |
| BrowserLaunchAction | 12 |
| **Total** | **107** |

### 16.3. Integration test distribution

| Category | Cases |
| :--- | ---: |
| Registration and configuration | 12 |
| Action execution | 9 |
| Validation and error handling | 8 |
| PoideCore integration | 7 |
| **Total** | **36** |

### 16.4. Executable validation

The test strategy covers:

- Valid executable names.
- Valid absolute executable paths.
- Unsupported executable extensions.
- Missing executables.
- Directory-relative paths.
- Invalid path types.
- Executable resolution failures.
- Existing filesystem entries.
- Rejection of unsupported file structures.

Temporary test files with an .exe
extension may be used to verify
path validation behavior.

These are not necessarily valid
executable binaries.

They are not launched as part of
the filesystem validation tests.

### 16.5. Argument validation

Argument tests verify:

- Valid string collections.
- Empty argument collections.
- Preservation of argument ordering.
- Rejection of non-string arguments.
- Rejection of unsupported collection types.
- Rejection of null characters.
- Preservation of the original input.

### 16.6. URL validation

URL tests cover:

- HTTP and HTTPS.
- Hostname requirements.
- Unsupported schemes.
- Embedded credentials.
- Internal whitespace.
- Backslashes.
- Control characters.
- Invalid port values.
- Supported URL components.

The automated tests verify URL validation
rather than website availability or
destination trustworthiness.

### 16.7. Simulated external launching

The launcher tests mock external
operations including:

```text
subprocess.Popen()
webbrowser.open()
```

This allows verification of expected
executable arguments, browser parameters
and exception handling without opening
external applications or websites.

### 16.8. Manual verification

| Category | Passed checks |
| :--- | ---: |
| Executable, argument and URL validators | 36 |
| Concrete launcher implementations | 17 |
| **Total** | **53** |

### 16.9. Recorded results

| Suite | Passed | Duration |
| :--- | ---: | ---: |
| Launcher unit tests | 107 | 0.43 s |
| Launcher integration tests | 36 | 0.66 s |
| Complete regression | 513 | 1.70 s |

### 16.10. Physical acceptance

| Verification | Result |
| :--- | :---: |
| ESP32 detection and initialization | PASS |
| Notepad launching | PASS |
| Calculator launching | PASS |
| File Explorer launching | PASS |
| GitHub opening | PASS |
| POIDE Deck repository opening | PASS |
| POIDE Instagram opening | PASS |
| Continued operation with launched applications | PASS |
| Consecutive presses without observable loss | PASS |
| Held switch without repeated launches | PASS |
| Navigation without unintended launches | PASS |
| Unassigned action on page 15 | PASS |
| Correct launching after returning to page 1 | PASS |
| Controlled Ctrl+C shutdown | PASS |
| Applications remain available after Core shutdown | PASS |
| Historical normal mode without assignments | PASS |
| Diagnostic demonstration preservation | PASS |
| Keyboard demonstration preservation | PASS |
| USB disconnection handling | PASS |
| Successful reconnection in a new session | PASS |

Recorded physical result: 20/20.

The complete physical acceptance result
was confirmed by the project maintainer.

A complete console transcript for this
acceptance session is not available.

---

## 17. Milestone 03.07 — Persistent JSON Configuration

The final milestone introduced persistent
action profiles and their integration with
the desktop execution architecture.

### 17.1. Test modules

- [`test_config_validation.py`](../core/tests/test_config_validation.py)
- [`test_config_manager.py`](../core/tests/test_config_manager.py)
- [`test_config_integration.py`](../core/tests/test_config_integration.py)

### 17.2. Structural validation tests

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

### 17.3. Persistence tests

| Category | Cases |
| :--- | ---: |
| Serialization | 13 |
| JSON loading | 25 |
| Configuration saving | 10 |
| Invalid configurations | 6 |
| Filesystem errors | 7 |
| Maximum capacity | 1 |
| **Total** | **62** |

### 17.4. Integration tests

| Category | Cases |
| :--- | ---: |
| Complete binding replacement | 7 |
| ConfigManager application | 11 |
| PoideCore configuration loading | 7 |
| CLI integration | 15 |
| Complete logical pipeline | 1 |
| **Total** | **41** |

### 17.5. Structural validation scope

The tests verify the configuration
schema independently of external
operating system action execution.

Verified scenarios include:

- Required root fields.
- Unknown root fields.
- Supported integer schema version.
- Boolean rejection for integer fields.
- Non-empty configuration names.
- Name normalization.
- Action identifier boundaries.
- Duplicate action identifiers.
- Action type string requirements.
- JSON-compatible parameter structures.
- Nested parameter validation.
- Unsupported value types.
- Circular parameter structures.
- Non-finite floating-point values.

### 17.6. Strict JSON decoding

The persistence tests verify rejection
of invalid or ambiguous documents.

Examples include:

- Missing configuration files.
- Directories supplied as files.
- Empty documents.
- Malformed JSON.
- Invalid UTF-8.
- Duplicate JSON object keys.
- Unsupported numeric constants.
- Invalid configuration structures.

Duplicate key rejection applies to
nested JSON objects as well as the
root configuration document.

### 17.7. Persistence verification

The persistence tests exercise:

- Configuration serialization.
- UTF-8 output.
- Unicode preservation.
- JSON loading after saving.
- Replacement of existing files.
- Empty configurations.
- Maximum capacity configurations.
- Temporary file cleanup.
- Simulated filesystem failures.
- Preservation of original contents
  in the tested failure scenarios.
- Recovery after a failed save.

The tests do not establish absolute
durability under every filesystem
or power-loss condition.

### 17.8. Complete binding replacement

Configuration integration tests verify
that the active binding collection
is replaced only after the complete
new collection has passed validation.

For example:

```text
Existing bindings: 1, 2, 3

Requested bindings: 7, 90

Expected result: 7, 90
```

Applying a profile replaces rather
than merges active assignments.

If any binding is invalid, the existing
collection remains unchanged within
the tested synchronous execution model.

### 17.9. CLI integration

The CLI integration tests verify:

- Missing default configuration.
- Valid default configuration.
- Invalid default configuration.
- Functional configuration failures.
- Explicit configuration selection.
- Missing explicit configuration.
- Empty explicit configuration.
- Invalid explicit configuration.
- Manual serial port forwarding.
- Demonstration mode isolation.
- Mutually exclusive execution modes.

The tests simulate appropriate
application execution boundaries
to avoid starting an indefinite
physical listening session.

### 17.10. Recorded automated results

| Suite | Passed | Duration |
| :--- | ---: | ---: |
| Configuration validation | 64 | 0.10 s |
| Configuration persistence | 62 | 0.45 s |
| Configuration integration | 41 | 0.52 s |
| **New automated tests** | **167** | — |

### 17.11. Regression progression

| Stage | Accumulated tests | Recorded duration |
| :--- | ---: | ---: |
| Previous milestone baseline | 513 | 1.70 s |
| Configuration validation added | 577 | 1.00 s |
| Configuration persistence added | 639 | 1.40 s |
| Configuration integration added | 680 | 1.49 s |

The durations correspond to separate
recorded executions.

They should not be interpreted as
a formal performance comparison.

### 17.12. Final regression

```text
680 passed in 1.49s
```

All previous Phase 03 automated
test cases remained part of the
final regression suite.

---

## 18. Final Configuration Manual Verification

Milestone 03.07 included extensive
manual component verification before
the final automated integration and
physical acceptance stages.

### Recorded distribution

| Verification group | Passed checks |
| :--- | ---: |
| Configuration models | 6 |
| Environment verification | 7 |
| Structural validators | 55 |
| JSON loading | 22 |
| Atomic saving | 25 |
| ActionEngine integration | 15 |
| CLI integration | 15 |
| Example configuration | 9 |
| **Total** | **154** |

One additional check was classified
as not applicable.

### Non-applicable verification

During preparation of the public
configuration template, an existing
personal configuration was discovered.

The public template contained seven
bindings, while the existing personal
configuration contained six.

The conditional file-copy procedure
preserved the existing personal file.

Consequently, equivalence between
the public template and the personal
configuration was not expected.

The comparison was classified as
not applicable rather than failed.

Both configurations were successfully
loaded and validated.

These manual checks are separate
from the 167 new automated tests
and the 25 final physical acceptance
checks.

---

## 19. Complete Pipeline Integration Test

<img align="right" src="../assets/mascot/engineer.png"
     width="170" alt="POIDE integration engineering">

The final configuration integration
suite includes a test that exercises
the principal Core components together.

The objective is to verify that
persistent action assignments can
be loaded, applied and executed
through the logical event-processing
pipeline.

<br clear="all">

### 19.1. Tested pipeline

```mermaid
flowchart TD
    JSON[Temporary JSON Configuration]
    JSON --> CM[ConfigManager]
    CM --> CORE[PoideCore]

    SERIAL[Simulated Serial Device]
    SERIAL --> SM[SerialManager]
    SM --> EP[EventParser]
    EP --> CORE

    CORE --> AE[ActionEngine]

    AE --> DBG[DebugAction]
    AE --> KP[KeyPressAction]
    AE --> HK[HotkeyAction]
    AE --> APP[ApplicationLaunchAction]
    AE --> WEB[BrowserLaunchAction]

    KP --> MOCK1[Mocked PyAutoGUI]
    HK --> MOCK1
    APP --> MOCK2[Mocked Process Launch]
    WEB --> MOCK3[Mocked Browser Opening]
    DBG --> LOG[Captured Logging]
```

### 19.2. Real and simulated components

| Component | Integration test behavior |
| :--- | :--- |
| Temporary JSON file | Real |
| ConfigManager | Real |
| PoideCore | Real |
| EventParser | Real |
| ActionEngine | Real |
| Concrete action implementations | Real |
| SerialManager interface | Used with simulated communication operations |
| Physical ESP32 | Simulated |
| Keyboard operating system effects | Mocked |
| Executable resolution and process launching | Mocked |
| Browser opening | Mocked |

The test verifies component coordination
without introducing uncontrolled desktop
automation effects.

### 19.3. Verified event categories

The simulated communication sequence
includes representative messages for:

- Firmware identification.
- Page information.
- System readiness.
- Valid action events.
- Navigation events.
- Unassigned action identifiers.
- Inconsistent action identifiers.
- Controlled interruption.

### 19.4. Verified execution capabilities

The integration test exercises all
five built-in action types:

```text
debug.log
keyboard.press
keyboard.hotkey
application.launch
browser.open
```

It verifies the expected mocked
operating system calls and execution
results.

### 19.5. Integration test limitations

This is a complete logical pipeline
test with simulated external boundaries.

It is not equivalent to a complete
end-to-end test using physical hardware
and real operating system effects.

Those behaviors are evaluated through
separate physical acceptance procedures.

---

## 20. Physical Acceptance Strategy

Physical testing complements automated
verification by exercising the actual
Cardboard Edition device.

The physical acceptance process uses
the reference ESP32, firmware v0.4
and a Windows desktop environment.

### 20.1. Verification boundaries

```mermaid
flowchart LR
    A[Physical Switch Press]
    A --> B[ESP32 Firmware]
    B --> C[USB Serial]
    C --> D[POIDE Deck Core]
    D --> E[Host Operating System]
    E --> F[Observable Result]
```

Unlike simulated integration tests,
physical acceptance verifies actual
device communication and observable
desktop behavior.

### 20.2. Recorded milestone acceptance

| Milestone | Passed | Planned |
| :--- | ---: | ---: |
| 03.02 — Serial communication | 9 | 9 |
| 03.03 — Event parsing and validation | 11 | 11 |
| 03.04 — Action execution engine | 13 | 13 |
| 03.05 — Keyboard shortcuts | 19 | 19 |
| 03.06 — Application and browser launchers | 20 | 20 |
| 03.07 — Persistent configuration | 25 | 25 |
| **Total recorded acceptance checks** | **97** | **97** |

The total represents the sum of the
acceptance checks reported across
the six physical validation sessions.

Some scenarios were repeated during
multiple milestones.

Therefore, 97/97 should not be
interpreted as 97 unique hardware
test scenarios.

The first milestone verified the
software lifecycle before serial
hardware integration was introduced.

---

## 21. Final Physical Acceptance — Milestone 03.07

<img align="right" src="../assets/mascot/deck-user.png"
     width="180" alt="POIDE mascot using the Deck">

The final acceptance session verified
persistent configuration together
with the previously established Core
capabilities.

The public example configuration
was used as a reference profile.

<br clear="all">

### Group A — Initialization

- [x] Load the public example profile with seven bindings.
- [x] Automatically detect and connect to the ESP32.
- [x] Receive firmware initialization events.
- [x] Confirm that configuration loading does not execute actions automatically.

Recorded result: 4/4.

### Group B — Action execution

- [x] SW1 opens Notepad.
- [x] SW2 copies selected text.
- [x] SW3 pastes copied text.
- [x] SW4 opens the POIDE Deck repository.
- [x] SW5 decreases volume.
- [x] SW6 increases volume.
- [x] Consecutive presses execute correctly.
- [x] Holding a switch does not produce unintended automatic repetition.

Recorded result: 8/8.

### Group C — Navigation

- [x] SW7 wraps page 1 to page 15.
- [x] Action identifier 85 remains unassigned.
- [x] Action identifier 90 executes the diagnostic message.
- [x] SW8 wraps page 15 to page 1.

Recorded result: 4/4.

### Group D — Persistence and execution modes

- [x] Ctrl+C terminates Core correctly.
- [x] Restarting with the public template preserves its seven assignments.
- [x] Default startup loads the existing personal profile.
- [x] Editing a JSON assignment and restarting changes the corresponding behavior.
- [x] Invalid configuration prevents normal serial startup.
- [x] Diagnostic demonstration ignores the default configuration.

Recorded result: 6/6.

### Group E — Recovery

- [x] Controlled physical disconnection during operation.
- [x] Reconnection and new startup restore operation.
- [x] Personal configuration is restored and final startup succeeds.

Recorded result: 3/3.

### Final acceptance summary

| Group | Passed | Planned |
| :--- | ---: | ---: |
| Initialization | 4 | 4 |
| Action execution | 8 | 8 |
| Navigation | 4 | 4 |
| Persistence and execution modes | 6 | 6 |
| Recovery | 3 | 3 |
| **Total** | **25** | **25** |

The project maintainer explicitly
confirmed execution and approval of
all 25 acceptance checks.

This is a historical record of
maintainer-reported validation.

It is not an independently witnessed
hardware certification.

---

## 22. Reproducing Physical Acceptance

The following procedure is intended
for users and contributors testing
their own POIDE Deck device.

The checklist in this section is
not a pre-completed acceptance record.

### 22.1. Preparation

- [ ] Verify the physical wiring.
- [ ] Verify firmware v0.4 installation.
- [ ] Connect the ESP32 using a USB data cable.
- [ ] Close Arduino Serial Monitor.
- [ ] Activate the Python environment.
- [ ] Review the configuration to be tested.
- [ ] Back up important personal profiles.

### 22.2. Diagnostic session

From the Core directory:

```powershell
python main.py --demo
```

If necessary:

```powershell
python main.py --demo --port COM5
```

Replace COM5 with the actual serial port.

Verify:

- [ ] Core connects successfully.
- [ ] The firmware page indication is correct.
- [ ] SW1 generates its expected diagnostic message.
- [ ] SW2 generates its expected diagnostic message.
- [ ] Unassigned action identifiers are handled normally.
- [ ] Navigation does not execute desktop actions.
- [ ] Action identifier 90 works on page 15.
- [ ] Ctrl+C stops the session.

### 22.3. Keyboard session

```powershell
python main.py --demo-keyboard
```

Use Notepad or another controlled
test application.

Verify:

- [ ] Ctrl+A selects text.
- [ ] Ctrl+C copies selected text.
- [ ] Ctrl+V pastes copied text.
- [ ] Enter produces the expected input.
- [ ] Volume down works.
- [ ] Volume up works.
- [ ] Failsafe handling produces an execution error.
- [ ] Operation recovers after leaving the failsafe corner.

### 22.4. Launcher session

```powershell
python main.py --demo-launcher
```

Review all configured destinations
before execution.

Verify:

- [ ] Notepad launches.
- [ ] Calculator launches.
- [ ] File Explorer launches.
- [ ] The configured GitHub address opens.
- [ ] The POIDE Deck repository opens.
- [ ] The configured POIDE Instagram address opens.
- [ ] Core continues processing events.
- [ ] Core shutdown does not automatically terminate launched applications.

### 22.5. Persistent configuration session

```powershell
python main.py --config config/config.example.json
```

Verify:

- [ ] Seven bindings are loaded.
- [ ] All five action types are represented.
- [ ] Configured identifiers produce their expected behavior.
- [ ] Unassigned identifiers produce no desktop action.
- [ ] Restarting reloads the same profile.
- [ ] A reviewed configuration modification changes the corresponding assignment after restart.

### 22.6. Recovery session

Stop Core before disconnecting
the device during normal operation.

Controlled disconnection during an
active session should be performed
only when intentionally verifying
communication failure handling.

Verify:

- [ ] The communication failure is handled.
- [ ] The device can be reconnected.
- [ ] The assigned serial port is available.
- [ ] A new Core session restores operation.

No automatic reconnection is expected
in Core v0.1.0.

---

## 23. Mocking and Test Isolation

The automated test strategy separates
internal software behavior from external
operating system effects.

### 23.1. Serial communication

Simulated serial interfaces allow tests
to provide controlled input sequences.

The tests can verify fragmented
messages, connection failures and
controlled interruption without
physically disconnecting hardware.

### 23.2. Keyboard automation

PyAutoGUI calls can be mocked to
verify that the expected key or
key combination was requested.

Illustrative example:

```python
from unittest.mock import patch

from poide_core.actions.keyboard import KeyPressAction


def test_example_key_press():
    action = KeyPressAction()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mocked_press:

        action.execute({
            "key": "enter"
        })

    mocked_press.assert_called_once_with("enter")
```

This example does not send actual
keyboard input.

### 23.3. Browser launching

Browser execution can be simulated
without opening a real website.

```python
from unittest.mock import patch

from poide_core.actions.launcher import BrowserLaunchAction


def test_example_browser_open():
    action = BrowserLaunchAction()

    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ) as mocked_open:

        action.execute({
            "url": "https://example.com"
        })

    mocked_open.assert_called_once_with(
        "https://example.com",
        new=2,
        autoraise=True,
    )
```

### 23.4. Application launching

Process launching tests can replace
the relevant subprocess operation.

Executable resolution can also be
simulated when testing the execution
boundary independently from the
filesystem validation boundary.

### 23.5. Configuration persistence

Temporary directories provide isolated
locations for configuration files.

Illustrative example:

```python
from poide_core.config_manager import ConfigManager
from poide_core.config_models import DeckConfig


def test_example_configuration_roundtrip(tmp_path):
    destination = tmp_path / "profile.json"

    original = DeckConfig(
        name="Example Test Profile"
    )

    ConfigManager.save(original, destination)

    loaded = ConfigManager.load(destination)

    assert loaded == original
```

The example uses pytest's tmp_path
fixture.

It does not overwrite the user's
personal configuration.

### 23.6. Logging verification

Pytest's caplog fixture allows tests
to inspect application logging.

```python
import logging

from poide_core.actions.debug import DebugAction


def test_example_debug_logging(caplog):
    action = DebugAction()

    with caplog.at_level(logging.INFO):

        action.execute({
            "message": "Testing POIDE"
        })

    assert "Testing POIDE" in caplog.text
```

### 23.7. Example status

The test functions in this section
are illustrative examples.

They are not additional cases included
in the recorded 680-test baseline.

They demonstrate techniques compatible
with the current action and configuration
architecture.

---

## 24. Boundary and Negative Testing

Positive tests verify that supported
inputs produce the expected behavior.

Negative tests verify that invalid
or unsupported inputs are rejected
appropriately.

### 24.1. Representative validation boundaries

| Domain | Valid boundary | Invalid examples |
| :--- | :--- | :--- |
| Action identifier | 1 and 90 | 0 and 91 |
| Navigation page | 1 and 15 | 0 and 16 |
| Action switch | 1 and 6 | 0 and 7 |
| Configuration capacity | 0 through 90 bindings | 91 bindings |
| Schema version | Integer 1 | 0, 2, true, "1" |
| Hotkey length | At least two keys | Empty or single-key collection |
| Executable extension | .exe | .bat, .cmd, .ps1 |
| Browser scheme | HTTP and HTTPS | FTP and file |
| Parameter container | JSON object | Array or null |

### 24.2. Semantic validation

An input can satisfy individual
type and range requirements while
remaining semantically invalid.

For example:

```text
Action ID: 90
Page: 1
Switch: 1
```

Every number is individually within
its expected numeric range.

However, the values do not satisfy
the identifier formula.

Both EventParser and ActionEngine
perform semantic validation at their
respective architectural boundaries.

### 24.3. Structural and functional configuration validity

A configuration may satisfy the
JSON schema but contain an unknown
action implementation.

For example:

```json
{
    "schema_version": 1,
    "name": "Unknown Action",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "unknown.action",
            "parameters": {}
        }
    ]
}
```

Structural loading can succeed.

Functional application must reject
the unknown action type.

This distinction is explicitly tested
by the configuration integration suite.

---

## 25. Failure and Recovery Testing

The testing strategy includes simulated
and physical failure scenarios.

The objective is to verify defined
recovery behavior and prevent certain
failures from corrupting existing state.

### 25.1. Failure boundaries

| Failure | Expected behavior |
| :--- | :--- |
| Malformed serial message | Classify and reject the invalid event |
| Unknown serial message | Classify without executing an action |
| Unassigned action | Return UNASSIGNED |
| Invalid action parameters | Return INVALID_PARAMETERS during expected pre-execution validation failure |
| Concrete execution exception | Return EXECUTION_ERROR |
| PyAutoGUI failsafe | Report execution error |
| Invalid persistent configuration | Reject normal startup |
| Invalid complete binding replacement | Preserve previous active bindings |
| Simulated configuration replacement failure | Preserve original file in the tested scenario |
| Physical USB disconnection | Handle communication failure |
| Invalid CLI arguments | Reject invocation through argparse |

### 25.2. Recovery distinction

Recovery does not always mean that
the application continues automatically.

Different failures require different
recovery procedures.

| Condition | Recovery mechanism |
| :--- | :--- |
| Handled individual action failure | Continue processing subsequent events |
| PyAutoGUI failsafe | Move the pointer away and retry |
| Invalid configuration | Correct or select a valid configuration and restart |
| Failed configuration save | Correct the filesystem issue and retry |
| Physical disconnection | Reconnect and start a new session |

The current implementation does not
provide automatic recovery from all
possible failures.

---

## 26. Recorded Development Incidents

Testing and manual verification identified
several development incidents.

These records distinguish software defects
from operational and development-environment
issues.

### 26.1. BUG-001 — Apparent terminal shutdown issue

| Property | Description |
| :--- | :--- |
| Milestone | 03.02 |
| Area | Serial communication and terminal interaction |
| Symptom | Ctrl+C appeared not to terminate Core normally |
| Observed resolution | Leaving the terminal selection state restored normal operation |
| Status | Resolved in the observed environment |

The incident was investigated during
the development of serial reception.

Non-blocking serial communication
was retained.

The exact cause of the apparent
terminal interruption problem was
not conclusively established.

The incident should not be presented
as proof of a specific PySerial defect.

### 26.2. BUG-002 — Invalid action identifier logging

| Property | Description |
| :--- | :--- |
| Milestone | 03.04 |
| Component | PoideCore |
| File | `poide_core/core.py` |
| Detection | Automated integration testing |
| Symptom | Numeric log formatting applied to a missing action identifier |
| Status | Resolved |

An invalid action event could produce
an ActionResult without a usable
numeric identifier.

The original logging behavior attempted
to format the identifier numerically.

The correction introduced conditional
identifier formatting.

```python
action_id = (
    f"{result.action_id:02d}"
    if result.action_id is not None
    else "N/A"
)
```

Valid identifiers retain their
two-digit representation.

An unavailable identifier is displayed
as N/A.

The underlying action validation
logic did not require modification.

### 26.3. BUG-002 regression verification

| Verification | Result |
| :--- | :--- |
| Individual affected test | 1/1 passed |
| Action integration suite | 20/20 passed |
| Complete regression | 263/263 passed |

The test responsible for detecting
the issue remained in the automated
suite.

### 26.4. Configuration development incidents

| Identifier | Incident | Resolution |
| :--- | :--- | :--- |
| INC-03.07-01 | Unexpected character pasted into Python REPL | Corrected interactive input |
| INC-03.07-02 | Incorrect indentation during REPL function definition | Re-entered the verification helper correctly |
| INC-03.07-03 | Existing personal profile differed from public template | Preserved and validated both profiles |
| INC-03.07-04 | Git ignore rule had not been saved | Saved and verified the exclusion |

These incidents were resolved during
development.

They do not all represent defects
in the production implementation.

### 26.5. Incident classification

The project distinguishes:

- Confirmed application defects.
- Test implementation errors.
- Development environment issues.
- Operational mistakes.
- Expected behavior incorrectly interpreted
  as a failure.
- Unresolved technical limitations.

This distinction helps prevent the
development history from overstating
or misclassifying software defects.

---

## 27. Requirements-to-Verification Matrix

The following matrix relates important
Phase 03 functional requirements to
their verification mechanisms.

| Requirement | Automated verification | Physical verification |
| :--- | :--- | :--- |
| Core lifecycle | Core tests | Startup and shutdown |
| Serial device detection | SerialManager tests | Actual USB device detection |
| Manual port selection | Serial and CLI verification | Manual COM port connection |
| Message assembly | SerialManager tests | Actual firmware reception |
| Action identifier validation | EventParser and engine tests | Physical switch events |
| Page representation | EventParser tests | Binary LED navigation |
| Action registration | ActionEngine tests | Indirectly through demonstrations |
| Action binding | Engine and configuration tests | Configured physical assignments |
| Diagnostic execution | Action tests | Diagnostic demonstration |
| Individual key press | Keyboard tests | Enter and volume controls |
| Keyboard combinations | Keyboard tests | Copy, paste and select all |
| Application launching | Launcher tests | Notepad, Calculator and Explorer |
| Browser opening | Launcher tests | Configured browser destinations |
| Persistent loading | Configuration tests | Profile startup |
| Configuration saving | Persistence tests | Manual local filesystem verification |
| Complete binding replacement | Integration tests | Profile behavior after restart |
| Invalid configuration rejection | Validation and CLI tests | Startup rejection |
| Demonstration isolation | Integration tests | Independent demo sessions |
| Communication recovery | Serial and integration verification | Reconnection in a new session |

This is a consolidated functional
traceability matrix.

It is not a formal requirements
management database or a complete
test-to-requirement coverage report.

---

## 28. Test Result Interpretation

Correct interpretation of testing
results is essential when evaluating
the project.

### 28.1. Passing automated tests

A passing automated test establishes
that the observed behavior satisfied
the assertions defined by that test
during the recorded execution.

It does not establish correct behavior
for all possible inputs or environments.

### 28.2. Regression success

The recorded final regression:

```text
680 passed in 1.49s
```

Means that all 680 collected tests
passed during that execution.

It does not mean that the software
contains no remaining defects.

### 28.3. Coverage distinction

The project has not measured a formal
code coverage percentage.

Consequently, the following claims
are not established:

- 100 percent statement coverage.
- 100 percent branch coverage.
- Complete execution path coverage.
- Complete security validation.
- Exhaustive malformed-input coverage.

All 90 valid action identifier
combinations and all 15 valid page
representations are explicitly tested.

This finite-domain verification does
not imply complete coverage of the
entire application.

### 28.4. Performance distinction

The recorded pytest duration is
the execution time reported by
the automated testing framework.

It is not a measurement of:

- Physical button response latency.
- Maximum input processing frequency.
- Sustainable serial throughput.
- Application launch latency.
- CPU utilization.
- Memory consumption.
- Device power consumption.

No formal Core performance benchmark
has been completed.

### 28.5. Platform distinction

The recorded software and physical
validation was performed on Windows 11.

Successful tests on this environment
do not establish compatibility with
Linux or macOS.

---

## 29. Quality Indicators

### 29.1. Automated baseline

| Indicator | Recorded result |
| :--- | ---: |
| Automated test modules | 14 |
| Collected automated tests | 680 |
| Passed tests | 680 |
| Failed tests in final regression | 0 |
| Skipped tests reported in final result | 0 |
| Final execution duration | 1.49 s |

### 29.2. Physical acceptance indicators

| Indicator | Recorded result |
| :--- | ---: |
| Physical milestone acceptance sessions | 6 |
| Acceptance checks across sessions | 97 |
| Reported passed acceptance checks | 97 |
| Final milestone acceptance | 25/25 |

### 29.3. Final configuration milestone indicators

| Indicator | Recorded result |
| :--- | ---: |
| Manual checks passed | 154 |
| Manual checks not applicable | 1 |
| Automated validation tests | 64 |
| Automated persistence tests | 62 |
| Automated integration tests | 41 |
| New automated tests | 167 |
| Physical acceptance | 25/25 |

### 29.4. Measurement limitations

These indicators represent different
verification activities.

They should not be added together
and presented as a single count of
unique test cases.

Repeated scenarios, manual checks
and automated cases may overlap
in the behavior they verify.

---

## 30. Regression Maintenance Guidelines

Future contributions should preserve
the existing automated regression
suite.

### 30.1. Before modifying code

Run the relevant existing tests
and the complete regression.

```powershell
python -m pytest -q
```

Record the baseline result before
introducing changes.

### 30.2. During implementation

Develop new tests for:

- Newly introduced behavior.
- Invalid input.
- Boundary conditions.
- Expected exception handling.
- Integration with existing components.
- Preservation of established behavior.

### 30.3. After implementation

Run the affected individual suites.

Then execute the complete regression.

A successful new test suite does
not establish that previous features
remain unaffected.

### 30.4. Updating existing tests

Existing test expectations may
need to change when an approved
functional requirement changes.

For example, introducing additional
built-in actions changes the expected
action registry contents.

Test changes should reflect intentional
behavior changes rather than conceal
unexpected failures.

### 30.5. Regression defects

When a reproducible defect is found:

1. Identify the affected component.
2. Define the incorrect behavior.
3. Establish the expected behavior.
4. Reproduce the defect.
5. Add or identify a failing test.
6. Correct the implementation.
7. Run the affected test.
8. Run the affected test suite.
9. Run the complete regression.
10. Document the correction.

A regression test should remain
available after the defect has
been corrected.

---

## 31. Contributor Testing Workflow

```mermaid
flowchart TD
    A[Identify Required Change]
    A --> B[Run Existing Regression]
    B --> C[Implement Change]
    C --> D[Add or Update Relevant Tests]
    D --> E[Run Affected Suites]

    E --> F{All Relevant Tests Pass?}
    F -->|No| C
    F -->|Yes| G[Run Complete Regression]

    G --> H{Complete Regression Passes?}
    H -->|No| C
    H -->|Yes| I{Physical Validation Required?}

    I -->|Yes| J[Perform Physical Acceptance]
    I -->|No| K[Update Documentation]

    J --> L{Acceptance Successful?}
    L -->|No| C
    L -->|Yes| K

    K --> M[Prepare Contribution]
```

This workflow is a recommended
contribution procedure.

It is not currently enforced
through an automated CI pipeline.

### Changes requiring physical review

Physical acceptance should be
considered when modifying:

- Serial transport behavior.
- Firmware message interpretation.
- Hardware identifier mapping.
- Navigation behavior.
- Keyboard automation.
- Launcher integration.
- Configuration startup behavior.
- Communication recovery mechanisms.

The required physical scope depends
on the specific modification.

---

## 32. Writing New Automated Tests

New tests should be clear,
focused and reproducible.

### 32.1. Recommended naming

Use descriptive test function names.

For example:

```python
def test_invalid_action_identifier_is_rejected():
    ...
```

```python
def test_existing_bindings_survive_invalid_replacement():
    ...
```

The examples above illustrate naming
conventions rather than complete tests.

### 32.2. Arrange, Act, Assert

A useful test organization is:

```python
def test_example_initial_core_state():

    # Arrange
    from poide_core.core import PoideCore

    # Act
    core = PoideCore()

    # Assert
    assert not core.running
```

This pattern separates test setup,
the behavior being exercised and
the expected result.

### 32.3. Test characteristics

Recommended tests should:

- Verify a meaningful behavior.
- Use explicit assertions.
- Avoid unnecessary external effects.
- Avoid depending on execution order.
- Use independent temporary resources.
- Avoid modifying personal configurations.
- Simulate external failures where appropriate.
- Verify expected exception types.
- Preserve relevant diagnostic information.

### 32.4. Parameterized tests

Parameterized tests allow a single
test function to verify multiple
input combinations.

Illustrative example:

```python
import pytest

from poide_core.config_manager import ConfigManager


@pytest.mark.parametrize(
    "action_id",
    [1, 45, 90],
)
def test_example_valid_identifiers(action_id):

    assert (
        ConfigManager.validate_action_id(action_id)
        == action_id
    )
```

Invalid identifier example:

```python
import pytest

from poide_core.config_manager import ConfigManager
from poide_core.config_models import ConfigValidationError


@pytest.mark.parametrize(
    "action_id",
    [0, 91, -1, True, "1"],
)
def test_example_invalid_identifiers(action_id):

    with pytest.raises(ConfigValidationError):
        ConfigManager.validate_action_id(action_id)
```

Each parameterized input produces
an individually collected pytest
test case.

These examples are not additional
tests included in the recorded
Phase 03 baseline.

---

## 33. Test Evidence and Reproducibility

Testing evidence should identify
the environment and implementation
being evaluated.

### 33.1. Recommended environment information

```powershell
python --version

python -m pytest --version

python -m pip freeze

git rev-parse HEAD

git status --short
```

These commands help identify:

- The Python interpreter.
- The pytest version.
- Installed dependency versions.
- The current Git commit.
- Uncommitted repository modifications.

A Git commit identifier alone does
not fully describe a modified working
tree.

### 33.2. Capture automated regression output

An optional PowerShell workflow is:

```powershell
python -m pytest -q 2>&1 |
    Tee-Object -FilePath .\pytest-results.log

$LASTEXITCODE
```

The log file records console output
from that execution.

This is a shell-level reporting
example, not a built-in Core feature.

### 33.3. Recommended test report fields

A reproducible test report should
include:

| Field | Description |
| :--- | :--- |
| Date | When testing was performed |
| Git revision | Commit identifier |
| Working tree status | Relevant uncommitted changes |
| Operating system | Host platform |
| Python version | Interpreter version |
| Dependency versions | Installed environment |
| Test command | Exact command used |
| Collected cases | Number of discovered tests |
| Passed cases | Successful tests |
| Failed cases | Failed tests |
| Other outcomes | Skipped or expected-failure cases |
| Duration | Framework-reported execution time |
| Observations | Relevant incidents or limitations |

### 33.4. Physical evidence

Physical acceptance evidence may
include:

- Device photographs.
- Console logs.
- Firmware identification.
- Serial port information.
- Completed acceptance checklists.
- Recorded observations.
- Reproduction instructions.
- Relevant hardware configuration details.

Physical validation reports should
identify which checks were directly
observed and which were reported
by the maintainer.

### 33.5. Privacy considerations

Before sharing testing evidence,
review it for:

- Personal filesystem paths.
- Private configuration contents.
- Executable arguments.
- Credentials.
- Access tokens.
- Personal information in screenshots.
- Unnecessary device identifiers.

Generated test logs and personal
configuration backups should not
be added to the repository without
review.

---

## 34. Test-Related Troubleshooting

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE test diagnostics">

A failed test should be investigated
before concluding that the failure
originates in the application.

The development environment,
dependencies and test configuration
may also influence the result.

<br clear="all">

### 34.1. Environment issues

| Symptom | Suggested check |
| :--- | :--- |
| pytest not found | Install requirements-dev.txt |
| Python command not found | Verify Python installation |
| Incorrect Python interpreter | Activate or directly use the intended virtual environment |
| ModuleNotFoundError | Verify dependencies and working directory |
| PyAutoGUI import failure | Verify the supported desktop environment |
| Unexpected dependency behavior | Compare installed dependency versions |

### 34.2. Collection issues

| Symptom | Suggested check |
| :--- | :--- |
| No tests collected | Verify the working directory and test filenames |
| Collection error | Inspect Python import or syntax errors |
| Unexpected collected count | Review test changes and parameterized cases |
| Duplicate test behavior | Inspect repeated or overlapping test definitions |

### 34.3. Assertion failures

Run the affected test with verbose
output.

```powershell
python -m pytest tests/test_action_engine.py -x -v
```

Inspect the expected value,
actual value and traceback.

Do not change assertions solely
to obtain a passing result.

### 34.4. Mocking failures

| Symptom | Suggested check |
| :--- | :--- |
| Expected mocked call not observed | Verify the patched lookup location |
| Unexpected argument values | Review normalization and execution behavior |
| Real application unexpectedly launches | Stop the test and inspect the mock boundary |
| Real keyboard input occurs | Stop the test and verify PyAutoGUI mocking |

Mocks should be applied where the
tested implementation resolves the
relevant dependency.

### 34.5. Persistence test failures

| Symptom | Suggested check |
| :--- | :--- |
| Permission error | Verify temporary directory accessibility |
| Destination cannot be replaced | Check file locks and destination type |
| Temporary file remains | Inspect cleanup and filesystem errors |
| JSON roundtrip fails | Verify serialization and schema validation |

Temporary test files should remain
isolated from personal profiles.

---

## 35. Current Testing Limitations

The Phase 03 testing strategy
establishes substantial functional
verification within the implemented
scope.

However, several forms of testing
remain outside the current baseline.

| Area | Current status |
| :--- | :--- |
| Automated Python unit testing | Implemented |
| Automated Python integration testing | Implemented |
| Cumulative regression testing | Implemented |
| Physical hardware acceptance | Performed |
| Formal code coverage measurement | Not performed |
| Dedicated automated C++ firmware tests | Not implemented |
| Automated hardware-in-the-loop testing | Not implemented |
| Formal performance benchmarking | Not performed |
| Long-duration stress testing | Not formally established |
| Formal fuzz testing | Not implemented |
| Mutation testing | Not implemented |
| Cross-platform validation | Not established |
| Dedicated security penetration testing | Not established |
| Independent quality assurance review | Not performed |
| Continuous integration enforcement | Not implemented |
| Commercial hardware certification | Not performed |

The current tests should not be
presented as evidence of activities
that have not been performed.

### 35.1. Simulated dependency limitations

Mocked dependencies reproduce
specified behaviors.

They cannot establish that every
real-world driver, application or
operating system implementation
will behave identically.

### 35.2. Physical test limitations

Physical acceptance was conducted
using the available reference
prototype and development environment.

The results do not establish
mechanical endurance, electrical
certification or compatibility with
every alternative hardware design.

### 35.3. Dependency version limitations

Production and development
dependency versions remain unpinned.

Future dependency versions may
introduce behavior changes that
require additional validation.

---

## 36. Potential Future Quality Improvements

Possible areas for future evaluation
include:

- Formal code coverage reporting.
- Continuous integration workflows.
- Automated regression checks on contributions.
- Dependency version locking.
- Cross-platform test environments.
- Automated firmware testing.
- Hardware-in-the-loop verification.
- Long-duration serial communication testing.
- Performance and latency measurement.
- Expanded malformed-input testing.
- Configuration fuzz testing.
- More extensive failure injection.
- Broader automated testing of graphical interfaces.

These are potential quality improvements.

They are not implemented features
or additional commitments in the
official project roadmap.

### Further Studio testing considerations

Phase 04 introduced permanent automated tests for graphical
components, configuration editing, profile management, background
device communication, action execution and lifecycle coordination.

Broader coverage, cross-platform verification, long-duration
communication tests and formal performance measurements remain
potential future improvements.

---

## 37. Phase 03 Quality Acceptance

The completed Phase 03 implementation
satisfies its defined functional
development objectives.

### Official milestones

- [x] Python desktop core.
- [x] Serial device communication.
- [x] Event parsing and validation.
- [x] Action execution engine.
- [x] Built-in keyboard shortcuts.
- [x] Application and browser launchers.
- [x] Persistent JSON configuration.

### Recorded final results

```text
Core version: 0.1.0
Firmware version: 0.4

Automated test modules: 14
Automated test cases: 680
Passed: 680
Failed: 0

Final configuration milestone:
    Manual checks passed: 154
    Manual checks not applicable: 1
    New automated tests: 167
    Physical acceptance: 25/25

Functional milestones completed: 7/7
```

The final recorded automated regression
was completed on November 30, 2026.

All seven functional milestones were
accepted within their defined scope.

This acceptance does not establish
production certification or guarantee
the absence of future defects.

---

## 38. AI-Assisted Testing and Validation

Artificial intelligence tools were
used throughout Phase 03 to assist
with:

- Test strategy proposals.
- Unit test generation.
- Integration test generation.
- Validation scenario design.
- Mocking examples.
- Failure analysis.
- Troubleshooting.
- Regression recommendations.
- Physical acceptance procedures.
- Technical documentation.

The project maintainer participated
in:

- Defining functional objectives.
- Approving implementation decisions.
- Integrating test files into the repository.
- Executing automated tests locally.
- Reviewing observed test results.
- Performing manual component verification.
- Conducting physical hardware acceptance.
- Reporting development incidents.
- Confirming milestone completion.

The automated test results recorded
in this document correspond to
executions performed by the project
maintainer.

Physical acceptance results correspond
to maintainer-reported testing of
the actual prototype.

AI-generated test cases and technical
documentation do not constitute
independent verification or certification.

For additional information, see the
[AI Usage Declaration](../AI-USAGE.md).

---

## 39. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [POIDE Deck](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [Core Architecture](core-architecture.md) | Internal component design |
| [Persistent Configuration](configuration.md) | JSON schema and persistence |
| [Action Catalog](actions.md) | Action implementations and contracts |
| [CLI Reference](cli.md) | Command-line operation |
| [Getting Started](getting-started.md) | Installation and initial verification |
| [Hardware Documentation](hardware.md) | Physical reference design |
| [Firmware Documentation](firmware.md) | Embedded behavior |
| [Serial Protocol](serial-protocol.md) | Communication and event validation |
| [Automated Core Test Directory](../core/tests/) | Core test implementation |
| [Studio Test Directory](../studio/tests/) | Studio test implementation |
| [POIDE Deck Studio](studio.md) | Graphical application reference |
| [Background Operation](studio-background.md) | Application lifecycle verification |
| [Application Settings](studio-settings.md) | Preference persistence and session recovery |
| [Automatic Device Connection](device-connection.md) | Connection and recovery verification |
| [Standalone Distribution](distribution.md) | Packaging and runtime verification |
| [Windows Installer](windows-installer.md) | Installer configuration and lifecycle |
| [Distribution Validation](distribution-validation.md) | Distribution acceptance and optimization |
| [Changelog](../CHANGELOG.md) | Development history |
| [AI Usage Declaration](../AI-USAGE.md) | AI-assisted development transparency |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |

The automated tests are part of the
POIDE Deck Core and Studio source code provided
under the project's
[MIT License](../LICENSE), subject to
applicable licensing conditions and
available contributor rights.

---

<div align="center">

  <img src="../assets/mascot/debugger.png"
       width="180"
       alt="POIDE software debugger">

  <p>
    <strong>
      Implement. Verify. Improve. Repeat.
    </strong>
  </p>

  <p>
    Quality is not established by a claim.<br>
    It is supported by reproducible evidence.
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
