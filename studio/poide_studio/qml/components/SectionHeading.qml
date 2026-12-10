
import QtQuick
import QtQuick.Controls

Label {
    required property QtObject studioTheme

    color: studioTheme.textPrimary

    font.family: studioTheme.fontFamily
    font.pixelSize: studioTheme.fontMedium
    font.weight: Font.DemiBold

    verticalAlignment: Text.AlignVCenter
    elide: Text.ElideRight
}
