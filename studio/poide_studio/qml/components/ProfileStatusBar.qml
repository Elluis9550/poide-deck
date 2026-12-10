import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: bar

    objectName: "profileStatusBar"

    required property QtObject studioTheme

    // ========================================
    // ACTIVE PROFILE STATE
    // ========================================

    property string profilePath: ""

    property bool hasProfileFile: false

    property bool profileDirty: false

    readonly property string statusText:
        profileDirty
            ? "Unsaved changes"
            : hasProfileFile
                ? "Saved to file"
                : "In memory"

    readonly property color statusColor:
        profileDirty
            ? studioTheme.warning
            : hasProfileFile
                ? studioTheme.success
                : studioTheme.textSecondary

    // ========================================
    // OPERATION FEEDBACK STATE
    // ========================================

    property string feedbackText: ""

    property string feedbackKind: "none"

    property int feedbackDuration: 6000

    readonly property color feedbackColor:
        feedbackKind === "success"
            ? studioTheme.success
            : feedbackKind === "error"
                ? studioTheme.error
                : studioTheme.textSecondary

    // ========================================
    // FEEDBACK INTERFACE
    // ========================================

    function showFeedback(kind, message) {
        if (
            kind !== "success"
            && kind !== "error"
            && kind !== "info"
        ) {
            return false
        }

        if (!message || message.trim().length === 0) {
            return false
        }

        feedbackText = message

        feedbackKind = kind

        feedbackTimer.stop()

        // Errors remain visible until the next
        // result or explicit dismissal.

        if (kind !== "error") {
            feedbackTimer.restart()
        }

        return true
    }

    function clearFeedback() {
        feedbackTimer.stop()

        feedbackText = ""

        feedbackKind = "none"
    }

    Timer {
        id: feedbackTimer

        interval: Math.max(
            1,
            bar.feedbackDuration
        )

        repeat: false

        onTriggered: {
            bar.clearFeedback()
        }
    }

    // ========================================
    // STATUS BAR APPEARANCE
    // ========================================

    implicitHeight: 32

    height: implicitHeight

    color: studioTheme.toolbar

    Rectangle {
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.top: parent.top

        height: 1

        color: bar.studioTheme.border
    }

    RowLayout {
        anchors.fill: parent

        anchors.leftMargin:
            bar.studioTheme.spacingMd

        anchors.rightMargin:
            bar.studioTheme.spacingMd

        spacing: bar.studioTheme.spacingSm

        // ----------------------------------------
        // PROFILE STATUS INDICATOR
        // ----------------------------------------

        Rectangle {
            Layout.preferredWidth: 8

            Layout.preferredHeight: 8

            radius: 4

            color: bar.statusColor
        }

        Label {
            objectName: "profileStatusLabel"

            text: bar.statusText

            textFormat: Text.PlainText

            color: bar.statusColor

            font.family:
                bar.studioTheme.fontFamily

            font.pixelSize:
                bar.studioTheme.fontSmall

            font.weight: Font.DemiBold
        }

        // ----------------------------------------
        // SEPARATOR
        // ----------------------------------------

        Rectangle {
            Layout.preferredWidth: 1

            Layout.preferredHeight: 18

            color: bar.studioTheme.border
        }

        // ----------------------------------------
        // PROFILE FILE PATH
        // ----------------------------------------

        Label {
            id: profilePathLabel

            objectName: "profileStatusPath"

            Layout.fillWidth: true

            Layout.minimumWidth: 0

            text: bar.hasProfileFile
                ? bar.profilePath
                : "No file associated"

            textFormat: Text.PlainText

            color:
                bar.studioTheme.textSecondary

            elide: Text.ElideMiddle

            font.family:
                bar.studioTheme.fontFamily

            font.pixelSize:
                bar.studioTheme.fontSmall

            ToolTip.visible:
                pathHover.containsMouse
                && bar.hasProfileFile

            ToolTip.delay: 700

            ToolTip.text: bar.profilePath

            MouseArea {
                id: pathHover

                anchors.fill: parent

                hoverEnabled: true

                acceptedButtons: Qt.NoButton
            }
        }

        // ----------------------------------------
        // OPERATION FEEDBACK
        // ----------------------------------------

        Rectangle {
            visible: bar.feedbackText !== ""

            Layout.preferredWidth: 1

            Layout.preferredHeight: 18

            color: bar.studioTheme.border
        }

        Label {
            id: feedbackLabel

            objectName: "profileFeedbackLabel"

            visible: bar.feedbackText !== ""

            Layout.minimumWidth: 0

            Layout.maximumWidth:
                Math.floor(bar.width * 0.48)

            text: bar.feedbackText

            textFormat: Text.PlainText

            color: bar.feedbackColor

            elide: Text.ElideRight

            font.family:
                bar.studioTheme.fontFamily

            font.pixelSize:
                bar.studioTheme.fontSmall

            ToolTip.visible:
                feedbackHover.containsMouse

            ToolTip.delay: 700

            ToolTip.text: bar.feedbackText

            MouseArea {
                id: feedbackHover

                anchors.fill: parent

                hoverEnabled: true

                acceptedButtons: Qt.NoButton
            }
        }

        // ----------------------------------------
        // DISMISS FEEDBACK
        // ----------------------------------------

        ToolButton {
            id: dismissButton

            objectName: "dismissProfileFeedbackButton"

            visible: bar.feedbackText !== ""

            Layout.preferredWidth: 24

            Layout.preferredHeight: 24

            hoverEnabled: true

            Accessible.name:
                "Dismiss profile notification"

            background: Rectangle {
                radius:
                    bar.studioTheme.radiusSmall

                color: dismissButton.hovered
                    ? bar.studioTheme.hover
                    : "transparent"
            }

            contentItem: Label {
                text: "\uE711"

                font.family:
                    "Segoe MDL2 Assets"

                font.pixelSize: 10

                color:
                    bar.studioTheme.textSecondary

                horizontalAlignment:
                    Text.AlignHCenter

                verticalAlignment:
                    Text.AlignVCenter
            }

            onClicked: {
                bar.clearFeedback()
            }
        }
    }
}