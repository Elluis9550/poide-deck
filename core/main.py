
"""POIDE Deck Core entry point."""

import argparse
import logging

from pathlib import Path

import serial

from poide_core.core import PoideCore
from poide_core.config_models import ConfigError

DEFAULT_CONFIG_PATH = (
    Path(__file__).resolve().parent
    / "config"
    / "config.json"
)

def main() -> int:
    parser = argparse.ArgumentParser(
        description="POIDE Deck Core"
    )

    parser.add_argument(
        "--port",
        help="Manually specify a serial port",
    )

    config_group = parser.add_mutually_exclusive_group()

    config_group.add_argument(
        "--config",
        type=Path,
        help="Load a custom JSON configuration",
    )

    config_group.add_argument(
        "--demo",
        action="store_true",
        help="Enable temporary diagnostic demonstration actions",
    )

    config_group.add_argument(
        "--demo-keyboard",
        action="store_true",
        help="Enable temporary keyboard demonstration actions",
    )

    config_group.add_argument(
        "--demo-launcher",
        action="store_true",
        help="Enable temporary application and browser launcher actions",
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="[%(levelname)s] %(message)s",
    )

    core = PoideCore()

    try:
        if args.demo:
            core.configure_demo_actions()

        elif args.demo_keyboard:
            core.configure_keyboard_demo()

        elif args.demo_launcher:
            core.configure_launcher_demo()

        elif args.config is not None:
            core.load_configuration(args.config)

        else:
            core.load_configuration(
                DEFAULT_CONFIG_PATH,
                optional=True,
            )

        core.start()
        core.run(port=args.port)

    except KeyboardInterrupt:
        logging.info("Shutdown requested")

    except ConfigError as error:
        logging.error(
            "Configuration error: %s",
            error,
        )
        return 1

    except serial.SerialException as error:
        logging.error(
            "Serial communication error: %s",
            error,
        )
        return 1

    except Exception:
        logging.exception(
            "Unexpected application error"
        )
        return 1

    finally:
        core.stop()

    return 0

if __name__ == "__main__":
    raise SystemExit(main())