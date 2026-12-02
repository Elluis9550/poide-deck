
"""Keyboard actions for POIDE Deck Core."""

import pyautogui

from typing import Any, Mapping

from poide_core.actions.base import BaseAction


SUPPORTED_KEYS = frozenset(
    key.lower()
    for key in pyautogui.KEYBOARD_KEYS
    if key.strip()
)


def normalize_key(key: Any) -> str:
    """Normalize and validate a keyboard key."""

    if not isinstance(key, str):
        raise TypeError("Keyboard key must be a string")

    normalized = key.strip().lower()

    if not normalized:
        raise ValueError("Keyboard key cannot be empty")

    if normalized not in SUPPORTED_KEYS:
        raise ValueError(
            f"Unsupported keyboard key: {normalized}"
        )

    return normalized


def normalize_hotkey(keys: Any) -> tuple[str, ...]:
    """Normalize and validate a keyboard combination."""

    if not isinstance(keys, (list, tuple)):
        raise TypeError(
            "Hotkey keys must be a list or tuple"
        )

    if len(keys) < 2:
        raise ValueError(
            "Hotkey requires at least two keys"
        )

    normalized = tuple(
        normalize_key(key)
        for key in keys
    )

    if len(set(normalized)) != len(normalized):
        raise ValueError(
            "Hotkey cannot contain duplicate keys"
        )

    return normalized



class KeyPressAction(BaseAction):
    """Execute a single keyboard key press."""

    @property
    def action_type(self) -> str:
        return "keyboard.press"

    def validate(
        self,
        parameters: Mapping[str, Any]
    ) -> None:

        if set(parameters) != {"key"}:
            raise ValueError(
                "Keyboard press requires only a key parameter"
            )

        normalize_key(parameters["key"])

    def execute(
        self,
        parameters: Mapping[str, Any]
    ) -> None:

        self.validate(parameters)

        key = normalize_key(parameters["key"])

        pyautogui.press(key)



class HotkeyAction(BaseAction):
    """Execute a keyboard shortcut."""

    @property
    def action_type(self) -> str:
        return "keyboard.hotkey"

    def validate(
        self,
        parameters: Mapping[str, Any]
    ) -> None:

        if set(parameters) != {"keys"}:
            raise ValueError(
                "Keyboard hotkey requires only a keys parameter"
            )

        normalize_hotkey(parameters["keys"])

    def execute(
        self,
        parameters: Mapping[str, Any]
    ) -> None:

        self.validate(parameters)

        keys = normalize_hotkey(parameters["keys"])

        pyautogui.hotkey(*keys)
