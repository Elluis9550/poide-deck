
"""Application and browser launcher actions."""

import subprocess
import webbrowser
import shutil

from pathlib import Path
from urllib.parse import urlsplit
from typing import Any, Mapping

from poide_core.actions.base import BaseAction


ALLOWED_EXECUTABLE_EXTENSIONS = frozenset({".exe"})

ALLOWED_URL_SCHEMES = frozenset({"http", "https"})


def resolve_executable(path: Any) -> str:
    """Validate and resolve an executable path."""

    if not isinstance(path, str):
        raise TypeError("Executable path must be a string")

    normalized = path.strip()

    if not normalized:
        raise ValueError("Executable path cannot be empty")

    if any(ord(char) < 32 for char in normalized):
        raise ValueError("Executable path contains control characters")

    candidate = Path(normalized)

    if candidate.suffix.lower() not in ALLOWED_EXECUTABLE_EXTENSIONS:
        raise ValueError("Only .exe applications are supported")

    if candidate.is_absolute():

        resolved = candidate

    else:

        if candidate.name != normalized or candidate.drive:
            raise ValueError(
                "Use an absolute path or executable name"
            )

        located = shutil.which(normalized)

        if located is None:
            raise ValueError(
                f"Executable not found: {normalized}"
            )

        resolved = Path(located)

    if not resolved.is_file():
        raise ValueError(
            f"Executable not found: {resolved}"
        )

    if resolved.suffix.lower() not in ALLOWED_EXECUTABLE_EXTENSIONS:
        raise ValueError("Invalid executable extension")

    return str(resolved.absolute())


def normalize_arguments(args: Any) -> tuple[str, ...]:
    """Validate application launch arguments."""

    if not isinstance(args, (list, tuple)):
        raise TypeError(
            "Application arguments must be a list or tuple"
        )

    for argument in args:

        if not isinstance(argument, str):
            raise TypeError(
                "Each application argument must be a string"
            )

        if "\x00" in argument:
            raise ValueError(
                "Application arguments cannot contain null characters"
            )

    return tuple(args)


def normalize_url(url: Any) -> str:
    """Validate an HTTP or HTTPS URL."""

    if not isinstance(url, str):
        raise TypeError("URL must be a string")

    normalized = url.strip()

    if not normalized:
        raise ValueError("URL cannot be empty")

    if any(
        char.isspace() or ord(char) < 32 or ord(char) == 127
        for char in normalized
    ):
        raise ValueError(
            "URL cannot contain whitespace or control characters"
        )

    if "\\" in normalized:
        raise ValueError("URL cannot contain backslashes")

    parsed = urlsplit(normalized)

    if parsed.scheme.lower() not in ALLOWED_URL_SCHEMES:
        raise ValueError("Only HTTP and HTTPS URLs are supported")

    if not parsed.hostname:
        raise ValueError("URL must contain a hostname")

    if parsed.username is not None or parsed.password is not None:
        raise ValueError("URL credentials are not supported")

    # Accessing port validates its format and range.
    _ = parsed.port

    return normalized



class ApplicationLaunchAction(BaseAction):
    """Launch an executable with optional arguments."""

    @property
    def action_type(self) -> str:
        return "application.launch"

    def validate(self, parameters: Mapping[str, Any]) -> None:

        if "path" not in parameters:
            raise ValueError(
                "Application launch requires a path parameter"
            )

        if not set(parameters).issubset({"path", "args"}):
            raise ValueError(
                "Unsupported application launch parameters"
            )

        resolve_executable(parameters["path"])

        normalize_arguments(parameters.get("args", []))

    def execute(self, parameters: Mapping[str, Any]) -> None:

        self.validate(parameters)

        executable = resolve_executable(parameters["path"])

        arguments = normalize_arguments(
            parameters.get("args", [])
        )

        subprocess.Popen(
            [executable, *arguments],
            shell=False
        )



class BrowserLaunchAction(BaseAction):
    """Open an HTTP or HTTPS URL in the default browser."""

    @property
    def action_type(self) -> str:
        return "browser.open"

    def validate(self, parameters: Mapping[str, Any]) -> None:

        if set(parameters) != {"url"}:
            raise ValueError(
                "Browser launch requires only a URL parameter"
            )

        normalize_url(parameters["url"])

    def execute(self, parameters: Mapping[str, Any]) -> None:

        self.validate(parameters)

        url = normalize_url(parameters["url"])

        opened = webbrowser.open(
            url,
            new=2,
            autoraise=True
        )

        if not opened:
            raise RuntimeError(
                "Unable to open URL in the default browser"
            )
