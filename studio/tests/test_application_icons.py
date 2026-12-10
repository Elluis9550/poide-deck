"""Tests for the POIDE Deck Studio application icon provider."""

import pytest

from PySide6.QtCore import QSize
from PySide6.QtGui import QColor, QIcon, QPixmap

from poide_studio import application_icons

from poide_studio.application_icons import (
    PROVIDER_ID,
    DEFAULT_ICON_SIZE,
    MAX_ICON_SIZE,
    MAX_CACHE_ENTRIES,
    ApplicationIconProvider,
    application_icon_source,
)


# ========================================
# TEST FIXTURES
# ========================================


@pytest.fixture
def icon_provider(qt_app):
    provider = ApplicationIconProvider()

    yield provider

    provider.clear_cache()


class FakeNativeIconProvider:
    """Provide deterministic icons without OS extraction."""

    def __init__(self):
        self.calls = []

    def icon(self, file_info):
        self.calls.append(
            file_info.absoluteFilePath()
        )

        pixmap = QPixmap(64, 64)

        pixmap.fill(
            QColor("#C38B68")
        )

        return QIcon(pixmap)


@pytest.fixture
def fake_native_provider(
    icon_provider,
    monkeypatch,
):
    provider = FakeNativeIconProvider()

    monkeypatch.setattr(
        icon_provider,
        "_native_provider",
        provider,
    )

    return provider


@pytest.fixture
def temporary_executable(tmp_path):
    """Create an inert file for mocked icon extraction."""

    executable = tmp_path / "POIDE Test Application.exe"

    executable.write_bytes(
        b"POIDE Deck icon test fixture"
    )

    return executable


# ========================================
# PROVIDER CONFIGURATION
# ========================================


def test_provider_identifier():
    assert PROVIDER_ID == "appicons"


def test_default_icon_size():
    assert DEFAULT_ICON_SIZE == 64


def test_maximum_icon_size():
    assert MAX_ICON_SIZE == 256


def test_maximum_cache_entries():
    assert MAX_CACHE_ENTRIES == 128


def test_initial_cache_is_empty(icon_provider):
    assert icon_provider.cache_size == 0


# ========================================
# IMAGE SOURCE GENERATION
# ========================================


@pytest.mark.parametrize(
    "executable",
    [
        "cmd.exe",
        "C:/Windows/explorer.exe",
        "C:/Program Files/Application.exe",
        "C:/Aplicaciones/Aplicación.exe",
        "C:/Applications/Application #1.exe",
        "C:/Applications/Application 100%.exe",
        "C:/Applications/POIDE & Tools.exe",
    ],
)
def test_image_source_round_trip(
    icon_provider,
    executable,
):
    source = application_icon_source(
        executable
    )

    assert source.startswith(
        "image://appicons/"
    )

    identifier = source.rsplit(
        "/",
        1,
    )[-1]

    assert icon_provider._decode_identifier(
        identifier
    ) == executable


@pytest.mark.parametrize(
    "invalid_path",
    [
        "",
        "   ",
        None,
        123,
    ],
)
def test_invalid_image_source(invalid_path):
    assert application_icon_source(
        invalid_path
    ) == ""


def test_image_source_trims_surrounding_whitespace():
    assert application_icon_source(
        "  cmd.exe  "
    ) == application_icon_source(
        "cmd.exe"
    )


def test_different_paths_produce_different_sources():
    assert application_icon_source(
        "first.exe"
    ) != application_icon_source(
        "second.exe"
    )


def test_same_path_produces_same_source():
    executable = "C:/POIDE/Application.exe"

    assert application_icon_source(
        executable
    ) == application_icon_source(
        executable
    )


# ========================================
# IMAGE SIZE NORMALIZATION
# ========================================


@pytest.mark.parametrize(
    "requested, expected",
    [
        (
            QSize(),
            QSize(64, 64),
        ),
        (
            QSize(0, 0),
            QSize(64, 64),
        ),
        (
            QSize(32, 32),
            QSize(32, 32),
        ),
        (
            QSize(0, 48),
            QSize(48, 48),
        ),
        (
            QSize(48, 0),
            QSize(48, 48),
        ),
        (
            QSize(1000, 1000),
            QSize(256, 256),
        ),
        (
            QSize(1000, 32),
            QSize(256, 32),
        ),
    ],
)
def test_requested_size_normalization(
    icon_provider,
    requested,
    expected,
):
    assert icon_provider._target_size(
        requested
    ) == expected


# ========================================
# DETERMINISTIC ICON EXTRACTION
# ========================================


def test_icon_extraction(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    pixmap = icon_provider.get_icon(
        str(temporary_executable),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert len(fake_native_provider.calls) == 1

    assert icon_provider.cache_size == 1


def test_native_provider_receives_correct_file(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    icon_provider.get_icon(
        str(temporary_executable),
        QSize(64, 64),
    )

    assert len(fake_native_provider.calls) == 1

    received_path = fake_native_provider.calls[0]

    assert received_path.replace(
        "\\",
        "/",
    ) == temporary_executable.resolve().as_posix()


# ========================================
# CACHE REUSE
# ========================================


def test_repeated_request_reuses_cached_icon(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    path = str(temporary_executable)

    size = QSize(64, 64)

    first = icon_provider.get_icon(path, size)

    second = icon_provider.get_icon(path, size)

    assert not first.isNull()
    assert not second.isNull()

    assert first.toImage() == second.toImage()

    assert icon_provider.cache_size == 1

    assert len(fake_native_provider.calls) == 1


def test_different_sizes_have_independent_cache_entries(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    path = str(temporary_executable)

    icon_provider.get_icon(
        path,
        QSize(32, 32),
    )

    icon_provider.get_icon(
        path,
        QSize(64, 64),
    )

    assert icon_provider.cache_size == 2

    assert len(fake_native_provider.calls) == 2


def test_different_files_have_independent_cache_entries(
    icon_provider,
    fake_native_provider,
    tmp_path,
):
    first = tmp_path / "First.exe"
    second = tmp_path / "Second.exe"

    first.write_bytes(b"first")
    second.write_bytes(b"second")

    for executable in (first, second):

        icon_provider.get_icon(
            str(executable),
            QSize(64, 64),
        )

    assert icon_provider.cache_size == 2

    assert len(fake_native_provider.calls) == 2


def test_returned_pixmap_cannot_modify_cached_icon(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    path = str(temporary_executable)

    first = icon_provider.get_icon(
        path,
        QSize(64, 64),
    )

    original = first.toImage()

    first.fill(
        QColor("#FFFFFF")
    )

    second = icon_provider.get_icon(
        path,
        QSize(64, 64),
    )

    assert second.toImage() == original

    assert second.toImage() != first.toImage()

    assert len(fake_native_provider.calls) == 1


def test_modified_file_invalidates_cached_icon(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    path = str(temporary_executable)

    size = QSize(64, 64)

    icon_provider.get_icon(path, size)

    assert len(fake_native_provider.calls) == 1

    temporary_executable.write_bytes(
        b"Updated POIDE executable fixture with new size"
    )

    icon_provider.get_icon(path, size)

    assert len(fake_native_provider.calls) == 2


def test_clear_cache(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    icon_provider.get_icon(
        str(temporary_executable),
        QSize(64, 64),
    )

    assert icon_provider.cache_size == 1

    icon_provider.clear_cache()

    assert icon_provider.cache_size == 0


def test_cache_clear_is_idempotent(icon_provider):
    icon_provider.clear_cache()

    icon_provider.clear_cache()

    assert icon_provider.cache_size == 0


def test_request_after_cache_clear_extracts_again(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    path = str(temporary_executable)

    size = QSize(64, 64)

    icon_provider.get_icon(path, size)

    icon_provider.clear_cache()

    icon_provider.get_icon(path, size)

    assert icon_provider.cache_size == 1

    assert len(fake_native_provider.calls) == 2


# ========================================
# LEAST RECENTLY USED CACHE POLICY
# ========================================


def test_cache_capacity_is_bounded(
    icon_provider,
    fake_native_provider,
    monkeypatch,
    tmp_path,
):
    monkeypatch.setattr(
        application_icons,
        "MAX_CACHE_ENTRIES",
        3,
    )

    for index in range(6):

        executable = (
            tmp_path / f"Application{index}.exe"
        )

        executable.write_bytes(
            str(index).encode("utf-8")
        )

        icon_provider.get_icon(
            str(executable),
            QSize(64, 64),
        )

        assert icon_provider.cache_size <= 3

    assert icon_provider.cache_size == 3


def test_least_recently_used_icon_is_evicted(
    icon_provider,
    fake_native_provider,
    monkeypatch,
    tmp_path,
):
    monkeypatch.setattr(
        application_icons,
        "MAX_CACHE_ENTRIES",
        3,
    )

    executables = []

    for index in range(4):

        executable = (
            tmp_path / f"Application{index}.exe"
        )

        executable.write_bytes(
            str(index).encode("utf-8")
        )

        executables.append(
            str(executable)
        )

    size = QSize(64, 64)

    # Fill the cache: A, B, C.

    for executable in executables[:3]:
        icon_provider.get_icon(
            executable,
            size,
        )

    assert len(fake_native_provider.calls) == 3

    # Access A again, making B least recently used.

    icon_provider.get_icon(
        executables[0],
        size,
    )

    assert len(fake_native_provider.calls) == 3

    # Add D, which should evict B.

    icon_provider.get_icon(
        executables[3],
        size,
    )

    assert icon_provider.cache_size == 3

    assert len(fake_native_provider.calls) == 4

    # A should still be cached.

    icon_provider.get_icon(
        executables[0],
        size,
    )

    assert len(fake_native_provider.calls) == 4

    # B should require another extraction.

    icon_provider.get_icon(
        executables[1],
        size,
    )

    assert len(fake_native_provider.calls) == 5

    assert icon_provider.cache_size == 3


# ========================================
# FALLBACK BEHAVIOR
# ========================================


def test_missing_executable_uses_fallback(
    icon_provider,
    fake_native_provider,
    tmp_path,
):
    path = tmp_path / "missing.exe"

    pixmap = icon_provider.get_icon(
        str(path),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0

    assert fake_native_provider.calls == []


def test_unsupported_file_extension_uses_fallback(
    icon_provider,
    fake_native_provider,
    tmp_path,
):
    path = tmp_path / "document.txt"

    path.write_text(
        "POIDE Deck",
        encoding="utf-8",
    )

    pixmap = icon_provider.get_icon(
        str(path),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0

    assert fake_native_provider.calls == []


def test_directory_with_executable_extension_uses_fallback(
    icon_provider,
    fake_native_provider,
    tmp_path,
):
    path = tmp_path / "directory.exe"

    path.mkdir()

    pixmap = icon_provider.get_icon(
        str(path),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0

    assert fake_native_provider.calls == []


@pytest.mark.parametrize(
    "path",
    [
        "\\\\server\\share\\application.exe",
        "//server/share/application.exe",
    ],
)
def test_network_paths_are_not_extracted(
    icon_provider,
    fake_native_provider,
    path,
):
    pixmap = icon_provider.get_icon(
        path,
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0

    assert fake_native_provider.calls == []


@pytest.mark.parametrize(
    "path",
    [
        "",
        "   ",
        "subdirectory/application.exe",
    ],
)
def test_invalid_paths_use_fallback(
    icon_provider,
    fake_native_provider,
    path,
):
    pixmap = icon_provider.get_icon(
        path,
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0

    assert fake_native_provider.calls == []


def test_null_native_icon_uses_fallback(
    icon_provider,
    fake_native_provider,
    monkeypatch,
    temporary_executable,
):
    monkeypatch.setattr(
        fake_native_provider,
        "icon",
        lambda file_info: QIcon(),
    )

    pixmap = icon_provider.get_icon(
        str(temporary_executable),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0


def test_native_extraction_error_uses_fallback(
    icon_provider,
    fake_native_provider,
    monkeypatch,
    temporary_executable,
):
    def raise_error(file_info):
        raise RuntimeError(
            "Simulated extraction failure"
        )

    monkeypatch.setattr(
        fake_native_provider,
        "icon",
        raise_error,
    )

    pixmap = icon_provider.get_icon(
        str(temporary_executable),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0


# ========================================
# QML IMAGE PROVIDER CONTRACT
# ========================================


@pytest.mark.parametrize(
    "identifier",
    [
        "invalid-token",
        "zz",
        "ff",
        "a",
        "",
    ],
)
def test_invalid_identifiers_use_fallback(
    icon_provider,
    identifier,
):
    pixmap = icon_provider.requestPixmap(
        identifier,
        QSize(),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 0


def test_request_pixmap_accepts_generated_identifier(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    source = application_icon_source(
        str(temporary_executable)
    )

    identifier = source.rsplit(
        "/",
        1,
    )[-1]

    pixmap = icon_provider.requestPixmap(
        identifier,
        QSize(),
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert icon_provider.cache_size == 1

    assert len(fake_native_provider.calls) == 1


def test_request_pixmap_reports_output_dimensions(
    icon_provider,
    fake_native_provider,
    temporary_executable,
):
    source = application_icon_source(
        str(temporary_executable)
    )

    identifier = source.rsplit(
        "/",
        1,
    )[-1]

    output_size = QSize()

    pixmap = icon_provider.requestPixmap(
        identifier,
        output_size,
        QSize(64, 64),
    )

    assert output_size.width() == pixmap.width()

    assert output_size.height() == pixmap.height()


# ========================================
# REAL NATIVE ICON EXTRACTION
# ========================================


def test_real_executable_icon(
    icon_provider,
    executable_path,
):
    pixmap = icon_provider.get_icon(
        executable_path,
        QSize(64, 64),
    )

    assert not pixmap.isNull()

    assert pixmap.width() > 0

    assert pixmap.height() > 0

    assert icon_provider.cache_size == 1


def test_real_executable_icon_cache(
    icon_provider,
    executable_path,
):
    first = icon_provider.get_icon(
        executable_path,
        QSize(64, 64),
    )

    second = icon_provider.get_icon(
        executable_path,
        QSize(64, 64),
    )

    assert not first.isNull()

    assert not second.isNull()

    assert first.toImage() == second.toImage()

    assert icon_provider.cache_size == 1