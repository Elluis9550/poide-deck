import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Dialog {
    id: dialog

    objectName: "profileNameDialog"

    required property QtObject studioTheme

    // ========================================
    // DIALOG STATE
    // ========================================

    property string operation: "new"
    property string sourceName: ""

    property alias profileName: nameField.text

    property bool completed: true

    readonly property string normalizedName:
        nameField.text.trim()

    readonly property bool canSubmit:
        normalizedName.length > 0
        && !completed

    readonly property bool duplicationMode:
        operation === "duplicate"

    signal nameSubmitted(
        string operation,
        string profileName
    )

    // ========================================
    // PUBLIC INTERFACE
    // ========================================

    function openFor(requestedOperation, currentProfileName) {
        if (requestedOperation !== "new"
            && requestedOperation !== "duplicate") {
            return false
        }

        if (visible) {
            return false
        }

        operation = requestedOperation

        sourceName = currentProfileName || ""

        completed = false

        if (duplicationMode) {
            nameField.text = sourceName.length > 0
                ? sourceName + " Copy"
                : "Profile Copy"
        } else {
            nameField.text = "New Profile"
        }

        open()

        return true
    }

    function submit() {
        if (!visible || !canSubmit) {
            return false
        }

        const submittedOperation = operation
        const submittedName = normalizedName

        completed = true

        accept()

        nameSubmitted(
            submittedOperation,
            submittedName
        )

        return true
    }

    // ========================================
    // DIALOG CONFIGURATION
    // ========================================

    parent: Overlay.overlay

    anchors.centerIn: parent

    width: parent
        ? Math.min(440, parent.width - 32)
        : 440

    modal: true

    focus: true

    padding: studioTheme.spacingLg

    closePolicy: Popup.CloseOnEscape

    title: duplicationMode
        ? "Duplicate Profile"
        : "Create New Profile"

    font.family: studioTheme.fontFamily
    font.pixelSize: studioTheme.fontNormal

    onOpened: {
        nameField.forceActiveFocus()
        nameField.selectAll()
    }

    onRejected: {
        completed = true
    }

    onClosed: {
        completed = true
    }

    // ========================================
    // BACKGROUND
    // ========================================

    background: Rectangle {
        radius: dialog.studioTheme.radiusMedium

        color: dialog.studioTheme.surface

        border.width: 1

        border.color:
            dialog.studioTheme.borderStrong
    }

    // ========================================
    // HEADER
    // ========================================

    header: Rectangle {
        implicitHeight: 52

        color: dialog.studioTheme.surface

        Label {
            anchors.left: parent.left
            anchors.leftMargin:
                dialog.studioTheme.spacingLg

            anchors.verticalCenter:
                parent.verticalCenter

            text: dialog.title

            textFormat: Text.PlainText

            color:
                dialog.studioTheme.textPrimary

            font.family:
                dialog.studioTheme.fontFamily

            font.pixelSize: 18

            font.weight: Font.DemiBold
        }

        Rectangle {
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.bottom: parent.bottom

            height: 1

            color: dialog.studioTheme.border
        }
    }

    // ========================================
    // CONTENT
    // ========================================

    contentItem: ColumnLayout {
        spacing: dialog.studioTheme.spacingMd

        Label {
            Layout.fillWidth: true

            text: dialog.duplicationMode
                ? "Create an independent copy of the current profile."
                : "Create an empty configuration for your POIDE Deck."

            textFormat: Text.PlainText

            wrapMode: Text.WordWrap

            color:
                dialog.studioTheme.textSecondary

            font.pixelSize:
                dialog.studioTheme.fontNormal
        }

        Label {
            Layout.fillWidth: true

            visible: dialog.duplicationMode

            text: "Source profile: "
                + dialog.sourceName

            textFormat: Text.PlainText

            wrapMode: Text.WrapAnywhere

            color:
                dialog.studioTheme.textPrimary

            font.pixelSize:
                dialog.studioTheme.fontSmall
        }

        Label {
            text: "Profile name"

            color:
                dialog.studioTheme.textPrimary

            font.weight: Font.DemiBold
        }

        TextField {
            id: nameField

            objectName: "profileNameField"

            Layout.fillWidth: true

            Layout.preferredHeight: 38

            placeholderText: "Enter profile name"

            selectByMouse: true

            color:
                dialog.studioTheme.textPrimary

            placeholderTextColor:
                dialog.studioTheme.textDisabled

            background: Rectangle {
                radius:
                    dialog.studioTheme.radiusSmall

                color:
                    dialog.studioTheme.background

                border.width:
                    nameField.activeFocus ? 2 : 1

                border.color:
                    dialog.normalizedName.length === 0
                        ? dialog.studioTheme.error
                        : nameField.activeFocus
                            ? dialog.studioTheme.accent
                            : dialog.studioTheme.border
            }

            onAccepted: {
                dialog.submit()
            }
        }

        Label {
            Layout.fillWidth: true

            text: dialog.normalizedName.length === 0
                ? "Profile name cannot be empty."
                : "Enter a name for the profile."

            textFormat: Text.PlainText

            wrapMode: Text.WordWrap

            color: dialog.normalizedName.length === 0
                ? dialog.studioTheme.error
                : dialog.studioTheme.textSecondary

            font.pixelSize:
                dialog.studioTheme.fontSmall
        }
    }

    // ========================================
    // FOOTER
    // ========================================

    footer: Rectangle {
        implicitHeight: 64

        color: dialog.studioTheme.surface

        Rectangle {
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.top: parent.top

            height: 1

            color: dialog.studioTheme.border
        }

        RowLayout {
            anchors.fill: parent

            anchors.margins:
                dialog.studioTheme.spacingMd

            spacing:
                dialog.studioTheme.spacingSm

            Item {
                Layout.fillWidth: true
            }

            Button {
                id: cancelButton

                objectName: "cancelProfileNameButton"

                Layout.preferredWidth: 100
                Layout.preferredHeight: 36

                text: "Cancel"

                background: Rectangle {
                    radius:
                        dialog.studioTheme.radiusSmall

                    color: cancelButton.down
                        ? dialog.studioTheme.selected
                        : cancelButton.hovered
                            ? dialog.studioTheme.hover
                            : dialog.studioTheme.toolbar

                    border.width: 1

                    border.color:
                        cancelButton.activeFocus
                            ? dialog.studioTheme.accent
                            : dialog.studioTheme.border
                }

                onClicked: {
                    dialog.reject()
                }
            }

            Button {
                id: confirmButton

                objectName: "confirmProfileNameButton"

                Layout.preferredWidth: 150
                Layout.preferredHeight: 36

                text: dialog.duplicationMode
                    ? "Duplicate Profile"
                    : "Create Profile"

                enabled: dialog.canSubmit

                background: Rectangle {
                    radius:
                        dialog.studioTheme.radiusSmall

                    color: !confirmButton.enabled
                        ? dialog.studioTheme.toolbar
                        : confirmButton.down
                            ? dialog.studioTheme.primary
                            : dialog.studioTheme.accent

                    border.width: 1

                    border.color:
                        confirmButton.activeFocus
                            ? dialog.studioTheme.textPrimary
                            : dialog.studioTheme.border
                }

                contentItem: Label {
                    text: confirmButton.text

                    textFormat: Text.PlainText

                    color: confirmButton.enabled
                        ? "#FFFFFF"
                        : dialog.studioTheme.textDisabled

                    font.family: confirmButton.font.family

                    font.pixelSize: confirmButton.font.pixelSize

                    font.weight: Font.DemiBold

                    horizontalAlignment:
                        Text.AlignHCenter

                    verticalAlignment:
                        Text.AlignVCenter
                }

                onClicked: {
                    dialog.submit()
                }
            }
        }
    }
}