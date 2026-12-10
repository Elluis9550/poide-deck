
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../components"

Rectangle {
    id: inspector

    required property QtObject studioTheme

    property int editingPage: 1
    property int selectedSwitch: 0

    readonly property int actionId:
        selectedSwitch > 0
        ? (editingPage - 1) * 6 + selectedSwitch
        : 0

    // ========================================
    // CORE MODEL AND CATALOGS
    // ========================================

    readonly property var actionCatalog:
        studioController.actionCatalog

    readonly property var keyCatalog:
        studioController.keyCatalog

    readonly property var currentSlot:
        actionId >= 1 && actionId <= 90
        ? studioController.actionSlots[actionId - 1]
        : null

    readonly property bool hasAssignment:
        currentSlot !== null
        && currentSlot !== undefined
        && currentSlot.assigned

    // ========================================
    // TEMPORARY EDITOR STATE
    // ========================================

    property string draftActionType: ""

    property string draftKey: "enter"
    property var draftKeys: ["ctrl", "c"]

    property string draftExecutable: ""
    property var draftArguments: []

    property string draftUrl: ""
    property string draftMessage: ""

    property string feedbackMessage: ""
    property bool feedbackOk: true

    readonly property string draftValidationMessage:
        validateDraft()

    readonly property bool canApplyDraft:
        actionId >= 1
        && actionId <= 90
        && draftActionType !== ""
        && draftValidationMessage === ""

    readonly property string visibleFeedbackMessage:
        feedbackMessage || draftValidationMessage

    readonly property bool visibleFeedbackOk:
        feedbackMessage !== ""
        ? feedbackOk
        : draftValidationMessage === ""

    readonly property var previewKeys:
        draftActionType === "keyboard.press"
        ? [draftKey]
        : draftKeys

    color: studioTheme.background

    // ========================================
    // CATALOG HELPERS
    // ========================================

    function keyLabel(value) {
        for (let i = 0; i < keyCatalog.length; i++) {
            if (keyCatalog[i].value === value)
                return keyCatalog[i].label
        }

        return value
    }

    // ========================================
    // EDITOR STATE MANAGEMENT
    // ========================================

    function resetDraft() {
        draftActionType = ""

        draftKey = "enter"
        draftKeys = ["ctrl", "c"]

        draftExecutable = ""
        draftArguments = []

        draftUrl = ""
        draftMessage = ""

        clearFeedback()

        if (actionId < 1 || actionId > 90)
            return

        const slot =
            studioController.actionSlots[actionId - 1]

        if (!slot || !slot.assigned)
            return

        draftActionType = slot.actionType

        const parameters = slot.parameters

        switch (draftActionType) {
        case "debug.log":
            draftMessage = parameters.message || ""
            break

        case "keyboard.press":
            draftKey = parameters.key || "enter"
            break

        case "keyboard.hotkey":
            draftKeys = Array.from(parameters.keys)
            break

        case "application.launch":
            draftExecutable = parameters.path || ""

            draftArguments = parameters.args
                ? Array.from(parameters.args)
                : []

            break

        case "browser.open":
            draftUrl = parameters.url || ""
            break
        }
    }

    function clearFeedback() {
        feedbackMessage = ""
        feedbackOk = true
    }

    // ========================================
    // KEYBOARD SHORTCUT EDITOR
    // ========================================

    function replaceKey(index, value) {
        const keys = draftKeys.slice()

        keys[index] = value
        draftKeys = keys

        clearFeedback()
    }

    function addKey() {
        for (let i = 0; i < keyCatalog.length; i++) {
            const candidate = keyCatalog[i].value

            if (draftKeys.indexOf(candidate) === -1) {
                draftKeys = draftKeys.concat([candidate])

                clearFeedback()
                return
            }
        }
    }

    function removeKey(index) {
        if (draftKeys.length <= 2)
            return

        const keys = draftKeys.slice()

        keys.splice(index, 1)
        draftKeys = keys

        clearFeedback()
    }

    // ========================================
    // APPLICATION ARGUMENT EDITOR
    // ========================================

    function addArgument() {
        draftArguments = draftArguments.concat([""])

        clearFeedback()
    }

    function replaceArgument(index, value) {
        const argumentsCopy = draftArguments.slice()

        argumentsCopy[index] = value
        draftArguments = argumentsCopy

        clearFeedback()
    }

    function removeArgument(index) {
        const argumentsCopy = draftArguments.slice()

        argumentsCopy.splice(index, 1)
        draftArguments = argumentsCopy

        clearFeedback()
    }

    // ========================================
    // BUILD CORE PARAMETERS
    // ========================================

    function validateDraft() {
        if (actionId < 1 || actionId > 90)
            return ""

        switch (draftActionType) {
        case "keyboard.hotkey": {
            if (draftKeys.length < 2)
                return "Select at least two shortcut keys."

            const seen = []

            for (let i = 0; i < draftKeys.length; i++) {
                const key = String(draftKeys[i])
                    .trim()
                    .toLowerCase()

                if (seen.indexOf(key) !== -1)
                    return "Shortcut keys must be different."

                seen.push(key)
            }

            break
        }

        case "application.launch":
            if (draftExecutable.trim() === "")
                return "Select an executable or enter its path."
            break

        case "browser.open":
            if (draftUrl.trim() === "")
                return "Enter a website URL."
            break
        }

        // Core remains responsible for complete validation.
        return ""
    }

    function buildParameters() {
        switch (draftActionType) {
        case "debug.log":
            return {
                "message": draftMessage
            }

        case "keyboard.press":
            return {
                "key": draftKey
            }

        case "keyboard.hotkey":
            return {
                "keys": draftKeys.slice()
            }

        case "application.launch":
            return {
                "path": draftExecutable,
                "args": draftArguments.slice()
            }

        case "browser.open":
            return {
                "url": draftUrl
            }

        default:
            return {}
        }
    }

    // ========================================
    // APPLY ASSIGNMENT
    // ========================================

    function applyAction() {
        if (actionId < 1 || actionId > 90)
            return

        if (draftActionType === "")
            return

        if (draftValidationMessage !== "") {
            feedbackOk = false
            feedbackMessage = draftValidationMessage
            return
        }

        const result = studioController.assignAction(
            actionId,
            draftActionType,
            buildParameters()
        )

        if (result.ok)
            resetDraft()

        feedbackOk = result.ok
        feedbackMessage = result.message
    }

    // ========================================
    // CLEAR ASSIGNMENT
    // ========================================

    function clearAssignedAction() {
        if (actionId < 1 || actionId > 90)
            return

        if (!hasAssignment)
            return

        const result =
            studioController.clearAction(actionId)

        if (result.ok)
            resetDraft()

        feedbackOk = result.ok
        feedbackMessage = result.message
    }

    onActionIdChanged: resetDraft()

    Component.onCompleted: resetDraft()

    // ========================================
    // INSPECTOR LAYOUT
    // ========================================

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: inspector.studioTheme.spacingLg

        spacing: inspector.studioTheme.spacingMd

        SectionHeading {
            Layout.fillWidth: true

            studioTheme: inspector.studioTheme

            text: inspector.selectedSwitch > 0
                ? "Action Inspector — SW"
                    + inspector.selectedSwitch
                : "Action Inspector"
        }

        Label {
            Layout.fillWidth: true

            text: inspector.selectedSwitch > 0
                ? "Page " + inspector.editingPage
                    + " · Action #"
                    + inspector.actionId.toString()
                        .padStart(2, "0")
                : "Select an action button."

            color: inspector.studioTheme.textSecondary

            font.pixelSize:
                inspector.studioTheme.fontSmall

            wrapMode: Text.WordWrap
        }

        Item {
            Layout.fillHeight: true

            visible: inspector.selectedSwitch === 0
        }

        ScrollView {
            id: editorScroll

            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.minimumHeight: 0

            visible: inspector.selectedSwitch > 0

            clip: true

            contentWidth: availableWidth

            ScrollBar.horizontal.policy:
                ScrollBar.AlwaysOff

            ScrollBar.vertical.policy:
                ScrollBar.AsNeeded

            ColumnLayout {
                width: editorScroll.availableWidth

                spacing: inspector.studioTheme.spacingMd

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 1

                    color: inspector.studioTheme.border
                }

                // ========================================
                // ACTION TYPE
                // ========================================

                Label {
                    text: "Action Type"

                    color: inspector.studioTheme.textPrimary

                    font.weight: Font.DemiBold
                }

                ComboBox {
                    Layout.fillWidth: true

                    model: inspector.actionCatalog

                    textRole: "label"
                    valueRole: "actionType"

                    currentValue:
                        inspector.draftActionType

                    onActivated: function(index) {
                        inspector.draftActionType =
                            valueAt(index)

                        inspector.clearFeedback()
                    }
                }

                SectionHeading {
                    Layout.fillWidth: true

                    studioTheme: inspector.studioTheme

                    text: "Configuration"

                    visible:
                        inspector.draftActionType !== ""
                }

                // ========================================
                // UNASSIGNED
                // ========================================

                Label {
                    Layout.fillWidth: true

                    visible:
                        inspector.draftActionType === ""

                    text: inspector.hasAssignment
                        ? "Use Clear Action to remove "
                            + "the current assignment."
                        : "No action assigned. Select "
                            + "an action type to begin."

                    color: inspector.studioTheme.textSecondary

                    font.pixelSize:
                        inspector.studioTheme.fontSmall

                    wrapMode: Text.WordWrap
                }

                // ========================================
                // DEBUG MESSAGE
                // ========================================

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 8

                    visible:
                        inspector.draftActionType === "debug.log"

                    Label {
                        text: "Message"

                        color: inspector.studioTheme.textPrimary
                    }

                    TextField {
                        Layout.fillWidth: true

                        text: inspector.draftMessage

                        placeholderText: "Enter a debug message"

                        onTextEdited: {
                            inspector.draftMessage = text
                            inspector.clearFeedback()
                        }
                    }
                }

                // ========================================
                // KEY PRESS
                // ========================================

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 8

                    visible:
                        inspector.draftActionType
                        === "keyboard.press"

                    Label {
                        text: "Key"

                        color: inspector.studioTheme.textPrimary
                    }

                    ComboBox {
                        Layout.fillWidth: true

                        model: inspector.keyCatalog

                        textRole: "label"
                        valueRole: "value"

                        currentValue: inspector.draftKey

                        onActivated: function(index) {
                            inspector.draftKey = valueAt(index)
                            inspector.clearFeedback()
                        }
                    }
                }

                // ========================================
                // KEYBOARD SHORTCUT
                // ========================================

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 8

                    visible:
                        inspector.draftActionType
                        === "keyboard.hotkey"

                    Label {
                        text: "Shortcut Keys"

                        color: inspector.studioTheme.textPrimary
                    }

                    Repeater {
                        model: inspector.draftKeys.length

                        delegate: RowLayout {
                            id: keyRow

                            required property int index

                            Layout.fillWidth: true

                            spacing: 6

                            Label {
                                text: "Key " + (keyRow.index + 1)

                                color:
                                    inspector.studioTheme.textSecondary
                            }

                            ComboBox {
                                Layout.fillWidth: true
                                Layout.minimumWidth: 0

                                model: inspector.keyCatalog

                                textRole: "label"
                                valueRole: "value"

                                currentValue:
                                    inspector.draftKeys[keyRow.index]

                                onActivated: function(index) {
                                    inspector.replaceKey(
                                        keyRow.index,
                                        valueAt(index)
                                    )
                                }
                            }

                            Button {
                                Layout.preferredWidth: 30

                                text: "−"

                                enabled:
                                    inspector.draftKeys.length > 2

                                onClicked: {
                                    inspector.removeKey(keyRow.index)
                                }
                            }
                        }
                    }

                    Button {
                        Layout.fillWidth: true

                        text: "+ Add key"

                        enabled:
                            inspector.draftKeys.length
                            < inspector.keyCatalog.length

                        onClicked: inspector.addKey()
                    }
                }

                // ========================================
                // KEYCAP PREVIEW
                // ========================================

                Rectangle {
                    Layout.fillWidth: true

                    Layout.preferredHeight: Math.max(
                        64,
                        keyPreviewFlow.implicitHeight + 24
                    )

                    radius: inspector.studioTheme.radiusMedium

                    color: inspector.studioTheme.selected

                    visible:
                        inspector.draftActionType
                            === "keyboard.press"
                        || inspector.draftActionType
                            === "keyboard.hotkey"

                    Flow {
                        id: keyPreviewFlow

                        anchors.left: parent.left
                        anchors.right: parent.right
                        anchors.top: parent.top

                        anchors.margins: 12

                        spacing: 6

                        Repeater {
                            model: inspector.previewKeys.length

                            delegate: Row {
                                id: keycapRow

                                required property int index

                                spacing: 6

                                Label {
                                    visible: keycapRow.index > 0

                                    anchors.verticalCenter:
                                        parent.verticalCenter

                                    text: "+"

                                    color:
                                        inspector.studioTheme.textSecondary
                                }

                                Rectangle {
                                    width: keycapLabel.implicitWidth + 20

                                    height: 36

                                    radius: 4

                                    color:
                                        inspector.studioTheme.primary

                                    Label {
                                        id: keycapLabel

                                        anchors.centerIn: parent

                                        text: inspector.keyLabel(
                                            inspector.previewKeys[
                                                keycapRow.index
                                            ]
                                        )

                                        textFormat: Text.PlainText

                                        color:
                                            inspector.studioTheme.textPrimary

                                        font.weight: Font.DemiBold
                                    }
                                }
                            }
                        }
                    }
                }

                Label {
                    Layout.fillWidth: true

                    visible:
                        inspector.draftActionType
                            === "keyboard.press"
                        || inspector.draftActionType
                            === "keyboard.hotkey"

                    text: "Keyboard actions operate "
                        + "on the focused window."

                    color: inspector.studioTheme.textSecondary

                    font.pixelSize:
                        inspector.studioTheme.fontSmall

                    wrapMode: Text.WordWrap
                }

                // ========================================
                // LAUNCH APPLICATION
                // ========================================

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 8

                    visible:
                        inspector.draftActionType
                        === "application.launch"

                    Label {
                        text: "Executable"

                        color: inspector.studioTheme.textPrimary
                    }

                    ExecutablePicker {
                        Layout.fillWidth: true

                        studioTheme: inspector.studioTheme

                        executablePath:
                            inspector.draftExecutable

                        actionId: inspector.actionId

                        active:
                            inspector.selectedSwitch > 0
                            && inspector.draftActionType
                                === "application.launch"

                        onPathEdited: function(path) {
                            inspector.draftExecutable = path
                            inspector.clearFeedback()
                        }

                        onSelectionFailed: function(message) {
                            inspector.feedbackOk = false
                            inspector.feedbackMessage = message
                        }
                    }

                    Label {
                        Layout.fillWidth: true

                        text: "Select an executable or enter "
                            + "its path manually."

                        color: inspector.studioTheme.textSecondary

                        font.pixelSize:
                            inspector.studioTheme.fontSmall

                        wrapMode: Text.WordWrap
                    }

                    Label {
                        text: "Arguments (optional)"

                        color: inspector.studioTheme.textPrimary
                    }

                    Repeater {
                        model: inspector.draftArguments.length

                        delegate: RowLayout {
                            id: argumentRow

                            required property int index

                            Layout.fillWidth: true

                            spacing: 6

                            TextField {
                                Layout.fillWidth: true
                                Layout.minimumWidth: 0

                                text:
                                    inspector.draftArguments[
                                        argumentRow.index
                                    ]

                                placeholderText:
                                    "Argument "
                                    + (argumentRow.index + 1)

                                onTextEdited: {
                                    inspector.replaceArgument(
                                        argumentRow.index,
                                        text
                                    )
                                }
                            }

                            Button {
                                Layout.preferredWidth: 30

                                text: "−"

                                onClicked: {
                                    inspector.removeArgument(
                                        argumentRow.index
                                    )
                                }
                            }
                        }
                    }

                    Button {
                        Layout.fillWidth: true

                        text: "+ Add argument"

                        onClicked: inspector.addArgument()
                    }

                    Label {
                        Layout.fillWidth: true

                        text: "Each field represents "
                            + "one separate argument."

                        color: inspector.studioTheme.textSecondary

                        font.pixelSize:
                            inspector.studioTheme.fontSmall

                        wrapMode: Text.WordWrap
                    }
                }

                // ========================================
                // OPEN WEBSITE
                // ========================================

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 8

                    visible:
                        inspector.draftActionType
                        === "browser.open"

                    Label {
                        text: "Website URL"

                        color: inspector.studioTheme.textPrimary
                    }

                    TextField {
                        Layout.fillWidth: true

                        text: inspector.draftUrl

                        placeholderText: "https://example.com"

                        onTextEdited: {
                            inspector.draftUrl = text
                            inspector.clearFeedback()
                        }
                    }

                    Label {
                        Layout.fillWidth: true

                        text: "Supported protocols: HTTP and HTTPS."

                        color: inspector.studioTheme.textSecondary

                        font.pixelSize:
                            inspector.studioTheme.fontSmall

                        wrapMode: Text.WordWrap
                    }
                }

                // ========================================
                // EDITOR ACTIONS
                // ========================================

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 1

                    color: inspector.studioTheme.border
                }

                // ========================================
                // VALIDATION AND OPERATION FEEDBACK
                // ========================================

                Rectangle {
                    Layout.fillWidth: true

                    Layout.preferredHeight:
                        feedbackContent.implicitHeight + 20

                    visible:
                        inspector.visibleFeedbackMessage !== ""

                    radius: inspector.studioTheme.radiusSmall

                    color: inspector.studioTheme.surface

                    border.width: 1

                    border.color: inspector.visibleFeedbackOk
                        ? inspector.studioTheme.success
                        : inspector.studioTheme.error

                    ColumnLayout {
                        id: feedbackContent

                        anchors.left: parent.left
                        anchors.right: parent.right
                        anchors.top: parent.top
                        anchors.margins: 10

                        spacing: 4

                        Label {
                            Layout.fillWidth: true

                            text: inspector.visibleFeedbackOk
                                ? "Success"
                                : "Review required"

                            textFormat: Text.PlainText

                            font.weight: Font.DemiBold

                            color: inspector.visibleFeedbackOk
                                ? inspector.studioTheme.success
                                : inspector.studioTheme.error
                        }

                        Label {
                            Layout.fillWidth: true

                            text: inspector.visibleFeedbackMessage

                            textFormat: Text.PlainText

                            color: inspector.studioTheme.textPrimary

                            font.pixelSize:
                                inspector.studioTheme.fontSmall

                            wrapMode: Text.WrapAnywhere
                        }

                        Label {
                            Layout.fillWidth: true

                            visible: !inspector.visibleFeedbackOk

                            text: inspector.hasAssignment
                                ? "Current assignment is unchanged."
                                : "No action has been assigned."

                            textFormat: Text.PlainText

                            color: inspector.studioTheme.textSecondary

                            font.pixelSize:
                                inspector.studioTheme.fontSmall

                            wrapMode: Text.WordWrap
                        }
                    }
                }

                Button {
                    id: applyButton

                    Layout.fillWidth: true
                    Layout.preferredHeight: 36

                    text: "Apply Action"

                    enabled: inspector.canApplyDraft

                    hoverEnabled: true

                    background: Rectangle {
                        radius: inspector.studioTheme.radiusSmall

                        color: !applyButton.enabled
                            ? inspector.studioTheme.selected
                            : applyButton.down
                                ? inspector.studioTheme.secondary
                                : applyButton.hovered
                                    ? inspector.studioTheme.primary
                                    : inspector.studioTheme.accent

                        border.width:
                            applyButton.activeFocus ? 2 : 0

                        border.color:
                            inspector.studioTheme.textPrimary
                    }

                    contentItem: Label {
                        text: applyButton.text

                        color: applyButton.enabled
                            ? "#FFFFFF"
                            : inspector.studioTheme.textDisabled

                        font.weight: Font.DemiBold

                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter
                    }

                    onClicked: inspector.applyAction()
                }

                Button {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 32

                    text: "Reset Draft"

                    onClicked: inspector.resetDraft()
                }

                Button {
                    id: clearButton

                    Layout.fillWidth: true
                    Layout.preferredHeight: 34

                    visible: inspector.hasAssignment

                    text: "Clear Action"

                    hoverEnabled: true

                    background: Rectangle {
                        radius: inspector.studioTheme.radiusSmall

                        color: clearButton.down
                            ? inspector.studioTheme.selected
                            : clearButton.hovered
                                ? inspector.studioTheme.hover
                                : "transparent"

                        border.width:
                            clearButton.activeFocus ? 2 : 1

                        border.color: inspector.studioTheme.error
                    }

                    contentItem: RowLayout {
                        spacing: 8

                        Item {
                            Layout.fillWidth: true
                        }

                        Label {
                            text: "\uE74D"

                            font.family: "Segoe MDL2 Assets"
                            font.pixelSize: 14

                            color: inspector.studioTheme.error

                            Layout.alignment: Qt.AlignVCenter
                        }

                        Label {
                            text: clearButton.text

                            color: inspector.studioTheme.error

                            font.weight: Font.DemiBold

                            Layout.alignment: Qt.AlignVCenter
                        }

                        Item {
                            Layout.fillWidth: true
                        }
                    }

                    onClicked: inspector.clearAssignedAction()
                }

                Label {
                    Layout.fillWidth: true

                    text: "Applied actions are stored in "
                        + "memory only. Unapplied edits "
                        + "are discarded when changing "
                        + "the selected button."

                    color: inspector.studioTheme.textSecondary

                    font.pixelSize:
                        inspector.studioTheme.fontSmall

                    wrapMode: Text.WordWrap
                }
            }
        }
    }
}
