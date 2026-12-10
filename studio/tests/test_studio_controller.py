"""Tests for the POIDE Deck Studio controller."""

from copy import deepcopy

import pytest

from poide_studio.application_icons import (
    application_icon_source,
)


# ========================================
# CONTROLLER INITIALIZATION
# ========================================


def test_core_version(controller):
    assert controller.coreVersion == "0.1.0"


def test_registered_action_types(controller):
    assert set(controller.actionTypes) == {
        "application.launch",
        "browser.open",
        "debug.log",
        "keyboard.hotkey",
        "keyboard.press",
    }


def test_initial_assignment_count(controller):
    assert controller.assignedCount == 0


def test_initial_engine_bindings(controller):
    assert len(
        controller.action_engine.list_bindings()
    ) == 0


# ========================================
# SHARED ACTION MODEL
# ========================================


def test_initial_slot_count(controller):
    assert len(controller.actionSlots) == 90


def test_initial_slots_are_unassigned(controller):
    for slot in controller.actionSlots:
        assert slot["assigned"] is False
        assert slot["actionType"] == ""
        assert slot["parameters"] == {}
        assert slot["iconSource"] == ""


def test_slot_identifiers_are_unique(controller):
    identifiers = [
        slot["actionId"]
        for slot in controller.actionSlots
    ]

    assert identifiers == list(range(1, 91))


def test_slot_page_and_switch_mapping(controller):
    for slot in controller.actionSlots:

        expected_id = (
            (slot["page"] - 1) * 6
            + slot["switchNumber"]
        )

        assert slot["actionId"] == expected_id

        assert 1 <= slot["page"] <= 15
        assert 1 <= slot["switchNumber"] <= 6


@pytest.mark.parametrize(
    "action_id, expected_page, expected_switch",
    [
        (1, 1, 1),
        (6, 1, 6),
        (7, 2, 1),
        (45, 8, 3),
        (85, 15, 1),
        (90, 15, 6),
    ],
)
def test_slot_boundaries(
    controller,
    action_id,
    expected_page,
    expected_switch,
):
    slot = controller.actionSlots[action_id - 1]

    assert slot["actionId"] == action_id
    assert slot["page"] == expected_page
    assert slot["switchNumber"] == expected_switch


# ========================================
# VALID ACTION ASSIGNMENTS
# ========================================


@pytest.mark.parametrize(
    "action_type, parameters",
    [
        (
            "debug.log",
            {"message": "POIDE Deck"},
        ),
        (
            "keyboard.press",
            {"key": "enter"},
        ),
        (
            "keyboard.hotkey",
            {"keys": ["ctrl", "c"]},
        ),
        (
            "browser.open",
            {"url": "https://example.com"},
        ),
    ],
)
def test_valid_action_assignment(
    controller,
    notifications,
    action_type,
    parameters,
):
    result = controller.assignAction(
        1,
        action_type,
        parameters,
    )

    assert result["ok"] is True
    assert result["message"]

    assert controller.assignedCount == 1
    assert len(notifications) == 1

    binding = controller.action_engine.get_binding(1)

    assert binding is not None
    assert binding.action_type == action_type
    assert binding.parameters == parameters

    slot = controller.actionSlots[0]

    assert slot["assigned"] is True
    assert slot["actionType"] == action_type
    assert slot["parameters"] == parameters


def test_application_assignment(
    controller,
    notifications,
    executable_path,
):
    parameters = {
        "path": executable_path,
        "args": ["--version"],
    }

    result = controller.assignAction(
        1,
        "application.launch",
        parameters,
    )

    assert result["ok"] is True
    assert controller.assignedCount == 1
    assert len(notifications) == 1

    binding = controller.action_engine.get_binding(1)

    assert binding.parameters == parameters

    slot = controller.actionSlots[0]

    assert slot["assigned"] is True
    assert slot["actionType"] == "application.launch"

    assert slot["iconSource"] == (
        application_icon_source(executable_path)
    )


# ========================================
# ASSIGNMENT REPLACEMENT
# ========================================


def test_replace_existing_assignment(
    controller,
    notifications,
):
    first = controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )

    second = controller.assignAction(
        1,
        "keyboard.hotkey",
        {"keys": ["ctrl", "s"]},
    )

    assert first["ok"]
    assert second["ok"]

    assert controller.assignedCount == 1
    assert len(notifications) == 2

    slot = controller.actionSlots[0]

    assert slot["actionType"] == "keyboard.hotkey"

    assert slot["parameters"] == {
        "keys": ["ctrl", "s"],
    }


def test_assignment_isolation(controller):
    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    assert controller.assignAction(
        90,
        "keyboard.press",
        {"key": "f5"},
    )["ok"]

    assert controller.assignedCount == 2

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "esc"},
    )["ok"]

    assert controller.actionSlots[0]["parameters"] == {
        "key": "esc",
    }

    assert controller.actionSlots[89]["parameters"] == {
        "key": "f5",
    }


# ========================================
# INVALID ACTION ASSIGNMENTS
# ========================================


@pytest.mark.parametrize(
    "action_type, parameters",
    [
        ("unknown.action", {}),
        ("", {}),
        ("debug.log", {}),
        ("debug.log", {"message": 123}),
        ("keyboard.press", {}),
        (
            "keyboard.press",
            {"key": "invalid_poide_key"},
        ),
        ("keyboard.press", {"key": 123}),
        ("keyboard.hotkey", {"keys": []}),
        ("keyboard.hotkey", {"keys": ["ctrl"]}),
        (
            "keyboard.hotkey",
            {"keys": ["ctrl", "ctrl"]},
        ),
        (
            "keyboard.hotkey",
            {"keys": ["ctrl", "invalid_poide_key"]},
        ),
        ("keyboard.hotkey", {"keys": 123}),
        ("application.launch", {"path": ""}),
        ("application.launch", {"path": 123}),
        ("browser.open", {"url": ""}),
        (
            "browser.open",
            {"url": "file:///example.exe"},
        ),
        ("browser.open", {"url": 123}),
    ],
)
def test_invalid_assignment_preserves_state(
    controller,
    notifications,
    action_type,
    parameters,
):
    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "Original assignment"},
    )["ok"]

    previous_slots = deepcopy(
        controller.actionSlots
    )

    previous_bindings = deepcopy(
        controller.action_engine.list_bindings()
    )

    previous_notifications = len(notifications)

    result = controller.assignAction(
        1,
        action_type,
        parameters,
    )

    assert result["ok"] is False
    assert result["message"].strip()

    assert controller.assignedCount == 1

    assert controller.actionSlots == previous_slots

    assert (
        controller.action_engine.list_bindings()
        == previous_bindings
    )

    assert (
        len(notifications)
        == previous_notifications
    )


def test_missing_executable_rejected(
    controller,
    notifications,
    tmp_path,
):
    executable = tmp_path / "nonexistent.exe"

    assert not executable.exists()

    result = controller.assignAction(
        1,
        "application.launch",
        {
            "path": str(executable),
            "args": [],
        },
    )

    assert result["ok"] is False
    assert result["message"].strip()

    assert controller.assignedCount == 0
    assert notifications == []


def test_invalid_application_arguments(
    controller,
    notifications,
    executable_path,
):
    result = controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [123],
        },
    )

    assert result["ok"] is False
    assert result["message"].strip()

    assert controller.assignedCount == 0
    assert notifications == []


@pytest.mark.parametrize(
    "action_id",
    [
        -1,
        0,
        91,
        100,
        True,
        False,
        1.5,
        "1",
    ],
)
def test_invalid_assignment_identifiers(
    controller,
    notifications,
    action_id,
):
    result = controller.assignAction(
        action_id,
        "debug.log",
        {"message": "Invalid identifier"},
    )

    assert result["ok"] is False
    assert result["message"].strip()

    assert controller.assignedCount == 0
    assert notifications == []


# ========================================
# ACTION REMOVAL
# ========================================


def test_clear_existing_assignment(
    controller,
    notifications,
):
    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "Test"},
    )["ok"]

    result = controller.clearAction(1)

    assert result["ok"] is True

    assert controller.assignedCount == 0
    assert len(notifications) == 2

    assert controller.action_engine.get_binding(1) is None

    slot = controller.actionSlots[0]

    assert slot["assigned"] is False
    assert slot["actionType"] == ""
    assert slot["parameters"] == {}
    assert slot["iconSource"] == ""


def test_clear_unassigned_slot(
    controller,
    notifications,
):
    result = controller.clearAction(1)

    assert result["ok"] is True
    assert controller.assignedCount == 0
    assert notifications == []


def test_repeated_clear_is_safe(
    controller,
    notifications,
):
    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "Test"},
    )["ok"]

    assert controller.clearAction(1)["ok"]

    previous_notifications = len(notifications)

    assert controller.clearAction(1)["ok"]

    assert controller.assignedCount == 0

    assert (
        len(notifications)
        == previous_notifications
    )


@pytest.mark.parametrize(
    "action_id",
    [
        -1,
        0,
        91,
        100,
        True,
        False,
        1.5,
        "1",
    ],
)
def test_invalid_removal_identifiers(
    controller,
    notifications,
    action_id,
):
    result = controller.clearAction(action_id)

    assert result["ok"] is False
    assert result["message"].strip()

    assert controller.assignedCount == 0
    assert notifications == []


def test_removal_preserves_other_bindings(controller):
    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "First"},
    )["ok"]

    assert controller.assignAction(
        2,
        "debug.log",
        {"message": "Second"},
    )["ok"]

    assert controller.clearAction(1)["ok"]

    assert controller.assignedCount == 1

    assert controller.action_engine.get_binding(1) is None

    assert controller.action_engine.get_binding(
        2
    ).parameters == {
        "message": "Second",
    }


# ========================================
# DEFENSIVE MODEL SNAPSHOTS
# ========================================


def test_slot_snapshot_is_independent(controller):
    assert controller.assignAction(
        1,
        "keyboard.hotkey",
        {"keys": ["ctrl", "c"]},
    )["ok"]

    snapshot = controller.actionSlots

    snapshot[0]["assigned"] = False

    snapshot[0]["parameters"]["keys"].append("x")

    current = controller.actionSlots[0]

    assert current["assigned"] is True

    assert current["parameters"] == {
        "keys": ["ctrl", "c"],
    }


def test_input_parameters_are_independent(controller):
    parameters = {
        "keys": ["ctrl", "c"],
    }

    assert controller.assignAction(
        1,
        "keyboard.hotkey",
        parameters,
    )["ok"]

    parameters["keys"].append("x")

    assert controller.actionSlots[0]["parameters"] == {
        "keys": ["ctrl", "c"],
    }


# ========================================
# NATIVE ICON MODEL
# ========================================


def test_native_icon_is_presentation_metadata(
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

    slot = controller.actionSlots[0]

    assert slot["iconSource"].startswith(
        "image://appicons/"
    )

    binding = controller.action_engine.get_binding(1)

    assert "iconSource" not in binding.parameters

    assert binding.parameters == {
        "path": executable_path,
        "args": [],
    }


def test_non_application_actions_have_no_native_icon(
    controller,
):
    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    assert controller.actionSlots[0]["iconSource"] == ""


def test_icon_removed_when_assignment_type_changes(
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

    assert controller.actionSlots[0]["iconSource"]

    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "Replacement"},
    )["ok"]

    assert controller.actionSlots[0]["iconSource"] == ""

    assert controller.assignedCount == 1


def test_icon_preserved_after_invalid_replacement(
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

    previous_source = (
        controller.actionSlots[0]["iconSource"]
    )

    result = controller.assignAction(
        1,
        "application.launch",
        {"path": ""},
    )

    assert result["ok"] is False

    assert (
        controller.actionSlots[0]["iconSource"]
        == previous_source
    )


def test_clear_assignment_removes_native_icon(
    controller,
    executable_path,
):
    assert controller.assignAction(
        90,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    assert controller.actionSlots[89]["iconSource"]

    assert controller.clearAction(90)["ok"]

    assert controller.actionSlots[89]["iconSource"] == ""

    assert controller.assignedCount == 0


# ========================================
# RECOVERY
# ========================================


def test_valid_assignment_after_invalid_attempt(
    controller,
    notifications,
):
    invalid = controller.assignAction(
        1,
        "keyboard.hotkey",
        {"keys": ["ctrl", "ctrl"]},
    )

    assert invalid["ok"] is False
    assert notifications == []

    valid = controller.assignAction(
        1,
        "keyboard.hotkey",
        {"keys": ["ctrl", "c"]},
    )

    assert valid["ok"] is True
    assert len(notifications) == 1

    assert controller.assignedCount == 1


def test_all_slots_can_be_assigned_and_cleared(
    controller,
    notifications,
):
    for action_id in range(1, 91):

        result = controller.assignAction(
            action_id,
            "debug.log",
            {
                "message": f"Action {action_id}",
            },
        )

        assert result["ok"]

    assert controller.assignedCount == 90

    assert all(
        slot["assigned"]
        for slot in controller.actionSlots
    )

    assert len(notifications) == 90

    for action_id in range(1, 91):
        assert controller.clearAction(action_id)["ok"]

    assert controller.assignedCount == 0

    assert all(
        not slot["assigned"]
        for slot in controller.actionSlots
    )

    assert len(notifications) == 180