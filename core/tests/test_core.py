"""Unit tests for the POIDE Deck Core lifecycle."""

from poide_core.core import PoideCore


def test_initial_state():
    core = PoideCore()

    assert core.running is False


def test_start():
    core = PoideCore()

    core.start()

    assert core.running is True


def test_stop():
    core = PoideCore()

    core.start()
    core.stop()

    assert core.running is False


def test_restart():
    core = PoideCore()

    core.start()
    core.stop()
    core.start()

    assert core.running is True

    core.stop()