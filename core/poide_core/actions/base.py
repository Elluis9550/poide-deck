"""Base contract for executable POIDE Deck actions."""

from abc import ABC, abstractmethod
from typing import Any, Mapping


class BaseAction(ABC):

    @property
    @abstractmethod
    def action_type(self) -> str:
        """Return the unique action type identifier."""
        raise NotImplementedError

    @abstractmethod
    def validate(
        self,
        parameters: Mapping[str, Any]
    ) -> None:
        """Validate action parameters."""
        raise NotImplementedError

    @abstractmethod
    def execute(
        self,
        parameters: Mapping[str, Any]
    ) -> None:
        """Execute the action."""
        raise NotImplementedError