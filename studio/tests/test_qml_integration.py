"""Integration tests between Python and QML in POIDE Deck Studio."""

import pytest

from shiboken6 import delete

from PySide6.QtCore import QUrl

from PySide6.QtQml import (
    QQmlEngine,
    QQmlComponent,
)

from poide_studio.application_icons import (
    PROVIDER_ID,
    ApplicationIconProvider,
    application_icon_source,
)


# ========================================
# QML ENGINE FIXTURE
# ========================================


@pytest.fixture
def qml_engine(
    qt_app,
    controller,
):
    engine = QQmlEngine()

    engine.rootContext().setContextProperty(
        "studioController",
        controller,
    )

    yield engine

    delete(engine)

    qt_app.processEvents()


# ========================================
# QML COMPONENT FACTORY
# ========================================


@pytest.fixture
def create_qml(
    qt_app,
    qml_engine,
):
    objects = []
    components = []

    def create(source):
        component = QQmlComponent(
            qml_engine
        )

        components.append(component)

        component.setData(
            source.encode("utf-8"),
            QUrl(),
        )

        assert component.isReady(), (
            component.errorString()
        )

        obj = component.create()

        assert obj is not None, (
            component.errorString()
        )

        objects.append(obj)

        qt_app.processEvents()

        return obj

    yield create

    for obj in reversed(objects):
        delete(obj)

    for component in reversed(components):
        delete(component)

    qt_app.processEvents()


# ========================================
# CORE VERSION EXPOSURE
# ========================================


def test_qml_can_read_core_version(create_qml):

    obj = create_qml("""
        import QtQml

        QtObject {
            property string observedVersion:
                studioController.coreVersion
        }
    """)

    assert obj.property(
        "observedVersion"
    ) == "0.1.0"


# ========================================
# ACTION TYPES AND CATALOGS
# ========================================


def test_qml_can_read_action_types(create_qml):

    obj = create_qml("""
        import QtQml

        QtObject {
            property int actionCount:
                studioController.actionTypes.length

            property bool hasKeyboard:
                studioController.actionTypes.includes(
                    "keyboard.press"
                )

            property bool hasApplication:
                studioController.actionTypes.includes(
                    "application.launch"
                )
        }
    """)

    assert obj.property("actionCount") == 5

    assert obj.property("hasKeyboard") is True

    assert obj.property("hasApplication") is True


def test_qml_can_read_action_catalog(create_qml):

    obj = create_qml("""
        import QtQml

        QtObject {
            property int catalogCount:
                studioController.actionCatalog.length

            property string firstLabel:
                studioController.actionCatalog[0].label

            property string firstType:
                studioController.actionCatalog[0].actionType
        }
    """)

    assert obj.property("catalogCount") == 6

    assert obj.property("firstLabel") == "Unassigned"

    assert obj.property("firstType") == ""


def test_qml_can_read_key_catalog(
    create_qml,
    controller,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property int keyCount:
                studioController.keyCatalog.length

            property bool hasControl:
                studioController.keyCatalog.some(
                    key => key.value === "ctrl"
                        && key.label === "Ctrl"
                )

            property bool hasVolumeDown:
                studioController.keyCatalog.some(
                    key => key.value === "volumedown"
                )
        }
    """)

    assert obj.property("keyCount") == len(
        controller.keyCatalog
    )

    assert obj.property("hasControl") is True

    assert obj.property("hasVolumeDown") is True


# ========================================
# SHARED ACTION MODEL
# ========================================


def test_qml_can_read_all_action_slots(create_qml):

    obj = create_qml("""
        import QtQml

        QtObject {
            property int slotCount:
                studioController.actionSlots.length

            property int firstId:
                studioController.actionSlots[0].actionId

            property int lastId:
                studioController.actionSlots[89].actionId

            property int lastPage:
                studioController.actionSlots[89].page

            property int lastSwitch:
                studioController.actionSlots[89].switchNumber

            property bool allUnassigned:
                studioController.actionSlots.every(
                    slot => !slot.assigned
                )
        }
    """)

    assert obj.property("slotCount") == 90

    assert obj.property("firstId") == 1

    assert obj.property("lastId") == 90

    assert obj.property("lastPage") == 15

    assert obj.property("lastSwitch") == 6

    assert obj.property("allUnassigned") is True


def test_qml_initial_assigned_count(create_qml):

    obj = create_qml("""
        import QtQml

        QtObject {
            property int observedCount:
                studioController.assignedCount
        }
    """)

    assert obj.property("observedCount") == 0


# ========================================
# REACTIVE PROPERTY UPDATES
# ========================================


@pytest.fixture
def reactive_model(create_qml):

    return create_qml("""
        import QtQml

        QtObject {
            property int observedCount:
                studioController.assignedCount

            property bool observedAssigned:
                studioController.actionSlots[0].assigned

            property string observedType:
                studioController.actionSlots[0].actionType

            property string observedIcon:
                studioController.actionSlots[0].iconSource

            property string observedKey:
                observedType === "keyboard.press"
                ? studioController.actionSlots[0].parameters.key
                : ""
        }
    """)


def test_qml_receives_assignment_update(
    qt_app,
    controller,
    reactive_model,
):

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    qt_app.processEvents()

    assert reactive_model.property(
        "observedCount"
    ) == 1

    assert reactive_model.property(
        "observedAssigned"
    ) is True

    assert reactive_model.property(
        "observedType"
    ) == "keyboard.press"

    assert reactive_model.property(
        "observedKey"
    ) == "enter"


def test_qml_receives_replacement_update(
    qt_app,
    controller,
    reactive_model,
):

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "f5"},
    )["ok"]

    qt_app.processEvents()

    assert reactive_model.property(
        "observedCount"
    ) == 1

    assert reactive_model.property(
        "observedKey"
    ) == "f5"


def test_qml_receives_clear_update(
    qt_app,
    controller,
    reactive_model,
):

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    assert controller.clearAction(1)["ok"]

    qt_app.processEvents()

    assert reactive_model.property(
        "observedCount"
    ) == 0

    assert reactive_model.property(
        "observedAssigned"
    ) is False

    assert reactive_model.property(
        "observedType"
    ) == ""

    assert reactive_model.property(
        "observedKey"
    ) == ""


def test_invalid_assignment_preserves_qml_state(
    qt_app,
    controller,
    reactive_model,
):

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    result = controller.assignAction(
        1,
        "keyboard.press",
        {"key": "invalid_poide_key"},
    )

    assert result["ok"] is False

    qt_app.processEvents()

    assert reactive_model.property(
        "observedCount"
    ) == 1

    assert reactive_model.property(
        "observedAssigned"
    ) is True

    assert reactive_model.property(
        "observedKey"
    ) == "enter"


# ========================================
# ACTION ASSIGNMENT FROM QML
# ========================================


def test_qml_can_assign_debug_action(
    create_qml,
    controller,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: false

            Component.onCompleted: {
                const result = studioController.assignAction(
                    1,
                    "debug.log",
                    {
                        "message": "Assigned from QML"
                    }
                )

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is True

    assert controller.assignedCount == 1

    binding = controller.action_engine.get_binding(1)

    assert binding.action_type == "debug.log"

    assert binding.parameters == {
        "message": "Assigned from QML",
    }


def test_qml_can_assign_keyboard_key(
    create_qml,
    controller,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: false

            Component.onCompleted: {
                const result = studioController.assignAction(
                    2,
                    "keyboard.press",
                    {
                        "key": "f5"
                    }
                )

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is True

    binding = controller.action_engine.get_binding(2)

    assert binding.parameters == {
        "key": "f5",
    }


def test_qml_array_converts_to_hotkey_parameters(
    create_qml,
    controller,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: false

            Component.onCompleted: {
                const result = studioController.assignAction(
                    3,
                    "keyboard.hotkey",
                    {
                        "keys": ["ctrl", "shift", "s"]
                    }
                )

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is True

    binding = controller.action_engine.get_binding(3)

    assert binding.parameters == {
        "keys": ["ctrl", "shift", "s"],
    }


def test_qml_can_assign_browser_action(
    create_qml,
    controller,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: false

            Component.onCompleted: {
                const result = studioController.assignAction(
                    4,
                    "browser.open",
                    {
                        "url": "https://example.com"
                    }
                )

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is True

    binding = controller.action_engine.get_binding(4)

    assert binding.action_type == "browser.open"

    assert binding.parameters == {
        "url": "https://example.com",
    }


def test_qml_can_assign_application(
    qml_engine,
    create_qml,
    controller,
    executable_path,
):

    qml_engine.rootContext().setContextProperty(
        "testExecutable",
        executable_path,
    )

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: false

            Component.onCompleted: {
                const result = studioController.assignAction(
                    5,
                    "application.launch",
                    {
                        "path": testExecutable,
                        "args": ["--version"]
                    }
                )

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is True

    binding = controller.action_engine.get_binding(5)

    assert binding.action_type == "application.launch"

    assert binding.parameters == {
        "path": executable_path,
        "args": ["--version"],
    }


# ========================================
# ERROR HANDLING THROUGH QML
# ========================================


def test_qml_receives_validation_error(
    create_qml,
    controller,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: true

            property string errorMessage: ""

            Component.onCompleted: {
                const result = studioController.assignAction(
                    1,
                    "keyboard.hotkey",
                    {
                        "keys": ["ctrl", "ctrl"]
                    }
                )

                accepted = result.ok

                errorMessage = result.message
            }
        }
    """)

    assert obj.property("accepted") is False

    assert obj.property("errorMessage").strip()

    assert controller.assignedCount == 0


def test_invalid_qml_replacement_preserves_binding(
    create_qml,
    controller,
):

    assert controller.assignAction(
        1,
        "keyboard.press",
        {"key": "enter"},
    )["ok"]

    previous = controller.actionSlots[0]

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: true

            Component.onCompleted: {
                const result = studioController.assignAction(
                    1,
                    "browser.open",
                    {
                        "url": "file:///example.exe"
                    }
                )

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is False

    assert controller.actionSlots[0] == previous

    assert controller.assignedCount == 1


# ========================================
# CLEAR ACTION THROUGH QML
# ========================================


def test_qml_can_clear_action(
    create_qml,
    controller,
):

    assert controller.assignAction(
        1,
        "debug.log",
        {"message": "Test"},
    )["ok"]

    obj = create_qml("""
        import QtQml

        QtObject {
            property bool accepted: false

            Component.onCompleted: {
                const result =
                    studioController.clearAction(1)

                accepted = result.ok
            }
        }
    """)

    assert obj.property("accepted") is True

    assert controller.assignedCount == 0

    assert controller.action_engine.get_binding(1) is None


# ========================================
# FILE URL CONVERSION THROUGH QML
# ========================================


def test_qml_local_file_url_conversion(
    qml_engine,
    create_qml,
    controller,
    executable_path,
):

    file_url = QUrl.fromLocalFile(
        executable_path
    )

    qml_engine.rootContext().setContextProperty(
        "testFileUrl",
        file_url,
    )

    obj = create_qml("""
        import QtQml

        QtObject {
            property string localPath:
                studioController.localExecutablePath(
                    testFileUrl
                )
        }
    """)

    assert obj.property("localPath") == (
        controller.localExecutablePath(file_url)
    )


def test_qml_non_local_file_url_rejected(
    create_qml,
):

    obj = create_qml("""
        import QtQml

        QtObject {
            property string localPath:
                studioController.localExecutablePath(
                    "https://example.com/application.exe"
                )
        }
    """)

    assert obj.property("localPath") == ""


# ========================================
# NATIVE APPLICATION ICONS IN QML
# ========================================


def test_qml_receives_application_icon_source(
    qt_app,
    controller,
    reactive_model,
    executable_path,
):

    assert controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    qt_app.processEvents()

    assert reactive_model.property(
        "observedIcon"
    ) == application_icon_source(
        executable_path
    )


def test_qml_icon_source_removed_after_clear(
    qt_app,
    controller,
    reactive_model,
    executable_path,
):

    assert controller.assignAction(
        1,
        "application.launch",
        {
            "path": executable_path,
            "args": [],
        },
    )["ok"]

    assert reactive_model.property(
        "observedIcon"
    )

    assert controller.clearAction(1)["ok"]

    qt_app.processEvents()

    assert reactive_model.property(
        "observedIcon"
    ) == ""


# ========================================
# QML IMAGE PROVIDER INTEGRATION
# ========================================


def test_qml_loads_image_from_native_provider(
    qml_engine,
    create_qml,
    executable_path,
):

    provider = ApplicationIconProvider()

    qml_engine.addImageProvider(
        PROVIDER_ID,
        provider,
    )

    qml_engine.rootContext().setContextProperty(
        "testIconSource",
        application_icon_source(
            executable_path
        ),
    )

    obj = create_qml("""
        import QtQuick

        Image {
            source: testIconSource

            sourceSize.width: 64
            sourceSize.height: 64

            asynchronous: false
            cache: false

            property bool imageLoaded:
                status === Image.Ready
        }
    """)

    assert obj.property("imageLoaded") is True

    assert provider.cache_size >= 1


def test_qml_loads_fallback_for_missing_executable(
    qml_engine,
    create_qml,
    tmp_path,
):

    provider = ApplicationIconProvider()

    qml_engine.addImageProvider(
        PROVIDER_ID,
        provider,
    )

    missing_executable = (
        tmp_path / "missing.exe"
    )

    qml_engine.rootContext().setContextProperty(
        "testIconSource",
        application_icon_source(
            str(missing_executable)
        ),
    )

    obj = create_qml("""
        import QtQuick

        Image {
            source: testIconSource

            sourceSize.width: 64
            sourceSize.height: 64

            asynchronous: false
            cache: false

            property bool imageLoaded:
                status === Image.Ready
        }
    """)

    assert obj.property("imageLoaded") is True

    assert provider.cache_size == 0