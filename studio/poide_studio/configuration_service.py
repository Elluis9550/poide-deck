"""Configuration service for POIDE Deck Studio."""

from pathlib import Path

from .core_bridge import ActionEngine

from poide_core.config_manager import ConfigManager

from poide_core.config_models import (
    CURRENT_SCHEMA_VERSION,
    DeckConfig,
)


class ConfigurationService:
    """Coordinate persistent configurations with the Core engine."""

    def __init__(
        self,
        engine: ActionEngine,
    ) -> None:
        if not isinstance(engine, ActionEngine):
            raise TypeError("Expected ActionEngine")

        self._engine = engine

    # ========================================
    # PYTHON INTERFACE
    # ========================================

    @property
    def action_engine(self) -> ActionEngine:
        """Return the engine associated with this service."""

        return self._engine

    # ========================================
    # CONFIGURATION SNAPSHOT
    # ========================================

    def snapshot(
        self,
        name: str,
    ) -> DeckConfig:
        """Capture the current engine assignments."""

        normalized_name = ConfigManager.validate_name(
            name
        )

        bindings = tuple(
            sorted(
                self._engine.list_bindings(),
                key=lambda binding: binding.action_id,
            )
        )

        return DeckConfig(
            schema_version=CURRENT_SCHEMA_VERSION,
            name=normalized_name,
            bindings=bindings,
        )

    # ========================================
    # CONFIGURATION APPLICATION
    # ========================================

    def apply(
        self,
        config: DeckConfig,
    ) -> DeckConfig:
        """Replace the engine assignments with a configuration."""

        ConfigManager.apply(
            config,
            self._engine,
        )

        return self.snapshot(config.name)

    # ========================================
    # CONFIGURATION LOADING
    # ========================================

    def load(
        self,
        path: str | Path,
    ) -> DeckConfig:
        """Load and apply a persistent configuration."""

        config = ConfigManager.load(path)

        return self.apply(config)

    # ========================================
    # CONFIGURATION SAVING
    # ========================================

    def save(
        self,
        name: str,
        path: str | Path,
    ) -> DeckConfig:
        """Save the current engine assignments."""

        config = self.snapshot(name)

        ConfigManager.save(
            config,
            path,
        )

        return config

    # ========================================
    # EMPTY CONFIGURATION
    # ========================================

    def create_empty(
        self,
        name: str,
    ) -> DeckConfig:
        """Replace the current assignments with an empty profile."""

        normalized_name = ConfigManager.validate_name(
            name
        )

        config = DeckConfig(
            schema_version=CURRENT_SCHEMA_VERSION,
            name=normalized_name,
        )

        return self.apply(config)