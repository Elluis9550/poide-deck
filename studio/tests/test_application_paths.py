"""Tests for centralized Studio application data paths."""

from unittest.mock import patch

import pytest

from PySide6.QtCore import QStandardPaths

from poide_studio.application_paths import (
    application_data_directory,
    application_settings_path,
)


@pytest.fixture
def data_directory(tmp_path):
    """Redirect application data into an isolated directory."""

    target = tmp_path / "POIDE" / "POIDE Deck Studio"

    with patch(
        "poide_studio.application_paths.QStandardPaths.writableLocation",
        return_value=str(target),
    ) as resolver:

        yield target, resolver


def test_application_data_directory_created(data_directory):
    target, _ = data_directory

    assert not target.exists()

    result = application_data_directory()

    assert result == target.resolve()
    assert result.is_dir()


def test_application_data_directory_is_absolute(data_directory):
    result = application_data_directory()

    assert result.is_absolute()


def test_application_data_directory_resolution(data_directory):
    _, resolver = data_directory

    application_data_directory()

    resolver.assert_called_once_with(
        QStandardPaths.StandardLocation.AppLocalDataLocation
    )


def test_repeated_directory_resolution(data_directory):
    first = application_data_directory()
    second = application_data_directory()

    assert first == second
    assert second.is_dir()


def test_existing_directory_preserved(data_directory):
    target, _ = data_directory

    target.mkdir(parents=True)

    existing = target / "existing.txt"
    existing.write_text("preserved", encoding="utf-8")

    assert application_data_directory() == target.resolve()

    assert existing.read_text(encoding="utf-8") == "preserved"


def test_application_settings_path(data_directory):
    target, _ = data_directory

    result = application_settings_path()

    assert result == target.resolve() / "settings.json"
    assert result.parent.is_dir()


def test_settings_path_does_not_create_file(data_directory):
    result = application_settings_path()

    assert not result.exists()


def test_unavailable_application_data_location():
    with patch(
        "poide_studio.application_paths.QStandardPaths.writableLocation",
        return_value="",
    ):
        with pytest.raises(
            RuntimeError,
            match="Application data directory unavailable",
        ):
            application_data_directory()


def test_directory_creation_failure(data_directory):
    target, _ = data_directory

    target.parent.mkdir(parents=True)

    target.write_text("Not a directory", encoding="utf-8")

    with pytest.raises(OSError):
        application_data_directory()

    assert target.read_text(encoding="utf-8") == "Not a directory"
