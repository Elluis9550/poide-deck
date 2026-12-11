
# POIDE Deck — Project Licensing

<div align="center">

  <img src="assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Source_Code-MIT-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Documentation-CC_BY_4.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Third_Party-Separate_Licenses-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Qt-LGPLv3-C27850?style=for-the-badge">

  <p><strong>Open-source licensing, institutional identity and third-party distribution policy</strong></p>

  <p>
    <a href="README.md">Main Project</a> |
    <a href="BRANDING.md">Branding Policy</a> |
    <a href="AI-USAGE.md">AI Usage</a> |
    <a href="licenses/THIRD-PARTY-NOTICES.md">Third-Party Notices</a>
  </p>

</div>

---

POIDE Deck promotes open-source development,
technological experimentation and knowledge sharing.

## Source Code

The source code is licensed under the MIT License.

See [LICENSE](LICENSE) for the full license text.

## Technical Documentation

The technical documentation, including the README
files, is licensed under the Creative Commons
Attribution 4.0 International License (CC BY 4.0),
to the extent that the contributors hold the
necessary rights.

Documentation previously distributed under the MIT
License retains the permissions already granted.

License: https://creativecommons.org/licenses/by/4.0/

## Branding and Visual Assets

The MIT and CC BY 4.0 licenses do not automatically
grant rights to use the POIDE institutional identity,
logos, mascot illustrations or promotional banners.

See [BRANDING.md](BRANDING.md) for further information.

## Artificial Intelligence

This project includes materials created with the
assistance of artificial intelligence.

Licensing permissions apply only to rights that
contributors are legally entitled to grant.

See [AI-USAGE.md](AI-USAGE.md) for further information.

---

## Licensing Scope

POIDE Deck combines original project source code,
technical documentation, institutional visual assets
and third-party software components.

These materials do not necessarily share the same
license or redistribution conditions.

| Material | Applicable licensing reference |
| :--- | :--- |
| Original firmware source code | MIT License |
| Original Core source code | MIT License |
| Original Studio source code | MIT License |
| Original distribution and installer source | MIT License |
| Technical documentation | CC BY 4.0 |
| Institutional branding and visual assets | BRANDING.md |
| Third-party runtime components | Respective upstream licenses |
| Third-party distribution tools | Respective upstream licenses |
| Upstream license and attribution files | Original applicable terms |

This classification applies to materials covered
by the project's established licensing policy.

Third-party materials remain subject to their own
copyright notices and licensing conditions.

Nothing in this document grants rights that the
project contributors do not hold.

---

## Third-Party Components

POIDE Deck uses independently developed software
components to provide desktop automation, serial
communication, graphical interfaces and application
distribution.

These components retain their respective upstream
licenses and copyright notices.

The project's MIT License applies to original POIDE
Deck source code within its defined licensing scope.

It does not relicense independently developed
third-party software.

### Runtime Components

The Windows distribution validation phase recorded
the following principal runtime components:

| Component | Recorded version | Licensing reference |
| :--- | :--- | :--- |
| Python | 3.11.9 | Python Software Foundation license materials |
| Qt | 6.12.1 | Applicable Qt component licenses |
| PySide6 | 6.12.1 | Applicable Qt for Python license terms |
| Shiboken6 | 6.12.1 | Applicable upstream license terms |
| PySerial | 3.5 | BSD-3-Clause |
| PyAutoGUI | 0.9.54 | BSD-3-Clause |
| OpenSSL | 3.0.13 | Apache-2.0 |
| libffi | Bundled Python runtime | Applicable upstream license |
| Microsoft Visual C++ Runtime | 14.x | Applicable Microsoft redistribution terms |

This inventory describes the inspected distribution
and its development environment.

It is not a complete independent licensing
certification for every bundled binary.

The exact contents and applicable conditions of
each release must be reviewed before publication.

### Distribution Tools

| Tool | Recorded version | Licensing reference |
| :--- | :--- | :--- |
| PyInstaller | 6.22.3 | GPL and applicable bootloader exception |
| PyInstaller Hooks Contrib | 2026.11 | Applicable upstream project terms |
| Inno Setup | 6.7.3 | Applicable Inno Setup license terms |

Distribution tools are used to generate application
artifacts and do not automatically determine the
license of original POIDE Deck source code.

The redistribution conditions of any included
tool-generated components remain applicable.

The authoritative component-specific licensing
materials are maintained in:

[Third-Party Notices](licenses/THIRD-PARTY-NOTICES.md).

---

## Licensing Resource Directory

Third-party licensing resources are maintained
separately from original project source code.

    licenses/
    |-- inno-setup/
    |-- openssl/
    |-- pyautogui/
    |-- pyinstaller/
    |-- pyserial/
    |-- python/
    |-- qt/
    |   |-- sbom/
    |   |-- upstream/
    |   |-- GPL-3.0.txt
    |   `-- LGPL-3.0.txt
    |-- THIRD-PARTY-NOTICES.md
    `-- QT-LGPL-COMPLIANCE.md

The directory contains collected licensing and
attribution materials, including:

- Original license texts.
- Copyright notices.
- Author attribution files.
- Upstream component attribution documents.
- Referenced third-party license files.
- Software bills of materials.
- Third-party licensing documentation.
- Qt library replacement instructions.

These resources are preserved independently
of the project's MIT License.

Original upstream copyright notices and
licensing terms must not be replaced with
POIDE institutional attribution.

---

## Windows Application Distribution

POIDE Deck Studio supports standalone Windows
execution and installation through a generated
Windows installer.

The application distribution includes original
POIDE Deck software and independently licensed
runtime components.

The current packaging architecture uses:

- PyInstaller for standalone application generation.
- Inno Setup for Windows installation.
- Dynamically loaded Qt runtime libraries.
- Bundled Python runtime resources.
- Separate third-party licensing resources.

Third-party license materials are included within:

    _internal/licenses/

The Windows installer also presents the project's
MIT License and includes a copy within the
installation directory.

The complete application distribution is therefore
a collection of components governed by their
respective applicable terms.

The presence of the project's MIT License does
not imply that every bundled component is
licensed exclusively under MIT.

---

## Qt and Qt for Python

POIDE Deck Studio uses Qt, PySide6 and Shiboken6.

The distribution phase was designed around
the applicable open-source licensing options,
including LGPL-covered components.

The collected licensing materials include GPLv3
and LGPLv3 license texts, upstream attribution
documents and Qt for Python software bills
of materials.

### Dynamic Library Architecture

The Windows distribution uses a one-directory
packaging layout.

Qt libraries and associated native components
remain separate from the main application
executable.

Compatible library replacement is supported
by this packaging architecture.

The project does not intend to restrict rights
granted under applicable third-party licenses,
including permitted modification and reverse
engineering for debugging modifications to
LGPL-covered libraries.

The applicable license texts remain authoritative.

### Corresponding Source Materials

During distribution validation, source archives
were collected for Qt and Qt for Python 6.12.1:

- qtbase.
- qtdeclarative.
- qtimageformats.
- qtsvg.
- pyside-setup, including Qt for Python and Shiboken.

These archives were assembled into:

    POIDE-Deck-Third-Party-Sources.zip

The package includes a SHA-256 integrity manifest.

The recorded source support package size is
approximately 107.90 MiB.

The source support package is maintained separately
from the compressed Windows installer.

Before applicable binary releases are published,
the maintainers must establish the required
source-to-binary correspondence and make the
necessary source materials available through
the selected compliant distribution mechanism.

Matching version numbers alone do not establish
complete corresponding source compliance.

### Library Replacement and Rebuilding

Detailed information concerning library replacement,
application rebuilding and source availability
is maintained in:

[Qt LGPL Compliance](licenses/QT-LGPL-COMPLIANCE.md).

The existence of this documentation does not
constitute an independent certification that
every applicable LGPL distribution condition
has been fulfilled.

---

## Software Bill of Materials

The project preserves upstream SPDX inventories
provided by the Qt for Python packages.

These materials are located in:

    licenses/qt/sbom/

The collected inventories include:

- pyside6-essentials-6.12.1.spdx.json
- pyside6-addons-6.12.1.spdx.json
- shiboken6-6.12.1.spdx.json

These documents describe upstream package
components and associated licensing information.

The optimized POIDE Deck distribution excludes
several upstream modules and optional resources.

Consequently, upstream software bills of
materials must not be interpreted as an exact
inventory of every file in the optimized
POIDE Deck release artifact.

---

## Distribution Optimization and Licensing

Distribution optimization was performed to reduce
the application size and remove components not
required by the current Studio functionality.

Excluded components include:

- Optional Python automation dependencies.
- Unused Qt module families.
- Unused native Qt plugins.
- QML debugging and profiling resources.
- The legacy Mesa and LLVM software OpenGL renderer.

Removing an unused component from the generated
application does not modify that component's
upstream licensing terms.

The applicable licensing inventory must reflect
the actual contents of each distributed artifact.

Upstream attribution materials may be retained
even when some associated components are excluded
from the optimized distribution.

---

## Microsoft Runtime Components

The Windows distribution includes Microsoft
Visual C++ runtime libraries originating from
the packaged Python and Qt environments.

The inspected runtime files included versions:

    14.38.33126.1
    14.44.35211.0

All ten inspected Microsoft runtime file entries
returned valid Authenticode signature results.

The recorded publishers were associated with
Microsoft Corporation and The Qt Company Oy.

These signatures are retained as recorded
artifact validation evidence.

Digital signature validity does not independently
establish the project's redistribution rights.

Applicable runtime redistribution permissions
must be verified before public binary publication.

---

## Binary Redistribution

Anyone distributing a modified or unmodified
POIDE Deck binary package is responsible for
reviewing the actual contents of that package.

The project maintains the distinction between
permission to use original MIT-licensed source
code and permission to redistribute bundled
third-party binaries.

Distribution preparation should include:

- Preserving applicable original license texts.
- Preserving required copyright notices.
- Preserving required third-party attributions.
- Reviewing applicable component license terms.
- Identifying distributed dependency versions.
- Reviewing corresponding source obligations.
- Preserving required library replacement rights.
- Verifying applicable runtime redistribution terms.
- Respecting the project's separate branding policy.

The specific obligations depend on the applicable
licenses and the actual distribution contents.

---

## Release Licensing Review

The Windows distribution phase completed
collection and integration of substantial
third-party licensing materials.

Completed activities include:

- Third-party runtime inventory.
- Local package license collection.
- Python license collection.
- Upstream Qt attribution collection.
- Qt GPLv3 and LGPLv3 license collection.
- Qt for Python SPDX inventory preservation.
- Upstream source archive collection.
- Source support package generation.
- Third-party notices documentation.
- Qt licensing and replacement documentation.
- Packaged license resource integrity verification.
- Microsoft runtime signature inspection.

The following matters remain part of final
binary publication review:

- Exact corresponding source verification.
- Applicable upstream build and patch information.
- Public availability of required source materials.
- Practical compatibility of replacement libraries.
- Microsoft runtime redistribution authorization.
- Complete final artifact licensing inventory.
- Applicable dependency and distribution tool terms.
- Inclusion of finalized licensing documentation
  in the actual published installer.

Technical acceptance of the Windows distribution
does not constitute legal redistribution approval.

The recorded distribution validation must not be
represented as an independent legal certification.

---

## Relationship Between Project Policies

POIDE Deck maintains separate documents for
different project governance responsibilities.

| Document | Responsibility |
| :--- | :--- |
| [LICENSE](LICENSE) | Original project source code license |
| [LICENSING.md](LICENSING.md) | Project licensing scope and distribution policy |
| [BRANDING.md](BRANDING.md) | Institutional identity and visual asset policy |
| [AI-USAGE.md](AI-USAGE.md) | Transparency concerning AI-assisted development |
| [Third-Party Notices](licenses/THIRD-PARTY-NOTICES.md) | Third-party component inventory and notices |
| [Qt LGPL Compliance](licenses/QT-LGPL-COMPLIANCE.md) | Qt source availability and library replacement documentation |

These documents are intended to complement one
another without overriding applicable third-party
license rights.

No institutional branding provision is intended
to remove permissions already granted under
applicable software licenses.

---

## Additional Documentation

- [POIDE Deck Project](README.md)
- [POIDE Deck - Spanish Documentation](README.es.md)
- [Windows Application Distribution](docs/distribution.md)
- [Windows Installer](docs/windows-installer.md)
- [Distribution Validation](docs/distribution-validation.md)
- [Project Changelog](CHANGELOG.md)
- [Third-Party Notices](licenses/THIRD-PARTY-NOTICES.md)
- [Qt LGPL Compliance](licenses/QT-LGPL-COMPLIANCE.md)

---

<div align="center">

  <img src="assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
