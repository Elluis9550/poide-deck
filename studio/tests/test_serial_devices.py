"""Tests for compatible USB serial device discovery."""

from dataclasses import FrozenInstanceError
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from poide_studio.serial_ports import (
    SerialDevice,
    discover_serial_devices,
    discover_serial_ports,
)


def usb_device(
    port,
    serial_number="0001",
    vid=0x10C4,
    pid=0xEA60,
    location="1-1.1",
    description="Simulated serial device",
):
    return SimpleNamespace(
        device=port,
        vid=vid,
        pid=pid,
        serial_number=serial_number,
        location=location,
        description=description,
    )


def discover(*devices):
    with patch(
        "poide_studio.serial_ports.SerialManager.list_devices",
        return_value=list(devices),
    ):
        return discover_serial_devices()


def test_empty_device_discovery():
    assert discover() == []


def test_compatible_device_metadata():
    devices = discover(usb_device("COM5"))

    assert len(devices) == 1

    device = devices[0]

    assert device.port == "COM5"
    assert device.vid == 0x10C4
    assert device.pid == 0xEA60
    assert device.serial_number == "0001"
    assert device.location == "1-1.1"
    assert device.description == "Simulated serial device"


@pytest.mark.parametrize(
    "vid,pid",
    [
        (None, None),
        (0x1234, 0xEA60),
        (0x10C4, 0x1234),
        (0x1234, 0x5678),
        (0x10C4, None),
        (None, 0xEA60),
    ],
)
def test_incompatible_devices_rejected(vid, pid):
    assert discover(
        usb_device("COM5", vid=vid, pid=pid)
    ) == []


def test_mixed_device_discovery():
    devices = discover(
        usb_device("COM3", vid=None, pid=None),
        usb_device("COM5"),
        usb_device("COM10", vid=0x1234),
    )

    assert [device.port for device in devices] == ["COM5"]


def test_numeric_com_port_ordering():
    devices = discover(
        usb_device("COM12"),
        usb_device("COM2"),
        usb_device("COM10"),
        usb_device("COM5"),
        usb_device("COM1"),
    )

    assert [device.port for device in devices] == [
        "COM1",
        "COM2",
        "COM5",
        "COM10",
        "COM12",
    ]


def test_non_com_ports_sorted_after_com_ports():
    devices = discover(
        usb_device("/dev/ttyUSB1"),
        usb_device("COM10"),
        usb_device("/dev/ttyUSB0"),
        usb_device("COM2"),
    )

    assert [device.port for device in devices] == [
        "COM2",
        "COM10",
        "/dev/ttyUSB0",
        "/dev/ttyUSB1",
    ]


def test_duplicate_ports_removed():
    devices = discover(
        usb_device("COM5"),
        usb_device("COM5"),
        usb_device("COM10"),
    )

    assert [device.port for device in devices] == [
        "COM5",
        "COM10",
    ]


def test_persistent_usb_identity():
    device = discover(usb_device("COM5"))[0]

    assert device.identity == "10C4:EA60:0001"


def test_identity_survives_com_reassignment():
    original = discover(usb_device("COM5"))[0]
    reassigned = discover(usb_device("COM12"))[0]

    assert original.port != reassigned.port
    assert original.identity == reassigned.identity


def test_different_serial_numbers_distinguished():
    first, second = discover(
        usb_device("COM5", "0001"),
        usb_device("COM6", "0002"),
    )

    assert first.identity != second.identity


@pytest.mark.parametrize("serial_number", [None, ""])
def test_missing_serial_number(serial_number):
    device = discover(
        usb_device("COM5", serial_number)
    )[0]

    assert device.serial_number == ""
    assert device.identity == ""


def test_missing_optional_metadata():
    device = discover(
        usb_device(
            "COM5",
            serial_number=None,
            location=None,
            description=None,
        )
    )[0]

    assert device.serial_number == ""
    assert device.location == ""
    assert device.description == ""


def test_duplicate_usb_identities_preserved():
    first, second = discover(
        usb_device("COM5", "0001"),
        usb_device("COM6", "0001"),
    )

    assert first.port != second.port
    assert first.identity == second.identity


def test_device_metadata_immutable():
    device = discover(usb_device("COM5"))[0]

    with pytest.raises(FrozenInstanceError):
        device.port = "COM12"


def test_serial_device_value_equality():
    first = discover(usb_device("COM5"))[0]
    second = discover(usb_device("COM5"))[0]

    assert isinstance(first, SerialDevice)
    assert first == second


def test_device_discovery_errors_propagate():
    with patch(
        "poide_studio.serial_ports.SerialManager.list_devices",
        side_effect=OSError("Simulated discovery failure"),
    ):
        with pytest.raises(OSError):
            discover_serial_devices()


def test_legacy_discovery_api_preserved():
    with patch(
        "poide_studio.serial_ports.SerialManager.find_candidates",
        return_value=["COM10", "COM5", "COM2", "COM5"],
    ):
        assert discover_serial_ports() == [
            "COM2",
            "COM5",
            "COM10",
        ]


def test_legacy_discovery_empty():
    with patch(
        "poide_studio.serial_ports.SerialManager.find_candidates",
        return_value=[],
    ):
        assert discover_serial_ports() == []
