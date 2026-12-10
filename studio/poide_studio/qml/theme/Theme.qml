
import QtQuick

QtObject {
    // POIDE brand colors
    readonly property color primary: "#C38B68"
    readonly property color secondary: "#E5BA99"
    readonly property color accent: "#C27850"
    readonly property color neutral: "#F5F2EF"

    // Application surfaces
    readonly property color background: "#F5F2EF"
    readonly property color surface: "#FAF8F6"
    readonly property color toolbar: "#EBE6E1"
    readonly property color selected: "#E0D7CF"
    readonly property color hover: "#EAE3DD"

    // Borders
    readonly property color border: "#C5BDB6"
    readonly property color borderStrong: "#A69C94"

    // Typography
    readonly property color textPrimary: "#282523"
    readonly property color textSecondary: "#6B625B"
    readonly property color textDisabled: "#A39B94"

    // Status colors
    readonly property color success: "#467D58"
    readonly property color warning: "#B88636"
    readonly property color error: "#B84C4C"

    // Typography system
    readonly property string fontFamily: "Segoe UI"
    readonly property string monospaceFamily: "Consolas"

    readonly property int fontSmall: 12
    readonly property int fontNormal: 14
    readonly property int fontMedium: 16
    readonly property int fontLarge: 22

    // Spacing system
    readonly property int spacingXs: 4
    readonly property int spacingSm: 8
    readonly property int spacingMd: 12
    readonly property int spacingLg: 16
    readonly property int spacingXl: 24

    // Component geometry
    readonly property int radiusSmall: 4
    readonly property int radiusMedium: 6

    readonly property int toolbarHeight: 64
    readonly property int sidebarWidth: 210
    readonly property int inspectorWidth: 300
    readonly property int eventLogHeight: 150
}
