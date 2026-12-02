
"""Unit tests for application and browser launcher actions."""

from unittest.mock import patch

import pytest

from poide_core.actions.base import BaseAction
from poide_core.actions.launcher import (
    resolve_executable,
    normalize_arguments,
    normalize_url,
    ApplicationLaunchAction,
    BrowserLaunchAction,
)


# Fixtures


@pytest.fixture
def executable(tmp_path):
    path = tmp_path / "POIDE Test.exe"
    path.touch()
    return path


@pytest.fixture
def app():
    return ApplicationLaunchAction()


@pytest.fixture
def browser():
    return BrowserLaunchAction()


# Executable validation


def test_absolute_executable(executable):
    assert resolve_executable(str(executable)) == str(executable)


def test_executable_lookup(executable):
    with patch(
        "poide_core.actions.launcher.shutil.which",
        return_value=str(executable),
    ) as mocked:
        assert resolve_executable("test.exe") == str(executable)
        mocked.assert_called_once_with("test.exe")


def test_executable_whitespace(executable):
    assert resolve_executable(
        f"  {executable}  "
    ) == str(executable)


def test_executable_not_found():
    with patch(
        "poide_core.actions.launcher.shutil.which",
        return_value=None,
    ):
        with pytest.raises(ValueError):
            resolve_executable("missing.exe")


def test_missing_absolute_executable(tmp_path):
    with pytest.raises(ValueError):
        resolve_executable(str(tmp_path / "missing.exe"))


def test_directory_is_not_executable(tmp_path):
    directory = tmp_path / "folder.exe"
    directory.mkdir()

    with pytest.raises(ValueError):
        resolve_executable(str(directory))


def test_resolved_invalid_extension(tmp_path):
    path = tmp_path / "script.bat"
    path.touch()

    with patch(
        "poide_core.actions.launcher.shutil.which",
        return_value=str(path),
    ):
        with pytest.raises(ValueError):
            resolve_executable("test.exe")


@pytest.mark.parametrize("path", [
    "",
    "   ",
    "script.bat",
    "script.cmd",
    "script.ps1",
    "document.txt",
    "notepad",
    r"..\notepad.exe",
    r"folder\notepad.exe",
    r"C:notepad.exe",
    "test\x00.exe",
    "test\n.exe",
    "notepad.exe & calc.exe",
])
def test_invalid_executable(path):
    with pytest.raises(ValueError):
        resolve_executable(path)


@pytest.mark.parametrize("path", [
    None,
    123,
    True,
    [],
    {},
])
def test_invalid_executable_type(path):
    with pytest.raises(TypeError):
        resolve_executable(path)


# Argument validation


@pytest.mark.parametrize("args, expected", [
    ([], ()),
    (["--help"], ("--help",)),
    (("one", "two"), ("one", "two")),
    ([""], ("",)),
    (["  POIDE  "], ("  POIDE  ",)),
    ([r"C:\My Documents\file.txt"],
     (r"C:\My Documents\file.txt",)),
    (["--Name", "POIDE"], ("--Name", "POIDE")),
    (["a & b"], ("a & b",)),
])
def test_valid_arguments(args, expected):
    assert normalize_arguments(args) == expected


@pytest.mark.parametrize("args", [
    None,
    "--help",
    123,
    True,
    {},
    {"one", "two"},
])
def test_invalid_argument_container(args):
    with pytest.raises(TypeError):
        normalize_arguments(args)


@pytest.mark.parametrize("args", [
    [123],
    [None],
    [True],
    [["nested"]],
    [{}],
])
def test_invalid_argument_element(args):
    with pytest.raises(TypeError):
        normalize_arguments(args)


@pytest.mark.parametrize("args", [
    ["hello\x00world"],
    ["valid", "\x00"],
])
def test_null_argument(args):
    with pytest.raises(ValueError):
        normalize_arguments(args)


def test_arguments_remain_unchanged():
    args = ["--help", "  POIDE  "]
    original = args.copy()

    result = normalize_arguments(args)

    assert args == original
    assert result == tuple(original)


# URL validation


@pytest.mark.parametrize("url, expected", [
    ("https://github.com", "https://github.com"),
    ("http://localhost:3000", "http://localhost:3000"),
    ("http://127.0.0.1:8080", "http://127.0.0.1:8080"),
    ("http://[::1]:8080", "http://[::1]:8080"),
    ("https://example.com/path", "https://example.com/path"),
    ("https://example.com?q=POIDE", "https://example.com?q=POIDE"),
    ("https://example.com#section", "https://example.com#section"),
    ("  https://github.com  ", "https://github.com"),
    ("HTTPS://example.com", "HTTPS://example.com"),
    ("https://example.com/my%20file",
     "https://example.com/my%20file"),
])
def test_valid_url(url, expected):
    assert normalize_url(url) == expected


@pytest.mark.parametrize("url", [
    "",
    "   ",
    "github.com",
    "file:///C:/Windows",
    "javascript:alert(1)",
    "ftp://example.com",
    "data:text/plain,hello",
    "mailto:test@example.com",
    "https://",
    "https:///path",
    "https://example.com:99999",
    "https://example.com:invalid",
    "https://user:password@example.com",
    "https://user@example.com",
    "https://example.com/my page",
    "https://example.com/a\nb",
    "https://example.com/a\tb",
    "https://example.com/a\x00b",
    "https://example.com/a\x7fb",
    r"https://example.com\path",
    "http://[::1",
])
def test_invalid_url(url):
    with pytest.raises(ValueError):
        normalize_url(url)


@pytest.mark.parametrize("url", [
    None,
    123,
    True,
    [],
    {},
])
def test_invalid_url_type(url):
    with pytest.raises(TypeError):
        normalize_url(url)


# ApplicationLaunchAction


def test_application_contract(app):
    assert isinstance(app, BaseAction)
    assert app.action_type == "application.launch"


def test_application_validate_without_args(app, executable):
    app.validate({"path": str(executable)})


def test_application_validate_with_args(app, executable):
    app.validate({
        "path": str(executable),
        "args": ["example.txt"],
    })


def test_application_missing_path(app):
    with pytest.raises(ValueError):
        app.validate({})


def test_application_unknown_parameter(app, executable):
    with pytest.raises(ValueError):
        app.validate({
            "path": str(executable),
            "unknown": True,
        })


def test_application_invalid_path(app):
    with pytest.raises(ValueError):
        app.validate({"path": "script.bat"})


def test_application_invalid_args(app, executable):
    with pytest.raises(TypeError):
        app.validate({
            "path": str(executable),
            "args": "--help",
        })


def test_application_execute_without_args(app, executable):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as mocked:
        app.execute({"path": str(executable)})

        mocked.assert_called_once_with(
            [str(executable)],
            shell=False,
        )


def test_application_execute_with_args(app, executable):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as mocked:
        app.execute({
            "path": str(executable),
            "args": ["example.txt", "POIDE Deck"],
        })

        mocked.assert_called_once_with(
            [str(executable), "example.txt", "POIDE Deck"],
            shell=False,
        )


def test_application_invalid_execution(app):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ) as mocked:
        with pytest.raises(ValueError):
            app.execute({"path": "script.cmd"})

        mocked.assert_not_called()


def test_application_preserves_parameters(app, executable):
    parameters = {
        "path": str(executable),
        "args": ["--help", "  POIDE  "],
    }

    with patch(
        "poide_core.actions.launcher.subprocess.Popen"
    ):
        app.execute(parameters)

    assert parameters == {
        "path": str(executable),
        "args": ["--help", "  POIDE  "],
    }


def test_application_execution_error(app, executable):
    with patch(
        "poide_core.actions.launcher.subprocess.Popen",
        side_effect=OSError("Launch failed"),
    ):
        with pytest.raises(OSError, match="Launch failed"):
            app.execute({"path": str(executable)})


# BrowserLaunchAction


def test_browser_contract(browser):
    assert isinstance(browser, BaseAction)
    assert browser.action_type == "browser.open"


def test_browser_validate(browser):
    browser.validate({"url": "https://github.com"})


def test_browser_missing_url(browser):
    with pytest.raises(ValueError):
        browser.validate({})


def test_browser_unknown_parameter(browser):
    with pytest.raises(ValueError):
        browser.validate({
            "url": "https://github.com",
            "unknown": True,
        })


def test_browser_invalid_url(browser):
    with pytest.raises(ValueError):
        browser.validate({"url": "file:///C:/Windows"})


def test_browser_invalid_url_type(browser):
    with pytest.raises(TypeError):
        browser.validate({"url": 123})


def test_browser_execute(browser):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ) as mocked:
        browser.execute({"url": "https://github.com"})

        mocked.assert_called_once_with(
            "https://github.com",
            new=2,
            autoraise=True,
        )


def test_browser_normalized_execution(browser):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ) as mocked:
        browser.execute({"url": "  https://github.com  "})

        mocked.assert_called_once_with(
            "https://github.com",
            new=2,
            autoraise=True,
        )


def test_browser_invalid_execution(browser):
    with patch(
        "poide_core.actions.launcher.webbrowser.open"
    ) as mocked:
        with pytest.raises(ValueError):
            browser.execute({"url": "javascript:alert(1)"})

        mocked.assert_not_called()


def test_browser_preserves_parameters(browser):
    parameters = {"url": "  https://github.com  "}

    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=True,
    ):
        browser.execute(parameters)

    assert parameters == {
        "url": "  https://github.com  ",
    }


def test_browser_false_result(browser):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        return_value=False,
    ):
        with pytest.raises(
            RuntimeError,
            match="Unable to open URL",
        ):
            browser.execute({"url": "https://github.com"})


def test_browser_execution_error(browser):
    with patch(
        "poide_core.actions.launcher.webbrowser.open",
        side_effect=OSError("Browser failed"),
    ):
        with pytest.raises(OSError, match="Browser failed"):
            browser.execute({"url": "https://github.com"})
