import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Button {
    id: tile

    required property QtObject studioTheme

    property string slotLabel: ""
    property string identifier: ""

    property string actionName: "Unassigned"
    property string actionDescription: "No action assigned"

    property string iconGlyph: "\uE710"
    property string iconSource: ""

    property bool selected: false
    property bool assigned: false
    property bool navigation: false

    readonly property bool hasNativeIcon:
        assigned
        && !navigation
        && iconSource !== ""

    text: actionName

    hoverEnabled: true

    focusPolicy: Qt.StrongFocus

    padding: navigation ? 8 : 12

    // ========================================
    // TILE BACKGROUND
    // ========================================

    background: Rectangle {
        radius: tile.studioTheme.radiusMedium

        color: tile.down
            ? tile.studioTheme.selected
            : tile.selected
                ? tile.studioTheme.hover
                : tile.hovered
                    ? tile.studioTheme.hover
                    : tile.studioTheme.background

        border.width: tile.selected ? 3 : 1

        border.color: tile.selected
            ? tile.studioTheme.accent
            : tile.activeFocus
                ? tile.studioTheme.primary
                : tile.studioTheme.borderStrong
    }

    // ========================================
    // TILE CONTENT
    // ========================================

    contentItem: ColumnLayout {
        spacing: 3

        // ----------------------------------------
        // SLOT IDENTIFICATION
        // ----------------------------------------

        RowLayout {
            Layout.fillWidth: true

            Label {
                text: tile.slotLabel

                textFormat: Text.PlainText

                color: tile.studioTheme.textSecondary

                font.family: tile.studioTheme.fontFamily

                font.pixelSize:
                    tile.studioTheme.fontSmall

                font.weight: Font.DemiBold
            }

            Item {
                Layout.fillWidth: true
            }

            Label {
                visible: tile.identifier !== ""

                text: tile.identifier

                textFormat: Text.PlainText

                color: tile.studioTheme.textSecondary

                font.family: tile.studioTheme.fontFamily

                font.pixelSize:
                    tile.studioTheme.fontSmall
            }
        }

        Item {
            Layout.fillHeight: true
        }

        // ----------------------------------------
        // ACTION ICON
        // ----------------------------------------

        Item {
            id: iconContainer

            Layout.alignment: Qt.AlignHCenter

            Layout.preferredWidth: tile.navigation
                ? 24
                : tile.hasNativeIcon
                    ? 36
                    : 32

            Layout.preferredHeight: Layout.preferredWidth

            Image {
                id: nativeIcon

                anchors.fill: parent

                source: tile.hasNativeIcon
                    ? tile.iconSource
                    : ""

                sourceSize.width: 64
                sourceSize.height: 64

                fillMode: Image.PreserveAspectFit

                asynchronous: false
                cache: false
                smooth: true
                mipmap: true

                visible:
                    tile.hasNativeIcon
                    && status === Image.Ready
            }

            Label {
                anchors.centerIn: parent

                visible: !nativeIcon.visible

                text: tile.iconGlyph

                textFormat: Text.PlainText

                color: tile.assigned || tile.navigation
                    ? tile.studioTheme.textPrimary
                    : tile.studioTheme.textDisabled

                font.family: "Segoe MDL2 Assets"

                font.pixelSize:
                    tile.navigation ? 18 : 28
            }
        }

        // ----------------------------------------
        // ACTION NAME
        // ----------------------------------------

        Label {
            Layout.fillWidth: true

            text: tile.actionName

            textFormat: Text.PlainText

            color: tile.studioTheme.textPrimary

            font.family: tile.studioTheme.fontFamily

            font.pixelSize: tile.navigation
                ? tile.studioTheme.fontNormal
                : tile.studioTheme.fontMedium

            font.weight: Font.DemiBold

            horizontalAlignment: Text.AlignHCenter

            elide: Text.ElideRight

            maximumLineCount: 1
        }

        // ----------------------------------------
        // ACTION DESCRIPTION
        // ----------------------------------------

        Label {
            Layout.fillWidth: true

            visible: !tile.navigation

            text: tile.actionDescription

            textFormat: Text.PlainText

            color: tile.studioTheme.textSecondary

            font.family: tile.studioTheme.fontFamily

            font.pixelSize:
                tile.studioTheme.fontSmall

            horizontalAlignment: Text.AlignHCenter

            elide: Text.ElideRight

            maximumLineCount: 1
        }

        Item {
            Layout.fillHeight: true
        }
    }

    // ========================================
    // ACTION INFORMATION TOOLTIP
    // ========================================

    ToolTip {
        id: actionTooltip

        parent: tile

        visible:
            tile.hovered
            && tile.assigned
            && !tile.navigation

        delay: 800
        timeout: 5000

        text:
            tile.actionName
            + "\n"
            + tile.actionDescription

        padding: 10

        width: Math.min(
            tooltipLabel.implicitWidth + padding * 2,
            380
        )

        contentItem: Label {
            id: tooltipLabel

            text: actionTooltip.text

            textFormat: Text.PlainText

            color: tile.studioTheme.textPrimary

            font.family: tile.studioTheme.fontFamily

            font.pixelSize:
                tile.studioTheme.fontSmall

            wrapMode: Text.WrapAnywhere
        }

        background: Rectangle {
            radius: tile.studioTheme.radiusSmall

            color: tile.studioTheme.surface

            border.width: 1

            border.color: tile.studioTheme.borderStrong
        }
    }
}