"""Persistent profile management and QML workflow tests."""

import json

from pathlib import Path
from unittest.mock import patch

import pytest

from PySide6.QtCore import (
    QObject,
    QUrl,
    QEvent,
    QCoreApplication,
)

from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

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


# ========================================
# SHARED FIXTURES
# ========================================

@pytest.fixture(scope="session")
def profile_qapp():
    app = QApplication.instance()

    if app is None:
        app = QApplication([])

    assert isinstance(app, QApplication)

    return app


@pytest.fixture
def profile_controller(profile_qapp):
    return StudioController()


@pytest.fixture
def profile_window(profile_qapp):
    app = profile_qapp

    previous_quit_policy = (
        app.quitOnLastWindowClosed()
    )

    app.setQuitOnLastWindowClosed(False)

    engine = QQmlApplicationEngine()

    controller = StudioController(parent=engine)

    engine.rootContext().setContextProperty(
        "studioController",
        controller,
    )

    engine.addImageProvider(
        PROVIDER_ID,
        ApplicationIconProvider(),
    )

    engine.load(
        QUrl.fromLocalFile(
            str(QML_ROOT / "Main.qml")
        )
    )

    assert engine.rootObjects(), "Main.qml failed to load"

    window = engine.rootObjects()[0]

    def find(name):
        result = window.findChild(QObject, name)

        assert result is not None, name

        return result

    try:
        settle()

        yield {
            "window": window,
            "controller": controller,
            "coordinator": find(
                "profileOperationCoordinator"
            ),
            "unsaved": find(
                "unsavedChangesDialog"
            ),
            "overwrite": find(
                "overwriteConfirmationDialog"
            ),
            "file_dialog": find(
                "profileFileDialog"
            ),
            "error": find(
                "profileOperationErrorDialog"
            ),
        }

    finally:
        window.hide()

        engine.deleteLater()

        QCoreApplication.sendPostedEvents(
            None,
            QEvent.Type.DeferredDelete,
        )

        app.processEvents()

        app.setQuitOnLastWindowClosed(
            previous_quit_policy
        )


# ========================================
# TEST HELPERS
# ========================================

def settle():
    QApplication.processEvents()

    QTest.qWait(350)

    QApplication.processEvents()


def file_url(path):
    return QUrl.fromLocalFile(str(path))


def assign(controller, message="Test action", action_id=1):
    result = controller.assignAction(
        action_id,
        "debug.log",
        {"message": message},
    )

    assert result["ok"], result["message"]


def state(controller):
    return (
        controller.profileName,
        controller.profilePath,
        controller.hasProfileFile,
        controller.isDirty,
        controller.actionSlots,
    )


def write_profile(path, name="Test Profile", **changes):
    data = {
        "schema_version": 1,
        "name": name,
        "bindings": [
            {
                "action_id": 90,
                "action_type": "debug.log",
                "parameters": {
                    "message": "Final slot"
                },
            }
        ],
    }

    data.update(changes)

    path.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8",
    )

    return file_url(path)


def assert_idle(ui):
    coordinator = ui["coordinator"]

    overwrite = ui["overwrite"]

    window = ui["window"]

    assert coordinator.property("phase") == "idle"

    assert not coordinator.property("pending")

    assert not coordinator.property("discardAuthorized")

    assert not overwrite.property("operationPending")

    assert not overwrite.property("replacementApproved")

    assert not window.property("closeAuthorized")

    assert not window.property("closeScheduled")

    assert window.property(
        "pendingOverwriteRequest"
    ) is None


# ========================================
# PROFILE STATE
# ========================================

def test_initial_profile_state(profile_controller):
    controller = profile_controller

    assert controller.profileName == "Default Studio"

    assert controller.profilePath == ""

    assert not controller.hasProfileFile

    assert not controller.isDirty

    assert controller.assignedCount == 0

    assert len(controller.actionSlots) == 90


def test_configuration_service_shares_engine(
    profile_controller,
):
    controller = profile_controller

    assert (
        controller.configuration_service.action_engine
        is controller.action_engine
    )

    assert len(
        controller.action_engine.list_actions()
    ) == 5


def test_dirty_tracking_restores_clean_state(
    profile_controller,
):
    controller = profile_controller

    assign(controller)

    assert controller.isDirty

    assert controller.clearAction(1)["ok"]

    assert not controller.isDirty


def test_invalid_assignment_preserves_profile(
    profile_controller,
):
    controller = profile_controller

    previous = state(controller)

    result = controller.assignAction(
        1,
        "keyboard.hotkey",
        {"keys": ["ctrl", "ctrl"]},
    )

    assert not result["ok"]

    assert state(controller) == previous


def test_save_without_path_requires_destination(
    profile_controller,
):
    controller = profile_controller

    assign(controller)

    previous = state(controller)

    result = controller.saveProfile()

    assert not result["ok"]

    assert result["requiresPath"]

    assert state(controller) == previous


# ========================================
# PROFILE PERSISTENCE
# ========================================

def test_save_as_round_trip(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    path = tmp_path / "Round Trip.json"

    assert controller.newProfile("Development")["ok"]

    assign(controller, "First action", 1)

    assign(controller, "Last action", 90)

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assert path.is_file()

    assert not controller.isDirty

    assert controller.hasProfileFile

    assert controller.newProfile("Empty")["ok"]

    assert controller.openProfile(
        file_url(path)
    )["ok"]

    assert controller.profileName == "Development"

    assert controller.assignedCount == 2

    assert controller.actionSlots[0]["assigned"]

    assert controller.actionSlots[89]["assigned"]

    assert not controller.isDirty


def test_save_updates_associated_file(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    path = tmp_path / "Associated.json"

    assign(controller, "First", 1)

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assign(controller, "Second", 2)

    assert controller.saveProfile()["ok"]

    data = json.loads(
        path.read_text(encoding="utf-8")
    )

    assert len(data["bindings"]) == 2

    assert not controller.isDirty


def test_all_action_types_survive_round_trip(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    executable = (
        Path.home()
        / "nonexistent-poide-test.exe"
    )

    # Use a real Windows executable without launching it.
    import os

    executable = (
        Path(os.environ["WINDIR"])
        / "System32"
        / "cmd.exe"
    )

    assert executable.is_file()

    bindings = [
        (
            "debug.log",
            {"message": "POIDE Deck"},
        ),
        (
            "keyboard.press",
            {"key": "volumeup"},
        ),
        (
            "keyboard.hotkey",
            {"keys": ["ctrl", "shift", "s"]},
        ),
        (
            "application.launch",
            {
                "path": str(executable),
                "args": [],
            },
        ),
        (
            "browser.open",
            {"url": "https://example.com"},
        ),
    ]

    for action_id, (action_type, parameters) in enumerate(
        bindings,
        1,
    ):
        result = controller.assignAction(
            action_id,
            action_type,
            parameters,
        )

        assert result["ok"], result["message"]

    before = controller.actionSlots

    path = tmp_path / "All Actions.json"

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assert controller.newProfile("Empty")["ok"]

    assert controller.openProfile(
        file_url(path)
    )["ok"]

    assert controller.actionSlots == before

    assert controller.assignedCount == 5


def test_unicode_profile_path(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    path = tmp_path / "Configuraci\u00f3n #1 100%.json"

    assign(controller)

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assert controller.newProfile("Empty")["ok"]

    assert controller.openProfile(
        file_url(path)
    )["ok"]

    assert controller.assignedCount == 1

    assert not controller.isDirty


# ========================================
# PROFILE OPERATIONS
# ========================================

@pytest.mark.parametrize(
    "operation",
    ["new", "open", "import"],
)
def test_dirty_profile_protects_replacement(
    profile_controller,
    tmp_path,
    operation,
):
    controller = profile_controller

    target = write_profile(
        tmp_path / "Target.json"
    )

    assign(controller)

    previous = state(controller)

    if operation == "new":
        result = controller.newProfile("Replacement")

    elif operation == "open":
        result = controller.openProfile(target)

    else:
        result = controller.importProfile(target)

    assert not result["ok"]

    assert state(controller) == previous


def test_duplicate_creates_independent_profile(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    original = tmp_path / "Original.json"

    assign(controller)

    assert controller.saveProfileAs(
        file_url(original)
    )["ok"]

    original_bytes = original.read_bytes()

    assert controller.duplicateProfile(
        "Duplicate"
    )["ok"]

    assert controller.assignedCount == 1

    assert controller.profileName == "Duplicate"

    assert not controller.hasProfileFile

    assert controller.isDirty

    assign(controller, "Duplicate-only action", 2)

    assert original.read_bytes() == original_bytes


def test_import_creates_unsaved_copy(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    source = tmp_path / "Source.json"

    target = write_profile(
        source,
        "Imported Profile",
    )

    original = source.read_bytes()

    assert controller.importProfile(target)["ok"]

    assert controller.profileName == "Imported Profile"

    assert controller.actionSlots[89]["assigned"]

    assert not controller.hasProfileFile

    assert controller.isDirty

    assert source.read_bytes() == original


def test_export_preserves_active_profile(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    assign(controller)

    previous = state(controller)

    destination = tmp_path / "Export.json"

    assert controller.exportProfile(
        file_url(destination)
    )["ok"]

    assert destination.is_file()

    assert state(controller) == previous


def test_export_cannot_overwrite_active_file(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    path = tmp_path / "Active.json"

    assign(controller)

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    original = path.read_bytes()

    previous = state(controller)

    result = controller.exportProfile(
        file_url(path),
        True,
    )

    assert not result["ok"]

    assert path.read_bytes() == original

    assert state(controller) == previous


# ========================================
# VALIDATION AND ERROR RECOVERY
# ========================================

@pytest.mark.parametrize(
    "invalid_kind",
    [
        "missing",
        "malformed",
        "schema",
        "action",
        "duplicate_id",
    ],
)
def test_invalid_profile_preserves_active_state(
    profile_controller,
    tmp_path,
    invalid_kind,
):
    controller = profile_controller

    assign(controller)

    previous = state(controller)

    path = tmp_path / "Invalid.json"

    if invalid_kind == "malformed":
        path.write_text(
            "{ invalid JSON",
            encoding="utf-8",
        )

    elif invalid_kind == "schema":
        write_profile(
            path,
            schema_version=999,
        )

    elif invalid_kind == "action":
        write_profile(
            path,
            bindings=[
                {
                    "action_id": 1,
                    "action_type": "invalid.action",
                    "parameters": {},
                }
            ],
        )

    elif invalid_kind == "duplicate_id":
        binding = {
            "action_id": 1,
            "action_type": "debug.log",
            "parameters": {"message": "Duplicate"},
        }

        write_profile(
            path,
            bindings=[binding, binding],
        )

    result = controller.openProfile(
        file_url(path),
        True,
    )

    assert not result["ok"]

    assert state(controller) == previous


@pytest.mark.parametrize(
    "operation",
    ["saveAs", "export"],
)
def test_existing_destination_requires_authorization(
    profile_controller,
    tmp_path,
    operation,
):
    controller = profile_controller

    path = tmp_path / "Existing.json"

    target = write_profile(path)

    original = path.read_bytes()

    assign(controller)

    previous = state(controller)

    method = (
        controller.saveProfileAs
        if operation == "saveAs"
        else controller.exportProfile
    )

    result = method(target, False)

    assert not result["ok"]

    assert result["requiresOverwrite"]

    assert path.read_bytes() == original

    assert state(controller) == previous

    assert method(target, True)["ok"]

    assert path.read_bytes() != original


def test_failed_atomic_save_preserves_file(
    profile_controller,
    tmp_path,
    monkeypatch,
):
    controller = profile_controller

    path = tmp_path / "Atomic.json"

    assign(controller)

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assign(controller, "Unsaved", 2)

    original = path.read_bytes()

    previous = state(controller)

    with patch(
        "poide_core.config_manager.os.replace",
        side_effect=OSError("Simulated write failure"),
    ):
        result = controller.saveProfile()

    assert not result["ok"]

    assert path.read_bytes() == original

    assert state(controller) == previous

    assert not list(tmp_path.glob("*.tmp"))

    assert controller.saveProfile()["ok"]

    assert not controller.isDirty


def test_invalid_save_destination_preserves_state(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    assign(controller)

    previous = state(controller)

    invalid = (
        tmp_path
        / "missing_parent"
        / "Invalid.json"
    )

    result = controller.saveProfileAs(
        file_url(invalid)
    )

    assert not result["ok"]

    assert state(controller) == previous

    assert not invalid.exists()


def test_profile_file_identity(
    profile_controller,
    tmp_path,
):
    controller = profile_controller

    first = tmp_path / "Profile.json"

    second = tmp_path / "Different.json"

    document = (
        '{"schema_version": 1, '
        '"name": "Identity Test", '
        '"bindings": []}'
    )

    first.write_text(document, encoding="utf-8")
    second.write_text(document, encoding="utf-8")


    assert controller.isSameProfileFile(
        file_url(first),
        file_url(first),
    )

    assert not controller.isSameProfileFile(
        file_url(first),
        file_url(second),
    )


# ========================================
# REAL QML INTEGRATION
# ========================================

def test_profile_window_initial_state(profile_window):
    ui = profile_window

    assert ui["window"].isVisible()

    assert_idle(ui)


def test_clean_new_profile_no_confirmation(
    profile_window,
):
    ui = profile_window

    assert ui["window"].applyProfileName(
        "new",
        "New Workspace",
    )

    settle()

    assert (
        ui["controller"].profileName
        == "New Workspace"
    )

    assert not ui["unsaved"].property("visible")

    assert_idle(ui)


@pytest.mark.parametrize(
    "decision",
    ["cancel", "discard", "save"],
)
def test_dirty_new_profile_decisions(
    profile_window,
    tmp_path,
    decision,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    assign(controller, "Original action")

    destination = tmp_path / "Current.json"

    assert controller.saveProfileAs(
        file_url(destination)
    )["ok"]

    assign(controller, "Unsaved action", 2)

    original = destination.read_bytes()

    previous = state(controller)

    assert window.applyProfileName(
        "new",
        "Next Workspace",
    )

    settle()

    assert ui["unsaved"].property("visible")

    assert ui["unsaved"].choose(decision)

    settle()

    if decision == "cancel":
        assert state(controller) == previous

    else:
        assert controller.profileName == "Next Workspace"

        assert controller.assignedCount == 0

    if decision == "save":
        data = json.loads(
            destination.read_text(encoding="utf-8")
        )

        assert len(data["bindings"]) == 2

    else:
        assert destination.read_bytes() == original

    assert_idle(ui)


@pytest.mark.parametrize(
    "operation",
    ["open"],
)
def test_cancel_profile_file_replacement(
    profile_window,
    tmp_path,
    operation,
):
    ui = profile_window

    controller = ui["controller"]

    assign(controller)

    previous = state(controller)

    target = write_profile(
        tmp_path / "Target.json"
    )

    assert ui["window"].applyProfileFile(
        operation,
        target,
    )

    settle()

    assert ui["unsaved"].choose("cancel")

    settle()

    assert state(controller) == previous

    assert_idle(ui)


@pytest.mark.parametrize(
    "decision",
    ["replace", "cancel"],
)
def test_qml_overwrite_confirmation(
    profile_window,
    tmp_path,
    decision,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    path = tmp_path / "Existing.json"

    target = write_profile(path)

    original = path.read_bytes()

    assign(controller)

    previous = state(controller)

    assert window.applyProfileFile(
        "saveAs",
        target,
    )

    settle()

    assert ui["overwrite"].property("visible")

    assert path.read_bytes() == original

    assert ui["overwrite"].choose(decision)

    settle()

    if decision == "cancel":
        assert state(controller) == previous

        assert path.read_bytes() == original

    else:
        assert controller.hasProfileFile

        assert not controller.isDirty

        assert path.read_bytes() != original

    assert_idle(ui)

    assert not window.resolveOverwriteDecision(
        "saveAs",
        target.toString(),
        True,
    )


def test_qml_error_recovery(
    profile_window,
    tmp_path,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    previous = state(controller)

    assert not window.applyProfileFile(
        "open",
        file_url(tmp_path / "Missing.json"),
    )

    settle()

    assert ui["error"].property("visible")

    assert ui["error"].property("title") == (
        "Unable to Open Profile"
    )

    assert state(controller) == previous

    ui["error"].close()

    settle()

    valid = write_profile(
        tmp_path / "Valid.json",
        "Recovered Profile",
    )

    assert window.applyProfileFile(
        "open",
        valid,
    )

    settle()

    assert controller.profileName == (
        "Recovered Profile"
    )

    assert_idle(ui)


# ========================================
# APPLICATION CLOSE PROTECTION
# ========================================

def test_clean_application_close(profile_window):
    ui = profile_window

    ui["window"].close()

    settle()

    assert not ui["window"].isVisible()

    assert_idle(ui)


@pytest.mark.parametrize(
    "decision",
    ["cancel", "discard", "save"],
)
def test_dirty_application_close(
    profile_window,
    tmp_path,
    decision,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    path = tmp_path / "Close.json"

    assign(controller)

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assign(controller, "Unsaved", 2)

    previous = state(controller)

    original = path.read_bytes()

    window.close()

    settle()

    assert window.isVisible()

    assert ui["unsaved"].property("visible")

    assert ui["coordinator"].property(
        "operation"
    ) == "close"

    assert ui["unsaved"].choose(decision)

    settle()

    if decision == "cancel":
        assert window.isVisible()

        assert state(controller) == previous

    else:
        assert not window.isVisible()

    if decision == "save":
        assert not controller.isDirty

        data = json.loads(
            path.read_text(encoding="utf-8")
        )

        assert len(data["bindings"]) == 2

    else:
        assert path.read_bytes() == original

    assert_idle(ui)


def test_failed_save_prevents_application_close(
    profile_window,
    tmp_path,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    assign(controller)

    path = tmp_path / "Protected.json"

    assert controller.saveProfileAs(
        file_url(path)
    )["ok"]

    assign(controller, "Unsaved", 2)

    previous = state(controller)

    original = path.read_bytes()

    window.close()

    settle()

    with patch(
        "poide_core.config_manager.os.replace",
        side_effect=OSError("Simulated failure"),
    ):
        assert ui["unsaved"].choose("save")

        settle()

    assert window.isVisible()

    assert ui["error"].property("visible")

    assert state(controller) == previous

    assert path.read_bytes() == original

    assert_idle(ui)


def test_cancel_pending_save_as(
    profile_window,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    assign(controller)

    previous = state(controller)

    window.close()

    settle()

    assert ui["unsaved"].choose("save")

    settle()

    assert ui["coordinator"].property("awaitingSave")

    assert ui["file_dialog"].property("operation") == (
        "saveAs"
    )

    assert ui["file_dialog"].cancelSelection()

    ui["file_dialog"].close()

    settle()

    assert window.isVisible()

    assert state(controller) == previous

    assert_idle(ui)


def test_save_as_cannot_destroy_pending_open_source(
    profile_window,
    tmp_path,
):
    ui = profile_window

    controller = ui["controller"]

    window = ui["window"]

    assign(controller)

    path = tmp_path / "Source.json"

    target = write_profile(path)

    original = path.read_bytes()

    previous = state(controller)

    assert window.applyProfileFile(
        "open",
        target,
    )

    settle()

    assert ui["unsaved"].choose("save")

    settle()

    assert ui["file_dialog"].completeSelection(
        target
    )

    ui["file_dialog"].close()

    settle()

    assert ui["error"].property("visible")

    assert state(controller) == previous

    assert path.read_bytes() == original

    assert_idle(ui)


# ========================================
# AUTOMATED DIALOG ENVIRONMENT
# ========================================

@pytest.fixture(scope="module", autouse=True)
def profile_test_dialog_environment():
    """Use Qt-managed dialogs during profile integration tests."""

    from PySide6.QtCore import QCoreApplication, Qt

    attribute = Qt.ApplicationAttribute.AA_DontUseNativeDialogs

    previous = QCoreApplication.testAttribute(attribute)

    QCoreApplication.setAttribute(attribute, True)

    try:
        yield

    finally:
        QCoreApplication.setAttribute(attribute, previous)
