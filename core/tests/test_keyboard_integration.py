
"""Integration tests for built-in keyboard actions."""

import logging

from unittest.mock import MagicMock, patch

import pyautogui
import pytest

from poide_core.core import PoideCore
from poide_core.action_models import (
    ActionBinding,
    ActionStatus
)

from poide_core.events import (
    ActionEvent,
    PageEvent,
    NavigationEvent,
    NavigationDirection
)


@pytest.fixture
def core():
    return PoideCore()


# ==========================================
# Registration and configuration
# ==========================================

def test_keyboard_actions_registered(core):

    assert core.action_engine.list_actions() == (
        "application.launch",
        "browser.open",
        "debug.log",
        "keyboard.hotkey",
        "keyboard.press"
    )


def test_no_default_keyboard_bindings(core):

    assert core.action_engine.list_bindings() == ()


def test_keyboard_demo_binding_ids(core):

    core.configure_keyboard_demo()

    bindings = core.action_engine.list_bindings()

    assert [b.action_id for b in bindings] == [
        1, 2, 3, 4, 5, 6
    ]


@pytest.mark.parametrize(
    "action_id, action_type, parameters",
    [
        (1, "keyboard.hotkey", {"keys": ["ctrl", "a"]}),
        (2, "keyboard.hotkey", {"keys": ["ctrl", "c"]}),
        (3, "keyboard.hotkey", {"keys": ["ctrl", "v"]}),
        (4, "keyboard.press", {"key": "enter"}),
        (5, "keyboard.press", {"key": "volumedown"}),
        (6, "keyboard.press", {"key": "volumeup"}),
    ]
)
def test_keyboard_demo_binding_configuration(
    core,
    action_id,
    action_type,
    parameters
):

    core.configure_keyboard_demo()

    binding = core.action_engine.get_binding(action_id)

    assert binding.action_type == action_type
    assert binding.parameters == parameters


def test_keyboard_demo_is_not_persistent(core):

    core.configure_keyboard_demo()

    new_core = PoideCore()

    assert new_core.action_engine.list_bindings() == ()


def test_diagnostic_demo_remains_available(core):

    core.configure_demo_actions()

    bindings = core.action_engine.list_bindings()

    assert [b.action_id for b in bindings] == [1, 2, 90]

    assert all(
        b.action_type == "debug.log"
        for b in bindings
    )


# ==========================================
# Action execution
# ==========================================

@pytest.mark.parametrize(
    "action_id, keys",
    [
        (1, ("ctrl", "a")),
        (2, ("ctrl", "c")),
        (3, ("ctrl", "v")),
    ]
)
def test_keyboard_demo_hotkey_execution(
    core,
    action_id,
    keys
):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        result = core.action_engine.execute(
            ActionEvent(action_id, 1, action_id)
        )

        mock_hotkey.assert_called_once_with(*keys)

    assert result.status == ActionStatus.SUCCESS
    assert result.action_type == "keyboard.hotkey"


@pytest.mark.parametrize(
    "action_id, key",
    [
        (4, "enter"),
        (5, "volumedown"),
        (6, "volumeup"),
    ]
)
def test_keyboard_demo_keypress_execution(
    core,
    action_id,
    key
):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press:

        result = core.action_engine.execute(
            ActionEvent(action_id, 1, action_id)
        )

        mock_press.assert_called_once_with(key)

    assert result.status == ActionStatus.SUCCESS
    assert result.action_type == "keyboard.press"


def test_keyboard_demo_unassigned_action(core):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press, patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        result = core.action_engine.execute(
            ActionEvent(90, 15, 6)
        )

        mock_press.assert_not_called()
        mock_hotkey.assert_not_called()

    assert result.status == ActionStatus.UNASSIGNED


def test_keyboard_action_on_another_page(core):

    core.action_engine.bind_action(
        ActionBinding(
            90,
            "keyboard.hotkey",
            {"keys": ["win", "d"]}
        )
    )

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        result = core.action_engine.execute(
            ActionEvent(90, 15, 6)
        )

        mock_hotkey.assert_called_once_with("win", "d")

    assert result.status == ActionStatus.SUCCESS


# ==========================================
# Validation and error handling
# ==========================================

def test_invalid_keyboard_binding_rejected(core):

    with pytest.raises(ValueError):

        core.action_engine.bind_action(
            ActionBinding(
                1,
                "keyboard.press",
                {"key": "invalid_key"}
            )
        )

    assert core.action_engine.get_binding(1) is None


def test_invalid_event_does_not_press_keys(core):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        result = core.action_engine.execute(
            ActionEvent(1, 15, 1)
        )

        mock_hotkey.assert_not_called()

    assert result.status == ActionStatus.INVALID_EVENT


@pytest.mark.parametrize(
    "action_id, function",
    [
        (1, "hotkey"),
        (4, "press"),
    ]
)
def test_keyboard_execution_failure(
    core,
    action_id,
    function
):

    core.configure_keyboard_demo()

    with patch(
        f"poide_core.actions.keyboard.pyautogui.{function}",
        side_effect=RuntimeError("Simulated keyboard failure")
    ):

        result = core.action_engine.execute(
            ActionEvent(action_id, 1, action_id)
        )

    assert result.status == ActionStatus.EXECUTION_ERROR
    assert result.message == "Simulated keyboard failure"


@pytest.mark.parametrize(
    "action_id, function",
    [
        (1, "hotkey"),
        (4, "press"),
    ]
)
def test_keyboard_failsafe_exception(
    core,
    action_id,
    function
):

    core.configure_keyboard_demo()

    with patch(
        f"poide_core.actions.keyboard.pyautogui.{function}",
        side_effect=pyautogui.FailSafeException(
            "Fail-safe triggered"
        )
    ):

        result = core.action_engine.execute(
            ActionEvent(action_id, 1, action_id)
        )

    assert result.status == ActionStatus.EXECUTION_ERROR
    assert result.message == "Fail-safe triggered"


def test_keyboard_recovery_after_failure(core):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey",
        side_effect=RuntimeError("Simulated failure")
    ):

        failed = core.action_engine.execute(
            ActionEvent(1, 1, 1)
        )

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press:

        successful = core.action_engine.execute(
            ActionEvent(4, 1, 4)
        )

        mock_press.assert_called_once_with("enter")

    assert failed.status == ActionStatus.EXECUTION_ERROR
    assert successful.status == ActionStatus.SUCCESS


# ==========================================
# PoideCore integration
# ==========================================

def test_keyboard_execution_logging(core, caplog):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ), caplog.at_level(logging.INFO):

        core.handle_event(ActionEvent(1, 1, 1))

    assert (
        "[EXECUTION] ID: 01 | SUCCESS | keyboard.hotkey"
        in caplog.text
    )


def test_keyboard_failure_logging(core, caplog):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press",
        side_effect=RuntimeError("Keyboard failure")
    ), caplog.at_level(logging.WARNING):

        core.handle_event(ActionEvent(4, 1, 4))

    assert "EXECUTION_ERROR" in caplog.text
    assert "Keyboard failure" in caplog.text


@pytest.mark.parametrize(
    "event",
    [
        PageEvent(1, 15, "0001"),
        NavigationEvent(NavigationDirection.NEXT),
        NavigationEvent(NavigationDirection.PREV),
    ]
)
def test_navigation_does_not_execute_keyboard(
    core,
    event
):

    core.configure_keyboard_demo()

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press, patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        core.handle_event(event)

        mock_press.assert_not_called()
        mock_hotkey.assert_not_called()


def test_complete_serial_keyboard_pipeline(core):

    core.configure_keyboard_demo()

    core.serial_manager = MagicMock()

    messages = iter([
        "[SYSTEM] READY",
        "[PAGE] 01/15 | BIN: 0001",
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
        "[ACTION] ID: 04 | PAGE: 1 | SW: 4",
        "[NAV] PREV",
        "[PAGE] 15/15 | BIN: 1111",
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6",
        "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
    ])

    def read_line():

        try:
            return next(messages)

        except StopIteration:
            core.running = False
            return None

    core.serial_manager.read_line.side_effect = read_line

    with patch(
        "poide_core.actions.keyboard.pyautogui.press"
    ) as mock_press, patch(
        "poide_core.actions.keyboard.pyautogui.hotkey"
    ) as mock_hotkey:

        core.start()

        try:
            core.run(port="COM5")

        finally:
            core.stop()

        mock_hotkey.assert_called_once_with("ctrl", "a")
        mock_press.assert_called_once_with("enter")

    core.serial_manager.connect.assert_called_once_with(
        "COM5"
    )

    core.serial_manager.disconnect.assert_called_once()

    assert core.running is False
