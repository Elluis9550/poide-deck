"""Background action execution for POIDE Deck Studio."""

from collections import deque
from copy import deepcopy

from PySide6.QtCore import QObject, QThread, Signal, Slot

from .core_bridge import create_action_engine

from poide_core.events import ActionEvent

from poide_core.action_models import (
    ActionBinding,
    ActionResult,
    ActionStatus,
)


class ExecutionWorker(QThread):
    """Execute one action outside the GUI thread."""

    def __init__(
        self,
        event,
        binding,
        engine_factory,
        parent=None,
    ):
        super().__init__(parent)

        self._event = event
        self._binding = binding
        self._engine_factory = engine_factory

        self.result = None

    def run(self):
        try:
            engine = self._engine_factory()

            bindings = (
                (self._binding,)
                if self._binding is not None
                else ()
            )

            engine.replace_bindings(bindings)

            self.result = engine.execute(self._event)

        except Exception as error:
            self.result = ActionResult(
                action_id=self._event.action_id,
                status=ActionStatus.EXECUTION_ERROR,
                message=str(error) or type(error).__name__,
                action_type=(
                    self._binding.action_type
                    if self._binding is not None
                    else None
                ),
            )


class RuntimeService(QObject):
    """Coordinate sequential background action execution."""

    resultReady = Signal(object)

    MAX_PENDING_ACTIONS = 16

    def __init__(
        self,
        parent=None,
        *,
        engine_factory=create_action_engine,
    ):
        super().__init__(parent)

        self._engine_factory = engine_factory
        self._pending = deque()
        self._worker = None
        self._closing = False

    @property
    def busy(self):
        return self._worker is not None

    @property
    def pending_count(self):
        return len(self._pending)

    def submit(self, event, binding=None):
        """Queue an action using a detached binding snapshot."""

        if self._closing:
            return False

        if not isinstance(event, ActionEvent):
            return False

        if binding is not None:
            if not isinstance(binding, ActionBinding):
                return False

            if binding.action_id != event.action_id:
                return False

        if len(self._pending) >= self.MAX_PENDING_ACTIONS:
            return False

        self._pending.append(
            (event, deepcopy(binding))
        )

        self._start_next()

        return True

    def _start_next(self):
        if self._closing or self._worker is not None:
            return

        if not self._pending:
            return

        event, binding = self._pending.popleft()

        worker = ExecutionWorker(
            event,
            binding,
            self._engine_factory,
            self,
        )

        worker.finished.connect(self._on_finished)

        self._worker = worker

        worker.start()

    @Slot()
    def _on_finished(self):
        worker = self._worker

        if worker is None:
            return

        result = worker.result

        self._worker = None

        worker.deleteLater()

        if result is not None:
            self.resultReady.emit(result)

        self._start_next()

    def cancel_pending(self):
        """Cancel queued actions without interrupting a running action."""

        count = len(self._pending)

        self._pending.clear()

        return count

    def shutdown(self, timeout_ms=3000):
        """Stop accepting work and wait for active execution."""

        self._closing = True

        self.cancel_pending()

        worker = self._worker

        if worker is None:
            return True

        if timeout_ms is None:
            return worker.wait()

        return worker.wait(timeout_ms)
