"""Diagnostic actions for POIDE Deck Core."""

import logging
from typing import Any, Mapping

from poide_core.actions.base import BaseAction


logger = logging.getLogger(__name__)


class DebugAction(BaseAction):

    @property
    def action_type(self) -> str:
        return "debug.log"

    def validate(
        self,
        parameters: Mapping[str, Any]
    ) -> None:

        if set(parameters) != {"message"}:
            raise ValueError(
                "Debug action requires only a message parameter"
            )

        message = parameters["message"]

        if not isinstance(message, str):
            raise ValueError("Message must be a string")

        if not message.strip():
            raise ValueError("Message cannot be empty")

    def execute(
        self,
        parameters: Mapping[str, Any]
    ) -> None:

        self.validate(parameters)

        logger.info(
            "[DEBUG ACTION] %s",
            parameters["message"]
        )