# POIDE Deck — Automatic Device Connection and Recovery

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Firmware-v0.4-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Connection-USB_Serial-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Acceptance-38_Passed-2E7D32?style=for-the-badge">

  <p><strong>Persistent USB identification, automatic connection and progressive recovery</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="studio-device.md">Studio Device</a> |
    <a href="studio-settings.md">Application Settings</a> |
    <a href="serial-protocol.md">Serial Protocol</a>
  </p>

</div>

---

## Overview

POIDE Deck Studio provides automatic device connection
and recovery mechanisms designed to reduce manual
interaction with physical device management.

The connection architecture supports:

- Compatible USB device discovery.
- Persistent physical device identification.
- Automatic startup connection.
- Recovery after unexpected disconnection.
- Progressive reconnection intervals.
- Intentional disconnection protection.
- Firmware readiness verification.

These mechanisms extend the existing Studio device
connection architecture without replacing its manual
connection workflow.

## Design Principles

Automatic device management follows several principles:

- Physical device identity takes priority over COM port
  assignment.
- Ambiguous device selection must be avoided.
- Opening a serial port does not establish firmware readiness.
- Device preferences are remembered only after successful
  firmware initialization.
- Intentional user disconnection must be respected.
- Automatic recovery must not interfere with application
  shutdown.
- Connection failures must not terminate Studio.

## Compatible Device Discovery

Studio discovers compatible serial devices through
the existing POIDE Deck Core SerialManager.

Device compatibility is determined using the configured
USB vendor and product identifiers.

The current POIDE Deck hardware uses a Silicon Labs
CP210x USB-to-UART bridge.

| Property | Value |
|---|---|
| USB vendor ID | 10C4 |
| USB product ID | EA60 |
| Serial baud rate | 115200 |

Unrelated serial devices are excluded from automatic
device selection.

Compatible device discovery provides more information
than the available COM port list.

## Serial Device Metadata

The SerialDevice data model represents a discovered
compatible USB serial device.

| Property | Description |
|---|---|
| port | Operating system serial port identifier. |
| vid | USB vendor identifier. |
| pid | USB product identifier. |
| serial_number | USB device serial number, when available. |
| location | USB connection location metadata. |
| description | Operating system device description. |
| identity | Persistent USB device identity. |

The SerialDevice model is implemented as an immutable
Python dataclass.

Discovered devices are deduplicated by serial port
and sorted using their port identifiers.

Windows COM ports are sorted numerically rather than
lexicographically.

For example:

    COM2
    COM5
    COM12

## Persistent USB Device Identity

Windows may assign different COM ports to the same
physical USB device.

Consequently, COM port identifiers are not considered
persistent physical device identities.

Studio derives a persistent identity using the
USB vendor ID, product ID and serial number.

The identity format is:

    VID:PID:SERIAL_NUMBER

For example:

    10C4:EA60:0001

The vendor and product identifiers are represented
using four-digit uppercase hexadecimal values.

The USB serial number is preserved as reported
by the operating system.

### COM Port Reassignment

The same physical device may be discovered using
different COM ports across Windows sessions or USB
connection locations.

| Discovery | Port | Persistent identity |
|---|---|---|
| Initial connection | COM5 | 10C4:EA60:0001 |
| Subsequent connection | COM12 | 10C4:EA60:0001 |

Studio can recognize the persistent identity
independently of the previous COM port assignment.

### Missing Serial Numbers

Some compatible USB devices may not expose a usable
serial number.

In this situation, the persistent identity is empty.

A single compatible device without a serial number
may be selected during automatic startup connection
when no preferred persistent identity is configured.

However, reliable identity-based recovery cannot be
guaranteed for devices without a persistent identity.

### Duplicate Identities

USB serial numbers are not necessarily unique across
all manufactured USB bridges.

Multiple compatible devices may report the same
vendor ID, product ID and serial number.

Studio retains these devices as separate discovered
ports but treats their shared identity as ambiguous.

Automatic selection does not arbitrarily choose between
multiple devices reporting the same preferred identity.

Manual selection remains available.

## Device Preferences

Persistent connection preferences are maintained through
the application settings architecture.

| Preference | Purpose |
|---|---|
| auto_connect | Enables automatic startup connection. |
| auto_reconnect | Enables recovery after unexpected disconnection. |
| preferred_port | Remembers the most recent recognized device port. |
| preferred_device_id | Remembers the persistent USB device identity. |

Automatic connection and automatic reconnection are
independent preferences.

Both are disabled by default.

For additional information about preference storage,
see [Studio Application Settings](studio-settings.md).

## Automatic Device Selection

Automatic connection uses a conservative device
selection strategy.

| Discovery scenario | Expected behavior |
|---|---|
| No compatible devices | No connection requested. |
| Single compatible device without a preferred identity | Device selected. |
| Multiple compatible devices without a preferred identity | Manual selection required. |
| Exactly one matching preferred identity | Matching device selected. |
| Preferred identity found on a different COM port | Matching device selected using its current port. |
| Preferred identity unavailable | No replacement device selected. |
| Multiple devices matching the preferred identity | Automatic selection rejected. |
| Unrelated serial devices | Excluded from compatibility selection. |

A previously remembered device is not silently
substituted with another compatible device.

The preferred COM port does not override an ambiguous
or missing preferred persistent identity.

## Automatic Startup Connection

Automatic connection is coordinated by the
DeviceConnectionService.

During application startup, Studio performs the
following operations:

1. Acquire primary application instance ownership.
2. Initialize application settings.
3. Initialize the Studio controller and runtime.
4. Restore the configured startup profile.
5. Initialize the graphical interface and background
   operation services.
6. Evaluate the automatic connection preference.
7. Discover and select an appropriate compatible device.
8. Request connection through StudioController.
9. Wait for firmware initialization.

The automatic connection request is scheduled through
the Qt event loop after application initialization.

If application settings cannot be loaded or startup
profile recovery fails, automatic startup connection
is skipped.

This prevents unintended action execution using an
unexpected application configuration.

Automatic connection does not require the main
Studio window to be visible.

## Connection Request Workflow

The DeviceConnectionService reuses the existing
StudioController connection interface.

It does not open serial ports directly.

The automatic connection workflow includes:

- Discovering compatible physical devices.
- Evaluating persistent device preferences.
- Selecting an unambiguous device.
- Refreshing the available serial port list.
- Selecting the current device port.
- Requesting connection through the existing controller.

If the device disappears between discovery and
connection preparation, the connection request is
abandoned safely.

Discovery failures, port refresh failures and rejected
connection requests are handled without terminating
the application.

## Serial Connection Lifecycle

The DeviceService manages the underlying serial
communication lifecycle.

| State | Description |
|---|---|
| disconnected | No active serial connection. |
| connecting | Serial connection is being established. |
| connected | Serial communication has been established. |
| disconnecting | Serial communication is being terminated. |

Serial communication is performed by a background
SerialWorker based on QThread.

The worker is responsible for:

- Creating the serial manager.
- Opening the selected communication port.
- Reading incoming serial lines.
- Forwarding incoming data through Qt signals.
- Reporting communication failures.
- Closing the serial connection during termination.

The automatic connection service operates above
this existing communication layer.

It does not create a parallel serial communication
implementation.

## Firmware Readiness

A successful serial port connection does not
necessarily indicate that the physical firmware
is ready to execute actions.

The ESP32 may perform its initialization sequence
after the serial port is opened.

Studio processes firmware events through the existing
POIDE Deck Core protocol parser.

A typical initialization sequence includes:

    [FIRMWARE] 0.4
    [TEST] LED diagnostics
    [PAGE] 1/15
    [SYSTEM] READY

The sequence above is representative of the firmware
initialization lifecycle.

The Ready event confirms that the physical device
has completed its firmware initialization.

The action runtime remains subject to the existing
device readiness synchronization mechanisms.

## Preferred Device Persistence

Device preferences are remembered only after the
firmware reaches the Ready state.

A successful serial port opening alone does not
update the preferred device identity.

Once firmware readiness has been confirmed, the
connection service can persist:

- The current communication port.
- The corresponding persistent USB identity.

For example:

    preferred_port = COM5
    preferred_device_id = 10C4:EA60:0001

If the same physical device is later recognized
on COM12, its preferred port can be updated while
preserving its persistent identity.

This prevents unsuccessful connection attempts
from replacing a previously recognized device.

## Automatic Reconnection

Automatic reconnection provides recovery after an
unexpected loss of serial communication.

It is controlled independently through the
auto_reconnect application preference.

Automatic recovery can operate while Studio is
visible or hidden in the system tray.

Recovery is initiated only when the application
conditions permit automatic reconnection.

The recovery process uses the previously recognized
persistent device identity to locate the expected
physical device.

### Recovery Workflow

1. An unexpected disconnection occurs.
2. The connection service evaluates recovery eligibility.
3. A reconnection attempt is scheduled.
4. Compatible USB devices are discovered again.
5. The preferred persistent identity is evaluated.
6. An unambiguous matching device is selected.
7. A connection request is submitted.
8. Firmware readiness is evaluated.
9. Recovery state is reset after successful initialization.

If the device is unavailable or connection fails,
another recovery attempt may be scheduled.

If Windows assigns a different communication port,
the persistent identity allows the service to locate
the expected device.

## Progressive Retry Scheduling

Reconnection attempts are scheduled using Qt timers.

The retry interval increases progressively after
unsuccessful recovery attempts.

A maximum retry interval limits the growth of
the recovery delay.

Progressive scheduling avoids continuous connection
attempts while the physical device is unavailable.

The recovery process does not use a blocking
retry loop in the graphical interface thread.

Successful firmware readiness resets the recovery
process and its retry progression.

## Intentional Disconnection

Studio distinguishes between unexpected device
disconnection and intentional user disconnection.

When the user explicitly disconnects the device,
automatic reconnection must not immediately reopen
the serial connection.

This protection preserves manual control over the
physical device connection.

A subsequent manual connection restores the device's
eligibility for automatic recovery.

## Recovery Protection

Automatic recovery incorporates safeguards against
unintended device operation.

| Condition | Recovery behavior |
|---|---|
| Automatic reconnection disabled | Recovery remains inactive or is cancelled. |
| Unexpected disconnection | Recovery may be initiated. |
| Intentional disconnection | Automatic recovery is suppressed. |
| Preferred identity unavailable | Connection is not requested. |
| Unrelated compatible device discovered | Device is not substituted. |
| Duplicate preferred identities | Automatic selection is rejected. |
| Connection attempt fails | Another attempt may be scheduled. |
| Firmware reaches Ready | Recovery state is reset. |
| Application shutdown begins | Pending recovery is cancelled. |

Disabling automatic reconnection cancels pending
recovery attempts.

Application shutdown permanently stops the current
connection service lifecycle.

A stopped connection service does not accept
new automatic connection requests.

## Manual Connection Compatibility

Automatic device management does not replace
manual connection operations.

Users retain the ability to:

- Refresh available communication ports.
- Select a compatible serial port.
- Connect a selected device manually.
- Disconnect an active device manually.
- Disable automatic connection.
- Disable automatic reconnection.

Manual connection remains particularly important
when physical device identities are missing or
ambiguous.

## Background Operation

Automatic connection and recovery are independent
of main window visibility.

When Studio operates in the system tray:

- Device discovery remains available.
- Serial communication continues.
- Unexpected disconnections can be detected.
- Automatic recovery can be performed.
- Firmware readiness can be restored.
- Physical action execution can resume.

The system tray reflects the existing device
connection status.

For additional information, see
[Studio Background Operation](studio-background.md).

## Application Shutdown

Automatic connection and recovery must not interfere
with complete application termination.

During shutdown:

- Pending recovery timers are cancelled.
- Further automatic connection requests are rejected.
- Runtime action execution is disabled.
- The background serial worker is terminated.
- The physical communication port is released.

This prevents the recovery service from reopening
a serial port while Studio is terminating.

## Architecture

| Component | Responsibility |
|---|---|
| serial_ports.py | Compatible USB device discovery and persistent identity generation. |
| SerialDevice | Immutable representation of USB serial device metadata. |
| device_connection_service.py | Automatic connection, device persistence and recovery coordination. |
| device_service.py | Background serial communication lifecycle. |
| StudioController | Existing connection interface, device state and runtime coordination. |
| SettingsController | Active connection preferences and persistence. |
| ApplicationSettingsService | Persistent device preference storage. |
| SerialManager | Core serial discovery and communication. |
| EventParser | Core firmware event interpretation. |
| SystemTrayService | Background device status synchronization. |
| main.py | Startup scheduling and application lifecycle integration. |

The automatic device management architecture extends
Studio while preserving the existing responsibilities
of POIDE Deck Core and the physical firmware.

## Validation

### Persistent Device Identification

Device identification validation covered:

- Compatible device filtering.
- Numeric COM port sorting.
- Persistent identity generation.
- Distinct USB serial numbers.
- COM port reassignment.
- Missing USB serial numbers.
- Duplicate USB identities.

Physical device discovery was verified using the
POIDE Deck ESP32 and its CP210x USB-to-UART bridge.

### Automatic Connection

The automatic connection acceptance suite completed
21 successful scenarios.

Coverage included:

- Empty device discovery.
- Single compatible device selection.
- Multiple unknown devices.
- Persistent identity matching.
- COM port reassignment.
- Missing preferred devices.
- Duplicate identities.
- Disabled automatic connection.
- Firmware readiness requirements.
- Device preference persistence.
- Device disappearance during connection preparation.
- Discovery and connection failure handling.

The automated acceptance scenarios did not require
opening physical serial connections.

### Automatic Reconnection

The automatic reconnection acceptance suite completed
17 successful scenarios.

Coverage included:

- Initial recovery state.
- Disabled automatic reconnection.
- Independent connection preferences.
- Unexpected disconnection detection.
- Progressive retry intervals.
- Maximum retry delay.
- Unrelated device rejection.
- Ambiguous identity rejection.
- COM port reassignment.
- Failed recovery attempts.
- Firmware readiness recovery.
- Intentional disconnection protection.
- Manual connection recovery eligibility.
- Pending recovery cancellation.
- Unknown device identity protection.
- Application shutdown protection.

### Permanent Regression Tests

Permanent regression coverage was integrated into
Studio's automated test suite.

Relevant test modules include:

- test_serial_devices.py
- test_device_connection_service.py
- test_application_settings.py
- test_application_settings_service.py
- test_settings_controller.py

### Physical Hardware Validation

Physical validation was performed using the actual
POIDE Deck ESP32 hardware running firmware v0.4.

The implementation successfully demonstrated:

- Automatic connection during Studio startup.
- Firmware initialization and Ready detection.
- Persistent USB identity storage.
- Profile recovery before automatic connection.
- Physical button action execution.
- Background action execution.
- Automatic device recovery.
- Intentional disconnection protection.
- Serial port release during complete shutdown.
- Automatic connection from the installed distribution.

The implementation did not require modifications
to POIDE Deck Core or the device firmware.

## Limitations

Persistent device recognition depends on the USB
metadata reported by the operating system.

The persistent identity identifies the USB serial
device rather than providing cryptographic
authentication of the physical firmware.

Devices reporting duplicate USB identities require
manual selection when their identity is ambiguous.

Devices without a usable USB serial number cannot
provide reliable persistent identity-based recovery.

Automatic reconnection depends on the operating
system detecting the device and making its serial
communication port available.

The connection service does not install USB drivers.

## Related Documentation

- [Studio Overview](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Device Integration](studio-device.md)
- [Studio Application Settings](studio-settings.md)
- [Studio Background Operation](studio-background.md)
- [Studio Runtime](studio-runtime.md)
- [Serial Protocol](serial-protocol.md)
- [Hardware](hardware.md)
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
