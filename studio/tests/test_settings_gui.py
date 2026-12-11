"""QML integration tests for application preferences."""

from pathlib import Path
from unittest.mock import patch

import pytest

from PySide6.QtCore import (
    QObject,
    QUrl,
    QMetaObject,
    QEvent,
    QCoreApplication,
)

from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtTest import QTest

from poide_studio.application_settings import ApplicationSettings

from poide_studio.application_settings_service import (
    ApplicationSettingsService,
    SettingsSaveError,
)

from poide_studio.controllers.settings_controller import (
    SettingsController,
)

from poide_studio.controllers.studio_controller import (
    StudioController,
)

from poide_studio.application_icons import (
    PROVIDER_ID,
    ApplicationIconProvider,
)


QML_ROOT = (
    Path(__file__).resolve().parents[1]
    / "poide_studio"
    / "qml"
)


class FakeStartupService:
    available = True

    def __init__(self):
        self.registered = False
        self.operations = []

    def is_registered(self):
        return self.registered

    def set_enabled(self, enabled):
        self.registered = enabled
        self.operations.append(enabled)


def settle():
    QCoreApplication.processEvents()
    QTest.qWait(50)
    QCoreApplication.processEvents()


@pytest.fixture
def gui(qt_app, tmp_path):

    previous_policy = qt_app.quitOnLastWindowClosed()

    qt_app.setQuitOnLastWindowClosed(False)

    engine = QQmlApplicationEngine()

    storage = ApplicationSettingsService(
        tmp_path / "settings.json"
    )

    startup = FakeStartupService()

    settings = SettingsController(
        parent=engine,
        service=storage,
        startup_service=startup,
    )

    studio = StudioController(parent=engine)

    engine.rootContext().setContextProperty(
        "studioController",
        studio,
    )

    engine.rootContext().setContextProperty(
        "settingsController",
        settings,
    )

    engine.addImageProvider(
        PROVIDER_ID,
        ApplicationIconProvider(),
    )

    engine.load(
        QUrl.fromLocalFile(str(QML_ROOT / "Main.qml"))
    )

    assert engine.rootObjects(), "Main.qml failed to load"

    window = engine.rootObjects()[0]

    def find(name):
        result = window.findChild(QObject, name)

        assert result is not None, name

        return result

    dialog = find("settingsDialog")

    try:
        settle()

        yield {
            "window": window,
            "dialog": dialog,
            "studio": studio,
            "settings": settings,
            "storage": storage,
            "startup": startup,
            "find": find,
        }

    finally:
        dialog.close()
        window.hide()

        studio._shutdown_device()

        engine.deleteLater()

        QCoreApplication.sendPostedEvents(
            None,
            QEvent.Type.DeferredDelete,
        )

        qt_app.processEvents()

        qt_app.setQuitOnLastWindowClosed(previous_policy)


def invoke(item, method):
    assert QMetaObject.invokeMethod(item, method)

    settle()


def open_settings(gui):
    invoke(gui["window"], "requestApplicationSettings")

    assert gui["dialog"].property("visible")


def control(gui, name):
    return gui["find"](name)


def checked(gui, name):
    return control(gui, name).property("checked")


def set_checked(gui, name, value):
    assert control(gui, name).setProperty("checked", value)

    settle()


def set_mode(gui, index):
    assert control(
        gui,
        "settingsProfileMode",
    ).setProperty("currentIndex", index)

    settle()


@pytest.mark.parametrize(
    "name,field",
    [
        ("settingsStartWithWindows", "start_with_windows"),
        ("settingsStartInBackground", "start_in_background"),
        ("settingsAutoConnect", "auto_connect"),
        ("settingsAutoReconnect", "auto_reconnect"),
    ],
)
def test_preferences_loaded(gui, name, field):

    assert gui["settings"].updateSettings({field: True})

    open_settings(gui)

    assert checked(gui, name) is True


def test_settings_toolbar_available(gui):

    button = control(gui, "studioSettingsButton")

    assert button.property("enabled")
    assert button.property("visible")


def test_toolbar_opens_settings(gui):

    button = control(gui, "studioSettingsButton")

    invoke(button, "clicked")

    assert gui["dialog"].property("visible")


def test_dialog_initially_closed(gui):

    assert not gui["dialog"].property("visible")


def test_draft_does_not_modify_settings(gui):

    original = gui["settings"].settings

    open_settings(gui)

    set_checked(gui, "settingsAutoConnect", True)

    assert gui["settings"].settings == original

    assert gui["storage"].load() == original


def test_cancel_discards_draft(gui):

    open_settings(gui)

    set_checked(gui, "settingsAutoConnect", True)

    invoke(control(gui, "settingsCancel"), "clicked")

    assert not gui["dialog"].property("visible")
    assert not gui["settings"].settings.auto_connect

    open_settings(gui)

    assert not checked(gui, "settingsAutoConnect")


def test_save_persists_preferences(gui):

    open_settings(gui)

    set_checked(gui, "settingsAutoConnect", True)
    set_checked(gui, "settingsAutoReconnect", True)

    invoke(control(gui, "settingsSave"), "clicked")

    assert not gui["dialog"].property("visible")

    settings = gui["storage"].load()

    assert settings.auto_connect
    assert settings.auto_reconnect


def test_windows_startup_saved_through_gui(gui):

    open_settings(gui)

    set_checked(gui, "settingsStartWithWindows", True)

    assert not gui["startup"].registered

    invoke(control(gui, "settingsSave"), "clicked")

    assert gui["startup"].registered
    assert gui["storage"].load().start_with_windows


@pytest.mark.parametrize(
    "mode,index",
    [
        ("empty", 0),
        ("last", 1),
        ("default", 2),
    ],
)
def test_profile_mode_loaded(gui, tmp_path, mode, index):

    profile = tmp_path / "Default.json"
    profile.write_text("{}", encoding="utf-8")

    assert gui["settings"].updateSettings({
        "profile_mode": mode,
        "default_profile_path": str(profile),
    })

    open_settings(gui)

    assert control(
        gui,
        "settingsProfileMode",
    ).property("currentIndex") == index


@pytest.mark.parametrize(
    "index,enabled",
    [
        (0, False),
        (1, False),
        (2, True),
    ],
)
def test_default_profile_browse_availability(gui, index, enabled):

    open_settings(gui)

    set_mode(gui, index)

    assert control(
        gui,
        "settingsBrowseProfile",
    ).property("enabled") == enabled


def test_default_mode_requires_profile_path(gui):

    open_settings(gui)

    set_mode(gui, 2)

    invoke(control(gui, "settingsSave"), "clicked")

    assert gui["dialog"].property("visible")

    assert gui["settings"].settings.profile_mode == "empty"

    assert "Select a default JSON profile" in gui[
        "dialog"
    ].property("feedbackMessage")


def test_default_profile_path_loaded(gui, tmp_path):

    profile = tmp_path / "Default Profile.json"
    profile.write_text("{}", encoding="utf-8")

    assert gui["settings"].updateSettings({
        "profile_mode": "default",
        "default_profile_path": str(profile),
    })

    open_settings(gui)

    assert control(
        gui,
        "settingsDefaultProfilePath",
    ).property("text") == str(profile)


def test_startup_profile_change_preserves_active_profile(gui, tmp_path):

    original_path = gui["studio"].profilePath
    original_name = gui["studio"].profileName
    original_dirty = gui["studio"].isDirty

    profile = tmp_path / "Default.json"
    profile.write_text("{}", encoding="utf-8")

    open_settings(gui)

    set_mode(gui, 2)

    assert gui["dialog"].setProperty(
        "selectedProfilePath",
        str(profile),
    )

    invoke(control(gui, "settingsSave"), "clicked")

    assert gui["storage"].load().default_profile_path == str(profile)

    assert gui["studio"].profilePath == original_path
    assert gui["studio"].profileName == original_name
    assert gui["studio"].isDirty == original_dirty


def test_reset_defaults_remains_staged(gui):

    assert gui["settings"].updateSettings({
        "auto_connect": True,
        "preferred_port": "COM5",
        "preferred_device_id": "10C4:EA60:0001",
    })

    original = gui["settings"].settings

    open_settings(gui)

    invoke(control(gui, "settingsRestoreDefaults"), "clicked")

    assert not checked(gui, "settingsAutoConnect")
    assert gui["dialog"].property("resetRequested")

    assert gui["settings"].settings == original
    assert gui["storage"].load() == original


def test_cancel_reset_preserves_preferences(gui):

    assert gui["settings"].updateSettings({
        "auto_connect": True,
        "preferred_port": "COM5",
    })

    original = gui["settings"].settings

    open_settings(gui)

    invoke(control(gui, "settingsRestoreDefaults"), "clicked")
    invoke(control(gui, "settingsCancel"), "clicked")

    assert gui["settings"].settings == original
    assert gui["storage"].load() == original


def test_confirm_reset_persists_defaults(gui):

    assert gui["settings"].updateSettings({
        "start_with_windows": True,
        "auto_connect": True,
        "auto_reconnect": True,
        "preferred_port": "COM5",
        "preferred_device_id": "10C4:EA60:0001",
        "profile_mode": "last",
        "last_profile_path": "Previous.json",
    })

    open_settings(gui)

    invoke(control(gui, "settingsRestoreDefaults"), "clicked")
    invoke(control(gui, "settingsSave"), "clicked")

    assert gui["settings"].settings == ApplicationSettings()
    assert gui["storage"].load() == ApplicationSettings()
    assert not gui["startup"].registered


def test_failed_save_keeps_dialog_open(gui):

    open_settings(gui)

    set_checked(gui, "settingsAutoConnect", True)

    with patch.object(
        gui["storage"],
        "save",
        side_effect=SettingsSaveError("Simulated storage failure"),
    ):
        invoke(control(gui, "settingsSave"), "clicked")

    assert gui["dialog"].property("visible")
    assert not gui["settings"].settings.auto_connect

    assert "Simulated storage failure" in gui[
        "dialog"
    ].property("feedbackMessage")


def test_failed_save_can_be_retried(gui):

    open_settings(gui)

    set_checked(gui, "settingsAutoConnect", True)

    with patch.object(
        gui["storage"],
        "save",
        side_effect=SettingsSaveError("Simulated storage failure"),
    ):
        invoke(control(gui, "settingsSave"), "clicked")

    invoke(control(gui, "settingsSave"), "clicked")

    assert not gui["dialog"].property("visible")
    assert gui["storage"].load().auto_connect


def test_window_close_blocked_while_settings_open(gui):

    open_settings(gui)

    gui["window"].close()

    settle()

    assert gui["window"].isVisible()
    assert gui["dialog"].property("visible")


def test_explicit_exit_blocked_while_settings_open(gui):

    open_settings(gui)

    invoke(gui["window"], "requestApplicationExit")

    assert gui["window"].isVisible()
    assert gui["dialog"].property("visible")


def test_regular_save_preserves_remembered_device(gui):

    assert gui["settings"].updateSettings({
        "preferred_port": "COM5",
        "preferred_device_id": "10C4:EA60:0001",
        "last_profile_path": "Previous.json",
    })

    open_settings(gui)

    set_checked(gui, "settingsAutoConnect", True)

    invoke(control(gui, "settingsSave"), "clicked")

    settings = gui["storage"].load()

    assert settings.preferred_port == "COM5"
    assert settings.preferred_device_id == "10C4:EA60:0001"
    assert settings.last_profile_path == "Previous.json"
