"""Main application lifecycle for POIDE Deck Core."""

import logging
import time
from pathlib import Path


from poide_core import __version__
from poide_core.serial_manager import SerialManager

from poide_core.event_parser import EventParser
from poide_core.events import (
    DeckEvent,
    ActionEvent,
    InvalidEvent,
    UnknownEvent
)

from poide_core.action_engine import ActionEngine
from poide_core.action_models import ActionBinding, ActionStatus
from poide_core.actions.debug import DebugAction

from poide_core.actions.keyboard import (
    KeyPressAction,
    HotkeyAction
)

from poide_core.actions.launcher import (
    ApplicationLaunchAction,
    BrowserLaunchAction
)

from poide_core.config_manager import ConfigManager
from poide_core.config_models import DeckConfig, ConfigLoadError

logger = logging.getLogger(__name__)


class PoideCore:

    def __init__(self) -> None:
        self.running = False

        self.serial_manager = SerialManager()
        self.event_parser = EventParser()
        self.action_engine = ActionEngine()

        self._register_actions()

    def start(self) -> None:
        self.running = True

        logger.info(
            "POIDE Deck Core v%s initialized",
            __version__
        )

    def select_port(self) -> str | None:
        candidates = self.serial_manager.find_candidates()

        if not candidates:
            logger.warning("No compatible devices found")
            return None

        if len(candidates) == 1:
            return candidates[0]

        print("\nAvailable devices:")

        for index, port in enumerate(candidates, start=1):
            print(f"{index}. {port}")

        while True:
            choice = input("Select device (0 to cancel): ")

            if choice == "0":
                return None

            if choice.isdigit():
                index = int(choice) - 1

                if 0 <= index < len(candidates):
                    return candidates[index]

            print("Invalid selection")

    def handle_event(self, event: DeckEvent) -> None:

        if isinstance(event, InvalidEvent):
            logger.warning(
                "[INVALID] %s | Reason: %s",
                event.raw,
                event.reason
            )
            return

        if isinstance(event, UnknownEvent):
            logger.debug("[UNKNOWN] %s", event.raw)
            return

        logger.info(
            "[EVENT:%s] %s",
            event.type.value.upper(),
            event
        )

        if isinstance(event, ActionEvent):

            result = self.action_engine.execute(event)

            if result.status == ActionStatus.SUCCESS:

                logger.info(
                    "[EXECUTION] ID: %02d | SUCCESS | %s",
                    result.action_id,
                    result.action_type
                )

            elif result.status == ActionStatus.UNASSIGNED:

                logger.info(
                    "[EXECUTION] ID: %02d | UNASSIGNED",
                    result.action_id
                )

            else:

                action_id = (
                f"{result.action_id:02d}"
                if result.action_id is not None
                else "N/A"
                )

                logger.warning(
                    "[EXECUTION] ID: %s | %s | %s",
                    action_id,
                    result.status.value.upper(),
                    result.message
                )

    def _register_actions(self) -> None:

        self.action_engine.register_action(
            DebugAction()
        )
        self.action_engine.register_action(
            KeyPressAction()
        )
        self.action_engine.register_action(
            HotkeyAction()
        )
        self.action_engine.register_action(
            ApplicationLaunchAction()
        )
        self.action_engine.register_action(
            BrowserLaunchAction()
        )


    def load_configuration(
        self,
        path: str | Path,
        *,
        optional: bool = False,
    ) -> DeckConfig | None:
        """Load and apply a persistent configuration."""

        try:
            config = ConfigManager.load(path)

        except ConfigLoadError as error:
            if optional and isinstance(
                error.__cause__,
                FileNotFoundError,
            ):
                logger.info(
                    "No default configuration found: %s",
                    path,
                )
                return None

            raise

        ConfigManager.apply(
            config,
            self.action_engine,
        )

        logger.info(
            "Configuration loaded: %r | Bindings: %d",
            config.name,
            config.binding_count,
        )

        logger.info(
            "Configuration file: %s",
            path,
        )

        return config



    def configure_demo_actions(self) -> None:

        demo_bindings = (
            ActionBinding(
                1,
                "debug.log",
                {"message": "Hello from POIDE Deck!"}
            ),
            ActionBinding(
                2,
                "debug.log",
                {"message": "Second action executed!"}
            ),
            ActionBinding(
                90,
                "debug.log",
                {"message": "POIDE Deck is alive!"}
            )
        )

        for binding in demo_bindings:
            self.action_engine.bind_action(binding)

        logger.info("Demo actions configured")



    def configure_keyboard_demo(self) -> None:
        """Configure temporary keyboard demonstration actions."""

        demo_bindings = (
            ActionBinding(
                1,
                "keyboard.hotkey",
                {"keys": ["ctrl", "a"]}
            ),
            ActionBinding(
                2,
                "keyboard.hotkey",
                {"keys": ["ctrl", "c"]}
            ),
            ActionBinding(
                3,
                "keyboard.hotkey",
                {"keys": ["ctrl", "v"]}
            ),
            ActionBinding(
                4,
                "keyboard.press",
                {"key": "enter"}
            ),
            ActionBinding(
                5,
                "keyboard.press",
                {"key": "volumedown"}
            ),
            ActionBinding(
                6,
                "keyboard.press",
                {"key": "volumeup"}
            )
        )

        for binding in demo_bindings:
            self.action_engine.bind_action(binding)

        logger.info("Keyboard demo actions configured")



    def configure_launcher_demo(self) -> None:
        """Configure temporary application and browser actions."""

        demo_bindings = (
            ActionBinding(
                1,
                "application.launch",
                {"path": "notepad.exe"}
            ),
            ActionBinding(
                2,
                "application.launch",
                {"path": "calc.exe"}
            ),
            ActionBinding(
                3,
                "application.launch",
                {"path": "explorer.exe"}
            ),
            ActionBinding(
                4,
                "browser.open",
                {"url": "https://github.com"}
            ),
            ActionBinding(
                5,
                "browser.open",
                {
                    "url": "https://github.com/Elluis9550/poide-deck"
                }
            ),
            ActionBinding(
                6,
                "browser.open",
                {"url": "https://www.instagram.com/poide.co/"}
            )
        )

        for binding in demo_bindings:
            self.action_engine.bind_action(binding)

        logger.info("Launcher demo actions configured")


    def run(self, port: str | None = None) -> None:

        if port is None:
            port = self.select_port()

        if port is None:
            return

        self.serial_manager.connect(port)

        logger.info("Listening for serial events")

        while self.running:

            message = self.serial_manager.read_line()

            if message is not None:
                event = self.event_parser.parse(message)
                self.handle_event(event)

            else:
                time.sleep(0.01)

    def stop(self) -> None:
        self.running = False

        self.serial_manager.disconnect()

        logger.info("POIDE Deck Core stopped")