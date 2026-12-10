"""Background serial communication for POIDE Deck Studio."""

from PySide6.QtCore import QObject, QThread, Signal, Slot

from .core_bridge import SerialManager


class SerialWorker(QThread):
    portOpened = Signal(str)
    lineReceived = Signal(str)
    failed = Signal(str)

    def __init__(self, port, manager_factory, parent=None):
        super().__init__(parent)
        self._port = port
        self._manager_factory = manager_factory

    def run(self):
        manager = None
        failure = None

        try:
            if self.isInterruptionRequested():
                return

            manager = self._manager_factory()
            manager.connect(self._port)

            if not self.isInterruptionRequested():
                self.portOpened.emit(self._port)

            while not self.isInterruptionRequested():
                line = manager.read_line()

                if line is None:
                    self.msleep(10)
                else:
                    self.lineReceived.emit(line)

        except Exception as error:
            failure = str(error) or type(error).__name__

        finally:
            if manager is not None:
                try:
                    manager.disconnect()
                except Exception as error:
                    message = str(error) or type(error).__name__
                    failure = (
                        f"{failure}; Close: {message}"
                        if failure else message
                    )

            if failure:
                self.failed.emit(failure)


class DeviceService(QObject):
    stateChanged = Signal(str)
    lineReceived = Signal(str)
    errorOccurred = Signal(str)

    def __init__(self, parent=None, *, manager_factory=SerialManager):
        super().__init__(parent)
        self._manager_factory = manager_factory
        self._worker = None
        self._state = "disconnected"
        self._port = ""

    @property
    def state(self):
        return self._state

    @property
    def port(self):
        return self._port

    def _set_state(self, state):
        if self._state != state:
            self._state = state
            self.stateChanged.emit(state)

    def connect_port(self, port):
        if self._worker is not None or not isinstance(port, str):
            return False

        port = port.strip()
        if not port:
            return False

        worker = SerialWorker(port, self._manager_factory, self)

        worker.portOpened.connect(self._on_opened)
        worker.lineReceived.connect(self._on_line)
        worker.failed.connect(self._on_failed)
        worker.finished.connect(self._on_finished)

        self._worker = worker
        self._port = port

        worker.start()

        self._set_state("connecting")

        return True

    def disconnect(self):
        if self._worker is None or self._state == "disconnecting":
            return False

        self._worker.requestInterruption()

        self._set_state("disconnecting")

        return True

    def shutdown(self, timeout_ms=3000):
        worker = self._worker

        if worker is None:
            return True

        self.disconnect()

        return worker.wait() if timeout_ms is None else worker.wait(timeout_ms)

    @Slot(str)
    def _on_opened(self, port):
        if self._state == "connecting" and port == self._port:
            self._set_state("connected")

    @Slot(str)
    def _on_line(self, line):
        if self._state == "connected":
            self.lineReceived.emit(line)

    @Slot(str)
    def _on_failed(self, message):
        self.errorOccurred.emit(message)

    @Slot()
    def _on_finished(self):
        worker = self._worker

        self._worker = None
        self._port = ""

        if worker is not None:
            worker.deleteLater()

        self._set_state("disconnected")
