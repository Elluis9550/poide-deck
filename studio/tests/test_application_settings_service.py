"""Application settings persistence tests."""

import json

from dataclasses import asdict, replace
from unittest.mock import patch

import pytest

from poide_studio.application_settings import ApplicationSettings

from poide_studio.application_settings_service import (
    ApplicationSettingsService,
    SettingsLoadError,
    SettingsSaveError,
)


@pytest.fixture
def storage(tmp_path):
    path = tmp_path / "preferences" / "settings.json"

    return ApplicationSettingsService(path), path


def test_missing_file_returns_defaults(storage):
    service, path = storage

    assert service.load() == ApplicationSettings()
    assert not path.exists()


def test_save_creates_settings_file(storage):
    service, path = storage

    service.save(ApplicationSettings())

    assert path.is_file()


def test_complete_round_trip(storage):
    service, path = storage

    settings = ApplicationSettings(
        start_with_windows=True,
        start_in_background=True,
        auto_connect=True,
        auto_reconnect=True,
        preferred_port="COM5",
        preferred_device_id="10C4:EA60:0001",
        profile_mode="default",
        default_profile_path=r"C:\Profiles\Default.json",
        last_profile_path=r"C:\Profiles\Last.json",
    )

    service.save(settings)

    assert ApplicationSettingsService(path).load() == settings


def test_json_document_matches_model(storage):
    service, path = storage

    settings = ApplicationSettings(auto_connect=True)

    service.save(settings)

    document = json.loads(path.read_text(encoding="utf-8"))

    assert document == asdict(settings)


def test_existing_settings_replaced(storage):
    service, path = storage

    original = ApplicationSettings(preferred_port="COM5")

    service.save(original)

    updated = replace(original, preferred_port="COM12")

    service.save(updated)

    assert service.load() == updated


def test_unicode_paths_preserved(storage):
    service, _ = storage

    settings = ApplicationSettings(
        last_profile_path=r"C:\Perfiles\Configuración.json",
    )

    service.save(settings)

    assert service.load() == settings


def test_legacy_document_supported(storage):
    service, path = storage

    path.parent.mkdir(parents=True)

    path.write_text(
        '{"schema_version": 1, "preferred_port": "COM5"}',
        encoding="utf-8",
    )

    settings = service.load()

    assert settings.preferred_port == "COM5"
    assert settings.preferred_device_id == ""
    assert settings.auto_connect is False


@pytest.mark.parametrize(
    "content",
    [
        "{broken JSON",
        "[]",
        "null",
        "{}",
        '{"schema_version": 99}',
        '{"schema_version": true}',
        '{"schema_version": 1, "auto_connect": "true"}',
        '{"schema_version": 1, "unknown_field": true}',
        '{"schema_version": 1, "auto_connect": true, "auto_connect": false}',
        '{"schema_version": 1, "profile_mode": "default"}',
        '{"schema_version": 1, "preferred_device_id": 123}',
        r'{"schema_version": 1, "preferred_device_id": "invalid\u0000value"}',
    ],
)
def test_invalid_documents_rejected_and_preserved(storage, content):
    service, path = storage

    path.parent.mkdir(parents=True)

    path.write_text(content, encoding="utf-8")

    with pytest.raises(SettingsLoadError):
        service.load()

    assert path.read_text(encoding="utf-8") == content


@pytest.mark.parametrize("invalid", [None, {}, [], True, "settings"])
def test_invalid_settings_objects_rejected(storage, invalid):
    service, path = storage

    with pytest.raises(SettingsSaveError):
        service.save(invalid)

    assert not path.exists()


def test_failed_atomic_write_preserves_original(storage):
    service, path = storage

    original = ApplicationSettings(auto_connect=True)

    service.save(original)

    original_bytes = path.read_bytes()

    with patch(
        "poide_studio.application_settings_service.os.replace",
        side_effect=OSError("Simulated write failure"),
    ):
        with pytest.raises(SettingsSaveError):
            service.save(ApplicationSettings())

    assert path.read_bytes() == original_bytes
    assert service.load() == original

    assert set(path.parent.iterdir()) == {path}


def test_failed_initial_write_removes_temporary_file(storage):
    service, path = storage

    with patch(
        "poide_studio.application_settings_service.os.replace",
        side_effect=OSError("Simulated write failure"),
    ):
        with pytest.raises(SettingsSaveError):
            service.save(ApplicationSettings())

    assert not path.exists()
    assert not list(path.parent.glob(".settings-*.tmp"))


def test_successful_write_leaves_only_settings_file(storage):
    service, path = storage

    service.save(ApplicationSettings())

    assert set(path.parent.iterdir()) == {path}


def test_recovery_after_malformed_document(storage):
    service, path = storage

    path.parent.mkdir(parents=True)
    path.write_text("{broken", encoding="utf-8")

    with pytest.raises(SettingsLoadError):
        service.load()

    service.save(ApplicationSettings())

    assert service.load() == ApplicationSettings()


def test_directory_creation_failure(tmp_path):
    parent = tmp_path / "invalid"
    parent.write_text("Not a directory", encoding="utf-8")

    service = ApplicationSettingsService(parent / "settings.json")

    with pytest.raises(SettingsSaveError):
        service.save(ApplicationSettings())
