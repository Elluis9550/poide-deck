# Qt LGPL Compliance

## Scope

POIDE Deck Studio 0.1.0 uses Qt, PySide6 and Shiboken6
version 6.12.1 under their applicable open-source licenses.

POIDE Deck source code remains under the MIT License.

## License notices

The applicable LGPLv3 and GPLv3 license texts are included
in the qt directory.

Upstream copyright notices, component attributions and
software bills of materials are provided alongside them.

## Source code availability

The following source archives have been collected:

- qtbase-everywhere-src-6.12.1.tar.xz
- qtdeclarative-everywhere-src-6.12.1.tar.xz
- qtimageformats-everywhere-src-6.12.1.tar.xz
- qtsvg-everywhere-src-6.12.1.tar.xz
- pyside-setup-everywhere-src-6.12.1.tar.xz

These archives are packaged in:

POIDE-Deck-Third-Party-Sources.zip

The corresponding source package must be made available
without additional charge alongside each applicable
public binary release.

Release repository:

https://github.com/Elluis9550/poide-deck/releases

## Library replacement

POIDE Deck Studio is distributed using PyInstaller's
one-directory layout.

Its Qt libraries are dynamically loaded from the
_internal directory.

Users may modify and replace LGPL-covered libraries.

To install compatible replacement libraries:

1. Exit POIDE Deck Studio completely from the system tray.
2. Create a backup of the installed application directory.
3. Build or obtain the modified Qt libraries and bindings.
4. Ensure compatibility with the Windows x64 architecture
   and the relevant Python, Qt and PySide6 binary interfaces.
5. Replace the corresponding DLLs, Python extension modules
   and QML plugins inside _internal, preserving their paths.
6. Launch POIDE Deck Studio.
7. Restore the backup if incompatible changes prevent startup.

Dependent Qt components may need to be rebuilt together.

## Building POIDE Deck Studio from source

The application source code is available at:

https://github.com/Elluis9550/poide-deck

Install Python and create an isolated virtual environment.

From the repository root, execute:

    python -m venv studio/.venv

On Windows:

    studio/.venv/Scripts/python.exe -m pip install -r studio/requirements-build.txt

To rebuild the standalone application:

    studio/.venv/Scripts/python.exe -m PyInstaller --clean studio/poide-deck-studio.spec

Compatible modified Qt for Python packages may be installed
in the build environment before rebuilding the application.

Qt build documentation:

https://doc.qt.io/qt-6/build-sources.html

Qt for Python build documentation:

https://doc.qt.io/qtforpython-6/building_from_source/index.html

## User rights

Nothing in the POIDE Deck project license or branding
policy restricts rights granted by the applicable LGPL.

Users may modify LGPL-covered components and perform
reverse engineering for debugging such modifications.

## Distribution requirements

Before publishing a binary release, maintainers must verify:

- Correspondence between distributed libraries and sources.
- Availability of required source code and build information.
- Inclusion of applicable copyright and license notices.
- Practical replacement of compatible modified libraries.
- Compliance with applicable third-party redistribution terms.

