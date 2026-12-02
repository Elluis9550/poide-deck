"""Action binding and execution result models."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping


class ActionStatus(str, Enum):

    SUCCESS = "success"
    UNASSIGNED = "unassigned"
    UNKNOWN_ACTION = "unknown_action"
    INVALID_PARAMETERS = "invalid_parameters"
    EXECUTION_ERROR = "execution_error"
    INVALID_EVENT = "invalid_event"


@dataclass(frozen=True)
class ActionBinding:

    action_id: int
    action_type: str
    parameters: Mapping[str, Any] = field(
        default_factory=dict
    )


@dataclass(frozen=True)
class ActionResult:

    action_id: int | None
    status: ActionStatus
    message: str
    action_type: str | None = None

    @property
    def success(self) -> bool:
        return self.status == ActionStatus.SUCCESS