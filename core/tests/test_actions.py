
"""Unit tests for POIDE Deck built-in actions."""

import logging

import pytest

from poide_core.actions.base import BaseAction
from poide_core.actions.debug import DebugAction


@pytest.fixture
def action():
    return DebugAction()


def test_base_action_is_abstract():

    with pytest.raises(TypeError):
        BaseAction()


def test_debug_action_inheritance(action):

    assert isinstance(action, BaseAction)


def test_debug_action_type(action):

    assert action.action_type == "debug.log"


def test_valid_parameters(action):

    assert action.validate(
        {"message": "Hello POIDE"}
    ) is None


def test_missing_message(action):

    with pytest.raises(
        ValueError,
        match="Debug action requires only a message parameter"
    ):
        action.validate({})


def test_extra_parameters(action):

    with pytest.raises(
        ValueError,
        match="Debug action requires only a message parameter"
    ):
        action.validate({
            "message": "Hello POIDE",
            "extra": True
        })


@pytest.mark.parametrize(
    "message",
    [123, True, None, [], {}]
)
def test_invalid_message_type(action, message):

    with pytest.raises(
        ValueError,
        match="Message must be a string"
    ):
        action.validate({"message": message})


@pytest.mark.parametrize(
    "message",
    ["", " ", "   ", "\t", "\n"]
)
def test_empty_message(action, message):

    with pytest.raises(
        ValueError,
        match="Message cannot be empty"
    ):
        action.validate({"message": message})


def test_debug_action_execution(action, caplog):

    with caplog.at_level(logging.INFO):
        action.execute({
            "message": "POIDE Deck is alive!"
        })

    assert (
        "[DEBUG ACTION] POIDE Deck is alive!"
        in caplog.text
    )


def test_execution_validates_parameters(action, caplog):

    with caplog.at_level(logging.INFO):

        with pytest.raises(ValueError):
            action.execute({"message": ""})

    assert "[DEBUG ACTION]" not in caplog.text
