"""Tests for POIDE Deck Studio action and key catalogs."""

import pytest

from poide_core.actions.keyboard import (
    SUPPORTED_KEYS,
    normalize_key,
)


EXPECTED_ACTION_TYPES = {
    "application.launch",
    "browser.open",
    "debug.log",
    "keyboard.hotkey",
    "keyboard.press",
}


# ========================================
# ACTION CATALOG
# ========================================


def test_action_catalog_size(controller):
    assert len(controller.actionCatalog) == (
        len(EXPECTED_ACTION_TYPES) + 1
    )


def test_unassigned_option_is_first(controller):
    assert controller.actionCatalog[0] == {
        "actionType": "",
        "label": "Unassigned",
    }


def test_action_catalog_matches_registered_actions(
    controller,
):
    catalog_types = {
        item["actionType"]
        for item in controller.actionCatalog
        if item["actionType"]
    }

    assert catalog_types == EXPECTED_ACTION_TYPES

    assert catalog_types == set(
        controller.action_engine.list_actions()
    )


def test_action_catalog_has_unique_types(controller):
    action_types = [
        item["actionType"]
        for item in controller.actionCatalog
    ]

    assert len(action_types) == len(
        set(action_types)
    )


def test_action_catalog_has_valid_structure(controller):
    for item in controller.actionCatalog:

        assert set(item) == {
            "actionType",
            "label",
        }

        assert isinstance(item["actionType"], str)

        assert isinstance(item["label"], str)

        assert item["label"].strip()


@pytest.mark.parametrize(
    "action_type, expected_label",
    [
        ("", "Unassigned"),
        (
            "keyboard.hotkey",
            "Keyboard Shortcut",
        ),
        (
            "application.launch",
            "Launch Application",
        ),
    ],
)
def test_action_presentation_labels(
    controller,
    action_type,
    expected_label,
):
    labels = {
        item["actionType"]: item["label"]
        for item in controller.actionCatalog
    }

    assert labels[action_type] == expected_label


def test_action_catalog_is_deterministic(controller):
    assert (
        controller.actionCatalog
        == controller.actionCatalog
    )


def test_action_catalog_snapshot_is_independent(
    controller,
):
    snapshot = controller.actionCatalog

    snapshot[0]["label"] = "Modified externally"

    assert controller.actionCatalog[0]["label"] == (
        "Unassigned"
    )


# ========================================
# KEY CATALOG
# ========================================


def test_key_catalog_is_not_empty(controller):
    assert controller.keyCatalog


def test_key_catalog_has_valid_structure(controller):
    for item in controller.keyCatalog:

        assert set(item) == {
            "value",
            "label",
        }

        assert isinstance(item["value"], str)

        assert isinstance(item["label"], str)

        assert item["value"].strip()

        assert item["label"].strip()


def test_key_catalog_matches_core_supported_keys(
    controller,
):
    expected_keys = set()

    for candidate in SUPPORTED_KEYS:

        try:
            normalized = normalize_key(candidate)

        except (TypeError, ValueError):
            continue

        expected_keys.add(normalized)

    catalog_keys = {
        item["value"]
        for item in controller.keyCatalog
    }

    assert catalog_keys == expected_keys


def test_key_catalog_has_unique_values(controller):
    values = [
        item["value"]
        for item in controller.keyCatalog
    ]

    assert len(values) == len(set(values))


def test_key_catalog_is_sorted(controller):
    values = [
        item["value"]
        for item in controller.keyCatalog
    ]

    assert values == sorted(values)


def test_key_catalog_is_normalized(controller):
    for item in controller.keyCatalog:

        assert normalize_key(item["value"]) == (
            item["value"]
        )


def test_every_catalog_key_is_accepted_by_core(
    controller,
):
    key_action = controller.action_engine.get_action(
        "keyboard.press"
    )

    assert key_action is not None

    for item in controller.keyCatalog:

        key_action.validate({
            "key": item["value"],
        })


@pytest.mark.parametrize(
    "value, expected_label",
    [
        ("ctrl", "Ctrl"),
        ("c", "C"),
        ("enter", "Enter"),
        ("f5", "F5"),
        ("volumedown", "Volume Down"),
        ("volumeup", "Volume Up"),
    ],
)
def test_friendly_key_labels(
    controller,
    value,
    expected_label,
):
    labels = {
        item["value"]: item["label"]
        for item in controller.keyCatalog
    }

    assert labels[value] == expected_label


def test_key_catalog_is_deterministic(controller):
    assert (
        controller.keyCatalog
        == controller.keyCatalog
    )


def test_key_catalog_snapshot_is_independent(
    controller,
):
    snapshot = controller.keyCatalog

    original_label = snapshot[0]["label"]

    snapshot[0]["label"] = "Modified externally"

    assert controller.keyCatalog[0]["label"] == (
        original_label
    )


# ========================================
# CATALOG AND ASSIGNMENT INTEGRATION
# ========================================


def test_catalog_values_support_keyboard_assignment(
    controller,
):
    available_keys = {
        item["value"]
        for item in controller.keyCatalog
    }

    assert "volumedown" in available_keys

    result = controller.assignAction(
        1,
        "keyboard.press",
        {
            "key": "volumedown",
        },
    )

    assert result["ok"]

    assert controller.actionSlots[0]["parameters"] == {
        "key": "volumedown",
    }


def test_catalog_values_support_hotkey_assignment(
    controller,
):
    available_keys = {
        item["value"]
        for item in controller.keyCatalog
    }

    assert {"ctrl", "shift", "s"} <= available_keys

    result = controller.assignAction(
        1,
        "keyboard.hotkey",
        {
            "keys": ["ctrl", "shift", "s"],
        },
    )

    assert result["ok"]

    assert controller.actionSlots[0]["parameters"] == {
        "keys": ["ctrl", "shift", "s"],
    }


def test_catalog_access_does_not_modify_assignments(
    controller,
    notifications,
):
    actions = controller.actionCatalog

    keys = controller.keyCatalog

    assert actions
    assert keys

    assert controller.assignedCount == 0

    assert notifications == []