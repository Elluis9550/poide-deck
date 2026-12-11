"""Serial port discovery for POIDE Deck Studio."""

from dataclasses import dataclass

from .core_bridge import SerialManager


def _port_sort_key(port: str) -> tuple:
    """Sort Windows COM ports using their numeric identifiers."""

    if port.upper().startswith("COM"):
        number = port[3:]

        if number.isdecimal():
            return (0, int(number), port.casefold())

    return (1, 0, port.casefold())


def discover_serial_ports() -> list[str]:
    """Return unique serial ports matching Core compatibility rules."""

    manager = SerialManager()

    candidates = manager.find_candidates()

    return sorted(
        set(candidates),
        key=_port_sort_key,
    )



@dataclass(frozen=True, slots=True)
class SerialDevice:
    """Metadata for a compatible POIDE Deck serial device."""

    port: str
    vid: int
    pid: int
    serial_number: str
    location: str
    description: str

    @property
    def identity(self) -> str:
        """Return a persistent USB identity when available."""

        if not self.serial_number:
            return ""

        return (
            f"{self.vid:04X}:"
            f"{self.pid:04X}:"
            f"{self.serial_number}"
        )


def discover_serial_devices() -> list[SerialDevice]:
    """Discover compatible devices with their USB metadata."""

    devices = {}

    for device in SerialManager.list_devices():

        if (
            device.vid != SerialManager.USB_VID
            or device.pid != SerialManager.USB_PID
        ):
            continue

        devices[device.device] = SerialDevice(
            port=device.device,
            vid=device.vid,
            pid=device.pid,
            serial_number=device.serial_number or "",
            location=device.location or "",
            description=device.description or "",
        )

    return sorted(
        devices.values(),
        key=lambda device: _port_sort_key(device.port),
    )
