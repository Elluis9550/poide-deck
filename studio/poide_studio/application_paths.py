"""Per-user application data paths for POIDE Deck Studio."""

from pathlib import Path

from PySide6.QtCore import QStandardPaths


def application_data_directory() -> Path:
    """Return and initialize the per-user application data directory."""

    location = QStandardPaths.writableLocation(
        QStandardPaths.StandardLocation.AppLocalDataLocation
    )

    if not location:
        raise RuntimeError(
            "Application data directory unavailable."
        )

    directory = Path(location).resolve()

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return directory


def application_settings_path() -> Path:
    """Return the persistent Studio settings file path."""

    return application_data_directory() / "settings.json"
