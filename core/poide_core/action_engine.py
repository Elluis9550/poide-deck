
"""Action registration and execution engine."""

from copy import deepcopy
from collections.abc import Mapping, Iterable

from poide_core.actions.base import BaseAction
from poide_core.action_models import (
    ActionBinding,
    ActionResult,
    ActionStatus
)

from poide_core.events import DeckEvent, ActionEvent


class ActionEngine:

    MIN_ACTION_ID = 1
    MAX_ACTION_ID = 90
    TOTAL_PAGES = 15
    SWITCHES_PER_PAGE = 6

    def __init__(self) -> None:
        self._actions: dict[str, BaseAction] = {}
        self._bindings: dict[int, ActionBinding] = {}


    @classmethod
    def _is_valid_event(cls, event: DeckEvent) -> bool:

        if not isinstance(event, ActionEvent):
            return False

        if any(
            type(value) is not int
            for value in (
                event.action_id,
                event.page,
                event.switch
            )
        ):
            return False

        if not cls.MIN_ACTION_ID <= event.action_id <= cls.MAX_ACTION_ID:
            return False

        if not 1 <= event.page <= cls.TOTAL_PAGES:
            return False

        if not 1 <= event.switch <= cls.SWITCHES_PER_PAGE:
            return False

        expected_id = (
            (event.page - 1) * cls.SWITCHES_PER_PAGE
            + event.switch
        )

        return event.action_id == expected_id

    def register_action(self, action: BaseAction) -> None:

        if not isinstance(action, BaseAction):
            raise TypeError(
                "Action must implement BaseAction"
            )

        action_type = action.action_type

        if (
            not isinstance(action_type, str)
            or not action_type.strip()
            or action_type != action_type.strip()
        ):
            raise ValueError("Invalid action type")

        if action_type in self._actions:
            raise ValueError(
                f"Action already registered: {action_type}"
            )

        self._actions[action_type] = action

    def get_action(
        self,
        action_type: str
    ) -> BaseAction | None:

        return self._actions.get(action_type)

    def list_actions(self) -> tuple[str, ...]:

        return tuple(sorted(self._actions))

    @classmethod
    def _validate_action_id(cls, action_id: int) -> None:

        if type(action_id) is not int:
            raise TypeError("Action ID must be an integer")

        if not cls.MIN_ACTION_ID <= action_id <= cls.MAX_ACTION_ID:
            raise ValueError("Action ID out of range")


    def _prepare_binding(
        self,
        binding: ActionBinding,
    ) -> ActionBinding:
        """Validate and defensively copy an action binding."""

        if not isinstance(binding, ActionBinding):
            raise TypeError("Expected ActionBinding")

        self._validate_action_id(binding.action_id)

        if not isinstance(binding.action_type, str):
            raise TypeError("Action type must be a string")

        action = self.get_action(binding.action_type)

        if action is None:
            raise ValueError(
                f"Unknown action type: {binding.action_type}"
            )

        if not isinstance(binding.parameters, Mapping):
            raise TypeError("Parameters must be a mapping")

        parameters = deepcopy(dict(binding.parameters))

        action.validate(parameters)

        return ActionBinding(
            action_id=binding.action_id,
            action_type=binding.action_type,
            parameters=parameters,
        )

    def bind_action(self, binding: ActionBinding) -> None:
        """Validate and register an individual binding."""

        prepared = self._prepare_binding(binding)

        self._bindings[prepared.action_id] = prepared


    def get_binding(
        self,
        action_id: int
    ) -> ActionBinding | None:

        self._validate_action_id(action_id)

        binding = self._bindings.get(action_id)

        return deepcopy(binding)

    def unbind_action(self, action_id: int) -> bool:

        self._validate_action_id(action_id)

        return self._bindings.pop(action_id, None) is not None

    def list_bindings(self) -> tuple[ActionBinding, ...]:

        return tuple(
            deepcopy(self._bindings[action_id])
            for action_id in sorted(self._bindings)
        )


    def execute(self, event: DeckEvent) -> ActionResult:

        if not self._is_valid_event(event):
            return ActionResult(
                action_id=None,
                status=ActionStatus.INVALID_EVENT,
                message="Invalid action event"
            )

        action_id = event.action_id

        binding = self.get_binding(action_id)

        if binding is None:
            return ActionResult(
                action_id=action_id,
                status=ActionStatus.UNASSIGNED,
                message="No action assigned"
            )

        action = self.get_action(binding.action_type)

        if action is None:
            return ActionResult(
                action_id=action_id,
                status=ActionStatus.UNKNOWN_ACTION,
                message="Action type is not registered",
                action_type=binding.action_type
            )

        parameters = binding.parameters

        try:
            action.validate(parameters)

        except (ValueError, TypeError) as error:
            return ActionResult(
                action_id=action_id,
                status=ActionStatus.INVALID_PARAMETERS,
                message=str(error),
                action_type=binding.action_type
            )

        except Exception as error:
            return ActionResult(
                action_id=action_id,
                status=ActionStatus.EXECUTION_ERROR,
                message=str(error),
                action_type=binding.action_type
            )

        try:
            action.execute(parameters)

        except Exception as error:
            return ActionResult(
                action_id=action_id,
                status=ActionStatus.EXECUTION_ERROR,
                message=str(error),
                action_type=binding.action_type
            )

        return ActionResult(
            action_id=action_id,
            status=ActionStatus.SUCCESS,
            message="Action executed successfully",
            action_type=binding.action_type
        )


    def replace_bindings(
        self,
        bindings: Iterable[ActionBinding],
    ) -> None:
        """Validate and replace all bindings as one operation."""

        prepared_bindings: dict[int, ActionBinding] = {}

        for binding in bindings:
            prepared = self._prepare_binding(binding)

            if prepared.action_id in prepared_bindings:
                raise ValueError(
                    f"Duplicate action ID: {prepared.action_id}"
                )

            prepared_bindings[prepared.action_id] = prepared

        self._bindings = prepared_bindings
