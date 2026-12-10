
"""POIDE Deck Studio application entry point."""

import sys
import logging
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QIcon
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtWidgets import QApplication


STUDIO_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = STUDIO_DIR.parent
BRANDING_DIR = PROJECT_ROOT / "assets" / "branding"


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

    icon_path = BRANDING_DIR / "logo-deck.png"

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

        return 1

    print("[INFO] Application icon provider registered")

    # ========================================
    # QML INITIALIZATION
    # ========================================

    qml_file = (
        STUDIO_DIR
        / "poide_studio"
        / "qml"
        / "Main.qml"
    )

    engine.load(QUrl.fromLocalFile(str(qml_file)))

    if not engine.rootObjects():
        print("[ERROR] Failed to load POIDE Deck Studio")
        return 1

    print("[INFO] POIDE Deck Studio initialized")

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
