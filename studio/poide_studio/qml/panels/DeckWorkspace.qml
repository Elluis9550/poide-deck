import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../components"

Rectangle {
    id: workspace

    required property QtObject studioTheme

    property int editingPage: 1
    property int selectedSwitch: 0

    signal switchSelected(int switchNumber)
    signal pageRequested(int page)

    color: studioTheme.background

    // ========================================
    // SHARED CORE MODEL
    // ========================================

    readonly property var actionSlots:
        studioController.actionSlots

    readonly property var actionCatalog:
        studioController.actionCatalog

    readonly property var keyCatalog:
        studioController.keyCatalog

    readonly property int assignedCount:
        studioController.assignedCount

    // ========================================
    // PAGE AND ACTION IDENTIFIERS
    // ========================================

    function actionId(switchNumber) {
        return (editingPage - 1) * 6 + switchNumber
    }

    function formatActionId(switchNumber) {
        return "#" + actionId(switchNumber)
            .toString()
            .padStart(2, "0")
    }

    function previousPage() {
        return editingPage === 1
            ? 15
            : editingPage - 1
    }

    function nextPage() {
        return editingPage === 15
            ? 1
            : editingPage + 1
    }

    // ========================================
    // PRESENTATION HELPERS
    // ========================================

    function keyLabel(value) {
        const normalized = String(value)
            .trim()
            .toLowerCase()

        for (let i = 0; i < keyCatalog.length; i++) {
            if (keyCatalog[i].value === normalized)
                return keyCatalog[i].label
        }

        return String(value)
    }

    function actionLabel(actionType) {
        for (let i = 0; i < actionCatalog.length; i++) {
            if (actionCatalog[i].actionType === actionType)
                return actionCatalog[i].label
        }

        return actionType
    }

    function executableName(path) {
        if (!path)
            return "Launch Application"

        const normalized = String(path)
            .replace(/\\/g, "/")

        const parts = normalized.split("/")

        const filename = parts[parts.length - 1] || ""

        return filename.replace(/\.exe$/i, "")
            || "Launch Application"
    }

    function shortcutLabel(keys) {
        if (!keys || keys.length === 0)
            return "Keyboard shortcut"

        const labels = []

        for (let i = 0; i < keys.length; i++) {
            labels.push(keyLabel(keys[i]))
        }

        return labels.join(" + ")
    }

    // ========================================
    // ACTION CARD PRESENTATION
    // ========================================

    function displayName(slotData) {
        if (!slotData || !slotData.assigned)
            return "Unassigned"

        const parameters = slotData.parameters

        switch (slotData.actionType) {
        case "keyboard.press":
            return keyLabel(parameters.key)

        case "application.launch":
            return executableName(parameters.path)

        default:
            return actionLabel(slotData.actionType)
        }
    }

    function displayDescription(slotData) {
        if (!slotData || !slotData.assigned)
            return "No action assigned"

        const parameters = slotData.parameters

        switch (slotData.actionType) {
        case "debug.log":
            return String(parameters.message || "")

        case "keyboard.press":
            return "Key press"

        case "keyboard.hotkey":
            return shortcutLabel(parameters.keys)

        case "application.launch":
            return "Launch application"

        case "browser.open":
            return String(parameters.url || "")

        default:
            return slotData.actionType
        }
    }

    function displayIcon(slotData) {
        if (!slotData || !slotData.assigned)
            return "\uE710"

        const parameters = slotData.parameters

        switch (slotData.actionType) {
        case "debug.log":
            return "\uE756"

        case "keyboard.press": {
            const key = String(parameters.key)
                .trim()
                .toLowerCase()

            switch (key) {
            case "volumedown":
                return "\uE993"

            case "volumeup":
                return "\uE995"

            case "volumemute":
                return "\uE74F"

            default:
                return "\uE765"
            }
        }

        case "keyboard.hotkey":
            return "\uE765"

        case "application.launch":
            return "\uE8A7"

        case "browser.open":
            return "\uE774"

        default:
            return "\uE713"
        }
    }

    function displayIconSource(slotData) {
        if (!slotData || !slotData.assigned)
            return ""

        if (slotData.actionType !== "application.launch")
            return ""

        return slotData.iconSource || ""
    }

    // ========================================
    // WORKSPACE LAYOUT
    // ========================================

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: workspace.studioTheme.spacingXl

        spacing: workspace.studioTheme.spacingMd

        // ========================================
        // WORKSPACE HEADER
        // ========================================

        RowLayout {
            Layout.fillWidth: true

            Label {
                Layout.fillWidth: true

                text: "Page "
                    + workspace.editingPage
                    + " of 15"

                color: workspace.studioTheme.textPrimary

                font.pixelSize: 26
                font.weight: Font.DemiBold

                elide: Text.ElideRight
            }

            Label {
                text: workspace.assignedCount
                    + " / 90 assigned"

                color: workspace.studioTheme.textSecondary

                font.pixelSize:
                    workspace.studioTheme.fontSmall
            }
        }

        // ========================================
        // REACTIVE ACTION GRID
        // ========================================

        Grid {
            id: actionGrid

            Layout.fillWidth: true
            Layout.fillHeight: true

            Layout.minimumHeight: 180

            columns: 3
            rows: 2

            spacing: workspace.studioTheme.spacingMd

            Repeater {
                model: 6

                delegate: ActionTile {
                    id: actionTile

                    required property int index

                    readonly property int slotId:
                        workspace.actionId(index + 1)

                    readonly property var slotData:
                        workspace.actionSlots[slotId - 1]

                    width: (
                        actionGrid.width
                        - actionGrid.spacing * 2
                    ) / 3

                    height: (
                        actionGrid.height
                        - actionGrid.spacing
                    ) / 2

                    studioTheme: workspace.studioTheme

                    slotLabel: "SW" + (index + 1)

                    identifier:
                        workspace.formatActionId(index + 1)

                    assigned:
                        slotData
                        ? slotData.assigned
                        : false

                    selected:
                        workspace.selectedSwitch
                        === index + 1

                    actionName:
                        workspace.displayName(slotData)

                    actionDescription:
                        workspace.displayDescription(slotData)

                    iconGlyph:
                        workspace.displayIcon(slotData)

                    iconSource:
                        workspace.displayIconSource(slotData)

                    onClicked: {
                        workspace.switchSelected(index + 1)
                    }
                }
            }
        }

        // ========================================
        // NAVIGATION BUTTONS
        // ========================================

        RowLayout {
            Layout.alignment: Qt.AlignHCenter

            spacing: workspace.studioTheme.spacingMd

            ActionTile {
                Layout.preferredWidth: 140
                Layout.preferredHeight: 82

                studioTheme: workspace.studioTheme

                navigation: true

                slotLabel: "NAV1"

                actionName: "Prev Page"

                iconGlyph: "\uE76B"

                onClicked: {
                    workspace.pageRequested(
                        workspace.previousPage()
                    )
                }
            }

            ActionTile {
                Layout.preferredWidth: 140
                Layout.preferredHeight: 82

                studioTheme: workspace.studioTheme

                navigation: true

                slotLabel: "NAV2"

                actionName: "Next Page"

                iconGlyph: "\uE76C"

                onClicked: {
                    workspace.pageRequested(
                        workspace.nextPage()
                    )
                }
            }
        }

        // ========================================
        // WORKSPACE STATUS
        // ========================================

        Label {
            Layout.alignment: Qt.AlignHCenter
            Layout.fillWidth: true

            text: "Physical buttons execute actions when the device is ready."

            color: workspace.studioTheme.textSecondary

            font.pixelSize:
                workspace.studioTheme.fontSmall

            horizontalAlignment: Text.AlignHCenter

            elide: Text.ElideRight
        }
    }
}