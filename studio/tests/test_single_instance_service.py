"""Automated tests for single-instance coordination."""

import subprocess
import sys
import time

from pathlib import Path

import pytest

from poide_studio.single_instance_service import (
    SingleInstanceService,
)


STUDIO_ROOT = Path(__file__).resolve().parents[1]


SECONDARY_SOURCE = """
import sys

from pathlib import Path

from PySide6.QtCore import QCoreApplication

sys.path.insert(0, sys.argv[1])

from poide_studio.single_instance_service import (
    SingleInstanceService,
)

app = QCoreApplication([])

service = SingleInstanceService(
    lock_directory=Path(sys.argv[2]),
)

if service.start():
    service.stop()
    print("UNEXPECTED_PRIMARY", flush=True)
    sys.exit(2)

if not service.notify_primary(timeout_ms=5000):
    print("ACTIVATION_FAILED", flush=True)
    sys.exit(3)

print("SECONDARY_ACTIVATED", flush=True)
sys.exit(0)
"""


@pytest.fixture
def instance_service(qt_app, tmp_path):
    """Create a service with isolated instance resources."""

    service = SingleInstanceService(
        lock_directory=tmp_path,
    )

    try:
        yield service

    finally:
        service.stop()
        service.deleteLater()
        qt_app.processEvents()


def run_secondary(qt_app, directory):
    """Launch a real secondary process and process IPC events."""

    process = subprocess.Popen(
        [
            sys.executable,
            "-c",
            SECONDARY_SOURCE,
            str(STUDIO_ROOT),
            str(directory),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    deadline = time.monotonic() + 12

    try:
        while process.poll() is None:
            qt_app.processEvents()

            if time.monotonic() >= deadline:
                pytest.fail(
                    "Secondary process did not terminate."
                )

            time.sleep(0.01)

        stdout, stderr = process.communicate()

        assert process.returncode == 0, (
            f"Exit code: {process.returncode}\n"
            f"stdout: {stdout}\n"
            f"stderr: {stderr}"
        )

        assert "SECONDARY_ACTIVATED" in stdout

        qt_app.processEvents()

        return stdout

    finally:
        if process.poll() is None:
            process.kill()
            process.communicate(timeout=5)


# ========================================
# INSTANCE OWNERSHIP
# ========================================

def test_initial_instance_state(instance_service):
    assert not instance_service.is_primary


def test_primary_instance_acquires_lock(
    instance_service,
    tmp_path,
):
    assert instance_service.start()
    assert instance_service.is_primary

    assert (tmp_path / "studio.lock").is_file()


def test_repeated_start_is_idempotent(instance_service):
    assert instance_service.start()
    assert instance_service.start()

    assert instance_service.is_primary


def test_second_instance_cannot_acquire_lock(
    instance_service,
    tmp_path,
):
    assert instance_service.start()

    secondary = SingleInstanceService(
        lock_directory=tmp_path,
    )

    try:
        assert not secondary.start()
        assert not secondary.is_primary
        assert instance_service.is_primary

    finally:
        secondary.stop()


def test_secondary_stop_does_not_release_primary(
    instance_service,
    tmp_path,
):
    assert instance_service.start()

    secondary = SingleInstanceService(
        lock_directory=tmp_path,
    )

    try:
        assert not secondary.start()

        secondary.stop()

        assert instance_service.is_primary
        assert (tmp_path / "studio.lock").is_file()

        assert not secondary.start()

    finally:
        secondary.stop()


def test_different_directories_are_independent(
    instance_service,
    tmp_path,
):
    assert instance_service.start()

    other = SingleInstanceService(
        lock_directory=tmp_path / "independent",
    )

    try:
        assert other.start()

        assert instance_service.is_primary
        assert other.is_primary

    finally:
        other.stop()


# ========================================
# ACTIVATION REQUESTS
# ========================================

def test_primary_cannot_notify_itself(instance_service):
    assert instance_service.start()

    assert not instance_service.notify_primary(
        timeout_ms=100
    )


def test_notification_without_primary_times_out(
    instance_service,
):
    assert not instance_service.notify_primary(
        timeout_ms=150
    )

    assert not instance_service.is_primary


def test_real_secondary_process_requests_activation(
    qt_app,
    instance_service,
    tmp_path,
):
    requests = []

    instance_service.activationRequested.connect(
        lambda: requests.append("restore")
    )

    assert instance_service.start()

    run_secondary(qt_app, tmp_path)

    assert requests == ["restore"]
    assert instance_service.is_primary


def test_multiple_secondary_processes_can_activate(
    qt_app,
    instance_service,
    tmp_path,
):
    requests = []

    instance_service.activationRequested.connect(
        lambda: requests.append("restore")
    )

    assert instance_service.start()

    run_secondary(qt_app, tmp_path)
    run_secondary(qt_app, tmp_path)

    assert requests == [
        "restore",
        "restore",
    ]

    assert instance_service.is_primary


# ========================================
# RESOURCE CLEANUP AND RECOVERY
# ========================================

def test_stop_releases_lock(
    instance_service,
    tmp_path,
):
    assert instance_service.start()

    instance_service.stop()

    assert not instance_service.is_primary
    assert not (tmp_path / "studio.lock").exists()


def test_repeated_stop_is_safe(instance_service):
    assert instance_service.start()

    instance_service.stop()
    instance_service.stop()

    assert not instance_service.is_primary


def test_service_can_restart_after_stop(
    instance_service,
):
    assert instance_service.start()

    instance_service.stop()

    assert instance_service.start()
    assert instance_service.is_primary


def test_new_instance_can_take_ownership_after_stop(
    instance_service,
    tmp_path,
):
    assert instance_service.start()

    instance_service.stop()

    replacement = SingleInstanceService(
        lock_directory=tmp_path,
    )

    try:
        assert replacement.start()
        assert replacement.is_primary
        assert not instance_service.is_primary

    finally:
        replacement.stop()
