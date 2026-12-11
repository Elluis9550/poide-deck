# POIDE Deck — Distribution Validation

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows_x64-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Validation-Windows_Sandbox-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Functional_Checks-38_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Regression_Tests-1474_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/Installer_Reduction-70.91%25-2E7D32?style=for-the-badge">

  <p><strong>Distribution acceptance, isolated environment testing, dependency auditing and release artifact verification</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="distribution.md">Application Distribution</a> |
    <a href="windows-installer.md">Windows Installer</a> |
    <a href="testing.md">Testing Reference</a>
  </p>

</div>

---

## Overview

Distribution validation represents the transition from
a functional development application to an independently
deployable Windows software distribution.

A successful source execution environment does not
necessarily guarantee that a packaged application will
operate correctly on systems without development tools,
existing dependencies or previously configured application
resources.

The POIDE Deck distribution validation process evaluates
the application beyond its original development environment.

The validation process includes:

- Clean Windows environment installation.
- Offline application deployment.
- Standalone execution.
- Runtime dependency inspection.
- Distribution size optimization.
- Graphics rendering compatibility.
- Windows executable metadata verification.
- Cryptographic artifact integrity verification.
- Third-party licensing inventory.
- Upstream source material collection.
- Installation and uninstallation behavior.
- Personal application data preservation.

The current document records the technical evidence
obtained during Phase 05.05 — Distribution Validation.

Functional acceptance, artifact integrity and third-party
redistribution compliance are treated as separate
validation categories.

---

## Validation Objectives

Distribution validation was designed to establish whether
POIDE Deck Studio could operate as an independently
distributed Windows application.

The principal objectives were:

1. Verify installation without a development environment.
2. Verify installation without Internet connectivity.
3. Confirm that the packaged Python runtime is sufficient.
4. Confirm that the packaged Qt libraries are sufficient.
5. Preserve existing Studio functionality.
6. Identify unnecessary distribution dependencies.
7. Reduce installation and distribution size.
8. Preserve compatible graphics rendering paths.
9. Verify application executable metadata.
10. Inspect bundled third-party components.
11. Preserve applicable license and attribution materials.
12. Collect upstream source materials.
13. Verify generated artifact integrity.
14. Document unresolved distribution limitations.

No changes to POIDE Deck Core or the physical device
firmware were required during distribution optimization.

---

## Validation Strategy

Distribution validation follows a layered approach.

    +-------------------------------------------+
    |         Automated Regression Testing      |
    |                                           |
    |        Studio and Core functionality      |
    +---------------------+---------------------+
                          |
                          v
    +-------------------------------------------+
    |       Standalone Distribution Testing     |
    |                                           |
    |      Runtime and resource independence    |
    +---------------------+---------------------+
                          |
                          v
    +-------------------------------------------+
    |          Clean Windows Installation       |
    |                                           |
    |       Windows Sandbox and offline use     |
    +---------------------+---------------------+
                          |
                          v
    +-------------------------------------------+
    |          Dependency and Size Audit        |
    |                                           |
    |       Python, Qt and native libraries     |
    +---------------------+---------------------+
                          |
                          v
    +-------------------------------------------+
    |          Optimized Distribution           |
    |                                           |
    |     Functional and graphics validation    |
    +---------------------+---------------------+
                          |
                          v
    +-------------------------------------------+
    |       Artifact and Licensing Inspection   |
    |                                           |
    |      Metadata, hashes and source records  |
    +---------------------+---------------------+
                          |
                          v
    +-------------------------------------------+
    |           Release Candidate Review        |
    +-------------------------------------------+

Each validation layer addresses a different category
of distribution failure.

Passing one validation layer does not automatically
establish the correctness of every subsequent layer.

---

## Validation Environment

### Development Environment

The distribution was generated and initially validated
on a physical Windows development system.

| Component | Configuration |
|---|---|
| Operating system | Windows Pro, build 26200 |
| Architecture | x64 |
| Processor | AMD Ryzen 5 8645HS |
| Python | 3.11.9 |
| Qt | 6.12.1 |
| PySide6 | 6.12.1 |
| Shiboken6 | 6.12.1 |
| PyInstaller | 6.22.3 |
| PyInstaller Hooks Contrib | 2026.11 |
| Inno Setup | 6.7.3 |

Windows system information reported the legacy
Windows 10 Pro product name while reporting operating
system build 26200.

The recorded build number is retained to identify
the actual validation environment.

### Physical Device Environment

Physical device integration was validated using
the existing POIDE Deck prototype.

| Component | Configuration |
|---|---|
| Microcontroller | ESP32 |
| Firmware | v0.4 |
| USB bridge | Silicon Labs CP210x |
| USB vendor ID | 10C4 |
| USB product ID | EA60 |
| USB serial number | 0001 |
| Communication rate | 115200 baud |
| Observed communication port | COM5 |
| Driver version | 6.7.6.2130 |
| Driver provider | Silicon Laboratories Inc. |
| Driver signature | Valid |

The physical device environment was used to validate
serial communication, firmware readiness and configured
action execution.

The device was not connected to the isolated Windows
Sandbox environment.

### Isolated Validation Environment

A second independent physical Windows computer
was not available during this phase.

Windows Sandbox was therefore used to provide a
temporary Windows environment isolated from the
existing development installation.

The isolated environment was used to evaluate:

- Installation independence.
- Runtime dependency completeness.
- Default application settings.
- Offline installation.
- Application execution without physical hardware.
- Profile persistence.
- System tray operation.
- Uninstallation behavior.

Windows Sandbox validation complements physical
hardware testing but does not replace additional
physical computer compatibility testing.

---

## Windows Sandbox Preparation

Hardware virtualization support was verified before
enabling the isolated validation environment.

The development system reported:

| Capability | Result |
|---|---|
| Firmware virtualization | Enabled |
| Second Level Address Translation | Supported |
| Windows Sandbox optional feature | Available |
| Hypervisor after configuration | Present |

The Windows optional feature used for validation was:

    Containers-DisposableClientVM

The feature state was verified using PowerShell.

    Get-WindowsOptionalFeature `
        -Online `
        -FeatureName Containers-DisposableClientVM

Hypervisor availability was verified using:

    Get-CimInstance Win32_ComputerSystem |
        Select-Object HypervisorPresent

After enabling the required Windows feature and
restarting the development system, Windows Sandbox
was successfully available.

---

## Automated Regression Baseline

Before distribution optimization, the complete
Studio and Core automated test suites were executed.

### Studio Regression

    794 passed in 50.29s

### Core Regression

    680 passed in 1.97s

### Consolidated Results

| Test suite | Passed | Failed |
|---|---:|---:|
| POIDE Deck Studio | 794 | 0 |
| POIDE Deck Core | 680 | 0 |
| Total | 1474 | 0 |

Additional verification included:

- Python dependency consistency.
- Python source compilation.
- Test source compilation.
- Git whitespace validation.
- Core source preservation.
- Firmware source preservation.

The Python dependency verification returned:

    No broken requirements found.

These results establish the recorded application
regression baseline before the final distribution
optimization and licensing resource integration.

They are historical regression results rather than
a new test execution against every subsequent
release artifact.

---

## Initial Distribution Inspection

The original standalone distribution and Windows
installer were inspected before optimization.

### Initial Standalone Distribution

| Property | Value |
|---|---|
| Distribution directory | dist/POIDE Deck Studio |
| Application executable | POIDE Deck Studio.exe |
| Executable size | 3.87 MiB |
| total distribution files | 2987 |
| Total distribution size | 427.54 MiB |
| Authenticode signature | NotSigned |
| Windows executable product metadata | Not configured |

Application executable SHA-256:

    E3B5A02B7D057B4A84B87B3A6F925A571D1F51D8C1A10A71B178D8BCA7B1D929

The standalone application executable represents only
the application entry point and bundled Python archive.

The complete standalone distribution also contains
the required runtime libraries and application resources.

### Initial Windows Installer

| Property | Value |
|---|---|
| Filename | POIDE-Deck-Setup.exe |
| Product name | POIDE Deck Studio |
| Product version | 0.1.0 |
| Publisher | POIDE |
| Installer size | 115.32 MiB |
| Installer size in bytes | 120923596 |
| Build duration | 80.24 seconds |
| Authenticode signature | NotSigned |

Installer SHA-256:

    F5094F8CB460B807A3461C06BF3FD5FD3B7DEAD9D3BE0F396318F540FDF3DCB6

The original installer checksum was verified against
the checksum recorded during installer generation.

The artifact integrity check completed successfully.

---

## Initial Clean Environment Acceptance

The original Windows installer was executed inside
Windows Sandbox without relying on the existing
development environment.

Internet connectivity was disabled during validation.

### Acceptance Matrix

| ID | Validation scenario | Result |
|---|---|---|
| DV-01 | Installer starts without Internet connectivity. | PASS |
| DV-02 | Installation completes without errors. | PASS |
| DV-03 | Separate Python or PySide6 installation is not required. | PASS |
| DV-04 | Studio starts from the installed application directory. | PASS |
| DV-05 | The complete graphical interface loads. | PASS |
| DV-06 | Both institutional logos are displayed correctly. | PASS |
| DV-07 | The initial application profile is empty. | PASS |
| DV-08 | Default application preferences are correct. | PASS |
| DV-09 | Automatic Windows startup is disabled by default. | PASS |
| DV-10 | Studio operates without a connected physical device. | PASS |
| DV-11 | Profile creation and persistence operate correctly. | PASS |
| DV-12 | System tray hiding and restoration operate correctly. | PASS |
| DV-13 | Complete application termination operates correctly. | PASS |
| DV-14 | The uninstaller removes the installed application. | PASS |
| DV-15 | Personal preferences and profile files are preserved. | PASS |

Result:

    15 / 15 PASSED

The original installer established functional deployment
independence within the tested clean Windows environment.

The validation did not require:

- Python installation.
- PySide6 installation.
- PyInstaller installation.
- Inno Setup installation.
- The original project repository.
- The original development virtual environment.
- Internet connectivity.
- Previously configured Studio application preferences.

---

## Initial Dependency Audit

The original standalone distribution contained a large
collection of Python modules, Qt libraries and native
plugins.

The initial distribution audit identified several
opportunities for reducing distribution size.

### Initial Runtime Structure

    POIDE Deck Studio/
    |-- POIDE Deck Studio.exe
    `-- _internal/
        |-- assets/
        |-- PIL/
        |-- PySide6/
        |-- shiboken6/
        |-- studio/
        |-- base_library.zip
        |-- python3.dll
        |-- python311.dll
        |-- libcrypto-3.dll
        |-- libffi-8.dll
        |-- libssl-3.dll
        |-- Microsoft runtime libraries
        `-- Python extension modules

The distribution also contained numerous Qt modules
unrelated to the current Studio interface requirements.

### Initial Qt Module Families

The original distribution included libraries associated
with:

- Qt 3D.
- Qt Charts.
- Qt Data Visualization.
- Qt Graphs.
- Qt Multimedia.
- Qt PDF.
- Qt Location.
- Qt Positioning.
- Qt Quick 3D.
- Qt Quick Physics.
- Qt Quick XR.
- Qt Remote Objects.
- Qt Sensors.
- Qt SQL.
- Qt State Machine.
- Qt Text to Speech.
- Qt Virtual Keyboard.
- Qt WebChannel.
- Qt WebEngine.
- Qt WebSockets.
- Qt WebView.

Several of these modules were collected as a consequence
of the default QML dependency collection behavior rather
than explicit Studio functionality requirements.

---

## Production Dependency Analysis

Production Python and QML source imports were inspected
to identify the Qt functionality directly referenced
by the application.

### Qt Python Modules

Studio directly uses the following Qt module families:

| Module | Application responsibility |
|---|---|
| QtCore | Signals, slots, timers, threads and standard paths. |
| QtGui | Application icons and graphical resources. |
| QtNetwork | Local single instance communication. |
| QtQml | QML application engine. |
| QtQuick | Graphical interface and image providers. |
| QtQuickControls2 | Interface style configuration. |
| QtWidgets | Application initialization, native menus and system tray. |

### QML Imports

Production QML components use:

    import QtQuick
    import QtQuick.Controls
    import QtQuick.Dialogs
    import QtQuick.Dialogs as NativeDialogs
    import QtQuick.Layouts
    import QtQuick.Window

Additional QML modules may be required indirectly
through control styles, native dialogs and Qt's
internal dependency relationships.

Direct source imports alone are therefore insufficient
to determine the complete distribution dependency graph.

### Python Action Dependencies

POIDE Deck Core directly uses PyAutoGUI for keyboard
automation.

The implemented keyboard action functionality uses:

    pyautogui.KEYBOARD_KEYS
    pyautogui.press()
    pyautogui.hotkey()

No production source imports directly required the
optional screenshot, pointer inspection, clipboard
or image processing packages collected through
PyAutoGUI's dependency tree.

---

## Optional Python Dependency Validation

Before excluding optional Python dependencies from
the packaged distribution, compatibility experiments
were performed.

The experiments simulated the absence of selected
Python modules without uninstalling them from the
development virtual environment.

### Optional Dependencies Evaluated

| Dependency | Validation result |
|---|---|
| mouseinfo | Compatible with exclusion. |
| pyscreeze | Compatible with exclusion. |
| pygetwindow | Compatible with exclusion. |
| pyrect | Compatible with exclusion. |
| pymsgbox | Compatible with exclusion. |
| pyperclip | Compatible with exclusion. |
| pytweening | Compatible with exclusion. |
| PIL | Compatible with exclusion. |

### Keyboard Compatibility

Validation confirmed the continued availability of
the keyboard key registry and keyboard operation
functions.

Mocked Windows keyboard execution verified:

- Individual key press handling.
- Key-down operations.
- Key-up operations.
- Hotkey key-down sequencing.
- Hotkey key-up sequencing.
- Preservation of keyboard key definitions.

No physical keyboard events were generated during
the mocked compatibility tests.

These results established that the optional
dependencies were not required for the currently
implemented keyboard action functionality.

The exclusions were subsequently integrated into:

    studio/poide-deck-studio.spec

The exclusions are specific to the current
application functionality and must be reviewed
when future action types introduce additional
automation requirements.

---

## Distribution Optimization Strategy

Distribution optimization was implemented
incrementally.

Previously validated build artifacts were preserved
throughout the experimental process.

The principal stages were:

1. Optional Python dependency exclusion.
2. Initial QML collection restriction.
3. Exact QML module allowlist integration.
4. Unused native Qt plugin exclusion.
5. Legacy software renderer exclusion.
6. Third-party licensing integration.
7. Windows executable metadata integration.
8. Optimized installer compilation.

This approach allowed each optimization stage to
be evaluated without immediately replacing the
previously validated distribution.

### Experimental Build Locations

    build/
    |-- optimized-dist/
    |-- minimal-dist/
    |-- d3d-dist/
    |-- license-sources/
    |-- release-support/
    `-- release-candidate/

The experimental build directories were used for
distribution analysis and isolated validation.

They are not intended to replace the standard
distribution output structure.

---

## QML Collection Optimization

Inspection of PyInstaller's Qt QML integration
identified the default collection behavior as a
major contributor to distribution size.

The default collector searches the installed Qt
QML directory for module definitions and collects
associated native binaries and resources.

This broad collection strategy includes modules
that the current Studio interface does not require.

### QML Module Allowlist

A dedicated QML collection allowlist was integrated
into the PyInstaller specification.

The allowlist preserves:

| Module family | Retention purpose |
|---|---|
| QML | Base QML functionality. |
| QtQml | QML execution environment. |
| QtQml.Models | QML model support. |
| QtQml.WorkerScript | Worker script integration. |
| QtQuick | Core graphical interface. |
| QtQuick.Controls | Controls and supported styles. |
| QtQuick.Dialogs | Native and graphical file dialogs. |
| QtQuick.Layouts | Interface layout management. |
| QtQuick.Templates | Control implementation support. |
| QtQuick.Window | Window integration. |
| QtQuick.Effects | Graphical effects. |
| QtQuick.Shapes | Vector shape rendering. |
| QtQuick.NativeStyle | Native interface styling. |
| QtQuick.VectorImage | Vector image integration. |
| Qt.labs.folderlistmodel | Filesystem model dependencies. |
| Qt.labs.platform | Platform integration dependencies. |
| Qt.labs.settings | Supporting settings functionality. |
| Qt.labs.StyleKit | Control style dependencies. |

The QtQuick Shapes DesignHelpers submodule was
explicitly excluded.

### Preserved Control Styles

The optimization retains the necessary Qt Quick
Controls style infrastructure.

The retained distribution includes resources
associated with:

- Basic.
- FluentWinUI3.
- Fusion.
- Imagine.
- Material.
- Native.
- Universal.
- Windows.

Preserving the supporting style structure reduces
the risk of breaking indirect dependencies within
the current graphical interface.

---

## Native Qt Plugin Optimization

The native Qt plugin collection was also restricted.

The following plugins were explicitly excluded:

    qpdf.dll
    qtvirtualkeyboardplugin.dll

The QML tooling plugin category was excluded
from the distribution.

The optimization removed native components associated
with unused QML modules before completing
dependency resolution.

The original PyInstaller collectors were restored
after successful analysis.

### Excluded Native Component Families

The final release candidate was inspected for
unnecessary native libraries.

The exclusion verification covered:

    Qt6WebEngineCore.dll
    Qt6Quick3D.dll
    Qt6Pdf.dll
    Qt6VirtualKeyboard.dll
    Qt6Multimedia.dll
    qtvirtualkeyboardplugin.dll
    qpdf.dll

None of these explicitly forbidden native components
were present in the inspected optimized release
candidate.

---

## Minimal Distribution Acceptance

After applying the Python dependency exclusions,
QML module allowlist and native plugin filters,
a minimal standalone distribution was generated.

The distribution was executed independently
to verify that the optimization had not removed
required runtime functionality.

Functional validation covered the existing
application operation, including its graphical
interface, profile workflows, settings, application
lifecycle and physical device integration.

The recorded result was:

    11 / 11 PASSED

The minimal distribution established that the
reduced dependency graph remained functionally
compatible with the tested Studio operations.

The previously validated original distribution
remained unchanged.

---

## Legacy Software Renderer Inspection

The minimal distribution still contained a legacy
software OpenGL renderer.

The library was located at:

    _internal/PySide6/opengl32sw.dll

The binary was inspected to identify its embedded
software components.

### Renderer Inventory

| Property | Result |
|---|---|
| Filename | opengl32sw.dll |
| Size in bytes | 20639544 |
| Approximate size | 19.68 MiB |
| Mesa version identified | 11.2.2 |
| LLVM version identified | 3.6.2 |
| Software renderer | llvmpipe |
| Graphics architecture | Gallium |

SHA-256:

    F1BC949F81F758F4C22357CF157E30409CAF104D3C6B7293C15BD27C79434B9B

The renderer versions were identified using
embedded binary strings.

The inspection established the presence of the
identified components within the library but
did not independently reconstruct its complete
build provenance.

The library was identified as a significant
distribution size contributor.

---

## Graphics Rendering Validation

An isolated experimental distribution was generated
to evaluate whether Studio could operate without
the legacy software OpenGL renderer.

The experimental distribution was located at:

    build/d3d-dist/POIDE Deck Studio/

The original minimal distribution was copied before
removing the renderer from the experimental copy.

### Experimental Distribution

| Property | Value |
|---|---:|
| Distribution files | 1867 |
| Distribution size | 133.81 MiB |

The original distribution remained unchanged.

### Direct3D 11 Validation

The first rendering validation explicitly selected
the Direct3D 11 backend using:

    $env:QSG_RHI_BACKEND = "d3d11"

The experimental application was launched and
its graphical interface was evaluated.

Result:

    PASS

### Windows WARP Validation

A second rendering validation requested the Windows
software rendering path using:

    $env:QSG_RHI_BACKEND = "d3d11"
    $env:QSG_RHI_PREFER_SOFTWARE_RENDERER = "1"

The application was successfully executed using
the tested software rendering configuration.

Result:

    PASS

### Graphics Acceptance Summary

| Scenario | Result |
|---|---|
| Direct3D 11 rendering configuration. | PASS |
| Direct3D 11 software rendering configuration. | PASS |

Total:

    2 / 2 PASSED

The temporary graphics environment variables were
removed after validation.

These results established functional rendering in
the tested configurations without the bundled
legacy software OpenGL renderer.

They do not establish compatibility with every
possible Windows graphics adapter or driver.

### Permanent Renderer Exclusion

After successful experimental validation, the
PyInstaller specification was updated to exclude:

    opengl32sw.dll

The exclusion is performed against the collected
binary entries before generating the final
standalone distribution.

The original Qt source code and production
application functionality remain unchanged.

---

## Third-Party Component Inventory

Distribution optimization was followed by an
inventory of the retained third-party components.

The inventory distinguishes runtime dependencies
from distribution generation tools.

### Runtime Components

| Component | Recorded version |
|---|---|
| Python | 3.11.9 |
| Qt | 6.12.1 |
| PySide6 | 6.12.1 |
| Shiboken6 | 6.12.1 |
| PySerial | 3.5 |
| PyAutoGUI | 0.9.54 |
| OpenSSL | 3.0.13 |
| libffi | Bundled Python runtime version |
| Microsoft Visual C++ Runtime | 14.38 and 14.44 |

### Distribution Tools

| Component | Recorded version |
|---|---|
| PyInstaller | 6.22.3 |
| PyInstaller Hooks Contrib | 2026.11 |
| Inno Setup | 6.7.3 |

The inventory describes the inspected development
environment and generated distribution.

The presence of a component in the development
environment does not necessarily indicate that
the component is present in the packaged
application.

Upstream software bills of materials may also
include components excluded by distribution
optimization.

---

## Qt Runtime Version Correspondence

The installed Qt for Python package versions
were inspected using Python package metadata.

| Package | Expected version | Observed version | Result |
|---|---|---|---|
| PySide6 | 6.12.1 | 6.12.1 | PASS |
| PySide6-Essentials | 6.12.1 | 6.12.1 | PASS |
| PySide6-Addons | 6.12.1 | 6.12.1 | PASS |
| Shiboken6 | 6.12.1 | 6.12.1 | PASS |
| Qt runtime | 6.12.1 | 6.12.1 | PASS |

The Qt runtime version was independently
inspected through:

    PySide6.QtCore.qVersion()

The observed versions matched the version
of the collected Qt and Qt for Python source
archives.

Version correspondence is an important inventory
verification step but does not independently
establish exact source-to-binary correspondence.

Build patches, configuration and applicable
compilation information require separate review.

---

## Final Qt Library Inventory

The optimized release candidate contained the
following 44 Qt runtime libraries.

### Foundation and Core Libraries

    Qt6Core.dll
    Qt6Gui.dll
    Qt6Network.dll
    Qt6OpenGL.dll
    Qt6Widgets.dll
    Qt6Svg.dll

### QML Runtime Libraries

    Qt6Qml.dll
    Qt6QmlMeta.dll
    Qt6QmlModels.dll
    Qt6QmlWorkerScript.dll

### Qt Quick Libraries

    Qt6Quick.dll
    Qt6QuickEffects.dll
    Qt6QuickLayouts.dll
    Qt6QuickNativeStyle.dll
    Qt6QuickShapes.dll
    Qt6QuickTemplates2.dll
    Qt6QuickVectorImage.dll
    Qt6QuickVectorImageGenerator.dll
    Qt6QuickVectorImageHelpers.dll

### Qt Quick Controls Libraries

    Qt6QuickControls2.dll
    Qt6QuickControls2Basic.dll
    Qt6QuickControls2BasicStyleImpl.dll
    Qt6QuickControls2FluentWinUI3.dll
    Qt6QuickControls2FluentWinUI3StyleImpl.dll
    Qt6QuickControls2Fusion.dll
    Qt6QuickControls2FusionStyleImpl.dll
    Qt6QuickControls2Imagine.dll
    Qt6QuickControls2ImagineStyleImpl.dll
    Qt6QuickControls2Impl.dll
    Qt6QuickControls2Material.dll
    Qt6QuickControls2MaterialStyleImpl.dll
    Qt6QuickControls2Native.dll
    Qt6QuickControls2Universal.dll
    Qt6QuickControls2UniversalStyleImpl.dll
    Qt6QuickControls2Windows.dll
    Qt6QuickControls2WindowsStyleImpl.dll

### Qt Quick Dialog Libraries

    Qt6QuickDialogs2.dll
    Qt6QuickDialogs2QuickImpl.dll
    Qt6QuickDialogs2Utils.dll

### Supporting Qt Labs Libraries

    Qt6LabsFolderListModel.dll
    Qt6LabsPlatform.dll
    Qt6LabsSettings.dll
    Qt6LabsStyleKit.dll
    Qt6LabsStyleKitImpl.dll

This inventory records the observed native Qt
library set within the inspected release candidate.

It does not include every supporting QML plugin,
Python extension module or non-Qt runtime library.

---

## Microsoft Visual C++ Runtime Inspection

The distribution contains Microsoft Visual C++
runtime libraries originating from the packaged
Python and Qt environments.

A dedicated inventory was performed to inspect
their paths, versions and Authenticode signatures.

### Runtime File Inventory

| Distribution path | Version | Signature |
|---|---|---|
| VCRUNTIME140.dll | 14.38.33126.1 | Valid |
| VCRUNTIME140_1.dll | 14.38.33126.1 | Valid |
| PySide6/MSVCP140.dll | 14.44.35211.0 | Valid |
| PySide6/MSVCP140_1.dll | 14.44.35211.0 | Valid |
| PySide6/MSVCP140_2.dll | 14.44.35211.0 | Valid |
| PySide6/VCRUNTIME140.dll | 14.44.35211.0 | Valid |
| PySide6/VCRUNTIME140_1.dll | 14.44.35211.0 | Valid |
| shiboken6/MSVCP140.dll | 14.44.35211.0 | Valid |
| shiboken6/VCRUNTIME140.dll | 14.44.35211.0 | Valid |
| shiboken6/VCRUNTIME140_1.dll | 14.44.35211.0 | Valid |

The observed signatures identified publishers
associated with Microsoft Corporation and
The Qt Company Oy.

Signature verification completed successfully
for all ten inspected runtime files.

### Redistribution Considerations

The presence of valid upstream digital
signatures establishes the recorded signature
verification status of the inspected files.

It does not independently establish POIDE's
authorization to redistribute those files.

The development environment did not contain
a detected Visual Studio Installer installation.

Applicable Microsoft runtime redistribution
permissions therefore remain a separate
publication review requirement.

---

## Third-Party Licensing Audit

The initial distribution did not contain a
dedicated collection of third-party license files.

Licensing materials were subsequently collected
from installed package metadata, the Python
installation and upstream project source archives.

The licensing audit included:

- Original license texts.
- Copyright notices.
- Author attribution files.
- Qt upstream attribution documents.
- Referenced third-party license files.
- Upstream software bills of materials.
- Component version records.
- Upstream source archive records.

The audit preserves the distinction between
POIDE Deck's MIT-licensed source code and the
licenses applicable to distributed third-party
components.

---

## License Material Collection

Collected licensing materials are maintained
within:

    licenses/

The collection includes resources related to:

    licenses/
    |-- inno-setup/
    |-- openssl/
    |-- pyautogui/
    |-- pyinstaller/
    |-- pyserial/
    |-- python/
    |-- qt/
    |   |-- sbom/
    |   `-- upstream/
    |-- THIRD-PARTY-NOTICES.md
    `-- QT-LGPL-COMPLIANCE.md

The directory structure preserves original
licensing resources separately from POIDE's
project-level license.

### Local Licensing Materials

The locally collected materials included:

- Python installation license.
- PyAutoGUI license.
- PyAutoGUI author attribution.
- PyInstaller copying information.
- Inno Setup license.
- Qt for Python SPDX inventories.

PySerial and OpenSSL licensing resources were
obtained through their corresponding upstream
source materials.

### License Resource Inventory

Before the final documentation additions,
the collected licensing directory contained:

| Metric | Recorded value |
|---|---:|
| License and attribution files | 293 |
| Directory size | 3.65 MiB |

The third-party notices and Qt LGPL
documentation were subsequently added.

---

## Qt Software Bill of Materials

Qt for Python provides upstream software bill
of materials resources through its installed
package metadata.

The following SPDX JSON documents were
collected:

    pyside6-essentials-6.12.1.spdx.json
    pyside6-addons-6.12.1.spdx.json
    shiboken6-6.12.1.spdx.json

These documents are preserved under:

    licenses/qt/sbom/

The upstream inventories provide component
identification and licensing information.

They must not be interpreted as an exact
manifest of the optimized POIDE Deck
distribution.

Some components described by these inventories
are not present in the optimized application.

---

## Qt Upstream Attribution Collection

Qt and Qt for Python source archives were
downloaded to collect applicable upstream
license and attribution documents.

The collection process inspected archive
members for:

- LICENSE files.
- COPYING files.
- COPYRIGHT files.
- NOTICE files.
- AUTHORS files.
- LICENSES directories.
- qt_attribution.json documents.
- Files referenced by attribution documents.

Archive paths were validated before individual
files were copied into the licensing directory.

Referenced attribution resources were
resolved using their original relative paths.

### Attribution Parser Compatibility

The initial collection process encountered
a JSON decoding error associated with a raw
control character in an upstream attribution
document.

The parser was adjusted to accept the
upstream document format using:

    json.load(..., strict=False)

The original attribution files were preserved
without rewriting their contents.

### Collection Results

The resumed collection process recorded:

| Source archive | Newly collected files |
|---|---:|
| pyside-setup | 21 |
| qtbase | 189 |
| qtdeclarative | 36 |
| qtimageformats | 13 |
| qtsvg | 9 |
| Total | 268 |

Unresolved attribution references:

    0

The recorded total represents files newly
copied during the resumed collection process.

It does not include files already preserved
before the initial parser interruption.

---

## Corresponding Source Archive Collection

Upstream source materials were collected for
the identified Qt and Qt for Python versions.

The archive collection is maintained locally
under:

    build/license-sources/

The collected archives include:

| Archive | Size in bytes |
|---|---:|
| pyside-setup-everywhere-src-6.12.1.tar.xz | 18260624 |
| qtbase-everywhere-src-6.12.1.tar.xz | 51507200 |
| qtdeclarative-everywhere-src-6.12.1.tar.xz | 39178196 |
| qtimageformats-everywhere-src-6.12.1.tar.xz | 1847108 |
| qtsvg-everywhere-src-6.12.1.tar.xz | 2342960 |

These archives correspond by version to the
Qt and Qt for Python runtime packages used
during distribution generation.

### Source Archive Integrity

Each downloaded archive was inspected using
SHA-256 cryptographic hashes.

#### Qt for Python and Shiboken

    pyside-setup-everywhere-src-6.12.1.tar.xz

    0AA1CC6FCCAD1A3D326C01A793597D2C7CC9C81A9DA2C2DD37E5D0BAB04F2300

#### Qt Base

    qtbase-everywhere-src-6.12.1.tar.xz

    CD837BB9FD631E20439A04EAA0C2F252F19AD92FDF5ADF10229D0FBC2FAB2D53

#### Qt Declarative

    qtdeclarative-everywhere-src-6.12.1.tar.xz

    91853E52D7BA958BFD85EA46B5EFCF4A3B28B02E7BCD0E7C97A7B797ED6D1ECC

#### Qt Image Formats

    qtimageformats-everywhere-src-6.12.1.tar.xz

    20A40732228CF0734C5B2335D4A816C1CAB97DCDCC6D13073C0B1065E1C6C608

#### Qt SVG

    qtsvg-everywhere-src-6.12.1.tar.xz

    6A7157A9A0556A129AE6582C7FBE57A0D6C0B83083CFCBD38D5D4A93B30C46E1

These checksums record the downloaded archive
contents.

They are not a substitute for independent
verification against trusted upstream release
records.

---

## Third-Party Source Support Package

The collected Qt and Qt for Python source
archives were assembled into a dedicated
release support package.

    POIDE-Deck-Third-Party-Sources.zip

The package was generated under:

    build/release-support/

The source package contains:

    POIDE-Deck-Third-Party-Sources.zip
    |-- pyside-setup-everywhere-src-6.12.1.tar.xz
    |-- qtbase-everywhere-src-6.12.1.tar.xz
    |-- qtdeclarative-everywhere-src-6.12.1.tar.xz
    |-- qtimageformats-everywhere-src-6.12.1.tar.xz
    |-- qtsvg-everywhere-src-6.12.1.tar.xz
    `-- SHA256SUMS.txt

### Source Package Metadata

| Property | Value |
|---|---|
| Format | ZIP |
| Stored source archives | 5 |
| Integrity manifest | SHA256SUMS.txt |
| Total archive entries | 6 |
| Package size | 107.90 MiB |
| ZIP integrity test | PASS |

The existing compressed source archives were
stored without additional compression.

Source package SHA-256:

    A925F16DF9FAE5DE78CE00902CE7E9299EC1834C84821D5E80FB39253D4BDD23

The package is maintained independently from
the Windows installer.

Separating the source support package avoids
including upstream source archives in every
application installation.

### Source Package Publication Status

At the conclusion of the recorded validation:

- Upstream source archives had been collected.
- Archive SHA-256 values had been recorded.
- The source support package had been generated.
- ZIP archive integrity had been verified.
- Runtime package versions had been inspected.

Exact source-to-binary correspondence, including
applicable build modifications and required
build information, remains subject to review.

Public distribution of the source support
package is also a separate publication step.

---

## Third-Party Notices

A dedicated third-party notices document was
created at:

    licenses/THIRD-PARTY-NOTICES.md

The document records:

- POIDE Deck project licensing.
- Identified runtime components.
- Runtime component versions.
- Distribution generation tools.
- Applicable third-party license categories.
- Upstream copyright and attribution resources.
- Qt software bill of materials locations.
- Library modification and replacement information.
- Excluded legacy renderer components.
- Upstream project references.

The notices document distinguishes the
optimized distribution from the broader
upstream component inventories.

---

## Qt LGPL Documentation

A dedicated Qt licensing and library
replacement document was created at:

    licenses/QT-LGPL-COMPLIANCE.md

The document records:

- Licensing scope.
- Included license texts.
- Upstream attribution materials.
- Corresponding source archive collection.
- Source support package availability requirements.
- Dynamic library replacement procedures.
- Application source rebuild instructions.
- Applicable user modification rights.
- Distribution review requirements.

The one-directory packaging model retains
Qt libraries and plugins as separate files.

The documentation explains how compatible
replacement libraries may be installed
without replacing the entire application
source code.

Practical testing with independently modified
Qt libraries was not performed during the
recorded validation.

The documentation records the intended
replacement architecture without representing
a completed legal compliance certification.

---

## Licensing Resource Integration

The PyInstaller specification was updated
to include the repository licensing directory.

The resources are packaged under:

    _internal/licenses/

The release candidate inspection verified
that the collected license files were copied
into the generated distribution without
changing their contents.

Byte-for-byte comparison was performed
between repository and packaged copies.

The standalone release candidate was later
updated to include the newly created
Qt LGPL documentation.

The copied document's SHA-256 checksum
was compared with the repository version.

The documentation integrity verification
completed successfully.

The application executable did not need
to be rebuilt for this documentation-only
addition.

The previously compiled optimized installer
predates this final documentation integration
and must be regenerated before publication.

---

## Windows Executable Metadata Validation

Inspection of the original standalone executable
identified missing Windows product metadata.

A dedicated Windows version resource was
therefore introduced.

    studio/windows_version_info.txt

The resource was integrated into the
PyInstaller specification.

### Expected Metadata

| Property | Expected value |
|---|---|
| ProductName | POIDE Deck Studio |
| ProductVersion | 0.1.0 |
| FileVersion | 0.1.0 |
| CompanyName | POIDE |
| FileDescription | POIDE Deck Studio |
| LegalCopyright | Copyright (c) 2026 Elluis9550 |
| OriginalFilename | POIDE Deck Studio.exe |

### Validation

The generated version resource was validated
using PyInstaller's Windows version information
utilities.

The final standalone executable was subsequently
inspected through Windows file version metadata.

Every recorded property matched its expected
configured value.

Result:

    PASS

The Windows executable metadata is independent
of Authenticode digital signature status.

---

## Release Candidate Generation

The final optimized standalone release candidate
was generated in an isolated build directory.

    build/release-candidate/dist/POIDE Deck Studio/

The distribution integrates:

- Existing Studio functionality.
- Bundled Core runtime.
- Required Python dependencies.
- Optimized Qt module collection.
- Reduced native plugin collection.
- Institutional branding.
- Third-party licensing materials.
- Windows executable metadata.
- Existing QML interface resources.

The release candidate does not include the
legacy Mesa and LLVM software OpenGL renderer.

### Required Resource Validation

The release candidate was inspected for
required application and licensing resources.

Verified resources included:

| Resource | Result |
|---|---|
| Studio application executable | PASS |
| Internal runtime directory | PASS |
| Main.qml | PASS |
| POIDE Deck logo | PASS |
| Institutional POIDE logo | PASS |
| Third-party notices | PASS |
| Qt GPLv3 license | PASS |
| Qt LGPLv3 license | PASS |
| Python license | PASS |
| PySerial license | PASS |
| PyAutoGUI license | PASS |
| OpenSSL license | PASS |

Additional licensing files were verified
through recursive byte-for-byte comparison.

### Forbidden Resource Validation

The release candidate was also inspected
for explicitly excluded components.

| Component | Expected state | Result |
|---|---|---|
| opengl32sw.dll | Absent | PASS |
| Qt6WebEngineCore.dll | Absent | PASS |
| Qt6Quick3D.dll | Absent | PASS |
| Qt6Pdf.dll | Absent | PASS |
| Qt6VirtualKeyboard.dll | Absent | PASS |
| Qt6Multimedia.dll | Absent | PASS |
| qtvirtualkeyboardplugin.dll | Absent | PASS |
| qpdf.dll | Absent | PASS |

No explicitly forbidden native components
were detected.

---

## Standalone Release Candidate Measurements

The inspected optimized standalone candidate
produced the following results.

| Metric | Initial distribution | Optimized candidate |
|---|---:|---:|
| Distribution files | 2987 | 2161 |
| Distribution size | 427.54 MiB | 137.47 MiB |
| File count reduction | - | 826 files |
| Size reduction | - | 290.07 MiB |
| Percentage size reduction | - | 67.85% |

The recorded distribution size includes
the licensing resources present at the
time of inspection.

The final Qt LGPL documentation was
integrated after these measurements.

### Distribution Size Visualization

    Initial     427.54 MiB |████████████████████|
    Optimized   137.47 MiB |██████              |

The optimized distribution retains
approximately 32.15% of the original
distribution size.

The reduction was achieved through
dependency analysis and packaging
configuration rather than removing
existing production application features.

### Release Candidate Executable

Filename:

    POIDE Deck Studio.exe

SHA-256:

    CA6E23F9AD4410A9A7D45090AB298923D3F54B887A79DB397D686B678A9DA75D

The checksum identifies the executable
generated during the recorded release
candidate build.

---

## Optimized Installer Generation

The optimized standalone distribution
was subsequently packaged using
Inno Setup.

A temporary installer specification
was generated to select the isolated
release candidate distribution.

The original installer specification
was preserved.

The candidate installer was generated at:

    build/release-candidate/installer/POIDE-Deck-Setup.exe

The temporary installer specification
was removed after compilation.

### Installer Measurements

| Metric | Original installer | Optimized candidate |
|---|---:|---:|
| Installer size | 115.32 MiB | 33.55 MiB |
| Compilation time | 80.24 seconds | 22.28 seconds |
| Installer size reduction | - | 81.77 MiB |
| Percentage size reduction | - | 70.91% |
| Compilation time reduction | - | 57.96 seconds |

### Installer Size Visualization

    Initial     115.32 MiB |████████████████████|
    Optimized    33.55 MiB |██████              |

The optimized installer retains
approximately 29.09% of the original
installer size.

The measured compilation duration
was reduced by approximately 72.23%.

Build duration measurements describe
the recorded development environment
and are not guaranteed on other systems.

### Optimized Installer Metadata

| Property | Value |
|---|---|
| Product name | POIDE Deck Studio |
| Product version | 0.1.0 |
| Company name | POIDE |
| Filename | POIDE-Deck-Setup.exe |

Optimized installer SHA-256:

    5803B6E4089C12436CC60B13307DB9871C1CF8CEAF52B91E75A2F262E75FB9B0

This checksum corresponds to the optimized
installer generated before the final Qt
LGPL documentation addition.

---

## Optimized Windows Sandbox Acceptance

The optimized installer was executed
inside a clean Windows Sandbox environment.

The validation environment was configured
with:

- Internet connectivity disabled.
- Virtual GPU acceleration disabled.
- No existing POIDE Deck installation.
- No development virtual environment.
- No connected physical POIDE Deck device.

This environment was selected to evaluate
the independence of the optimized runtime
and identify graphical initialization
failures caused by distribution exclusions.

### Validation Scope

The optimized installation validation
evaluated the existing deployment and
application workflows, including:

- Installer execution.
- Application installation.
- Runtime initialization.
- Graphical interface availability.
- Branding resource availability.
- Operation without an external Python installation.
- Application settings.
- Profile operations.
- Background operation.
- Application removal.

The recorded acceptance result was:

    10 / 10 PASSED

The isolated environment validation
established that the optimized distribution
remained functional without the bundled
legacy software OpenGL renderer.

The successful execution also demonstrated
that the application did not require an
Internet connection to obtain missing
runtime dependencies.

The recorded validation does not establish
physical USB hardware compatibility within
Windows Sandbox.

---

## Cryptographic Artifact Manifest

The following SHA-256 values identify the
historical distribution artifacts inspected
during Phase 05.05.

### Initial Standalone Executable

    E3B5A02B7D057B4A84B87B3A6F925A571D1F51D8C1A10A71B178D8BCA7B1D929

### Initial Windows Installer

    F5094F8CB460B807A3461C06BF3FD5FD3B7DEAD9D3BE0F396318F540FDF3DCB6

### Optimized Standalone Executable

    CA6E23F9AD4410A9A7D45090AB298923D3F54B887A79DB397D686B678A9DA75D

### Optimized Windows Installer

    5803B6E4089C12436CC60B13307DB9871C1CF8CEAF52B91E75A2F262E75FB9B0

### Third-Party Source Support Package

    A925F16DF9FAE5DE78CE00902CE7E9299EC1834C84821D5E80FB39253D4BDD23

These values are retained as historical
validation evidence.

The final public release artifacts must
receive a new checksum manifest if they
are regenerated or otherwise modified.

---

## Artifact Verification Procedure

Windows PowerShell provides the tools
used during distribution artifact inspection.

### SHA-256 Verification

    Get-FileHash `
        ".\dist\installer\POIDE-Deck-Setup.exe" `
        -Algorithm SHA256

The calculated checksum should be compared
with the expected checksum for the exact
artifact being inspected.

### Windows Metadata Verification

    (Get-Item ".\dist\installer\POIDE-Deck-Setup.exe").VersionInfo |
        Format-List

### Authenticode Signature Inspection

    Get-AuthenticodeSignature `
        ".\dist\installer\POIDE-Deck-Setup.exe" |
        Format-List

### Distribution File Inventory

    Get-ChildItem ".\dist\POIDE Deck Studio" `
        -Recurse -File |
        Measure-Object -Property Length -Sum

### Native Qt Library Inventory

    Get-ChildItem ".\dist\POIDE Deck Studio\_internal\PySide6" `
        -Recurse -Filter "Qt6*.dll" -File |
        Select-Object -ExpandProperty Name |
        Sort-Object -Unique

These operations support repeatable artifact
inspection without modifying the generated
distribution.

---

## Digital Signature Status

The original POIDE Deck Studio executable
and Windows installer were inspected using
Windows Authenticode verification.

The inspected project artifacts returned:

    NotSigned

No project-level code signing capability
was introduced during this phase.

Several bundled third-party native runtime
libraries retain valid upstream signatures.

The existence of those upstream signatures
does not establish a project-level signature
for the complete POIDE Deck distribution.

Artifact integrity, publisher authenticity
and redistribution authorization remain
separate considerations.

---

## Consolidated Functional Acceptance

Phase 05.05 distribution validation completed
four principal manual functional acceptance
groups.

| Validation group | Passed | Failed |
|---|---:|---:|
| Original installer clean environment acceptance | 15 | 0 |
| Minimal standalone distribution acceptance | 11 | 0 |
| Graphics rendering compatibility | 2 | 0 |
| Optimized Windows Sandbox acceptance | 10 | 0 |
| Total | 38 | 0 |

Final functional acceptance result:

    38 / 38 PASSED

The 38 manual functional checks are recorded
separately from the previously completed
1474 automated regression tests.

Binary inspection, license collection,
metadata verification and artifact integrity
checks are additional validation activities
and are not included in the manual functional
acceptance total.

---

## Optimization Results

The distribution optimization process
achieved substantial reductions in
distribution size and installer size.

| Metric | Before | After | Reduction |
|---|---:|---:|---:|
| Standalone distribution | 427.54 MiB | 137.47 MiB | 67.85% |
| Distribution file count | 2987 | 2161 | 37.65% |
| Windows installer | 115.32 MiB | 33.55 MiB | 70.91% |
| Installer compilation | 80.24 s | 22.28 s | 72.23% |

The optimized distribution is approximately
3.11 times smaller than the original
standalone distribution.

The optimized installer is approximately
3.44 times smaller than the original
installer.

### Preserved Functionality

Distribution optimization preserved the
tested functionality associated with:

- Studio initialization.
- QML interface rendering.
- Institutional branding.
- Native file dialogs.
- Profile creation and persistence.
- Persistent application settings.
- Automatic device connection.
- Automatic device recovery.
- Single instance protection.
- Windows startup integration.
- System tray operation.
- Application shutdown.
- Windows installation.
- Application uninstallation.
- Personal application data preservation.

The optimization did not introduce
modifications to POIDE Deck Core or
the physical device firmware.

---

## Technical Acceptance Status

The recorded technical validation
established the following results.

| Validation category | Status |
|---|---|
| Automated regression baseline | Passed |
| Original standalone execution | Passed |
| Original installer generation | Passed |
| Original offline installation | Passed |
| Optional Python dependency analysis | Passed |
| Minimal distribution functionality | Passed |
| QML collection optimization | Passed |
| Native plugin optimization | Passed |
| Direct3D 11 validation | Passed |
| Windows software rendering validation | Passed |
| Legacy renderer exclusion | Passed |
| Required resource inspection | Passed |
| Forbidden resource inspection | Passed |
| Windows executable metadata | Passed |
| License resource integrity | Passed |
| Upstream attribution collection | Passed |
| Source archive collection | Completed |
| Source package archive integrity | Passed |
| Runtime version correspondence | Passed |
| Microsoft runtime signature inspection | Passed |
| Optimized installer generation | Passed |
| Optimized clean environment acceptance | Passed |

The recorded results establish successful
technical acceptance within the defined
validation environments.

They do not independently authorize
public binary redistribution.

---

## Release Publication Considerations

Technical distribution acceptance does
not eliminate the need for final
release publication review.

The following considerations remain
separate from functional application
acceptance.

### Final Artifact Generation

- Include the finalized licensing documentation.
- Regenerate the Windows installer using the
  finalized optimized distribution.
- Verify the final installer contents.
- Generate SHA-256 checksums for the actual
  publication artifacts.

### Third-Party Redistribution

- Verify exact correspondence between distributed
  Qt libraries and available source materials.
- Review applicable upstream patches and build
  information.
- Ensure appropriate corresponding source
  availability.
- Review Microsoft runtime redistribution
  permissions.
- Review all applicable third-party component
  attribution requirements.

### Runtime Security Review

Distribution acceptance does not represent
a complete dependency security audit.

The recorded Python, Qt, OpenSSL and other
runtime component versions must be reviewed
against applicable upstream security advisories
before public publication.

No independent vulnerability certification
was produced during this phase.

### Publisher Authenticity

The application and installer are not currently
signed by an authenticated POIDE code signing
certificate.

Future code signing improvements may address
publisher identification and Windows reputation
mechanisms.

### Additional Hardware Testing

Physical device integration was validated on
the available development computer.

Installation and application independence were
validated inside Windows Sandbox.

Testing on an additional independent physical
Windows computer remains outside the recorded
validation scope.

---

## Validation Boundaries

The following distinctions must remain explicit
when interpreting the recorded results.

| Validation evidence | Established scope |
|---|---|
| Automated regression tests | Existing tested application behavior. |
| Physical prototype testing | Operation with the tested ESP32 hardware. |
| Windows Sandbox | Isolated Windows software compatibility. |
| Offline installation | Runtime deployment without Internet access. |
| Graphics experiments | Functional execution with the tested rendering configurations. |
| SHA-256 checksums | Recorded artifact integrity. |
| Authenticode inspection | Recorded signature verification status. |
| License collection | Availability of collected licensing documents. |
| Runtime version correspondence | Matching recorded version identifiers. |
| Upstream source package | Availability of collected upstream archives. |

None of these individual verification
categories establishes unrestricted
hardware compatibility, complete
security assurance or final legal
redistribution authorization.

---

## Build Artifact Management

Generated build artifacts are managed
separately from the project source
repository.

The relevant generated directories include:

    build/
    dist/

The standard distribution output
contains the standalone application
and Windows installer.

Experimental validation and release
support materials were maintained
within the build directory.

Large generated binaries and upstream
source archives are not intended to be
committed into normal source history.

Version-controlled materials include:

- Packaging specifications.
- Installer configuration.
- Windows version metadata.
- Installer branding resources.
- Third-party notices.
- Collected license and attribution documents.
- Software bill of materials documents.
- Relevant automated regression tests.
- Technical distribution documentation.

Git ignore verification confirmed that
the generated application executable,
installer executable and build directory
were excluded from normal source tracking.

---

## Final Validation Summary

Phase 05.05 established a substantially
smaller and independently deployable
Windows distribution of POIDE Deck Studio.

The recorded results include:

- 1474 successful automated regression tests.
- 38 successful distribution functional checks.
- Successful offline installation.
- Successful clean Windows Sandbox execution.
- Successful Direct3D 11 rendering configurations.
- Removal of unnecessary runtime components.
- Removal of the legacy Mesa and LLVM renderer.
- 67.85% standalone distribution size reduction.
- 70.91% Windows installer size reduction.
- Successful Windows executable metadata integration.
- Third-party licensing resource collection.
- Qt upstream attribution collection.
- Upstream software bill of materials preservation.
- Third-party source support package generation.
- Cryptographic artifact integrity verification.

The optimized distribution represents
the technical release candidate produced
during the Windows distribution phase.

Functional distribution validation
was completed successfully within the
documented test scope.

Final publication remains a separate
release management activity.

---

## Related Documentation

### Application Architecture

- [Studio Overview](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Runtime](studio-runtime.md)
- [Studio Application Settings](studio-settings.md)
- [Studio Background Operation](studio-background.md)
- [Automatic Device Connection and Recovery](device-connection.md)

### Distribution

- [Windows Application Distribution](distribution.md)
- [Windows Installer](windows-installer.md)
- [Getting Started](getting-started.md)
- [Testing Reference](testing.md)
- [Troubleshooting](troubleshooting.md)

### Licensing and Project Policies

- [Project Licensing](../LICENSING.md)
- [Project License](../LICENSE)
- [POIDE Branding](../BRANDING.md)
- [Third-Party Notices](../licenses/THIRD-PARTY-NOTICES.md)
- [Qt LGPL Compliance](../licenses/QT-LGPL-COMPLIANCE.md)

### Implementation Resources

- [PyInstaller Specification](../studio/poide-deck-studio.spec)
- [Installer Specification](../installer/poide-deck.iss)
- [Windows Version Resource](../studio/windows_version_info.txt)
- [Build Requirements](../studio/requirements-build.txt)
- [Runtime Resource Resolution](../studio/poide_studio/runtime_paths.py)
- [Packaging Integration Tests](../studio/tests/test_packaging_integration.py)
- [Runtime Path Tests](../studio/tests/test_runtime_paths.py)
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