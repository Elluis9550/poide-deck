import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Dialog {
    id: dialog

    objectName: "overwriteConfirmationDialog"

    required property QtObject studioTheme

    property string operation: ""
    property string destination: ""
    property bool replacementApproved: false
    property bool decisionSubmitted: false

    readonly property bool operationPending:
        operation !== ""

    readonly property bool canDecide:
        visible
        && operationPending
        && !decisionSubmitted

    signal decisionMade(
        string operation,
        string destination,
        bool confirmed
    )

    parent: Overlay.overlay

    anchors.centerIn: parent

    width: Math.min(
        520,
        parent ? parent.width - 32 : 520
    )

    modal: true

    focus: true

    padding: studioTheme.spacingLg

    title: "Replace Existing File?"

    closePolicy: Popup.CloseOnEscape

    standardButtons: Dialog.NoButton

    function openFor(requestedOperation, fileUrl) {
        if (
            visible
            || operationPending
            || (
                requestedOperation !== "saveAs"
            )
            || !fileUrl
            || fileUrl.toString() === ""
        ) {
            return false
        }

        operation = requestedOperation
        destination = fileUrl.toString()

        replacementApproved = false
        decisionSubmitted = false

        open()

        return true
    }

    function choose(decision) {
        if (
            !canDecide
            || (
                decision !== "replace"
                && decision !== "cancel"
            )
        ) {
            return false
        }

        replacementApproved =
            decision === "replace"

        decisionSubmitted = true

        close()

        return true
    }

    onOpened: {
        cancelButton.forceActiveFocus()
    }

    onClosed: {
        if (!operationPending) {
            return
        }

        const completedOperation = operation
        const completedDestination = destination

        const confirmed =
            decisionSubmitted
            && replacementApproved

        operation = ""
        destination = ""

        replacementApproved = false
        decisionSubmitted = false

        decisionMade(
            completedOperation,
            completedDestination,
            confirmed
        )
    }

    background: Rectangle {
        radius: dialog.studioTheme.radiusMedium

        color: dialog.studioTheme.surface

        border.width: 1

        border.color:
            dialog.studioTheme.borderStrong
    }

    contentItem: ColumnLayout {
        spacing: dialog.studioTheme.spacingMd

        RowLayout {
            Layout.fillWidth: true

            spacing: dialog.studioTheme.spacingMd

            Label {
                Layout.alignment: Qt.AlignTop

                text: "\uE7BA"

                font.family: "Segoe MDL2 Assets"
                font.pixelSize: 28

                color: dialog.studioTheme.warning
            }

            Label {
                Layout.fillWidth: true

                text: "A profile file already exists "
                    + "at the selected destination."

                textFormat: Text.PlainText

                wrapMode: Text.WordWrap

                color: dialog.studioTheme.textPrimary

                font.family:
                    dialog.studioTheme.fontFamily

                font.pixelSize:
                    dialog.studioTheme.fontNormal

                font.weight: Font.DemiBold
            }
        }

        Rectangle {
            Layout.fillWidth: true

            Layout.preferredHeight:
                destinationLabel.implicitHeight + 20

            radius:
                dialog.studioTheme.radiusSmall

            color: dialog.studioTheme.toolbar

            border.width: 1

            border.color:
                dialog.studioTheme.border

            Label {
                id: destinationLabel

                anchors.fill: parent
                anchors.margins: 10

                text: {
                    try {
                        return decodeURIComponent(
                            dialog.destination
                        )
                    } catch (error) {
                        return dialog.destination
                    }
                }

                textFormat: Text.PlainText

                wrapMode: Text.WrapAnywhere

                color:
                    dialog.studioTheme.textSecondary

                font.family:
                    dialog.studioTheme.monospaceFamily

                font.pixelSize:
                    dialog.studioTheme.fontSmall

                verticalAlignment:
                    Text.AlignVCenter
            }
        }

        Label {
            Layout.fillWidth: true

            text: "Replacing this file will overwrite "
                + "its previous contents. "
                + "This action cannot be undone."

            textFormat: Text.PlainText

            wrapMode: Text.WordWrap

            color: dialog.studioTheme.textSecondary

            font.family: dialog.studioTheme.fontFamily

            font.pixelSize:
                dialog.studioTheme.fontNormal
        }

        Rectangle {
            Layout.fillWidth: true

            Layout.preferredHeight: 1

            color: dialog.studioTheme.border
        }

        RowLayout {
            Layout.fillWidth: true

            spacing: dialog.studioTheme.spacingSm

            Item {
                Layout.fillWidth: true
            }

            Button {
                id: cancelButton

                objectName: "cancelOverwriteButton"

                text: "Cancel"

                enabled: dialog.canDecide

                Layout.preferredWidth: 105
                Layout.preferredHeight: 36

                onClicked: dialog.choose("cancel")
            }

            Button {
                id: replaceButton

                objectName: "confirmOverwriteButton"

                text: "Replace File"

                enabled: dialog.canDecide

                Layout.preferredWidth: 135
                Layout.preferredHeight: 36

                background: Rectangle {
                    radius:
                        dialog.studioTheme.radiusSmall

                    color: replaceButton.enabled
                        ? dialog.studioTheme.error
                        : dialog.studioTheme.toolbar

                    border.width:
                        replaceButton.activeFocus ? 2 : 1

                    border.color:
                        replaceButton.activeFocus
                        ? dialog.studioTheme.textPrimary
                        : dialog.studioTheme.border
                }

                contentItem: Label {
                    text: replaceButton.text

                    color: replaceButton.enabled
                        ? "#FFFFFF"
                        : dialog.studioTheme.textDisabled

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

                onClicked: dialog.choose("replace")
            }
        }
    }
}
