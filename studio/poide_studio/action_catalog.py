
"""Presentation catalogs for POIDE Deck Studio."""

from .core_bridge import ActionEngine

from poide_core.actions.keyboard import (
    SUPPORTED_KEYS,
    normalize_key,
)


ACTION_LABELS = {
    "debug.log": "Debug Message",
    "keyboard.press": "Key Press",
    "keyboard.hotkey": "Keyboard Shortcut",
    "application.launch": "Launch Application",
    "browser.open": "Open Website",
}


KEY_LABELS = {
    # Modifiers
    "ctrl": "Ctrl",
    "ctrlleft": "Left Ctrl",
    "ctrlright": "Right Ctrl",
    "shift": "Shift",
    "shiftleft": "Left Shift",
    "shiftright": "Right Shift",
    "alt": "Alt",
    "altleft": "Left Alt",
    "altright": "Right Alt",
    "win": "Win",
    "winleft": "Left Win",
    "winright": "Right Win",

    # Editing
    "enter": "Enter",
    "return": "Return",
    "esc": "Esc",
    "escape": "Escape",
    "space": "Space",
    "tab": "Tab",
    "backspace": "Backspace",
    "delete": "Delete",
    "del": "Del",
    "insert": "Insert",

    # Navigation
    "up": "Up",
    "down": "Down",
    "left": "Left",
    "right": "Right",
    "home": "Home",
    "end": "End",
    "pageup": "Page Up",
    "pagedown": "Page Down",
    "pgup": "PgUp",
    "pgdn": "PgDn",

    # Multimedia
    "volumedown": "Volume Down",
    "volumeup": "Volume Up",
    "volumemute": "Mute",
    "playpause": "Play/Pause",
    "nexttrack": "Next Track",
    "prevtrack": "Previous Track",
    "stop": "Stop",

    # System
    "capslock": "Caps Lock",
    "numlock": "Num Lock",
    "scrolllock": "Scroll Lock",
    "printscreen": "Print Screen",
    "pause": "Pause",
    "sleep": "Sleep",

    # Browser
    "browserback": "Browser Back",
    "browserforward": "Browser Forward",
    "browserrefresh": "Browser Refresh",
    "browserhome": "Browser Home",
    "browsersearch": "Browser Search",
    "browserfavorites": "Browser Favorites",
}


def build_action_catalog(
    engine: ActionEngine,
) -> list[dict[str, str]]:
    """Build presentation entries for registered actions."""

    registered = set(engine.list_actions())

    catalog = [
        {
            "actionType": "",
            "label": "Unassigned",
        }
    ]

    for action_type, label in ACTION_LABELS.items():
        if action_type in registered:
            catalog.append({
                "actionType": action_type,
                "label": label,
            })

    # Include additional registered action types without
    # requiring a presentation label in advance.

    additional = registered.difference(ACTION_LABELS)

    for action_type in sorted(additional):
        catalog.append({
            "actionType": action_type,
            "label": action_type,
        })

    return catalog


def format_key_label(key: str) -> str:
    """Return a user-facing label for a supported key."""

    if key in KEY_LABELS:
        return KEY_LABELS[key]

    if len(key) == 1 and key.isalpha():
        return key.upper()

    if key.startswith("f") and key[1:].isdigit():
        return key.upper()

    return key


def build_key_catalog() -> list[dict[str, str]]:
    """Build the key catalog using Core's own validator."""

    valid_keys = set()

    for candidate in SUPPORTED_KEYS:
        try:
            normalized = normalize_key(candidate)

        except (TypeError, ValueError):
            continue

        valid_keys.add(normalized)

    return [
        {
            "value": key,
            "label": format_key_label(key),
        }
        for key in sorted(valid_keys)
    ]
