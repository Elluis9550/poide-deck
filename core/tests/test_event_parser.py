"""Unit tests for POIDE Deck event parsing."""

from dataclasses import FrozenInstanceError

import pytest

from poide_core.event_parser import EventParser
from poide_core.events import (
    ActionEvent,
    NavigationEvent,
    NavigationDirection,
    PageEvent,
    SystemEvent,
    FirmwareEvent,
    DiagnosticEvent,
    UnknownEvent,
    InvalidEvent,
    EventType,
)


@pytest.fixture
def parser():
    return EventParser()


# --------------------------------------------------
# Action events
# --------------------------------------------------

@pytest.mark.parametrize("page", range(1, 16))
@pytest.mark.parametrize("switch", range(1, 7))
def test_all_valid_actions(parser, page, switch):

    action_id = (page - 1) * 6 + switch

    message = (
        f"[ACTION] ID: {action_id:02d}"
        f" | PAGE: {page}"
        f" | SW: {switch}"
    )

    event = parser.parse(message)

    assert event == ActionEvent(action_id, page, switch)
    assert event.type == EventType.ACTION


@pytest.mark.parametrize(
    "message, reason",
    [
        (
            "[ACTION] ID: 00 | PAGE: 1 | SW: 1",
            "Action ID out of range",
        ),
        (
            "[ACTION] ID: 91 | PAGE: 15 | SW: 6",
            "Action ID out of range",
        ),
        (
            "[ACTION] ID: 01 | PAGE: 0 | SW: 1",
            "Page out of range",
        ),
        (
            "[ACTION] ID: 01 | PAGE: 16 | SW: 1",
            "Page out of range",
        ),
        (
            "[ACTION] ID: 01 | PAGE: 1 | SW: 0",
            "Switch out of range",
        ),
        (
            "[ACTION] ID: 01 | PAGE: 1 | SW: 7",
            "Switch out of range",
        ),
        (
            "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
            "Inconsistent action ID",
        ),
        (
            "[ACTION] ID: 01",
            "Invalid action format",
        ),
        (
            "[ACTION] ID: XX | PAGE: 1 | SW: 1",
            "Invalid action format",
        ),
        (
            "[ACTION] ID: 01 | PAGE: 1 | SW: 1 extra",
            "Invalid action format",
        ),
    ],
)
def test_invalid_actions(parser, message, reason):

    event = parser.parse(message)

    assert event == InvalidEvent(message, reason)
    assert event.type == EventType.INVALID


# --------------------------------------------------
# Page events
# --------------------------------------------------

@pytest.mark.parametrize("page", range(1, 16))
def test_all_valid_pages(parser, page):

    binary = f"{page:04b}"

    message = f"[PAGE] {page:02d}/15 | BIN: {binary}"

    event = parser.parse(message)

    assert event == PageEvent(page, 15, binary)
    assert event.type == EventType.PAGE


@pytest.mark.parametrize(
    "message, reason",
    [
        (
            "[PAGE] 00/15 | BIN: 0000",
            "Page out of range",
        ),
        (
            "[PAGE] 16/15 | BIN: 1111",
            "Page out of range",
        ),
        (
            "[PAGE] 01/16 | BIN: 0001",
            "Invalid total pages",
        ),
        (
            "[PAGE] 15/15 | BIN: 0001",
            "Inconsistent binary representation",
        ),
        (
            "[PAGE] 01/15 | BIN: 0002",
            "Invalid page format",
        ),
        (
            "[PAGE] 01/15 | BIN: 001",
            "Invalid page format",
        ),
    ],
)
def test_invalid_pages(parser, message, reason):

    assert parser.parse(message) == InvalidEvent(
        message, reason
    )


# --------------------------------------------------
# Navigation events
# --------------------------------------------------

@pytest.mark.parametrize(
    "direction",
    [
        NavigationDirection.NEXT,
        NavigationDirection.PREV,
    ],
)
def test_valid_navigation(parser, direction):

    event = parser.parse(f"[NAV] {direction.value}")

    assert event == NavigationEvent(direction)
    assert event.type == EventType.NAVIGATION


@pytest.mark.parametrize(
    "message",
    [
        "[NAV] UP",
        "[NAV] DOWN",
        "[NAV] next",
        "[NAV]",
    ],
)
def test_invalid_navigation(parser, message):

    assert parser.parse(message) == InvalidEvent(
        message,
        "Invalid navigation direction",
    )


# --------------------------------------------------
# System events
# --------------------------------------------------

def test_system_ready(parser):

    event = parser.parse("[SYSTEM] READY")

    assert event == SystemEvent("READY")
    assert event.type == EventType.SYSTEM


def test_invalid_system_status(parser):

    message = "[SYSTEM] UNKNOWN"

    assert parser.parse(message) == InvalidEvent(
        message,
        "Unknown system status",
    )


# --------------------------------------------------
# Firmware events
# --------------------------------------------------

def test_firmware_version(parser):

    event = parser.parse("=== POIDE DECK v0.4 ===")

    assert event == FirmwareEvent("0.4")
    assert event.type == EventType.FIRMWARE


def test_invalid_firmware_version(parser):

    message = "=== POIDE DECK vABC ==="

    assert parser.parse(message) == InvalidEvent(
        message,
        "Invalid firmware format",
    )


# --------------------------------------------------
# Diagnostic events
# --------------------------------------------------

@pytest.mark.parametrize(
    "category, message",
    [
        ("TEST", "Probando LEDs"),
        ("LED", "Valor 1 | GPIO 4"),
        ("LED", "Valor 2 | GPIO 22"),
        ("LED", "Valor 4 | GPIO 23"),
        ("LED", "Valor 8 | GPIO 13"),
    ],
)
def test_diagnostics(parser, category, message):

    event = parser.parse(f"[{category}] {message}")

    assert event == DiagnosticEvent(category, message)
    assert event.type == EventType.DIAGNOSTIC


def test_invalid_diagnostic(parser):

    assert parser.parse("[LED]") == InvalidEvent(
        "[LED]",
        "Invalid diagnostic format",
    )


# --------------------------------------------------
# Unknown events
# --------------------------------------------------

@pytest.mark.parametrize(
    "message",
    [
        "",
        "Random message",
        "configsip: 0, SPIWP:0xee",
        "rst:0x1 (POWERON_RESET)",
        "[UNSUPPORTED] DATA",
    ],
)
def test_unknown_messages(parser, message):

    event = parser.parse(message)

    assert event == UnknownEvent(message)
    assert event.type == EventType.UNKNOWN


# --------------------------------------------------
# Additional behavior
# --------------------------------------------------

def test_surrounding_whitespace(parser):

    message = "  [NAV] NEXT\r\n"

    assert parser.parse(message) == NavigationEvent(
        NavigationDirection.NEXT
    )


def test_event_immutability():

    event = ActionEvent(90, 15, 6)

    with pytest.raises(FrozenInstanceError):
        event.action_id = 1


def test_parser_is_stateless(parser):

    first = parser.parse(
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6"
    )

    parser.parse("[PAGE] 01/15 | BIN: 0001")
    parser.parse("[NAV] NEXT")
    parser.parse("Unknown message")

    second = parser.parse(
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6"
    )

    assert first == second