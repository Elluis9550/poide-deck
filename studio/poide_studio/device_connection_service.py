"""Automatic device connection for POIDE Deck Studio."""

import logging

from PySide6.QtCore import QObject, QTimer, Signal, Slot

from .controllers.settings_controller import SettingsController
from .controllers.studio_controller import StudioController

from .serial_ports import (
    SerialDevice,
    discover_serial_devices,
)


logger = logging.getLogger(__name__)


def select_preferred_device(
    devices: list[SerialDevice],
    preferred_identity: str,
) -> SerialDevice | None:
    """Select a compatible device without ambiguous guessing."""

    if preferred_identity:
        matches = [
            device
            for device in devices
            if device.identity == preferred_identity
        ]
    else:
        matches = devices

    if len(matches) != 1:
        return None

    return matches[0]


class DeviceConnectionService(QObject):
    """Coordinate automatic connection and device preferences."""

    connectionSkipped = Signal(str)

    INITIAL_RETRY_MS = 2000
    MAX_RETRY_MS = 30000

    def __init__(
        self,
        studio: StudioController,
        settings: SettingsController,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)

        self._studio = studio
        self._settings = settings

        self._previous_state = studio.deviceState

        self._recovery_active = False
        self._stopping = False
        self._retry_delay = self.INITIAL_RETRY_MS

        self._retry_timer = QTimer(self)
        self._retry_timer.setSingleShot(True)

        self._retry_timer.timeout.connect(
            self._retry_connection
        )

        self._studio.deviceStateChanged.connect(
            self._on_device_state
        )

        self._studio.deviceStatusChanged.connect(
            self._remember_device
        )

        self._settings.settingsChanged.connect(
            self._on_settings_changed
        )

    def _skip(self, message: str) -> bool:
        """Report why automatic connection was not started."""

        logger.info(
            "Automatic connection skipped: %s",
            message,
        )

        self.connectionSkipped.emit(message)

        return False

    @Slot()
    def _remember_device(self) -> None:
        """Remember a device after successful firmware readiness."""

        if self._studio.deviceState != "connected":
            return

        if not self._studio.deviceReady:
            return

        self._cancel_recovery()

        port = self._studio.devicePort

        if not port:
            return

        try:
            devices = discover_serial_devices()

        except Exception:
            logger.exception("Unable to identify connected device")

            return

        device = next(
            (
                item
                for item in devices
                if item.port == port
            ),
            None,
        )

        if device is None:
            return

        settings = self._settings.settings

        if (
            settings.preferred_port == device.port
            and settings.preferred_device_id == device.identity
        ):
            return

        if self._settings.updateSettings({
            "preferred_port": device.port,
            "preferred_device_id": device.identity,
        }):
            logger.info(
                "Preferred device remembered: %s | %s",
                device.port,
                device.identity or "Unknown identity",
            )
        else:
            logger.warning(
                "Unable to remember device: %s",
                self._settings.error,
            )

    @Slot(result=bool)
    def connectAutomatically(self) -> bool:
        """Attempt the automatic startup connection."""

        if self._stopping:
            return False

        if not self._settings.settings.auto_connect:
            return self._skip("Disabled in application settings")

        return self._connect_preferred_device()

    def _connect_preferred_device(self) -> bool:
        """Connect to an unambiguously identified device."""

        if self._stopping:
            return False

        settings = self._settings.settings

        if self._studio.deviceState != "disconnected":
            return self._skip("Device connection is already active")

        try:
            devices = discover_serial_devices()

        except Exception as error:
            return self._skip(
                f"Device discovery failed: {error}"
            )

        if not devices:
            return self._skip("No compatible devices found")

        device = select_preferred_device(
            devices,
            settings.preferred_device_id,
        )

        if device is None:
            return self._skip(
                "Preferred device unavailable or ambiguous"
            )

        if not self._studio.refreshSerialPorts():
            return self._skip("Serial port refresh failed")

        if not self._studio.selectSerialPort(device.port):
            return self._skip("Selected device is no longer available")

        if not self._studio.connectDevice():
            return self._skip("Device connection could not be started")

        logger.info(
            "Automatic connection requested: %s",
            device.port,
        )

        return True


    def _cancel_recovery(self) -> None:
        """Cancel pending reconnection attempts."""

        self._retry_timer.stop()
        self._recovery_active = False
        self._retry_delay = self.INITIAL_RETRY_MS

    def _schedule_retry(self) -> None:
        """Schedule the next reconnection attempt."""

        if (
            self._stopping
            or not self._recovery_active
            or not self._settings.settings.auto_reconnect
            or self._studio.deviceState != "disconnected"
            or self._retry_timer.isActive()
        ):
            return

        delay = self._retry_delay

        self._retry_timer.start(delay)

        self._retry_delay = min(
            delay * 2,
            self.MAX_RETRY_MS,
        )

        logger.info(
            "Device reconnection scheduled in %.1f seconds",
            delay / 1000,
        )

    @Slot()
    def _on_device_state(self) -> None:
        """Distinguish intentional and unexpected disconnections."""

        state = self._studio.deviceState
        previous = self._previous_state

        if state == previous:
            return

        self._previous_state = state

        if self._stopping:
            return

        if state == "disconnecting":
            self._cancel_recovery()

            return

        if state == "connecting":
            self._retry_timer.stop()

            return

        if state != "disconnected":
            return

        if previous == "disconnecting":
            self._cancel_recovery()

            return

        if not self._settings.settings.auto_reconnect:
            return

        if not self._settings.settings.preferred_device_id:
            return

        if previous not in ("connected", "connecting"):
            return

        if not self._recovery_active:
            self._recovery_active = True
            self._retry_delay = self.INITIAL_RETRY_MS

            logger.info("Automatic device recovery activated")

        self._schedule_retry()

    @Slot()
    def _retry_connection(self) -> None:
        """Attempt recovery without blocking the application."""

        if (
            self._stopping
            or not self._recovery_active
            or not self._settings.settings.auto_reconnect
        ):
            self._cancel_recovery()

            return

        if self._studio.deviceState != "disconnected":
            return

        if self._connect_preferred_device():
            logger.info("Device reconnection requested")

            return

        self._schedule_retry()

    @Slot()
    def _on_settings_changed(self) -> None:
        """Stop recovery when automatic reconnection is disabled."""

        if not self._settings.settings.auto_reconnect:
            self._cancel_recovery()

    @Slot()
    def stop(self) -> None:
        """Permanently stop automatic connection and recovery."""

        self._stopping = True
        self._cancel_recovery()
