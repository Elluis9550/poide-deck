"""Native system tray integration for POIDE Deck Studio."""

from PySide6.QtCore import QObject, Signal, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMenu, QSystemTrayIcon


class SystemTrayService(QObject):
    """Manage the native system tray icon and user requests."""

    restoreRequested = Signal()
    exitRequested = Signal()

    def __init__(
        self,
        icon: QIcon,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)

        self._tray = QSystemTrayIcon(icon, self)

        # Retain the menu because QSystemTrayIcon does not own it.
        self._menu = QMenu()

        self._status_action = self._menu.addAction(
            "Disconnected"
        )

        self._status_action.setEnabled(False)

        self._menu.addSeparator()

        self._restore_action = self._menu.addAction(
            "Open Studio"
        )

        self._menu.addSeparator()

        self._exit_action = self._menu.addAction(
            "Exit POIDE Deck"
        )

        self._menu.setDefaultAction(
            self._restore_action
        )

        self._restore_action.triggered.connect(
            self._request_restore
        )

        self._exit_action.triggered.connect(
            self._request_exit
        )

        self._tray.activated.connect(
            self._on_activated
        )

        self._tray.setContextMenu(
            self._menu
        )

        self.set_status("Disconnected")

    @property
    def available(self) -> bool:
        """Return whether a system tray is available."""

        return QSystemTrayIcon.isSystemTrayAvailable()

    @property
    def visible(self) -> bool:
        """Return whether the tray icon is enabled for display."""

        return self._tray.isVisible()

    def start(self) -> bool:
        """Display the tray icon when supported."""

        if not self.available:
            return False

        if self._tray.icon().isNull():
            return False

        self._tray.show()

        return self.visible

    @Slot()
    def stop(self) -> None:
        """Hide the tray icon without terminating the application."""

        self._tray.hide()

    @Slot(str)
    def set_status(self, status: str) -> None:
        """Update the visible connection status."""

        status = status.strip() or "Unknown"

        self._status_action.setText(status)

        self._tray.setToolTip(
            f"POIDE Deck Studio - {status}"
        )

    @Slot()
    def _request_restore(self) -> None:
        self.restoreRequested.emit()

    @Slot()
    def _request_exit(self) -> None:
        self.exitRequested.emit()

    def _on_activated(
        self,
        reason: QSystemTrayIcon.ActivationReason,
    ) -> None:
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.restoreRequested.emit()
