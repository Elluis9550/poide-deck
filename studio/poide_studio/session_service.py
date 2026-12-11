"""Profile session persistence and startup recovery."""

import logging

from pathlib import Path

from PySide6.QtCore import QObject, QUrl, Signal, Slot

from .controllers.settings_controller import SettingsController
from .controllers.studio_controller import StudioController


logger = logging.getLogger(__name__)


class SessionService(QObject):
    """Coordinate startup profiles and remember persistent profiles."""

    recoveryFailed = Signal(str)

    def __init__(
        self,
        studio: StudioController,
        settings: SettingsController,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)

        self._studio = studio
        self._settings = settings

        self._recovering = False

        self._studio.profileChanged.connect(
            self._remember_profile
        )

    @Slot()
    def _remember_profile(self) -> None:
        """Remember a successfully opened or saved profile."""

        if self._recovering:
            return

        if not self._studio.hasProfileFile:
            return

        if self._studio.isDirty:
            return

        path = self._studio.profilePath

        if not path:
            return

        if path == self._settings.settings.last_profile_path:
            return

        if not self._settings.updateSettings({
            "last_profile_path": path,
        }):
            logger.warning(
                "Unable to remember last profile: %s",
                self._settings.error,
            )

    def _report_failure(self, message: str) -> bool:
        """Report a session recovery failure."""

        logger.warning(
            "Profile recovery failed: %s",
            message,
        )

        self.recoveryFailed.emit(message)

        return False

    @Slot(result=bool)
    def restoreProfile(self) -> bool:
        """Restore the profile selected in application preferences."""

        settings = self._settings.settings

        if settings.profile_mode == "empty":
            return True

        if settings.profile_mode == "last":
            path = settings.last_profile_path

            if not path:
                return True

        else:
            path = settings.default_profile_path

        try:
            target = Path(path)

            if not target.is_absolute():
                return self._report_failure(
                    "Startup profile path must be absolute."
                )

            if not target.is_file():
                return self._report_failure(
                    f"Startup profile not found: {target}"
                )

        except (OSError, ValueError) as error:
            return self._report_failure(str(error))

        self._recovering = True

        try:
            result = self._studio.openProfile(
                QUrl.fromLocalFile(str(target))
            )

            if not result.get("ok"):
                return self._report_failure(
                    result.get(
                        "message",
                        "Unable to open startup profile.",
                    )
                )

            logger.info(
                "Startup profile restored: %s",
                target,
            )

            return True

        finally:
            self._recovering = False
