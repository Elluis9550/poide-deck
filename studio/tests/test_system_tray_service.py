"""Automated tests for native system tray integration."""

from unittest.mock import Mock, patch

import pytest

from PySide6.QtGui import QIcon, QPixmap, QColor
from PySide6.QtWidgets import QSystemTrayIcon

from poide_studio.system_tray_service import (
    SystemTrayService,
)


@pytest.fixture
def tray_service(qt_app):
    """Provide an isolated system tray service."""

    pixmap = QPixmap(32, 32)
    pixmap.fill(QColor("#C38B68"))

    service = SystemTrayService(QIcon(pixmap))

    try:
        yield service

    finally:
        service.stop()
        service.deleteLater()
        qt_app.processEvents()


# ========================================
# INITIAL STATE AND MENU
# ========================================

def test_initial_tray_state(tray_service):
    assert not tray_service.visible
    assert not tray_service._tray.icon().isNull()


def test_initial_status(tray_service):
    assert (
        tray_service._status_action.text()
        == "Disconnected"
    )

    assert (
        tray_service._tray.toolTip()
        == "POIDE Deck Studio - Disconnected"
    )


def test_status_action_is_disabled(tray_service):
    assert not tray_service._status_action.isEnabled()


def test_context_menu_actions(tray_service):
    actions = [
        action.text()
        for action in tray_service._menu.actions()
        if not action.isSeparator()
    ]

    assert actions == [
        "Disconnected",
        "Open Studio",
        "Exit POIDE Deck",
    ]


def test_default_menu_action(tray_service):
    assert (
        tray_service._menu.defaultAction()
        == tray_service._restore_action
    )


# ========================================
# DEVICE STATUS
# ========================================

@pytest.mark.parametrize(
    "status",
    [
        "Disconnected",
        "Connecting (COM5)",
        "Connected - Waiting for device (COM5)",
        "Connected - Ready (COM5)",
        "Disconnecting (COM5)",
    ],
)
def test_status_updates_menu_and_tooltip(
    tray_service,
    status,
):
    tray_service.set_status(status)

    assert tray_service._status_action.text() == status

    assert (
        tray_service._tray.toolTip()
        == f"POIDE Deck Studio - {status}"
    )


def test_status_whitespace_normalization(tray_service):
    tray_service.set_status("  Connected - Ready  ")

    assert (
        tray_service._status_action.text()
        == "Connected - Ready"
    )


@pytest.mark.parametrize("status", ["", " ", "   "])
def test_empty_status_uses_unknown(
    tray_service,
    status,
):
    tray_service.set_status(status)

    assert tray_service._status_action.text() == "Unknown"

    assert (
        tray_service._tray.toolTip()
        == "POIDE Deck Studio - Unknown"
    )


# ========================================
# USER REQUEST SIGNALS
# ========================================

def test_restore_menu_emits_signal(tray_service):
    requests = []

    tray_service.restoreRequested.connect(
        lambda: requests.append("restore")
    )

    tray_service._restore_action.trigger()

    assert requests == ["restore"]


def test_exit_menu_emits_signal(tray_service):
    requests = []

    tray_service.exitRequested.connect(
        lambda: requests.append("exit")
    )

    tray_service._exit_action.trigger()

    assert requests == ["exit"]


def test_double_click_emits_restore_signal(tray_service):
    requests = []

    tray_service.restoreRequested.connect(
        lambda: requests.append("restore")
    )

    tray_service._tray.activated.emit(
        QSystemTrayIcon.ActivationReason.DoubleClick
    )

    assert requests == ["restore"]


@pytest.mark.parametrize(
    "reason",
    [
        QSystemTrayIcon.ActivationReason.Unknown,
        QSystemTrayIcon.ActivationReason.Context,
        QSystemTrayIcon.ActivationReason.Trigger,
        QSystemTrayIcon.ActivationReason.MiddleClick,
    ],
)
def test_other_activation_reasons_do_not_restore(
    tray_service,
    reason,
):
    requests = []

    tray_service.restoreRequested.connect(
        lambda: requests.append("restore")
    )

    tray_service._tray.activated.emit(reason)

    assert requests == []


# ========================================
# AVAILABILITY AND LIFECYCLE
# ========================================

def test_unavailable_tray_does_not_start(
    tray_service,
    monkeypatch,
):
    monkeypatch.setattr(
        SystemTrayService,
        "available",
        property(lambda self: False),
    )

    assert not tray_service.start()
    assert not tray_service.visible


def test_null_icon_does_not_start(
    tray_service,
    monkeypatch,
):
    monkeypatch.setattr(
        SystemTrayService,
        "available",
        property(lambda self: True),
    )

    tray_service._tray.setIcon(QIcon())

    assert not tray_service.start()
    assert not tray_service.visible


def test_available_tray_requests_display(
    tray_service,
    monkeypatch,
):
    monkeypatch.setattr(
        SystemTrayService,
        "available",
        property(lambda self: True),
    )

    native_tray = Mock()

    native_tray.icon.return_value.isNull.return_value = False
    native_tray.isVisible.return_value = True

    with patch.object(
        tray_service,
        "_tray",
        native_tray,
    ):
        assert tray_service.start()

        native_tray.show.assert_called_once()


def test_stop_requests_icon_removal(tray_service):
    native_tray = Mock()

    with patch.object(
        tray_service,
        "_tray",
        native_tray,
    ):
        tray_service.stop()

        native_tray.hide.assert_called_once()


def test_repeated_stop_is_safe(tray_service):
    tray_service.stop()
    tray_service.stop()

    assert not tray_service.visible


def test_stop_does_not_request_application_exit(
    tray_service,
):
    requests = []

    tray_service.exitRequested.connect(
        lambda: requests.append("exit")
    )

    tray_service.stop()

    assert requests == []
