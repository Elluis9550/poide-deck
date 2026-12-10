
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../components"

Rectangle {
    id: panel

    required property QtObject studioTheme

    property int editingPage: 1
    property int devicePage: 0

    property var availablePorts: []
    property string selectedPort: ""
    property string portDiscoveryError: ""
    property string connectionState: "disconnected"
    property string connectionError: ""

    property string firmwareVersion: ""
    property bool deviceReady: false
    signal connectRequested()
    signal disconnectRequested()

    signal refreshPortsRequested()
    signal portSelected(string port)

    signal pageSelected(int page)

    color: studioTheme.border

    ColumnLayout {
        anchors.fill: parent
        spacing: 1

        // ========================================
        // PAGE LIST
        // ========================================

        Rectangle {
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.minimumHeight: 100

            color: panel.studioTheme.background

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: panel.studioTheme.spacingSm
                spacing: panel.studioTheme.spacingSm

                SectionHeading {
                    Layout.fillWidth: true
                    Layout.leftMargin: 8
                    Layout.topMargin: 8

                    studioTheme: panel.studioTheme

                    text: "Page List"
                }

                ListView {
                    id: pageList

                    Layout.fillWidth: true
                    Layout.fillHeight: true

                    model: 15
                    spacing: 2
                    clip: true

                    currentIndex: panel.editingPage - 1

                    boundsBehavior: Flickable.StopAtBounds

                    ScrollBar.vertical: ScrollBar {
                        policy: ScrollBar.AsNeeded
                    }

                    delegate: ItemDelegate {
                        id: pageDelegate

                        required property int index

                        readonly property int pageNumber: index + 1

                        width: Math.max(0, pageList.width - 12)
                        height: 30

                        padding: 10
                        hoverEnabled: true

                        highlighted: pageNumber === panel.editingPage

                        onClicked: panel.pageSelected(pageNumber)

                        background: Rectangle {
                            radius: panel.studioTheme.radiusSmall

                            color: pageDelegate.highlighted
                                ? panel.studioTheme.selected
                                : pageDelegate.hovered
                                    ? panel.studioTheme.hover
                                    : "transparent"
                        }

                        contentItem: RowLayout {
                            spacing: 6

                            Label {
                                Layout.fillWidth: true

                                text: "Page " + pageDelegate.pageNumber

                                color: panel.studioTheme.textPrimary

                                font.pixelSize: panel.studioTheme.fontNormal

                                font.weight: pageDelegate.highlighted
                                    ? Font.DemiBold
                                    : Font.Normal
                            }

                            // Physical device page marker.

                            Rectangle {
                                visible: panel.devicePage === pageDelegate.pageNumber

                                width: 8
                                height: 8
                                radius: 4

                                color: panel.studioTheme.accent
                            }
                        }
                    }
                }
            }
        }

        // ========================================
        // BINARY LED INDICATORS
        // ========================================

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 80

            color: panel.studioTheme.background

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: panel.studioTheme.spacingSm
                spacing: 6

                SectionHeading {
                    Layout.fillWidth: true
                    Layout.leftMargin: 8

                    studioTheme: panel.studioTheme

                    text: "LED Indicators"
                }

                Row {
                    id: ledRow

                    Layout.fillWidth: true
                    Layout.preferredHeight: 36

                    spacing: 0

                    Repeater {
                        model: [8, 4, 2, 1]

                        delegate: Item {
                            id: ledItem

                            required property int modelData

                            readonly property bool active:
                                panel.devicePage > 0
                                && (panel.devicePage & modelData) !== 0

                            width: ledRow.width / 4
                            height: ledRow.height

                            Column {
                                anchors.centerIn: parent
                                spacing: 5

                                Rectangle {
                                    anchors.horizontalCenter: parent.horizontalCenter

                                    width: 12
                                    height: 12
                                    radius: 6

                                    color: ledItem.active
                                        ? panel.studioTheme.accent
                                        : panel.studioTheme.selected

                                    border.width: 1

                                    border.color: ledItem.active
                                        ? panel.studioTheme.accent
                                        : panel.studioTheme.borderStrong
                                }

                                Label {
                                    anchors.horizontalCenter: parent.horizontalCenter

                                    text: "LED " + ledItem.modelData

                                    color: panel.studioTheme.textSecondary

                                    font.family: panel.studioTheme.fontFamily
                                    font.pixelSize: 11
                                }
                            }
                        }
                    }
                }
            }
        }

        // ========================================
        // DEVICE CONTROLS
        // ========================================

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 196

            color: panel.studioTheme.background

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: panel.studioTheme.spacingMd
                spacing: 6

                SectionHeading {
                    Layout.fillWidth: true

                    studioTheme: panel.studioTheme

                    text: "Device Controls"
                }

                Label {
                    text: "Port Selector"

                    color: panel.studioTheme.textSecondary

                    font.pixelSize: panel.studioTheme.fontSmall
                }

                RowLayout {
                    Layout.fillWidth: true

                    spacing: 6

                    ComboBox {
                        id: portSelector

                        objectName: "serialPortSelector"

                        Layout.fillWidth: true
                        Layout.minimumWidth: 0
                        Layout.preferredHeight: 30

                        model: panel.availablePorts

                        currentIndex:
                            panel.availablePorts.indexOf(
                                panel.selectedPort
                            )

                        displayText:
                            panel.availablePorts.length > 0
                                ? currentText
                                : "No ports"

                        enabled:
                            panel.availablePorts.length > 0
                            && panel.connectionState === "disconnected"

                        onActivated: function(index) {
                            panel.portSelected(
                                panel.availablePorts[index]
                            )
                        }
                    }

                    ToolButton {
                        objectName: "refreshSerialPortsButton"

                        Layout.preferredHeight: 30

                        text: "Refresh"
                        enabled: panel.connectionState === "disconnected"

                        hoverEnabled: true

                        Accessible.name: "Refresh serial ports"

                        ToolTip.visible: hovered
                        ToolTip.delay: 700
                        ToolTip.text: "Refresh serial ports"

                        onClicked:
                            panel.refreshPortsRequested()
                    }
                }

                Button {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 30

                    objectName: "deviceConnectionButton"

                    text: panel.connectionState === "connected"
                        ? "Disconnect"
                        : panel.connectionState === "connecting"
                            ? "Connecting..."
                            : panel.connectionState === "disconnecting"
                                ? "Disconnecting..."
                                : "Connect"

                    enabled: panel.connectionState === "connected"
                        || (panel.connectionState === "disconnected"
                            && panel.selectedPort !== "")

                    onClicked: {
                        if (panel.connectionState === "connected")
                            panel.disconnectRequested()
                        else
                            panel.connectRequested()
                    }
                }

                Item {
                    Layout.fillHeight: true
                }

                Label {
                    Layout.alignment: Qt.AlignHCenter

                    Layout.fillWidth: true
                    horizontalAlignment: Text.AlignHCenter
                    textFormat: Text.PlainText
                    elide: Text.ElideRight

                    text: panel.connectionError !== ""
                        ? "Connection error: " + panel.connectionError
                        : panel.portDiscoveryError !== ""
                        ? panel.portDiscoveryError
                        : (
                            "Firmware: "
                            + (
                                panel.firmwareVersion !== ""
                                ? panel.firmwareVersion
                                : "Unknown"
                            )
                            + (
                                panel.deviceReady
                                ? " | Ready"
                                : ""
                            )
                        )

                    color: panel.studioTheme.textSecondary

                    font.pixelSize: panel.studioTheme.fontSmall
                }
            }
        }
    }
}
