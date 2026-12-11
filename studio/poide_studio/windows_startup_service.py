"""Per-user Windows startup integration for POIDE Deck Studio."""

import sys
import subprocess

from pathlib import Path


RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"

ENTRY_NAME = "POIDE Deck Studio"

MAX_COMMAND_LENGTH = 260


class StartupError(Exception):
    """Raised when Windows startup configuration fails."""


class WindowsStartupService:
    """Manage the application's per-user startup registration."""

    @property
    def available(self) -> bool:
        """Return whether Windows startup integration is supported."""

        return sys.platform == "win32"

    def startup_command(self) -> str:
        """Build the startup command for source or packaged execution."""

        executable = Path(sys.executable).resolve()

        if getattr(sys, "frozen", False):
            arguments = [str(executable)]

        else:
            pythonw = Path(sys.executable).with_name("pythonw.exe")

            entry_point = (
                Path(__file__).resolve().parents[1]
                / "main.py"
            )

            if not pythonw.is_file():
                raise StartupError(
                    "Windowless Python executable not found."
                )

            if not entry_point.is_file():
                raise StartupError(
                    "Studio entry point not found."
                )

            arguments = [
                str(pythonw.absolute()),
                str(entry_point),
            ]

        command = subprocess.list2cmdline(arguments)

        if len(command.encode("utf-16-le")) // 2 > MAX_COMMAND_LENGTH:
            raise StartupError(
                "Windows startup command exceeds the supported length."
            )

        return command

    def registered_command(self) -> str | None:
        """Read the application's current startup registration."""

        if not self.available:
            return None

        import winreg

        try:
            with winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                RUN_KEY,
                0,
                winreg.KEY_READ,
            ) as key:

                value, value_type = winreg.QueryValueEx(
                    key,
                    ENTRY_NAME,
                )

                if value_type != winreg.REG_SZ:
                    raise StartupError(
                        "Unexpected startup registry value type."
                    )

                return value

        except FileNotFoundError:
            return None

        except OSError as error:
            raise StartupError(
                f"Unable to read startup registration: {error}"
            ) from error

    def is_registered(self) -> bool:
        """Return whether the application's startup entry exists."""

        return self.registered_command() is not None

    def set_enabled(self, enabled: bool) -> None:
        """Register or remove the application startup entry."""

        if type(enabled) is not bool:
            raise StartupError(
                "Startup preference must be a boolean."
            )

        if not self.available:
            raise StartupError(
                "Windows startup integration is unavailable."
            )

        import winreg

        try:
            if enabled:

                command = self.startup_command()

                with winreg.CreateKeyEx(
                    winreg.HKEY_CURRENT_USER,
                    RUN_KEY,
                    0,
                    winreg.KEY_SET_VALUE,
                ) as key:

                    winreg.SetValueEx(
                        key,
                        ENTRY_NAME,
                        0,
                        winreg.REG_SZ,
                        command,
                    )

            else:

                try:
                    with winreg.OpenKey(
                        winreg.HKEY_CURRENT_USER,
                        RUN_KEY,
                        0,
                        winreg.KEY_SET_VALUE,
                    ) as key:

                        winreg.DeleteValue(
                            key,
                            ENTRY_NAME,
                        )

                except FileNotFoundError:
                    pass

        except OSError as error:
            raise StartupError(
                f"Unable to update startup registration: {error}"
            ) from error
