"""Core integration and standalone packaging contract tests."""

import ast
import importlib.util
import subprocess
import sys

from pathlib import Path

import pytest

from poide_studio import core_bridge


PROJECT_ROOT = Path(__file__).resolve().parents[2]
STUDIO_ROOT = PROJECT_ROOT / "studio"


def test_source_core_version():
    assert core_bridge.CORE_VERSION == "0.1.0"


def test_source_action_engine():
    engine = core_bridge.create_action_engine()

    assert isinstance(engine, core_bridge.ActionEngine)


def test_independent_action_engines():
    first = core_bridge.create_action_engine()
    second = core_bridge.create_action_engine()

    assert first is not second


def test_packaged_core_import_without_repository_layout(tmp_path):
    script = r"""
import sys
from pathlib import Path

studio, core, bundle = sys.argv[1:]

sys.path.insert(0, studio)
sys.path.insert(0, core)

sys.frozen = True
sys._MEIPASS = bundle

assert not (Path(bundle) / "core").exists()
assert "poide_core" not in sys.modules

from poide_studio import core_bridge

assert core_bridge.CORE_VERSION == "0.1.0"

engine = core_bridge.create_action_engine()

assert isinstance(engine, core_bridge.ActionEngine)
assert callable(core_bridge.SerialManager)
assert callable(core_bridge.EventParser)
"""

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            script,
            str(STUDIO_ROOT),
            str(PROJECT_ROOT / "core"),
            str(tmp_path),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=30,
    )

    assert result.returncode == 0, result.stderr


def test_packaged_import_does_not_modify_sys_path(
    monkeypatch, tmp_path
):
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(
        sys, "_MEIPASS", str(tmp_path), raising=False
    )

    spec = importlib.util.spec_from_file_location(
        "poide_studio._packaging_bridge_test",
        core_bridge.__file__,
    )

    module = importlib.util.module_from_spec(spec)
    original_paths = list(sys.path)

    spec.loader.exec_module(module)

    assert sys.path == original_paths


SPEC_PATH = STUDIO_ROOT / "poide-deck-studio.spec"


def test_packaging_spec_exists():
    assert SPEC_PATH.is_file()


def test_packaging_spec_valid_python():
    ast.parse(SPEC_PATH.read_text(encoding="utf-8-sig"))


def get_spec_call(name):
    tree = ast.parse(
        SPEC_PATH.read_text(encoding="utf-8-sig")
    )

    calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
    ]

    assert len(calls) == 1

    return calls[0]


def get_keyword(node, name):
    matches = [
        item.value
        for item in node.keywords
        if item.arg == name
    ]

    assert len(matches) == 1

    return ast.literal_eval(matches[0])


@pytest.mark.parametrize(
    "keyword,expected",
    [
        ("console", False),
        ("exclude_binaries", True),
        ("contents_directory", "_internal"),
    ],
)
def test_executable_configuration(keyword, expected):
    assert get_keyword(
        get_spec_call("EXE"), keyword
    ) == expected


def test_distribution_collection_configured():
    assert get_spec_call("COLLECT") is not None


@pytest.mark.parametrize(
    "module",
    [
        "PySide6.QtQml",
        "PySide6.QtQuick",
        "PySide6.QtQuickControls2",
        "PySide6.QtWidgets",
        "PySide6.QtNetwork",
        "serial.tools.list_ports_windows",
    ],
)
def test_required_hidden_imports(module):
    imports = get_keyword(
        get_spec_call("Analysis"), "hiddenimports"
    )

    assert module in imports


def test_packaging_resource_destinations():
    tree = ast.parse(
        SPEC_PATH.read_text(encoding="utf-8-sig")
    )

    strings = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
    ]

    assert "studio/poide_studio/qml" in strings
    assert strings.count("assets/branding") >= 2
    assert "logo-deck.png" in strings
    assert "logo-poide.png" in strings


@pytest.mark.parametrize(
    "requirement",
    [
        "-r requirements.txt",
        "pyinstaller==6.22.3",
        "pyinstaller-hooks-contrib==2026.11",
    ],
)
def test_reproducible_build_dependencies(requirement):
    requirements = (
        STUDIO_ROOT / "requirements-build.txt"
    ).read_text(encoding="utf-8-sig").splitlines()

    assert requirement in [
        line.strip() for line in requirements
    ]
