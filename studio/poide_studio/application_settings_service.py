"""Persistent storage for POIDE Deck Studio application settings."""

import json
import os
import tempfile

from dataclasses import asdict
from pathlib import Path

from .application_paths import application_settings_path
from .application_settings import ApplicationSettings


class SettingsError(Exception):
    """Base application settings storage error."""


class SettingsLoadError(SettingsError):
    """Raised when application settings cannot be loaded."""


class SettingsSaveError(SettingsError):
    """Raised when application settings cannot be saved."""


def reject_duplicate_keys(pairs):
    """Reject ambiguous JSON objects containing duplicate keys."""

    result = {}

    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate settings key: {key}")

        result[key] = value

    return result


class ApplicationSettingsService:
    """Load and save validated application preferences."""

    def __init__(self, path: Path | None = None) -> None:
        self._path = (
            Path(path).resolve()
            if path is not None
            else application_settings_path()
        )

    @property
    def path(self) -> Path:
        """Return the settings file path."""

        return self._path

    def load(self) -> ApplicationSettings:
        """Load settings or return defaults for a missing file."""

        try:
            content = self._path.read_text(
                encoding="utf-8-sig"
            )

        except FileNotFoundError:
            return ApplicationSettings()

        except (OSError, UnicodeError) as error:
            raise SettingsLoadError(
                f"Unable to read application settings: {error}"
            ) from error

        try:
            document = json.loads(
                content,
                object_pairs_hook=reject_duplicate_keys,
            )

            if not isinstance(document, dict):
                raise ValueError(
                    "Application settings must be a JSON object."
                )

            if "schema_version" not in document:
                raise ValueError(
                    "Application settings schema version is missing."
                )

            return ApplicationSettings(**document)

        except (ValueError, TypeError) as error:
            raise SettingsLoadError(
                f"Invalid application settings: {error}"
            ) from error

    def save(self, settings: ApplicationSettings) -> None:
        """Atomically persist validated application settings."""

        if not isinstance(settings, ApplicationSettings):
            raise SettingsSaveError(
                "Expected an ApplicationSettings instance."
            )

        temporary_path = None

        try:
            content = json.dumps(
                asdict(settings),
                ensure_ascii=False,
                indent=4,
                allow_nan=False,
            ) + "\n"

            self._path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                newline="\n",
                dir=self._path.parent,
                prefix=".settings-",
                suffix=".tmp",
                delete=False,
            ) as temporary:

                temporary_path = Path(temporary.name)

                temporary.write(content)
                temporary.flush()

                os.fsync(temporary.fileno())

            os.replace(
                temporary_path,
                self._path,
            )

            temporary_path = None

        except (OSError, ValueError, TypeError) as error:
            raise SettingsSaveError(
                f"Unable to save application settings: {error}"
            ) from error

        finally:
            if temporary_path is not None:
                try:
                    temporary_path.unlink(missing_ok=True)
                except OSError:
                    pass
