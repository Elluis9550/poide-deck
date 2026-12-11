"""Application settings controller tests."""

from unittest.mock import patch

import pytest

from PySide6.QtCore import QUrl

from poide_studio.application_settings import ApplicationSettings

from poide_studio.application_settings_service import (
    ApplicationSettingsService,
    SettingsSaveError,
)

from poide_studio.controllers.settings_controller import (
    SettingsController,
)

from poide_studio.windows_startup_service import StartupError


class FakeStartupService:
    available = True

    def __init__(self):
        self.registered = False
        self.fail = False
        self.operations = []

    def is_registered(self):
        return self.registered

    def set_enabled(self, enabled):
        if self.fail:
            raise StartupError("Simulated registry failure")

        self.registered = enabled
        self.operations.append(enabled)


@pytest.fixture
def context(qt_app, tmp_path):
    path = tmp_path / "settings.json"

    storage = ApplicationSettingsService(path)
    startup = FakeStartupService()

    controller = SettingsController(
        service=storage,
        startup_service=startup,
    )

    return controller, storage, startup, path


def test_initial_settings(context):
    controller, _, _, path = context

    assert controller.settings == ApplicationSettings()
    assert controller.error == ""
    assert not path.exists()


def test_valid_update_persisted(context):
    controller, storage, _, _ = context

    assert controller.updateSettings({
        "auto_connect": True,
        "preferred_port": "COM5",
    })

    assert controller.settings.auto_connect
    assert storage.load() == controller.settings


def test_settings_notification(context):
    controller, _, _, _ = context

    events = []

    controller.settingsChanged.connect(
        lambda: events.append("changed")
    )

    assert controller.updateSettings({"auto_connect": True})
    assert events == ["changed"]


def test_redundant_update_does_not_notify(context):
    controller, _, _, path = context

    events = []

    controller.settingsChanged.connect(
        lambda: events.append("changed")
    )

    assert controller.updateSettings({"auto_connect": False})

    assert not events
    assert not path.exists()


def test_external_snapshot_mutation_isolated(context):
    controller, _, _, _ = context

    values = controller.values
    values["auto_connect"] = True

    assert not controller.settings.auto_connect


@pytest.mark.parametrize(
    "changes",
    [
        {"auto_connect": "true"},
        {"auto_reconnect": 1},
        {"profile_mode": "invalid"},
        {"profile_mode": "default"},
        {"schema_version": 1},
        {"unknown_field": True},
        {"preferred_device_id": None},
    ],
)
def test_invalid_updates_rejected(context, changes):
    controller, _, _, path = context

    original = controller.settings

    assert not controller.updateSettings(changes)
    assert controller.settings == original
    assert controller.error
    assert not path.exists()


def test_error_notification(context):
    controller, _, _, _ = context

    events = []

    controller.errorChanged.connect(
        lambda: events.append(controller.error)
    )

    assert not controller.updateSettings({"auto_connect": 1})
    assert len(events) == 1
    assert events[0]


def test_successful_update_clears_error(context):
    controller, _, _, _ = context

    assert not controller.updateSettings({"auto_connect": 1})
    assert controller.error

    assert controller.updateSettings({"auto_connect": True})

    assert controller.error == ""


def test_failed_save_preserves_active_settings(context):
    controller, storage, _, _ = context

    assert controller.updateSettings({"auto_connect": True})

    original = controller.settings

    with patch.object(
        storage,
        "save",
        side_effect=SettingsSaveError("Simulated failure"),
    ):
        assert not controller.updateSettings({
            "auto_connect": False,
        })

    assert controller.settings == original
    assert storage.load() == original
    assert controller.error


def test_settings_recovered_across_instances(context):
    controller, storage, startup, _ = context

    assert controller.updateSettings({
        "auto_connect": True,
    })

    second = SettingsController(
        service=storage,
        startup_service=startup,
    )

    assert second.settings == controller.settings


def test_malformed_initial_settings_preserved(context):
    _, storage, startup, path = context

    path.write_text("{broken", encoding="utf-8")

    controller = SettingsController(
        service=storage,
        startup_service=startup,
    )

    assert controller.settings == ApplicationSettings()
    assert controller.error

    assert path.read_text(encoding="utf-8") == "{broken"


def test_failed_reload_preserves_active_settings(context):
    controller, _, _, path = context

    assert controller.updateSettings({"auto_connect": True})

    original = controller.settings

    path.write_text("{broken", encoding="utf-8")

    assert not controller.reload()
    assert controller.settings == original

    assert path.read_text(encoding="utf-8") == "{broken"


def test_reload_recovers_external_update(context):
    controller, storage, _, _ = context

    updated = ApplicationSettings(auto_reconnect=True)

    storage.save(updated)

    assert controller.reload()
    assert controller.settings == updated


def test_windows_startup_enabled(context):
    controller, storage, startup, _ = context

    assert controller.startupAvailable

    assert controller.updateSettings({
        "start_with_windows": True,
    })

    assert startup.registered
    assert storage.load().start_with_windows


def test_windows_startup_disabled(context):
    controller, storage, startup, _ = context

    assert controller.updateSettings({
        "start_with_windows": True,
    })

    assert controller.updateSettings({
        "start_with_windows": False,
    })

    assert not startup.registered
    assert not storage.load().start_with_windows


def test_unrelated_updates_do_not_change_startup(context):
    controller, _, startup, _ = context

    assert controller.updateSettings({
        "start_with_windows": True,
    })

    assert controller.updateSettings({"auto_connect": True})

    assert startup.operations == [True]


def test_registry_failure_preserves_settings(context):
    controller, _, startup, path = context

    startup.fail = True

    assert not controller.updateSettings({
        "start_with_windows": True,
    })

    assert not controller.settings.start_with_windows
    assert not startup.registered
    assert not path.exists()


def test_persistence_failure_rolls_back_startup(context):
    controller, storage, startup, _ = context

    with patch.object(
        storage,
        "save",
        side_effect=SettingsSaveError("Simulated failure"),
    ):
        assert not controller.updateSettings({
            "start_with_windows": True,
        })

    assert startup.operations == [True, False]

    assert not startup.registered
    assert not controller.settings.start_with_windows


def test_disabled_startup_rollback(context):
    controller, storage, startup, _ = context

    assert controller.updateSettings({
        "start_with_windows": True,
    })

    with patch.object(
        storage,
        "save",
        side_effect=SettingsSaveError("Simulated failure"),
    ):
        assert not controller.updateSettings({
            "start_with_windows": False,
        })

    assert startup.registered
    assert controller.settings.start_with_windows


def test_unsupported_startup_platform(context):
    controller, _, startup, _ = context

    startup.available = False

    assert not controller.startupAvailable

    assert not controller.updateSettings({
        "start_with_windows": True,
    })

    assert controller.error


def test_reset_settings(context):
    controller, storage, startup, _ = context

    assert controller.updateSettings({
        "start_with_windows": True,
        "auto_connect": True,
        "preferred_port": "COM5",
    })

    assert controller.resetSettings()

    assert controller.settings == ApplicationSettings()
    assert storage.load() == ApplicationSettings()
    assert not startup.registered


def test_failed_reset_preserves_settings(context):
    controller, storage, _, _ = context

    assert controller.updateSettings({"auto_connect": True})

    original = controller.settings

    with patch.object(
        storage,
        "save",
        side_effect=SettingsSaveError("Simulated failure"),
    ):
        assert not controller.resetSettings()

    assert controller.settings == original
    assert storage.load() == original


@pytest.mark.parametrize(
    "filename",
    [
        "Profile.json",
        "Profile with spaces.json",
        "Profile.JSON",
        "Configuración.json",
    ],
)
def test_valid_profile_url(context, tmp_path, filename):
    controller, _, _, settings_path = context

    profile = tmp_path / filename
    profile.write_text("{}", encoding="utf-8")

    original = controller.settings

    result = controller.profilePathFromUrl(
        QUrl.fromLocalFile(str(profile))
    )

    assert result == str(profile.resolve())
    assert controller.settings == original
    assert not settings_path.exists()
    assert profile.read_text(encoding="utf-8") == "{}"


@pytest.mark.parametrize(
    "value",
    [
        "",
        "https://example.com/profile.json",
        "file:relative.json",
    ],
)
def test_invalid_profile_urls(context, value):
    controller, _, _, _ = context

    assert controller.profilePathFromUrl(QUrl(value)) == ""


def test_missing_profile_rejected(context, tmp_path):
    controller, _, _, _ = context

    url = QUrl.fromLocalFile(
        str(tmp_path / "Missing.json")
    )

    assert controller.profilePathFromUrl(url) == ""


def test_non_json_file_rejected(context, tmp_path):
    controller, _, _, _ = context

    target = tmp_path / "Profile.txt"
    target.write_text("Example", encoding="utf-8")

    assert controller.profilePathFromUrl(
        QUrl.fromLocalFile(str(target))
    ) == ""


def test_directory_rejected(context, tmp_path):
    controller, _, _, _ = context

    assert controller.profilePathFromUrl(
        QUrl.fromLocalFile(str(tmp_path))
    ) == ""
