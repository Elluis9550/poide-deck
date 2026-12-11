"""Tests for Windows startup registration and command generation."""

import subprocess

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from poide_studio import windows_startup_service as startup_module

from poide_studio.windows_startup_service import (
    WindowsStartupService,
    StartupError,
    RUN_KEY,
    ENTRY_NAME,
)


@pytest.fixture
def service():
    return WindowsStartupService()


@pytest.fixture
def registry(monkeypatch):
    """Replace winreg completely without accessing Windows."""

    fake = MagicMock()

    fake.HKEY_CURRENT_USER = "HKCU"
    fake.KEY_READ = 1
    fake.KEY_SET_VALUE = 2
    fake.REG_SZ = 1

    key = MagicMock()

    fake.OpenKey.return_value.__enter__.return_value = key
    fake.CreateKeyEx.return_value.__enter__.return_value = key

    monkeypatch.setattr(
        startup_module,
        "sys",
        SimpleNamespace(platform="win32"),
    )

    monkeypatch.setitem(
        __import__("sys").modules,
        "winreg",
        fake,
    )

    return fake, key


@pytest.fixture
def source_environment(monkeypatch, tmp_path):
    scripts = tmp_path / "Virtual Environment" / "Scripts"
    scripts.mkdir(parents=True)

    python = scripts / "python.exe"
    pythonw = scripts / "pythonw.exe"

    python.touch()
    pythonw.touch()

    studio = tmp_path / "studio"
    package = studio / "poide_studio"

    package.mkdir(parents=True)

    entry = studio / "main.py"
    entry.touch()

    fake_sys = SimpleNamespace(
        platform="win32",
        executable=str(python),
        frozen=False,
    )

    monkeypatch.setattr(
        startup_module,
        "sys",
        fake_sys,
    )

    monkeypatch.setattr(
        startup_module,
        "__file__",
        str(package / "windows_startup_service.py"),
    )

    return pythonw, entry


def test_windows_startup_available(service, monkeypatch):
    monkeypatch.setattr(
        startup_module,
        "sys",
        SimpleNamespace(platform="win32"),
    )

    assert service.available


@pytest.mark.parametrize("platform", ["linux", "darwin"])
def test_unsupported_platform(service, monkeypatch, platform):
    monkeypatch.setattr(
        startup_module,
        "sys",
        SimpleNamespace(platform=platform),
    )

    assert not service.available
    assert service.registered_command() is None
    assert not service.is_registered()

    with pytest.raises(StartupError):
        service.set_enabled(True)


def test_source_startup_command(service, source_environment):
    pythonw, entry = source_environment

    expected = subprocess.list2cmdline([
        str(pythonw.absolute()),
        str(entry.resolve()),
    ])

    assert service.startup_command() == expected


def test_source_command_quotes_spaces(service, source_environment):
    command = service.startup_command()

    pythonw, _ = source_environment

    assert f'"{pythonw.absolute()}"' in command


def test_missing_pythonw_rejected(service, source_environment):
    pythonw, _ = source_environment

    pythonw.unlink()

    with pytest.raises(StartupError, match="Windowless Python"):
        service.startup_command()


def test_missing_entry_point_rejected(service, source_environment):
    _, entry = source_environment

    entry.unlink()

    with pytest.raises(StartupError, match="entry point"):
        service.startup_command()


def test_packaged_startup_command(service, monkeypatch, tmp_path):
    executable = tmp_path / "POIDE Deck Studio.exe"

    monkeypatch.setattr(
        startup_module,
        "sys",
        SimpleNamespace(
            platform="win32",
            executable=str(executable),
            frozen=True,
        ),
    )

    assert service.startup_command() == subprocess.list2cmdline([
        str(executable.resolve()),
    ])


def test_excessive_command_length_rejected(
    service, monkeypatch, tmp_path
):
    executable = tmp_path / ("a" * 240) / ("b" * 240) / "Deck.exe"

    monkeypatch.setattr(
        startup_module,
        "sys",
        SimpleNamespace(
            platform="win32",
            executable=str(executable),
            frozen=True,
        ),
    )

    with pytest.raises(StartupError, match="length"):
        service.startup_command()


def test_registered_command(service, registry):
    fake, key = registry

    fake.QueryValueEx.return_value = (
        "POIDE.exe",
        fake.REG_SZ,
    )

    assert service.registered_command() == "POIDE.exe"

    fake.OpenKey.assert_called_once_with(
        fake.HKEY_CURRENT_USER,
        RUN_KEY,
        0,
        fake.KEY_READ,
    )

    fake.QueryValueEx.assert_called_once_with(
        key,
        ENTRY_NAME,
    )


def test_existing_registration_detected(service, registry):
    fake, _ = registry

    fake.QueryValueEx.return_value = (
        "POIDE.exe",
        fake.REG_SZ,
    )

    assert service.is_registered()


def test_missing_registration(service, registry):
    fake, _ = registry

    fake.QueryValueEx.side_effect = FileNotFoundError()

    assert service.registered_command() is None
    assert not service.is_registered()


def test_missing_registry_key(service, registry):
    fake, _ = registry

    fake.OpenKey.side_effect = FileNotFoundError()

    assert service.registered_command() is None


def test_invalid_registry_value_type(service, registry):
    fake, _ = registry

    fake.QueryValueEx.return_value = ("POIDE.exe", 999)

    with pytest.raises(StartupError, match="value type"):
        service.registered_command()


def test_registry_read_failure(service, registry):
    fake, _ = registry

    fake.OpenKey.side_effect = PermissionError("Access denied")

    with pytest.raises(StartupError, match="Unable to read"):
        service.registered_command()


def test_enable_startup(service, registry):
    fake, key = registry

    with patch.object(
        service,
        "startup_command",
        return_value="POIDE.exe",
    ):
        service.set_enabled(True)

    fake.CreateKeyEx.assert_called_once_with(
        fake.HKEY_CURRENT_USER,
        RUN_KEY,
        0,
        fake.KEY_SET_VALUE,
    )

    fake.SetValueEx.assert_called_once_with(
        key,
        ENTRY_NAME,
        0,
        fake.REG_SZ,
        "POIDE.exe",
    )


def test_disable_startup(service, registry):
    fake, key = registry

    service.set_enabled(False)

    fake.OpenKey.assert_called_once_with(
        fake.HKEY_CURRENT_USER,
        RUN_KEY,
        0,
        fake.KEY_SET_VALUE,
    )

    fake.DeleteValue.assert_called_once_with(
        key,
        ENTRY_NAME,
    )


def test_disable_missing_registration_is_safe(service, registry):
    fake, _ = registry

    fake.DeleteValue.side_effect = FileNotFoundError()

    service.set_enabled(False)


def test_disable_missing_key_is_safe(service, registry):
    fake, _ = registry

    fake.OpenKey.side_effect = FileNotFoundError()

    service.set_enabled(False)

    fake.DeleteValue.assert_not_called()


@pytest.mark.parametrize("value", [None, 0, 1, "true", "false"])
def test_invalid_enabled_preference(service, registry, value):
    fake, _ = registry

    with pytest.raises(StartupError, match="boolean"):
        service.set_enabled(value)

    fake.CreateKeyEx.assert_not_called()
    fake.OpenKey.assert_not_called()


def test_registry_write_failure(service, registry):
    fake, _ = registry

    fake.SetValueEx.side_effect = PermissionError("Access denied")

    with patch.object(
        service,
        "startup_command",
        return_value="POIDE.exe",
    ):
        with pytest.raises(StartupError, match="Unable to update"):
            service.set_enabled(True)


def test_registry_delete_failure(service, registry):
    fake, _ = registry

    fake.DeleteValue.side_effect = PermissionError("Access denied")

    with pytest.raises(StartupError, match="Unable to update"):
        service.set_enabled(False)


def test_command_failure_prevents_registry_write(service, registry):
    fake, _ = registry

    with patch.object(
        service,
        "startup_command",
        side_effect=StartupError("Invalid command"),
    ):
        with pytest.raises(StartupError, match="Invalid command"):
            service.set_enabled(True)

    fake.CreateKeyEx.assert_not_called()
    fake.SetValueEx.assert_not_called()
