"""Tests for POIDE Deck Studio device integration."""

import time
import threading

from collections import deque

import pytest

from PySide6.QtWidgets import QApplication

from poide_studio.controllers.studio_controller import StudioController
from poide_studio.serial_ports import discover_serial_ports


@pytest.fixture(scope="module")
def device_app():
    app = QApplication.instance() or QApplication([])
    yield app


@pytest.fixture
def device_controller(device_app):
    controller = StudioController()

    try:
        yield controller
    finally:
        assert controller._device_service.shutdown(3000)
        device_app.processEvents()


def wait_until(condition, timeout=5):
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        QApplication.processEvents()

        if condition():
            return

        time.sleep(0.01)

    pytest.fail("Device operation timed out")


def set_ports(monkeypatch, ports):
    monkeypatch.setattr(
        "poide_studio.serial_ports.SerialManager.find_candidates",
        lambda self: list(ports),
    )


class FakeSerial:
    def __init__(self):
        self.messages = deque([
            "=== POIDE DECK v0.4 ===",
            "[PAGE] 01/15 | BIN: 0001",
            "[SYSTEM] READY",
        ])

        self.removed = threading.Event()

    def connect(self, port):
        self.port = port

    def read_line(self):
        if self.removed.is_set():
            raise OSError("Simulated device removal")

        return self.messages.popleft() if self.messages else None

    def disconnect(self):
        pass


class FailingSerial:
    def connect(self, port):
        raise OSError("Simulated access failure")

    def disconnect(self):
        pass


def prepare_connection(controller, monkeypatch, factory):
    set_ports(monkeypatch, ["COM5"])

    assert controller.refreshSerialPorts()

    controller._device_service._manager_factory = factory


# ========================================
# SERIAL PORT DISCOVERY
# ========================================


def test_ports_sorted_and_deduplicated(monkeypatch):
    set_ports(monkeypatch, ["COM10", "COM5", "COM2", "COM5"])

    assert discover_serial_ports() == ["COM2", "COM5", "COM10"]


def test_initial_serial_state(device_controller):
    c = device_controller

    assert c.serialPorts == []
    assert c.selectedSerialPort == ""
    assert c.deviceState == "disconnected"
    assert not c.deviceConnected
    assert not c.deviceReady
    assert c.devicePage == 0
    assert c.deviceFirmware == ""
    assert c.eventLog == []


def test_empty_discovery(device_controller, monkeypatch):
    c = device_controller

    set_ports(monkeypatch, [])

    assert c.refreshSerialPorts()
    assert c.serialPorts == []
    assert not c.connectDevice()


def test_invalid_port_selection(device_controller, monkeypatch):
    c = device_controller

    set_ports(monkeypatch, ["COM5"])

    assert c.refreshSerialPorts()
    assert not c.selectSerialPort("COM99")
    assert c.selectedSerialPort == "COM5"


def test_refresh_preserves_selected_port(device_controller, monkeypatch):
    c = device_controller

    set_ports(monkeypatch, ["COM5", "COM10"])

    assert c.refreshSerialPorts()
    assert c.selectSerialPort("COM10")
    assert c.refreshSerialPorts()
    assert c.selectedSerialPort == "COM10"


def test_refresh_recovers_after_port_removal(device_controller, monkeypatch):
    c = device_controller

    set_ports(monkeypatch, ["COM5", "COM10"])

    assert c.refreshSerialPorts()
    assert c.selectSerialPort("COM10")

    set_ports(monkeypatch, ["COM5"])

    assert c.refreshSerialPorts()
    assert c.selectedSerialPort == "COM5"


def test_discovery_failure_and_recovery(device_controller, monkeypatch):
    c = device_controller

    def fail(self):
        raise OSError("Simulated discovery failure")

    monkeypatch.setattr(
        "poide_studio.serial_ports.SerialManager.find_candidates",
        fail,
    )

    assert not c.refreshSerialPorts()
    assert c.portDiscoveryError

    set_ports(monkeypatch, ["COM5"])

    assert c.refreshSerialPorts()
    assert c.portDiscoveryError == ""


# ========================================
# BACKGROUND CONNECTION
# ========================================


def test_connect_and_disconnect(device_controller, monkeypatch):
    c = device_controller

    prepare_connection(c, monkeypatch, FakeSerial)

    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)

    assert c.deviceConnected
    assert c.devicePort == "COM5"
    assert c.deviceFirmware == "0.4"
    assert c.devicePage == 1

    assert c.disconnectDevice()

    wait_until(lambda: c.deviceState == "disconnected")

    assert not c.deviceReady
    assert c.deviceFirmware == ""
    assert c.devicePage == 0
    assert c.devicePort == ""


def test_duplicate_connection_rejected(device_controller, monkeypatch):
    c = device_controller

    prepare_connection(c, monkeypatch, FakeSerial)

    assert c.connectDevice()
    assert not c.connectDevice()

    wait_until(lambda: c.deviceReady)


def test_connection_failure_and_recovery(device_controller, monkeypatch):
    c = device_controller

    prepare_connection(c, monkeypatch, FailingSerial)

    assert c.connectDevice()

    wait_until(
        lambda: c.deviceState == "disconnected" and bool(c.deviceError)
    )

    assert c.devicePort == ""

    assert any("[ERROR]" in entry for entry in c.eventLog)

    c._device_service._manager_factory = FakeSerial

    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)

    assert c.deviceError == ""


def test_unexpected_removal_and_reconnection(device_controller, monkeypatch):
    c = device_controller
    fake = FakeSerial()

    prepare_connection(c, monkeypatch, lambda: fake)

    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)

    fake.removed.set()

    wait_until(lambda: c.deviceState == "disconnected")

    assert c.deviceError
    assert not c.deviceConnected
    assert not c.deviceReady
    assert c.devicePage == 0
    assert c.deviceFirmware == ""

    c._device_service._manager_factory = FakeSerial

    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)

    assert c.deviceError == ""


# ========================================
# STRUCTURED EVENTS AND DEVICE STATUS
# ========================================


@pytest.mark.parametrize("page", range(1, 16))
def test_physical_page_synchronization(device_controller, page):
    c = device_controller

    c._on_device_line(
        f"[PAGE] {page:02d}/15 | BIN: {page:04b}"
    )

    assert c.devicePage == page


def test_firmware_restart_resets_status(device_controller):
    c = device_controller

    c._on_device_line("=== POIDE DECK v0.4 ===")
    c._on_device_line("[PAGE] 05/15 | BIN: 0101")
    c._on_device_line("[SYSTEM] READY")

    assert c.deviceReady
    assert c.devicePage == 5

    c._on_device_line("=== POIDE DECK v0.4 ===")

    assert c.deviceFirmware == "0.4"
    assert not c.deviceReady
    assert c.devicePage == 0


def test_structured_action_event(device_controller):
    c = device_controller

    events = []

    c.deviceEventReceived.connect(events.append)

    c._on_device_line("[ACTION] ID: 90 | PAGE: 15 | SW: 6")

    assert len(events) == 1
    assert events[0].action_id == 90
    assert events[0].page == 15
    assert events[0].switch == 6


@pytest.mark.parametrize(
    "message, prefix",
    [
        ("[ACTION] ID: 99 | PAGE: 1 | SW: 1", "[INVALID]"),
        ("[PAGE] 99/15 | BIN: 0000", "[INVALID]"),
        ("Unexpected serial message", "[UNKNOWN]"),
    ],
)
def test_invalid_and_unknown_events(device_controller, message, prefix):
    c = device_controller

    c._on_device_line("[PAGE] 03/15 | BIN: 0011")

    c._on_device_line(message)

    assert c.devicePage == 3
    assert prefix in c.eventLog[-1]


# ========================================
# EVENT LOG
# ========================================


def test_event_log_timestamp(device_controller):
    c = device_controller

    c._on_device_line("[SYSTEM] READY")

    timestamp = c.eventLog[-1].split(" ", 1)[0]

    time.strptime(timestamp, "%H:%M:%S")


def test_event_log_capacity(device_controller):
    c = device_controller

    for number in range(600):
        c._append_device_log(f"Test event {number}")

    assert len(c.eventLog) == 500
    assert c.eventLog[0].endswith("Test event 100")
    assert c.eventLog[-1].endswith("Test event 599")


def test_event_log_snapshot_is_independent(device_controller):
    c = device_controller

    c._append_device_log("Original event")

    snapshot = c.eventLog
    snapshot.clear()

    assert len(c.eventLog) == 1


def test_event_history_survives_disconnection(device_controller, monkeypatch):
    c = device_controller

    prepare_connection(c, monkeypatch, FakeSerial)

    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)

    previous = list(c.eventLog)

    assert c.disconnectDevice()

    wait_until(lambda: c.deviceState == "disconnected")

    assert c.eventLog[:len(previous)] == previous
    assert len(c.eventLog) > len(previous)


def test_shutdown_while_connected(device_controller, monkeypatch):
    c = device_controller

    prepare_connection(c, monkeypatch, FakeSerial)

    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)

    assert c._device_service.shutdown(3000)

    wait_until(lambda: c.deviceState == "disconnected")

    assert not c.deviceConnected
