"""Serial port discovery for POIDE Deck Studio."""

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
