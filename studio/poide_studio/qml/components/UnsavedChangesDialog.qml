
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Dialog {
    id: dialog

    objectName: "unsavedChangesDialog"

    required property QtObject studioTheme

    // ========================================
    // OPERATION STATE
    // ========================================

    property string operation: ""
    property string profileName: ""

    property string selectedDecision: ""

    readonly property bool operationPending:
        operation !== ""

    readonly property bool canDecide:
        operationPending
        && visible
        && selectedDecision === ""

    readonly property string operationDescription: {
        switch (operation) {
        case "new":
            return "creating a new profile"

        case "open":
            return "opening another profile"

        case "close":
            return "closing POIDE Deck Studio"

        default:
            return "continuing"
        }
    }

    signal decisionMade(
        string operation,
        string decision
    )

    // ========================================
    // DIALOG CONFIGURATION
    // ========================================

    parent: Overlay.overlay

    anchors.centerIn: parent

    width: 480

    modal: true
    focus: true

    title: "Unsaved Changes"

    padding: studioTheme.spacingLg

    closePolicy: Popup.CloseOnEscape

    // ========================================
    // VALIDATION
    // ========================================

    function isSupportedOperation(value) {
        return value === "new"
            || value === "open"
            || value === "close"
    }

    function isSupportedDecision(value) {
        return value === "save"
            || value === "discard"
            || value === "cancel"
    }

    // ========================================
    // PUBLIC OPEN INTERFACE
    // ========================================

    function openFor(
        requestedOperation,
        currentProfileName
    ) {
        if (!isSupportedOperation(requestedOperation)) {
            return false
        }

        if (visible || operationPending) {
            return false
        }

        if (
            typeof currentProfileName !== "string"
            || currentProfileName.trim() === ""
        ) {
            return false
        }

        operation = requestedOperation

        profileName = currentProfileName.trim()

        selectedDecision = ""

        open()

        return true
    }

    // ========================================
    // DECISION MANAGEMENT
    // ========================================

    function choose(decision) {
        if (!canDecide) {
            return false
        }

        if (!isSupportedDecision(decision)) {
            return false
        }

        selectedDecision = decision

        close()

        return true
    }

    onOpened: {
        // Use the non-destructive option by default.

        cancelButton.forceActiveFocus()
    }

    onClosed: {
        if (operationPending) {
            const completedOperation = operation

            const completedDecision =
                isSupportedDecision(selectedDecision)
                    ? selectedDecision
                    : "cancel"

            // Clear internal state before notifying
            // the operation coordinator.

            operation = ""
            profileName = ""
            selectedDecision = ""

            decisionMade(
                completedOperation,
                completedDecision
            )
        }
    }

    // ========================================
    // DIALOG BACKGROUND
    // ========================================

    background: Rectangle {
        radius: dialog.studioTheme.radiusMedium

        color: dialog.studioTheme.surface

        border.width: 1

        border.color: dialog.studioTheme.borderStrong
    }

    // ========================================
    // DIALOG CONTENT
    // ========================================

    contentItem: ColumnLayout {
        spacing: dialog.studioTheme.spacingLg

        RowLayout {
            Layout.fillWidth: true

            spacing: dialog.studioTheme.spacingMd

            // ----------------------------------------
            // WARNING ICON
            // ----------------------------------------

            Label {
                Layout.alignment: Qt.AlignTop

                text: "\uE7BA"

                font.family: "Segoe MDL2 Assets"
                font.pixelSize: 32

                color: dialog.studioTheme.warning
            }

            // ----------------------------------------
            // WARNING MESSAGE
            // ----------------------------------------

            ColumnLayout {
                Layout.fillWidth: true

                spacing: dialog.studioTheme.spacingSm

                Label {
                    Layout.fillWidth: true

                    text: "Save your changes?"

                    textFormat: Text.PlainText

                    color: dialog.studioTheme.textPrimary

                    font.family:
                        dialog.studioTheme.fontFamily

                    font.pixelSize:
                        dialog.studioTheme.fontLarge

                    font.weight: Font.DemiBold

                    wrapMode: Text.WordWrap
                }

                Label {
                    Layout.fillWidth: true

                    text:
                        "The profile \""
                        + dialog.profileName
                        + "\" contains unsaved changes."

                    textFormat: Text.PlainText

                    color: dialog.studioTheme.textPrimary

                    font.family:
                        dialog.studioTheme.fontFamily

                    font.pixelSize:
                        dialog.studioTheme.fontNormal

                    wrapMode: Text.WrapAnywhere
                }

                Label {
                    objectName:
                        "unsavedChangesOperationLabel"

                    Layout.fillWidth: true

                    text:
                        "Save your changes before "
                        + dialog.operationDescription
                        + "?"

                    textFormat: Text.PlainText

                    color:
                        dialog.studioTheme.textSecondary

                    font.family:
                        dialog.studioTheme.fontFamily

                    font.pixelSize:
                        dialog.studioTheme.fontNormal

                    wrapMode: Text.WordWrap
                }
            }
        }

        // ========================================
        // DESTRUCTIVE OPERATION EXPLANATION
        // ========================================

        Rectangle {
            Layout.fillWidth: true

            implicitHeight:
                warningLabel.implicitHeight
                + dialog.studioTheme.spacingMd * 2

            radius: dialog.studioTheme.radiusSmall

            color: dialog.studioTheme.background

            border.width: 1

            border.color: dialog.studioTheme.border

            Label {
                id: warningLabel

                anchors.fill: parent

                anchors.margins:
                    dialog.studioTheme.spacingMd

                text:
                    "If the operation completes after "
                    + "discarding, unsaved changes to "
                    + "the current profile will be lost."

                textFormat: Text.PlainText

                color:
                    dialog.studioTheme.textSecondary

                font.family:
                    dialog.studioTheme.fontFamily

                font.pixelSize:
                    dialog.studioTheme.fontSmall

                wrapMode: Text.WordWrap
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 1

            color: dialog.studioTheme.border
        }

        // ========================================
        // DECISION BUTTONS
        // ========================================

        RowLayout {
            Layout.fillWidth: true

            spacing: dialog.studioTheme.spacingSm

            Item {
                Layout.fillWidth: true
            }

            // ----------------------------------------
            // CANCEL
            // ----------------------------------------

            Button {
                id: cancelButton

                objectName:
                    "cancelUnsavedChangesButton"

                Layout.preferredWidth: 90
                Layout.preferredHeight: 38

                text: "Cancel"

                enabled: dialog.canDecide

                hoverEnabled: true

                background: Rectangle {
                    radius:
                        dialog.studioTheme.radiusSmall

                    color: cancelButton.down
                        ? dialog.studioTheme.selected
                        : cancelButton.hovered
                            ? dialog.studioTheme.hover
                            : dialog.studioTheme.toolbar

                    border.width:
                        cancelButton.activeFocus ? 2 : 1

                    border.color: cancelButton.activeFocus
                        ? dialog.studioTheme.accent
                        : dialog.studioTheme.border
                }

                contentItem: Label {
                    text: cancelButton.text

                    textFormat: Text.PlainText

                    color:
                        dialog.studioTheme.textPrimary

                    font.family:
                        dialog.studioTheme.fontFamily

                    font.pixelSize:
                        dialog.studioTheme.fontNormal

                    horizontalAlignment:
                        Text.AlignHCenter

                    verticalAlignment:
                        Text.AlignVCenter
                }

                onClicked: {
                    dialog.choose("cancel")
                }
            }

            // ----------------------------------------
            // DISCARD
            // ----------------------------------------

            Button {
                id: discardButton

                objectName:
                    "discardUnsavedChangesButton"

                Layout.preferredWidth: 90
                Layout.preferredHeight: 38

                text: "Discard"

                enabled: dialog.canDecide

                hoverEnabled: true

                background: Rectangle {
                    radius:
                        dialog.studioTheme.radiusSmall

                    color: discardButton.down
                        ? dialog.studioTheme.selected
                        : discardButton.hovered
                            ? dialog.studioTheme.hover
                            : dialog.studioTheme.surface

                    border.width:
                        discardButton.activeFocus ? 2 : 1

                    border.color:
                        dialog.studioTheme.error
                }

                contentItem: Label {
                    text: discardButton.text

                    textFormat: Text.PlainText

                    color: dialog.studioTheme.error

                    font.family:
                        dialog.studioTheme.fontFamily

                    font.pixelSize:
                        dialog.studioTheme.fontNormal

                    font.weight: Font.DemiBold

                    horizontalAlignment:
                        Text.AlignHCenter

                    verticalAlignment:
                        Text.AlignVCenter
                }

                onClicked: {
                    dialog.choose("discard")
                }
            }

            // ----------------------------------------
            // SAVE
            // ----------------------------------------

            Button {
                id: saveButton

                objectName:
                    "saveUnsavedChangesButton"

                Layout.preferredWidth: 90
                Layout.preferredHeight: 38

                text: "Save"

                enabled: dialog.canDecide

                hoverEnabled: true

                background: Rectangle {
                    radius:
                        dialog.studioTheme.radiusSmall

                    color: saveButton.down
                        ? dialog.studioTheme.primary
                        : saveButton.hovered
                            ? dialog.studioTheme.primary
                            : dialog.studioTheme.accent

                    border.width:
                        saveButton.activeFocus ? 2 : 1

                    border.color: saveButton.activeFocus
                        ? dialog.studioTheme.textPrimary
                        : dialog.studioTheme.border
                }

                contentItem: Label {
                    text: saveButton.text

                    textFormat: Text.PlainText

                    color: "#FFFFFF"

                    font.family:
                        dialog.studioTheme.fontFamily

                    font.pixelSize:
                        dialog.studioTheme.fontNormal

                    font.weight: Font.DemiBold

                    horizontalAlignment:
                        Text.AlignHCenter

                    verticalAlignment:
                        Text.AlignVCenter
                }

                onClicked: {
                    dialog.choose("save")
                }
            }
        }
    }
}
