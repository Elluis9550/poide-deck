"""Main application controller for POIDE Deck Studio."""

import logging
from datetime import datetime

from pathlib import Path
from typing import Any

from PySide6.QtCore import (
    QObject,
    Property,
    Signal,
    Slot,
    QUrl,
    QDir,
)

from .. import __version__ as STUDIO_VERSION

from ..core_bridge import (
    CORE_VERSION,
    ActionEngine,
    create_action_engine,
)

from ..action_catalog import (
    build_action_catalog,
    build_key_catalog,
)

from ..application_icons import (
    application_icon_source,
)

from ..configuration_service import (
    ConfigurationService,
)

from ..serial_ports import discover_serial_ports
from ..device_service import DeviceService
from ..runtime_service import RuntimeService
from ..core_bridge import EventParser

from poide_core.action_models import ActionBinding

from poide_core.events import (
    ActionEvent,
    FirmwareEvent,
    SystemEvent,
    PageEvent,
)

from poide_core.config_models import (
    DeckConfig,
    ConfigError,
)


logger = logging.getLogger(__name__)


class StudioController(QObject):
    """Coordinate Studio interactions with POIDE Deck Core."""

    TOTAL_PAGES = 15
    SWITCHES_PER_PAGE = 6
    TOTAL_ACTIONS = TOTAL_PAGES * SWITCHES_PER_PAGE

    DEFAULT_PROFILE_NAME = "Default Studio"

    actionSlotsChanged = Signal()

    serialPortsChanged = Signal()
    deviceStateChanged = Signal()
    deviceStatusChanged = Signal()
    eventLogChanged = Signal()
    runtimeEnabledChanged = Signal()

    MAX_EVENT_LOG_ENTRIES = 500
    deviceEventReceived = Signal(object)
    profileChanged = Signal()

    def __init__(
        self,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)

        self._engine = create_action_engine()

        self._serial_ports: list[str] = []
        self._selected_serial_port = ""
        self._port_discovery_error = str()

        self._device_error = ""
        self._device_service = DeviceService(self)
        self._event_log: list[str] = []
        self._event_parser = EventParser()

        self._runtime_enabled = False
        self._runtime_shutting_down = False
        self._runtime_service = RuntimeService(self)

        self._runtime_service.resultReady.connect(
            self._on_runtime_result
        )

        self.actionSlotsChanged.connect(
            self._on_runtime_bindings_changed
        )

        self._device_firmware = ""
        self._device_ready = False
        self._device_page = 0

        self._device_service.stateChanged.connect(self._on_device_state)
        self._device_service.errorOccurred.connect(self._on_device_error)
        self._device_service.lineReceived.connect(self._on_device_line)

        from PySide6.QtCore import QCoreApplication

        app = QCoreApplication.instance()

        if app is not None:
            app.aboutToQuit.connect(self._shutdown_device)

        self._configuration = ConfigurationService(
            self._engine
        )

        self._profile_name = self.DEFAULT_PROFILE_NAME

        self._profile_path: Path | None = None

        self._clean_config: DeckConfig | None = (
            self._configuration.snapshot(
                self._profile_name
            )
        )

        self._is_dirty = False

    # ========================================
    # PYTHON INTERFACE
    # ========================================

    @property
    def action_engine(self) -> ActionEngine:
        """Return the action engine owned by this controller."""

        return self._engine

    @property
    def configuration_service(
        self,
    ) -> ConfigurationService:
        """Return the configuration service."""

        return self._configuration

    # ========================================
    # CONSTANT QML PROPERTIES
    # ========================================



    # ========================================
    # SERIAL PORT DISCOVERY
    # ========================================

    @Property(str, notify=deviceStateChanged)
    def deviceState(self):
        return self._device_service.state

    @Property(bool, notify=deviceStateChanged)
    def deviceConnected(self):
        return self._device_service.state == "connected"

    @Property(str, notify=deviceStateChanged)
    def devicePort(self):
        return self._device_service.port

    @Property(str, notify=deviceStateChanged)
    def deviceError(self):
        return self._device_error

    @Slot(result=bool)
    def connectDevice(self):
        port = self._selected_serial_port

        if self.deviceState != "disconnected" or port not in self._serial_ports:
            return False

        self._device_error = ""

        return self._device_service.connect_port(port)

    @Slot(result=bool)
    def disconnectDevice(self):
        return self._device_service.disconnect()

    @Slot(str)
    def _on_device_state(self, state):
        if state != "connected":
            self._set_runtime_enabled(False)
        port = self.devicePort

        message = f"[CONNECTION] {state.capitalize()}"

        if port:
            message += f" | {port}"

        self._append_device_log(message)
        if state != "connected":
            self._reset_device_status()
        self._sync_runtime_state()
        self.deviceStateChanged.emit()


    # ========================================
    # DEVICE PROTOCOL STATUS
    # ========================================

    @Property(str, notify=deviceStatusChanged)
    def deviceFirmware(self):
        return self._device_firmware

    @Property(bool, notify=deviceStatusChanged)
    def deviceReady(self):
        return self._device_ready

    @Property(int, notify=deviceStatusChanged)
    def devicePage(self):
        return self._device_page

    def _reset_device_status(self):
        changed = (
            self._device_firmware != ""
            or self._device_ready
            or self._device_page != 0
        )

        self._device_firmware = ""
        self._device_ready = False
        self._device_page = 0

        if changed:
            self.deviceStatusChanged.emit()

    def _update_device_status(self, event):
        changed = False

        if isinstance(event, FirmwareEvent):
            self._set_runtime_enabled(False)
            if self._device_firmware != event.version:
                self._device_firmware = event.version
                changed = True

            # A new firmware banner indicates a device restart.
            if self._device_ready or self._device_page:
                self._device_ready = False
                self._device_page = 0
                changed = True

        elif isinstance(event, SystemEvent):
            ready = event.status == "READY"

            if not ready:
                self._set_runtime_enabled(False)

            if self._device_ready != ready:
                self._device_ready = ready
                changed = True

        elif isinstance(event, PageEvent):
            if self._device_page != event.page:
                self._device_page = event.page
                changed = True

        self._sync_runtime_state()

        if changed:
            self.deviceStatusChanged.emit()

    # ========================================
    # REAL-TIME EVENT LOG
    # ========================================

    @Property("QStringList", notify=eventLogChanged)
    def eventLog(self):
        return list(self._event_log)

    def _append_device_log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")

        self._event_log.append(
            f"{timestamp} {message}"
        )

        overflow = (
            len(self._event_log)
            - self.MAX_EVENT_LOG_ENTRIES
        )

        if overflow > 0:
            del self._event_log[:overflow]

        self.eventLogChanged.emit()

    # ========================================
    # RUNTIME ACTION EXECUTION
    # ========================================

    @Property(bool, notify=runtimeEnabledChanged)
    def runtimeEnabled(self):
        return self._runtime_enabled

    def _set_runtime_enabled(self, enabled):
        """Update the internal runtime availability."""

        if enabled and (
            self._runtime_shutting_down
            or not self.deviceConnected
            or not self.deviceReady
        ):
            return False

        if self._runtime_enabled == enabled:
            return True

        self._runtime_enabled = enabled

        if not enabled:
            self._cancel_pending_runtime_actions()

        state = "Enabled" if enabled else "Disabled"

        self._append_device_log(
            f"[RUNTIME] {state}"
        )

        self.runtimeEnabledChanged.emit()

        return True

    def _sync_runtime_state(self):
        """Derive runtime availability from device readiness."""

        enabled = (
            not self._runtime_shutting_down
            and self.deviceConnected
            and self.deviceReady
        )

        self._set_runtime_enabled(enabled)

    def _cancel_pending_runtime_actions(self):
        """Discard pending executions using obsolete bindings."""

        cancelled = self._runtime_service.cancel_pending()

        if cancelled:
            self._append_device_log(
                f"[RUNTIME] Cancelled {cancelled} pending actions"
            )

    @Slot()
    def _on_runtime_bindings_changed(self):
        """Cancel obsolete pending actions without disabling runtime."""

        self._cancel_pending_runtime_actions()

    def _dispatch_runtime_event(self, event):
        if not self._runtime_enabled:
            return

        if not self.deviceConnected or not self.deviceReady:
            return

        if not isinstance(event, ActionEvent):
            return

        try:
            binding = self._engine.get_binding(
                event.action_id
            )

            accepted = self._runtime_service.submit(
                event,
                binding,
            )

            if not accepted:
                self._append_device_log(
                    f"[RUNTIME] ID: {event.action_id:02d} | Queue rejected"
                )

        except Exception as error:
            logger.exception("Runtime dispatch failed")

            self._append_device_log(
                f"[ERROR] Runtime dispatch failed: {error}"
            )

    @Slot(object)
    def _on_runtime_result(self, result):
        action_id = (
            f"{result.action_id:02d}"
            if result.action_id is not None
            else "N/A"
        )

        message = (
            f"[EXECUTION] ID: {action_id}"
            f" | {result.status.value.upper()}"
            f" | {result.message}"
        )

        if result.action_type:
            message += f" | {result.action_type}"

        self._append_device_log(message)

        logger.info("%s", message)

    @Slot(str)
    def _on_device_line(self, line):
        """Parse, process and dispatch a serial event."""

        event = self._event_parser.parse(line)

        logger.info(
            "[EVENT:%s] %s",
            event.type.value.upper(),
            event,
        )

        event_type = event.type.value

        if event_type == "invalid":
            message = f"[INVALID] {line} | {event.reason}"
        elif event_type == "unknown":
            message = f"[UNKNOWN] {line}"
        else:
            message = line

        self._append_device_log(message)

        self._update_device_status(event)
        self._dispatch_runtime_event(event)
        self.deviceEventReceived.emit(event)

    @Slot(str)
    def _on_device_error(self, message):
        self._append_device_log(f"[ERROR] {message}")
        self._device_error = message

        logger.warning("Device communication failed: %s", message)

        self.deviceStateChanged.emit()

    @Slot()
    def _shutdown_device(self):
        # Only called when the application is actually quitting.
        self._runtime_shutting_down = True
        self._set_runtime_enabled(False)

        self._device_service.shutdown(None)
        self._runtime_service.shutdown(None)


    @Property("QStringList", notify=serialPortsChanged)
    def serialPorts(self) -> list[str]:
        """Return a detached list of compatible ports."""

        return list(self._serial_ports)

    @Property(str, notify=serialPortsChanged)
    def selectedSerialPort(self) -> str:
        """Return the currently selected port."""

        return self._selected_serial_port

    @Property(str, notify=serialPortsChanged)
    def portDiscoveryError(self) -> str:
        """Return the latest discovery error."""

        return self._port_discovery_error

    @Slot(result=bool)
    def refreshSerialPorts(self) -> bool:
        """Discover compatible ports without opening a connection."""
        if self.deviceState != "disconnected":
            return False


        previous_state = (
            self._serial_ports,
            self._selected_serial_port,
            self._port_discovery_error,
        )

        try:
            ports = discover_serial_ports()

            error = ""

        except Exception:
            logger.exception("Serial port discovery failed")

            ports = []

            error = "Unable to discover serial ports."

        selected = self._selected_serial_port

        if selected not in ports:
            selected = ports[0] if ports else ""

        self._serial_ports = ports
        self._selected_serial_port = selected
        self._port_discovery_error = error

        current_state = (
            self._serial_ports,
            self._selected_serial_port,
            self._port_discovery_error,
        )

        if current_state != previous_state:
            self.serialPortsChanged.emit()

        return not error

    @Slot(str, result=bool)
    def selectSerialPort(self, port: str) -> bool:
        """Select an available compatible port."""
        if self.deviceState != "disconnected":
            return False


        if port not in self._serial_ports:
            return False

        if port != self._selected_serial_port:
            self._selected_serial_port = port

            self.serialPortsChanged.emit()

        return True

    @Property(str, constant=True)
    def studioVersion(self) -> str:
        return STUDIO_VERSION

    @Property(str, constant=True)
    def coreVersion(self) -> str:
        return CORE_VERSION

    @Property("QStringList", constant=True)
    def actionTypes(self) -> list[str]:
        return list(self._engine.list_actions())

    @Property("QVariantList", constant=True)
    def actionCatalog(self) -> list[dict[str, str]]:
        return build_action_catalog(self._engine)

    @Property("QVariantList", constant=True)
    def keyCatalog(self) -> list[dict[str, str]]:
        return build_key_catalog()

    # ========================================
    # PROFILE STATE
    # ========================================

    @Property(str, notify=profileChanged)
    def profileName(self) -> str:
        """Return the active profile name."""

        return self._profile_name

    @Property(str, notify=profileChanged)
    def profilePath(self) -> str:
        """Return the active configuration file path."""

        if self._profile_path is None:
            return ""

        return str(self._profile_path)

    @Property(bool, notify=profileChanged)
    def hasProfileFile(self) -> bool:
        """Indicate whether the profile has an associated file."""

        return self._profile_path is not None

    @Property(bool, notify=profileChanged)
    def isDirty(self) -> bool:
        """Indicate whether the active profile has unsaved changes."""

        return self._is_dirty

    # ========================================
    # DIRTY TRACKING
    # ========================================

    def _refresh_dirty_state(self) -> None:
        """Compare the current profile against its clean baseline."""

        current = self._configuration.snapshot(
            self._profile_name
        )

        dirty = current != self._clean_config

        if dirty == self._is_dirty:
            return

        self._is_dirty = dirty

        self.profileChanged.emit()

    # ========================================
    # PRESENTATION METADATA
    # ========================================

    @staticmethod
    def _binding_icon_source(
        binding: ActionBinding | None,
    ) -> str:
        """Derive an icon URL from an application binding."""

        if binding is None:
            return ""

        if binding.action_type != "application.launch":
            return ""

        executable = binding.parameters.get("path", "")

        return application_icon_source(executable)

    # ========================================
    # SHARED ACTION MODEL
    # ========================================

    @Property("QVariantList", notify=actionSlotsChanged)
    def actionSlots(self) -> list[dict[str, Any]]:
        """Return a visual snapshot of configurable slots."""

        bindings = {
            binding.action_id: binding
            for binding in self._engine.list_bindings()
        }

        slots = []

        for action_id in range(1, self.TOTAL_ACTIONS + 1):
            page = (
                (action_id - 1) // self.SWITCHES_PER_PAGE
            ) + 1

            switch_number = (
                (action_id - 1) % self.SWITCHES_PER_PAGE
            ) + 1

            binding = bindings.get(action_id)

            slots.append({
                "actionId": action_id,
                "page": page,
                "switchNumber": switch_number,
                "assigned": binding is not None,
                "actionType": (
                    binding.action_type
                    if binding is not None
                    else ""
                ),
                "parameters": (
                    dict(binding.parameters)
                    if binding is not None
                    else {}
                ),
                "iconSource": self._binding_icon_source(
                    binding
                ),
            })

        return slots

    @Property(int, notify=actionSlotsChanged)
    def assignedCount(self) -> int:
        return len(self._engine.list_bindings())

    # ========================================
    # INTERNAL HELPERS
    # ========================================

    @classmethod
    def _validate_slot_id(cls, action_id: int) -> None:
        if (
            type(action_id) is not int
            or not 1 <= action_id <= cls.TOTAL_ACTIONS
        ):
            raise ValueError(
                f"Action ID must be between 1 "
                f"and {cls.TOTAL_ACTIONS}."
            )

    @staticmethod
    def _result(
        ok: bool,
        message: str,
    ) -> dict[str, Any]:

        return {
            "ok": ok,
            "message": message,
        }

    # ========================================
    # LOCAL FILE SELECTION
    # ========================================

    @Slot(QUrl, QUrl, result=bool)
    def isSameProfileFile(
        self,
        first_url: QUrl,
        second_url: QUrl,
    ) -> bool:
        """Compare two normalized profile destinations."""

        try:
            first = self._local_profile_path(
                first_url
            ).resolve()

            second = self._local_profile_path(
                second_url
            ).resolve()

            if first == second:
                return True

            try:
                return first.samefile(second)

            except OSError:
                return False

        except (
            OSError,
            TypeError,
            ValueError,
            RuntimeError,
        ):
            return False

    @Slot(QUrl, result=str)
    def localExecutablePath(self, file_url: QUrl) -> str:
        """Convert a local file URL into a native file path."""

        if (
            not file_url.isValid()
            or not file_url.isLocalFile()
        ):
            return ""

        local_path = file_url.toLocalFile()

        if not local_path:
            return ""

        return QDir.toNativeSeparators(local_path)

    # ========================================
    # ACTION ASSIGNMENT
    # ========================================

    @Slot(int, str, "QVariantMap", result="QVariantMap")
    def assignAction(
        self,
        action_id: int,
        action_type: str,
        parameters: dict[str, Any],
    ) -> dict[str, Any]:
        """Validate and assign an action without executing it."""

        try:
            self._validate_slot_id(action_id)

            binding = ActionBinding(
                action_id=action_id,
                action_type=action_type,
                parameters=parameters,
            )

            self._engine.bind_action(binding)

        except (TypeError, ValueError) as error:
            return self._result(False, str(error))

        except Exception:
            logger.exception(
                "Unexpected action assignment error"
            )

            return self._result(
                False,
                "An unexpected assignment error occurred.",
            )

        self._refresh_dirty_state()

        self.actionSlotsChanged.emit()

        return self._result(
            True,
            f"Action {action_id:02d} assigned successfully.",
        )

    # ========================================
    # ACTION REMOVAL
    # ========================================

    @Slot(int, result="QVariantMap")
    def clearAction(
        self,
        action_id: int,
    ) -> dict[str, Any]:
        """Remove an existing action assignment."""

        try:
            self._validate_slot_id(action_id)

            removed = self._engine.unbind_action(action_id)

        except (TypeError, ValueError) as error:
            return self._result(False, str(error))

        except Exception:
            logger.exception(
                "Unexpected action removal error"
            )

            return self._result(
                False,
                "An unexpected removal error occurred.",
            )

        if removed:
            self._refresh_dirty_state()

            self.actionSlotsChanged.emit()

            return self._result(
                True,
                f"Action {action_id:02d} cleared successfully.",
            )

        return self._result(
            True,
            f"Action {action_id:02d} is already unassigned.",
        )
    # ========================================
    # PROFILE STATE MANAGEMENT
    # ========================================

    def _activate_profile(
        self,
        config: DeckConfig,
        path: Path | None,
    ) -> None:
        """Activate an already applied configuration."""

        self._profile_name = config.name

        self._profile_path = path

        self._clean_config = config

        self._is_dirty = False

        self.profileChanged.emit()

        self.actionSlotsChanged.emit()

    def _check_pending_changes(
        self,
        discard_changes: bool,
    ) -> dict[str, Any] | None:
        """Protect the active profile from accidental replacement."""

        if self._is_dirty and not discard_changes:

            return {
                "ok": False,
                "requiresConfirmation": True,
                "message": (
                    "The active profile contains unsaved changes."
                ),
            }

        return None

    # ========================================
    # PROFILE FILE PATH
    # ========================================

    @staticmethod
    def _local_profile_path(
        file_url: QUrl,
        must_exist: bool = True,
    ) -> Path:
        """Convert a local file URL into an absolute path."""

        if (
            not file_url.isValid()
            or not file_url.isLocalFile()
        ):
            raise ValueError(
                "A valid local file must be selected."
            )

        local_path = file_url.toLocalFile()

        if not local_path:
            raise ValueError(
                "The selected file path is empty."
            )

        path = Path(local_path)

        if not path.is_absolute():
            raise ValueError(
                "The profile path must be absolute."
            )

        return path.resolve(strict=must_exist)

    # ========================================
    # CREATE NEW PROFILE
    # ========================================

    @Slot(str, result="QVariantMap")
    @Slot(str, bool, result="QVariantMap")
    def newProfile(
        self,
        name: str,
        discard_changes: bool = False,
    ) -> dict[str, Any]:
        """Create a new empty profile."""

        pending = self._check_pending_changes(
            discard_changes
        )

        if pending is not None:
            return pending

        try:
            config = self._configuration.create_empty(
                name
            )

        except (ConfigError, TypeError, ValueError) as error:
            return self._result(False, str(error))

        except Exception:
            logger.exception(
                "Unexpected profile creation error"
            )

            return self._result(
                False,
                "Unable to create the profile.",
            )

        self._activate_profile(
            config,
            None,
        )

        logger.info(
            "New profile created: %s",
            config.name,
        )

        return self._result(
            True,
            f"Profile '{config.name}' created successfully.",
        )

    # ========================================
    # OPEN EXISTING PROFILE
    # ========================================

    @Slot(QUrl, result="QVariantMap")
    @Slot(QUrl, bool, result="QVariantMap")
    def openProfile(
        self,
        file_url: QUrl,
        discard_changes: bool = False,
    ) -> dict[str, Any]:
        """Load and activate an existing configuration."""

        pending = self._check_pending_changes(
            discard_changes
        )

        if pending is not None:
            return pending

        try:
            path = self._local_profile_path(
                file_url
            )

            if not path.is_file():
                raise ValueError(
                    "The selected path is not a file."
                )

            config = self._configuration.load(
                path
            )

        except (
            ConfigError,
            OSError,
            TypeError,
            ValueError,
        ) as error:

            return self._result(
                False,
                str(error),
            )

        except Exception:
            logger.exception(
                "Unexpected profile loading error"
            )

            return self._result(
                False,
                "Unable to open the profile.",
            )

        self._activate_profile(
            config,
            path,
        )

        logger.info(
            "Profile opened: %s | Bindings: %d",
            config.name,
            config.binding_count,
        )

        return self._result(
            True,
            f"Profile '{config.name}' opened successfully.",
        )

    # ========================================
    # PERSISTENT PROFILE STATE
    # ========================================

    def _mark_profile_saved(
        self,
        config: DeckConfig,
        path: Path,
    ) -> None:
        """Update the clean baseline after a successful save."""

        previous_state = (
            self._profile_name,
            self._profile_path,
            self._is_dirty,
        )

        self._profile_name = config.name

        self._profile_path = path

        self._clean_config = config

        self._is_dirty = False

        current_state = (
            self._profile_name,
            self._profile_path,
            self._is_dirty,
        )

        if current_state != previous_state:
            self.profileChanged.emit()

    # ========================================
    # INTERNAL SAVE OPERATION
    # ========================================

    def _save_to_path(
        self,
        path: Path,
    ) -> dict[str, Any]:
        """Persist the active profile without changing assignments."""

        try:
            config = self._configuration.save(
                self._profile_name,
                path,
            )

        except (
            ConfigError,
            OSError,
            TypeError,
            ValueError,
        ) as error:

            return self._result(
                False,
                str(error),
            )

        except Exception:
            logger.exception(
                "Unexpected profile saving error"
            )

            return self._result(
                False,
                "Unable to save the profile.",
            )

        self._mark_profile_saved(
            config,
            path,
        )

        logger.info(
            "Profile saved: %s | Bindings: %d | Path: %s",
            config.name,
            config.binding_count,
            path,
        )

        return self._result(
            True,
            f"Profile '{config.name}' saved successfully.",
        )

    # ========================================
    # SAVE ACTIVE PROFILE
    # ========================================

    @Slot(result="QVariantMap")
    def saveProfile(self) -> dict[str, Any]:
        """Save the active profile to its associated file."""

        if self._profile_path is None:

            return {
                "ok": False,
                "requiresPath": True,
                "message": (
                    "Select a destination for the profile."
                ),
            }

        return self._save_to_path(
            self._profile_path
        )

    # ========================================
    # SAVE PROFILE AS
    # ========================================

    @Slot(QUrl, result="QVariantMap")
    @Slot(QUrl, bool, result="QVariantMap")
    def saveProfileAs(
        self,
        file_url: QUrl,
        overwrite: bool = False,
    ) -> dict[str, Any]:
        """Save the profile to a new local JSON file."""

        destination = self._save_destination(
            file_url,
            overwrite,
        )

        if isinstance(destination, dict):
            return destination

        return self._save_to_path(destination)

    # ========================================
    # DUPLICATE ACTIVE PROFILE
    # ========================================

    @Slot(str, result="QVariantMap")
    def duplicateProfile(
        self,
        name: str,
    ) -> dict[str, Any]:
        """Create an independent unsaved copy of the active profile."""

        try:
            config = self._configuration.snapshot(
                name
            )

            if config.name.casefold() == (
                self._profile_name.casefold()
            ):
                raise ValueError(
                    "The duplicate must have a different profile name."
                )

        except (
            ConfigError,
            TypeError,
            ValueError,
        ) as error:

            return self._result(
                False,
                str(error),
            )

        except Exception:
            logger.exception(
                "Unexpected profile duplication error"
            )

            return self._result(
                False,
                "Unable to duplicate the profile.",
            )

        previous_name = self._profile_name

        self._activate_unsaved_profile(config)

        logger.info(
            "Profile duplicated: %s -> %s | Bindings: %d",
            previous_name,
            config.name,
            config.binding_count,
        )

        return self._result(
            True,
            f"Profile '{config.name}' duplicated successfully.",
        )

    # ========================================
    # SHARED JSON DESTINATION VALIDATION
    # ========================================

    def _save_destination(
        self,
        file_url: QUrl,
        overwrite: bool,
        *,
        forbid_active: bool = False,
    ) -> Path | dict[str, Any]:
        """Validate a destination without changing profile state."""

        try:
            path = self._local_profile_path(
                file_url,
                must_exist=False,
            )

            if (
                forbid_active
                and self._profile_path is not None
                and path == self._profile_path.resolve()
            ):
                raise ValueError(
                    "Export destination must differ "
                    "from the active profile file."
                )

            if path.suffix.lower() != ".json":
                raise ValueError(
                    "The profile file must use the .json extension."
                )

            if not path.parent.is_dir():
                raise ValueError(
                    "The destination directory does not exist."
                )

            if path.exists():

                if not path.is_file():
                    raise ValueError(
                        "The selected destination is not a file."
                    )

                if not overwrite:

                    return {
                        "ok": False,
                        "requiresOverwrite": True,
                        "message": (
                            "The destination file already exists."
                        ),
                    }

        except (
            OSError,
            TypeError,
            ValueError,
            RuntimeError,
        ) as error:

            return self._result(
                False,
                str(error),
            )

        return path


    # ========================================
    # UNSAVED PROFILE ACTIVATION
    # ========================================

    def _activate_unsaved_profile(
        self,
        config: DeckConfig,
    ) -> None:
        """Activate an independent profile requiring a save."""

        self._profile_name = config.name
        self._profile_path = None

        self._clean_config = None
        self._is_dirty = True

        self.profileChanged.emit()
        self.actionSlotsChanged.emit()

    # ========================================
    # IMPORT PROFILE
    # ========================================

    @Slot(QUrl, result="QVariantMap")
    @Slot(QUrl, bool, result="QVariantMap")
    def importProfile(
        self,
        file_url: QUrl,
        discard_changes: bool = False,
    ) -> dict[str, Any]:
        """Import a JSON profile as an independent unsaved copy."""

        pending = self._check_pending_changes(
            discard_changes
        )

        if pending is not None:
            return pending

        try:
            path = self._local_profile_path(
                file_url
            )

            if not path.is_file():
                raise ValueError(
                    "The import source must be a file."
                )

            config = self._configuration.load(
                path
            )

        except (
            ConfigError,
            OSError,
            TypeError,
            ValueError,
        ) as error:

            return self._result(
                False,
                str(error),
            )

        except Exception:
            logger.exception(
                "Unexpected profile import error"
            )

            return self._result(
                False,
                "Unable to import the profile.",
            )

        self._activate_unsaved_profile(config)

        logger.info(
            "Profile imported: %s | Bindings: %d",
            config.name,
            config.binding_count,
        )

        return self._result(
            True,
            f"Profile '{config.name}' imported successfully.",
        )

    # ========================================
    # EXPORT PROFILE
    # ========================================

    @Slot(QUrl, result="QVariantMap")
    @Slot(QUrl, bool, result="QVariantMap")
    def exportProfile(
        self,
        file_url: QUrl,
        overwrite: bool = False,
    ) -> dict[str, Any]:
        """Export the active configuration without changing its state."""

        destination = self._save_destination(
            file_url,
            overwrite,
            forbid_active=True,
        )

        if isinstance(destination, dict):
            return destination

        try:
            self._configuration.save(
                self._profile_name,
                destination,
            )

        except (
            ConfigError,
            OSError,
            TypeError,
            ValueError,
        ) as error:

            return self._result(
                False,
                str(error),
            )

        except Exception:
            logger.exception(
                "Unexpected profile export error"
            )

            return self._result(
                False,
                "Unable to export the profile.",
            )

        logger.info(
            "Profile exported: %s",
            destination,
        )

        return self._result(
            True,
            f"Profile '{self._profile_name}' exported successfully.",
        )
