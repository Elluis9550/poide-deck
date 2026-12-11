# POIDE Deck — Studio Background Operation

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Background-Supported-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/System_Tray-Native-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Acceptance-21_Passed-2E7D32?style=for-the-badge">

  <p><strong>System tray integration, background execution and application lifecycle</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="studio.md">Studio Overview</a> |
    <a href="studio-architecture.md">Studio Architecture</a>
  </p>

</div>

---

## Overview

POIDE Deck Studio supports background operation on Windows,
allowing the physical POIDE Deck device to execute configured
actions without keeping the main application window visible.

Background operation separates application visibility from
the device connection and action execution lifecycle.

Closing or hiding the main window does not necessarily
terminate the application.

## System Tray Integration

Studio integrates with the native Windows notification area
through Qt's QSystemTrayIcon.

The system tray provides:

- Application identification through the POIDE Deck icon.
- Device connection status feedback.
- Main window restoration.
- Explicit application termination.

The tray remains available while Studio operates in the
background.

## Window Lifecycle

Studio distinguishes between window visibility and
application termination.

| Operation | Behavior |
|---|---|
| Minimize | Minimizes the window to the taskbar. |
| Close | Hides the window when background operation is available. |
| Open Studio | Restores the existing main window. |
| Tray icon double-click | Restores the main window. |
| Exit | Requests complete application termination. |

When restoring the window, Studio preserves its previous
normal or maximized state.

Background operation is enabled only when a compatible
system tray is available.

If the system tray is unavailable, Studio retains normal
window closing behavior.

## Background Action Execution

While the main window is hidden:

- Serial communication remains active.
- Firmware events continue to be processed.
- Device page information remains synchronized.
- The active profile remains loaded.
- Physical button assignments remain available.
- The action runtime continues executing configured actions.
- Device connection status remains synchronized with the
  system tray.

Hiding the window does not disconnect the physical device
or deactivate the action runtime.

Action execution remains subject to the existing runtime
and device readiness requirements.

## Background Startup

Studio supports starting directly in the system tray
through its application preferences.

When background startup is enabled and the system tray
is available, the main window remains hidden during startup.

Profile recovery and automatic device connection continue
to operate independently of window visibility.

When the system tray is unavailable, Studio displays its
main window to prevent inaccessible background operation.

## Single Instance Protection

Only one POIDE Deck Studio instance is permitted per user
within the supported application environment.

Single instance protection uses:

- QLockFile for primary instance ownership.
- QLocalServer for local instance communication.
- QLocalSocket for activation requests.

When another Studio process is launched, it forwards an
activation request to the existing primary instance.

The existing instance restores its main window, and the
secondary process terminates without creating another
active Studio session.

This prevents competing serial connections and duplicated
action execution runtimes.

The same instance protection is used during source,
standalone and installed execution.

## Unsaved Profile Protection

Hiding Studio does not discard unsaved profile changes.

Explicit application termination respects the existing
profile operation protection mechanisms.

When the active profile contains unsaved modifications,
Studio allows the user to:

- Save the modifications before exiting.
- Discard the modifications and exit.
- Cancel application termination.

When saving requires a destination, the existing Save As
workflow remains available.

Cancelling a required save operation also prevents
unintentional application termination.

## Application Shutdown

Complete application termination performs an orderly
shutdown of the active services.

The shutdown process includes:

- Disabling runtime action execution.
- Cancelling pending automatic reconnection operations.
- Terminating background serial communication.
- Releasing the serial port.
- Shutting down the action runtime.
- Removing the system tray icon.
- Releasing single instance resources.

Closing the main window for background operation does not
trigger this shutdown sequence.

## Architecture

The background operation architecture is implemented
within POIDE Deck Studio.

| Component | Responsibility |
|---|---|
| main.py | Application initialization and service coordination. |
| Main.qml | Window lifecycle and protected close operations. |
| SystemTrayService | Native tray integration and status synchronization. |
| SingleInstanceService | Primary instance ownership and activation forwarding. |
| StudioController | Device and runtime lifecycle coordination. |
| DeviceService | Background serial communication. |
| DeviceConnectionService | Automatic connection and reconnection coordination. |

The implementation does not require modifications to
POIDE Deck Core or the device firmware.

## Validation

Background operation was validated through automated
regression testing and manual Windows acceptance testing.

The original background operation implementation completed:

- 53 additional automated checks.
- 391 successful Studio tests.
- 680 successful Core tests.
- 21 successful manual acceptance checks.

Subsequent integration testing verified background
operation together with persistent preferences, automatic
device connection, automatic reconnection, Windows startup
and packaged application execution.

Background operation was also verified in standalone and
installed Windows distributions.

## Related Documentation

- [Studio Overview](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Runtime](studio-runtime.md)
- [Studio Device Integration](studio-device.md)
- [Studio Profiles](studio-profiles.md)
- [Testing](testing.md)
- [Troubleshooting](troubleshooting.md)

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
