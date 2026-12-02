"""Unit tests for the serial communication layer."""

from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
import serial

from poide_core.serial_manager import SerialManager


@pytest.fixture
def manager():
    return SerialManager()


@pytest.fixture
def connection(manager):
    mock = MagicMock()
    mock.is_open = True
    mock.in_waiting = 0

    manager._connection = mock

    return mock


def test_initial_state(manager):
    assert manager.is_connected is False


def test_device_detection(manager):
    devices = [
        SimpleNamespace(
            device="COM3", vid=None, pid=None
        ),
        SimpleNamespace(
            device="COM5", vid=0x10C4, pid=0xEA60
        ),
        SimpleNamespace(
            device="COM8", vid=0x10C4, pid=0xEA60
        ),
    ]

    with patch.object(
        manager, "list_devices", return_value=devices
    ):
        assert manager.find_candidates() == [
            "COM5", "COM8"
        ]


def test_no_devices(manager):
    with patch.object(
        manager, "list_devices", return_value=[]
    ):
        assert manager.find_candidates() == []


def test_connect(manager):
    with patch(
        "poide_core.serial_manager.serial.Serial"
    ) as mock_serial:

        mock_serial.return_value.is_open = True

        manager.connect("COM8")

        mock_serial.assert_called_once_with(
            port="COM8",
            baudrate=115200,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=0
        )

        assert manager.is_connected is True


def test_duplicate_connection(manager, connection):
    with pytest.raises(RuntimeError):
        manager.connect("COM8")


def test_connection_failure(manager):
    with patch(
        "poide_core.serial_manager.serial.Serial",
        side_effect=serial.SerialException("Port unavailable")
    ):
        with pytest.raises(serial.SerialException):
            manager.connect("COM8")

    assert manager.is_connected is False


def test_disconnect(manager, connection):
    manager.disconnect()

    connection.close.assert_called_once()

    assert manager.is_connected is False
    assert manager._connection is None


def test_disconnect_without_connection(manager):
    manager.disconnect()

    assert manager.is_connected is False


def test_read_without_connection(manager):
    with pytest.raises(RuntimeError):
        manager.read_line()


def test_read_without_data(manager, connection):
    assert manager.read_line() is None


def test_read_complete_line(manager, connection):
    data = b"[SYSTEM] READY\r\n"

    connection.in_waiting = len(data)
    connection.read.return_value = data

    assert manager.read_line() == "[SYSTEM] READY"


def test_fragmented_message(manager, connection):
    first = b"[ACTION] ID: 01"
    second = b" | PAGE: 1 | SW: 1\r\n"

    connection.in_waiting = len(first)
    connection.read.return_value = first

    assert manager.read_line() is None

    connection.in_waiting = len(second)
    connection.read.return_value = second

    assert manager.read_line() == (
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1"
    )


def test_multiple_messages(manager, connection):
    data = b"[NAV] NEXT\r\n[PAGE] 02/15 | BIN: 0010\r\n"

    connection.in_waiting = len(data)
    connection.read.return_value = data

    assert manager.read_line() == "[NAV] NEXT"

    connection.in_waiting = 0

    assert manager.read_line() == (
        "[PAGE] 02/15 | BIN: 0010"
    )

    assert manager.read_line() is None


def test_buffer_overflow(manager, connection):
    data = b"A" * manager.MAX_BUFFER_SIZE

    connection.in_waiting = len(data)
    connection.read.return_value = data

    assert manager.read_line() is None

    connection.in_waiting = 1
    connection.read.return_value = b"B"

    assert manager.read_line() is None
    assert len(manager._buffer) == 0


def test_disconnect_clears_buffer(manager, connection):
    manager._buffer.extend(b"Incomplete message")

    manager.disconnect()

    assert len(manager._buffer) == 0