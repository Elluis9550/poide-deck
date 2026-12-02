
"""Configuration models for POIDE Deck Core."""

from dataclasses import dataclass, field

from poide_core.action_models import ActionBinding


CURRENT_SCHEMA_VERSION = 1


@dataclass(frozen=True)
class DeckConfig:
    """Represents a complete POIDE Deck configuration."""

    schema_version: int = CURRENT_SCHEMA_VERSION
    name: str = "Default"
    bindings: tuple[ActionBinding, ...] = field(
        default_factory=tuple
    )

    @property
    def binding_count(self) -> int:
        """Return the number of configured actions."""
        return len(self.bindings)


class ConfigError(Exception):
    """Base exception for configuration errors."""


class ConfigValidationError(ConfigError):
    """Raised when a configuration contains invalid data."""


class ConfigLoadError(ConfigError):
    """Raised when a configuration cannot be loaded."""


class ConfigSaveError(ConfigError):
    """Raised when a configuration cannot be saved."""
