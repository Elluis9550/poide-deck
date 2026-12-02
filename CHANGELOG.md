
# Changelog

All notable changes to POIDE Deck will be documented
in this file.

The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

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
