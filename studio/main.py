
"""POIDE Deck Studio application entry point."""

import sys
import logging

from PySide6.QtCore import QUrl, Qt, QTimer
from PySide6.QtGui import QIcon
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtWidgets import QApplication


from poide_studio.runtime_paths import (
    application_icon_path,
    main_qml_path,
)


def main() -> int:
    """Initialize and run POIDE Deck Studio."""

    logging.basicConfig(
        level=logging.INFO,
        format="[%(levelname)s] %(message)s",
        stream=sys.stdout,
    )

    app = QApplication(sys.argv)

    app.setApplicationName("POIDE Deck Studio")
    app.setOrganizationName("POIDE")
    app.setOrganizationDomain("poide.co")

    # ========================================
    # SINGLE INSTANCE PROTECTION
    # ========================================

    try:
        from poide_studio.single_instance_service import (
            SingleInstanceService,
        )

        instance_service = SingleInstanceService(
            parent=app,
        )

        if not instance_service.start():
            logging.info(
                "Existing POIDE Deck Studio instance detected"
            )

            if instance_service.notify_primary():
                logging.info(
                    "Existing Studio instance activated"
                )

                return 0

            logging.error(
                "Unable to activate existing Studio instance"
            )

            return 1

    except Exception:
        logging.exception(
            "Single instance initialization failed"
        )

        return 1

    logging.info("Primary Studio instance acquired")

    # ========================================
    # INSTALLER STARTUP SYNCHRONIZATION
    # ========================================

    if "--sync-startup-registration" in sys.argv:
        try:
            if not getattr(sys, "frozen", False):
                return 1

            from poide_studio.application_settings_service import (
                ApplicationSettingsService,
            )

            from poide_studio.windows_startup_service import (
                WindowsStartupService,
            )

            settings = ApplicationSettingsService().load()
            startup = WindowsStartupService()

            if not startup.available:
                return 1

            startup.set_enabled(
                settings.start_with_windows
            )

            logging.info(
                "Windows startup registration synchronized"
            )

            return 0

        except Exception:
            logging.exception(
                "Windows startup synchronization failed"
            )

            return 1

        finally:
            instance_service.stop()


    icon_path = application_icon_path()

    if icon_path.is_file():
        app.setWindowIcon(QIcon(str(icon_path)))
    else:
        print("[WARNING] Application icon not found")

    QQuickStyle.setStyle("Basic")

    # ========================================
    # CORE AND CONTROLLER INITIALIZATION
    # ========================================

    try:
        from poide_studio.controllers.studio_controller import (
            StudioController,
        )

        engine = QQmlApplicationEngine()

        controller = StudioController(parent=engine)

    except Exception as error:
        print(f"[ERROR] Core initialization failed: {error}")

        instance_service.stop()

        return 1

    engine.rootContext().setContextProperty(
        "studioController",
        controller,
    )

    print(
        f"[INFO] POIDE Deck Core "
        f"v{controller.coreVersion} integrated"
    )

    print(
        f"[INFO] Registered action types: "
        f"{len(controller.actionTypes)}"
    )

    # ========================================
    # APPLICATION SETTINGS AND SESSION
    # ========================================

    from poide_studio.controllers.settings_controller import (
        SettingsController,
    )

    from poide_studio.session_service import (
        SessionService,
    )

    try:
        settings_controller = SettingsController(
            parent=engine,
        )

        session_service = SessionService(
            controller,
            settings_controller,
            parent=engine,
        )

        engine.rootContext().setContextProperty(
            "settingsController",
            settings_controller,
        )

        logging.info("Application settings initialized")

        if settings_controller.error:
            logging.warning(
                "Application settings recovery: %s",
                settings_controller.error,
            )

        startup_profile_ok = session_service.restoreProfile()

        if startup_profile_ok:
            logging.info("Startup profile initialization completed")
        else:
            logging.warning(
                "Startup profile unavailable; "
                "empty workspace retained"
            )

    except Exception:
        logging.exception(
            "Application settings initialization failed"
        )

        controller._shutdown_device()
        instance_service.stop()

        return 1

    # ========================================
    # NATIVE APPLICATION ICON PROVIDER
    # ========================================

    try:
        from poide_studio.application_icons import (
            PROVIDER_ID,
            ApplicationIconProvider,
        )

        icon_provider = ApplicationIconProvider()

        engine.addImageProvider(
            PROVIDER_ID,
            icon_provider,
        )

    except Exception as error:
        print(
            f"[ERROR] Icon provider initialization failed: "
            f"{error}"
        )

        instance_service.stop()

        return 1

    print("[INFO] Application icon provider registered")

    # ========================================
    # QML INITIALIZATION
    # ========================================

    qml_file = main_qml_path()

    start_in_background = (
        settings_controller.settings.start_in_background
        and startup_profile_ok
        and not settings_controller.error
    )

    engine.setInitialProperties({
        "initiallyVisible": not start_in_background,
    })

    engine.load(QUrl.fromLocalFile(str(qml_file)))

    if not engine.rootObjects():
        print("[ERROR] Failed to load POIDE Deck Studio")

        instance_service.stop()

        return 1

    # ========================================
    # SYSTEM TRAY INTEGRATION
    # ========================================

    from poide_studio.system_tray_service import (
        SystemTrayService,
    )

    window = engine.rootObjects()[0]

    tray_service = SystemTrayService(
        app.windowIcon(),
        parent=app,
    )

    last_window_state = window.windowState()

    def remember_window_state(state) -> None:
        """Remember the window state before minimization."""

        nonlocal last_window_state

        if state in (
            Qt.WindowState.WindowNoState,
            Qt.WindowState.WindowMaximized,
            Qt.WindowState.WindowFullScreen,
        ):
            last_window_state = state

    window.windowStateChanged.connect(
        remember_window_state
    )

    def restore_window() -> None:
        """Restore the previous window state and activate Studio."""

        if not window.isVisible():
            window.restoreFromBackground()

        elif window.windowStates() & Qt.WindowState.WindowMinimized:
            if last_window_state == Qt.WindowState.WindowMaximized:
                window.showMaximized()

            elif last_window_state == Qt.WindowState.WindowFullScreen:
                window.showFullScreen()

            else:
                window.showNormal()

        else:
            window.show()

        window.raise_()
        window.requestActivate()

    instance_service.activationRequested.connect(
        restore_window
    )

    def request_application_exit() -> None:
        """Request a protected application exit."""

        restore_window()

        window.requestApplicationExit()

    def update_tray_status() -> None:
        """Reflect the current device state in the system tray."""

        state = controller.deviceState
        port = controller.devicePort

        if state == "connected":
            status = (
                "Connected - Ready"
                if controller.deviceReady
                else "Connected - Waiting for device"
            )

        elif state == "connecting":
            status = "Connecting"

        elif state == "disconnecting":
            status = "Disconnecting"

        elif state == "disconnected":
            status = "Disconnected"

        else:
            status = str(state).capitalize()

        if port and state != "disconnected":
            status += f" ({port})"

        tray_service.set_status(status)

    if tray_service.start():
        tray_service.restoreRequested.connect(
            restore_window
        )

        tray_service.exitRequested.connect(
            request_application_exit
        )

        app.aboutToQuit.connect(
            tray_service.stop
        )

        window.setProperty(
            "backgroundModeEnabled",
            True,
        )

        controller.deviceStateChanged.connect(
            update_tray_status
        )

        controller.deviceStatusChanged.connect(
            update_tray_status
        )

        update_tray_status()

        logging.info("System tray device status synchronized")
        logging.info("System tray service initialized")
        logging.info("Background operation enabled")

        if start_in_background:
            logging.info("Studio started in the system tray")

    else:
        window.setProperty(
            "backgroundModeEnabled",
            False,
        )

        if start_in_background:
            window.showNormal()

        logging.warning(
            "System tray unavailable; "
            "standard window operation retained"
        )

    # ========================================
    # AUTOMATIC DEVICE CONNECTION
    # ========================================

    from poide_studio.device_connection_service import (
        DeviceConnectionService,
    )

    connection_service = DeviceConnectionService(
        controller,
        settings_controller,
        parent=engine,
    )

    app.aboutToQuit.connect(
        connection_service.stop
    )

    if startup_profile_ok and not settings_controller.error:
        if settings_controller.settings.auto_connect:
            QTimer.singleShot(
                0,
                connection_service.connectAutomatically,
            )

            logging.info(
                "Automatic device connection scheduled"
            )
    else:
        logging.warning(
            "Automatic device connection skipped "
            "because startup recovery failed"
        )

    print("[INFO] POIDE Deck Studio initialized")

    try:
        return app.exec()

    finally:
        instance_service.stop()


if __name__ == "__main__":
    sys.exit(main())
