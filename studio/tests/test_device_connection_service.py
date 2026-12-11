"""Tests for automatic device connection and recovery."""

from unittest.mock import patch

import pytest

from PySide6.QtCore import QObject, Signal

from poide_studio.serial_ports import SerialDevice

from poide_studio.application_settings_service import (
    ApplicationSettingsService,
)

from poide_studio.controllers.settings_controller import (
    SettingsController,
)

from poide_studio.device_connection_service import (
    DeviceConnectionService,
    select_preferred_device,
)


class FakeStartupService:
    available = True

    def is_registered(self):
        return False

    def set_enabled(self, enabled):
        raise AssertionError("Unexpected registry operation")


class FakeStudio(QObject):

    deviceStateChanged = Signal()
    deviceStatusChanged = Signal()

    def __init__(self):
        super().__init__()

        self.deviceState = "disconnected"
        self.devicePort = ""
        self.deviceReady = False

        self.refresh_ok = True
        self.selection_ok = True
        self.connection_ok = True

        self.selected_port = ""
        self.connections = []
        self.refresh_count = 0

    def refreshSerialPorts(self):
        self.refresh_count += 1
        return self.refresh_ok

    def selectSerialPort(self, port):
        if not self.selection_ok:
            return False

        self.selected_port = port

        return True

    def connectDevice(self):
        if not self.connection_ok:
            return False

        self.connections.append(self.selected_port)
        self.devicePort = self.selected_port

        self.set_state("connecting")

        return True

    def set_state(self, state):
        self.deviceState = state

        if state != "connected":
            self.deviceReady = False

        self.deviceStateChanged.emit()

    def ready(self, port):
        self.devicePort = port

        self.set_state("connected")

        self.deviceReady = True
        self.deviceStatusChanged.emit()


def device(port="COM5", serial="0001"):
    return SerialDevice(
        port=port,
        vid=0x10C4,
        pid=0xEA60,
        serial_number=serial,
        location="1-1.1",
        description="Simulated USB device",
    )


IDENTITY = "10C4:EA60:0001"


@pytest.fixture
def context(qt_app, tmp_path):
    settings = SettingsController(
        service=ApplicationSettingsService(
            tmp_path / "settings.json"
        ),
        startup_service=FakeStartupService(),
    )

    studio = FakeStudio()

    service = DeviceConnectionService(studio, settings)

    skipped = []

    service.connectionSkipped.connect(skipped.append)

    try:
        yield service, studio, settings, skipped

    finally:
        service.stop()


@pytest.fixture
def recovery(context):
    service, studio, settings, skipped = context

    assert settings.updateSettings({
        "auto_reconnect": True,
        "preferred_device_id": IDENTITY,
        "preferred_port": "COM5",
    })

    studio.set_state("connected")
    studio.set_state("disconnected")

    return service, studio, settings, skipped


def discovery(devices):
    return patch(
        "poide_studio.device_connection_service.discover_serial_devices",
        return_value=devices,
    )


def test_no_devices_selected():
    assert select_preferred_device([], "") is None


def test_single_unknown_device_selected():
    target = device()

    assert select_preferred_device([target], "") == target


def test_multiple_unknown_devices_rejected():
    assert select_preferred_device(
        [device(), device("COM6", "0002")],
        "",
    ) is None


def test_preferred_identity_selected():
    target = device("COM12")

    assert select_preferred_device(
        [device("COM6", "0002"), target],
        IDENTITY,
    ) == target


def test_missing_preferred_device_not_substituted():
    assert select_preferred_device(
        [device("COM6", "0002")],
        IDENTITY,
    ) is None


def test_ambiguous_preferred_identity_rejected():
    assert select_preferred_device(
        [device("COM5"), device("COM6")],
        IDENTITY,
    ) is None


def test_single_device_without_identity_supported():
    target = device(serial="")

    assert select_preferred_device([target], "") == target


def test_initial_recovery_state(context):
    service, _, _, _ = context

    assert not service._recovery_active
    assert not service._retry_timer.isActive()
    assert service._retry_delay == 2000


def test_disabled_automatic_connection(context):
    service, studio, _, skipped = context

    with discovery([device()]) as discover:
        assert not service.connectAutomatically()

        discover.assert_not_called()

    assert not studio.connections
    assert skipped == ["Disabled in application settings"]


def test_startup_connection_without_hardware(context):
    service, studio, settings, skipped = context

    assert settings.updateSettings({"auto_connect": True})

    with discovery([]):
        assert not service.connectAutomatically()

    assert not studio.connections
    assert skipped == ["No compatible devices found"]


def test_automatic_connection_requested(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({"auto_connect": True})

    with discovery([device()]):
        assert service.connectAutomatically()

    assert studio.connections == ["COM5"]
    assert studio.deviceState == "connecting"


def test_duplicate_connection_prevented(context):
    service, studio, settings, skipped = context

    assert settings.updateSettings({"auto_connect": True})

    with discovery([device()]):
        assert service.connectAutomatically()
        assert not service.connectAutomatically()

    assert studio.connections == ["COM5"]

    assert skipped[-1] == "Device connection is already active"


def test_device_not_remembered_before_ready(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({"auto_connect": True})

    with discovery([device()]):
        assert service.connectAutomatically()

        studio.set_state("connected")
        studio.deviceStatusChanged.emit()

    assert settings.settings.preferred_device_id == ""
    assert settings.settings.preferred_port == ""


def test_ready_device_remembered(context):
    _, studio, settings, _ = context

    with discovery([device()]):
        studio.ready("COM5")

    assert settings.settings.preferred_port == "COM5"
    assert settings.settings.preferred_device_id == IDENTITY


def test_ready_device_without_usb_identity(context):
    _, studio, settings, _ = context

    with discovery([device(serial="")]):
        studio.ready("COM5")

    assert settings.settings.preferred_port == "COM5"
    assert settings.settings.preferred_device_id == ""


def test_ready_device_not_found(context):
    _, studio, settings, _ = context

    with discovery([]):
        studio.ready("COM5")

    assert settings.settings.preferred_port == ""


def test_repeated_ready_does_not_save_again(context):
    _, studio, settings, _ = context

    with discovery([device()]):

        studio.ready("COM5")

        with patch.object(
            settings,
            "updateSettings",
            wraps=settings.updateSettings,
        ) as update:

            studio.deviceStatusChanged.emit()

            update.assert_not_called()


def test_preferred_device_after_com_reassignment(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({
        "auto_connect": True,
        "preferred_device_id": IDENTITY,
        "preferred_port": "COM5",
    })

    with discovery([
        device("COM6", "0002"),
        device("COM12"),
    ]):
        assert service.connectAutomatically()

    assert studio.connections == ["COM12"]


@pytest.mark.parametrize(
    "attribute,expected",
    [
        ("refresh_ok", "Serial port refresh failed"),
        ("selection_ok", "Selected device is no longer available"),
        ("connection_ok", "Device connection could not be started"),
    ],
)
def test_connection_request_failures(context, attribute, expected):
    service, studio, settings, skipped = context

    assert settings.updateSettings({"auto_connect": True})

    setattr(studio, attribute, False)

    with discovery([device()]):
        assert not service.connectAutomatically()

    assert not studio.connections
    assert skipped == [expected]


def test_discovery_exception_handled(context):
    service, studio, settings, skipped = context

    assert settings.updateSettings({"auto_connect": True})

    with patch(
        "poide_studio.device_connection_service.discover_serial_devices",
        side_effect=OSError("Simulated discovery failure"),
    ):
        assert not service.connectAutomatically()

    assert not studio.connections
    assert "Simulated discovery failure" in skipped[0]


def test_disabled_reconnection(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({
        "preferred_device_id": IDENTITY,
    })

    studio.set_state("connected")
    studio.set_state("disconnected")

    assert not service._retry_timer.isActive()
    assert not service._recovery_active


def test_unknown_identity_prevents_recovery(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({
        "auto_reconnect": True,
    })

    studio.set_state("connected")
    studio.set_state("disconnected")

    assert not service._recovery_active
    assert not service._retry_timer.isActive()


def test_recovery_after_unexpected_disconnection(recovery):
    service, _, _, _ = recovery

    assert service._recovery_active
    assert service._retry_timer.isActive()
    assert service._retry_timer.interval() == 2000


def test_startup_and_reconnection_are_independent(recovery):
    service, studio, settings, _ = recovery

    assert not settings.settings.auto_connect
    assert settings.settings.auto_reconnect

    service._retry_timer.stop()

    with discovery([device()]):
        service._retry_connection()

    assert studio.connections == ["COM5"]


def test_progressive_retry_intervals(recovery):
    service, _, _, _ = recovery

    assert service._retry_timer.interval() == 2000

    with discovery([]):
        for expected in (4000, 8000, 16000, 30000, 30000):

            service._retry_timer.stop()

            service._retry_connection()

            assert service._retry_timer.isActive()
            assert service._retry_timer.interval() == expected


def test_recovery_does_not_connect_unrelated_device(recovery):
    service, studio, _, _ = recovery

    service._retry_timer.stop()

    with discovery([device("COM6", "0002")]):
        service._retry_connection()

    assert not studio.connections
    assert service._retry_timer.isActive()


def test_recovery_rejects_ambiguous_identity(recovery):
    service, studio, _, _ = recovery

    service._retry_timer.stop()

    with discovery([device("COM5"), device("COM6")]):
        service._retry_connection()

    assert not studio.connections
    assert service._retry_timer.isActive()


def test_recovery_after_port_reassignment(recovery):
    service, studio, settings, _ = recovery

    service._retry_timer.stop()

    with discovery([device("COM12")]):

        service._retry_connection()

        assert studio.connections == ["COM12"]

        studio.ready("COM12")

    assert settings.settings.preferred_port == "COM12"
    assert settings.settings.preferred_device_id == IDENTITY

    assert not service._recovery_active
    assert not service._retry_timer.isActive()
    assert service._retry_delay == 2000


def test_failed_reconnection_retries(recovery):
    service, studio, _, _ = recovery

    studio.connection_ok = False

    service._retry_timer.stop()

    with discovery([device()]):
        service._retry_connection()

    assert service._retry_timer.isActive()
    assert service._recovery_active


def test_connection_failure_before_ready_retries(recovery):
    service, studio, _, _ = recovery

    service._retry_timer.stop()

    with discovery([device()]):
        service._retry_connection()

    assert studio.deviceState == "connecting"

    studio.set_state("disconnected")

    assert service._recovery_active
    assert service._retry_timer.isActive()


def test_intentional_disconnection_not_recovered(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({
        "auto_reconnect": True,
        "preferred_device_id": IDENTITY,
    })

    studio.set_state("connected")
    studio.set_state("disconnecting")
    studio.set_state("disconnected")

    assert not service._retry_timer.isActive()
    assert not service._recovery_active


def test_manual_connection_stops_pending_timer(recovery):
    service, studio, _, _ = recovery

    studio.set_state("connecting")

    assert not service._retry_timer.isActive()


def test_disabling_reconnection_cancels_timer(recovery):
    service, _, settings, _ = recovery

    assert settings.updateSettings({
        "auto_reconnect": False,
    })

    assert not service._retry_timer.isActive()
    assert not service._recovery_active


def test_shutdown_cancels_recovery(recovery):
    service, _, _, _ = recovery

    service.stop()

    assert not service._retry_timer.isActive()
    assert not service._recovery_active


def test_stopped_service_rejects_connections(context):
    service, studio, settings, _ = context

    assert settings.updateSettings({
        "auto_connect": True,
    })

    service.stop()

    with discovery([device()]) as discover:
        assert not service.connectAutomatically()

        discover.assert_not_called()

    assert not studio.connections


def test_stopped_service_does_not_restart_recovery(recovery):
    service, studio, _, _ = recovery

    service.stop()

    studio.set_state("connected")
    studio.set_state("disconnected")

    assert not service._retry_timer.isActive()


def test_repeated_stop_is_safe(recovery):
    service, _, _, _ = recovery

    service.stop()
    service.stop()

    assert not service._retry_timer.isActive()
