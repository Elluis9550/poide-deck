"""Integration tests for POIDE Deck event processing."""

import logging
from unittest.mock import MagicMock

import pytest

from poide_core.core import PoideCore
from poide_core.events import (
    ActionEvent,
    InvalidEvent,
    UnknownEvent,
)


@pytest.fixture
def core():
    return PoideCore()


def test_valid_event_logging(core, caplog):

    with caplog.at_level(logging.INFO):
        core.handle_event(ActionEvent(90, 15, 6))

    assert "[EVENT:ACTION]" in caplog.text
    assert "action_id=90" in caplog.text


def test_invalid_event_logging(core, caplog):

    event = InvalidEvent(
        raw="[ACTION] INVALID",
        reason="Invalid action format",
    )

    with caplog.at_level(logging.WARNING):
        core.handle_event(event)

    assert "[INVALID]" in caplog.text
    assert "Invalid action format" in caplog.text

    assert any(
        record.levelno == logging.WARNING
        for record in caplog.records
    )


def test_unknown_event_logging(core, caplog):

    with caplog.at_level(logging.DEBUG):
        core.handle_event(
            UnknownEvent("Bootloader message")
        )

    assert "[UNKNOWN]" in caplog.text
    assert "Bootloader message" in caplog.text


def test_unknown_event_hidden_at_info(core, caplog):

    with caplog.at_level(logging.INFO):
        core.handle_event(
            UnknownEvent("Bootloader message")
        )

    assert "[UNKNOWN]" not in caplog.text


def test_serial_event_pipeline(core, caplog):

    core.serial_manager = MagicMock()

    messages = iter([
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6",
        "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
        "Bootloader message",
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

    core.serial_manager.connect.assert_called_once_with(
        "COM5"
    )

    core.serial_manager.disconnect.assert_called_once()

    assert "[EVENT:ACTION]" in caplog.text
    assert "[INVALID]" in caplog.text
    assert "[UNKNOWN]" in caplog.text

    assert caplog.text.count("[EVENT:ACTION]") == 1
    assert core.running is False