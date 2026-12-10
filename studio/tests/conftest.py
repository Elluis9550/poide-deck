"""Shared test fixtures for POIDE Deck Studio."""

import sys

from pathlib import Path

import pytest

from PySide6.QtWidgets import QApplication


STUDIO_ROOT = Path(__file__).resolve().parents[1]


if str(STUDIO_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDIO_ROOT))


from poide_studio.controllers.studio_controller import (
    StudioController,
)


@pytest.fixture(scope="session")
def qt_app():
    """Provide a shared QApplication for the test session."""

    application = QApplication.instance()

    if application is None:
        application = QApplication([])

    if not isinstance(application, QApplication):
        raise RuntimeError(
            "Studio tests require QApplication."
        )

    yield application

    application.processEvents()


@pytest.fixture
def controller(qt_app):
    """Provide an isolated Studio controller."""

    instance = StudioController()

    yield instance

    instance.deleteLater()

    qt_app.processEvents()


@pytest.fixture
def notifications(controller):
    """Record action model change notifications."""

    events = []

    def record_change():
        events.append("changed")

    controller.actionSlotsChanged.connect(
        record_change
    )

    yield events

    controller.actionSlotsChanged.disconnect(
        record_change
    )


@pytest.fixture
def executable_path():
    """Provide an existing executable without launching it."""

    executable = Path(sys.executable).resolve()

    assert executable.is_file()

    return str(executable)