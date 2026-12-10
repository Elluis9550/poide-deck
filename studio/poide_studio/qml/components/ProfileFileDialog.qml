import QtQuick
import QtQuick.Dialogs

FileDialog {
    id: dialog

    objectName: "profileFileDialog"

    // ========================================
    // OPERATION STATE
    // ========================================

    property string operation: ""

    readonly property bool operationPending:
        operation !== ""

    readonly property bool saveMode:
        operation === "saveAs"

    signal fileSelected(
        string operation,
        url fileUrl
    )

    signal selectionCancelled(
        string operation
    )

    // ========================================
    // FILE DIALOG CONFIGURATION
    // ========================================

    nameFilters: [
        "POIDE Deck profiles (*.json)"
    ]

    defaultSuffix: "json"

    rejectLabel: "Cancel"

    fileMode: FileDialog.OpenFile

    // ========================================
    // OPERATION VALIDATION
    // ========================================

    function isSupportedOperation(value) {
        return value === "open"
            || value === "saveAs"
    }

    // ========================================
    // DIALOG PREPARATION
    // ========================================

    function prepareFor(
        requestedOperation,
        folderUrl,
        suggestedFile
    ) {
        if (!isSupportedOperation(requestedOperation)) {
            return false
        }

        if (visible || operationPending) {
            return false
        }

        operation = requestedOperation

        switch (operation) {
        case "open":
            title = "Open POIDE Deck Profile"
            acceptLabel = "Open"
            break

        case "saveAs":
            title = "Save POIDE Deck Profile As"
            acceptLabel = "Save"
            break

        }

        fileMode = saveMode
            ? FileDialog.SaveFile
            : FileDialog.OpenFile

        // Overwrite authorization will be managed by
        // Studio's profile operation workflow.

        options = saveMode
            ? FileDialog.DontConfirmOverwrite
            : 0

        // Save dialogs permit an empty destination.
        // OpenFile mode requires an existing selected file,
        // so do not assign an invalid empty URL to it.
        // Native read dialogs may retain their last selection,
        // but only explicit acceptance emits a new selection.

        if (saveMode) {
            selectedFile = ""
        }

        // Use an explicit starting directory when provided.

        if (folderUrl && folderUrl.toString() !== "") {
            currentFolder = folderUrl
        }

        // Suggest a destination for save or export operations.

        if (
            saveMode
            && suggestedFile
            && suggestedFile.toString() !== ""
        ) {
            selectedFile = suggestedFile
        }

        return true
    }

    // ========================================
    // PUBLIC OPEN INTERFACE
    // ========================================

    function openFor(
        requestedOperation,
        folderUrl,
        suggestedFile
    ) {
        const prepared = prepareFor(
            requestedOperation,
            folderUrl,
            suggestedFile
        )

        if (!prepared) {
            return false
        }

        open()

        return true
    }

    // ========================================
    // SELECTION COMPLETION
    // ========================================

    function completeSelection(fileUrl) {
        if (!operationPending) {
            return false
        }

        if (!fileUrl || fileUrl.toString() === "") {
            cancelSelection()

            return false
        }

        const completedOperation = operation

        operation = ""

        fileSelected(
            completedOperation,
            fileUrl
        )

        return true
    }

    // ========================================
    // CANCELLATION
    // ========================================

    function cancelSelection() {
        if (!operationPending) {
            return false
        }

        const cancelledOperation = operation

        operation = ""

        selectionCancelled(
            cancelledOperation
        )

        return true
    }

    // ========================================
    // NATIVE DIALOG EVENTS
    // ========================================

    onAccepted: {
        completeSelection(
            selectedFile
        )
    }

    onRejected: {
        cancelSelection()
    }
}