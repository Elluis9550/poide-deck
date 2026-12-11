"""Application preferences controller for POIDE Deck Studio."""

import logging

from dataclasses import asdict, replace
from pathlib import Path

from PySide6.QtCore import QObject, Property, Signal, Slot, QUrl

from ..application_settings import ApplicationSettings

from ..application_settings_service import (
    ApplicationSettingsService,
    SettingsLoadError,
    SettingsSaveError,
)


from ..windows_startup_service import (
    WindowsStartupService,
    StartupError,
)


logger = logging.getLogger(__name__)


class SettingsController(QObject):
    """Coordinate active and persistent application preferences."""

    settingsChanged = Signal()
    errorChanged = Signal()

    def __init__(
        self,
        parent: QObject | None = None,
        *,
        service: ApplicationSettingsService | None = None,
        startup_service: WindowsStartupService | None = None,
    ) -> None:
        super().__init__(parent)

        self._service = (
            service
            if service is not None
            else ApplicationSettingsService()
        )

        self._startup_service = (
            startup_service
            if startup_service is not None
            else WindowsStartupService()
        )

        self._settings = ApplicationSettings()
        self._error = ""

        self.reload()

    @property
    def settings(self) -> ApplicationSettings:
        """Return the current immutable settings snapshot."""

        return self._settings

    @Property("QVariantMap", notify=settingsChanged)
    def values(self) -> dict:
        """Expose a detached settings snapshot to QML."""

        return asdict(self._settings)

    @Property(str, notify=errorChanged)
    def error(self) -> str:
        """Return the latest settings operation error."""

        return self._error

    def _set_error(self, message: str) -> None:
        if self._error == message:
            return

        self._error = message

        self.errorChanged.emit()

    def _set_settings(
        self,
        settings: ApplicationSettings,
    ) -> None:
        if self._settings == settings:
            return

        self._settings = settings

        self.settingsChanged.emit()

    @Slot(result=bool)
    def reload(self) -> bool:
        """Reload persistent preferences."""

        try:
            settings = self._service.load()

        except SettingsLoadError as error:
            logger.warning(
                "Application settings load failed: %s",
                error,
            )

            self._set_error(str(error))

            return False

        self._set_settings(settings)
        self._set_error("")

        return True

    @Property(bool, constant=True)
    def startupAvailable(self) -> bool:
        """Return whether Windows startup integration is available."""

        return self._startup_service.available

    def _persist_settings(
        self,
        updated: ApplicationSettings,
    ) -> None:
        """Coordinate startup registration and settings persistence."""

        previous = self._settings
        startup_changed = (
            updated.start_with_windows
            != previous.start_with_windows
        )

        if not startup_changed:
            self._service.save(updated)
            return

        if not self._startup_service.available:
            raise StartupError(
                "Windows startup integration is unavailable."
            )

        registered_before = self._startup_service.is_registered()

        self._startup_service.set_enabled(
            updated.start_with_windows
        )

        try:
            self._service.save(updated)

        except SettingsSaveError as error:

            try:
                self._startup_service.set_enabled(
                    registered_before
                )

            except StartupError as rollback_error:
                raise StartupError(
                    f"{error}; startup rollback failed: "
                    f"{rollback_error}"
                ) from rollback_error

            raise

    @Slot("QVariantMap", result=bool)
    def updateSettings(self, changes: dict) -> bool:
        """Validate and persist a partial settings update."""

        try:
            if "schema_version" in changes:
                raise ValueError(
                    "The settings schema version cannot be modified."
                )

            updated = replace(
                self._settings,
                **changes,
            )

            if updated == self._settings:
                return True

            self._persist_settings(updated)

        except (
            ValueError,
            TypeError,
            SettingsSaveError,
            StartupError,
        ) as error:
            logger.warning(
                "Application settings update failed: %s",
                error,
            )

            self._set_error(str(error))

            return False

        self._set_settings(updated)
        self._set_error("")

        return True

    @Slot(QUrl, result=str)
    def profilePathFromUrl(self, file_url: QUrl) -> str:
        """Resolve a selected local JSON profile without opening it."""

        if not file_url.isLocalFile():
            return ""

        try:
            path = Path(file_url.toLocalFile())

            if not path.is_absolute():
                return ""

            path = path.resolve()

            if path.suffix.lower() != ".json":
                return ""

            if not path.is_file():
                return ""

            return str(path)

        except (OSError, ValueError, RuntimeError):
            return ""

    @Slot(result=bool)
    def resetSettings(self) -> bool:
        """Explicitly restore and persist default preferences."""

        defaults = ApplicationSettings()

        try:
            self._persist_settings(defaults)

        except (SettingsSaveError, StartupError) as error:
            self._set_error(str(error))

            return False

        self._set_settings(defaults)
        self._set_error("")

        return True
