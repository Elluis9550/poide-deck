"""Tests for executable path handling in POIDE Deck Studio."""

import pytest

from PySide6.QtCore import QDir, QUrl


# ========================================
# LOCAL FILE URL CONVERSION
# ========================================


def test_existing_executable_url_conversion(
    controller,
    executable_path,
):
    file_url = QUrl.fromLocalFile(
        executable_path
    )

    result = controller.localExecutablePath(
        file_url
    )

    assert result == QDir.toNativeSeparators(
        executable_path
    )


@pytest.mark.parametrize(
    "filename",
    [
        "Application.exe",
        "APPLICATION.EXE",
        "Application With Spaces.exe",
        "Aplicación.exe",
        "Aplicación #1.exe",
        "Application 100%.exe",
        "Programa (64 bits).exe",
        "POIDE & Tools.exe",
        "Aplicación ñ.exe",
    ],
)
def test_local_paths_preserve_special_characters(
    controller,
    tmp_path,
    filename,
):
    executable = tmp_path / filename

    file_url = QUrl.fromLocalFile(
        str(executable)
    )

    result = controller.localExecutablePath(
        file_url
    )

    assert result == QDir.toNativeSeparators(
        str(executable)
    )


def test_nested_directory_path_preserved(
    controller,
    tmp_path,
):
    executable = (
        tmp_path
        / "Program Files"
        / "POIDE Applications"
        / "Application.exe"
    )

    result = controller.localExecutablePath(
        QUrl.fromLocalFile(str(executable))
    )

    assert result == QDir.toNativeSeparators(
        str(executable)
    )


def test_native_path_separators(
    controller,
    executable_path,
):
    result = controller.localExecutablePath(
        QUrl.fromLocalFile(executable_path)
    )

    expected = QDir.toNativeSeparators(
        executable_path
    )

    assert result == expected


# ========================================
# INVALID AND NON-LOCAL URLS
# ========================================


def test_empty_url_rejected(controller):
    result = controller.localExecutablePath(
        QUrl()
    )

    assert result == ""


def test_invalid_url_rejected(controller):
    url = QUrl("http://[")

    assert not url.isValid()

    assert controller.localExecutablePath(url) == ""


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com/application.exe",
        "http://example.com/application.exe",
        "ftp://example.com/application.exe",
        "image://appicons/example",
        "qrc:/application.exe",
        "mailto:example@example.com",
        "application.exe",
    ],
)
def test_non_local_urls_rejected(
    controller,
    url,
):
    result = controller.localExecutablePath(
        QUrl(url)
    )

    assert result == ""


# ========================================
# PATH CONVERSION BOUNDARIES
# ========================================


def test_conversion_does_not_require_existing_file(
    controller,
    tmp_path,
):
    executable = (
        tmp_path / "nonexistent.exe"
    )

    assert not executable.exists()

    converted = controller.localExecutablePath(
        QUrl.fromLocalFile(str(executable))
    )

    assert converted == QDir.toNativeSeparators(
        str(executable)
    )


def test_conversion_does_not_perform_action_validation(
    controller,
    tmp_path,
):
    document = tmp_path / "document.txt"

    converted = controller.localExecutablePath(
        QUrl.fromLocalFile(str(document))
    )

    assert converted == QDir.toNativeSeparators(
        str(document)
    )


def test_core_rejects_unsupported_selected_file(
    controller,
    tmp_path,
):
    document = tmp_path / "document.txt"

    document.write_text(
        "POIDE Deck test file",
        encoding="utf-8",
    )

    converted = controller.localExecutablePath(
        QUrl.fromLocalFile(str(document))
    )

    result = controller.assignAction(
        1,
        "application.launch",
        {
            "path": converted,
            "args": [],
        },
    )

    assert result["ok"] is False

    assert result["message"].strip()

    assert controller.assignedCount == 0


# ========================================
# EXECUTABLE SELECTION INTEGRATION
# ========================================


def test_path_conversion_does_not_create_assignment(
    controller,
    notifications,
    executable_path,
):
    converted = controller.localExecutablePath(
        QUrl.fromLocalFile(executable_path)
    )

    assert converted

    assert controller.assignedCount == 0

    assert notifications == []


def test_selected_executable_can_be_assigned(
    controller,
    notifications,
    executable_path,
):
    file_url = QUrl.fromLocalFile(
        executable_path
    )

    converted = controller.localExecutablePath(
        file_url
    )

    result = controller.assignAction(
        1,
        "application.launch",
        {
            "path": converted,
            "args": [],
        },
    )

    assert result["ok"] is True

    assert controller.assignedCount == 1

    assert len(notifications) == 1

    binding = controller.action_engine.get_binding(1)

    assert binding.action_type == (
        "application.launch"
    )

    assert binding.parameters == {
        "path": converted,
        "args": [],
    }

    assert controller.actionSlots[0]["iconSource"]


def test_empty_selection_preserves_previous_assignment(
    controller,
    notifications,
    executable_path,
):
    assert controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    previous_slot = controller.actionSlots[0]

    previous_notifications = len(
        notifications
    )

    converted = controller.localExecutablePath(
        QUrl()
    )

    assert converted == ""

    assert controller.assignedCount == 1

    assert controller.actionSlots[0] == (
        previous_slot
    )

    assert len(notifications) == (
        previous_notifications
    )


def test_invalid_selected_path_preserves_assignment(
    controller,
    notifications,
    executable_path,
    tmp_path,
):
    assert controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    previous_slot = controller.actionSlots[0]

    previous_notifications = len(
        notifications
    )

    invalid_executable = (
        tmp_path / "missing.exe"
    )

    converted = controller.localExecutablePath(
        QUrl.fromLocalFile(
            str(invalid_executable)
        )
    )

    result = controller.assignAction(
        1,
        "application.launch",
        {
            "path": converted,
            "args": [],
        },
    )

    assert result["ok"] is False

    assert controller.assignedCount == 1

    assert controller.actionSlots[0] == (
        previous_slot
    )

    assert len(notifications) == (
        previous_notifications
    )