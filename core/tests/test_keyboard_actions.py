
"""Tests for built-in keyboard actions."""

from unittest.mock import patch

import pytest

from poide_core.actions.base import BaseAction

from poide_core.actions.keyboard import (
    normalize_key,
    normalize_hotkey,
    KeyPressAction,
    HotkeyAction
)


# ==========================================
# Keyboard key normalization
# ==========================================

@pytest.mark.parametrize(
    "raw, expected",
    [
        ("CTRL", "ctrl"),
        (" Enter ", "enter"),
        ("F5", "f5"),
        ("VolumeUp", "volumeup"),
        ("a", "a"),
        ("WIN", "win"),
        ("esc", "esc"),
        ("volumemute", "volumemute"),
        ("playpause", "playpause"),
    ]
)
def test_normalize_valid_key(raw, expected):

    assert normalize_key(raw) == expected


@pytest.mark.parametrize(
    "key",
    ["", " ", "\t", "\n", "invalid_key"]
)
def test_normalize_invalid_key(key):

    with pytest.raises(ValueError):
        normalize_key(key)


@pytest.mark.parametrize(
    "key",
    [123, True, None, [], {}]
)
def test_normalize_invalid_key_type(key):

    with pytest.raises(TypeError):
        normalize_key(key)


# ==========================================
# Hotkey normalization
# ==========================================

@pytest.mark.parametrize(
    "raw, expected",
    [
        (["CTRL", "C"], ("ctrl", "c")),
        (["Win", "D"], ("win", "d")),
        (
            ["CTRL", "SHIFT", "ESC"],
            ("ctrl", "shift", "esc")
        ),
        (("alt", "tab"), ("alt", "tab")),
        ([" ctrl ", " V "], ("ctrl", "v")),
    ]
)
def test_normalize_valid_hotkey(raw, expected):

    assert normalize_hotkey(raw) == expected


@pytest.mark.parametrize(
    "keys",
    [
        [],
        ["ctrl"],
        ["ctrl", "CTRL"],
        ["ctrl", " ctrl "],
        ["ctrl", "invalid_key"],
        ["ctrl", ""],
    ]
)
def test_normalize_invalid_hotkey(keys):

    with pytest.raises(ValueError):
        normalize_hotkey(keys)


@pytest.mark.parametrize(
    "keys",
    ["ctrl+c", 123, True, None, {}]
)
def test_normalize_invalid_hotkey_container(keys):

    with pytest.raises(TypeError):
        normalize_hotkey(keys)


@pytest.mark.parametrize(
    "keys",
    [
        ["ctrl", 123],
        ["ctrl", None],
        ["ctrl", True],
    ]
)
def test_normalize_invalid_hotkey_element(keys):

    with pytest.raises(TypeError):
        normalize_hotkey(keys)


def test_hotkey_preserves_original_parameters():

    keys = ["CTRL", "SHIFT", "ESC"]

    result = normalize_hotkey(keys)

    assert keys == ["CTRL", "SHIFT", "ESC"]
    assert result == ("ctrl", "shift", "esc")


# ==========================================
# KeyPressAction
# ==========================================

def test_keypress_contract():

    action = KeyPressAction()

    assert isinstance(action, BaseAction)
    assert action.action_type == "keyboard.press"


@pytest.mark.parametrize(
    "key",
    ["enter", "F5", "volumeup", " ESC "]
)
def test_keypress_valid_parameters(key):

    KeyPressAction().validate({"key": key})


@pytest.mark.parametrize(
    "parameters",
    [
        {},
        {"keys": ["enter"]},
        {"key": "enter", "extra": True},
        {"key": ""},
        {"key": "invalid_key"},
    ]
)
def test_keypress_invalid_parameters(parameters):

    with pytest.raises(ValueError):
        KeyPressAction().validate(parameters)


@pytest.mark.parametrize(
    "key",
    [123, True, None]
)
def test_keypress_invalid_parameter_type(key):

    with pytest.raises(TypeError):
        KeyPressAction().validate({"key": key})


def test_keypress_execution():

    action = KeyPressAction()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press:

        action.execute({"key": " Enter "})

        mock_press.assert_called_once_with("enter")


def test_keypress_invalid_execution():

    action = KeyPressAction()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press:

        with pytest.raises(ValueError):
            action.execute({"key": "invalid_key"})

        mock_press.assert_not_called()


def test_keypress_preserves_parameters():

    parameters = {"key": " Enter "}

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ):

        KeyPressAction().execute(parameters)

    assert parameters == {"key": " Enter "}


def test_keypress_propagates_execution_error():

    with patch(
        "poide_core.actions.keyboard.pyautogui.press",
        side_effect=RuntimeError("Simulated failure")
    ):

        with pytest.raises(
            RuntimeError,
            match="Simulated failure"
        ):
            KeyPressAction().execute({"key": "enter"})


# ==========================================
# HotkeyAction
# ==========================================

def test_hotkey_contract():

    action = HotkeyAction()

    assert isinstance(action, BaseAction)
    assert action.action_type == "keyboard.hotkey"


@pytest.mark.parametrize(
    "keys",
    [
        ["ctrl", "c"],
        ["CTRL", "SHIFT", "ESC"],
        ("win", "d"),
    ]
)
def test_hotkey_valid_parameters(keys):

    HotkeyAction().validate({"keys": keys})


@pytest.mark.parametrize(
    "parameters",
    [
        {},
        {"key": "enter"},
        {"keys": ["ctrl", "c"], "extra": True},
        {"keys": []},
        {"keys": ["ctrl"]},
        {"keys": ["ctrl", "CTRL"]},
        {"keys": ["ctrl", "invalid_key"]},
    ]
)
def test_hotkey_invalid_parameters(parameters):

    with pytest.raises(ValueError):
        HotkeyAction().validate(parameters)


@pytest.mark.parametrize(
    "keys",
    ["ctrl+c", None, 123, ["ctrl", True]]
)
def test_hotkey_invalid_parameter_type(keys):

    with pytest.raises(TypeError):
        HotkeyAction().validate({"keys": keys})


def test_hotkey_execution():

    action = HotkeyAction()

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        action.execute(
            {"keys": ["CTRL", "SHIFT", "ESC"]}
        )

        mock_hotkey.assert_called_once_with(
            "ctrl", "shift", "esc"
        )


def test_hotkey_invalid_execution():

    action = HotkeyAction()

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        with pytest.raises(ValueError):
            action.execute({"keys": ["ctrl"]})

        mock_hotkey.assert_not_called()


def test_hotkey_preserves_parameters():

    parameters = {"keys": ["CTRL", "C"]}

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ):

        HotkeyAction().execute(parameters)

    assert parameters == {"keys": ["CTRL", "C"]}


def test_hotkey_propagates_execution_error():

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey",
        side_effect=RuntimeError("Simulated failure")
    ):

        with pytest.raises(
            RuntimeError,
            match="Simulated failure"
        ):
            HotkeyAction().execute(
                {"keys": ["ctrl", "c"]}
            )
