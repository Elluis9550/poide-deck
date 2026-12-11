"""Installer lifecycle and startup synchronization tests."""

import ast
import logging

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import pytest

from poide_studio.application_settings_service import (
    ApplicationSettingsService,
)

from poide_studio.windows_startup_service import (
    WindowsStartupService,
    StartupError,
)


ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / "studio" / "main.py"
SPEC = ROOT / "installer" / "poide-deck.iss"


@pytest.fixture(scope="module")
def specification():
    return SPEC.read_text(encoding="utf-8-sig")


@pytest.fixture
def synchronization():
    """Exercise the actual synchronization branch in main.py."""

    tree = ast.parse(MAIN.read_text(encoding="utf-8-sig"))

    branches = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.If)
        and isinstance(node.test, ast.Compare)
        and isinstance(node.test.left, ast.Constant)
        and node.test.left.value
        == "--sync-startup-registration"
    ]

    assert len(branches) == 1

    function = ast.parse(
        "def run_synchronization():\n    pass\n"
    )

    function.body[0].body = [
        branches[0],
        ast.Return(value=ast.Constant(value=99)),
    ]

    ast.fix_missing_locations(function)

    instance = Mock()

    runtime = SimpleNamespace(
        argv=["Studio.exe", "--sync-startup-registration"],
        frozen=True,
    )

    namespace = {
        "sys": runtime,
        "logging": logging,
        "instance_service": instance,
    }

    exec(compile(function, str(MAIN), "exec"), namespace)

    return SimpleNamespace(
        run=namespace["run_synchronization"],
        instance=instance,
        runtime=runtime,
    )


@pytest.mark.parametrize("enabled", [True, False])
def test_startup_preference_synchronized(
    synchronization, enabled
):
    settings = SimpleNamespace(
        start_with_windows=enabled
    )

    with patch.object(
        ApplicationSettingsService,
        "load",
        return_value=settings,
    ) as load:
        with patch.object(
            WindowsStartupService,
            "available",
            True,
        ):
            with patch.object(
                WindowsStartupService,
                "set_enabled",
            ) as update:

                assert synchronization.run() == 0

    load.assert_called_once()
    update.assert_called_once_with(enabled)

    synchronization.instance.stop.assert_called_once()


def test_source_execution_rejected(synchronization):
    synchronization.runtime.frozen = False

    with patch.object(
        WindowsStartupService, "set_enabled"
    ) as update:

        assert synchronization.run() == 1

    update.assert_not_called()
    synchronization.instance.stop.assert_called_once()


def test_normal_execution_bypasses_synchronization(
    synchronization
):
    synchronization.runtime.argv = ["Studio.exe"]

    with patch.object(
        WindowsStartupService, "set_enabled"
    ) as update:

        assert synchronization.run() == 99

    update.assert_not_called()
    synchronization.instance.stop.assert_not_called()


def test_unsupported_platform_rejected(synchronization):
    with patch.object(
        ApplicationSettingsService,
        "load",
        return_value=SimpleNamespace(
            start_with_windows=True
        ),
    ):
        with patch.object(
            WindowsStartupService, "available", False
        ):
            with patch.object(
                WindowsStartupService, "set_enabled"
            ) as update:

                assert synchronization.run() == 1

    update.assert_not_called()
    synchronization.instance.stop.assert_called_once()


def test_settings_load_failure(synchronization):
    with patch.object(
        ApplicationSettingsService,
        "load",
        side_effect=ValueError("Invalid preferences"),
    ):
        with patch.object(
            WindowsStartupService, "set_enabled"
        ) as update:

            assert synchronization.run() == 1

    update.assert_not_called()
    synchronization.instance.stop.assert_called_once()


def test_registry_failure(synchronization):
    with patch.object(
        ApplicationSettingsService,
        "load",
        return_value=SimpleNamespace(
            start_with_windows=True
        ),
    ):
        with patch.object(
            WindowsStartupService, "available", True
        ):
            with patch.object(
                WindowsStartupService,
                "set_enabled",
                side_effect=StartupError(
                    "Simulated registry failure"
                ),
            ):

                assert synchronization.run() == 1

    synchronization.instance.stop.assert_called_once()


def test_synchronization_does_not_save_preferences(
    synchronization
):
    with patch.object(
        ApplicationSettingsService,
        "load",
        return_value=SimpleNamespace(
            start_with_windows=True
        ),
    ):
        with patch.object(
            ApplicationSettingsService, "save"
        ) as save:
            with patch.object(
                WindowsStartupService, "available", True
            ):
                with patch.object(
                    WindowsStartupService, "set_enabled"
                ):

                    assert synchronization.run() == 0

    save.assert_not_called()


def test_installer_uses_existing_startup_service(
    specification
):
    assert "'--sync-startup-registration'" in specification
    assert "ewWaitUntilTerminated" in specification
    assert "if ResultCode = 0 then" in specification


def test_postinstall_synchronization(specification):
    assert "if CurStep = ssPostInstall then" in specification
    assert "MigrateStartupRegistration;" in specification


def test_postuninstall_cleanup(specification):
    assert (
        "if CurUninstallStep = usPostUninstall then"
        in specification
    )

    assert "RemoveInstalledStartupRegistration;" in specification


def test_current_user_registry_scope(specification):
    assert r"Software\Microsoft\Windows\CurrentVersion\Run" in specification
    assert "StartupEntry = 'POIDE Deck Studio';" in specification
    assert "HKCU" in specification
    assert "HKLM" not in specification


def test_startup_cleanup_checks_command_ownership(
    specification
):
    assert (
        "CompareText(RegisteredCommand, ExpectedCommand) <> 0"
        in specification
    )

    assert (
        "Startup registration belongs to another executable."
        in specification
    )


def test_startup_cleanup_handles_unquoted_command(
    specification
):
    assert (
        "CompareText(\n"
        "      RegisteredCommand,\n"
        "      ExpandConstant('{app}\\{#MyAppExeName}')\n"
        "    ) <> 0"
    ) in specification


def test_startup_cleanup_removes_only_named_value(
    specification
):
    assert "RegDeleteValue(" in specification
    assert "RegDeleteKey" not in specification


@pytest.mark.parametrize(
    "message",
    [
        "english.StartupMigrationFailed",
        "spanish.StartupMigrationFailed",
        "english.StartupCleanupFailed",
        "spanish.StartupCleanupFailed",
    ],
)
def test_localized_lifecycle_error_feedback(
    specification, message
):
    assert f"{message}=" in specification
