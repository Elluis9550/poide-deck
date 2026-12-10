
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../components"

Rectangle {
    id: panel

    required property QtObject studioTheme

    property bool expanded: true
    property var entries: []

    function scrollToLatest() {
        if (panel.expanded && logView.count > 0) {
            logView.positionViewAtEnd()
        }
    }

    onEntriesChanged: Qt.callLater(panel.scrollToLatest)

    onExpandedChanged: Qt.callLater(panel.scrollToLatest)

    readonly property int headerHeight: 40

    readonly property int panelHeight:
        expanded
        ? studioTheme.eventLogHeight
        : headerHeight

    color: studioTheme.background

    clip: true

    ColumnLayout {
        anchors.fill: parent

        spacing: 0

        // ========================================
        // COLLAPSIBLE HEADER
        // ========================================

        ToolButton {
            id: headerButton

            Layout.fillWidth: true
            Layout.preferredHeight: panel.headerHeight

            text: panel.expanded
                ? "Collapse event log"
                : "Expand event log"

            hoverEnabled: true

            padding: panel.studioTheme.spacingMd

            onClicked: {
                panel.expanded = !panel.expanded
            }

            background: Rectangle {
                color: headerButton.hovered
                    ? panel.studioTheme.hover
                    : panel.studioTheme.toolbar
            }

            contentItem: RowLayout {
                spacing: panel.studioTheme.spacingSm

                SectionHeading {
                    Layout.fillWidth: true

                    studioTheme: panel.studioTheme

                    text: "Event Log"
                }

                Label {
                    text: panel.expanded
                        ? "\uE70D"
                        : "\uE70E"

                    color: panel.studioTheme.textPrimary

                    font.family: "Segoe MDL2 Assets"
                    font.pixelSize: 13
                }
            }
        }

        // ========================================
        // SEPARATOR
        // ========================================

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 1

            visible: panel.expanded

            color: panel.studioTheme.border
        }

        // ========================================
        // LOG VIEWPORT
        // ========================================

        Item {
            Layout.fillWidth: true
            Layout.fillHeight: true

            visible: panel.expanded

            Label {
                anchors.top: parent.top
                anchors.left: parent.left

                anchors.margins: panel.studioTheme.spacingLg

                visible: panel.entries.length === 0

                text: "No device events."

                color: panel.studioTheme.textSecondary

                font.family: panel.studioTheme.monospaceFamily
                font.pixelSize: panel.studioTheme.fontSmall
            }

            ListView {
                id: logView

                anchors.fill: parent
                anchors.margins: panel.studioTheme.spacingMd

                visible: panel.entries.length > 0

                model: panel.entries

                spacing: 4
                clip: true

                boundsBehavior: Flickable.StopAtBounds

                ScrollBar.vertical: ScrollBar {
                    policy: ScrollBar.AsNeeded
                }

                delegate: Label {
                    required property string modelData

                    width: Math.max(0, logView.width - 12)

                    text: modelData
                    textFormat: Text.PlainText

                    color: panel.studioTheme.textPrimary

                    font.family: panel.studioTheme.monospaceFamily
                    font.pixelSize: panel.studioTheme.fontSmall

                    wrapMode: Text.WrapAnywhere
                }

                onCountChanged: {
                    if (count > 0)
                        positionViewAtEnd()
                }
            }
        }
    }
}
