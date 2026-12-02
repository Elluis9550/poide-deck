"""Serial communication layer for POIDE Deck Core."""

import logging

import serial
from serial.tools import list_ports


logger = logging.getLogger(__name__)


class SerialManager:

    BAUD_RATE = 115200
    MAX_BUFFER_SIZE = 4096
    USB_VID = 0x10C4
    USB_PID = 0xEA60

    def __init__(self) -> None:
        self._connection: serial.Serial | None = None
        self._buffer = bytearray()

    @staticmethod
    def list_devices():
        return list(list_ports.comports())

    def find_candidates(self) -> list[str]:
        return [
            device.device
            for device in self.list_devices()
            if device.vid == self.USB_VID
            and device.pid == self.USB_PID
        ]

    @property
    def is_connected(self) -> bool:
        return (
            self._connection is not None
            and self._connection.is_open
        )

    def connect(self, port: str) -> None:

        if self.is_connected:
            raise RuntimeError(
                "Serial connection already established"
            )

        self._connection = serial.Serial(
            port=port,
            baudrate=self.BAUD_RATE,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=0
        )

        logger.info(
            "Connected to %s at %d baud",
            port,
            self.BAUD_RATE
        )

    def read_line(self) -> str | None:

        if not self.is_connected:
            raise RuntimeError(
                "Serial device is not connected"
            )

        waiting = self._connection.in_waiting

        if waiting:
            self._buffer.extend(
                self._connection.read(min(waiting, 4096))
         )

        newline = self._buffer.find(b"\n")

        if newline != -1:
            raw = self._buffer[:newline]
            del self._buffer[:newline + 1]

            return raw.decode(
                "utf-8",
                errors="replace"
            ).strip()

        if len(self._buffer) > self.MAX_BUFFER_SIZE:
            self._buffer.clear()
            logger.warning("Serial buffer overflow")

        return None

    def disconnect(self) -> None:

        if self._connection is not None:
            try:
                self._connection.close()
            finally:
                self._connection = None
                self._buffer.clear()

            logger.info("Serial connection closed")