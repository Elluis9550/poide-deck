
"""Tests for persistent configuration management."""

import json
import pytest

from unittest.mock import patch

from poide_core.action_models import ActionBinding
from poide_core.config_manager import ConfigManager
from poide_core.config_models import (
    DeckConfig,
    ConfigLoadError,
    ConfigSaveError,
    ConfigValidationError,
)


manager = ConfigManager()


@pytest.fixture
def config():
    return DeckConfig(
        name="Configuración POIDE",
        bindings=(
            ActionBinding(
                1,
                "debug.log",
                {"message": "POIDE Deck"},
            ),
            ActionBinding(
                90,
                "keyboard.hotkey",
                {"keys": ["win", "d"]},
            ),
        ),
    )


@pytest.fixture
def target(tmp_path):
    return tmp_path / "config.json"


# Serialization


def test_to_dict(config):
    data = manager.to_dict(config)

    assert data["schema_version"] == 1
    assert data["name"] == config.name
    assert isinstance(data["bindings"], list)
    assert len(data["bindings"]) == 2
    assert data["bindings"][0]["action_id"] == 1
    assert data["bindings"][1]["action_id"] == 90


def test_to_dict_empty():
    assert manager.to_dict(DeckConfig()) == {
        "schema_version": 1,
        "name": "Default",
        "bindings": [],
    }


def test_to_dict_defensive_copy(config):
    data = manager.to_dict(config)

    data["bindings"][1]["parameters"]["keys"].append("shift")

    assert config.bindings[1].parameters == {
        "keys": ["win", "d"]
    }


@pytest.mark.parametrize(
    "value",
    [
        None,
        {},
        DeckConfig(schema_version=2),
        DeckConfig(name=""),
        DeckConfig(bindings=[]),
        DeckConfig(bindings=(None,)),
        DeckConfig(bindings=(
            ActionBinding(91, "debug.log", {}),
        )),
        DeckConfig(bindings=(
            ActionBinding(1, "debug.log", {}),
            ActionBinding(1, "debug.log", {}),
        )),
        DeckConfig(bindings=(
            ActionBinding(
                1, "debug.log",
                {"value": float("nan")},
            ),
        )),
        DeckConfig(bindings=(
            ActionBinding(
                1, "keyboard.hotkey",
                {"keys": ("ctrl", "c")},
            ),
        )),
    ],
)
def test_to_dict_invalid_config(value):
    with pytest.raises(ConfigValidationError):
        manager.to_dict(value)


# Loading


def test_load_valid_config(config, target):
    target.write_text(
        json.dumps(
            manager.to_dict(config),
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    assert manager.load(target) == config


def test_load_string_path(config, target):
    manager.save(config, target)

    assert manager.load(str(target)) == config


def test_load_empty_configuration(target):
    target.write_text(
        '{"schema_version": 1, '
        '"name": "Empty", "bindings": []}',
        encoding="utf-8",
    )

    assert manager.load(target).binding_count == 0


def test_independent_loads(config, target):
    manager.save(config, target)

    first = manager.load(target)
    second = manager.load(target)

    first.bindings[1].parameters["keys"].append("shift")

    assert second == config
    assert first != second


def test_load_missing_file(target):
    with pytest.raises(ConfigLoadError):
        manager.load(target)


def test_load_directory(tmp_path):
    with pytest.raises(ConfigLoadError):
        manager.load(tmp_path)


def test_load_empty_file(target):
    target.write_text("", encoding="utf-8")

    with pytest.raises(ConfigLoadError):
        manager.load(target)


@pytest.mark.parametrize(
    "document",
    [
        "{invalid}",
        '{"schema_version": 1,}',
        '{"name": "Unclosed',
        "[] []",
    ],
)
def test_load_invalid_json(document, target):
    target.write_text(document, encoding="utf-8")

    with pytest.raises(ConfigLoadError):
        manager.load(target)


def test_load_invalid_encoding(target):
    target.write_bytes(b"\xff\xfe\xff")

    with pytest.raises(ConfigLoadError):
        manager.load(target)


@pytest.mark.parametrize(
    "document",
    [
        "null",
        "[]",
        "{}",
        '{"schema_version": 2, '
        '"name": "POIDE", "bindings": []}',

        '{"schema_version": 1, "schema_version": 2}',

        '{"schema_version": 1, "name": "POIDE", '
        '"bindings": [{"action_id": 1, "action_id": 90, '
        '"action_type": "debug.log", '
        '"parameters": {"message": "Test"}}]}',

        '{"schema_version": 1, "name": "POIDE", '
        '"bindings": [{"action_id": 1, '
        '"action_type": "debug.log", '
        '"parameters": {"message": "A", "message": "B"}}]}',

        '{"value": NaN}',
        '{"value": Infinity}',
        '{"value": -Infinity}',

        '{"schema_version": 1, "name": "POIDE", '
        '"bindings": [{"action_id": 1, '
        '"action_type": "debug.log", '
        '"parameters": {"value": 1e999}}]}',
    ],
)
def test_load_invalid_content(document, target):
    target.write_text(document, encoding="utf-8")

    with pytest.raises(ConfigValidationError):
        manager.load(target)


def test_load_duplicate_action_ids(config, target):
    data = manager.to_dict(config)

    data["bindings"].append(data["bindings"][0])

    target.write_text(
        json.dumps(data),
        encoding="utf-8",
    )

    with pytest.raises(ConfigValidationError):
        manager.load(target)


def test_load_recovery(config, target):
    target.write_text("{invalid}", encoding="utf-8")

    with pytest.raises(ConfigLoadError):
        manager.load(target)

    manager.save(config, target)

    assert manager.load(target) == config


# Saving


def test_save_creates_file(config, target):
    manager.save(config, target)

    assert target.exists()
    assert target.is_file()


def test_save_valid_json(config, target):
    manager.save(config, target)

    data = json.loads(
        target.read_text(encoding="utf-8")
    )

    assert data == manager.to_dict(config)


def test_save_preserves_unicode(config, target):
    manager.save(config, target)

    content = target.read_text(encoding="utf-8")

    assert "Configuración POIDE" in content


def test_save_readable_format(config, target):
    manager.save(config, target)

    content = target.read_text(encoding="utf-8")

    assert '\n    "schema_version": 1,' in content
    assert content.endswith("\n")


def test_save_round_trip(config, target):
    manager.save(config, target)

    assert manager.load(target) == config


def test_save_string_path(config, target):
    manager.save(config, str(target))

    assert manager.load(target) == config


def test_save_overwrite(config, target):
    manager.save(config, target)

    updated = DeckConfig(name="Updated")

    manager.save(updated, target)

    assert manager.load(target) == updated


def test_save_empty_configuration(target):
    manager.save(DeckConfig(), target)

    assert manager.load(target) == DeckConfig()


def test_save_does_not_modify_config(config, target):
    original = manager.to_dict(config)

    manager.save(config, target)

    assert manager.to_dict(config) == original


def test_save_removes_temporary_files(config, target):
    manager.save(config, target)

    assert list(target.parent.glob("*.tmp")) == []


# Invalid configurations


def test_invalid_config_does_not_create_file(target):
    invalid = DeckConfig(schema_version=2)

    with pytest.raises(ConfigValidationError):
        manager.save(invalid, target)

    assert not target.exists()


@pytest.mark.parametrize(
    "invalid",
    [
        None,
        DeckConfig(name=""),
        DeckConfig(schema_version=2),
        DeckConfig(bindings=(
            ActionBinding(0, "debug.log", {}),
        )),
        DeckConfig(bindings=(
            ActionBinding(
                1, "debug.log",
                {"value": float("inf")},
            ),
        )),
    ],
)
def test_invalid_save_preserves_original(
    config, target, invalid
):
    manager.save(config, target)

    original = target.read_bytes()

    with pytest.raises(ConfigValidationError):
        manager.save(invalid, target)

    assert target.read_bytes() == original


# Filesystem errors


def test_save_missing_directory(config, tmp_path):
    target = tmp_path / "missing" / "config.json"

    with pytest.raises(ConfigSaveError):
        manager.save(config, target)

    assert not target.parent.exists()


def test_save_directory_as_target(config, tmp_path):
    with pytest.raises(ConfigSaveError):
        manager.save(config, tmp_path)

    assert tmp_path.is_dir()


def test_save_replace_failure_preserves_original(
    config, target
):
    manager.save(config, target)

    original = target.read_bytes()

    with patch(
        "poide_core.config_manager.os.replace",
        side_effect=OSError("Replacement failure"),
    ):
        with pytest.raises(ConfigSaveError):
            manager.save(
                DeckConfig(name="Updated"),
                target,
            )

    assert target.read_bytes() == original
    assert manager.load(target) == config


def test_save_replace_failure_without_original(
    config, target
):
    with patch(
        "poide_core.config_manager.os.replace",
        side_effect=OSError("Replacement failure"),
    ):
        with pytest.raises(ConfigSaveError):
            manager.save(config, target)

    assert not target.exists()
    assert list(target.parent.glob("*.tmp")) == []


def test_save_failure_cleans_temporary_file(
    config, target
):
    manager.save(config, target)

    with patch(
        "poide_core.config_manager.os.replace",
        side_effect=OSError("Replacement failure"),
    ):
        with pytest.raises(ConfigSaveError):
            manager.save(
                DeckConfig(name="Updated"),
                target,
            )

    assert list(target.parent.glob("*.tmp")) == []


def test_save_fsync_failure(config, target):
    manager.save(config, target)

    original = target.read_bytes()

    with patch(
        "poide_core.config_manager.os.fsync",
        side_effect=OSError("Synchronization failure"),
    ):
        with pytest.raises(ConfigSaveError):
            manager.save(
                DeckConfig(name="Updated"),
                target,
            )

    assert target.read_bytes() == original
    assert list(target.parent.glob("*.tmp")) == []


def test_save_recovery_after_failure(config, target):
    manager.save(config, target)

    updated = DeckConfig(name="Updated")

    with patch(
        "poide_core.config_manager.os.replace",
        side_effect=OSError("Replacement failure"),
    ):
        with pytest.raises(ConfigSaveError):
            manager.save(updated, target)

    manager.save(updated, target)

    assert manager.load(target) == updated
    assert list(target.parent.glob("*.tmp")) == []


# Maximum device capacity


def test_full_configuration_round_trip(target):
    config = DeckConfig(
        name="Full Device",
        bindings=tuple(
            ActionBinding(
                action_id,
                "debug.log",
                {"message": f"Action {action_id}"},
            )
            for action_id in range(1, 91)
        ),
    )

    manager.save(config, target)

    restored = manager.load(target)

    assert restored == config
    assert restored.binding_count == 90
