
"""Integration tests for POIDE Deck action execution."""

import logging
from unittest.mock import MagicMock

import pytest

from poide_core.core import PoideCore
from poide_core.action_models import ActionBinding
from poide_core.actions.base import BaseAction
from poide_core.events import (
    ActionEvent,
    PageEvent,
    NavigationEvent,
    NavigationDirection,
    SystemEvent,
    FirmwareEvent,
    DiagnosticEvent,
    InvalidEvent,
    UnknownEvent
)


class FailingAction(BaseAction):

    @property
    def action_type(self):
        return "test.failure"

    def validate(self, parameters):
        pass

    def execute(self, parameters):
        raise RuntimeError("Simulated action failure")


@pytest.fixture
def core():
    return PoideCore()


def test_default_action_registration(core):

    assert core.action_engine.list_actions() == (
        "application.launch",
        "browser.open",
        "debug.log",
        "keyboard.hotkey",
        "keyboard.press"
    )


def test_no_default_bindings(core):

    assert core.action_engine.list_bindings() == ()


def test_demo_configuration(core):

    core.configure_demo_actions()

    bindings = core.action_engine.list_bindings()

    assert [b.action_id for b in bindings] == [1, 2, 90]

    assert all(
        b.action_type == "debug.log"
        for b in bindings
    )


def test_demo_configuration_is_not_persistent(core):

    core.configure_demo_actions()

    new_core = PoideCore()

    assert new_core.action_engine.list_bindings() == ()


@pytest.mark.parametrize(
    "event, message",
    [
        (
            ActionEvent(1, 1, 1),
            "Hello from POIDE Deck!"
        ),
        (
            ActionEvent(2, 1, 2),
            "Second action executed!"
        ),
        (
            ActionEvent(90, 15, 6),
            "POIDE Deck is alive!"
        )
    ]
)
def test_demo_action_execution(core, event, message, caplog):

    core.configure_demo_actions()

    with caplog.at_level(logging.INFO):
        core.handle_event(event)

    assert f"[DEBUG ACTION] {message}" in caplog.text

    assert (
        f"[EXECUTION] ID: {event.action_id:02d}"
        " | SUCCESS | debug.log"
    ) in caplog.text


def test_unassigned_action(core, caplog):

    with caplog.at_level(logging.INFO):
        core.handle_event(ActionEvent(1, 1, 1))

    assert "[EXECUTION] ID: 01 | UNASSIGNED" in caplog.text

    assert "[DEBUG ACTION]" not in caplog.text


@pytest.mark.parametrize(
    "event",
    [
        PageEvent(1, 15, "0001"),
        NavigationEvent(NavigationDirection.NEXT),
        NavigationEvent(NavigationDirection.PREV),
        SystemEvent("READY"),
        FirmwareEvent("0.4"),
        DiagnosticEvent("TEST", "Testing LEDs"),
        InvalidEvent("Invalid message", "Invalid format"),
        UnknownEvent("Bootloader message")
    ]
)
def test_non_action_events_are_not_executed(
    core,
    event,
    monkeypatch
):

    execute = MagicMock()

    monkeypatch.setattr(
        core.action_engine,
        "execute",
        execute
    )

    core.handle_event(event)

    execute.assert_not_called()


def test_invalid_action_event_is_rejected(core, caplog):

    core.configure_demo_actions()

    with caplog.at_level(logging.INFO):
        core.handle_event(ActionEvent(90, 1, 1))

    assert "INVALID_EVENT" in caplog.text
    assert "[DEBUG ACTION]" not in caplog.text


def test_execution_failure_logging(core, caplog):

    core.action_engine.register_action(FailingAction())

    core.action_engine.bind_action(
        ActionBinding(1, "test.failure")
    )

    with caplog.at_level(logging.WARNING):
        core.handle_event(ActionEvent(1, 1, 1))

    assert "EXECUTION_ERROR" in caplog.text
    assert "Simulated action failure" in caplog.text


def test_complete_serial_action_pipeline(core, caplog):

    core.configure_demo_actions()

    core.serial_manager = MagicMock()

    messages = iter([
        "[SYSTEM] READY",
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
        "[ACTION] ID: 03 | PAGE: 1 | SW: 3",
        "[NAV] PREV",
        "[PAGE] 15/15 | BIN: 1111",
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6",
        "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
        "Bootloader message"
    ])

    def read_line():

        try:
            return next(messages)

        except StopIteration:
            core.running = False
            return None

    core.serial_manager.read_line.side_effect = read_line

    with caplog.at_level(logging.DEBUG):

        core.start()

        try:
            core.run(port="COM5")

        finally:
            core.stop()

    assert "[DEBUG ACTION] Hello from POIDE Deck!" in caplog.text

    assert "[DEBUG ACTION] POIDE Deck is alive!" in caplog.text

    assert "[EXECUTION] ID: 03 | UNASSIGNED" in caplog.text

    assert "[EVENT:NAVIGATION]" in caplog.text
    assert "[EVENT:PAGE]" in caplog.text
    assert "[INVALID]" in caplog.text
    assert "[UNKNOWN]" in caplog.text

    assert caplog.text.count("[DEBUG ACTION]") == 2
    assert caplog.text.count("[EXECUTION]") == 3

    core.serial_manager.connect.assert_called_once_with("COM5")
    core.serial_manager.disconnect.assert_called_once()

    assert core.running is False


def test_serial_pipeline_recovers_after_action_failure(
    core,
    caplog
):

    core.configure_demo_actions()

    core.action_engine.register_action(FailingAction())

    core.action_engine.bind_action(
        ActionBinding(1, "test.failure")
    )

    core.serial_manager = MagicMock()

    messages = iter([
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
        "[ACTION] ID: 02 | PAGE: 1 | SW: 2"
    ])

    def read_line():

        try:
            return next(messages)

        except StopIteration:
            core.running = False
            return None

    core.serial_manager.read_line.side_effect = read_line

    with caplog.at_level(logging.INFO):

        core.start()

        try:
            core.run(port="COM5")

        finally:
            core.stop()

    assert "EXECUTION_ERROR" in caplog.text

    assert (
        "[DEBUG ACTION] Second action executed!"
        in caplog.text
    )

    assert (
        "[EXECUTION] ID: 02 | SUCCESS | debug.log"
        in caplog.text
    )

    core.serial_manager.disconnect.assert_called_once()

    assert core.running is False
