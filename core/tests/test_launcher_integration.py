
"""Integration tests for POIDE Deck launcher actions."""

import logging

from unittest.mock import patch

import pytest

from poide_core.core import PoideCore
from poide_core.action_models import (
    ActionBinding,
    ActionStatus,
)
from poide_core.events import (
    ActionEvent,
    NavigationEvent,
    NavigationDirection,
    PageEvent,
)
from poide_core.actions.launcher import resolve_executable


# Fixtures


@pytest.fixture
def core():
    return PoideCore()


@pytest.fixture
def demo_core():
    core = PoideCore()
    core.configure_launcher_demo()
    return core


# Registration and configuration


def test_registered_actions(core):
    assert core.action_engine.list_actions() == (
        "application.launch",
        "browser.open",
        "debug.log",
        "keyboard.hotkey",
        "keyboard.press",
    )


def test_no_default_bindings(core):
    assert core.action_engine.list_bindings() == ()


def test_launcher_demo_binding_ids(demo_core):
    bindings = demo_core.action_engine.list_bindings()

    assert [binding.action_id for binding in bindings] == [
        1, 2, 3, 4, 5, 6
    ]


@pytest.mark.parametrize(
    "action_id, action_type, parameters",
    [
        (1, "application.launch", {"path": "notepad.exe"}),
        (2, "application.launch", {"path": "calc.exe"}),
        (3, "application.launch", {"path": "explorer.exe"}),
        (4, "browser.open", {"url": "https://github.com"}),
        (
            5,
            "browser.open",
            {"url": "https://github.com/Elluis9550/poide-deck"},
        ),
        (
            6,
            "browser.open",
            {"url": "https://www.instagram.com/poide.co/"},
        ),
    ],
)
def test_launcher_demo_binding(
    demo_core,
    action_id,
    action_type,
    parameters,
):
    binding = demo_core.action_engine.get_binding(action_id)

    assert binding.action_type == action_type
    assert binding.parameters == parameters


def test_launcher_demo_not_persistent(demo_core):
    assert len(demo_core.action_engine.list_bindings()) == 6

    new_core = PoideCore()

    assert new_core.action_engine.list_bindings() == ()


def test_debug_demo_preserved(core):
    core.configure_demo_actions()

    bindings = core.action_engine.list_bindings()

    assert [binding.action_id for binding in bindings] == [
        1, 2, 90
    ]

    assert all(
        binding.action_type == "debug.log"
        for binding in bindings
    )


def test_keyboard_demo_preserved(core):
    core.configure_keyboard_demo()

    bindings = core.action_engine.list_bindings()

    assert len(bindings) == 6

    assert all(
        binding.action_type.startswith("keyboard.")
        for binding in bindings
    )


# Action execution


@pytest.mark.parametrize(
    "action_id, executable",
    [
        (1, "notepad.exe"),
        (2, "calc.exe"),
        (3, "explorer.exe"),
    ],
)
def test_application_execution(
    demo_core,
    action_id,
    executable,
):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as mocked:

        result = demo_core.action_engine.execute(
            ActionEvent(action_id, 1, action_id)
        )

        assert result.status == ActionStatus.SUCCESS
        assert result.action_type == "application.launch"

        mocked.assert_called_once_with(
            [resolve_executable(executable)],
            shell=False,
        )


@pytest.mark.parametrize(
    "action_id, url",
    [
        (4, "https://github.com"),
        (5, "https://github.com/Elluis9550/poide-deck"),
        (6, "https://www.instagram.com/poide.co/"),
    ],
)
def test_browser_execution(demo_core, action_id, url):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ) as mocked:

        result = demo_core.action_engine.execute(
            ActionEvent(action_id, 1, action_id)
        )

        assert result.status == ActionStatus.SUCCESS
        assert result.action_type == "browser.open"

        mocked.assert_called_once_with(
            url,
            new=2,
            autoraise=True,
        )


def test_unassigned_launcher_action(demo_core):
    result = demo_core.action_engine.execute(
        ActionEvent(90, 15, 6)
    )

    assert result.status == ActionStatus.UNASSIGNED


def test_application_on_last_page(core):
    core.action_engine.bind_action(
        ActionBinding(
            90,
            "application.launch",
            {"path": "notepad.exe"},
        )
    )

    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as mocked:

        result = core.action_engine.execute(
            ActionEvent(90, 15, 6)
        )

        assert result.status == ActionStatus.SUCCESS

        mocked.assert_called_once_with(
            [resolve_executable("notepad.exe")],
            shell=False,
        )


def test_browser_on_last_page(core):
    core.action_engine.bind_action(
        ActionBinding(
            90,
            "browser.open",
            {"url": "https://github.com"},
        )
    )

    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ) as mocked:

        result = core.action_engine.execute(
            ActionEvent(90, 15, 6)
        )

        assert result.status == ActionStatus.SUCCESS

        mocked.assert_called_once_with(
            "https://github.com",
            new=2,
            autoraise=True,
        )


# Validation and error handling


def test_invalid_application_binding(core):
    with pytest.raises(ValueError):
        core.action_engine.bind_action(
            ActionBinding(
                1,
                "application.launch",
                {"path": "script.bat"},
            )
        )

    assert core.action_engine.get_binding(1) is None


def test_invalid_browser_binding(core):
    with pytest.raises(ValueError):
        core.action_engine.bind_action(
            ActionBinding(
                1,
                "browser.open",
                {"url": "javascript:alert(1)"},
            )
        )

    assert core.action_engine.get_binding(1) is None


def test_invalid_event_does_not_launch(demo_core):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as app_mock, patch(
        "poide_core.actions.launcher.webbrowser.open"
    ) as browser_mock:

        result = demo_core.action_engine.execute(
            ActionEvent(1, 15, 6)
        )

        assert result.status == ActionStatus.INVALID_EVENT

        app_mock.assert_not_called()
        browser_mock.assert_not_called()


def test_application_execution_failure(demo_core):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen",
        side_effect=OSError("Application failed"),
    ):
        result = demo_core.action_engine.execute(
            ActionEvent(1, 1, 1)
        )

    assert result.status == ActionStatus.EXECUTION_ERROR
    assert "Application failed" in result.message


def test_browser_false_result(demo_core):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=False,
    ):
        result = demo_core.action_engine.execute(
            ActionEvent(4, 1, 4)
        )

    assert result.status == ActionStatus.EXECUTION_ERROR
    assert "Unable to open URL" in result.message


def test_browser_execution_failure(demo_core):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        side_effect=OSError("Browser failed"),
    ):
        result = demo_core.action_engine.execute(
            ActionEvent(4, 1, 4)
        )

    assert result.status == ActionStatus.EXECUTION_ERROR
    assert "Browser failed" in result.message


def test_executable_removed_after_binding(core, tmp_path):
    executable = tmp_path / "temporary.exe"
    executable.touch()

    core.action_engine.bind_action(
        ActionBinding(
            1,
            "application.launch",
            {"path": str(executable)},
        )
    )

    executable.unlink()

    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as mocked:

        result = core.action_engine.execute(
            ActionEvent(1, 1, 1)
        )

        assert result.status == ActionStatus.INVALID_PARAMETERS

        mocked.assert_not_called()


def test_recovery_after_launch_failure(demo_core):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen",
        side_effect=OSError("Application failed"),
    ):
        failed = demo_core.action_engine.execute(
            ActionEvent(1, 1, 1)
        )

    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ):
        recovered = demo_core.action_engine.execute(
            ActionEvent(4, 1, 4)
        )

    assert failed.status == ActionStatus.EXECUTION_ERROR
    assert recovered.status == ActionStatus.SUCCESS


# PoideCore integration


def test_core_application_success_log(demo_core, caplog):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ), caplog.at_level(logging.INFO):

        demo_core.handle_event(ActionEvent(1, 1, 1))

    assert (
        "[EXECUTION] ID: 01 | SUCCESS | application.launch"
        in caplog.text
    )


def test_core_browser_success_log(demo_core, caplog):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ), caplog.at_level(logging.INFO):

        demo_core.handle_event(ActionEvent(4, 1, 4))

    assert (
        "[EXECUTION] ID: 04 | SUCCESS | browser.open"
        in caplog.text
    )


def test_core_launcher_failure_log(demo_core, caplog):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=False,
    ), caplog.at_level(logging.WARNING):

        demo_core.handle_event(ActionEvent(4, 1, 4))

    assert (
        "[EXECUTION] ID: 04 | EXECUTION_ERROR"
        in caplog.text
    )


@pytest.mark.parametrize(
    "event",
    [
        NavigationEvent(NavigationDirection.NEXT),
        NavigationEvent(NavigationDirection.PREV),
        PageEvent(15, 15, "1111"),
    ],
)
def test_navigation_does_not_launch(demo_core, event):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as app_mock, patch(
        "poide_core.actions.launcher.webbrowser.open"
    ) as browser_mock:

        demo_core.handle_event(event)

        app_mock.assert_not_called()
        browser_mock.assert_not_called()


def test_complete_launcher_pipeline(demo_core, caplog):
    messages = iter([
        "[SYSTEM] READY",
        "[PAGE] 01/15 | BIN: 0001",
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
        "[ACTION] ID: 04 | PAGE: 1 | SW: 4",
        "[NAV] PREV",
        "[PAGE] 15/15 | BIN: 1111",
        "[ACTION] ID: 90 | PAGE: 15 | SW: 6",
        "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
    ])

    def read_line():
        try:
            return next(messages)
        except StopIteration:
            demo_core.running = False
            return None

    with patch.object(
        demo_core.serial_manager,
        "connect",
    ) as connect_mock, patch.object(
        demo_core.serial_manager,
        "read_line",
        side_effect=read_line,
    ), patch.object(
        demo_core.serial_manager,
        "disconnect",
    ) as disconnect_mock, patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as app_mock, patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ) as browser_mock, caplog.at_level(logging.INFO):

        demo_core.start()

        try:
            demo_core.run(port="COM5")
        finally:
            demo_core.stop()

        connect_mock.assert_called_once_with("COM5")
        disconnect_mock.assert_called_once()

        app_mock.assert_called_once_with(
            [resolve_executable("notepad.exe")],
            shell=False,
        )

        browser_mock.assert_called_once_with(
            "https://github.com",
            new=2,
            autoraise=True,
        )

    assert "[EXECUTION] ID: 90 | UNASSIGNED" in caplog.text
    assert "[INVALID]" in caplog.text
    assert demo_core.running is False
