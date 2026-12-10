
import QtQuick

QtObject {
    id: coordinator

    objectName: "profileOperationCoordinator"

    // ========================================
    // INTERNAL STATE
    // ========================================

    // Replace the complete request on every transition
    // so observers receive a coherent state snapshot.

    property var _request: null

    // ========================================
    // PUBLIC READ-ONLY STATE
    // ========================================

    readonly property bool pending:
        _request !== null

    readonly property string phase:
        pending ? _request.phase : "idle"

    readonly property string operation:
        pending ? _request.operation : ""

    readonly property string target:
        pending ? _request.target : ""

    readonly property bool discardAuthorized:
        pending && _request.discardAuthorized

    readonly property bool awaitingDecision:
        phase === "awaitingDecision"

    readonly property bool awaitingSave:
        phase === "awaitingSave"

    readonly property bool ready:
        phase === "ready"

    readonly property bool executing:
        phase === "executing"

    // ========================================
    // OPERATION VALIDATION
    // ========================================

    function isSupportedOperation(value) {
        return value === "new"
            || value === "open"
            || value === "close"
    }

    function isSupportedDecision(value) {
        return value === "save"
            || value === "discard"
            || value === "cancel"
    }

    // ========================================
    // TARGET VALIDATION
    // ========================================

    function normalizeTarget(
        requestedOperation,
        requestedTarget
    ) {
        if (typeof requestedTarget !== "string") {
            return null
        }

        switch (requestedOperation) {
        case "new":
            const name = requestedTarget.trim()

            return name.length > 0
                ? name
                : null

        case "open":
            // Preserve the original URL representation.
            // File validation remains Core's responsibility.

            return requestedTarget.trim().length > 0
                ? requestedTarget
                : null

        case "close":
            return requestedTarget === ""
                ? ""
                : null

        default:
            return null
        }
    }

    // ========================================
    // STATE TRANSITIONS
    // ========================================

    function _transition(
        nextPhase,
        allowDiscard
    ) {
        if (!pending) {
            return false
        }

        _request = {
            operation: operation,
            target: target,
            phase: nextPhase,
            discardAuthorized: allowDiscard
        }

        return true
    }

    // ========================================
    // REGISTER PENDING OPERATION
    // ========================================

    function begin(
        requestedOperation,
        requestedTarget
    ) {
        if (pending) {
            return false
        }

        if (
            !isSupportedOperation(
                requestedOperation
            )
        ) {
            return false
        }

        const normalizedTarget = normalizeTarget(
            requestedOperation,
            requestedTarget
        )

        if (normalizedTarget === null) {
            return false
        }

        _request = {
            operation: requestedOperation,
            target: normalizedTarget,
            phase: "awaitingDecision",
            discardAuthorized: false
        }

        return true
    }

    // ========================================
    // PROCESS USER DECISION
    // ========================================

    function choose(
        requestedOperation,
        decision
    ) {
        if (!awaitingDecision) {
            return false
        }

        if (requestedOperation !== operation) {
            return false
        }

        if (!isSupportedDecision(decision)) {
            return false
        }

        switch (decision) {
        case "save":
            return _transition(
                "awaitingSave",
                false
            )

        case "discard":
            return _transition(
                "ready",
                true
            )

        case "cancel":
            return abort()

        default:
            return false
        }
    }

    // ========================================
    // SAVE COMPLETION
    // ========================================

    function saveSucceeded() {
        if (!awaitingSave) {
            return false
        }

        return _transition(
            "ready",
            false
        )
    }

    // ========================================
    // CONSUME AUTHORIZED OPERATION
    // ========================================

    function takeReadyOperation() {
        if (!ready) {
            return null
        }

        const request = {
            operation: operation,
            target: target,
            discardAuthorized: discardAuthorized
        }

        _transition(
            "executing",
            discardAuthorized
        )

        return request
    }

    // ========================================
    // OPERATION COMPLETION
    // ========================================

    function finish() {
        if (!executing) {
            return false
        }

        _request = null

        return true
    }

    // ========================================
    // SAFE CANCELLATION
    // ========================================

    function abort() {
        if (!pending || executing) {
            return false
        }

        _request = null

        return true
    }
}
