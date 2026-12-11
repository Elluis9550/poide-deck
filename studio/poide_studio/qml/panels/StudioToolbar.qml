
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: toolbar

    property string studioVersion: ""

    signal actionRequested(string actionName)
    signal settingsRequested()

    property bool settingsAvailable: false

    objectName: "studioToolbar"

    required property QtObject studioTheme

    property string profileName: "Default Studio"
    property string profilePath: ""
    property bool profileDirty: false

    readonly property string profileDisplayName:
        profileName + (profileDirty ? " *" : "")

    property bool connected: false
    property string connectionPort: ""

    readonly property bool compact: width < 1150

    readonly property url deckLogoSource: Qt.resolvedUrl(
        "../../../../assets/branding/logo-deck.png"
    )

    readonly property url poideLogoSource: Qt.resolvedUrl(
        "../../../../assets/branding/logo-poide.png"
    )

    readonly property var toolbarActions: [
        { name: "New", glyph: "\uE710" },
        { name: "Open", glyph: "\uE838" },
        { name: "Save", glyph: "\uE74E" },
        { name: "Save As", glyph: "\uE78C" },
        { name: "Duplicate", glyph: "\uE8C8" }
    ]

    color: studioTheme.toolbar

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: toolbar.studioTheme.spacingMd
        anchors.rightMargin: toolbar.studioTheme.spacingMd

        spacing: toolbar.studioTheme.spacingSm

        // ========================================
        // POIDE DECK BRAND
        // ========================================

        Image {
            id: deckLogo

            Layout.preferredWidth: toolbar.compact ? 154 : 190
            Layout.preferredHeight: 42

            visible: status === Image.Ready

            source: toolbar.deckLogoSource

            sourceClipRect: Qt.rect(42, 36, 932, 169)

            fillMode: Image.PreserveAspectFit

            smooth: true
            mipmap: true
        }

        // Fallback if the original asset is unavailable.

        Label {
            visible: deckLogo.status !== Image.Ready

            text: "POIDE Deck Studio"

            color: toolbar.studioTheme.accent

            font.pixelSize: 18
            font.weight: Font.DemiBold
        }

        Rectangle {
            Layout.preferredWidth: 1
            Layout.preferredHeight: 34

            color: toolbar.studioTheme.border
        }

        // ========================================
        // PROFILE SELECTOR
        // ========================================

        ColumnLayout {
            id: activeProfileDisplay

            Layout.preferredWidth: toolbar.compact ? 150 : 170
            Layout.minimumWidth: toolbar.compact ? 150 : 170
            Layout.preferredHeight: 34

            spacing: 1

            Label {
                text: "Active profile"

                color: toolbar.studioTheme.textSecondary

                font.family: toolbar.studioTheme.fontFamily
                font.pixelSize: 10
            }

            Label {
                Layout.fillWidth: true

                text: toolbar.profileName
                    + (toolbar.profileDirty ? " *" : "")

                textFormat: Text.PlainText

                color: toolbar.studioTheme.textPrimary

                font.family: toolbar.studioTheme.fontFamily
                font.pixelSize: toolbar.studioTheme.fontNormal
                font.weight: Font.DemiBold

                elide: Text.ElideRight
            }
        }

        Item {
            Layout.fillWidth: true
            Layout.minimumWidth: 0
        }

        // ========================================
        // STUDIO VERSION
        // ========================================

        Label {
            visible: !toolbar.compact

            text: toolbar.studioVersion === ""
                ? ""
                : "v" + toolbar.studioVersion

            color: toolbar.studioTheme.textSecondary

            font.pixelSize: toolbar.studioTheme.fontSmall
        }

        Rectangle {
            Layout.preferredWidth: 1
            Layout.preferredHeight: 34

            color: toolbar.studioTheme.border
        }

        // ========================================
        // FILE AND CONFIGURATION ACTIONS
        // ========================================

        Row {
            id: actionsRow

            Layout.preferredWidth: implicitWidth
            Layout.preferredHeight: 48

            spacing: 3

            Repeater {
                model: toolbar.toolbarActions

                delegate: ToolButton {
                    id: toolAction

                    required property var modelData

                    width: 60
                    height: 48

                    text: modelData.name

                    objectName:
                        "profileAction" + modelData.name

                    enabled: true

                    hoverEnabled: true

                    onClicked: {
                        toolbar.actionRequested(
                            modelData.name
                        )
                    }

                    padding: 3

                    background: Rectangle {
                        radius: toolbar.studioTheme.radiusSmall

                        color: toolAction.down
                            ? toolbar.studioTheme.selected
                            : toolAction.hovered
                                ? toolbar.studioTheme.hover
                                : "transparent"
                    }

                    contentItem: ColumnLayout {
                        spacing: 3

                        Label {
                            Layout.alignment: Qt.AlignHCenter

                            text: toolAction.modelData.glyph

                            color: toolbar.studioTheme.textPrimary

                            font.family: "Segoe MDL2 Assets"
                            font.pixelSize: 19
                        }

                        Label {
                            Layout.fillWidth: true

                            text: toolAction.modelData.name

                            color: toolbar.studioTheme.textPrimary

                            font.pixelSize: 11

                            horizontalAlignment: Text.AlignHCenter
                        }
                    }
                }
            }
        }

        Rectangle {
            Layout.preferredWidth: 1
            Layout.preferredHeight: 34

            color: toolbar.studioTheme.border
        }

        // ========================================
        // APPLICATION SETTINGS
        // ========================================

        ToolButton {
            id: settingsButton

            objectName: "studioSettingsButton"

            Layout.preferredWidth: 60
            Layout.preferredHeight: 48

            text: "Settings"

            enabled: toolbar.settingsAvailable

            hoverEnabled: true

            padding: 3

            onClicked: toolbar.settingsRequested()

            background: Rectangle {
                radius: toolbar.studioTheme.radiusSmall

                color: settingsButton.down
                    ? toolbar.studioTheme.selected
                    : settingsButton.hovered
                        ? toolbar.studioTheme.hover
                        : "transparent"
            }

            contentItem: ColumnLayout {
                spacing: 3

                Label {
                    Layout.alignment: Qt.AlignHCenter

                    text: "\uE713"

                    color: settingsButton.enabled
                        ? toolbar.studioTheme.textPrimary
                        : toolbar.studioTheme.textDisabled

                    font.family: "Segoe MDL2 Assets"
                    font.pixelSize: 19
                }

                Label {
                    Layout.fillWidth: true

                    text: "Settings"

                    color: settingsButton.enabled
                        ? toolbar.studioTheme.textPrimary
                        : toolbar.studioTheme.textDisabled

                    font.pixelSize: 11

                    horizontalAlignment: Text.AlignHCenter
                }
            }
        }

        Rectangle {
            Layout.preferredWidth: 1
            Layout.preferredHeight: 34

            color: toolbar.studioTheme.border
        }

        // ========================================
        // CONNECTION STATUS
        // ========================================

        Rectangle {
            Layout.preferredWidth: connectionRow.implicitWidth + 20
            Layout.preferredHeight: 30

            radius: 15

            color: toolbar.connected
                ? toolbar.studioTheme.secondary
                : toolbar.studioTheme.selected

            RowLayout {
                id: connectionRow

                anchors.centerIn: parent

                spacing: 7

                Rectangle {
                    Layout.preferredWidth: 8
                    Layout.preferredHeight: 8

                    radius: 4

                    color: toolbar.connected
                        ? toolbar.studioTheme.success
                        : toolbar.studioTheme.textDisabled
                }

                Label {
                    text: toolbar.connected
                        ? "Connected · " + toolbar.connectionPort
                        : "Disconnected"

                    color: toolbar.studioTheme.textSecondary

                    font.pixelSize: toolbar.studioTheme.fontSmall
                }
            }
        }

        // ========================================
        // POIDE INSTITUTIONAL BRAND
        // ========================================

        Image {
            id: poideLogo

            Layout.preferredWidth: 110
            Layout.preferredHeight: 34
            Layout.leftMargin: 8

            visible: !toolbar.compact
                     && status === Image.Ready

            source: toolbar.poideLogoSource

            sourceClipRect: Qt.rect(76, 166, 500, 84)

            fillMode: Image.PreserveAspectFit

            smooth: true
            mipmap: true
        }

        Label {
            visible: !toolbar.compact
                     && poideLogo.status !== Image.Ready

            text: "POIDE"

            color: toolbar.studioTheme.accent

            font.pixelSize: 20
            font.weight: Font.Bold
        }
    }
}
