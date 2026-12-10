"""Integration tests for real POIDE Deck Studio QML components."""

from pathlib import Path

import pytest

from shiboken6 import delete

from PySide6.QtCore import (
    QObject,
    QMetaObject,
    Qt,
    QUrl,
)

from PySide6.QtQml import (
    QQmlEngine,
    QQmlComponent,
)

from PySide6.QtQuick import QQuickItem

from poide_studio.application_icons import (
    PROVIDER_ID,
    ApplicationIconProvider,
    application_icon_source,
)


QML_ROOT = (
    Path(__file__).resolve().parents[1]
    / "poide_studio"
    / "qml"
)


# ========================================
# REAL QML COMPONENT HARNESS
# ========================================


HARNESS = """
import QtQuick

import "theme"
import "panels"
import "components"

Item {
    id: harness

    width: 1200
    height: 800

    property int testPage: 1
    property int testSwitch: 1

    property string pickedPath: ""
    property string pickerError: ""

    property int pickerSelectionCount: 0

    Theme {
        id: testTheme
        objectName: "themeUnderTest"
    }

    DeckWorkspace {
        id: workspace

        objectName: "workspaceUnderTest"

        width: 650
        height: 650

        studioTheme: testTheme

        editingPage: harness.testPage
        selectedSwitch: harness.testSwitch

        onSwitchSelected: function(switchNumber) {
            harness.testSwitch = switchNumber
        }

        onPageRequested: function(page) {
            harness.testPage = page
        }
    }

    ActionInspector {
        id: inspector

        objectName: "inspectorUnderTest"

        x: 650
        width: 350
        height: 650

        studioTheme: testTheme

        editingPage: harness.testPage
        selectedSwitch: harness.testSwitch
    }

    ExecutablePicker {
        id: picker

        objectName: "pickerUnderTest"

        y: 700
        width: 350

        studioTheme: testTheme

        actionId: inspector.actionId

        executablePath: harness.pickedPath

        onPathEdited: function(path) {
            harness.pickedPath = path

            harness.pickerSelectionCount += 1
        }

        onSelectionFailed: function(message) {
            harness.pickerError = message
        }
    }

    function applyDraft() {
        inspector.applyAction()
    }

    function resetInspector() {
        inspector.resetDraft()
    }

    function clearAssignment() {
        inspector.clearAssignedAction()
    }

    function setDuplicateShortcut() {
        inspector.draftActionType = "keyboard.hotkey"

        inspector.draftKeys = ["ctrl", "c"]

        inspector.replaceKey(1, "ctrl")
    }

    function correctShortcut() {
        inspector.replaceKey(1, "c")
    }
}
"""


# ========================================
# TEST FIXTURES
# ========================================


@pytest.fixture
def visual_harness(
    qt_app,
    controller,
):
    engine = QQmlEngine()

    engine.rootContext().setContextProperty(
        "studioController",
        controller,
    )

    provider = ApplicationIconProvider()

    engine.addImageProvider(
        PROVIDER_ID,
        provider,
    )

    component = QQmlComponent(engine)

    root = None

    try:
        component.setData(
            HARNESS.encode("utf-8"),

            QUrl.fromLocalFile(
                str(QML_ROOT / "VisualTestHarness.qml")
            ),
        )

        assert component.isReady(), (
            component.errorString()
        )

        root = component.create()

        assert root is not None, (
            component.errorString()
        )

        qt_app.processEvents()

        yield root

    finally:
        if root is not None:
            delete(root)

        delete(component)

        delete(engine)

        qt_app.processEvents()


@pytest.fixture
def inspector(visual_harness):
    obj = visual_harness.findChild(
        QObject,
        "inspectorUnderTest",
    )

    assert obj is not None

    return obj


@pytest.fixture
def workspace(visual_harness):
    obj = visual_harness.findChild(
        QObject,
        "workspaceUnderTest",
    )

    assert obj is not None

    return obj


@pytest.fixture
def picker(visual_harness):
    obj = visual_harness.findChild(
        QObject,
        "pickerUnderTest",
    )

    assert obj is not None

    return obj


@pytest.fixture
def executable_dialog(picker):
    for child in picker.findChildren(QObject):

        if child.metaObject().indexOfProperty(
            "targetActionId"
        ) >= 0:

            return child

    pytest.fail(
        "ExecutablePicker FileDialog not found."
    )


# ========================================
# HELPERS
# ========================================


def invoke(obj, method):
    assert QMetaObject.invokeMethod(
        obj,
        method,
        Qt.ConnectionType.DirectConnection,
    ), f"Unable to invoke QML method: {method}"


def set_property(obj, name, value):
    assert obj.setProperty(
        name,
        value,
    ), f"Unable to set QML property: {name}"


def walk_visual_tree(item):
    """Traverse instantiated Qt Quick visual items."""

    yield item

    for child in item.childItems():
        yield from walk_visual_tree(child)


def find_action_tiles(workspace):
    """Find the actual ActionTile instances."""

    assert isinstance(workspace, QQuickItem)

    tiles = {}

    for item in walk_visual_tree(workspace):

        if item.metaObject().indexOfProperty(
            "slotLabel"
        ) < 0:
            continue

        label = item.property("slotLabel")

        if label:
            tiles[label] = item

    return tiles


def find_tile(workspace, label):
    tiles = find_action_tiles(
        workspace
    )

    assert label in tiles, (
        f"Tile not found: {label}"
    )

    return tiles[label]


# ========================================
# COMPONENT INITIALIZATION
# ========================================


def test_real_components_load(
    visual_harness,
    inspector,
    workspace,
    picker,
):
    assert visual_harness is not None

    assert inspector is not None

    assert workspace is not None

    assert picker is not None


def test_real_theme_is_available(
    visual_harness,
):
    theme = visual_harness.findChild(
        QObject,
        "themeUnderTest",
    )

    assert theme is not None

    assert theme.property(
        "fontFamily"
    ) == "Segoe UI"

    assert theme.property(
        "radiusMedium"
    ) == 6


# ========================================
# ACTION INSPECTOR
# ========================================


def test_inspector_initial_selection(
    inspector,
):
    assert inspector.property(
        "actionId"
    ) == 1

    assert inspector.property(
        "hasAssignment"
    ) is False

    assert inspector.property(
        "draftActionType"
    ) == ""

    assert inspector.property(
        "canApplyDraft"
    ) is False


def test_inspector_prevents_empty_executable(
    inspector,
    controller,
):
    set_property(
        inspector,
        "draftActionType",
        "application.launch",
    )

    assert inspector.property(
        "draftExecutable"
    ) == ""

    assert inspector.property(
        "canApplyDraft"
    ) is False

    assert inspector.property(
        "draftValidationMessage"
    )

    assert controller.assignedCount == 0


def test_inspector_prevents_empty_url(
    inspector,
):
    set_property(
        inspector,
        "draftActionType",
        "browser.open",
    )

    assert inspector.property(
        "canApplyDraft"
    ) is False

    assert inspector.property(
        "draftValidationMessage"
    )


def test_inspector_detects_duplicate_shortcut(
    visual_harness,
    inspector,
):
    invoke(
        visual_harness,
        "setDuplicateShortcut",
    )

    assert inspector.property(
        "canApplyDraft"
    ) is False

    assert inspector.property(
        "draftValidationMessage"
    ) == "Shortcut keys must be different."


def test_inspector_accepts_shortcut_correction(
    visual_harness,
    inspector,
):
    invoke(
        visual_harness,
        "setDuplicateShortcut",
    )

    assert inspector.property(
        "canApplyDraft"
    ) is False

    invoke(
        visual_harness,
        "correctShortcut",
    )

    assert inspector.property(
        "canApplyDraft"
    ) is True

    assert inspector.property(
        "draftValidationMessage"
    ) == ""


def test_inspector_applies_real_shortcut(
    visual_harness,
    inspector,
    controller,
):
    invoke(
        visual_harness,
        "setDuplicateShortcut",
    )

    invoke(
        visual_harness,
        "correctShortcut",
    )

    invoke(
        visual_harness,
        "applyDraft",
    )

    binding = controller.action_engine.get_binding(
        1
    )

    assert binding is not None

    assert binding.action_type == (
        "keyboard.hotkey"
    )

    assert binding.parameters == {
        "keys": ["ctrl", "c"],
    }

    assert inspector.property(
        "feedbackOk"
    ) is True


def test_inspector_apply_guard_prevents_invalid_draft(
    visual_harness,
    inspector,
    controller,
):
    invoke(
        visual_harness,
        "setDuplicateShortcut",
    )

    # Invoke the function directly, bypassing the disabled button.

    invoke(
        visual_harness,
        "applyDraft",
    )

    assert controller.assignedCount == 0

    assert inspector.property(
        "feedbackOk"
    ) is False

    assert inspector.property(
        "feedbackMessage"
    )


def test_inspector_displays_core_validation_error(
    visual_harness,
    inspector,
    controller,
    tmp_path,
):
    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "f5"},
    )["ok"]

    previous_slot = controller.actionSlots[0]

    set_property(
        inspector,
        "draftActionType",
        "application.launch",
    )

    set_property(
        inspector,
        "draftExecutable",
        str(tmp_path / "missing.exe"),
    )

    assert inspector.property(
        "canApplyDraft"
    ) is True

    invoke(
        visual_harness,
        "applyDraft",
    )

    assert inspector.property(
        "feedbackOk"
    ) is False

    assert inspector.property(
        "feedbackMessage"
    )

    assert controller.actionSlots[0] == (
        previous_slot
    )


def test_inspector_reset_restores_assignment(
    visual_harness,
    inspector,
    controller,
):
    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "f5"},
    )["ok"]

    invoke(
        visual_harness,
        "resetInspector",
    )

    set_property(
        inspector,
        "draftKey",
        "enter",
    )

    invoke(
        visual_harness,
        "resetInspector",
    )

    assert inspector.property(
        "draftKey"
    ) == "f5"

    assert inspector.property(
        "feedbackMessage"
    ) == ""


def test_inspector_selection_discards_pending_draft(
    visual_harness,
    inspector,
    controller,
):
    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "f5"},
    )["ok"]

    assert controller.assignAction(
        2,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    invoke(
        visual_harness,
        "resetInspector",
    )

    set_property(
        inspector,
        "draftKey",
        "esc",
    )

    set_property(
        visual_harness,
        "testSwitch",
        2,
    )

    assert inspector.property(
        "actionId"
    ) == 2

    assert inspector.property(
        "draftKey"
    ) == "enter"

    set_property(
        visual_harness,
        "testSwitch",
        1,
    )

    assert inspector.property(
        "draftKey"
    ) == "f5"


def test_inspector_selection_clears_previous_error(
    visual_harness,
    inspector,
):
    invoke(
        visual_harness,
        "setDuplicateShortcut",
    )

    invoke(
        visual_harness,
        "applyDraft",
    )

    assert inspector.property(
        "feedbackMessage"
    )

    set_property(
        visual_harness,
        "testSwitch",
        2,
    )

    assert inspector.property(
        "feedbackMessage"
    ) == ""

    assert inspector.property(
        "draftValidationMessage"
    ) == ""


def test_inspector_clears_existing_assignment(
    visual_harness,
    inspector,
    controller,
):
    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "POIDE Deck"},
    )["ok"]

    invoke(
        visual_harness,
        "resetInspector",
    )

    assert inspector.property(
        "hasAssignment"
    ) is True

    invoke(
        visual_harness,
        "clearAssignment",
    )

    assert controller.assignedCount == 0

    assert inspector.property(
        "hasAssignment"
    ) is False

    assert inspector.property(
        "draftActionType"
    ) == ""


# ========================================
# DECK WORKSPACE AND ACTION TILES
# ========================================


def test_workspace_creates_all_visible_tiles(
    workspace,
):
    tiles = find_action_tiles(
        workspace
    )

    assert set(tiles) == {
        "SW1",
        "SW2",
        "SW3",
        "SW4",
        "SW5",
        "SW6",
        "NAV1",
        "NAV2",
    }


def test_initial_action_tile_identifiers(
    workspace,
):
    for switch_number in range(1, 7):

        tile = find_tile(
            workspace,
            f"SW{switch_number}",
        )

        assert tile.property(
            "identifier"
        ) == f"#{switch_number:02d}"

        assert tile.property(
            "assigned"
        ) is False


def test_workspace_last_page_identifiers(
    visual_harness,
    workspace,
    qt_app,
):
    set_property(
        visual_harness,
        "testPage",
        15,
    )

    qt_app.processEvents()

    for switch_number in range(1, 7):

        tile = find_tile(
            workspace,
            f"SW{switch_number}",
        )

        expected_id = 84 + switch_number

        assert tile.property(
            "identifier"
        ) == f"#{expected_id:02d}"


def test_workspace_navigation_wraps_to_last_page(
    visual_harness,
    workspace,
):
    previous = find_tile(
        workspace,
        "NAV1",
    )

    invoke(previous, "clicked")

    assert visual_harness.property(
        "testPage"
    ) == 15


def test_workspace_navigation_wraps_to_first_page(
    visual_harness,
    workspace,
):
    set_property(
        visual_harness,
        "testPage",
        15,
    )

    next_button = find_tile(
        workspace,
        "NAV2",
    )

    invoke(
        next_button,
        "clicked",
    )

    assert visual_harness.property(
        "testPage"
    ) == 1


def test_workspace_tile_selection_updates_inspector(
    visual_harness,
    workspace,
    inspector,
):
    tile = find_tile(
        workspace,
        "SW4",
    )

    invoke(tile, "clicked")

    assert visual_harness.property(
        "testSwitch"
    ) == 4

    assert inspector.property(
        "actionId"
    ) == 4

    assert tile.property(
        "selected"
    ) is True


def test_workspace_reacts_to_keyboard_assignment(
    qt_app,
    workspace,
    controller,
):
    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "f5"},
    )["ok"]

    qt_app.processEvents()

    tile = find_tile(
        workspace,
        "SW1",
    )

    assert tile.property(
        "assigned"
    ) is True

    assert tile.property(
        "actionName"
    ) == "F5"

    assert tile.property(
        "actionDescription"
    ) == "Key press"

    assert workspace.property(
        "assignedCount"
    ) == 1


def test_workspace_preserves_plain_text_description(
    qt_app,
    workspace,
    controller,
):
    message = "<b>POIDE</b> & test"

    assert controller.assignAction(
        1,
        "debug.log",
        {"message": message},
    )["ok"]

    qt_app.processEvents()

    tile = find_tile(
        workspace,
        "SW1",
    )

    assert tile.property(
        "actionDescription"
    ) == message


def test_workspace_reacts_to_application_assignment(
    qt_app,
    workspace,
    controller,
    executable_path,
):
    assert controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    qt_app.processEvents()

    tile = find_tile(
        workspace,
        "SW1",
    )

    assert tile.property(
        "assigned"
    ) is True

    assert tile.property(
        "actionName"
    ) == Path(executable_path).stem

    assert tile.property(
        "iconSource"
    ) == application_icon_source(
        executable_path
    )

    assert tile.property(
        "hasNativeIcon"
    ) is True


def test_workspace_clear_restores_unassigned_tile(
    qt_app,
    workspace,
    controller,
):
    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "POIDE Deck"},
    )["ok"]

    assert controller.clearAction(1)["ok"]

    qt_app.processEvents()

    tile = find_tile(
        workspace,
        "SW1",
    )

    assert tile.property(
        "assigned"
    ) is False

    assert tile.property(
        "actionName"
    ) == "Unassigned"

    assert tile.property(
        "iconSource"
    ) == ""

    assert workspace.property(
        "assignedCount"
    ) == 0


def test_workspace_icon_removed_after_type_replacement(
    qt_app,
    workspace,
    controller,
    executable_path,
):
    assert controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    qt_app.processEvents()

    tile = find_tile(
        workspace,
        "SW1",
    )

    assert tile.property(
        "hasNativeIcon"
    ) is False

    assert tile.property(
        "iconSource"
    ) == ""

    assert tile.property(
        "actionName"
    ) == "Enter"


# ========================================
# REAL EXECUTABLE PICKER
# ========================================


def test_executable_picker_file_filter(
    executable_dialog,
):
    filters = executable_dialog.property(
        "nameFilters"
    )

    assert "Windows executables (*.exe)" in filters


def test_executable_picker_accepts_local_file(
    visual_harness,
    executable_dialog,
    controller,
    executable_path,
):
    file_url = QUrl.fromLocalFile(
        executable_path
    )

    set_property(
        executable_dialog,
        "targetActionId",
        1,
    )

    set_property(
        executable_dialog,
        "selectedFile",
        file_url,
    )

    invoke(
        executable_dialog,
        "accepted",
    )

    assert visual_harness.property(
        "pickedPath"
    ) == controller.localExecutablePath(
        file_url
    )

    assert visual_harness.property(
        "pickerSelectionCount"
    ) == 1

    assert controller.assignedCount == 0


def test_executable_picker_ignores_stale_selection(
    visual_harness,
    executable_dialog,
    controller,
    executable_path,
):
    set_property(
        executable_dialog,
        "targetActionId",
        1,
    )

    set_property(
        visual_harness,
        "testSwitch",
        2,
    )

    set_property(
        executable_dialog,
        "selectedFile",
        QUrl.fromLocalFile(executable_path),
    )

    invoke(
        executable_dialog,
        "accepted",
    )

    assert visual_harness.property(
        "pickedPath"
    ) == ""

    assert visual_harness.property(
        "pickerSelectionCount"
    ) == 0

    assert controller.assignedCount == 0


def test_inactive_executable_picker_ignores_selection(
    visual_harness,
    picker,
    executable_dialog,
    executable_path,
):
    set_property(
        picker,
        "active",
        False,
    )

    set_property(
        executable_dialog,
        "targetActionId",
        1,
    )

    set_property(
        executable_dialog,
        "selectedFile",
        QUrl.fromLocalFile(executable_path),
    )

    invoke(
        executable_dialog,
        "accepted",
    )

    assert visual_harness.property(
        "pickerSelectionCount"
    ) == 0

    assert visual_harness.property(
        "pickedPath"
    ) == ""


def test_executable_picker_cancellation_preserves_path(
    visual_harness,
    executable_dialog,
    executable_path,
):
    set_property(
        visual_harness,
        "pickedPath",
        executable_path,
    )

    invoke(
        executable_dialog,
        "rejected",
    )

    assert visual_harness.property(
        "pickedPath"
    ) == executable_path

    assert visual_harness.property(
        "pickerSelectionCount"
    ) == 0