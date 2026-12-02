
"""Unit tests for POIDE Deck ActionEngine."""

import logging

import pytest

from poide_core.action_engine import ActionEngine
from poide_core.action_models import ActionBinding, ActionStatus
from poide_core.actions.base import BaseAction
from poide_core.actions.debug import DebugAction
from poide_core.events import ActionEvent, PageEvent


class FailingAction(BaseAction):

    @property
    def action_type(self):
        return "test.failure"

    def validate(self, parameters):
        pass

    def execute(self, parameters):
        raise RuntimeError("Simulated execution failure")


class MutableAction(BaseAction):

    @property
    def action_type(self):
        return "test.mutable"

    def validate(self, parameters):
        pass

    def execute(self, parameters):
        parameters["values"].append("modified")


@pytest.fixture
def engine():

    instance = ActionEngine()
    instance.register_action(DebugAction())

    return instance


# Action registration


def test_initial_state():

    instance = ActionEngine()

    assert instance.list_actions() == ()
    assert instance.list_bindings() == ()


def test_register_action(engine):

    assert engine.list_actions() == ("debug.log",)


def test_get_registered_action(engine):

    assert isinstance(
        engine.get_action("debug.log"),
        DebugAction
    )


def test_get_unknown_action(engine):

    assert engine.get_action("unknown.action") is None


def test_duplicate_registration(engine):

    with pytest.raises(ValueError, match="already registered"):
        engine.register_action(DebugAction())


def test_invalid_action_registration(engine):

    with pytest.raises(TypeError):
        engine.register_action("debug.log")


def test_sorted_action_registry(engine):

    engine.register_action(FailingAction())

    assert engine.list_actions() == (
        "debug.log",
        "test.failure"
    )


# Action bindings


def test_bind_action(engine):

    binding = ActionBinding(
        1,
        "debug.log",
        {"message": "Hello"}
    )

    engine.bind_action(binding)

    assert engine.get_binding(1) == binding


def test_missing_binding(engine):

    assert engine.get_binding(1) is None


def test_replace_binding(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "First"})
    )

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Second"})
    )

    assert engine.get_binding(1).parameters == {
        "message": "Second"
    }


@pytest.mark.parametrize("action_id", [0, -1, 91, 100])
def test_binding_id_out_of_range(engine, action_id):

    with pytest.raises(ValueError):
        engine.bind_action(
            ActionBinding(
                action_id,
                "debug.log",
                {"message": "Test"}
            )
        )


@pytest.mark.parametrize("action_id", [True, False, 1.5, "1", None])
def test_binding_id_invalid_type(engine, action_id):

    with pytest.raises(TypeError):
        engine.bind_action(
            ActionBinding(
                action_id,
                "debug.log",
                {"message": "Test"}
            )
        )


def test_invalid_binding_object(engine):

    with pytest.raises(TypeError):
        engine.bind_action({})


def test_unknown_binding_action(engine):

    with pytest.raises(ValueError, match="Unknown action type"):
        engine.bind_action(
            ActionBinding(1, "unknown.action")
        )


def test_invalid_binding_parameters(engine):

    with pytest.raises(ValueError):
        engine.bind_action(
            ActionBinding(1, "debug.log", {})
        )


def test_invalid_parameter_container(engine):

    with pytest.raises(TypeError):
        engine.bind_action(
            ActionBinding(1, "debug.log", [])
        )


def test_failed_replacement_preserves_binding(engine):

    original = ActionBinding(
        1,
        "debug.log",
        {"message": "Original"}
    )

    engine.bind_action(original)

    with pytest.raises(ValueError):
        engine.bind_action(
            ActionBinding(1, "debug.log", {})
        )

    assert engine.get_binding(1) == original


def test_unbind_action(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Test"})
    )

    assert engine.unbind_action(1) is True
    assert engine.get_binding(1) is None


def test_unbind_missing_action(engine):

    assert engine.unbind_action(1) is False


def test_sorted_bindings(engine):

    for action_id in (90, 1, 45):
        engine.bind_action(
            ActionBinding(
                action_id,
                "debug.log",
                {"message": "Test"}
            )
        )

    assert [
        binding.action_id
        for binding in engine.list_bindings()
    ] == [1, 45, 90]


# Defensive copies


def test_original_parameters_are_isolated(engine):

    parameters = {"message": "Original"}

    engine.bind_action(
        ActionBinding(1, "debug.log", parameters)
    )

    parameters["message"] = "Modified"

    assert engine.get_binding(1).parameters == {
        "message": "Original"
    }


def test_retrieved_binding_is_isolated(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Original"})
    )

    binding = engine.get_binding(1)
    binding.parameters["message"] = "Modified"

    assert engine.get_binding(1).parameters == {
        "message": "Original"
    }


def test_listed_bindings_are_isolated(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Original"})
    )

    bindings = engine.list_bindings()
    bindings[0].parameters["message"] = "Modified"

    assert engine.get_binding(1).parameters == {
        "message": "Original"
    }


def test_nested_parameters_are_isolated(engine):

    engine.register_action(MutableAction())

    parameters = {"values": ["original"]}

    engine.bind_action(
        ActionBinding(1, "test.mutable", parameters)
    )

    parameters["values"].append("external")

    assert engine.get_binding(1).parameters == {
        "values": ["original"]
    }


# Action execution


def test_successful_execution(engine, caplog):

    engine.bind_action(
        ActionBinding(
            90,
            "debug.log",
            {"message": "POIDE Deck is alive!"}
        )
    )

    with caplog.at_level(logging.INFO):
        result = engine.execute(ActionEvent(90, 15, 6))

    assert result.success is True
    assert result.status == ActionStatus.SUCCESS
    assert result.action_id == 90
    assert result.action_type == "debug.log"
    assert "[DEBUG ACTION] POIDE Deck is alive!" in caplog.text


def test_unassigned_action(engine):

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.status == ActionStatus.UNASSIGNED
    assert result.success is False


@pytest.mark.parametrize(
    "event",
    [
        ActionEvent(0, 1, 1),
        ActionEvent(91, 15, 6),
        ActionEvent(90, 1, 1),
        ActionEvent(1, 0, 1),
        ActionEvent(1, 16, 1),
        ActionEvent(1, 1, 0),
        ActionEvent(1, 1, 7),
        ActionEvent(True, 1, 1),
        ActionEvent(1, True, 1),
        ActionEvent(1, 1, True),
        ActionEvent("1", 1, 1),
        PageEvent(1, 15, "0001"),
        None
    ]
)
def test_invalid_event(engine, event):

    result = engine.execute(event)

    assert result.status == ActionStatus.INVALID_EVENT
    assert result.success is False


def test_invalid_event_does_not_execute(engine, caplog):

    engine.bind_action(
        ActionBinding(90, "debug.log", {"message": "Test"})
    )

    with caplog.at_level(logging.INFO):
        result = engine.execute(ActionEvent(90, 1, 1))

    assert result.status == ActionStatus.INVALID_EVENT
    assert "[DEBUG ACTION]" not in caplog.text


def test_execution_after_unbinding(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Test"})
    )

    engine.unbind_action(1)

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.status == ActionStatus.UNASSIGNED


def test_reuse_action_implementation(engine, caplog):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "First"})
    )

    engine.bind_action(
        ActionBinding(2, "debug.log", {"message": "Second"})
    )

    with caplog.at_level(logging.INFO):

        assert engine.execute(ActionEvent(1, 1, 1)).success
        assert engine.execute(ActionEvent(2, 1, 2)).success

    assert "[DEBUG ACTION] First" in caplog.text
    assert "[DEBUG ACTION] Second" in caplog.text


def test_execution_failure(engine):

    engine.register_action(FailingAction())

    engine.bind_action(
        ActionBinding(1, "test.failure")
    )

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.status == ActionStatus.EXECUTION_ERROR
    assert result.success is False
    assert result.message == "Simulated execution failure"


def test_engine_recovers_after_failure(engine):

    engine.register_action(FailingAction())

    engine.bind_action(
        ActionBinding(1, "test.failure")
    )

    engine.bind_action(
        ActionBinding(2, "debug.log", {"message": "Recovery"})
    )

    failed = engine.execute(ActionEvent(1, 1, 1))
    recovered = engine.execute(ActionEvent(2, 1, 2))

    assert failed.status == ActionStatus.EXECUTION_ERROR
    assert recovered.status == ActionStatus.SUCCESS


def test_execution_parameters_are_isolated(engine):

    engine.register_action(MutableAction())

    engine.bind_action(
        ActionBinding(
            1,
            "test.mutable",
            {"values": ["original"]}
        )
    )

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.success is True

    assert engine.get_binding(1).parameters == {
        "values": ["original"]
    }


# Defensive execution branches


def test_missing_registered_implementation(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Test"})
    )

    del engine._actions["debug.log"]

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.status == ActionStatus.UNKNOWN_ACTION


def test_invalid_parameters_during_execution(engine):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Test"})
    )

    engine._bindings[1].parameters["message"] = ""

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.status == ActionStatus.INVALID_PARAMETERS


def test_unexpected_validation_failure(engine, monkeypatch):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Test"})
    )

    def fail_validation(parameters):
        raise RuntimeError("Unexpected validation failure")

    monkeypatch.setattr(
        engine.get_action("debug.log"),
        "validate",
        fail_validation
    )

    result = engine.execute(ActionEvent(1, 1, 1))

    assert result.status == ActionStatus.EXECUTION_ERROR


def test_keyboard_interrupt_is_not_suppressed(engine, monkeypatch):

    engine.bind_action(
        ActionBinding(1, "debug.log", {"message": "Test"})
    )

    def interrupt_execution(parameters):
        raise KeyboardInterrupt

    monkeypatch.setattr(
        engine.get_action("debug.log"),
        "execute",
        interrupt_execution
    )

    with pytest.raises(KeyboardInterrupt):
        engine.execute(ActionEvent(1, 1, 1))
