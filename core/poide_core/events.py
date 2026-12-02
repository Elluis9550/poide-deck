"""Structured event models for POIDE Deck Core."""

from dataclasses import dataclass
from enum import Enum


class EventType(str, Enum):
    ACTION = "action"
    NAVIGATION = "navigation"
    PAGE = "page"
    SYSTEM = "system"
    FIRMWARE = "firmware"
    DIAGNOSTIC = "diagnostic"
    UNKNOWN = "unknown"
    INVALID = "invalid"


class NavigationDirection(str, Enum):
    NEXT = "NEXT"
    PREV = "PREV"


@dataclass(frozen=True)
class ActionEvent:
    action_id: int
    page: int
    switch: int

    @property
    def type(self) -> EventType:
        return EventType.ACTION


@dataclass(frozen=True)
class NavigationEvent:
    direction: NavigationDirection

    @property
    def type(self) -> EventType:
        return EventType.NAVIGATION


@dataclass(frozen=True)
class PageEvent:
    page: int
    total_pages: int
    binary: str

    @property
    def type(self) -> EventType:
        return EventType.PAGE


@dataclass(frozen=True)
class SystemEvent:
    status: str

    @property
    def type(self) -> EventType:
        return EventType.SYSTEM


@dataclass(frozen=True)
class FirmwareEvent:
    version: str

    @property
    def type(self) -> EventType:
        return EventType.FIRMWARE


@dataclass(frozen=True)
class DiagnosticEvent:
    category: str
    message: str

    @property
    def type(self) -> EventType:
        return EventType.DIAGNOSTIC


@dataclass(frozen=True)
class UnknownEvent:
    raw: str

    @property
    def type(self) -> EventType:
        return EventType.UNKNOWN


@dataclass(frozen=True)
class InvalidEvent:
    raw: str
    reason: str

    @property
    def type(self) -> EventType:
        return EventType.INVALID


DeckEvent = (
    ActionEvent
    | NavigationEvent
    | PageEvent
    | SystemEvent
    | FirmwareEvent
    | DiagnosticEvent
    | UnknownEvent
    | InvalidEvent
)