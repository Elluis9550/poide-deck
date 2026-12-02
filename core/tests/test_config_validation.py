
"""Tests for configuration models and structural validation."""

import pytest

from copy import deepcopy
from dataclasses import FrozenInstanceError

from poide_core.action_models import ActionBinding
from poide_core.config_manager import ConfigManager
from poide_core.config_models import (
    CURRENT_SCHEMA_VERSION,
    DeckConfig,
    ConfigValidationError,
)


manager = ConfigManager()

VALID_BINDING = {
    "action_id": 1,
    "action_type": "debug.log",
    "parameters": {"message": "POIDE"},
}

VALID_CONFIG = {
    "schema_version": 1,
    "name": "POIDE Workspace",
    "bindings": [VALID_BINDING],
}


# Configuration models


def test_default_config():
    config = DeckConfig()

    assert config.schema_version == CURRENT_SCHEMA_VERSION
    assert config.name == "Default"
    assert config.bindings == ()
    assert config.binding_count == 0


def test_config_is_frozen():
    config = DeckConfig()

    with pytest.raises(FrozenInstanceError):
        config.name = "Modified"


# Schema version


def test_valid_schema_version():
    assert manager.validate_schema_version(1) == 1


@pytest.mark.parametrize(
    "value",
    [0, 2, "1", True, None],
)
def test_invalid_schema_version(value):
    with pytest.raises(ConfigValidationError):
        manager.validate_schema_version(value)


# Configuration names


@pytest.mark.parametrize(
    "value",
    ["POIDE Workspace", "  POIDE Workspace  "],
)
def test_valid_name(value):
    assert manager.validate_name(value) == "POIDE Workspace"


@pytest.mark.parametrize(
    "value",
    ["", "   ", 123, None],
)
def test_invalid_name(value):
    with pytest.raises(ConfigValidationError):
        manager.validate_name(value)


# Action identifiers


@pytest.mark.parametrize("value", [1, 45, 90])
def test_valid_action_id(value):
    assert manager.validate_action_id(value) == value


@pytest.mark.parametrize(
    "value",
    [0, 91, -1, True, "1", 1.5],
)
def test_invalid_action_id(value):
    with pytest.raises(ConfigValidationError):
        manager.validate_action_id(value)


# Action types


@pytest.mark.parametrize(
    "value",
    ["application.launch", "browser.open"],
)
def test_valid_action_type(value):
    assert manager.validate_action_type(value) == value


@pytest.mark.parametrize(
    "value",
    ["", " ", 123, None, " browser.open "],
)
def test_invalid_action_type(value):
    with pytest.raises(ConfigValidationError):
        manager.validate_action_type(value)


# JSON parameters


@pytest.mark.parametrize(
    "parameters",
    [
        {},
        {"keys": ["ctrl", "c"]},
        {
            "nested": {
                "values": [
                    1, 2.5, True, False, None, "POIDE"
                ]
            }
        },
    ],
)
def test_valid_parameters(parameters):
    assert manager.validate_parameters(parameters) == parameters


@pytest.mark.parametrize(
    "parameters",
    [
        None,
        [],
        "parameters",
        {1: "invalid key"},
        {"value": float("nan")},
        {"value": float("inf")},
        {"value": float("-inf")},
        {"value": {1, 2, 3}},
        {"value": ("ctrl", "c")},
        {"nested": [{"invalid": object()}]},
    ],
)
def test_invalid_parameters(parameters):
    with pytest.raises(ConfigValidationError):
        manager.validate_parameters(parameters)


def test_parameters_defensive_copy():
    original = {"keys": ["ctrl", "c"]}

    validated = manager.validate_parameters(original)
    validated["keys"].append("shift")

    assert original == {"keys": ["ctrl", "c"]}
    assert validated == {"keys": ["ctrl", "c", "shift"]}


def test_circular_parameters():
    parameters = {}
    parameters["self"] = parameters

    with pytest.raises(ConfigValidationError):
        manager.validate_parameters(parameters)


# Individual bindings


def test_valid_binding():
    binding = manager.validate_binding(VALID_BINDING)

    assert binding == ActionBinding(
        action_id=1,
        action_type="debug.log",
        parameters={"message": "POIDE"},
    )


@pytest.mark.parametrize(
    "data",
    [
        None,
        {},
        {**VALID_BINDING, "extra": True},
        {**VALID_BINDING, "action_id": 91},
        {**VALID_BINDING, "parameters": []},
    ],
)
def test_invalid_binding(data):
    with pytest.raises(ConfigValidationError):
        manager.validate_binding(data)


# Complete configurations


def test_valid_configuration():
    config = manager.validate_config(VALID_CONFIG)

    assert isinstance(config, DeckConfig)
    assert config.schema_version == 1
    assert config.name == "POIDE Workspace"
    assert config.binding_count == 1
    assert config.bindings[0].action_id == 1


def test_empty_configuration():
    config = manager.validate_config({
        "schema_version": 1,
        "name": "Default",
        "bindings": [],
    })

    assert config.binding_count == 0
    assert config.bindings == ()


@pytest.mark.parametrize(
    "data",
    [
        None,
        {},
        {**VALID_CONFIG, "extra": True},
        {**VALID_CONFIG, "schema_version": 2},
        {**VALID_CONFIG, "name": ""},
        {**VALID_CONFIG, "bindings": {}},
        {
            **VALID_CONFIG,
            "bindings": [VALID_BINDING, VALID_BINDING],
        },
        {
            **VALID_CONFIG,
            "bindings": [VALID_BINDING] * 91,
        },
        {
            **VALID_CONFIG,
            "bindings": [
                {**VALID_BINDING, "action_id": 0},
            ],
        },
    ],
)
def test_invalid_configuration(data):
    with pytest.raises(ConfigValidationError):
        manager.validate_config(data)


def test_full_device_configuration():
    data = {
        "schema_version": 1,
        "name": "Full Device",
        "bindings": [
            {
                "action_id": action_id,
                "action_type": "debug.log",
                "parameters": {
                    "message": f"Action {action_id}"
                },
            }
            for action_id in range(1, 91)
        ],
    }

    config = manager.validate_config(data)

    assert config.binding_count == 90

    assert tuple(
        binding.action_id
        for binding in config.bindings
    ) == tuple(range(1, 91))


def test_configuration_defensive_copy():
    original = deepcopy(VALID_CONFIG)

    config = manager.validate_config(original)

    original["bindings"][0]["parameters"]["message"] = "Modified"

    assert config.bindings[0].parameters == {
        "message": "POIDE"
    }
