"""Runtime execution and profile integration tests."""

import time
import threading

from collections import deque

import pytest

from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication

from poide_studio.core_bridge import create_action_engine
from poide_studio.runtime_service import RuntimeService
from poide_studio.controllers.studio_controller import StudioController

from poide_core.events import ActionEvent, PageEvent

from poide_core.action_models import (
    ActionBinding,
    ActionResult,
    ActionStatus,
)


@pytest.fixture(scope="module")
def runtime_app():
    app = QApplication.instance() or QApplication([])
    yield app


@pytest.fixture
def runtime(runtime_app):
    service = RuntimeService()

    try:
        yield service
    finally:
        assert service.shutdown(5000)
        runtime_app.processEvents()


def wait_until(condition, timeout=5):
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        QApplication.processEvents()

        if condition():
            return

        time.sleep(0.01)

    pytest.fail("Runtime operation timed out")


def event(action_id):
    return ActionEvent(
        action_id=action_id,
        page=(action_id - 1) // 6 + 1,
        switch=(action_id - 1) % 6 + 1,
    )


def binding(action_id, message="Runtime test"):
    return ActionBinding(
        action_id=action_id,
        action_type="debug.log",
        parameters={"message": message},
    )


class FakeSerial:
    def __init__(self):
        self.lines = deque([
            "=== POIDE DECK v0.4 ===",
            "[PAGE] 01/15 | BIN: 0001",
            "[SYSTEM] READY",
        ])

    def connect(self, port):
        pass

    def read_line(self):
        return self.lines.popleft() if self.lines else None

    def disconnect(self):
        pass


@pytest.fixture
def runtime_controller(runtime_app, monkeypatch):
    controller = StudioController()

    monkeypatch.setattr(
        "poide_studio.serial_ports.SerialManager.find_candidates",
        lambda self: ["COM5"],
    )

    controller._device_service._manager_factory = FakeSerial

    try:
        yield controller
    finally:
        controller._shutdown_device()
        runtime_app.processEvents()


def connect_device(c):
    assert c.refreshSerialPorts()
    assert c.connectDevice()

    wait_until(lambda: c.deviceReady)


def assign_debug(c, action_id=1, message="Runtime test"):
    result = c.assignAction(
        action_id,
        "debug.log",
        {"message": message},
    )

    assert result["ok"], result["message"]


def press(c, action_id=1):
    page = (action_id - 1) // 6 + 1
    switch = (action_id - 1) % 6 + 1

    c._on_device_line(
        f"[ACTION] ID: {action_id:02d} | PAGE: {page} | SW: {switch}"
    )


class BlockingEngine:
    def __init__(self, gate):
        self.gate = gate
        self.bindings = ()

    def replace_bindings(self, bindings):
        self.bindings = tuple(bindings)

    def execute(self, action_event):
        if not self.gate.wait(5):
            raise TimeoutError("Test execution gate timed out")

        selected = self.bindings[0] if self.bindings else None

        return ActionResult(
            action_id=action_event.action_id,
            status=ActionStatus.SUCCESS,
            message=(
                selected.parameters["message"]
                if selected else "Executed"
            ),
            action_type="debug.log",
        )


# ========================================
# RUNTIME SERVICE
# ========================================


def test_real_core_execution(runtime):
    results = []
    runtime.resultReady.connect(results.append)

    assert runtime.submit(event(1), binding(1))

    wait_until(lambda: len(results) == 1)

    assert results[0].status == ActionStatus.SUCCESS


def test_unassigned_action(runtime):
    results = []
    runtime.resultReady.connect(results.append)

    assert runtime.submit(event(1))

    wait_until(lambda: len(results) == 1)

    assert results[0].status == ActionStatus.UNASSIGNED


def test_non_action_event_rejected(runtime):
    assert not runtime.submit(
        PageEvent(page=1, total_pages=15, binary="0001")
    )


def test_mismatched_binding_rejected(runtime):
    assert not runtime.submit(event(1), binding(2))


def test_worker_runs_outside_gui_thread(runtime):
    threads = []
    results = []

    def factory():
        threads.append(threading.get_ident())
        return create_action_engine()

    runtime._engine_factory = factory
    runtime.resultReady.connect(results.append)

    assert runtime.submit(event(1), binding(1))

    wait_until(lambda: len(results) == 1)

    assert threads[0] != threading.get_ident()


def test_fifo_order(runtime):
    results = []
    runtime.resultReady.connect(results.append)

    for action_id in range(1, 7):
        assert runtime.submit(event(action_id))

    wait_until(lambda: len(results) == 6)

    assert [r.action_id for r in results] == list(range(1, 7))


def test_binding_snapshot_isolated(runtime):
    gate = threading.Event()
    results = []

    runtime._engine_factory = lambda: BlockingEngine(gate)
    runtime.resultReady.connect(results.append)

    original = binding(1, "Original")

    try:
        assert runtime.submit(event(1), original)

        original.parameters["message"] = "Modified"

        gate.set()

        wait_until(lambda: len(results) == 1)

        assert results[0].message == "Original"

    finally:
        gate.set()


def test_queue_capacity_and_cancellation(runtime):
    gate = threading.Event()
    results = []

    runtime._engine_factory = lambda: BlockingEngine(gate)
    runtime.resultReady.connect(results.append)

    try:
        assert runtime.submit(event(1), binding(1))

        for _ in range(runtime.MAX_PENDING_ACTIONS):
            assert runtime.submit(event(2), binding(2))

        assert runtime.pending_count == 16
        assert not runtime.submit(event(3), binding(3))

        assert runtime.cancel_pending() == 16
        assert runtime.pending_count == 0

        gate.set()

        wait_until(lambda: not runtime.busy)

        assert len(results) == 1

    finally:
        gate.set()


def test_runtime_failure_and_recovery(runtime):
    results = []
    runtime.resultReady.connect(results.append)

    def fail():
        raise RuntimeError("Simulated execution failure")

    runtime._engine_factory = fail

    assert runtime.submit(event(1), binding(1))

    wait_until(lambda: len(results) == 1)

    assert results[0].status == ActionStatus.EXECUTION_ERROR

    runtime._engine_factory = create_action_engine

    assert runtime.submit(event(1), binding(1))

    wait_until(lambda: len(results) == 2)

    assert results[1].status == ActionStatus.SUCCESS


def test_shutdown_rejects_new_actions(runtime):
    assert runtime.shutdown()
    assert not runtime.submit(event(1), binding(1))


# ========================================
# STUDIO CONTROLLER
# ========================================


def test_runtime_disabled_initially(runtime_controller):
    c = runtime_controller

    assert not c.runtimeEnabled
    assert not hasattr(c, "setRuntimeEnabled")


def test_automatic_activation_requires_ready(runtime_controller):
    c = runtime_controller
    results = []

    c._runtime_service.resultReady.connect(results.append)

    assign_debug(c)

    press(c)

    assert not c.runtimeEnabled
    assert not c._runtime_service.busy
    assert not results

    class WaitingSerial(FakeSerial):
        def __init__(self):
            self.lines = deque()

    c._device_service._manager_factory = WaitingSerial

    assert c.refreshSerialPorts()
    assert c.connectDevice()

    wait_until(lambda: c.deviceConnected)

    assert not c.deviceReady
    assert not c.runtimeEnabled

    press(c)

    assert not c._runtime_service.busy
    assert not results

    c._on_device_line("[SYSTEM] READY")

    assert c.deviceReady
    assert c.runtimeEnabled

    press(c)

    wait_until(lambda: len(results) == 1)

    assert results[0].success


def test_navigation_does_not_execute(runtime_controller):
    c = runtime_controller

    connect_device(c)
    assert c.runtimeEnabled

    c._on_device_line("[NAV] NEXT")
    c._on_device_line("[PAGE] 02/15 | BIN: 0010")

    assert c.devicePage == 2
    assert not c._runtime_service.busy


def test_invalid_action_does_not_execute(runtime_controller):
    c = runtime_controller

    connect_device(c)
    assert c.runtimeEnabled

    c._on_device_line("[ACTION] ID: 99 | PAGE: 1 | SW: 1")

    assert not c._runtime_service.busy


def test_assignment_change_preserves_runtime(runtime_controller):
    c = runtime_controller

    assign_debug(c)
    connect_device(c)

    assert c.runtimeEnabled

    assign_debug(c, message="Updated binding")

    assert c.runtimeEnabled


def test_restart_and_automatic_runtime_recovery(runtime_controller):
    c = runtime_controller
    results = []

    c._runtime_service.resultReady.connect(results.append)

    assign_debug(c)
    connect_device(c)

    assert c.runtimeEnabled

    c._on_device_line("=== POIDE DECK v0.4 ===")

    assert not c.runtimeEnabled
    assert not c.deviceReady

    press(c)

    assert not c._runtime_service.busy
    assert not results

    c._on_device_line("[PAGE] 01/15 | BIN: 0001")
    c._on_device_line("[SYSTEM] READY")

    assert c.runtimeEnabled

    press(c)

    wait_until(lambda: len(results) == 1)

    assert results[0].success


def test_disconnection_and_automatic_reconnection(runtime_controller):
    c = runtime_controller
    results = []

    c._runtime_service.resultReady.connect(results.append)

    assign_debug(c)
    connect_device(c)

    assert c.runtimeEnabled

    assert c.disconnectDevice()

    wait_until(lambda: c.deviceState == "disconnected")

    assert not c.runtimeEnabled

    press(c)

    assert not c._runtime_service.busy
    assert not results

    connect_device(c)

    assert c.runtimeEnabled

    press(c)

    wait_until(lambda: len(results) == 1)

    assert results[0].success


def test_execution_feedback(runtime_controller):
    c = runtime_controller

    assign_debug(c)
    connect_device(c)

    assert c.runtimeEnabled

    press(c)

    wait_until(
        lambda: any(
            "[EXECUTION] ID: 01 | SUCCESS" in line
            for line in c.eventLog
        )
    )


@pytest.mark.parametrize(
    "operation",
    ["new", "duplicate", "open", "import"],
)
def test_profile_change_preserves_runtime(
    runtime_controller,
    tmp_path,
    operation,
):
    c = runtime_controller

    assert c.newProfile("Original", True)["ok"]

    assign_debug(c, message="Original binding")

    url = QUrl.fromLocalFile(
        str(tmp_path / "Original.json")
    )

    assert c.saveProfileAs(url, False)["ok"]

    connect_device(c)
    assert c.runtimeEnabled

    if operation == "new":
        result = c.newProfile("Second", True)

    elif operation == "duplicate":
        result = c.duplicateProfile("Copy")

    elif operation == "open":
        result = c.openProfile(url, True)

    else:
        result = c.importProfile(url, True)

    assert result["ok"], result["message"]
    assert c.runtimeEnabled


def test_active_profile_binding_used(runtime_controller, tmp_path):
    c = runtime_controller

    gate = threading.Event()
    gate.set()

    results = []

    c._runtime_service._engine_factory = (
        lambda: BlockingEngine(gate)
    )

    c._runtime_service.resultReady.connect(results.append)

    assert c.newProfile("First", True)["ok"]

    assign_debug(c, message="First profile")

    url = QUrl.fromLocalFile(
        str(tmp_path / "First.json")
    )

    assert c.saveProfileAs(url, False)["ok"]

    assert c.newProfile("Second", True)["ok"]

    assign_debug(c, message="Second profile")

    connect_device(c)
    assert c.runtimeEnabled

    press(c)

    wait_until(lambda: len(results) == 1)

    assert results[0].message == "Second profile"

    assert c.openProfile(url, True)["ok"]
    assert c.runtimeEnabled

    press(c)

    wait_until(lambda: len(results) == 2)

    assert results[1].message == "First profile"


def test_assignment_change_cancels_pending_actions(runtime_controller):
    c = runtime_controller

    gate = threading.Event()
    results = []

    c._runtime_service._engine_factory = (
        lambda: BlockingEngine(gate)
    )

    c._runtime_service.resultReady.connect(results.append)

    try:
        assign_debug(c)
        connect_device(c)

        assert c.runtimeEnabled

        press(c)
        press(c)

        assert c._runtime_service.pending_count == 1

        assign_debug(c, message="New binding")

        assert c.runtimeEnabled
        assert c._runtime_service.pending_count == 0

        gate.set()

        wait_until(lambda: not c._runtime_service.busy)

        assert len(results) == 1

    finally:
        gate.set()
