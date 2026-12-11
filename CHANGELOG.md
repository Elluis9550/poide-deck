
# Changelog

All notable changes to POIDE Deck will be documented
in this file.

The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

#### Autonomous Desktop Operation

- Native Windows system tray integration.
- Background execution while the main application window is hidden.
- System tray actions for restoring and exiting Studio.
- System tray synchronization with device connection status.
- Single-instance enforcement using local interprocess communication.
- Activation and restoration of the existing application instance.
- Controlled application shutdown with unsaved-profile protection.
- Permanent automated tests for the application lifecycle.

#### Application Settings and Session Persistence

- Versioned application preferences using JSON schema version 1.
- Dedicated application data directory independent of the installation.
- Atomic persistence and validation of application preferences.
- Graphical settings dialog integrated with the Studio toolbar.
- Staged preference editing with Save, Cancel and Restore Defaults.
- Startup profile selection with empty, last-used and default modes.
- Native file selection for startup profiles.
- Automatic recovery of persistent profiles during initialization.
- Per-user Windows startup registration.
- Optional startup in background mode without displaying the main window.
- Support for source and packaged Windows startup commands.
- Registry and preference persistence rollback on configuration failures.

#### Automatic Device Connection and Recovery

- Automatic connection to compatible serial devices.
- Persistent USB device identification using VID, PID and serial number.
- Preferred device and serial port persistence.
- Safe handling of missing, unknown and ambiguous devices.
- Automatic reconnection after unexpected connection loss.
- Progressive reconnection intervals with bounded retry delays.
- Device recovery following serial port reassignment.
- Independent automatic connection and reconnection preferences.
- Firmware Ready state verification before persisting device identity.
- Recovery cancellation following intentional disconnection.
- Shutdown protection against pending automatic connection attempts.

#### Standalone Windows Distribution

- PyInstaller 6.22.3 build specification.
- Dedicated build dependency requirements.
- One-directory Windows x64 application distribution.
- Embedded Python runtime and required application dependencies.
- Centralized source and packaged resource resolution.
- Packaged QML interface and institutional branding resources.
- Support for Core integration without a physical Core source directory.
- Windowed executable without an additional console.
- Windows executable version information and product metadata.
- Standalone execution independent of the repository working directory.

#### Windows Installer

- Inno Setup 6.7.3 installer specification.
- Permanent application identifier for installation lifecycle management.
- Per-user installation without administrative privileges.
- English and Spanish installer languages.
- Custom POIDE installer icon and branded wizard images.
- Project license presentation during installation.
- Configurable destination directory.
- Start Menu and optional desktop shortcuts.
- Windows installed-application registration.
- Automatic migration of existing Windows startup commands.
- Ownership-aware cleanup of startup registration during uninstallation.
- Preservation of personal profiles and application preferences.

#### Distribution Licensing Materials

- Third-party license and copyright notice collection.
- Python, PySerial, PyAutoGUI, PyInstaller and OpenSSL license materials.
- Inno Setup license documentation.
- Qt LGPLv3 and GPLv3 license texts.
- Upstream Qt component attribution files.
- Qt for Python and Shiboken6 software bills of materials.
- Third-party notices identifying bundled runtime components.
- Qt LGPL documentation covering source availability,
  compatible library replacement and application rebuild procedures.
- Corresponding Qt, PySide6 and Shiboken6 source archive collection.
- Separate third-party source package with SHA256 manifest.

#### Technical Documentation

- Background operation and application lifecycle documentation.
- Application settings and session persistence documentation.
- Automatic device connection and recovery documentation.
- Standalone distribution and build documentation.
- Windows installer documentation.
- Distribution validation and optimization reference.
- Updated Getting Started guide.
- Updated English and Spanish project README files.
- Updated project licensing documentation.

### Changed

- Studio now supports autonomous desktop operation independently
  of the visibility of its main window.
- Application preferences and personal profiles are stored
  independently of packaged program resources.
- Startup profile recovery is performed before automatic
  device connection.
- Windows startup integration supports both development
  and installed application execution.
- The Core bridge supports both source and frozen execution modes.
- PyInstaller QML collection is restricted to required modules.
- Qt Quick control styles and native dialog dependencies are retained.
- Unused Qt modules and native plugins are excluded.
- Optional Python dependencies not required by keyboard automation
  are excluded from the distribution.
- Third-party license resources are bundled with the application.
- Windows executable metadata now identifies POIDE Deck Studio,
  product version, publisher and copyright information.
- Updated project development status to reflect completion
  of the distribution and expansion phase.

### Removed

- Unnecessary Qt WebEngine dependencies from the optimized distribution.
- Unused Qt Quick 3D, PDF, multimedia and virtual keyboard components.
- Unused QML debugging plugins.
- Optional PyAutoGUI dependencies not required by existing actions.
- Legacy Mesa llvmpipe and LLVM software OpenGL renderer.

Windows Direct3D 11 and WARP rendering remain supported.

### Fixed

- Corrected restoration of hidden and minimized Studio windows.
- Prevented duplicate application instances across supported
  execution modes.
- Improved device recovery following unexpected disconnection.
- Prevented automatic reconnection following intentional disconnection.
- Prevented ambiguous device selection during automatic recovery.
- Prevented automatic connection following failed startup recovery.
- Corrected settings persistence behavior when Windows startup
  registration fails.
- Implemented startup registration rollback when preference
  persistence fails.
- Corrected application resource resolution outside the repository.
- Preserved relative QML branding paths in packaged execution.
- Corrected missing test imports during settings GUI validation.
- Accommodated upstream attribution JSON containing unescaped
  control characters without modifying the original source files.

### Security

- Automatic device recovery requires a recognizable preferred
  USB identity.
- Unrelated and ambiguous serial devices are not selected
  during automatic reconnection.
- Startup profile recovery rejects missing and invalid local paths.
- Profile selection accepts existing local JSON files only.
- Settings persistence uses validated application preferences.
- Installer startup cleanup is restricted to registrations
  associated with the installed executable.
- SHA256 integrity verification is used for distribution artifacts
  and third-party source archives.
- Original third-party license materials are preserved byte-for-byte
  in the standalone distribution.

USB identification is not cryptographic device authentication.

Project-generated executables remain unsigned.

### Validation

#### Automated Regression

| Component | Passing tests |
| :--- | ---: |
| POIDE Deck Core | 680 |
| POIDE Deck Studio | 794 |
| **Combined baseline** | **1474** |

- Studio regression completed in 50.29 seconds.
- Core regression completed in 1.97 seconds.
- Python dependency verification completed successfully.
- Python source compilation completed successfully.
- Git whitespace verification completed successfully.
- Core and firmware production source code remained unchanged.

#### Distribution Acceptance

| Validation | Result |
| :--- | :---: |
| Original Windows Sandbox installation | 15/15 |
| Minimal standalone distribution | 11/11 |
| Direct3D and WARP rendering | 2/2 |
| Optimized Windows Sandbox installation | 10/10 |
| **Total** | **38/38** |

Additional functional acceptance covered:

- System tray operation and background action execution.
- Single-instance activation.
- Persistent application preferences.
- Automatic startup with Windows.
- Startup with the main window hidden.
- Profile recovery.
- Automatic device connection and reconnection.
- Standalone execution outside the source repository.
- Installer appearance, installation and uninstallation.
- Preservation of personal application data.
- Physical ESP32 communication and action execution
  on the host computer.

Windows Sandbox validation confirmed offline installation
without a preinstalled Python development environment.

Physical USB device communication was verified on the host
computer, not inside Windows Sandbox.

#### Distribution Optimization

| Metric | Original | Optimized |
| :--- | ---: | ---: |
| Standalone distribution size | 427.54 MiB | 137.47 MiB |
| Installer size | 115.32 MiB | 33.55 MiB |
| Distribution files | 2987 | 2161 |
| Installer compilation time | 80.24 s | 22.28 s |

- Standalone distribution size reduced by approximately 67.85%.
- Installer size reduced by approximately 70.91%.
- Installer compilation time reduced by approximately 72.23%.
- Required QML resources and branding assets preserved.
- Existing action execution capabilities preserved.
- Third-party license materials included in the optimized package.
- Source archive package generated and integrity verified.

### Compatibility

- POIDE Deck Studio v0.1.0.
- POIDE Deck Core v0.1.0.
- POIDE Deck Firmware v0.4.
- Python 3.11.9.
- PySide6 and Qt 6.12.1.
- Windows x64 distribution.
- Existing JSON profile schema version 1.
- Existing ESP32 hardware and serial communication protocol.

No firmware modifications or Core production changes
were required during this development phase.

### Known Limitations

- Windows 11 remains the validated desktop platform.
- Linux and macOS distributions are not currently available.
- Independent physical computer validation remains outstanding.
- Windows Sandbox does not establish physical USB compatibility.
- Compatible USB serial drivers must be available on the host.
- Project-generated executables are not digitally signed.
- Additional graphics hardware configurations require validation.

### Release Preparation

- Optimized Windows installer generated and functionally validated.
- Standalone executable metadata and resource inventory verified.
- Third-party licensing materials integrated into the distribution.
- Corresponding Qt source materials collected for public distribution.
- Final public distribution remains subject to verification
  of applicable third-party redistribution requirements.
- Final release artifacts and checksums must be generated
  from the completed documentation and distribution configuration.

## [studio-v0.1.0] - 2026-12-09

### Added

#### POIDE Deck Studio v0.1.0

- Graphical desktop application built with PySide6 and Qt Quick.
- Visual configuration of 90 action slots across 15 pages.
- Action inspector with parameter editing and validation.
- Support for all five built-in Core action types:
  - `debug.log`
  - `keyboard.press`
  - `keyboard.hotkey`
  - `application.launch`
  - `browser.open`
- Executable file selection and native application icon extraction.
- Bounded application icon cache with fallback presentation.
- JSON profile management compatible with Core schema version 1.
- New, Open, Save, Save As and Duplicate profile operations.
- Reactive profile state and unsaved-change indicators.
- Unsaved-change, overwrite and application-close protection.
- Compatible serial port discovery and manual port selection.
- Background serial communication and structured event processing.
- Firmware version and readiness indicators.
- Physical page synchronization and binary LED indicators.
- Independent physical navigation and visual editing.
- Timestamped event log with execution feedback.
- Background action execution through an independent action engine.
- Bounded FIFO execution queue and isolated binding snapshots.
- Automatic runtime activation when the device is connected and ready.
- Controlled cancellation of pending actions.
- Automated controller, service, profile, runtime and QML tests.

### Changed

- Integrated existing Core components into the graphical application.
- Replaced temporary manual runtime activation with automatic execution.
- Removed redundant graphical Import and Export operations.
- Replaced the inactive profile selector with a profile name display.
- Preserved the existing internal profile APIs.
- Updated the English and Spanish project README files.
- Preserved compatibility with Core v0.1.0 and firmware v0.4.

### Fixed

- Removed executable extensions from displayed application names.
- Corrected the visual order of binary LED indicators.
- Protected profile state against invalid assignments and file operations.
- Improved recovery from connection failures and unexpected disconnections.
- Prevented concurrent profile operations and serial connections.
- Implemented controlled background worker shutdown.

### Security

- Reused Core action and configuration validation.
- Prevented action execution before firmware readiness.
- Prevented new executions after device disconnection.
- Cancelled pending actions when relevant assignments or profiles change.
- Preserved existing files unless overwrite authorization is granted.
- Preserved the active profile when replacement operations fail.

### Validation

- Successfully passed 338 Studio automated test cases in the
  regression recorded on December 9, 2026.
- Preserved the Core baseline of 680 passing test cases.
- Combined component baseline: 1018 passing automated tests.
- Physically validated all five built-in action types.
- Verified physical navigation, LED synchronization, profile changes,
  connection recovery and controlled application shutdown.
- Validated operation on Windows 11 with Python 3.11.9
  and firmware v0.4.

Physical acceptance results were reported by the maintainer.

Final Phase 04 functional acceptance completed successfully on December 9, 2026.
- Core regression: 680/680 automated tests passed.
- Studio regression: 338/338 automated tests passed.
- Combined baseline: 1018/1018 automated tests passed.
- Final physical acceptance: 21/21 checks passed.
- Dependency verification and Python compilation passed.

### Known Limitations

- Windows 11 is the only formally validated desktop platform.
- Standalone packaging, installation and distribution remain pending.
- Serial port reconnection requires user intervention.
- Externally modified JSON profiles are not automatically reloaded.
- Pending action cancellation does not forcibly interrupt an
  already running action.
- Configuration and serial device authentication are not implemented.
- Desktop actions are not sandboxed.
- Formal code coverage and performance benchmarks have not
  been established.

Core v0.1.0 and firmware v0.4 remain unchanged.

### Release Documentation

- [Studio application documentation](studio/README.md).
- [Studio user guide](docs/studio.md).
- [Studio architecture](docs/studio-architecture.md).
- [Graphical interface reference](docs/studio-interface.md).
- [Profile management](docs/studio-profiles.md).
- [Device and serial integration](docs/studio-device.md).
- [Runtime execution](docs/studio-runtime.md).
- [Consolidated testing documentation](docs/testing.md).
- [Consolidated troubleshooting](docs/troubleshooting.md).
- [Updated AI usage declaration](AI-USAGE.md).

## [core-v0.1.0]

### Added

#### POIDE Deck Core v0.1.0

- Modular Python desktop automation engine.
- Automatic serial device detection using USB VID and PID.
- Interactive and manual serial port selection.
- Non-blocking serial communication and message buffering.
- Structured event parsing and semantic validation.
- Extensible action execution engine.
- Support for 90 configurable action identifiers.
- Five built-in action types:
  - `debug.log`
  - `keyboard.press`
  - `keyboard.hotkey`
  - `application.launch`
  - `browser.open`
- Persistent JSON configuration with schema version 1.
- Structural and functional configuration validation.
- Atomic configuration file replacement.
- Complete action binding replacement.
- Public example configuration.
- Command-line interface with independent demonstration modes.
- Structured execution results and error handling.
- Controlled application startup and shutdown.
- Automated unit and integration test suites.

#### Documentation

- English and Spanish Core README files.
- Core architecture documentation.
- Persistent configuration reference.
- Action catalog and extensibility guide.
- Command-line interface reference.
- Testing and quality assurance documentation.
- Dedicated troubleshooting guide.

### Changed

- Updated the main English and Spanish README files.
- Updated the hardware and firmware documentation.
- Expanded the serial protocol specification.
- Updated the installation and getting started guide.
- Updated the roadmap to reflect completion of Phase 03.
- Expanded the artificial intelligence usage declaration.
- Updated repository exclusions for Python development
  artifacts and personal configuration files.

### Fixed

- Improved serial reception through non-blocking reads
  and persistent message buffering.
- Resolved an apparent graceful shutdown issue observed
  during serial communication development.
- Corrected execution logging for invalid action events
  without a valid action identifier (BUG-002).

### Security

- Strict validation of serial action events.
- Rejection of duplicate JSON keys and action identifiers.
- Rejection of unsupported configuration fields and
  non-finite numeric values.
- Executable path and argument validation.
- Application launching without implicit shell execution.
- Browser URL validation restricted to HTTP and HTTPS.
- Preservation of the PyAutoGUI failsafe mechanism.
- Exclusion of personal default configuration from
  version control.

### Validation

- Completed all seven functional milestones of Phase 03
  on November 30, 2026.
- Successfully passed 680 automated test cases across
  14 test modules.
- Completed 97 accumulated physical acceptance checks
  across six milestone validation sessions, including
  repeated verification scenarios.
- Successfully completed 25 out of 25 physical acceptance
  checks during the final configuration milestone.
- Validated operation on Windows 11 with Python 3.11.9
  and firmware v0.4.

Physical acceptance results were reported by the maintainer.

### Known Limitations

- Windows 11 is the only formally validated platform.
- Automatic serial reconnection is not implemented.
- Action execution remains synchronous.
- Configuration changes require restarting Core.
- Dynamic plugin loading is not implemented.
- Configuration and serial device authentication
  are not implemented.
- Desktop actions are not sandboxed.
- Graphical configuration through POIDE Deck Studio
  remains planned for Phase 04.
- Standalone installation and distribution remain pending.
- Formal code coverage and performance benchmarks
  have not been established.

Firmware v0.4 remains unchanged.

## [0.4] - 2026-11-29

### Added

#### Hardware

- ESP32-based hardware controller.
- Eight recycled mechanical switches.
- Six action buttons and two navigation buttons.
- Four binary LED indicators.
- Handmade Cardboard Edition enclosure.

#### Firmware

- Fifteen selectable navigation pages.
- Ninety unique action identifiers.
- Circular page navigation.
- Independent button debouncing (30 ms).
- Binary LED page representation.
- USB serial communication at 115200 baud.
- LED initialization and diagnostic sequence.
- Serial action and navigation events.

#### Documentation

- English and Spanish README files.
- Hardware documentation.
- Serial protocol specification.
- Firmware documentation.
- Installation and reproduction guide.
- Development roadmap.
- Troubleshooting and frequently asked questions.

#### Branding and Governance

- POIDE institutional visual identity.
- Project banner and mascot illustrations.
- Branding and visual identity policy.
- Artificial intelligence usage declaration.
- Project licensing policy.
- MIT License for source code.
- CC BY 4.0 for technical documentation.

### Security

- Static firmware source code review.

### Validation

- Successfully completed 10 out of 10 functional
  acceptance tests, as reported by the maintainer.
- Verified mechanical switch operation.
- Verified all fifteen binary page representations.
- Verified circular navigation.
- Verified action identifier boundaries.
- Verified device reset behavior.

### Known Limitations

- Desktop automation software is not implemented.
- Action assignments are not yet configurable.
- Serial communication is currently unidirectional
  at the application protocol level.
- The enclosure remains an experimental prototype.

---

**POIDE — Building technology. Sharing knowledge.**
