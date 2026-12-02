
"""Configuration management for POIDE Deck Core."""

import math
import json
import os
import tempfile
import logging

from copy import deepcopy
from typing import Any
from pathlib import Path

from poide_core.action_models import ActionBinding
from poide_core.config_models import (
    CURRENT_SCHEMA_VERSION,
    DeckConfig,
    ConfigValidationError,
    ConfigLoadError,
    ConfigSaveError,
)

from poide_core.action_engine import ActionEngine

logger = logging.getLogger(__name__)

class ConfigManager:
    """Manage persistent POIDE Deck configurations."""

    MIN_ACTION_ID = 1
    MAX_ACTION_ID = 90

    REQUIRED_CONFIG_FIELDS = frozenset({
        "schema_version",
        "name",
        "bindings",
    })

    REQUIRED_BINDING_FIELDS = frozenset({
        "action_id",
        "action_type",
        "parameters",
    })

    @staticmethod
    def validate_schema_version(version: Any) -> int:
        """Validate the configuration schema version."""

        if type(version) is not int:
            raise ConfigValidationError(
                "Schema version must be an integer"
            )

        if version != CURRENT_SCHEMA_VERSION:
            raise ConfigValidationError(
                f"Unsupported schema version: {version}"
            )

        return version

    @staticmethod
    def validate_name(name: Any) -> str:
        """Validate and normalize the configuration name."""

        if not isinstance(name, str):
            raise ConfigValidationError(
                "Configuration name must be a string"
            )

        normalized = name.strip()

        if not normalized:
            raise ConfigValidationError(
                "Configuration name cannot be empty"
            )

        return normalized

    @classmethod
    def validate_action_id(cls, action_id: Any) -> int:
        """Validate a physical action identifier."""

        if type(action_id) is not int:
            raise ConfigValidationError(
                "Action ID must be an integer"
            )

        if not cls.MIN_ACTION_ID <= action_id <= cls.MAX_ACTION_ID:
            raise ConfigValidationError(
                f"Action ID out of range: {action_id}"
            )

        return action_id

    @staticmethod
    def validate_action_type(action_type: Any) -> str:
        """Validate the structure of an action type."""

        if not isinstance(action_type, str):
            raise ConfigValidationError(
                "Action type must be a string"
            )

        if not action_type.strip():
            raise ConfigValidationError(
                "Action type cannot be empty"
            )

        if action_type != action_type.strip():
            raise ConfigValidationError(
                "Action type cannot contain surrounding whitespace"
            )

        return action_type

    @classmethod
    def validate_json_value(
        cls,
        value: Any,
        path: str = "value",
    ) -> None:
        """Validate that a value is JSON-compatible."""

        if value is None or type(value) in (str, bool, int):
            return

        if type(value) is float:
            if not math.isfinite(value):
                raise ConfigValidationError(
                    f"{path}: non-finite numbers are not supported"
                )
            return

        if isinstance(value, list):
            for index, item in enumerate(value):
                cls.validate_json_value(
                    item,
                    f"{path}[{index}]",
                )
            return

        if isinstance(value, dict):
            for key, item in value.items():
                if not isinstance(key, str):
                    raise ConfigValidationError(
                        f"{path}: object keys must be strings"
                    )

                cls.validate_json_value(
                    item,
                    f"{path}.{key}",
                )
            return

        raise ConfigValidationError(
            f"{path}: unsupported JSON value type "
            f"{type(value).__name__}"
        )

    @classmethod
    def validate_parameters(
        cls,
        parameters: Any,
    ) -> dict[str, Any]:
        """Validate and defensively copy action parameters."""

        if not isinstance(parameters, dict):
            raise ConfigValidationError(
                "Action parameters must be a JSON object"
            )

        try:
            cls.validate_json_value(
                parameters,
                "parameters",
            )
        except RecursionError as error:
            raise ConfigValidationError(
                "Parameters contain circular or excessively nested data"
            ) from error

        return deepcopy(parameters)

    @classmethod
    def validate_binding(cls, data: Any) -> ActionBinding:
        """Validate and construct an action binding."""

        if not isinstance(data, dict):
            raise ConfigValidationError(
                "Action binding must be a JSON object"
            )

        if set(data) != cls.REQUIRED_BINDING_FIELDS:
            raise ConfigValidationError(
                "Action binding contains missing or unknown fields"
            )

        return ActionBinding(
            action_id=cls.validate_action_id(
                data["action_id"]
            ),
            action_type=cls.validate_action_type(
                data["action_type"]
            ),
            parameters=cls.validate_parameters(
                data["parameters"]
            ),
        )

    @classmethod
    def validate_config(cls, data: Any) -> DeckConfig:
        """Validate and construct a complete configuration."""

        if not isinstance(data, dict):
            raise ConfigValidationError(
                "Configuration must be a JSON object"
            )

        if set(data) != cls.REQUIRED_CONFIG_FIELDS:
            raise ConfigValidationError(
                "Configuration contains missing or unknown fields"
            )

        version = cls.validate_schema_version(
            data["schema_version"]
        )

        name = cls.validate_name(data["name"])

        raw_bindings = data["bindings"]

        if not isinstance(raw_bindings, list):
            raise ConfigValidationError(
                "Bindings must be a JSON array"
            )

        if len(raw_bindings) > cls.MAX_ACTION_ID:
            raise ConfigValidationError(
                "Configuration cannot contain more than 90 bindings"
            )

        bindings = []
        seen_ids = set()

        for index, raw_binding in enumerate(raw_bindings):
            try:
                binding = cls.validate_binding(raw_binding)
            except ConfigValidationError as error:
                raise ConfigValidationError(
                    f"Binding at index {index}: {error}"
                ) from error

            if binding.action_id in seen_ids:
                raise ConfigValidationError(
                    f"Duplicate action ID: {binding.action_id}"
                )

            seen_ids.add(binding.action_id)
            bindings.append(binding)

        return DeckConfig(
            schema_version=version,
            name=name,
            bindings=tuple(bindings),
        )


    @staticmethod
    def _reject_duplicate_keys(
        pairs: list[tuple[str, Any]],
    ) -> dict[str, Any]:
        """Reject duplicate keys during JSON decoding."""

        result = {}

        for key, value in pairs:
            if key in result:
                raise ConfigValidationError(
                    f"Duplicate JSON key: {key}"
                )

            result[key] = value

        return result

    @staticmethod
    def _reject_non_finite_constant(value: str) -> None:
        """Reject non-standard JSON numeric constants."""

        raise ConfigValidationError(
            f"Unsupported JSON constant: {value}"
        )



    @classmethod
    def load(cls, path: str | Path) -> DeckConfig:
        """Load and validate a JSON configuration file."""

        source = Path(path)

        try:
            content = source.read_text(encoding="utf-8")

        except (OSError, UnicodeError) as error:
            raise ConfigLoadError(
                f"Unable to read configuration: {source}: {error}"
            ) from error

        try:
            data = json.loads(
                content,
                object_pairs_hook=cls._reject_duplicate_keys,
                parse_constant=cls._reject_non_finite_constant,
            )

        except json.JSONDecodeError as error:
            raise ConfigLoadError(
                f"Invalid JSON in {source}: "
                f"line {error.lineno}, "
                f"column {error.colno}: {error.msg}"
            ) from error

        except (RecursionError, ValueError) as error:
            raise ConfigLoadError(
                f"Unable to decode configuration: {source}: {error}"
            ) from error

        return cls.validate_config(data)


    @classmethod
    def to_dict(cls, config: DeckConfig) -> dict[str, Any]:
        """Convert a configuration into validated JSON data."""

        if not isinstance(config, DeckConfig):
            raise ConfigValidationError(
                "Expected DeckConfig"
            )

        if not isinstance(config.bindings, tuple):
            raise ConfigValidationError(
                "Configuration bindings must be a tuple"
            )

        bindings = []

        for binding in config.bindings:
            if not isinstance(binding, ActionBinding):
                raise ConfigValidationError(
                    "Expected ActionBinding"
                )

            bindings.append({
                "action_id": binding.action_id,
                "action_type": binding.action_type,
                "parameters": binding.parameters,
            })

        validated = cls.validate_config({
            "schema_version": config.schema_version,
            "name": config.name,
            "bindings": bindings,
        })

        return {
            "schema_version": validated.schema_version,
            "name": validated.name,
            "bindings": [
                {
                    "action_id": binding.action_id,
                    "action_type": binding.action_type,
                    "parameters": binding.parameters,
                }
                for binding in validated.bindings
            ],
        }


    @classmethod
    def save(
        cls,
        config: DeckConfig,
        path: str | Path,
    ) -> None:
        """Validate and atomically save a configuration."""

        data = cls.to_dict(config)
        target = Path(path)
        temporary: Path | None = None

        try:
            content = json.dumps(
                data,
                indent=4,
                ensure_ascii=False,
                allow_nan=False,
            ) + "\n"

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=target.parent,
                prefix=f".{target.name}.",
                suffix=".tmp",
                delete=False,
            ) as file:
                temporary = Path(file.name)

                file.write(content)
                file.flush()
                os.fsync(file.fileno())

            os.replace(temporary, target)

        except (
            OSError,
            UnicodeError,
            ValueError,
            TypeError,
            RecursionError,
        ) as error:
            raise ConfigSaveError(
                f"Unable to save configuration: "
                f"{target}: {error}"
            ) from error

        finally:
            if temporary is not None:
                try:
                    temporary.unlink(missing_ok=True)
                except OSError as error:
                    logger.warning(
                        "Unable to remove temporary file %s: %s",
                        temporary,
                        error,
                    )


    @classmethod
    def apply(
        cls,
        config: DeckConfig,
        engine: ActionEngine,
    ) -> None:
        """Validate and apply a complete configuration."""

        if not isinstance(engine, ActionEngine):
            raise TypeError("Expected ActionEngine")

        validated = cls.validate_config(
            cls.to_dict(config)
        )

        try:
            engine.replace_bindings(validated.bindings)

        except (TypeError, ValueError) as error:
            raise ConfigValidationError(
                f"Unable to apply configuration: {error}"
            ) from error
