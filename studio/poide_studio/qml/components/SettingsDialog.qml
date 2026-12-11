import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Dialogs as NativeDialogs

Dialog {
    id: dialog

    objectName: "settingsDialog"

    required property QtObject studioTheme
    property var settingsBackend: null

    property bool resetRequested: false
    property string selectedProfilePath: ""
    property string feedbackMessage: ""

    title: "Application Settings"

    modal: true
    padding: 24
    spacing: 16

    width: 680
    height: Math.min(580, parent ? parent.height - 48 : 580)

    anchors.centerIn: parent

    closePolicy: Popup.CloseOnEscape

    // ========================================
    // DRAFT SETTINGS
    // ========================================

    function openSettings() {
        if (!settingsBackend || visible) {
            return false
        }

        const values = settingsBackend.values

        startWithWindows.checked = values.start_with_windows
        startInBackground.checked = values.start_in_background

        autoConnect.checked = values.auto_connect
        autoReconnect.checked = values.auto_reconnect

        profileMode.currentIndex =
            values.profile_mode === "last" ? 1
            : values.profile_mode === "default" ? 2
            : 0

        selectedProfilePath = values.default_profile_path

        resetRequested = false
        feedbackMessage = settingsBackend.error

        open()

        return true
    }

    function restoreDefaults() {
        startWithWindows.checked = false
        startInBackground.checked = false

        autoConnect.checked = false
        autoReconnect.checked = false

        profileMode.currentIndex = 0
        selectedProfilePath = ""

        resetRequested = true

        feedbackMessage =
            "Defaults prepared. Save settings to apply them."
    }

    function saveSettings() {
        if (!settingsBackend) {
            return false
        }

        const mode = ["empty", "last", "default"][
            profileMode.currentIndex
        ]

        if (mode === "default" && selectedProfilePath === "") {
            feedbackMessage = "Select a default JSON profile."
            return false
        }

        const changes = {
            start_with_windows: startWithWindows.checked,
            start_in_background: startInBackground.checked,
            auto_connect: autoConnect.checked,
            auto_reconnect: autoReconnect.checked,
            profile_mode: mode,
            default_profile_path: selectedProfilePath
        }

        if (resetRequested) {
            changes.preferred_port = ""
            changes.preferred_device_id = ""
            changes.last_profile_path = ""
        }

        if (!settingsBackend.updateSettings(changes)) {
            feedbackMessage = settingsBackend.error
            return false
        }

        feedbackMessage = ""
        close()

        return true
    }

    // ========================================
    // REUSABLE VISUAL COMPONENTS
    // ========================================

    component SectionTitle: Label {
        Layout.fillWidth: true

        color: dialog.studioTheme.accent

        font.family: dialog.studioTheme.fontFamily
        font.pixelSize: dialog.studioTheme.fontMedium
        font.weight: Font.DemiBold
    }

    component Description: Label {
        Layout.fillWidth: true

        color: dialog.studioTheme.textSecondary

        font.family: dialog.studioTheme.fontFamily
        font.pixelSize: dialog.studioTheme.fontSmall

        wrapMode: Text.WordWrap
    }

    component SectionDivider: Rectangle {
        Layout.fillWidth: true
        Layout.preferredHeight: 1

        color: dialog.studioTheme.border
    }

    component PreferenceSwitch: Switch {
        Layout.fillWidth: true

        font.family: dialog.studioTheme.fontFamily
        font.pixelSize: dialog.studioTheme.fontNormal
    }

    // ========================================
    // APPEARANCE
    // ========================================

    background: Rectangle {
        color: dialog.studioTheme.background

        border.color: dialog.studioTheme.borderStrong
        border.width: 1

        radius: dialog.studioTheme.radiusMedium
    }

    header: Rectangle {
        implicitHeight: 64

        color: dialog.studioTheme.toolbar

        radius: dialog.studioTheme.radiusMedium

        ColumnLayout {
            anchors.fill: parent
            anchors.leftMargin: 24
            anchors.rightMargin: 24

            spacing: 2

            Item {
                Layout.fillHeight: true
            }

            Label {
                text: "Application Settings"

                color: dialog.studioTheme.textPrimary

                font.family: dialog.studioTheme.fontFamily
                font.pixelSize: dialog.studioTheme.fontLarge
                font.weight: Font.DemiBold
            }

            Label {
                text: "Manage POIDE Deck Studio preferences"

                color: dialog.studioTheme.textSecondary

                font.pixelSize: dialog.studioTheme.fontSmall
            }

            Item {
                Layout.fillHeight: true
            }
        }
    }

    // ========================================
    // PREFERENCES
    // ========================================

    contentItem: ScrollView {
        id: settingsScroll

        clip: true

        contentWidth: availableWidth

        ScrollBar.horizontal.policy: ScrollBar.AlwaysOff

        ColumnLayout {
            width: settingsScroll.availableWidth

            spacing: 8

            SectionTitle {
                text: "Startup"
            }

            Description {
                text: "Control how Studio starts and remains available."
            }

            PreferenceSwitch {
                id: startWithWindows

                objectName: "settingsStartWithWindows"

                text: "Start with Windows"

                enabled: dialog.settingsBackend !== null
                    && dialog.settingsBackend.startupAvailable
            }

            PreferenceSwitch {
                id: startInBackground

                objectName: "settingsStartInBackground"

                text: "Start in the background"
            }

            Description {
                text: "Open Studio in the system tray instead of displaying the main window."
            }

            SectionDivider {}

            SectionTitle {
                text: "Device Connection"
            }

            PreferenceSwitch {
                id: autoConnect

                objectName: "settingsAutoConnect"

                text: "Automatically connect on startup"
            }

            PreferenceSwitch {
                id: autoReconnect

                objectName: "settingsAutoReconnect"

                text: "Automatically reconnect after disconnection"
            }

            Description {
                text: "Studio remembers the device identity to recover the connection when possible."
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: deviceDetails.implicitHeight + 20

                color: dialog.studioTheme.surface

                border.color: dialog.studioTheme.border

                radius: dialog.studioTheme.radiusSmall

                GridLayout {
                    id: deviceDetails

                    anchors.fill: parent
                    anchors.margins: 10

                    columns: 2

                    columnSpacing: 16
                    rowSpacing: 6

                    Label {
                        text: "Preferred port"

                        color: dialog.studioTheme.textSecondary
                    }

                    Label {
                        Layout.fillWidth: true

                        text: dialog.resetRequested
                            ? "Not remembered"
                            : dialog.settingsBackend
                                ? dialog.settingsBackend.values.preferred_port
                                    || "Not remembered"
                                : "Not remembered"

                        color: dialog.studioTheme.textPrimary

                        font.family: dialog.studioTheme.monospaceFamily

                        elide: Text.ElideRight
                    }

                    Label {
                        text: "USB identity"

                        color: dialog.studioTheme.textSecondary
                    }

                    Label {
                        Layout.fillWidth: true

                        text: dialog.resetRequested
                            ? "Not remembered"
                            : dialog.settingsBackend
                                ? dialog.settingsBackend.values.preferred_device_id
                                    || "Not remembered"
                                : "Not remembered"

                        color: dialog.studioTheme.textPrimary

                        font.family: dialog.studioTheme.monospaceFamily

                        elide: Text.ElideRight
                    }
                }
            }

            SectionDivider {}

            SectionTitle {
                text: "Startup Profile"
            }

            Description {
                text: "Choose which profile Studio loads when it starts."
            }

            ComboBox {
                id: profileMode

                objectName: "settingsProfileMode"

                Layout.fillWidth: true

                model: [
                    "Start with an empty profile",
                    "Restore last used profile",
                    "Load a default profile"
                ]
            }

            RowLayout {
                Layout.fillWidth: true

                enabled: profileMode.currentIndex === 2

                TextField {
                    Layout.fillWidth: true

                    objectName: "settingsDefaultProfilePath"

                    readOnly: true

                    text: dialog.selectedProfilePath

                    placeholderText: "No default profile selected"
                }

                Button {
                    text: "Browse..."

                    objectName: "settingsBrowseProfile"

                    onClicked: profilePicker.open()
                }
            }

            Description {
                text: "Changing the startup profile does not replace the active profile."
            }
        }
    }

    // ========================================
    // NATIVE PROFILE SELECTOR
    // ========================================

    NativeDialogs.FileDialog {
        id: profilePicker

        title: "Select Default POIDE Deck Profile"

        fileMode: NativeDialogs.FileDialog.OpenFile

        nameFilters: [
            "POIDE Deck profiles (*.json)"
        ]

        acceptLabel: "Select"
        rejectLabel: "Cancel"

        onAccepted: {
            const selected =
                dialog.settingsBackend.profilePathFromUrl(
                    selectedFile
                )

            if (selected === "") {
                dialog.feedbackMessage =
                    "Unable to select the requested JSON profile."

                return
            }

            dialog.selectedProfilePath = selected
            dialog.feedbackMessage = ""
        }
    }

    // ========================================
    // DIALOG ACTIONS
    // ========================================

    footer: Rectangle {
        implicitHeight: footerLayout.implicitHeight + 24

        color: dialog.studioTheme.toolbar

        radius: dialog.studioTheme.radiusMedium

        ColumnLayout {
            id: footerLayout

            anchors.fill: parent
            anchors.margins: 12

            spacing: 8

            Label {
                Layout.fillWidth: true

                visible: dialog.feedbackMessage !== ""

                text: dialog.feedbackMessage

                color: dialog.studioTheme.textSecondary

                wrapMode: Text.WordWrap

                font.pixelSize: dialog.studioTheme.fontSmall
            }

            RowLayout {
                Layout.fillWidth: true

                Button {
                    objectName: "settingsRestoreDefaults"

                    text: "Restore defaults"

                    onClicked: dialog.restoreDefaults()
                }

                Item {
                    Layout.fillWidth: true
                }

                Button {
                    objectName: "settingsCancel"

                    text: "Cancel"

                    onClicked: dialog.close()
                }

                Button {
                    id: saveButton

                    objectName: "settingsSave"

                    text: "Save settings"

                    highlighted: true

                    onClicked: dialog.saveSettings()

                    background: Rectangle {
                        radius: dialog.studioTheme.radiusSmall

                        color: saveButton.down
                            ? dialog.studioTheme.accent
                            : dialog.studioTheme.primary
                    }
                }
            }
        }
    }
}
