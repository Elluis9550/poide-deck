"""Window lifecycle and background runtime integration tests."""

import time

from collections import deque
from pathlib import Path

import pytest

from PySide6.QtCore import (
    QObject,
    QUrl,
    QEvent,
    QCoreApplication,
)

from PySide6.QtGui import QWindow
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtTest import QTest

from poide_studio.controllers.studio_controller import (
    StudioController,
)

from poide_studio.application_icons import (
    PROVIDER_ID,
    ApplicationIconProvider,
)


QML_ROOT = (
    Path(__file__).resolve().parents[1]
    / "poide_studio"
    / "qml"
)


class FakeSerial:
    """Simulate the firmware initialization sequence."""

    def __init__(self):
        self.lines = deque([
            "=== POIDE DECK v0.4 ===",
            "[PAGE] 01/15 | BIN: 0001",
            "[SYSTEM] READY",
        ])

    def connect(self, port):
        pass

    def read_line(self):
        return (
            self.lines.popleft()
            if self.lines
            else None
        )

    def disconnect(self):
        pass


def wait_until(qt_app, condition, timeout=5):
    """Process Qt events until the condition is satisfied."""

    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        qt_app.processEvents()

        if condition():
            return

        time.sleep(0.01)

    pytest.fail("Background operation timed out.")


def settle(qt_app):
    qt_app.processEvents()
    QTest.qWait(100)
    qt_app.processEvents()


@pytest.fixture
def background_window(qt_app, monkeypatch):
    """Load the real Studio window without physical hardware."""

    previous_policy = (
        qt_app.quitOnLastWindowClosed()
    )

    qt_app.setQuitOnLastWindowClosed(False)

    engine = QQmlApplicationEngine()

    controller = StudioController(parent=engine)

    monkeypatch.setattr(
        "poide_studio.serial_ports.SerialManager.find_candidates",
        lambda self: ["COM5"],
    )

    controller._device_service._manager_factory = FakeSerial

    engine.rootContext().setContextProperty(
        "studioController",
        controller,
    )

    engine.addImageProvider(
        PROVIDER_ID,
        ApplicationIconProvider(),
    )

    try:
        engine.load(
            QUrl.fromLocalFile(
                str(QML_ROOT / "Main.qml")
            )
        )

        assert engine.rootObjects(), (
            "Main.qml failed to load."
        )

        window = engine.rootObjects()[0]

        unsaved = window.findChild(
            QObject,
            "unsavedChangesDialog",
        )

        assert unsaved is not None

        settle(qt_app)

        yield {
            "window": window,
            "controller": controller,
            "unsaved": unsaved,
        }

    finally:
        controller._shutdown_device()

        for root in engine.rootObjects():
            root.hide()

        engine.deleteLater()

        QCoreApplication.sendPostedEvents(
            None,
            QEvent.Type.DeferredDelete,
        )

        qt_app.processEvents()

        qt_app.setQuitOnLastWindowClosed(
            previous_policy
        )


def enable_background(context):
    assert context["window"].setProperty(
        "backgroundModeEnabled",
        True,
    )


def assign_debug(controller):
    result = controller.assignAction(
        1,
        "debug.log",
        {"message": "Background execution test"},
    )

    assert result["ok"], result["message"]


def connect_device(qt_app, controller):
    assert controller.refreshSerialPorts()
    assert controller.connectDevice()

    wait_until(
        qt_app,
        lambda: controller.deviceReady,
    )

    assert controller.runtimeEnabled


def press_action(controller):
    controller._on_device_line(
        "[ACTION] ID: 01 | PAGE: 1 | SW: 1"
    )


# ========================================
# WINDOW LIFECYCLE
# ========================================

def test_background_mode_disabled_by_default(
    background_window,
):
    window = background_window["window"]

    assert not window.property(
        "backgroundModeEnabled"
    )


def test_close_hides_window_in_background_mode(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]

    assert window.isVisible()

    window.close()

    settle(qt_app)

    assert not window.isVisible()
    assert not window.property("closeAuthorized")


def test_hidden_window_can_be_restored(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]

    window.close()

    settle(qt_app)

    assert not window.isVisible()

    window.restoreFromBackground()

    settle(qt_app)

    assert window.isVisible()


@pytest.mark.parametrize(
    "visibility",
    [
        QWindow.Visibility.Windowed,
        QWindow.Visibility.Maximized,
    ],
)
def test_hidden_window_preserves_previous_visibility(
    qt_app,
    background_window,
    visibility,
):
    enable_background(background_window)

    window = background_window["window"]

    if visibility == QWindow.Visibility.Maximized:
        window.showMaximized()
    else:
        window.showNormal()

    wait_until(
        qt_app,
        lambda: window.visibility() == visibility,
    )

    window.close()

    settle(qt_app)

    assert not window.isVisible()

    window.restoreFromBackground()

    wait_until(
        qt_app,
        lambda: (
            window.isVisible()
            and window.visibility() == visibility
        ),
    )


def test_fallback_retains_conventional_close(
    qt_app,
    background_window,
):
    window = background_window["window"]

    assert not window.property(
        "backgroundModeEnabled"
    )

    assert window.close()

    settle(qt_app)

    assert not window.isVisible()


def test_clean_explicit_exit_is_accepted(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]

    window.requestApplicationExit()

    settle(qt_app)

    assert not window.isVisible()

    assert not window.property(
        "explicitExitRequested"
    )


# ========================================
# PROFILE PROTECTION
# ========================================

def test_hiding_does_not_discard_unsaved_profile(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]
    controller = background_window["controller"]
    unsaved = background_window["unsaved"]

    assign_debug(controller)

    assert controller.isDirty

    before = controller.actionSlots

    window.close()

    settle(qt_app)

    assert not window.isVisible()
    assert controller.isDirty
    assert controller.actionSlots == before
    assert not unsaved.property("visible")

    window.restoreFromBackground()

    settle(qt_app)

    assert controller.isDirty
    assert controller.actionSlots == before


def test_dirty_explicit_exit_requests_confirmation(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]
    controller = background_window["controller"]
    unsaved = background_window["unsaved"]

    assign_debug(controller)

    window.requestApplicationExit()

    wait_until(
        qt_app,
        lambda: unsaved.property("visible"),
    )

    assert window.isVisible()
    assert controller.isDirty

    assert not window.property(
        "explicitExitRequested"
    )


# ========================================
# BACKGROUND ACTION EXECUTION
# ========================================

def test_device_remains_ready_when_window_is_hidden(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]
    controller = background_window["controller"]

    connect_device(qt_app, controller)

    window.close()

    settle(qt_app)

    assert not window.isVisible()
    assert controller.deviceConnected
    assert controller.deviceReady
    assert controller.runtimeEnabled


def test_hidden_window_executes_real_core_action(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]
    controller = background_window["controller"]

    results = []

    controller._runtime_service.resultReady.connect(
        results.append
    )

    assign_debug(controller)
    connect_device(qt_app, controller)

    window.close()

    settle(qt_app)

    assert not window.isVisible()

    press_action(controller)

    wait_until(
        qt_app,
        lambda: len(results) == 1,
    )

    assert results[0].success
    assert results[0].action_id == 1
    assert not window.isVisible()


def test_restoring_window_preserves_runtime(
    qt_app,
    background_window,
):
    enable_background(background_window)

    window = background_window["window"]
    controller = background_window["controller"]

    assign_debug(controller)
    connect_device(qt_app, controller)

    window.close()

    settle(qt_app)

    window.restoreFromBackground()

    settle(qt_app)

    assert window.isVisible()
    assert controller.assignedCount == 1
    assert controller.deviceReady
    assert controller.runtimeEnabled
