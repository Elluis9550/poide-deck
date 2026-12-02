"""Serial protocol parsing and event validation."""

import re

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
    DeckEvent,
)


class EventParser:

    TOTAL_PAGES = 15
    SWITCHES_PER_PAGE = 6
    MAX_ACTION_ID = TOTAL_PAGES * SWITCHES_PER_PAGE

    ACTION_PATTERN = re.compile(
        r"\[ACTION\] ID: ([0-9]{2})"
        r" \| PAGE: ([0-9]{1,2})"
        r" \| SW: ([0-9])"
    )

    PAGE_PATTERN = re.compile(
        r"\[PAGE\] ([0-9]{2})/([0-9]{2})"
        r" \| BIN: ([01]{4})"
    )

    NAV_PATTERN = re.compile(
        r"\[NAV\] (NEXT|PREV)"
    )

    FIRMWARE_PATTERN = re.compile(
        r"=== POIDE DECK v([0-9]+\.[0-9]+) ==="
    )

    DIAGNOSTIC_PATTERN = re.compile(
        r"\[(TEST|LED)\] (.+)"
    )

    def parse(self, message: str) -> DeckEvent:

        message = message.strip()

        if message.startswith("[ACTION]"):
            return self._parse_action(message)

        if message.startswith("[NAV]"):
            return self._parse_navigation(message)

        if message.startswith("[PAGE]"):
            return self._parse_page(message)

        if message.startswith("[SYSTEM]"):
            return self._parse_system(message)

        if message.startswith("=== POIDE DECK"):
            return self._parse_firmware(message)

        if message.startswith(("[TEST]", "[LED]")):
            return self._parse_diagnostic(message)

        return UnknownEvent(raw=message)

    def _parse_action(self, message: str) -> DeckEvent:

        match = self.ACTION_PATTERN.fullmatch(message)

        if match is None:
            return InvalidEvent(
                message, "Invalid action format"
            )

        action_id, page, switch = map(int, match.groups())

        if not 1 <= action_id <= self.MAX_ACTION_ID:
            return InvalidEvent(
                message, "Action ID out of range"
            )

        if not 1 <= page <= self.TOTAL_PAGES:
            return InvalidEvent(
                message, "Page out of range"
            )

        if not 1 <= switch <= self.SWITCHES_PER_PAGE:
            return InvalidEvent(
                message, "Switch out of range"
            )

        expected_id = (
            (page - 1) * self.SWITCHES_PER_PAGE + switch
        )

        if action_id != expected_id:
            return InvalidEvent(
                message, "Inconsistent action ID"
            )

        return ActionEvent(action_id, page, switch)

    def _parse_navigation(self, message: str) -> DeckEvent:

        match = self.NAV_PATTERN.fullmatch(message)

        if match is None:
            return InvalidEvent(
                message, "Invalid navigation direction"
            )

        return NavigationEvent(
            direction=NavigationDirection(match.group(1))
        )

    def _parse_page(self, message: str) -> DeckEvent:

        match = self.PAGE_PATTERN.fullmatch(message)

        if match is None:
            return InvalidEvent(
                message, "Invalid page format"
            )

        page = int(match.group(1))
        total_pages = int(match.group(2))
        binary = match.group(3)

        if total_pages != self.TOTAL_PAGES:
            return InvalidEvent(
                message, "Invalid total pages"
            )

        if not 1 <= page <= self.TOTAL_PAGES:
            return InvalidEvent(
                message, "Page out of range"
            )

        if int(binary, 2) != page:
            return InvalidEvent(
                message, "Inconsistent binary representation"
            )

        return PageEvent(page, total_pages, binary)

    def _parse_system(self, message: str) -> DeckEvent:

        if message == "[SYSTEM] READY":
            return SystemEvent(status="READY")

        return InvalidEvent(
            message, "Unknown system status"
        )

    def _parse_firmware(self, message: str) -> DeckEvent:

        match = self.FIRMWARE_PATTERN.fullmatch(message)

        if match is None:
            return InvalidEvent(
                message, "Invalid firmware format"
            )

        return FirmwareEvent(version=match.group(1))

    def _parse_diagnostic(self, message: str) -> DeckEvent:

        match = self.DIAGNOSTIC_PATTERN.fullmatch(message)

        if match is None:
            return InvalidEvent(
                message, "Invalid diagnostic format"
            )

        return DiagnosticEvent(
            category=match.group(1),
            message=match.group(2)
        )