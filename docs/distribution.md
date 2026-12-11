# POIDE Deck — Windows Application Distribution

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_x64-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/PyInstaller-6.22.3-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Size_Reduction-67.85%25-2E7D32?style=for-the-badge">

  <p><strong>Standalone packaging, runtime resources and distribution optimization</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="studio.md">Studio Overview</a> |
    <a href="studio-architecture.md">Studio Architecture</a>
  </p>

</div>

---

## Overview

POIDE Deck Studio provides a standalone Windows
distribution that allows users to execute the application
without configuring a Python development environment.

The distribution integrates:

- POIDE Deck Studio.
- POIDE Deck Core.
- Python runtime.
- Qt and PySide6 libraries.
- Serial communication dependencies.
- Keyboard automation dependencies.
- QML interface resources.
- Institutional branding.
- Third-party licensing materials.

The standalone distribution also serves as the foundation
for the Windows installer.

## Distribution Architecture

POIDE Deck separates application development,
distribution generation and installation.

The Windows distribution workflow consists of the
following stages:

    POIDE Deck Source Code
              |
              v
      Python Environment
              |
              v
          PyInstaller
              |
              v
     Standalone Distribution
              |
              v
          Inno Setup
              |
              v
       Windows Installer

PyInstaller generates the standalone application.

Inno Setup packages the resulting distribution into
a Windows installation executable.

Neither packaging stage requires modifications to
POIDE Deck Core or the physical device firmware.

## Supported Execution Environments

Studio supports three application execution environments.

| Environment | Description |
|---|---|
| Source | Application executed through the Python development environment. |
| Standalone | Application executed directly from the generated distribution. |
| Installed | Application deployed through the Windows installer. |

All three environments use the same Studio application
architecture and Core functionality.

Persistent application preferences remain independent
of the execution environment.

## Build Environment

The distribution was developed and validated using
the following software versions:

| Component | Version |
|---|---|
| POIDE Deck Studio | 0.1.0 |
| POIDE Deck Core | 0.1.0 |
| Python | 3.11.9 |
| PySide6 | 6.12.1 |
| Qt | 6.12.1 |
| Shiboken6 | 6.12.1 |
| PyInstaller | 6.22.3 |
| PyInstaller Hooks Contrib | 2026.11 |
| PySerial | 3.5 |
| PyAutoGUI | 0.9.54 |
| Inno Setup | 6.7.3 |

The current distribution targets Windows x64.

These versions describe the validated build environment.

Not all runtime dependencies are currently pinned
to exact versions in the project requirements files.

## Build Dependencies

The Studio build dependencies are defined in:

    studio/requirements-build.txt

The build requirements extend the regular Studio
runtime requirements with packaging tools.

    -r requirements.txt
    pyinstaller==6.22.3
    pyinstaller-hooks-contrib==2026.11

PyInstaller is required for distribution generation
but is not required as an independently installed
application on end-user systems.

Development and testing dependencies are maintained
separately from packaged application functionality.

## Preparing the Build Environment

From the repository root, create a dedicated Python
virtual environment if one is not already available.

    python -m venv studio/.venv

Install the distribution build dependencies.

    studio/.venv/Scripts/python.exe -m pip install -r studio/requirements-build.txt

Verify the installed environment.

    studio/.venv/Scripts/python.exe -m pip check

Verify the PyInstaller version.

    studio/.venv/Scripts/python.exe -m PyInstaller --version

The build environment must contain the required
runtime dependencies and distribution resources
before packaging begins.

## PyInstaller Specification

The distribution configuration is maintained in:

    studio/poide-deck-studio.spec

The specification defines:

- The Studio application entry point.
- Studio and Core module discovery paths.
- Required Python imports.
- QML interface resources.
- Institutional branding resources.
- Third-party license resources.
- Native Qt dependency collection.
- Optional dependency exclusions.
- Windows executable metadata.
- Application icon configuration.
- Standalone distribution structure.

Maintaining a dedicated specification allows the
distribution configuration to remain under version
control alongside the application source code.

## Building the Standalone Distribution

From the repository root, execute:

    studio/.venv/Scripts/python.exe -m PyInstaller --clean studio/poide-deck-studio.spec

The standard distribution output is located at:

    dist/POIDE Deck Studio/

Intermediate build resources are generated under:

    build/

The application entry point is:

    dist/POIDE Deck Studio/POIDE Deck Studio.exe

Build and distribution output directories are excluded
from normal source control tracking.

Release artifacts are managed separately from
application source code.

## One-Directory Distribution

POIDE Deck Studio uses PyInstaller's one-directory
distribution format.

The executable is distributed alongside its required
runtime libraries and application resources.

The distribution follows this general structure:

    POIDE Deck Studio/
    |-- POIDE Deck Studio.exe
    `-- _internal/
        |-- assets/
        |   `-- branding/
        |       |-- logo-deck.png
        |       `-- logo-poide.png
        |-- licenses/
        |-- studio/
        |   `-- poide_studio/
        |       `-- qml/
        |-- PySide6/
        |-- shiboken6/
        |-- Python runtime libraries
        `-- Additional runtime dependencies

The complete directory is required for standalone
application execution.

The main executable must not be distributed
independently of its associated runtime resources.

The distribution does not require the original
repository or development virtual environment.

## Runtime Resource Resolution

Source and packaged execution environments use
different filesystem layouts.

Studio centralizes resource resolution through:

    studio/poide_studio/runtime_paths.py

The runtime paths module exposes the following
resource resolution functions:

| Function | Responsibility |
|---|---|
| is_packaged() | Determines whether Studio is running as a frozen application. |
| resource_root() | Resolves the root application resource directory. |
| studio_directory() | Resolves the Studio resource directory. |
| qml_directory() | Resolves the QML interface directory. |
| main_qml_path() | Resolves the main QML entry point. |
| branding_directory() | Resolves institutional branding resources. |
| application_icon_path() | Resolves the application icon. |

### Source Execution

During source execution, application resources are
resolved relative to the repository structure.

    Repository Root/
    |-- assets/
    |-- core/
    `-- studio/

Resource paths are derived from the module location
rather than the current working directory.

### Packaged Execution

During packaged execution, Studio detects the frozen
application environment through sys.frozen.

The packaged resource root is obtained from
PyInstaller's sys._MEIPASS attribute.

In the current one-directory distribution, this
corresponds to the bundled internal resource directory.

    POIDE Deck Studio/
    |-- POIDE Deck Studio.exe
    `-- _internal/

The absence of the expected packaged resource
directory is treated as an initialization error.

## QML Resource Compatibility

The packaged QML directory preserves the relevant
source directory structure.

This allows existing relative resource references
within QML components to remain compatible with
standalone execution.

The distribution includes:

- Main application window.
- Interface components.
- Studio panels.
- Theme resources.
- Profile operation dialogs.
- Application settings dialog.
- Existing QML interface resources.

Both institutional branding images remain accessible
through their existing resource references.

No redesign of the QML interface is required for
packaged execution.

## POIDE Deck Core Integration

Studio integrates POIDE Deck Core through:

    studio/poide_studio/core_bridge.py

During source execution, the Core bridge locates
the Core source directory within the repository.

The directory is validated before being added to
Python's module search path.

During packaged execution, the Core bridge imports
the bundled Core modules directly.

A physical Core source directory is therefore not
required in the standalone distribution.

The packaged application preserves access to:

- Core version information.
- SerialManager.
- EventParser.
- ActionEngine.
- Registered action implementations.
- Existing action engine initialization.

The PyInstaller specification includes the Core
source directory in its module analysis paths.

This allows Core functionality to be incorporated
into the packaged Python application.

## Distribution Independence

The standalone application was designed to execute
independently of the development environment.

Distribution independence includes:

- No requirement for the original repository.
- No requirement for the development virtual environment.
- No separate Python installation requirement.
- No separate PySide6 installation requirement.
- No dependency on the original working directory.
- No requirement for a physical Core source tree.

Standalone execution was validated by copying the
complete application distribution to a temporary
directory outside the repository.

Subsequent clean environment validation was performed
using Windows Sandbox.

## Application Data Independence

Application preferences and user profiles are not
stored inside the generated distribution.

Persistent application settings are stored in:

    %LOCALAPPDATA%\POIDE\POIDE Deck Studio\settings.json

Personal profiles remain in user-selected locations.

This separation allows application distribution
files to be replaced without intentionally modifying
personal profile contents or application settings.

For additional information, see
[Studio Application Settings](studio-settings.md).

## Distribution Optimization

The initial standalone distribution contained a broad
collection of Qt runtime libraries, QML modules and
optional Python dependencies.

A dedicated optimization process was performed to
reduce distribution size while preserving existing
Studio functionality.

Optimization focused on:

- Optional Python dependencies.
- QML module collection.
- Native Qt plugin collection.
- Unused graphical components.
- Legacy software rendering libraries.

Optimization was implemented within the PyInstaller
specification rather than by modifying production
application functionality.

## Optional Python Dependency Exclusions

POIDE Deck Core currently uses PyAutoGUI for keyboard
press and keyboard hotkey execution.

Several optional PyAutoGUI features are not required
by the current action implementations.

The following Python packages are excluded from
the optimized distribution:

| Package | Primary functionality |
|---|---|
| mouseinfo | Mouse position and display inspection. |
| pyscreeze | Screenshot and image-based screen operations. |
| pygetwindow | Window discovery and manipulation. |
| pyrect | Rectangle geometry utilities. |
| pymsgbox | Graphical message boxes. |
| pyperclip | Clipboard management. |
| pytweening | Interpolation and pointer movement easing. |
| PIL | Python image processing. |

The specification also excludes development or
unused graphical dependencies:

- pytest
- tkinter

Keyboard compatibility was validated with the
optional packages unavailable.

Validation confirmed that keyboard key definitions,
key presses and hotkey execution remained functional.

The exclusions apply to distribution generation.

They do not remove dependencies from the development
environment or modify upstream package source code.

Future action implementations requiring excluded
features must review the packaging configuration.

## QML Module Optimization

The default PyInstaller Qt QML collector may include
modules that are not required by the Studio interface.

Studio restricts QML collection using an explicit
module allowlist.

The allowlist retains the QML modules required by
the interface and its supporting components.

Preserved module groups include:

- QML and QtQml base modules.
- QtQml.Models.
- QtQml.WorkerScript.
- QtQuick.
- QtQuick.Controls.
- QtQuick.Dialogs.
- QtQuick.Layouts.
- QtQuick.Templates.
- QtQuick.Window.
- QtQuick.Effects.
- QtQuick.Shapes.
- QtQuick.NativeStyle.
- QtQuick.VectorImage.
- Selected Qt.labs modules.

Qt Quick Controls styles and native dialog
implementations remain included to preserve
interface compatibility.

QML design helpers and unrelated module families
are excluded where they are not required.

## Native Qt Plugin Optimization

The distribution specification also filters native
Qt plugin collection.

Excluded plugin categories and components include:

- QML debugging and profiling plugins.
- PDF image format integration.
- Virtual keyboard integration.

The optimized distribution excludes unrelated
Qt runtime families such as:

- Qt WebEngine.
- Qt Quick 3D.
- Qt PDF.
- Qt Virtual Keyboard.
- Qt Multimedia.

The retained Qt libraries continue to support
Studio's existing graphical interface, dialogs,
system tray and local instance communication.

The QML and plugin collectors are restored to
their original functions after successful
PyInstaller analysis.

## Graphics Rendering

The initial distribution included Qt's legacy
software OpenGL renderer:

    opengl32sw.dll

Binary inspection identified the following
components within this library:

- Mesa 11.2.2.
- LLVM 3.6.2.
- llvmpipe.
- Gallium.

The library occupied approximately 19.68 MiB.

An isolated experimental distribution was created
without modifying the original standalone build.

The experimental distribution was validated using:

- Direct3D 11 rendering.
- Windows software rendering through WARP.

The optimized PyInstaller specification excludes
the legacy software OpenGL renderer from the
final binary collection.

Direct3D 11 and WARP remain available through
the Windows graphics environment.

The application was subsequently validated inside
Windows Sandbox with virtual GPU acceleration
disabled.

This optimization removes the bundled legacy
software OpenGL renderer without modifying Qt
library source code.

Compatibility with every possible Windows graphics
configuration has not been established.

## Windows Executable Metadata

Windows executable metadata is maintained in:

    studio/windows_version_info.txt

The metadata is integrated into the PyInstaller
specification as a Windows version resource.

The current executable exposes:

| Property | Value |
|---|---|
| Product name | POIDE Deck Studio |
| Product version | 0.1.0 |
| File version | 0.1.0 |
| Company name | POIDE |
| File description | POIDE Deck Studio |
| Original filename | POIDE Deck Studio.exe |
| Legal copyright | Copyright (c) 2026 Elluis9550 |

Executable metadata allows Windows to display
consistent application identification through
file properties and other operating system interfaces.

The executable also contains the POIDE Deck
application icon.

## Application Console Behavior

The standalone application is generated using
PyInstaller's windowed execution mode.

No additional console window is required during
normal application startup.

Studio continues to support:

- Graphical application execution.
- Background operation.
- Native system tray interaction.
- Windows startup integration.
- Single instance activation.
- Automatic device connection.
- Automatic device recovery.

The windowed distribution preserves existing
application error handling and runtime coordination.

## Third-Party Licensing Resources

The distribution includes third-party licensing
materials from the repository's licenses directory.

These resources are packaged under:

    _internal/licenses/

The licensing directory includes materials related to:

- Python.
- Qt.
- PySide6 and Shiboken6.
- PySerial.
- PyAutoGUI.
- OpenSSL.
- PyInstaller.
- Inno Setup.
- Applicable upstream components.

Qt upstream attribution files and software bills
of materials are preserved alongside applicable
license texts.

Additional documentation includes:

    THIRD-PARTY-NOTICES.md
    QT-LGPL-COMPLIANCE.md

The POIDE Deck project license remains independent
of third-party component licensing requirements.

## Qt Library Replacement

The one-directory distribution retains Qt libraries
as separate dynamically loaded files.

This layout allows compatible replacement
libraries to be installed within the packaged
application resource directory.

Replacement libraries must maintain compatibility
with the relevant Windows architecture and binary
interfaces.

The distribution does not intentionally impose
additional restrictions on modifying or replacing
LGPL-covered libraries.

Library replacement instructions and source
availability information are maintained in:

    licenses/QT-LGPL-COMPLIANCE.md

Final redistribution compliance must be reviewed
before publishing binary release artifacts.

## Corresponding Source Materials

Corresponding third-party source materials were
collected for Qt and Qt for Python version 6.12.1.

The collected archives include:

- qtbase-everywhere-src-6.12.1.tar.xz
- qtdeclarative-everywhere-src-6.12.1.tar.xz
- qtimageformats-everywhere-src-6.12.1.tar.xz
- qtsvg-everywhere-src-6.12.1.tar.xz
- pyside-setup-everywhere-src-6.12.1.tar.xz

The archives were assembled into:

    POIDE-Deck-Third-Party-Sources.zip

The source support package contains approximately
107.90 MiB of compressed upstream source materials.

The package includes a SHA-256 verification manifest.

These source materials are managed separately from
the standalone executable distribution.

The collected archives must be reviewed for exact
correspondence with distributed libraries and
applicable build modifications before publication.

## Distribution Size

The optimization process substantially reduced the
size of the standalone Windows distribution.

| Metric | Initial distribution | Optimized candidate |
|---|---:|---:|
| Distribution size | 427.54 MiB | 137.47 MiB |
| Distribution files | 2987 | 2161 |
| Size reduction | - | 67.85% |

The experimental distribution without the legacy
software renderer occupied 133.81 MiB before
third-party licensing resources were integrated.

The optimized release candidate includes the
collected licensing resources and Windows
executable metadata.

Measurements correspond to the inspected build
artifacts and may vary after documentation or
dependency updates.

## Installer Size Comparison

The optimized standalone distribution also reduced
the resulting Windows installer size.

| Metric | Initial installer | Optimized candidate |
|---|---:|---:|
| Installer size | 115.32 MiB | 33.55 MiB |
| Compilation time | 80.24 seconds | 22.28 seconds |
| Size reduction | - | 70.91% |

The installer size reduction was achieved without
removing the existing validated Studio functionality.

For additional information, see
[Windows Installer](windows-installer.md).

## Distribution Integrity

Distribution artifacts are inspected using
SHA-256 cryptographic hashes.

Integrity verification covers:

- Standalone application executables.
- Windows installer executables.
- Third-party source packages.
- Copied licensing documentation.
- Required application resources.

License resources were verified against the
repository copies on a byte-for-byte basis.

Cryptographic hashes provide artifact integrity
verification.

They do not establish publisher authenticity in
the absence of trusted digital signatures.

## Digital Signatures

The POIDE Deck Studio executable and its Windows
installer are currently distributed without
project-level Authenticode signatures.

Windows executable metadata and application icons
do not constitute digital signatures.

Some bundled third-party runtime libraries contain
their original publisher signatures.

The validity of third-party signatures does not
sign the complete POIDE Deck distribution or
establish redistribution authorization.

Project-level code signing remains a potential
future distribution improvement.

## Validation

### Runtime Resource Validation

Runtime resource resolution completed 12
successful validation scenarios.

Coverage included:

- Source execution detection.
- Source resource resolution.
- QML resource availability.
- Branding resource availability.
- Simulated packaged execution.
- Packaged resource path resolution.
- Existing QML relative path compatibility.

### Core Packaging Validation

Core packaging integration completed 10
successful validation scenarios.

Coverage included:

- Core version resolution.
- Source action engine initialization.
- Packaged Core imports.
- Packaged action engine initialization.
- Independent action engine instances.
- Execution without a physical Core source directory.

### Packaging Regression

The initial packaging milestone completed:

| Test suite | Passed |
|---|---:|
| Studio | 727 |
| Core | 680 |
| Total | 1407 |

Subsequent installer integration expanded the
regression result to:

| Test suite | Passed |
|---|---:|
| Studio | 794 |
| Core | 680 |
| Total | 1474 |

### Distribution Optimization Validation

The optimized distribution was validated through:

- 11 successful standalone functional checks.
- 2 successful graphics rendering checks.
- 10 successful optimized installer checks in
  Windows Sandbox.

The original installer also completed 15
successful clean environment checks.

Distribution validation included execution without
an existing Python development installation.

Detailed validation evidence is maintained in
[Distribution Validation](distribution-validation.md).

## Limitations

The current distribution has the following
documented limitations:

- Windows x64 is the current packaging target.
- Native Windows ARM64 builds are not provided.
- Project-level digital signatures are not included.
- Compatible USB drivers must already be available
  or installed independently on the target system.
- Hardware compatibility across multiple independent
  physical computers has not been established.
- Windows Sandbox validation does not replace
  physical USB hardware validation.
- Exact dependency reproducibility requires further
  dependency version control.
- Third-party redistribution requirements must be
  verified before public binary publication.

These limitations do not invalidate the completed
functional distribution tests.

## Related Documentation

- [Studio Overview](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Background Operation](studio-background.md)
- [Studio Application Settings](studio-settings.md)
- [Automatic Device Connection and Recovery](device-connection.md)
- [Windows Installer](windows-installer.md)
- [Distribution Validation](distribution-validation.md)
- [Getting Started](getting-started.md)
- [Testing](testing.md)
- [Project Licensing](../LICENSING.md)
- [Third-Party Notices](../licenses/THIRD-PARTY-NOTICES.md)
- [Qt LGPL Compliance](../licenses/QT-LGPL-COMPLIANCE.md)

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
