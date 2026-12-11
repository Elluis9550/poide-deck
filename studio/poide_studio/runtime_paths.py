"""Resource paths for source and packaged Studio execution."""

import sys

from pathlib import Path


def is_packaged() -> bool:
    """Return whether Studio is running as a frozen application."""

    return bool(getattr(sys, "frozen", False))


def resource_root() -> Path:
    """Return the root directory containing application resources."""

    if is_packaged():
        bundle_root = getattr(sys, "_MEIPASS", None)

        if not bundle_root:
            raise RuntimeError(
                "Packaged application resource directory unavailable."
            )

        return Path(bundle_root).resolve()

    return Path(__file__).resolve().parents[2]


def studio_directory() -> Path:
    """Return the Studio resource directory."""

    return resource_root() / "studio"


def qml_directory() -> Path:
    """Return the directory containing Studio QML components."""

    return studio_directory() / "poide_studio" / "qml"


def main_qml_path() -> Path:
    """Return the main Studio QML entry point."""

    return qml_directory() / "Main.qml"


def branding_directory() -> Path:
    """Return the application branding directory."""

    return resource_root() / "assets" / "branding"


def application_icon_path() -> Path:
    """Return the POIDE Deck application icon."""

    return branding_directory() / "logo-deck.png"
