
"""Native application icon provider for POIDE Deck Studio."""

import logging
import os
import shutil

from collections import OrderedDict
from pathlib import Path

from PySide6.QtCore import QFileInfo, QSize
from PySide6.QtGui import QPixmap
from PySide6.QtQuick import QQuickImageProvider

from PySide6.QtWidgets import (
    QApplication,
    QFileIconProvider,
    QStyle,
)


logger = logging.getLogger(__name__)


PROVIDER_ID = "appicons"

DEFAULT_ICON_SIZE = 64
MAX_ICON_SIZE = 256
MAX_CACHE_ENTRIES = 128


def application_icon_source(executable: str) -> str:
    """Build a QML image provider URL for an executable."""

    if not isinstance(executable, str):
        return ""

    executable = executable.strip()

    if not executable:
        return ""

    # Encode the path without introducing URL separators
    # or reserved characters into the image identifier.

    token = executable.encode("utf-8").hex()

    return f"image://{PROVIDER_ID}/{token}"


class ApplicationIconProvider(QQuickImageProvider):
    """Provide native executable icons to QML."""

    def __init__(self) -> None:
        super().__init__(
            QQuickImageProvider.ImageType.Pixmap
        )

        app = QApplication.instance()

        if not isinstance(app, QApplication):
            raise RuntimeError(
                "ApplicationIconProvider requires QApplication."
            )

        self._native_provider = QFileIconProvider()

        self._fallback_icon = app.style().standardIcon(
            QStyle.StandardPixmap.SP_FileIcon
        )

        self._cache: OrderedDict[
            tuple[str, int, int, int, int],
            QPixmap,
        ] = OrderedDict()

    # ========================================
    # CACHE MANAGEMENT
    # ========================================

    @property
    def cache_size(self) -> int:
        """Return the number of cached icon variants."""

        return len(self._cache)

    def clear_cache(self) -> None:
        """Remove all cached icon variants."""

        self._cache.clear()

    def _store_cached_icon(
        self,
        key: tuple[str, int, int, int, int],
        pixmap: QPixmap,
    ) -> None:
        """Store an icon using a bounded LRU cache."""

        self._cache[key] = QPixmap(pixmap)

        self._cache.move_to_end(key)

        while len(self._cache) > MAX_CACHE_ENTRIES:
            self._cache.popitem(last=False)

    # ========================================
    # EXECUTABLE LOOKUP
    # ========================================

    @staticmethod
    def _decode_identifier(identifier: str) -> str:
        """Recover the executable path from an image ID."""

        return bytes.fromhex(identifier).decode("utf-8")

    @staticmethod
    def _find_executable(
        executable: str,
    ) -> Path | None:
        """Locate an executable for icon presentation."""

        executable = executable.strip()

        if not executable:
            return None

        # Avoid direct network icon lookups.

        if executable.startswith(("\\\\", "//")):
            return None

        candidate = Path(executable)

        if candidate.suffix.lower() != ".exe":
            return None

        if not candidate.is_absolute():
            if candidate.name != executable:
                return None

            resolved = shutil.which(executable)

            if resolved is None:
                return None

            if resolved.startswith(("\\\\", "//")):
                return None

            candidate = Path(resolved)

        candidate = candidate.resolve(strict=True)

        if not candidate.is_file():
            return None

        if candidate.suffix.lower() != ".exe":
            return None

        return candidate

    # ========================================
    # IMAGE SIZE
    # ========================================

    @staticmethod
    def _target_size(requested_size: QSize) -> QSize:
        """Return bounded dimensions for an icon request."""

        width = requested_size.width()
        height = requested_size.height()

        if width <= 0 and height <= 0:
            width = DEFAULT_ICON_SIZE
            height = DEFAULT_ICON_SIZE

        elif width <= 0:
            width = height

        elif height <= 0:
            height = width

        return QSize(
            min(width, MAX_ICON_SIZE),
            min(height, MAX_ICON_SIZE),
        )

    # ========================================
    # FALLBACK ICON
    # ========================================

    def _fallback_pixmap(
        self,
        target_size: QSize,
    ) -> QPixmap:
        """Return the generic system file icon."""

        return self._fallback_icon.pixmap(
            target_size
        )

    # ========================================
    # NATIVE ICON EXTRACTION
    # ========================================

    def get_icon(
        self,
        executable: str,
        requested_size: QSize,
    ) -> QPixmap:
        """Obtain a native icon or a safe fallback."""

        target_size = self._target_size(
            requested_size
        )

        try:
            path = self._find_executable(executable)

            if path is None:
                return self._fallback_pixmap(
                    target_size
                )

            metadata = path.stat()

            cache_key = (
                os.path.normcase(str(path)),
                metadata.st_mtime_ns,
                metadata.st_size,
                target_size.width(),
                target_size.height(),
            )

            cached = self._cache.get(cache_key)

            if cached is not None:
                self._cache.move_to_end(cache_key)

                return QPixmap(cached)

            file_info = QFileInfo(str(path))

            icon = self._native_provider.icon(
                file_info
            )

            if icon.isNull():
                return self._fallback_pixmap(
                    target_size
                )

            pixmap = icon.pixmap(target_size)

            if pixmap.isNull():
                return self._fallback_pixmap(
                    target_size
                )

            self._store_cached_icon(
                cache_key,
                pixmap,
            )

            return pixmap

        except (OSError, ValueError, RuntimeError):
            logger.debug(
                "Unable to obtain executable icon",
                exc_info=True,
            )

            return self._fallback_pixmap(
                target_size
            )

    # ========================================
    # QML IMAGE PROVIDER INTERFACE
    # ========================================

    def requestPixmap(
        self,
        identifier: str,
        size: QSize,
        requestedSize: QSize,
    ) -> QPixmap:
        """Return an icon requested through image://appicons."""

        try:
            executable = self._decode_identifier(
                identifier
            )

        except (ValueError, UnicodeError):
            pixmap = self._fallback_pixmap(
                self._target_size(requestedSize)
            )

        else:
            pixmap = self.get_icon(
                executable,
                requestedSize,
            )

        if size is not None:
            size.setWidth(pixmap.width())
            size.setHeight(pixmap.height())

        return pixmap
