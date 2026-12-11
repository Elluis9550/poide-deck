# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path

from PyInstaller.utils.hooks.qt import pyside6_library_info


STUDIO_DIR = Path(SPECPATH).resolve()
PROJECT_ROOT = STUDIO_DIR.parent
CORE_DIR = PROJECT_ROOT / "core"

QML_DIR = STUDIO_DIR / "poide_studio" / "qml"
BRANDING_DIR = PROJECT_ROOT / "assets" / "branding"

APP_NAME = "POIDE Deck Studio"


datas = [
    (
        str(PROJECT_ROOT / "licenses"),
        "licenses",
    ),
    (
        str(QML_DIR),
        "studio/poide_studio/qml",
    ),
    (
        str(BRANDING_DIR / "logo-deck.png"),
        "assets/branding",
    ),
    (
        str(BRANDING_DIR / "logo-poide.png"),
        "assets/branding",
    ),
]


for source_path, destination in datas:
    if not Path(source_path).exists():
        raise FileNotFoundError(source_path)


# Restrict QML collection to modules used by Studio.
# Retain the complete QtQuick subtree, including control styles
# and native dialog implementations.

ALLOWED_QML_MODULES = {
    ("QtQml", "Models"),
    ("QtQml", "WorkerScript"),
    ("QtQuick", "Controls"),
    ("QtQuick", "Dialogs"),
    ("QtQuick", "Layouts"),
    ("QtQuick", "Templates"),
    ("QtQuick", "Window"),
    ("QtQuick", "Effects"),
    ("QtQuick", "Shapes"),
    ("QtQuick", "NativeStyle"),
    ("QtQuick", "VectorImage"),
    ("Qt", "labs", "folderlistmodel"),
    ("Qt", "labs", "platform"),
    ("Qt", "labs", "settings"),
    ("Qt", "labs", "StyleKit"),
}

ALLOWED_QML_ROOTS = {
    "QML",
    "QtQml",
    "QtQuick",
}

EXCLUDED_QML_MODULES = {
    ("QtQuick", "Shapes", "DesignHelpers"),
}

original_qml_collector = pyside6_library_info.collect_qtqml_files


def collect_studio_qml_files():
    binaries, datas = original_qml_collector()

    def allowed(entry):
        destination = Path(entry[1])
        parts = destination.parts

        if "qml" not in parts:
            return False

        index = parts.index("qml")

        relative = parts[index + 1:]

        if not relative:
            return True

        if any(
            relative[:len(module)] == module
            for module in EXCLUDED_QML_MODULES
        ):
            return False

        if len(relative) == 1:
            return relative[0] in ALLOWED_QML_ROOTS

        return any(
            relative[:len(module)] == module
            for module in ALLOWED_QML_MODULES
        )

    filtered_binaries = [
        entry for entry in binaries if allowed(entry)
    ]

    filtered_datas = [
        entry for entry in datas if allowed(entry)
    ]

    print(
        "[POIDE] QML binary entries:",
        len(binaries),
        "->",
        len(filtered_binaries),
    )

    print(
        "[POIDE] QML data entries:",
        len(datas),
        "->",
        len(filtered_datas),
    )

    return filtered_binaries, filtered_datas


pyside6_library_info.collect_qtqml_files = collect_studio_qml_files


# Exclude unused native Qt plugins before dependency resolution.

original_plugin_collector = pyside6_library_info.collect_plugins

EXCLUDED_QT_PLUGINS = {
    "qpdf.dll",
    "qtvirtualkeyboardplugin.dll",
}


def collect_studio_plugins(plugin_type):
    if plugin_type == "qmltooling":
        return []

    return [
        entry
        for entry in original_plugin_collector(plugin_type)
        if Path(entry[0]).name.lower()
        not in EXCLUDED_QT_PLUGINS
    ]


pyside6_library_info.collect_plugins = collect_studio_plugins


a = Analysis(
    [str(STUDIO_DIR / "main.py")],
    pathex=[
        str(STUDIO_DIR),
        str(CORE_DIR),
    ],
    binaries=[],
    datas=datas,
    hiddenimports=[
        "PySide6.QtQml",
        "PySide6.QtQuick",
        "PySide6.QtQuickControls2",
        "PySide6.QtWidgets",
        "PySide6.QtNetwork",
        "serial.tools.list_ports_windows",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # Development dependencies.
        "pytest",
        "tkinter",

        # Optional PyAutoGUI features not used by POIDE Deck.
        "mouseinfo",
        "pyscreeze",
        "pygetwindow",
        "pyrect",
        "pymsgbox",
        "pyperclip",
        "pytweening",
        "PIL",
    ],
    noarchive=False,
    optimize=0,
)


pyside6_library_info.collect_qtqml_files = original_qml_collector
pyside6_library_info.collect_plugins = original_plugin_collector


# Exclude the legacy Mesa/LLVM software OpenGL renderer.
# Direct3D 11 and WARP remain available through Windows.

LEGACY_SOFTWARE_RENDERER = "opengl32sw.dll"

original_binary_count = len(a.binaries)

a.binaries[:] = [
    entry
    for entry in a.binaries
    if Path(entry[0]).name.lower() != LEGACY_SOFTWARE_RENDERER
]

print(
    "[POIDE] Legacy renderer binary entries:",
    original_binary_count,
    "->",
    len(a.binaries),
)


pyz = PYZ(a.pure)


exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    icon=str(BRANDING_DIR / "logo-deck.png"),
    version=str(STUDIO_DIR / "windows_version_info.txt"),
    contents_directory="_internal",
)


coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name=APP_NAME,
)
