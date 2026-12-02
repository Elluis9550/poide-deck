
"""Integration tests for persistent configuration."""

import logging
import pytest

from unittest.mock import patch

import main as cli

from poide_core.core import PoideCore
from poide_core.action_models import ActionBinding
from poide_core.config_manager import ConfigManager
from poide_core.config_models import (
    DeckConfig,
    ConfigLoadError,
    ConfigValidationError,
)
from poide_core.events import ActionEvent
from poide_core.serial_manager import SerialManager


manager = ConfigManager()


@pytest.fixture
def core():
    return PoideCore()


@pytest.fixture
def engine(core):
    return core.action_engine


@pytest.fixture
def config():
    return DeckConfig(
        name="POIDE Integration",
        bindings=(
            ActionBinding(
                1,
                "debug.log",
                {"message": "Persistent configuration"},
            ),
            ActionBinding(
                90,
                "keyboard.hotkey",
                {"keys": ["win", "d"]},
            ),
        ),
    )


# ActionEngine transactional replacement


def test_replace_bindings(engine, config):
    engine.bind_action(
        ActionBinding(
            45, "debug.log",
            {"message": "Previous binding"},
        )
    )

    engine.replace_bindings(config.bindings)

    assert engine.list_bindings() == config.bindings
    assert engine.get_binding(45) is None


def test_replace_with_empty_bindings(engine, config):
    engine.replace_bindings(config.bindings)
    engine.replace_bindings(())

    assert engine.list_bindings() == ()


def test_replace_rejects_duplicate_ids(engine, config):
    engine.replace_bindings(config.bindings)

    original = engine.list_bindings()

    duplicate = ActionBinding(
        2, "debug.log",
        {"message": "Duplicate"},
    )

    with pytest.raises(ValueError):
        engine.replace_bindings(
            (duplicate, duplicate)
        )

    assert engine.list_bindings() == original


def test_replace_rejects_partial_configuration(
    engine, config
):
    engine.replace_bindings(config.bindings)

    original = engine.list_bindings()

    with pytest.raises(ValueError):
        engine.replace_bindings((
            ActionBinding(
                2, "debug.log",
                {"message": "Valid"},
            ),
            ActionBinding(
                3, "unknown.action", {},
            ),
        ))

    assert engine.list_bindings() == original


def test_replace_defensive_copy(engine, config):
    engine.replace_bindings(config.bindings)

    config.bindings[1].parameters["keys"].append("shift")

    assert engine.get_binding(90).parameters == {
        "keys": ["win", "d"]
    }


def test_replace_iterable_failure(engine, config):
    engine.replace_bindings(config.bindings)

    original = engine.list_bindings()

    def broken_bindings():
        yield ActionBinding(
            2, "debug.log",
            {"message": "Valid"},
        )

        raise RuntimeError("Iterator failure")

    with pytest.raises(RuntimeError):
        engine.replace_bindings(broken_bindings())

    assert engine.list_bindings() == original


def test_replace_preserves_action_registry(engine, config):
    registered = engine.list_actions()

    engine.replace_bindings(config.bindings)
    engine.replace_bindings(())

    assert engine.list_actions() == registered
    assert len(registered) == 5


# ConfigManager application


def test_apply_configuration(engine, config):
    manager.apply(config, engine)

    assert engine.list_bindings() == config.bindings

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.success


def test_apply_empty_configuration(engine, config):
    manager.apply(config, engine)
    manager.apply(DeckConfig(), engine)

    assert engine.list_bindings() == ()
    assert len(engine.list_actions()) == 5


def test_apply_invalid_engine(config):
    with pytest.raises(TypeError):
        manager.apply(config, None)


@pytest.mark.parametrize(
    "binding",
    [
        ActionBinding(
            2, "unknown.action", {},
        ),
        ActionBinding(
            2, "keyboard.press",
            {"key": "invalid_key"},
        ),
        ActionBinding(
            2, "keyboard.hotkey",
            {"keys": ["ctrl"]},
        ),
        ActionBinding(
            2, "browser.open",
            {"url": "file:///test"},
        ),
        ActionBinding(
            2, "debug.log",
            {"message": ""},
        ),
        ActionBinding(
            2, "application.launch",
            {"path": "notepad.txt"},
        ),
    ],
)
def test_apply_invalid_action_preserves_state(
    engine, config, binding
):
    manager.apply(config, engine)

    original = engine.list_bindings()

    invalid = DeckConfig(
        bindings=(
            ActionBinding(
                3, "debug.log",
                {"message": "Valid action"},
            ),
            binding,
        ),
    )

    with pytest.raises(ConfigValidationError):
        manager.apply(invalid, engine)

    assert engine.list_bindings() == original


def test_apply_defensive_copy(engine, config):
    manager.apply(config, engine)

    config.bindings[1].parameters["keys"].append("shift")

    assert engine.get_binding(90).parameters == {
        "keys": ["win", "d"]
    }


def test_apply_does_not_execute_actions(engine, config):
    action = engine.get_action("debug.log")

    with patch.object(action, "execute") as execute:
        manager.apply(config, engine)

        execute.assert_not_called()


# PoideCore configuration loading


def test_core_load_configuration(core, config, tmp_path):
    target = tmp_path / "config.json"

    manager.save(config, target)

    loaded = core.load_configuration(target)

    assert loaded == config
    assert core.action_engine.list_bindings() == config.bindings
    assert not core.running
    assert not core.serial_manager.is_connected


def test_core_optional_missing_configuration(core, tmp_path):
    target = tmp_path / "missing.json"

    result = core.load_configuration(
        target,
        optional=True,
    )

    assert result is None
    assert core.action_engine.list_bindings() == ()


def test_core_required_missing_configuration(core, tmp_path):
    target = tmp_path / "missing.json"

    with pytest.raises(ConfigLoadError):
        core.load_configuration(target)


def test_core_optional_invalid_configuration(core, tmp_path):
    target = tmp_path / "config.json"

    target.write_text(
        "{invalid}",
        encoding="utf-8",
    )

    with pytest.raises(ConfigLoadError):
        core.load_configuration(
            target,
            optional=True,
        )


def test_core_optional_permission_error(core, tmp_path):
    target = tmp_path / "config.json"

    with patch(
        "pathlib.Path.read_text",
        side_effect=PermissionError("Access denied"),
    ):
        with pytest.raises(ConfigLoadError):
            core.load_configuration(
                target,
                optional=True,
            )


def test_core_invalid_config_preserves_state(
    core, config, tmp_path
):
    manager.apply(config, core.action_engine)

    original = core.action_engine.list_bindings()

    invalid = DeckConfig(
        bindings=(
            ActionBinding(
                2, "unknown.action", {},
            ),
        ),
    )

    target = tmp_path / "config.json"

    manager.save(invalid, target)

    with pytest.raises(ConfigValidationError):
        core.load_configuration(target)

    assert core.action_engine.list_bindings() == original


def test_core_optional_missing_preserves_state(
    core, config, tmp_path
):
    manager.apply(config, core.action_engine)

    original = core.action_engine.list_bindings()

    result = core.load_configuration(
        tmp_path / "missing.json",
        optional=True,
    )

    assert result is None
    assert core.action_engine.list_bindings() == original


# CLI integration


@pytest.fixture
def cli_paths(tmp_path):
    paths = {
        "default": tmp_path / "config.json",
        "custom": tmp_path / "custom.json",
        "empty": tmp_path / "empty.json",
        "invalid": tmp_path / "invalid.json",
        "missing": tmp_path / "missing.json",
    }

    manager.save(
        DeckConfig(
            name="Custom",
            bindings=(
                ActionBinding(
                    90, "debug.log",
                    {"message": "Custom action"},
                ),
            ),
        ),
        paths["custom"],
    )

    manager.save(
        DeckConfig(),
        paths["empty"],
    )

    paths["invalid"].write_text(
        "{invalid}",
        encoding="utf-8",
    )

    return paths


def assert_cli(
    args,
    default_path,
    expected_code,
    expected_ids=None,
    expected_port=None,
):
    with patch.object(
        cli,
        "DEFAULT_CONFIG_PATH",
        default_path,
    ), patch(
        "sys.argv",
        ["main.py", *args],
    ), patch.object(
        PoideCore,
        "run",
        autospec=True,
    ) as run:

        try:
            code = cli.main()
        except SystemExit as error:
            code = error.code

        assert code == expected_code

        if expected_code == 0:
            assert run.call_count == 1

            instance = run.call_args.args[0]

            ids = tuple(
                binding.action_id
                for binding
                in instance.action_engine.list_bindings()
            )

            assert ids == expected_ids

            assert (
                run.call_args.kwargs["port"]
                == expected_port
            )

            assert not instance.running

        else:
            run.assert_not_called()


def test_cli_missing_default(cli_paths):
    assert_cli(
        [],
        cli_paths["default"],
        0,
        (),
    )


def test_cli_valid_default(cli_paths):
    manager.save(
        DeckConfig(
            bindings=(
                ActionBinding(
                    1, "debug.log",
                    {"message": "Default action"},
                ),
            ),
        ),
        cli_paths["default"],
    )

    assert_cli(
        [],
        cli_paths["default"],
        0,
        (1,),
    )


def test_cli_malformed_default(cli_paths):
    cli_paths["default"].write_text(
        "{invalid}",
        encoding="utf-8",
    )

    assert_cli(
        [],
        cli_paths["default"],
        1,
    )


def test_cli_invalid_default_action(cli_paths):
    manager.save(
        DeckConfig(
            bindings=(
                ActionBinding(
                    1, "unknown.action", {},
                ),
            ),
        ),
        cli_paths["default"],
    )

    assert_cli(
        [],
        cli_paths["default"],
        1,
    )


@pytest.mark.parametrize(
    "profile, code, ids",
    [
        ("custom", 0, (90,)),
        ("missing", 1, None),
        ("empty", 0, ()),
        ("invalid", 1, None),
    ],
)
def test_cli_custom_configuration(
    cli_paths, profile, code, ids
):
    cli_paths["default"].write_text(
        "{invalid}",
        encoding="utf-8",
    )

    assert_cli(
        ["--config", str(cli_paths[profile])],
        cli_paths["default"],
        code,
        ids,
    )


def test_cli_custom_configuration_with_port(cli_paths):
    assert_cli(
        [
            "--config",
            str(cli_paths["custom"]),
            "--port",
            "COM5",
        ],
        cli_paths["default"],
        0,
        (90,),
        expected_port="COM5",
    )


@pytest.mark.parametrize(
    "demo, ids",
    [
        ("--demo", (1, 2, 90)),
        ("--demo-keyboard", (1, 2, 3, 4, 5, 6)),
        ("--demo-launcher", (1, 2, 3, 4, 5, 6)),
    ],
)
def test_cli_demo_ignores_default(cli_paths, demo, ids):
    cli_paths["default"].write_text(
        "{invalid}",
        encoding="utf-8",
    )

    with patch(
        "poide_core.actions.launcher.resolve_executable",
        return_value=r"C:\Windows\System32\notepad.exe",
    ):
        assert_cli(
            [demo],
            cli_paths["default"],
            0,
            ids,
        )


@pytest.mark.parametrize(
    "demo",
    [
        "--demo",
        "--demo-keyboard",
        "--demo-launcher",
    ],
)
def test_cli_rejects_config_and_demo(cli_paths, demo):
    assert_cli(
        [
            "--config",
            str(cli_paths["custom"]),
            demo,
        ],
        cli_paths["default"],
        2,
    )


# Complete persistent configuration pipeline


def test_persistent_configuration_pipeline(
    tmp_path, caplog
):
    config = DeckConfig(
        name="Complete Pipeline",
        bindings=(
            ActionBinding(
                1, "debug.log",
                {"message": "Persistent pipeline OK"},
            ),
            ActionBinding(
                2, "keyboard.hotkey",
                {"keys": ["ctrl", "c"]},
            ),
            ActionBinding(
                3, "keyboard.press",
                {"key": "volumeup"},
            ),
            ActionBinding(
                4, "application.launch",
                {"path": "notepad.exe"},
            ),
            ActionBinding(
                90, "browser.open",
                {"url": "https://github.com"},
            ),
        ),
    )

    target = tmp_path / "config.json"

    manager.save(config, target)

    messages = [
        "=== POIDE DECK v0.4 ===",
        "[PAGE] 01/15 | BIN: 0001",
        "[SYSTEM] READY",
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
        "[ACTION] ID: 02 | PAGE: 1 | SW: 2",
        "[ACTION] ID: 03 | PAGE: 1 | SW: 3",
        "[ACTION] ID: 04 | PAGE: 1 | SW: 4",
        "[ACTION] ID: 05 | PAGE: 1 | SW: 5",
        "[NAV] PREV",
        "[PAGE] 15/15 | BIN: 1111",
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6",
        "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
        KeyboardInterrupt(),
    ]

    executable = r"C:\Windows\System32\notepad.exe"

    with (
        patch(
            "sys.argv",
            [
                "main.py",
                "--config", str(target),
                "--port", "COM5",
            ],
        ),
        patch.object(
            SerialManager, "connect",
        ) as connect,
        patch.object(
            SerialManager, "read_line",
            side_effect=messages,
        ),
        patch.object(
            SerialManager, "disconnect",
        ) as disconnect,
        patch(
            "poide_core.actions.keyboard.pyautogui.hotkey",
        ) as hotkey,
        patch(
            "poide_core.actions.keyboard.pyautogui.press",
        ) as press,
        patch(
            "poide_core.actions.launcher.resolve_executable",
            return_value=executable,
        ),
        patch(
            "poide_core.actions.launcher.subprocess.Popen",
        ) as launch,
        patch(
            "poide_core.actions.launcher.webbrowser.open",
            return_value=True,
        ) as browser,
        caplog.at_level(logging.INFO),
    ):
        code = cli.main()

    assert code == 0

    connect.assert_called_once_with("COM5")
    disconnect.assert_called_once()

    hotkey.assert_called_once_with("ctrl", "c")
    press.assert_called_once_with("volumeup")

    launch.assert_called_once_with(
        [executable],
        shell=False,
    )

    browser.assert_called_once_with(
        "https://github.com",
        new=2,
        autoraise=True,
    )

    assert "Configuration loaded" in caplog.text
    assert "Persistent pipeline OK" in caplog.text
    assert "ID: 01 | SUCCESS" in caplog.text
    assert "ID: 02 | SUCCESS" in caplog.text
    assert "ID: 03 | SUCCESS" in caplog.text
    assert "ID: 04 | SUCCESS" in caplog.text
    assert "ID: 05 | UNASSIGNED" in caplog.text
    assert "ID: 90 | SUCCESS" in caplog.text
    assert "[INVALID]" in caplog.text
    assert "Shutdown requested" in caplog.text
    assert "POIDE Deck Core stopped" in caplog.text
