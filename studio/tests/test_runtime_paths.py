"""Resource resolution tests for source and packaged execution."""

import sys
from pathlib import Path

import pytest

from poide_studio import runtime_paths


PROJECT_ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def source_mode(monkeypatch):
    monkeypatch.delattr(sys, "frozen", raising=False)
    monkeypatch.delattr(sys, "_MEIPASS", raising=False)


@pytest.fixture
def packaged_mode(monkeypatch, tmp_path):
    root = tmp_path / "_internal"
    root.mkdir()

    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(
        sys, "_MEIPASS", str(root), raising=False
    )

    return root


def test_source_execution_detected(source_mode):
    assert not runtime_paths.is_packaged()


def test_packaged_execution_detected(packaged_mode):
    assert runtime_paths.is_packaged()


def test_source_resource_root(source_mode):
    assert runtime_paths.resource_root() == PROJECT_ROOT


def test_packaged_resource_root(packaged_mode):
    assert runtime_paths.resource_root() == packaged_mode


def test_source_paths_independent_of_working_directory(
    source_mode, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)

    assert runtime_paths.resource_root() == PROJECT_ROOT
    assert runtime_paths.main_qml_path().is_file()


def test_packaged_paths_independent_of_working_directory(
    packaged_mode, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)

    assert runtime_paths.resource_root() == packaged_mode


@pytest.mark.parametrize(
    "attribute,relative_path",
    [
        ("studio_directory", "studio"),
        ("qml_directory", "studio/poide_studio/qml"),
        ("main_qml_path", "studio/poide_studio/qml/Main.qml"),
        ("branding_directory", "assets/branding"),
        ("application_icon_path", "assets/branding/logo-deck.png"),
    ],
)
def test_source_resource_layout(
    source_mode, attribute, relative_path
):
    resolver = getattr(runtime_paths, attribute)

    assert resolver() == PROJECT_ROOT / relative_path
    assert resolver().exists()


@pytest.mark.parametrize(
    "attribute,relative_path",
    [
        ("studio_directory", "studio"),
        ("qml_directory", "studio/poide_studio/qml"),
        ("main_qml_path", "studio/poide_studio/qml/Main.qml"),
        ("branding_directory", "assets/branding"),
        ("application_icon_path", "assets/branding/logo-deck.png"),
    ],
)
def test_packaged_resource_layout(
    packaged_mode, attribute, relative_path
):
    resolver = getattr(runtime_paths, attribute)

    assert resolver() == packaged_mode / relative_path


@pytest.mark.parametrize("mode", ["source", "packaged"])
@pytest.mark.parametrize(
    "filename",
    ["logo-deck.png", "logo-poide.png"],
)
def test_toolbar_relative_branding_paths(
    mode, filename, request
):
    request.getfixturevalue(f"{mode}_mode")

    toolbar = runtime_paths.qml_directory() / "panels"

    resolved = (
        toolbar / "../../../../assets/branding" / filename
    ).resolve()

    assert resolved == (
        runtime_paths.branding_directory() / filename
    )


@pytest.mark.parametrize("bundle_root", [None, ""])
def test_missing_packaged_resource_directory(
    monkeypatch, bundle_root
):
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(
        sys, "_MEIPASS", bundle_root, raising=False
    )

    with pytest.raises(
        RuntimeError, match="resource directory unavailable"
    ):
        runtime_paths.resource_root()


def test_source_ignores_packaged_directory(
    source_mode, monkeypatch, tmp_path
):
    monkeypatch.setattr(
        sys, "_MEIPASS", str(tmp_path), raising=False
    )

    assert runtime_paths.resource_root() == PROJECT_ROOT
