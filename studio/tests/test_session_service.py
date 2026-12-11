"""Tests for profile session persistence and startup recovery."""

from pathlib import Path
from unittest.mock import patch

import pytest

from PySide6.QtCore import QObject, Signal, QUrl

from poide_studio.application_settings_service import (
    ApplicationSettingsService,
)

from poide_studio.controllers.settings_controller import (
    SettingsController,
)

from poide_studio.session_service import SessionService


class FakeStartupService:
    available = True

    def is_registered(self):
        return False

    def set_enabled(self, enabled):
        raise AssertionError("Unexpected registry operation")


class FakeStudio(QObject):

    profileChanged = Signal()

    def __init__(self):
        super().__init__()

        self.hasProfileFile = False
        self.isDirty = False
        self.profilePath = ""

        self.opened = []
        self.open_result = {"ok": True}

    def openProfile(self, url):
        self.opened.append(url)

        if self.open_result.get("ok"):
            self.hasProfileFile = True
            self.isDirty = False
            self.profilePath = url.toLocalFile()
            self.profileChanged.emit()

        return self.open_result

    def publish_profile(self, path, *, persistent=True, dirty=False):
        self.profilePath = str(path)
        self.hasProfileFile = persistent
        self.isDirty = dirty

        self.profileChanged.emit()


@pytest.fixture
def session(qt_app, tmp_path):
    storage = ApplicationSettingsService(
        tmp_path / "settings.json"
    )

    settings = SettingsController(
        service=storage,
        startup_service=FakeStartupService(),
    )

    studio = FakeStudio()

    service = SessionService(studio, settings)

    failures = []

    service.recoveryFailed.connect(failures.append)

    return service, studio, settings, storage, failures


@pytest.fixture
def profile(tmp_path):
    target = tmp_path / "Example Profile.json"

    target.write_text("{}", encoding="utf-8")

    return target


def test_empty_startup_mode(session):
    service, studio, _, _, failures = session

    assert service.restoreProfile()
    assert not studio.opened
    assert not failures


def test_empty_mode_ignores_remembered_profile(session, profile):
    service, studio, settings, _, _ = session

    assert settings.updateSettings({
        "last_profile_path": str(profile),
        "default_profile_path": str(profile),
    })

    assert service.restoreProfile()
    assert not studio.opened


def test_last_mode_without_history(session):
    service, studio, settings, _, failures = session

    assert settings.updateSettings({
        "profile_mode": "last",
    })

    assert service.restoreProfile()
    assert not studio.opened
    assert not failures


def test_persistent_profile_remembered(session, profile):
    _, studio, settings, storage, _ = session

    studio.publish_profile(profile)

    assert settings.settings.last_profile_path == str(profile)
    assert storage.load().last_profile_path == str(profile)


def test_temporary_profile_not_remembered(session, profile):
    _, studio, settings, _, _ = session

    studio.publish_profile(
        profile,
        persistent=False,
    )

    assert settings.settings.last_profile_path == ""


def test_dirty_profile_not_remembered(session, profile):
    _, studio, settings, _, _ = session

    studio.publish_profile(
        profile,
        dirty=True,
    )

    assert settings.settings.last_profile_path == ""


def test_empty_profile_path_ignored(session):
    _, studio, settings, _, _ = session

    studio.publish_profile("")

    assert settings.settings.last_profile_path == ""


def test_repeated_profile_does_not_persist_again(session, profile):
    _, studio, settings, _, _ = session

    studio.publish_profile(profile)

    with patch.object(
        settings,
        "updateSettings",
        wraps=settings.updateSettings,
    ) as update:

        studio.publish_profile(profile)

        update.assert_not_called()


def test_new_persistent_profile_replaces_history(
    session, profile, tmp_path
):
    _, studio, settings, storage, _ = session

    studio.publish_profile(profile)

    second = tmp_path / "Second.json"
    second.write_text("{}", encoding="utf-8")

    studio.publish_profile(second)

    assert settings.settings.last_profile_path == str(second)
    assert storage.load().last_profile_path == str(second)


def test_temporary_profile_preserves_existing_history(
    session, profile
):
    _, studio, settings, _, _ = session

    studio.publish_profile(profile)

    studio.publish_profile("", persistent=False)

    assert settings.settings.last_profile_path == str(profile)


def test_dirty_profile_preserves_existing_history(
    session, profile, tmp_path
):
    _, studio, settings, _, _ = session

    studio.publish_profile(profile)

    studio.publish_profile(
        tmp_path / "Unsaved.json",
        dirty=True,
    )

    assert settings.settings.last_profile_path == str(profile)


@pytest.mark.parametrize("mode", ["last", "default"])
def test_startup_profile_restored(session, profile, mode):
    service, studio, settings, _, failures = session

    field = (
        "last_profile_path"
        if mode == "last"
        else "default_profile_path"
    )

    assert settings.updateSettings({
        "profile_mode": mode,
        field: str(profile),
    })

    assert service.restoreProfile()

    assert studio.opened == [
        QUrl.fromLocalFile(str(profile))
    ]

    assert not failures


def test_default_recovery_does_not_replace_history(
    session, profile, tmp_path
):
    service, studio, settings, _, _ = session

    previous = str(tmp_path / "Previous.json")

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
        "last_profile_path": previous,
    })

    assert service.restoreProfile()

    assert settings.settings.last_profile_path == previous


def test_manual_profile_open_preserves_default(
    session, profile, tmp_path
):
    _, studio, settings, _, _ = session

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
    })

    manual = tmp_path / "Manual.json"
    manual.write_text("{}", encoding="utf-8")

    studio.publish_profile(manual)

    assert settings.settings.default_profile_path == str(profile)
    assert settings.settings.last_profile_path == str(manual)


@pytest.mark.parametrize("mode", ["last", "default"])
def test_missing_startup_profile(session, tmp_path, mode):
    service, studio, settings, _, failures = session

    field = (
        "last_profile_path"
        if mode == "last"
        else "default_profile_path"
    )

    assert settings.updateSettings({
        "profile_mode": mode,
        field: str(tmp_path / "Missing.json"),
    })

    assert not service.restoreProfile()
    assert not studio.opened

    assert len(failures) == 1
    assert "not found" in failures[0]


@pytest.mark.parametrize("mode", ["last", "default"])
def test_relative_startup_profile_rejected(session, mode):
    service, studio, settings, _, failures = session

    field = (
        "last_profile_path"
        if mode == "last"
        else "default_profile_path"
    )

    assert settings.updateSettings({
        "profile_mode": mode,
        field: "Relative.json",
    })

    assert not service.restoreProfile()
    assert not studio.opened

    assert failures == [
        "Startup profile path must be absolute."
    ]


def test_startup_profile_directory_rejected(session, tmp_path):
    service, studio, settings, _, failures = session

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(tmp_path),
    })

    assert not service.restoreProfile()
    assert not studio.opened
    assert len(failures) == 1


def test_invalid_profile_reports_controller_error(session, profile):
    service, studio, settings, _, failures = session

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
    })

    studio.open_result = {
        "ok": False,
        "message": "Invalid JSON profile",
    }

    assert not service.restoreProfile()

    assert failures == ["Invalid JSON profile"]


def test_profile_open_failure_without_message(session, profile):
    service, studio, settings, _, failures = session

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
    })

    studio.open_result = {"ok": False}

    assert not service.restoreProfile()

    assert failures == [
        "Unable to open startup profile."
    ]


def test_tracking_recovers_after_failed_restoration(
    session, profile, tmp_path
):
    service, studio, settings, _, _ = session

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
    })

    studio.open_result = {"ok": False}

    assert not service.restoreProfile()

    manual = tmp_path / "Manual.json"
    manual.write_text("{}", encoding="utf-8")

    studio.publish_profile(manual)

    assert settings.settings.last_profile_path == str(manual)


def test_tracking_recovers_after_successful_restoration(
    session, profile, tmp_path
):
    service, studio, settings, _, _ = session

    assert settings.updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
    })

    assert service.restoreProfile()

    manual = tmp_path / "Manual.json"
    manual.write_text("{}", encoding="utf-8")

    studio.publish_profile(manual)

    assert settings.settings.last_profile_path == str(manual)


def test_failed_history_persistence_preserves_active_profile(
    session, profile
):
    _, studio, settings, _, _ = session

    with patch.object(
        settings,
        "updateSettings",
        return_value=False,
    ):
        studio.publish_profile(profile)

    assert studio.profilePath == str(profile)
    assert studio.hasProfileFile
    assert settings.settings.last_profile_path == ""
