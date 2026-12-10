
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Dialogs

RowLayout {
    id: picker

    required property QtObject studioTheme

    property string executablePath: ""
    property int actionId: 0
    property bool active: true

    signal pathEdited(string path)
    signal selectionFailed(string message)

    spacing: 6

    // ========================================
    // EXECUTABLE PATH
    // ========================================

    TextField {
        id: pathField

        Layout.fillWidth: true
        Layout.minimumWidth: 0
        Layout.preferredHeight: 34

        text: picker.executablePath

        placeholderText: "Application.exe"

        selectByMouse: true

        enabled: picker.active

        onTextEdited: {
            picker.pathEdited(text)
        }
    }

    // ========================================
    // BROWSE BUTTON
    // ========================================

    Button {
        id: browseButton

        Layout.preferredWidth: 36
        Layout.preferredHeight: 34

        text: "Browse"

        enabled: picker.active

        hoverEnabled: true

        Accessible.name: "Browse for executable"

        background: Rectangle {
            radius: picker.studioTheme.radiusSmall

            color: browseButton.down
                ? picker.studioTheme.selected
                : browseButton.hovered
                    ? picker.studioTheme.hover
                    : picker.studioTheme.toolbar

            border.width: browseButton.activeFocus ? 2 : 1

            border.color: browseButton.activeFocus
                ? picker.studioTheme.accent
                : picker.studioTheme.border
        }

        contentItem: Label {
            text: "\uE838"

            font.family: "Segoe MDL2 Assets"
            font.pixelSize: 16

            color: picker.studioTheme.textPrimary

            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        ToolTip.visible: hovered
        ToolTip.delay: 700
        ToolTip.text: "Browse for executable"

        onClicked: {
            executableDialog.targetActionId =
                picker.actionId

            executableDialog.open()
        }
    }

    // ========================================
    // NATIVE FILE DIALOG
    // ========================================

    FileDialog {
        id: executableDialog

        property int targetActionId: 0

        title: "Select an executable"

        fileMode: FileDialog.OpenFile

        nameFilters: [
            "Windows executables (*.exe)"
        ]

        onAccepted: {
            if (!picker.active
                || picker.actionId !== targetActionId) {
                return
            }

            const path =
                studioController.localExecutablePath(
                    selectedFile
                )

            if (path.length === 0) {
                picker.selectionFailed(
                    "Unable to resolve the selected file."
                )

                return
            }

            picker.pathEdited(path)
        }
    }
}
