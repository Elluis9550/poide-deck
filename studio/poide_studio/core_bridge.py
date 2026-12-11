
"""Integration bridge between POIDE Deck Studio and Core."""

import sys


from .runtime_paths import is_packaged, resource_root


if not is_packaged():
    core_directory = resource_root() / "core"

    if not (core_directory / "poide_core" / "__init__.py").is_file():
        raise ImportError(
            f"POIDE Deck Core was not found at: {core_directory}"
        )

    core_path = str(core_directory)

    if core_path not in sys.path:
        sys.path.insert(0, core_path)


from poide_core import __version__ as CORE_VERSION

from poide_core.action_engine import ActionEngine

from poide_core.serial_manager import SerialManager
from poide_core.event_parser import EventParser

from poide_core.actions.debug import DebugAction

from poide_core.actions.keyboard import (
    KeyPressAction,
    HotkeyAction,
)

from poide_core.actions.launcher import (
    ApplicationLaunchAction,
    BrowserLaunchAction,
)


def create_action_engine() -> ActionEngine:
    """Create an empty action engine with built-in actions."""

    engine = ActionEngine()

    for action in (
        DebugAction(),
        KeyPressAction(),
        HotkeyAction(),
        ApplicationLaunchAction(),
        BrowserLaunchAction(),
    ):
        engine.register_action(action)

    return engine
