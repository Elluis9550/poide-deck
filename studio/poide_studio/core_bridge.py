
"""Integration bridge between POIDE Deck Studio and Core."""

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CORE_DIR = PROJECT_ROOT / "core"


if not (CORE_DIR / "poide_core" / "__init__.py").is_file():
    raise ImportError(
        f"POIDE Deck Core was not found at: {CORE_DIR}"
    )

core_path = str(CORE_DIR)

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
