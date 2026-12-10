"""Single-instance coordination for POIDE Deck Studio."""

import hashlib
import os
import time

from pathlib import Path

from PySide6.QtCore import (
    QObject,
    Signal,
    Slot,
    QLockFile,
    QStandardPaths,
)

from PySide6.QtNetwork import (
    QLocalServer,
    QLocalSocket,
)


class SingleInstanceService(QObject):
    """Coordinate one Studio instance per user."""

    activationRequested = Signal()

    def __init__(
        self,
        parent: QObject | None = None,
        *,
        lock_directory: Path | None = None,
    ) -> None:
        super().__init__(parent)

        if lock_directory is None:
            location = QStandardPaths.writableLocation(
                QStandardPaths.StandardLocation.AppLocalDataLocation
            )

            if not location:
                raise RuntimeError(
                    "Application data directory unavailable."
                )

            lock_directory = Path(location)

        self._directory = Path(lock_directory).resolve()

        self._directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        lock_path = self._directory / "studio.lock"

        self._lock = QLockFile(str(lock_path))

        # A long-running application must not be considered
        # stale merely because its lock file is old.

        self._lock.setStaleLockTime(0)

        identity = os.path.normcase(str(lock_path))

        digest = hashlib.sha256(
            identity.encode("utf-8")
        ).hexdigest()[:24]

        self._server_name = f"poide-deck-studio-{digest}"

        self._server = QLocalServer(self)

        self._server.setSocketOptions(
            QLocalServer.SocketOption.UserAccessOption
        )

        self._server.newConnection.connect(
            self._on_connection
        )

        self._primary = False

    @property
    def is_primary(self) -> bool:
        """Return whether this process owns the instance lock."""

        return self._primary

    def start(self) -> bool:
        """Acquire primary-instance ownership."""

        if self._primary:
            return True

        if not self._lock.tryLock(0):
            if (
                self._lock.error()
                == QLockFile.LockError.LockFailedError
            ):
                return False

            raise RuntimeError(
                f"Instance lock failed: {self._lock.error()}"
            )

        # Only the lock owner may remove a stale endpoint.

        QLocalServer.removeServer(self._server_name)

        if not self._server.listen(self._server_name):
            message = self._server.errorString()

            self._lock.unlock()

            raise RuntimeError(
                f"Instance server failed: {message}"
            )

        self._primary = True

        return True

    def notify_primary(
        self,
        timeout_ms: int = 5000,
    ) -> bool:
        """Request activation of the existing instance."""

        if self._primary:
            return False

        deadline = time.monotonic() + timeout_ms / 1000

        # Allow the primary instance time to start its server.

        while time.monotonic() < deadline:
            socket = QLocalSocket()

            socket.connectToServer(self._server_name)

            remaining = max(
                1,
                int(
                    (deadline - time.monotonic()) * 1000
                ),
            )

            if socket.waitForConnected(min(remaining, 250)):
                remaining = max(
                    1,
                    int(
                        (deadline - time.monotonic()) * 1000
                    ),
                )

                if (
                    socket.bytesAvailable() > 0
                    or socket.waitForReadyRead(remaining)
                ):
                    acknowledged = (
                        bytes(socket.readAll()) == b"OK"
                    )

                    socket.abort()

                    return acknowledged

                socket.abort()

                return False

            socket.abort()

            time.sleep(0.05)

        return False

    @Slot()
    def _on_connection(self) -> None:
        """Acknowledge activation requests."""

        while self._server.hasPendingConnections():
            socket = self._server.nextPendingConnection()

            if socket is None:
                continue

            socket.disconnected.connect(
                socket.deleteLater
            )

            self.activationRequested.emit()

            socket.write(b"OK")

            socket.disconnectFromServer()

    @Slot()
    def stop(self) -> None:
        """Release the server and instance lock."""

        if not self._primary:
            return

        self._server.close()

        self._lock.unlock()

        self._primary = False
