# POIDE Deck — Windows Installer

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_x64-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Inno_Setup-6.7.3-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Installer_Size-33.55_MiB-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Lifecycle_Acceptance-31_Passed-2E7D32?style=for-the-badge">

  <p><strong>Native Windows installation, application deployment and lifecycle management</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="studio.md">Studio Overview</a> |
    <a href="distribution.md">Application Distribution</a> |
    <a href="studio-settings.md">Application Settings</a>
  </p>

</div>

---

## Overview

POIDE Deck Studio provides a native Windows installer
designed to simplify application deployment without
requiring users to configure a Python development
environment.

The installer transforms the standalone Studio distribution
into a conventional Windows application installation,
integrating application registration, shortcuts, executable
metadata, institutional branding and lifecycle management.

The installation process preserves the independence of
personal profiles and persistent application preferences.

The current installer is generated using Inno Setup 6.7.3
and targets Windows x64 systems.

---

## Installer Objectives

The Windows installer was designed around the following
objectives:

- Provide a conventional Windows installation experience.
- Eliminate end-user Python installation requirements.
- Support installation without administrative privileges.
- Preserve personal profiles and application preferences.
- Integrate POIDE Deck Studio into the Windows Start Menu.
- Provide optional desktop shortcut creation.
- Preserve existing Windows startup preferences.
- Support application updates and reinstallation.
- Provide controlled uninstallation.
- Retain institutional branding throughout installation.
- Support installation without Internet connectivity.
- Maintain compatibility with the optimized standalone
  application distribution.

The installer does not introduce modifications to the
POIDE Deck Core action engine or physical device firmware.

---

## Installation Architecture

The Windows installer operates as an independent
distribution layer above POIDE Deck Studio.

    +----------------------------------------+
    |          POIDE Deck Repository         |
    |                                        |
    |   Studio + Core + Assets + Licenses    |
    +-------------------+--------------------+
                        |
                        v
    +----------------------------------------+
    |             PyInstaller                |
    |                                        |
    |      Standalone Application Build      |
    +-------------------+--------------------+
                        |
                        v
    +----------------------------------------+
    |              Inno Setup                |
    |                                        |
    |    Installation and Lifecycle Rules    |
    +-------------------+--------------------+
                        |
                        v
    +----------------------------------------+
    |         POIDE-Deck-Setup.exe           |
    +-------------------+--------------------+
                        |
                        v
    +----------------------------------------+
    |          Windows Installation          |
    |                                        |
    |   Executable, Libraries and Shortcuts  |
    +----------------------------------------+

PyInstaller is responsible for collecting application
dependencies and generating the executable distribution.

Inno Setup is responsible for deploying that distribution
into the target Windows user environment.

Neither component replaces the internal Studio runtime
architecture.

For additional information about standalone application
generation, see [Windows Application Distribution](distribution.md).

---

## Installer Source Structure

The installer configuration and visual resources are
maintained within the repository.

    installer/
    |-- poide-deck.iss
    `-- assets/
        |-- poide-deck.ico
        |-- wizard-image.bmp
        `-- wizard-small-image.bmp

| Resource | Responsibility |
|---|---|
| `poide-deck.iss` | Installer configuration and lifecycle implementation. |
| `poide-deck.ico` | Windows installer icon. |
| `wizard-image.bmp` | Main installation wizard illustration. |
| `wizard-small-image.bmp` | Secondary installation wizard illustration. |

The installer consumes the generated standalone distribution
from:

    dist/POIDE Deck Studio/

The standalone distribution must be generated before
compiling the installer.

Installer build outputs are managed separately from
version-controlled source materials.

---

## Installer Build Environment

The installer was developed using the following environment:

| Component | Version |
|---|---|
| POIDE Deck Studio | 0.1.0 |
| POIDE Deck Core | 0.1.0 |
| Python | 3.11.9 |
| PyInstaller | 6.22.3 |
| PySide6 | 6.12.1 |
| Qt | 6.12.1 |
| Inno Setup | 6.7.3 |
| Target architecture | Windows x64 |

Inno Setup is a distribution build dependency.

It is not required on systems where users install and
execute the generated application.

### Installing Inno Setup

On the Windows build system, Inno Setup can be installed
using Windows Package Manager:

    winget install --id JRSoftware.InnoSetup --exact --version 6.7.3

The installation provides the Inno Setup graphical
development environment and command-line compiler.

### Compiler Discovery

The command-line compiler is named:

    ISCC.exe

Depending on the installation scope, it may be located
within one of the following directories:

    %LOCALAPPDATA%\Programs\Inno Setup 6\
    %ProgramFiles(x86)%\Inno Setup 6\
    %ProgramFiles%\Inno Setup 6\

The compiler location must be resolved before executing
the installer build process.

---

## Application Identity

The installer maintains a permanent application identifier.

    {{5AA2F5A6-207C-42A6-8292-AA5C24226C14}

This identifier is defined through the Inno Setup
AppId configuration property.

The identifier must remain unchanged across compatible
future POIDE Deck Studio installer versions.

Maintaining a stable application identity allows subsequent
installers to recognize the existing application installation
and preserve its installation context.

### Application Metadata

| Property | Value |
|---|---|
| Application name | POIDE Deck Studio |
| Application version | 0.1.0 |
| Publisher | POIDE |
| Executable | POIDE Deck Studio.exe |
| Installer filename | POIDE-Deck-Setup.exe |
| Application identifier | 5AA2F5A6-207C-42A6-8292-AA5C24226C14 |
| Project repository | github.com/Elluis9550/poide-deck |

The installer also exposes project support and update
references through Windows application metadata.

- Project: https://github.com/Elluis9550/poide-deck
- Support: https://github.com/Elluis9550/poide-deck/issues
- Releases: https://github.com/Elluis9550/poide-deck/releases

These references do not implement an automatic application
update mechanism.

---

## Installer Configuration

The main installer specification is maintained in:

    installer/poide-deck.iss

The specification is organized into standard Inno Setup
configuration sections.

| Section | Responsibility |
|---|---|
| `[Setup]` | Application identity, installation scope, metadata and build configuration. |
| `[Languages]` | Supported installer languages. |
| `[Tasks]` | Optional installation operations. |
| `[Files]` | Application files and distribution resources. |
| `[Icons]` | Start Menu and desktop shortcuts. |
| `[Run]` | Optional application launch after installation. |
| `[CustomMessages]` | Localized lifecycle operation feedback. |
| `[Code]` | Custom installation and uninstallation lifecycle logic. |

Installer configuration remains independent of
Studio's Python and QML application architecture.

### Configuration Reference

| Directive | Configured value |
|---|---|
| `PrivilegesRequired` | `lowest` |
| `ArchitecturesAllowed` | `x64compatible and not arm64` |
| `ArchitecturesInstallIn64BitMode` | `x64compatible` |
| `WizardStyle` | `modern` |
| `UsePreviousAppDir` | `yes` |
| `UsePreviousGroup` | `yes` |
| `DisableDirPage` | `no` |
| `DisableProgramGroupPage` | `yes` |
| `DisableWelcomePage` | `no` |
| `CloseApplications` | `yes` |
| `RestartApplications` | `no` |
| `SetupLogging` | `yes` |
| `Uninstallable` | `yes` |
| `CreateUninstallRegKey` | `yes` |
| `Compression` | `lzma2` |
| `SolidCompression` | `yes` |

---

## Installation Scope

POIDE Deck Studio uses a per-user installation model.

The installer is configured with:

    PrivilegesRequired=lowest

Installation does not require administrative privileges
for the default user-specific installation location.

The default application directory is:

    %LOCALAPPDATA%\Programs\POIDE Deck Studio\

The user may select an alternative installation directory
through the installer interface.

Alternative destinations remain subject to the filesystem
permissions of the current Windows user.

### Architecture Support

The current installer targets x64-compatible Windows
systems and explicitly excludes ARM64 installation.

The application is deployed using the configured 64-bit
installation mode.

| Architecture | Current support |
|---|---|
| Windows x64 | Supported |
| Windows x86 | Not supported |
| Windows ARM64 | Not supported |
| Linux | No native installer provided |
| macOS | No native installer provided |

Future platform distributions require separate packaging
and compatibility validation.

---

## Institutional Branding

The installation experience incorporates the POIDE
institutional visual identity.

The installer branding was generated from existing project
assets rather than unrelated graphical resources.

### Application Icon

The installer icon is maintained at:

    installer/assets/poide-deck.ico

The icon represents the POIDE Deck application during
installer execution and Windows file identification.

### Wizard Resources

The installation wizard includes two custom graphical
resources:

| Resource | Dimensions | Format |
|---|---:|---|
| `wizard-image.bmp` | 164 x 314 px | RGB BMP |
| `wizard-small-image.bmp` | 55 x 55 px | RGB BMP |

The primary wizard image incorporates the institutional
POIDE logo.

The secondary wizard image incorporates the POIDE Deck logo.

Both resources use the institutional background color:

    #F5F2EF

Image generation preserves the aspect ratios of the original
branding assets.

The original repository branding resources remain unchanged.

### Installer Appearance

The installation wizard uses Inno Setup's modern
wizard presentation.

The interface provides:

- Customized application icon.
- Institutional wizard artwork.
- Application name and publisher information.
- License presentation.
- Installation destination selection.
- Optional desktop shortcut creation.
- Installation progress feedback.
- Installation completion feedback.

Branding resources remain subject to the project's
institutional branding policy.

See [POIDE Branding](../BRANDING.md) for additional
information.

---

## Language Support

The installer supports two installation languages.

| Language | Configuration |
|---|---|
| English | Inno Setup default language resources. |
| Spanish | Inno Setup Spanish language resources. |

The user may select the installation language when
the setup program starts.

Custom messages associated with Windows startup migration
and uninstallation cleanup are available in both languages.

Installer language selection does not automatically
change the internal Studio interface language.

---

## License Presentation

The installer displays the project's MIT license during
the installation process.

The license is obtained from:

    LICENSE

The license file is also copied into the installed
application directory.

Third-party licensing materials are distributed separately
within the packaged application resources.

    _internal/licenses/

The project's MIT license does not replace or override
the applicable licensing terms of bundled third-party
components.

For additional licensing information, see:

- [Project Licensing](../LICENSING.md)
- [MIT License](../LICENSE)
- [Third-Party Notices](../licenses/THIRD-PARTY-NOTICES.md)
- [Qt LGPL Compliance](../licenses/QT-LGPL-COMPLIANCE.md)

The final inclusion and correspondence of all required
licensing materials must be verified against the
publishable installation artifact.

---

## Installation Workflow

The standard interactive installation workflow consists
of the following stages:

1. Execute POIDE-Deck-Setup.exe.
2. Select the installer language.
3. Review the installation welcome screen.
4. Review and accept the project license.
5. Select the application installation directory.
6. Configure optional installation tasks.
7. Review the installation configuration.
8. Install the standalone application resources.
9. Create application shortcuts.
10. Register the installed application with Windows.
11. Process existing Windows startup registration.
12. Complete installation.
13. Optionally launch POIDE Deck Studio.

The installation process does not require Internet
connectivity when the complete installer executable
is available.

An existing Python or PySide6 installation is not
required.

### Installation Lifecycle

    Installer launched
           |
           v
    Language and license selection
           |
           v
    Destination and task selection
           |
           v
    Application files deployed
           |
           v
    Shortcuts and Windows registration created
           |
           v
    Existing startup registration evaluated
           |
           v
    Installation completed
           |
           v
    Optional Studio launch

---

## Installed Directory Structure

The installed application preserves the standalone
distribution layout generated by PyInstaller.

The default installation follows this general structure:

    %LOCALAPPDATA%\Programs\POIDE Deck Studio\
    |-- POIDE Deck Studio.exe
    |-- LICENSE
    |-- unins000.exe
    |-- unins000.dat
    `-- _internal\
        |-- assets\
        |   `-- branding\
        |-- licenses\
        |-- studio\
        |   `-- poide_studio\
        |       `-- qml\
        |-- PySide6\
        |-- shiboken6\
        |-- Python runtime libraries
        `-- Additional runtime dependencies

The exact generated uninstall filenames may vary depending
on the installation context.

Application resources are resolved relative to the
packaged runtime environment.

The installed application does not depend on the original
source repository, development virtual environment or
installer executable.

---

## Windows Desktop Integration

### Start Menu Registration

The installer creates a dedicated Start Menu application
group named:

    POIDE Deck Studio

The group provides shortcuts for:

- POIDE Deck Studio.
- Uninstall POIDE Deck Studio.

The main application shortcut targets the installed
Studio executable.

Its working directory is set to the application
installation directory.

### Optional Desktop Shortcut

The installer provides an optional desktop shortcut task.

Desktop shortcut creation is disabled by default.

When selected, the installer creates a shortcut in the
current user's desktop directory.

The shortcut launches the installed application and uses
the configured application working directory.

### Installed Applications Registration

The installer registers POIDE Deck Studio within the
Windows installed applications interface.

The application registration includes:

- Application name.
- Application version.
- Publisher information.
- Application icon.
- Uninstallation command.
- Project support references.

This allows users to uninstall Studio through the
standard Windows application management interface.

---

## Post-Installation Application Launch

After successful installation, the installer provides
an optional Studio launch operation.

The installed application is launched directly through:

    {app}\POIDE Deck Studio.exe

The installer does not require a separate Python
interpreter to launch Studio.

The post-installation launch is not performed during
silent installation.

Studio initializes using the existing application
startup architecture, including:

- Single instance protection.
- Persistent application settings.
- Configured startup profile recovery.
- System tray initialization.
- Automatic device connection.
- Automatic reconnection preferences.

The installer does not replace or independently implement
these application services.

---

## Persistent Application Data

Application installation files and personal application
data are maintained separately.

### Installation Directory

    %LOCALAPPDATA%\Programs\POIDE Deck Studio\

This directory contains the executable application,
runtime libraries, packaged resources and uninstaller.

### Application Settings Directory

    %LOCALAPPDATA%\POIDE\POIDE Deck Studio\

This directory contains persistent application preferences,
including:

    settings.json

### Personal Profiles

Personal profiles remain stored in user-selected
filesystem locations.

Studio profile files are not required to reside inside
the application installation directory.

The recommended separation is:

    Windows User Environment
    |
    |-- Application Installation
    |   `-- Executable and runtime resources
    |
    |-- Application Data
    |   `-- Persistent application preferences
    |
    `-- User Documents
        `-- Personal POIDE Deck profiles

Keeping application data outside the installation directory
allows application replacement, reinstallation and
uninstallation without intentionally deleting personal
configuration files.

---

## Windows Startup Integration

POIDE Deck Studio supports automatic execution when
the current Windows user signs in.

Windows startup registration is managed through:

    HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run

The application registration is named:

    POIDE Deck Studio

The registered startup command depends on the current
application execution environment.

### Development Registration

During source execution, Windows startup registration
may reference the development Python interpreter
and Studio entry point.

For example:

    "<repository>\studio\.venv\Scripts\pythonw.exe"
    "<repository>\studio\main.py"

The startup command is represented as a single registry
string with the interpreter and script arguments.

### Standalone Registration

During standalone execution, Windows startup registration
may reference the packaged executable in a portable
distribution directory.

### Installed Registration

After installation, the expected startup command targets
the installed application.

    "%LOCALAPPDATA%\Programs\POIDE Deck Studio\POIDE Deck Studio.exe"

The actual registration contains the expanded absolute
executable path.

The executable path is enclosed in quotation marks to
support installation directories containing spaces.

---

## Startup Registration Migration

Installing POIDE Deck Studio may occur after the user
has already enabled automatic Windows startup from
a development or standalone distribution.

Without migration, Windows could continue launching
the previous application executable.

The installer implements a startup migration procedure
to address this situation.

The procedure is named:

    MigrateStartupRegistration

### Migration Workflow

    Installation completed
           |
           v
    Existing startup entry available?
           |
       +---+---+
       |       |
      No      Yes
       |       |
       v       v
      Skip   Generate installed startup command
               |
               v
          Already correct?
               |
           +---+---+
           |       |
          Yes      No
           |       |
           v       v
          Skip   Validate command length
                   |
                   v
              Update registry entry

The migration procedure executes during:

    ssPostInstall

### Migration Rules

| Existing registry condition | Installer behavior |
|---|---|
| No startup entry | Does not create a startup entry. |
| Entry references source execution | Migrates to the installed executable. |
| Entry references standalone execution | Migrates to the installed executable. |
| Entry already references the installed executable | Preserves the existing entry. |
| New command exceeds the configured length limit | Reports migration failure. |
| Registry write fails | Reports migration failure. |

The presence of the named startup registry entry is
used to determine whether migration is necessary.

Migration does not rewrite the settings JSON file.

It also does not enable startup registration when
the named registry entry is absent.

### Startup Command Validation

The installed startup command is generated using the
resolved application installation directory.

The configured maximum command length is:

    260 characters

If the generated command exceeds this limit, the
migration procedure reports the failure and does not
replace the existing registry command.

This validation reduces the risk of generating an
unsupported startup registration.

### Migration Feedback

Migration failures are recorded through the installer
logging system.

Localized installer messages advise the user to review
Windows startup integration through Studio Settings.

The custom message is available in English and Spanish.

A startup migration failure does not represent a failure
of the underlying application file deployment.

---

## Application Updates and Reinstallation

The installer maintains a stable application identity
and preserves the previous installation directory.

When a compatible installer is executed over an existing
installation, it can recognize the previous installation
context.

The application configuration includes:

    UsePreviousAppDir=yes
    UsePreviousGroup=yes

These settings preserve the previously selected
installation destination and Start Menu group.

Application runtime files are deployed from the
distribution supplied to the installer build.

Existing application preferences and personal profiles
remain outside the normal installation payload.

### Application Lifecycle Coordination

The installer is configured with:

    CloseApplications=yes
    RestartApplications=no

This configuration supports closing applications that
interfere with installation file replacement.

The installer does not automatically restart closed
applications through its restart mechanism.

An optional Studio launch remains available after
successful interactive installation.

Users should exit Studio completely before updating
or replacing its installed executable.

The system tray Exit operation should be used rather
than merely hiding the main application window.

### Version Management

The installer application version is defined through
the MyAppVersion preprocessor constant.

The current default value is:

    0.1.0

The installer accepts a build-time version override.

Future release generation must maintain version consistency
between:

- Studio application version.
- Windows executable version resource.
- Installer application version.
- Release documentation.
- Distribution artifact identification.

The existing installer does not implement an automatic
update downloader, background update service or
version-specific database migration mechanism.

---

## Uninstallation

POIDE Deck Studio includes a native Windows
uninstallation mechanism generated by Inno Setup.

Users may uninstall the application through:

- Windows installed applications.
- The Start Menu uninstall shortcut.
- The generated uninstaller executable.

The uninstaller removes the application files and
Windows integration generated by the installation.

### Uninstallation Responsibilities

The standard uninstallation process removes:

- Installed application executable.
- Installed runtime libraries.
- Installed QML resources.
- Installed branding resources.
- Installed license resources.
- Installer-created Start Menu shortcuts.
- Installer-created desktop shortcuts.
- Installed application registration.
- Applicable Windows startup registration.

Application removal does not intentionally delete
personal profiles or persistent Studio settings.

### Startup Registration Cleanup

The installer implements a specialized startup
registration cleanup procedure named:

    RemoveInstalledStartupRegistration

The procedure executes during:

    usPostUninstall

Cleanup evaluates the existing named Windows startup
registry entry and compares its registered command
with the expected installed executable command.

### Ownership-Aware Startup Cleanup

| Registry condition | Uninstallation behavior |
|---|---|
| No startup entry | No cleanup required. |
| Entry references the current installed executable | Removes the startup entry. |
| Entry references another application location | Preserves the existing entry. |
| Registry deletion fails | Logs and reports the cleanup failure. |

The comparison is case-insensitive.

The cleanup procedure does not blindly delete every
registry entry sharing the POIDE Deck Studio name.

It removes the entry only when the registered command
matches the expected command for the installation
being removed.

### Uninstallation Lifecycle

    Uninstallation requested
           |
           v
    Installed application removed
           |
           v
    Installer-created integrations removed
           |
           v
    Startup registration evaluated
           |
           v
    Registration belongs to this installation?
           |
       +---+---+
       |       |
      Yes      No
       |       |
       v       v
     Remove   Preserve
       |       |
       +---+---+
           |
           v
    Personal application data preserved

### Persistent Data Preservation

Uninstallation preserves the dedicated application
settings directory and personal profile files.

This allows users to reinstall Studio without
recreating their existing profiles.

The retained settings file is not automatically
rewritten during uninstallation.

Consequently, a retained startup preference may
continue to indicate that startup was previously
enabled even after the associated installed
registry command has been removed.

Reinstallation behavior must distinguish between
stored preferences and actual Windows registration.

A complete user data reset is outside the scope
of the standard application uninstallation process.

---

## Development and Installed Instance Compatibility

Source, standalone and installed executions may share
the same user-specific application settings.

Studio provides single instance protection to prevent
multiple supported executions from operating simultaneously
within the same application environment.

If a primary Studio instance is already running,
launching another supported executable forwards an
activation request to the existing instance.

This behavior avoids creating competing runtime and
serial communication sessions.

Previous source or portable distributions are not
automatically deleted by the installer.

The installer migrates an existing named Windows
startup registry entry but does not remove historical
development artifacts.

For additional information, see
[Studio Background Operation](studio-background.md).

---

## USB Driver Requirements

The installer includes the Studio serial communication
software but does not install third-party USB drivers.

The current physical POIDE Deck prototype uses a
Silicon Labs CP210x USB-to-UART bridge.

The device is identified using:

| Property | Value |
|---|---|
| USB vendor ID | 10C4 |
| USB product ID | EA60 |
| Communication baud rate | 115200 |

The target Windows environment must expose the compatible
USB device as an accessible serial communication port.

Studio can operate without a connected physical device.

However, physical device detection and action execution
require a functioning serial communication environment.

If Windows does not expose a compatible COM port,
the appropriate USB driver must be installed independently.

The POIDE Deck installer does not modify USB drivers,
install ESP32 firmware or configure the physical device.

See:

- [Hardware](hardware.md)
- [Firmware](firmware.md)
- [Studio Device Integration](studio-device.md)
- [Automatic Device Connection and Recovery](device-connection.md)

---

## Building the Installer

### Prerequisites

Before building the installer, verify that:

- The standalone distribution has been generated.
- The application executable is available.
- Required application resources are included.
- Third-party license materials are included.
- Windows executable metadata is configured.
- Installer branding assets are available.
- The project license is available.
- Inno Setup is installed.
- The intended application version is configured.

### Step 1 — Generate the Standalone Distribution

From the repository root:

    studio/.venv/Scripts/python.exe -m PyInstaller --clean studio/poide-deck-studio.spec

The generated application is expected at:

    dist/POIDE Deck Studio/

### Step 2 — Resolve the Inno Setup Compiler

Example PowerShell compiler discovery:

    $compiler = @(
        "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
        "$env:ProgramFiles\Inno Setup 6\ISCC.exe"
        "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
    ) | Where-Object {
        Test-Path $_
    } | Select-Object -First 1

    if (-not $compiler) {
        throw "Inno Setup compiler not found."
    }

### Step 3 — Validate the Installer Specification

The installer configuration can be compiled with
output generation disabled.

    & $compiler /O- .\installer\poide-deck.iss

This operation validates installer configuration,
resource references and custom Pascal Script code
without creating the setup executable.

### Step 4 — Compile the Installer

    & $compiler /Qp .\installer\poide-deck.iss

The standard installer output is generated at:

    dist/installer/POIDE-Deck-Setup.exe

### Step 5 — Verify the Generated Artifact

    $setup = Get-Item .\dist\installer\POIDE-Deck-Setup.exe

    $setup.VersionInfo | Format-List

    Get-FileHash $setup.FullName -Algorithm SHA256

    Get-AuthenticodeSignature $setup.FullName

The generated artifact should be inspected before
distribution or release publication.

---

## Distribution Compression

The installer uses LZMA2 compression and solid
archive compression.

    Compression=lzma2
    SolidCompression=yes

The complete standalone application distribution
is packaged into the installer executable.

Compression substantially reduces the size of
the downloadable installation artifact.

The installed application occupies more disk space
than the compressed setup executable.

The installer does not require downloading additional
Python or Qt runtime components during installation.

---

## Installer Optimization

The initial installer was generated from the original
standalone application distribution.

That distribution included native Qt modules and
optional Python dependencies that were not required
by the current Studio functionality.

The standalone distribution was subsequently optimized
before generating a new installer candidate.

The optimization process excluded:

- Unused Qt module families.
- Unnecessary native Qt plugins.
- QML debugging and profiling resources.
- Optional PyAutoGUI dependencies.
- Unused Python image processing dependencies.
- The legacy Mesa and LLVM software OpenGL renderer.

Required Studio functionality, Qt Quick Controls,
native dialogs and application branding were retained.

### Artifact Comparison

| Metric | Original | Optimized candidate | Reduction |
|---|---:|---:|---:|
| Standalone distribution | 427.54 MiB | 137.47 MiB | 67.85% |
| Standalone file count | 2987 | 2161 | 37.66% |
| Installer size | 115.32 MiB | 33.55 MiB | 70.91% |
| Installer compilation time | 80.24 s | 22.28 s | 72.23% |

The measurements correspond to the recorded development
and release-candidate builds.

The optimized installer is approximately 3.44 times
smaller than the original installer.

Compilation time measurements were obtained from the
development environment and are not guaranteed across
different build systems.

---

## Release Candidate Artifacts

The optimized installer candidate was generated in
an isolated build directory to preserve previously
validated distribution artifacts.

    build/
    `-- release-candidate/
        |-- dist/
        |   `-- POIDE Deck Studio/
        |       |-- POIDE Deck Studio.exe
        |       `-- _internal/
        `-- installer/
            `-- POIDE-Deck-Setup.exe

A temporary installer specification was used to select
the optimized standalone distribution and temporary
installer output directory.

The original installer specification was preserved.

The temporary installer specification was removed
after successful compilation.

### Original Installer Artifact

| Property | Value |
|---|---|
| Filename | POIDE-Deck-Setup.exe |
| Version | 0.1.0 |
| Publisher | POIDE |
| Size | 115.32 MiB |
| Size in bytes | 120923596 |
| Compilation time | 80.24 seconds |

SHA-256:

    F5094F8CB460B807A3461C06BF3FD5FD3B7DEAD9D3BE0F396318F540FDF3DCB6

### Optimized Installer Candidate

| Property | Value |
|---|---|
| Filename | POIDE-Deck-Setup.exe |
| Version | 0.1.0 |
| Publisher | POIDE |
| Size | 33.55 MiB |
| Compilation time | 22.28 seconds |

SHA-256:

    5803B6E4089C12436CC60B13307DB9871C1CF8CEAF52B91E75A2F262E75FB9B0

These hashes identify the specific artifacts generated
during the recorded validation process.

Subsequent installer compilation may produce different
hashes.

The Qt LGPL compliance document was integrated into the
standalone release candidate after the optimized installer
was compiled.

Therefore, the recorded optimized installer must not be
assumed to contain the final licensing documentation.

The final publication artifact must be generated from
the complete finalized standalone distribution.

---

## Digital Signatures and Artifact Integrity

The generated POIDE Deck Studio executable and installer
do not currently include project-level Authenticode
signatures.

Windows version metadata, institutional branding and
publisher identification do not constitute digital
signatures.

A SHA-256 checksum can be used to verify that a downloaded
artifact matches its published reference checksum.

Checksum verification alone does not establish publisher
authenticity.

Unsigned application artifacts may produce Windows
reputation-based or publisher verification warnings.

Project-level code signing remains a future distribution
improvement.

---

## Installer Logging

Installer logging is enabled through:

    SetupLogging=yes

The installer records information related to application
deployment and custom lifecycle operations.

Custom logging includes:

- Startup registration discovery.
- Startup migration decisions.
- Existing registration preservation.
- Startup command validation failures.
- Successful startup registration migration.
- Registry modification failures.
- Uninstallation startup cleanup.
- Registration ownership checks.
- Startup cleanup failures.

Installer logging provides diagnostic information
independently of the Studio application runtime logs.

Localized messages provide additional feedback when
startup migration or cleanup cannot be completed.

---

## Validation

Installer validation was performed through automated
regression testing, physical Windows application
operation and isolated Windows Sandbox execution.

### Installer Specification Validation

The installer configuration was successfully compiled
with output generation disabled.

Validation covered:

- Installer syntax.
- Application metadata.
- Resource availability.
- Language configuration.
- Branding resource integration.
- File deployment rules.
- Shortcut configuration.
- Custom Pascal Script compilation.
- Installation lifecycle hooks.
- Uninstallation lifecycle hooks.

Normal installer compilation was subsequently completed
successfully.

### Installation Acceptance

The original installer successfully demonstrated:

- Customized application identification.
- English and Spanish installer language selection.
- Institutional installation wizard presentation.
- MIT license presentation.
- Installation directory selection.
- Optional desktop shortcut creation.
- Successful application deployment.
- Execution from the installed directory.
- Windows installed applications registration.
- Windows Start Menu integration.
- Persistent settings recovery.
- Startup profile recovery.
- Automatic physical device connection.
- Physical action execution.
- Windows startup registration migration.
- System tray operation.

### Application Lifecycle Acceptance

Installation and lifecycle acceptance testing
completed 31 successful manual checks.

The validation covered application installation,
operation, reinstallation and uninstallation
behavior within the tested Windows environment.

Persistent application settings and personal
profiles remained recoverable after application
removal.

### Permanent Automated Regression Coverage

Permanent installer tests are maintained in:

    studio/tests/test_installer_configuration.py
    studio/tests/test_installer_lifecycle.py

The installer configuration tests validate the
expected structure and configuration of the
Windows installer.

The installer lifecycle tests cover the expected
startup migration and cleanup behavior.

Automated installer tests complement rather than
replace execution of the actual installer.

### Full Regression Results

The installer integration milestone completed the
following automated regression results:

| Test suite | Passed |
|---|---:|
| Studio | 794 |
| Core | 680 |
| Total | 1474 |

Additional validation confirmed:

- No broken Python requirements.
- Successful Python source compilation.
- Successful Git whitespace validation.
- No modifications to Core source code.
- No modifications to device firmware source code.

### Clean Windows Environment Validation

The original installer was validated inside
Windows Sandbox.

The validation completed:

    15 / 15 checks passed

The isolated environment did not require a separate
Python or PySide6 installation.

Validation covered:

- Offline installer execution.
- Successful installation.
- Standalone application initialization.
- Complete graphical interface loading.
- Institutional branding availability.
- Empty initial profile.
- Correct default preferences.
- Disabled automatic Windows startup by default.
- Operation without connected physical hardware.
- Profile creation and persistence.
- System tray behavior.
- Complete application termination.
- Successful uninstallation.
- Preservation of personal application data.

### Optimized Installer Validation

The optimized installer was subsequently validated
inside Windows Sandbox.

The validation completed:

    10 / 10 checks passed

The optimized distribution was tested in an isolated
environment with Internet connectivity and virtual
GPU acceleration disabled.

This established functional compatibility with the
tested clean Windows software environment.

It did not establish physical USB device compatibility
inside Windows Sandbox.

For complete distribution validation evidence, see
[Distribution Validation](distribution-validation.md).

---

## Operational Limitations

The current Windows installer has the following
documented limitations:

| Limitation | Description |
|---|---|
| Platform | Current installer targets Windows x64. |
| ARM64 | Native Windows ARM64 installation is not supported. |
| Code signing | Project executable and installer are unsigned. |
| USB drivers | Compatible USB drivers are installed independently. |
| Firmware deployment | ESP32 firmware flashing is not included. |
| Automatic updates | No integrated automatic update service is provided. |
| User data removal | Standard uninstallation preserves personal application data. |
| Physical compatibility | Testing on a second independent physical Windows computer has not been performed. |
| Clean environment testing | Windows Sandbox does not replace physical USB hardware acceptance. |
| Release packaging | Final installer generation must include the finalized licensing resources. |

Third-party redistribution permissions, applicable
license requirements and corresponding source availability
must be reviewed before public binary publication.

Successful installer execution does not independently
establish licensing compliance or publisher authenticity.

---

## Maintenance Guidelines

Future installer development should preserve the following
architectural constraints:

- Maintain the permanent application identifier.
- Preserve per-user installation compatibility.
- Keep application files separate from personal data.
- Preserve existing startup registration preferences.
- Avoid enabling automatic Windows startup implicitly.
- Remove startup registration only when appropriate.
- Preserve existing personal profiles during application
  updates and removal.
- Maintain consistent executable and installer metadata.
- Preserve institutional branding resources.
- Include applicable third-party licensing materials.
- Maintain complete release artifact integrity information.
- Review packaging exclusions when introducing new
  application dependencies.
- Validate new distribution artifacts in isolated Windows
  environments.
- Retain physical device validation for actual hardware
  integration.

Installer maintenance must remain coordinated with the
Studio distribution architecture without unnecessarily
modifying Core or firmware functionality.

---

## Related Documentation

### Application Architecture

- [Studio Overview](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Runtime](studio-runtime.md)
- [Studio Background Operation](studio-background.md)
- [Studio Application Settings](studio-settings.md)

### Distribution and Validation

- [Windows Application Distribution](distribution.md)
- [Distribution Validation](distribution-validation.md)
- [Getting Started](getting-started.md)
- [Testing](testing.md)
- [Troubleshooting](troubleshooting.md)

### Hardware Integration

- [Hardware](hardware.md)
- [Firmware](firmware.md)
- [Studio Device Integration](studio-device.md)
- [Automatic Device Connection and Recovery](device-connection.md)

### Project Policies

- [Project Licensing](../LICENSING.md)
- [POIDE Branding](../BRANDING.md)
- [Artificial Intelligence Usage](../AI-USAGE.md)
- [Third-Party Notices](../licenses/THIRD-PARTY-NOTICES.md)
- [Qt LGPL Compliance](../licenses/QT-LGPL-COMPLIANCE.md)

### Implementation Resources

- [Installer Specification](../installer/poide-deck.iss)
- [PyInstaller Specification](../studio/poide-deck-studio.spec)
- [Windows Version Resource](../studio/windows_version_info.txt)
- [Studio Build Requirements](../studio/requirements-build.txt)
- [Installer Configuration Tests](../studio/tests/test_installer_configuration.py)
- [Installer Lifecycle Tests](../studio/tests/test_installer_lifecycle.py)

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>