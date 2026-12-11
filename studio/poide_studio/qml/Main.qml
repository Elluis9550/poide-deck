
import QtQuick
import QtQuick.Window
import QtQuick.Controls
import QtQuick.Layouts

import "theme"
import "components"
import "panels"

ApplicationWindow {
    id: window

    Theme {
        id: paletteTheme
    }

    // ========================================
    // APPLICATION STATE
    // ========================================

    readonly property var settingsBackend:
        typeof settingsController !== "undefined"
        ? settingsController
        : null

    property int editingPage: 1
    readonly property int devicePage: studioController.devicePage
    property int selectedSwitch: 0

    readonly property bool deviceConnected: studioController.deviceConnected
    readonly property string devicePort: studioController.devicePort

    // Application close authorization.

    property bool closeAuthorized: false
    property bool closeScheduled: false

    // Background operation is enabled only when
    // the native system tray is available.

    property bool backgroundModeEnabled: false
    property bool explicitExitRequested: false

    property int backgroundRestoreVisibility: Window.Windowed

    property var pendingOverwriteRequest: null

    // Profile operation feedback.

    property string lastProfileOperation: ""

    property bool lastProfileOperationOk: false

    property string profileOperationMessage: ""

    signal profileOperationFinished(
        string operation,
        bool success,
        string message
    )

    signal profileOperationCancelled(
        string operation
    )

    readonly property int selectedActionId:
        selectedSwitch > 0
        ? (editingPage - 1) * 6 + selectedSwitch
        : 0

    onEditingPageChanged: {
        selectedSwitch = 0
    }

    // ========================================
    // WINDOW CONFIGURATION
    // ========================================

    width: 1366
    height: 768

    minimumWidth: 1000
    minimumHeight: 640

    property bool initiallyVisible: true

    visible: initiallyVisible

    title: "POIDE Deck Studio"

    onClosing: function(closeEvent) {
        if (closeAuthorized) {
            closeAuthorized = false

            closeEvent.accepted = true

            return
        }

        if (
            closeScheduled
            || applicationSettingsDialog.visible
            || profileOperationCoordinator.pending
            || unsavedChangesDialog.operationPending
            || profileNameDialog.visible
            || profileFileDialog.operationPending
            || profileErrorDialog.visible
            || overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
        ) {
            closeEvent.accepted = false

            return
        }

        if (
            backgroundModeEnabled
            && !explicitExitRequested
        ) {
            closeEvent.accepted = false

            backgroundRestoreVisibility = window.visibility

            window.hide()

            return
        }

        if (!studioController.isDirty) {
            closeEvent.accepted = true

            return
        }

        closeEvent.accepted = false

        requestProtectedOperation(
            "close",
            ""
        )
    }

    color: paletteTheme.border

    font.family: paletteTheme.fontFamily
    font.pixelSize: paletteTheme.fontNormal

    // ========================================
    // APPLICATION PALETTE
    // ========================================

    palette {
        window: paletteTheme.background
        windowText: paletteTheme.textPrimary

        base: paletteTheme.surface
        alternateBase: paletteTheme.background

        text: paletteTheme.textPrimary

        button: paletteTheme.toolbar
        buttonText: paletteTheme.textPrimary

        light: paletteTheme.surface
        midlight: paletteTheme.hover
        mid: paletteTheme.border
        dark: paletteTheme.borderStrong

        highlight: paletteTheme.selected
        highlightedText: paletteTheme.textPrimary

        placeholderText: paletteTheme.textSecondary

        disabled {
            button: paletteTheme.background
            buttonText: paletteTheme.textDisabled

            base: paletteTheme.background
            text: paletteTheme.textDisabled

            windowText: paletteTheme.textDisabled
        }
    }

    // ========================================
    // PROFILE OPERATION COORDINATOR
    // ========================================

    function publishProfileResult(operation, result) {
        const success = result && result.ok === true

        const message = result && result.message
            ? result.message
            : success
                ? "Profile operation completed."
                : "Profile operation failed."

        lastProfileOperation = operation
        lastProfileOperationOk = success
        profileOperationMessage = message

        profileOperationFinished(
            operation,
            success,
            message
        )

        if (!success) {
            profileErrorDialog.open()
        }

        return success
    }

    function resetProfileSelection() {
        selectedSwitch = 0
        editingPage = 1
    }

    function requestApplicationSettings() {
        if (
            !settingsBackend
            || closeScheduled
            || applicationSettingsDialog.visible
            || profileNameDialog.visible
            || profileFileDialog.operationPending
            || profileErrorDialog.visible
            || overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
            || unsavedChangesDialog.operationPending
            || profileOperationCoordinator.pending
        ) {
            return false
        }

        return applicationSettingsDialog.openSettings()
    }

    function requestProfileAction(actionName) {
        if (
            closeScheduled
            || applicationSettingsDialog.visible
            || profileNameDialog.visible
            || profileFileDialog.operationPending
            || profileErrorDialog.visible
            || overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
            || unsavedChangesDialog.operationPending
            || profileOperationCoordinator.pending
        ) {
            return false
        }

        switch (actionName) {
        case "New":
            return profileNameDialog.openFor(
                "new",
                studioController.profileName
            )

        case "Duplicate":
            return profileNameDialog.openFor(
                "duplicate",
                studioController.profileName
            )

        case "Open":
            return profileFileDialog.openFor(
                "open",
                "",
                ""
            )

        case "Save":
            return requestProfileSave()

        case "Save As":
            return profileFileDialog.openFor(
                "saveAs",
                "",
                ""
            )

        default:
            return false
        }
    }

    // ========================================
    // PROTECTED PROFILE OPERATIONS
    // ========================================

    function requestProtectedOperation(operation, target) {
        if (
            profileOperationCoordinator.pending
            || unsavedChangesDialog.operationPending
            || profileErrorDialog.visible
            || overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
        ) {
            return false
        }

        if (
            operation !== "new"
            && operation !== "open"
            && operation !== "close"
        ) {
            return false
        }

        if (!studioController.isDirty) {
            return executeProtectedOperation(
                operation,
                target,
                false
            )
        }

        if (!profileOperationCoordinator.begin(
            operation,
            target
        )) {
            return false
        }

        const opened = unsavedChangesDialog.openFor(
            operation,
            studioController.profileName
        )

        if (!opened) {
            profileOperationCoordinator.abort()

            return false
        }

        return true
    }

    function executeProtectedOperation(
        operation,
        target,
        discardChanges
    ) {
        let result

        if (operation === "close") {
            if (
                studioController.isDirty
                && !discardChanges
            ) {
                return publishProfileResult(
                    "close",
                    {
                        ok: false,
                        message: "The active profile has unsaved changes."
                    }
                )
            }

            return scheduleApprovedClose()
        }

        if (
            operation === "open"
        ) {
            if (
                !target
                || !/^[a-zA-Z][a-zA-Z0-9+.-]*:/.test(target)
            ) {
                return publishProfileResult(
                    operation,
                    {
                        ok: false,
                        message: "Invalid profile file URL."
                    }
                )
            }
        }

        switch (operation) {
        case "new":
            result = studioController.newProfile(
                target,
                discardChanges
            )
            break

        case "open":
            result = studioController.openProfile(
                Qt.resolvedUrl(target),
                discardChanges
            )
            break

        default:
            return false
        }

        if (result.ok === true) {
            resetProfileSelection()
        }

        return publishProfileResult(
            operation,
            result
        )
    }

    function restoreFromBackground() {
        if (backgroundRestoreVisibility === Window.Maximized) {
            window.showMaximized()
        } else if (
            backgroundRestoreVisibility === Window.FullScreen
        ) {
            window.showFullScreen()
        } else {
            window.showNormal()
        }
    }

    function requestApplicationExit() {
        explicitExitRequested = true

        try {
            window.close()
        } finally {
            explicitExitRequested = false
        }
    }

    function scheduleApprovedClose() {
        if (closeScheduled) {
            return false
        }

        closeScheduled = true

        // Allow the coordinator to finish its operation
        // before issuing another window close request.

        Qt.callLater(function() {
            window.closeAuthorized = true

            try {
                window.close()
            } finally {
                window.closeAuthorized = false
                window.closeScheduled = false
            }
        })

        return true
    }

    function executeReadyOperation() {
        const request =
            profileOperationCoordinator.takeReadyOperation()

        if (!request) {
            return false
        }

        try {
            return executeProtectedOperation(
                request.operation,
                request.target,
                request.discardAuthorized
            )
        } finally {
            profileOperationCoordinator.finish()
        }
    }

    // ========================================
    // UNSAVED CHANGES DECISIONS
    // ========================================

    function resolveUnsavedDecision(operation, decision) {
        if (!profileOperationCoordinator.choose(
            operation,
            decision
        )) {
            return false
        }

        switch (decision) {
        case "save":
            return requestProfileSave()

        case "discard":
            return executeReadyOperation()

        case "cancel":
            profileOperationCancelled(operation)

            return true

        default:
            return false
        }
    }

    // ========================================
    // SAVE AND CONTINUATION
    // ========================================

    function handleProfileSaveResult(operation, result) {
        const waiting =
            profileOperationCoordinator.awaitingSave

        if (
            waiting
            && (!result || result.ok !== true)
        ) {
            profileOperationCoordinator.abort()
        }

        const success = publishProfileResult(
            operation,
            result
        )

        if (!waiting || !success) {
            return success
        }

        if (!profileOperationCoordinator.saveSucceeded()) {
            profileOperationCoordinator.abort()

            return false
        }

        return executeReadyOperation()
    }

    function requestProfileSave() {
        if (
            overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
        ) {
            return false
        }

        if (
            profileOperationCoordinator.pending
            && !profileOperationCoordinator.awaitingSave
        ) {
            return false
        }

        const result = studioController.saveProfile()

        if (result.requiresPath === true) {
            const opened = profileFileDialog.openFor(
                "saveAs",
                "",
                ""
            )

            if (!opened) {
                return handleProfileSaveResult(
                    "save",
                    {
                        ok: false,
                        message: "Unable to open the save dialog."
                    }
                )
            }

            return true
        }

        return handleProfileSaveResult(
            "save",
            result
        )
    }

    // ========================================
    // PROFILE NAME ROUTING
    // ========================================

    function applyProfileName(operation, profileName) {
        if (
            profileOperationCoordinator.pending
            || unsavedChangesDialog.operationPending
            || profileErrorDialog.visible
            || overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
        ) {
            return false
        }

        switch (operation) {
        case "new":
            return requestProtectedOperation(
                "new",
                profileName
            )

        case "duplicate":
            const result =
                studioController.duplicateProfile(
                    profileName
                )

            if (result.ok === true) {
                resetProfileSelection()
            }

            return publishProfileResult(
                operation,
                result
            )

        default:
            return false
        }
    }

    // ========================================
    // PROFILE FILE ROUTING
    // ========================================

    function applyProfileFile(operation, fileUrl) {
        if (
            profileOperationCoordinator.pending
            && !(
                operation === "saveAs"
                && profileOperationCoordinator.awaitingSave
            )
        ) {
            return false
        }

        if (
            unsavedChangesDialog.operationPending
            || profileErrorDialog.visible
            || overwriteConfirmationDialog.operationPending
            || overwriteConfirmationDialog.visible
        ) {
            return false
        }

        switch (operation) {
        case "open":
            return requestProtectedOperation(
                operation,
                fileUrl ? fileUrl.toString() : ""
            )

        case "saveAs":
            return executeProfileWrite(
                operation,
                fileUrl,
                false
            )

        default:
            return false
        }
    }

    // ========================================
    // FILE OVERWRITE PROTECTION
    // ========================================

    function executeProfileWrite(
        operation,
        fileUrl,
        overwrite
    ) {
        let result

        switch (operation) {
        case "saveAs":
            // Never destroy the input file of a pending
            // Open operation.

            if (
                profileOperationCoordinator.awaitingSave
                && (
                    profileOperationCoordinator.operation === "open"
                )
                && studioController.isSameProfileFile(
                    fileUrl,
                    Qt.resolvedUrl(
                        profileOperationCoordinator.target
                    )
                )
            ) {
                return handleProfileSaveResult(
                    operation,
                    {
                        ok: false,
                        message: "Select a different destination. "
                            + "The selected file is required by "
                            + "the pending profile operation."
                    }
                )
            }

            result = studioController.saveProfileAs(
                fileUrl,
                overwrite
            )

            break

        default:
            return false
        }

        if (
            result.requiresOverwrite === true
            && !overwrite
        ) {
            const opened =
                overwriteConfirmationDialog.openFor(
                    operation,
                    fileUrl
                )

            if (!opened) {
                return handleProfileSaveResult(
                    operation,
                    {
                        ok: false,
                        message: "Unable to open overwrite confirmation."
                    }
                )
            }

            pendingOverwriteRequest = {
                operation: operation,
                destination: fileUrl.toString()
            }

            // Keep any protected operation awaiting Save.
            // No file has been changed at this point.

            return true
        }

        return handleProfileSaveResult(
            operation,
            result
        )
    }

    function resolveOverwriteDecision(
        operation,
        destination,
        confirmed
    ) {
        const request = pendingOverwriteRequest

        if (
            request === null
            || overwriteConfirmationDialog.visible
            || overwriteConfirmationDialog.operationPending
            || request.operation !== operation
            || request.destination !== destination
            || typeof confirmed !== "boolean"
        ) {
            return false
        }

        // Consume the request before executing the write.
        // Previous confirmations cannot be reused.

        pendingOverwriteRequest = null

        if (!confirmed) {
            handleProfileFileCancellation(
                operation
            )

            return true
        }

        return executeProfileWrite(
            operation,
            Qt.resolvedUrl(destination),
            true
        )
    }

    OverwriteConfirmationDialog {
        id: overwriteConfirmationDialog

        studioTheme: paletteTheme

        onDecisionMade: function(
            operation,
            destination,
            confirmed
        ) {
            window.resolveOverwriteDecision(
                operation,
                destination,
                confirmed
            )
        }
    }

    function handleProfileFileCancellation(operation) {
        if (
            operation === "saveAs"
            && profileOperationCoordinator.awaitingSave
        ) {
            const pendingOperation =
                profileOperationCoordinator.operation

            profileOperationCoordinator.abort()

            profileOperationCancelled(
                pendingOperation
            )

            return
        }

        profileOperationCancelled(operation)
    }

    // ========================================
    // PENDING OPERATION COORDINATOR
    // ========================================

    ProfileOperationCoordinator {
        id: profileOperationCoordinator
    }

    // ========================================
    // UNSAVED CHANGES DIALOG
    // ========================================

    UnsavedChangesDialog {
        id: unsavedChangesDialog

        studioTheme: paletteTheme

        onDecisionMade: function(operation, decision) {
            window.resolveUnsavedDecision(
                operation,
                decision
            )
        }
    }

    // ========================================
    // PROFILE NAME DIALOG
    // ========================================

    ProfileNameDialog {
        id: profileNameDialog

        studioTheme: paletteTheme

        onNameSubmitted: function(operation, profileName) {
            window.applyProfileName(
                operation,
                profileName
            )
        }

        onRejected: {
            window.profileOperationCancelled(
                profileNameDialog.operation
            )
        }
    }

    // ========================================
    // APPLICATION SETTINGS
    // ========================================

    SettingsDialog {
        id: applicationSettingsDialog

        parent: Overlay.overlay

        studioTheme: paletteTheme
        settingsBackend: window.settingsBackend
    }

    // ========================================
    // PROFILE FILE DIALOG
    // ========================================

    ProfileFileDialog {
        id: profileFileDialog

        onFileSelected: function(operation, fileUrl) {
            window.applyProfileFile(
                operation,
                fileUrl
            )
        }

        onSelectionCancelled: function(operation) {
            window.handleProfileFileCancellation(
                operation
            )
        }
    }

    // ========================================
    // BASIC OPERATION ERROR FEEDBACK
    // ========================================

    Dialog {
        id: profileErrorDialog

        objectName: "profileOperationErrorDialog"

        parent: Overlay.overlay

        anchors.centerIn: parent

        width: 460

        modal: true

        title: {
            const titles = {
                "new": "Unable to Create Profile",
                "open": "Unable to Open Profile",
                "save": "Unable to Save Profile",
                "saveAs": "Unable to Save Profile",
                "duplicate": "Unable to Duplicate Profile",
                "close": "Unable to Close Studio"
            }

            return titles[window.lastProfileOperation]
                || "Profile Operation Failed"
        }

        standardButtons: Dialog.Ok

        closePolicy: Popup.CloseOnEscape

        padding: paletteTheme.spacingLg

        contentItem: ColumnLayout {
            spacing: paletteTheme.spacingMd

            RowLayout {
                Layout.fillWidth: true

                spacing: paletteTheme.spacingMd

                Label {
                    Layout.alignment: Qt.AlignTop

                    text: "\\uE783"

                    color: paletteTheme.error

                    font.family: "Segoe MDL2 Assets"
                    font.pixelSize: 28
                }

                Label {
                    Layout.fillWidth: true

                    text: window.profileOperationMessage

                    textFormat: Text.PlainText

                    wrapMode: Text.WrapAnywhere

                    color: paletteTheme.textPrimary

                    font.family: paletteTheme.fontFamily

                    font.pixelSize: paletteTheme.fontNormal
                }
            }

            Rectangle {
                Layout.fillWidth: true

                Layout.preferredHeight: 1

                color: paletteTheme.border
            }

            Label {
                Layout.fillWidth: true

                text: "Your active workspace remains available. "
                    + "Close this message, correct the problem "
                    + "and try again."

                textFormat: Text.PlainText

                wrapMode: Text.WordWrap

                color: paletteTheme.textSecondary

                font.family: paletteTheme.fontFamily

                font.pixelSize: paletteTheme.fontSmall
            }
        }
    }

    // ========================================
    // PROFILE STATUS BAR
    // ========================================

    footer: ProfileStatusBar {
        id: profileStatusBar

        studioTheme: paletteTheme

        profilePath:
            studioController.profilePath

        hasProfileFile:
            studioController.hasProfileFile

        profileDirty:
            studioController.isDirty

        Connections {
            target: window

            function onProfileOperationFinished(
                operation,
                success,
                message
            ) {
                profileStatusBar.showFeedback(
                    success ? "success" : "error",
                    message
                )
            }

            function onProfileOperationCancelled(
                operation
            ) {
                const operationLabels = {
                    "new": "New profile",
                    "duplicate": "Duplicate profile",
                    "open": "Open profile",
                    "saveAs": "Save profile",
                    "close": "Application close"
                }

                const label =
                    operationLabels[operation]
                    || "Profile operation"

                profileStatusBar.showFeedback(
                    "info",
                    label + " cancelled."
                )
            }
        }
    }

    // ========================================
    // MAIN APPLICATION LAYOUT
    // ========================================

    ColumnLayout {
        anchors.fill: parent

        spacing: 1

        StudioToolbar {
            studioVersion: studioController.studioVersion
            Layout.fillWidth: true
            Layout.preferredHeight: paletteTheme.toolbarHeight

            studioTheme: paletteTheme

            profileName: studioController.profileName
            profilePath: studioController.profilePath
            profileDirty: studioController.isDirty

            connected: window.deviceConnected
            connectionPort: window.devicePort

            settingsAvailable: window.settingsBackend !== null

            onSettingsRequested: {
                window.requestApplicationSettings()
            }

            onActionRequested: function(actionName) {
                window.requestProfileAction(
                    actionName
                )
            }
        }

        RowLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true

            spacing: 1

            // ========================================
            // LEFT NAVIGATION PANEL
            // ========================================

            NavigationPanel {
                Layout.preferredWidth: paletteTheme.sidebarWidth
                Layout.minimumWidth: paletteTheme.sidebarWidth
                Layout.maximumWidth: paletteTheme.sidebarWidth

                Layout.fillHeight: true

                studioTheme: paletteTheme

                editingPage: window.editingPage
                devicePage: window.devicePage

                firmwareVersion: studioController.deviceFirmware
                deviceReady: studioController.deviceReady

                availablePorts:
                    studioController.serialPorts

                selectedPort:
                    studioController.selectedSerialPort

                portDiscoveryError:
                    studioController.portDiscoveryError

                connectionState: studioController.deviceState
                connectionError: studioController.deviceError

                onConnectRequested: studioController.connectDevice()
                onDisconnectRequested: studioController.disconnectDevice()

                onRefreshPortsRequested: {
                    studioController.refreshSerialPorts()
                }

                onPortSelected: function(port) {
                    studioController.selectSerialPort(port)
                }

                Component.onCompleted: {
                    studioController.refreshSerialPorts()
                }

                onPageSelected: function(page) {
                    window.editingPage = page
                }
            }

            // ========================================
            // CENTRAL WORKSPACE
            // ========================================

            ColumnLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true

                spacing: 1

                DeckWorkspace {
                    Layout.fillWidth: true
                    Layout.fillHeight: true

                    studioTheme: paletteTheme

                    editingPage: window.editingPage
                    selectedSwitch: window.selectedSwitch

                    onSwitchSelected: function(switchNumber) {
                        window.selectedSwitch = switchNumber
                    }

                    onPageRequested: function(page) {
                        window.editingPage = page
                    }
                }

                EventLogPanel {
                    id: eventLog

                    entries: studioController.eventLog

                    Layout.fillWidth: true

                    Layout.preferredHeight: panelHeight
                    Layout.minimumHeight: panelHeight
                    Layout.maximumHeight: panelHeight

                    studioTheme: paletteTheme
                }
            }

            // ========================================
            // RIGHT ACTION INSPECTOR
            // ========================================

            ActionInspector {
                Layout.preferredWidth: paletteTheme.inspectorWidth
                Layout.minimumWidth: paletteTheme.inspectorWidth
                Layout.maximumWidth: paletteTheme.inspectorWidth

                Layout.fillHeight: true

                studioTheme: paletteTheme

                editingPage: window.editingPage
                selectedSwitch: window.selectedSwitch
            }
        }
    }
}
