
# Artificial Intelligence Usage Declaration

## 1. Purpose

POIDE recognizes artificial intelligence as a tool
for technological development, experimentation,
learning and knowledge sharing.

This document describes how artificial intelligence
has been used throughout the development of POIDE Deck,
including its physical prototype, firmware, desktop
software, visual identity and technical documentation.

## 2. Scope of AI Usage

Artificial intelligence has assisted in the following
areas of the project:

| Area | AI involvement |
| :--- | :--- |
| Firmware v0.4 | Code generation and technical assistance |
| POIDE Deck Core v0.1.0 | Architectural design assistance, code generation and implementation review |
| POIDE Deck Studio v0.1.0 | Architectural proposals, Python and QML code generation, graphical integration and implementation review |
| Graphical interface | Layout design assistance, reusable components, presentation logic and interface refinement |
| Profile management | Persistence integration, dirty tracking, protected operation workflows and error handling |
| Native application icons | Image provider implementation, executable selection and cache design assistance |
| Device integration | Background serial communication, reactive device state and recovery strategies |
| Runtime integration | Background action execution, queue management, binding isolation and lifecycle coordination |
| Serial communication | Implementation strategies and troubleshooting assistance |
| Event interpretation | Data modeling, parsing and validation logic |
| Action execution engine | Architectural proposals, implementation and extensibility design |
| Desktop automation | Keyboard, application and browser integration assistance |
| Persistent configuration | Schema design, validation logic and persistence implementation |
| Automated testing | Test generation, validation strategy and regression analysis |
| Software troubleshooting | Error interpretation, debugging assistance and proposed corrections |
| Technical documentation | Drafting, organization and technical explanations |
| README files | Writing, formatting and translation |
| Mascot illustrations | Generative image creation |
| Promotional banners | Generative image creation |
| Technical review | Code analysis and improvement suggestions |
| Project planning | Organization and development assistance |

## 3. Human Contributions

Human participation in POIDE Deck includes:

- Definition of the project concept and objectives.
- Hardware component selection.
- Recovery of electronic components.
- Physical assembly and wiring.
- Construction of the Cardboard Edition enclosure.
- Hardware testing and troubleshooting.
- Functional validation of the firmware.
- Definition and approval of software requirements.
- Configuration of the Python development environment.
- Integration of AI-assisted software implementations.
- Review and approval of architectural decisions.
- Execution of manual and automated software tests.
- Physical validation of desktop automation functionality.
- Identification, reporting and verification of development incidents.
- Definition and approval of the Studio graphical interface.
- Manual review of graphical behavior and usability.
- Selection and approval of profile management workflows.
- Identification of unnecessary interface controls and redundant operations.
- Verification of native icons using installed Windows applications.
- Verification of physical and virtual binary LED synchronization.
- Physical testing of all five supported desktop action types.
- Verification of device disconnection, reconnection and runtime recovery.
- Physical hardware maintenance and correction of soldering issues.
- Execution of final Core and Studio regression suites.
- Approval of final graphical and physical acceptance procedures.
- Acceptance of completed functional milestones.
- Technical and institutional decision-making.
- Project direction and repository maintenance.

## 4. Firmware and Software Development

### 4.1. Firmware v0.4

The initial experimental firmware was developed
through an AI-assisted prototyping approach,
commonly referred to as vibe coding.

Its primary purpose was to validate the physical
hardware, mechanical switches, binary LED indicators
and USB serial communication.

The firmware was subsequently reviewed and physically
tested by the project maintainer.

AI-generated code is not assumed to be correct,
secure or production-ready without validation.

### 4.2. POIDE Deck Core v0.1.0

POIDE Deck Core was developed through an iterative
AI-assisted engineering process.

Artificial intelligence contributed to architectural
proposals, source code generation, implementation
strategies, validation logic, automated test design,
debugging and technical documentation.

The project maintainer established the functional
requirements, approved technical decisions, integrated
the implementations, executed local tests and performed
physical hardware acceptance.

Development was organized into seven functional
milestones:

- Python desktop core.
- Serial device communication.
- Event parsing and validation.
- Action execution engine.
- Built-in keyboard shortcuts.
- Application and browser launchers.
- Persistent JSON configuration.

Each milestone incorporated incremental verification
and cumulative regression testing.

AI-generated implementations were evaluated through
manual verification, automated testing and interaction
with the physical POIDE Deck prototype.

AI assistance does not constitute independent
verification of software quality, security or correctness.

### 4.3. POIDE Deck Studio v0.1.0

POIDE Deck Studio was developed during Phase 04 through
an iterative AI-assisted engineering process.

The objective was to transform the existing desktop
automation infrastructure into a functional graphical
application for configuring, managing and operating
the physical POIDE Deck device.

Artificial intelligence assisted with:

- Software architecture and component organization.
- Python controller and service implementations.
- PySide6 and Qt Quick integration.
- QML interface design and reusable components.
- Visual action assignment and parameter editors.
- Executable file selection and native icon retrieval.
- Configuration persistence and profile management.
- Unsaved-change and overwrite protection.
- Background serial communication.
- Structured device event processing.
- Firmware readiness and physical page synchronization.
- Background action execution.
- Bounded execution queues and isolated binding snapshots.
- Application lifecycle and error recovery.
- Automated test generation and correction.
- Technical documentation and development organization.

Development was organized into six principal milestones:

- Graphical User Interface.
- Visual Action Assignment.
- Persistent Configuration and Profile Management.
- Device Connection and Serial Integration.
- Runtime Action Execution.
- Final Integration and Release.

The project maintainer defined the functional scope,
established development priorities, approved technical
decisions and integrated proposed implementations
into the local repository.

The maintainer also reviewed observable graphical
behavior, reported defects, requested corrections
and performed manual and physical acceptance checks.

Final interface decisions included removal of the
temporary manual runtime activation control, removal
of redundant graphical Import and Export operations,
and replacement of the inactive profile selector
with a profile name display.

These decisions were directed and approved by the
project maintainer.

### 4.4. Iterative Development and Corrections

AI-generated implementations, scripts and tests were
not assumed to be correct on their first execution.

Development included iterative corrections involving:

- QML property declarations.
- Graphical component integration.
- Profile identity test preparation.
- Native dialog isolation during automated testing.
- Visual binary LED ordering.
- Profile operation coordination.
- Runtime synchronization.
- Documentation consistency and script encoding.

Reported failures were investigated and corrected
within the applicable development scope.

The project maintainer executed proposed corrections
locally and reported the resulting behavior.

A generated test or diagnostic procedure is not
considered independently verified merely because
it was produced using artificial intelligence.

### 4.5. Preservation of Existing Components

Studio development reused the existing Core action,
configuration and communication infrastructure.

Core v0.1.0 and firmware v0.4 were preserved
throughout Phase 04 development.

The existing serial protocol and configuration
schema remained compatible with Studio.

The graphical application introduced its own
controller, presentation components and background
services without requiring a replacement Core
implementation.

## 5. Technical Validation

### 5.1. Firmware Validation

On November 29, 2026, firmware v0.4 successfully
completed ten functional acceptance tests,
as reported by the project maintainer.

These tests covered:

- LED initialization.
- Initial page selection.
- Mechanical switch operation.
- Sustained button presses.
- Circular page navigation.
- Action identifier generation.
- Binary LED representation.
- Device reset behavior.

These results establish a functional experimental
baseline, not a production certification.

### 5.2. Core Validation

On November 30, 2026, POIDE Deck Core v0.1.0
completed the seven functional milestones
established for Phase 03.

The recorded validation results include:

| Verification | Recorded result |
| :--- | :--- |
| Functional milestones | 7/7 completed |
| Automated test modules | 14 |
| Automated test cases | 680/680 passed |
| Physical acceptance checks accumulated across six milestone sessions | 97/97 passed |
| Final milestone physical acceptance | 25/25 passed |

Automated tests were executed locally by the project
maintainer using the validated Python development
environment.

Physical acceptance checks were performed using the
actual POIDE Deck Cardboard Edition prototype and
reported by the project maintainer.

The accumulated physical acceptance count includes
scenarios repeated across different milestones and
does not represent 97 unique hardware test cases.

Automated testing used simulated external dependencies
where appropriate, while physical acceptance verified
actual hardware communication and observable desktop
behavior.

These verification activities establish a functional
baseline within the tested development scope.

They do not establish complete code coverage,
independent security assessment, cross-platform
compatibility or production certification.

Further details are available in the
[Testing & Quality Assurance documentation](docs/testing.md).

### 5.3. Studio Validation

POIDE Deck Studio v0.1.0 completed its technical
acceptance on December 9, 2026.

The recorded final verification results are:

| Verification | Recorded result |
| :--- | :--- |
| Studio automated test modules | 9 |
| Studio automated test cases | 338/338 passed |
| Core regression test cases | 680/680 passed |
| Combined automated test cases | 1018/1018 passed |
| Failed automated tests | 0 |
| Final physical acceptance checks | 21/21 passed |
| Dependency integrity verification | Passed |
| Python compilation verification | Passed |

The final automated regressions recorded:

| Component | Passing tests | Execution time |
| :--- | ---: | ---: |
| POIDE Deck Core | 680 | 1.41 seconds |
| POIDE Deck Studio | 338 | 25.23 seconds |

Automated tests were executed locally by the project
maintainer using Windows 11, Python 3.11.9 and the
corresponding development environments.

Studio graphical validation used PySide6 6.12.1.

The Studio regression suite includes controller,
catalog, icon provider, executable picker, QML,
profile management, device integration and runtime
execution tests.

The final physical acceptance included:

- Application startup and graphical operation.
- Profile creation, storage and loading.
- Unsaved-change protection.
- Native application icon presentation.
- Compatible serial device discovery.
- Firmware readiness detection.
- Physical navigation and binary LED synchronization.
- Independent physical and graphical page states.
- Execution of all five supported Core action types.
- Automatic runtime availability.
- Profile synchronization during execution.
- Device disconnection and reconnection.
- Controlled application shutdown.

The physical acceptance checks were performed using
the actual POIDE Deck v0.4 Cardboard Edition prototype
and reported by the project maintainer.

The 1018 passing automated tests represent the
combined Core and Studio regression results.

The 21 final physical checks are a separate
acceptance procedure and are not included in the
automated test count.

### 5.4. Verification Boundaries

AI-assisted development and successful regression
testing do not independently establish:

- Complete absence of software defects.
- Comprehensive code coverage.
- Independent security assessment.
- Production-grade reliability.
- Formal performance guarantees.
- Cross-platform compatibility.
- Hardware or software certification.

Documented limitations remain applicable despite
the successful functional acceptance results.

Complete verification evidence is available in the
[Testing & Quality Assurance documentation](docs/testing.md).

Additional implementation details are available in:

- [Studio README](studio/README.md).
- [Studio User Guide](docs/studio.md).
- [Studio Architecture](docs/studio-architecture.md).
- [Studio Interface](docs/studio-interface.md).
- [Studio Profiles](docs/studio-profiles.md).
- [Studio Device Integration](docs/studio-device.md).
- [Studio Runtime](docs/studio-runtime.md).
- [Troubleshooting](docs/troubleshooting.md).

## 6. Human Oversight

AI-generated contributions should be evaluated
according to their purpose and potential impact.

POIDE encourages:

- Understanding generated code before deployment.
- Reviewing technical recommendations.
- Testing implemented functionality.
- Documenting limitations.
- Correcting inaccurate information.
- Evaluating security and licensing implications.

Final project decisions remain under human supervision.

## 7. Intellectual Property

The use of artificial intelligence does not
automatically establish copyright ownership over
generated material.

POIDE does not claim exclusive authorship over
content solely generated by artificial intelligence.

Applicable intellectual property rights, third-party
licenses and service terms must be respected.

Project licenses apply only to rights that the
respective contributors are legally entitled to grant.

## 8. Transparency and Contributions

Contributors are encouraged to disclose substantial
AI involvement in their contributions, particularly
when it affects:

- Source code.
- Technical documentation.
- Security-related implementations.
- Automated tests and validation procedures.
- Visual assets.
- Intellectual property considerations.

AI assistance is not inherently prohibited.
However, contributors remain responsible for reviewing
and validating their submissions.

## 9. Institutional Position

Artificial intelligence should complement human
learning, creativity and engineering judgment.

It should not replace technical understanding,
critical thinking or responsibility.

POIDE seeks to build technology while sharing
the knowledge necessary to understand it.

**Build. Learn. Document. Share.**
