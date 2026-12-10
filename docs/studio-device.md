# POIDE Deck Studio - Device and Serial Integration

![POIDE Deck](../assets/branding/banner.jpg)

## 1. Overview

POIDE Deck Studio communicates directly with the physical
POIDE Deck device through the existing USB serial interface.

Studio reuses the serial communication and event parsing
components implemented in Core v0.1.0.

The integration preserves the firmware v0.4 communication
protocol while providing graphical connection management,
live device state and background communication.

## 2. Reference Device

| Property | Value |
| :--- | :--- |
| Reference hardware | Cardboard Edition |
| Microcontroller | ESP32 |
| Reference firmware | v0.4 |
| Communication | USB serial |
| Baud rate | 115200 |
| Programmable switches | 6 |
| Navigation switches | 2 |
| Physical pages | 15 |
| Configurable action identifiers | 90 |
| Binary LED indicators | 4 |

The validated prototype uses a Silicon Labs CP210x
USB-to-UART bridge.

Serial port names are assigned by the host operating system.

COM5 was used during development and physical acceptance,
but it is not a fixed requirement of Studio.

---

## 3. Device Integration Architecture

```mermaid
flowchart TD
    A[ESP32 Device] <-->|USB UART| B[Core SerialManager]
    B <--> C[SerialWorker]
    C --> D[DeviceService]
    D --> E[StudioController]
    E --> F[Core EventParser]
    E --> G[QML Device Indicators]
    E --> H[Runtime Dispatch]
```

The serial worker performs communication outside the
graphical application thread.

The controller interprets the received messages and
coordinates graphical state and runtime dispatch.

### 3.1. Source files

| File | Responsibility |
| :--- | :--- |
| serial_ports.py | Compatible serial port discovery |
| device_service.py | Background serial communication |
| core_bridge.py | Integration of Core communication components |
| controllers/studio_controller.py | Device state and event coordination |
| qml/Main.qml | Main application integration |
| qml/panels/NavigationPanel.qml | Physical device controls and indicators |
| qml/panels/EventLogPanel.qml | Event history presentation |

These files are located under:

    studio/poide_studio/

---

## 4. Serial Port Discovery

Serial port discovery is implemented in:

    studio/poide_studio/serial_ports.py

The discovery function reuses:

    SerialManager.find_candidates()

This preserves the USB compatibility filtering established
in Core instead of introducing an independent list of
supported devices.

### 4.1. Discovery behavior

Studio provides:

- Discovery of compatible serial ports.
- Duplicate port removal.
- Natural port ordering.
- Automatic selection of the first available candidate.
- Manual selection of another available candidate.
- Preservation of valid selection during refresh.
- Selection recovery when a selected port disappears.
- Error reporting when discovery fails.

For example:

```text
Discovered: COM10, COM5, COM2, COM5

Presented:  COM2, COM5, COM10
```

Unrelated serial ports are not automatically presented
as compatible POIDE Deck devices.

### 4.2. Controller interface

| Property or operation | Purpose |
| :--- | :--- |
| serialPorts | Available compatible serial ports |
| selectedSerialPort | Current selected port |
| portDiscoveryError | Discovery failure information |
| refreshSerialPorts() | Refresh available candidates |
| selectSerialPort(port) | Select an available candidate |

The model is exposed reactively to QML.

Reading the discovered port list returns a separate
snapshot rather than exposing the internal mutable list.

### 4.3. Empty discovery

When no compatible device is found:

- The port model is empty.
- The selected serial port is cleared.
- Connection cannot be initiated through an unavailable candidate.

Refreshing the port list does not itself establish
a serial connection.

---

## 5. Connecting the Device

### 5.1. User workflow

1. Connect the physical device through a USB data cable.
2. Refresh the compatible port list.
3. Select the appropriate serial port.
4. Click Connect.
5. Wait for the connection to complete.
6. Wait until the firmware reaches Ready.

Close Core CLI, Arduino Serial Monitor or another serial
application before opening the same port in Studio.

### 5.2. Connection lifecycle

Studio distinguishes the following connection states:

| State | Meaning |
| :--- | :--- |
| disconnected | No active serial connection |
| connecting | Background connection currently being established |
| connected | Serial port has been opened |
| disconnecting | Communication worker is stopping |

```mermaid
stateDiagram-v2
    [*] --> Disconnected
    Disconnected --> Connecting
    Connecting --> Connected: Open successful
    Connecting --> Disconnected: Open failed
    Connecting --> Disconnecting: Stop requested
    Connected --> Disconnecting: Disconnect requested
    Disconnecting --> Disconnected: Worker finished
    Connected --> Disconnected: Communication failure
```

The lifecycle prevents concurrent serial connections
from being created by the same device service.

### 5.3. Connection and readiness

An open serial port does not guarantee that the
firmware is ready to receive physical inputs.

Studio tracks serial connection and firmware readiness
as separate conditions.

Automatic action execution requires both conditions.

---

## 6. Background Serial Service

The device service is implemented in:

    studio/poide_studio/device_service.py

Its principal communication components are:

- SerialWorker.
- DeviceService.

### 6.1. SerialWorker

SerialWorker is implemented using QThread.

Its responsibilities include:

- Constructing the Core serial manager within the worker.
- Opening the requested port.
- Reading received serial lines.
- Emitting received-line notifications.
- Responding to interruption requests.
- Reporting communication failures.
- Releasing the serial manager during cleanup.

The worker does not perform graphical profile editing.

### 6.2. DeviceService

DeviceService coordinates the communication worker
and exposes connection state and notifications.

The service prevents a second connection from being
started while an existing worker remains active.

Disconnect requests initiate controlled worker
interruption instead of directly terminating the thread.

### 6.3. Service notifications

| Signal | Purpose |
| :--- | :--- |
| stateChanged | Connection lifecycle transition |
| lineReceived | Received serial message |
| errorOccurred | Communication failure |

These notifications allow StudioController to update
application state without placing serial reads inside
the graphical event loop.

### 6.4. Dependency injection

The device service supports a serial manager factory.

This permits automated verification using simulated
serial managers rather than requiring physical hardware
for each test.

---

## 7. Structured Serial Events

Studio routes received serial messages through the
existing Core EventParser.

The parser remains responsible for the serial event
format and semantic validation.

The complete communication contract is documented in:

[POIDE Deck Serial Protocol](serial-protocol.md).

### 7.1. Event categories

| Event category | Studio behavior |
| :--- | :--- |
| Firmware | Update firmware version and reset readiness |
| System | Update firmware readiness |
| Page | Update the physical page |
| Action | Process a physical action identifier |
| Diagnostic | Display diagnostic information |
| Invalid | Record validation failure |
| Unknown | Record unrecognized serial content |

Invalid and unknown messages do not trigger configurable
desktop actions.

### 7.2. Example firmware startup

Example messages observed during development:

```text
=== POIDE DECK v0.4 ===
[TEST] Probando LEDs
[LED] Valor 1 | GPIO 4
[LED] Valor 2 | GPIO 22
[LED] Valor 4 | GPIO 23
[LED] Valor 8 | GPIO 13
[PAGE] 01/15 | BIN: 0001
[SYSTEM] READY
```

ESP32 bootloader output may also appear before
the application firmware banner.

Unrecognized bootloader messages are classified
as unknown content.

They do not become valid physical action events.

---

## 8. Firmware State

StudioController exposes the following device properties:

| Property | Meaning |
| :--- | :--- |
| deviceFirmware | Detected firmware version |
| deviceReady | Firmware readiness |
| devicePage | Detected physical navigation page |

The deviceStatusChanged notification allows the graphical
interface to react to changes in these properties.

### 8.1. Initial state

Before firmware state has been received:

- Firmware version is unknown.
- Readiness is false.
- Physical page is represented internally by zero.
- All virtual LED indicators are off.

Page zero represents an unknown or unavailable physical
page, not a valid firmware navigation page.

### 8.2. Firmware detection

A valid FirmwareEvent updates the displayed firmware
version.

A new firmware banner also clears previous readiness
and physical page state.

This prevents Studio from retaining stale device status
across a firmware restart.

### 8.3. Readiness

A valid system event reporting READY establishes
firmware readiness.

The final runtime architecture automatically permits
physical action execution when the device is connected
and firmware-ready.

A separate Enable Actions control is not required.

---

## 9. Physical Page Synchronization

Physical pages range from 1 to 15.

A valid PageEvent updates the controller's physical
page state.

For example:

```text
[PAGE] 05/15 | BIN: 0101
```

Studio updates the device page indication and binary
LED presentation accordingly.

### 9.1. Independent editing state

Studio distinguishes:

| State | Source |
| :--- | :--- |
| Physical page | Firmware navigation events |
| Editing page | Graphical navigation |
| Selected graphical switch | Workspace selection |

Changing the editing page does not change the page
inside the physical device.

Physical NEXT and PREV buttons do not directly execute
configurable desktop actions.

### 9.2. Circular navigation

The reference firmware supports circular navigation:

- NEXT from page 15 returns to page 1.
- PREV from page 1 returns to page 15.

Studio reflects the page reported by the firmware.

---

## 10. Binary LED Synchronization

The physical device represents its current page
using four binary LED weights.

### 10.1. Hardware correspondence

| LED weight | ESP32 GPIO |
| ---: | ---: |
| 1 | 4 |
| 2 | 22 |
| 4 | 23 |
| 8 | 13 |

### 10.2. Graphical presentation

Studio displays the virtual indicators in conventional
binary order:

    LED 8, LED 4, LED 2, LED 1

The graphical order was corrected during physical
acceptance to match the reference device.

### 10.3. Page representation

| Page | Binary | LED 8 | LED 4 | LED 2 | LED 1 |
| ---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0001 | Off | Off | Off | On |
| 2 | 0010 | Off | Off | On | Off |
| 3 | 0011 | Off | Off | On | On |
| 4 | 0100 | Off | On | Off | Off |
| 5 | 0101 | Off | On | Off | On |
| 6 | 0110 | Off | On | On | Off |
| 7 | 0111 | Off | On | On | On |
| 8 | 1000 | On | Off | Off | Off |
| 9 | 1001 | On | Off | Off | On |
| 10 | 1010 | On | Off | On | Off |
| 11 | 1011 | On | Off | On | On |
| 12 | 1100 | On | On | Off | Off |
| 13 | 1101 | On | On | Off | On |
| 14 | 1110 | On | On | On | Off |
| 15 | 1111 | On | On | On | On |

When physical page information becomes unavailable,
all four virtual indicators are turned off.

---

## 11. Physical Action Events

A physical action message includes the action identifier,
page and switch number.

Example:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

The identifier relationship is:

    action_id = (page - 1) * 6 + switch_number

Boundary examples:

| Physical page | Switch | Action ID |
| ---: | ---: | ---: |
| 1 | 1 | 1 |
| 1 | 6 | 6 |
| 2 | 1 | 7 |
| 15 | 1 | 85 |
| 15 | 6 | 90 |

Core EventParser validates the consistency of
received action events.

Studio forwards eligible action events to the
background execution service.

The visual editing page does not determine the
action identifier used during physical execution.

---

## 12. Real-Time Event Log

StudioController maintains a bounded event history
exposed through the eventLog property.

### 12.1. Timestamp format

Each entry is prefixed with local time using:

    HH:MM:SS

Illustrative entries:

```text
14:30:01 [CONNECTION] Connecting | COM5
14:30:02 [CONNECTION] Connected | COM5
14:30:04 [SYSTEM] READY
14:30:10 [ACTION] ID: 01 | PAGE: 1 | SW: 1
14:30:10 [EXECUTION] ID: 01 | SUCCESS
```

The example is abbreviated to illustrate the format.

Actual execution entries may include additional
result and action-type information.

### 12.2. History capacity

The event history is limited to:

    500 entries

When its capacity is exceeded, the oldest entries
are removed.

The property returns an independent list snapshot.

The eventLogChanged notification updates the
graphical event log.

### 12.3. Presentation behavior

The event log:

- Automatically follows newly received entries.
- Preserves history when collapsed.
- Preserves previous entries after reconnection.
- Displays communication and execution feedback.

The event history is an in-memory diagnostic record,
not a persistent profile component.

---

## 13. Disconnection

Studio supports intentional and unexpected disconnection.

### 13.1. Intentional disconnection

A disconnection request stops the serial communication
worker through controlled interruption.

Pending runtime actions are cancelled when the device
becomes unavailable.

The controller resets stale firmware and physical
page information.

### 13.2. Unexpected device removal

If the USB device is removed or communication fails:

- The communication failure is reported.
- The serial worker releases its resources.
- The connection returns to Disconnected.
- Firmware status returns to Unknown.
- Readiness becomes false.
- Virtual LED indicators are cleared.
- New runtime executions are prevented.
- Existing profile assignments remain intact.
- Previously recorded event history is preserved.

An already executing host action is not forcibly
interrupted by pending queue cancellation.

---

## 14. Reconnection and Firmware Restart

### 14.1. Reconnection workflow

1. Reconnect the USB device.
2. Refresh the available serial ports.
3. Select the appropriate port.
4. Click Connect.
5. Wait for firmware readiness.

Successful reconnection does not require creating
or reloading the active profile.

### 14.2. Automatic runtime recovery

When the device reaches Ready again, physical
action execution becomes available automatically.

This behavior must not be confused with automatically
reopening a disconnected serial port.

Serial port reconnection still requires user intervention.

### 14.3. Firmware restart

A new firmware banner invalidates previous readiness
and physical navigation state.

Runtime dispatch remains unavailable until the
firmware reports Ready again.

---

## 15. Controlled Application Shutdown

Studio coordinates serial and runtime service shutdown
when the application is actually quitting.

An unconfirmed application-close request must not
bypass unsaved-profile protection.

Accepted application closure stops background serial
communication and releases the occupied port.

Physical acceptance confirmed that closing Studio
while connected does not leave the application
process active.

---

## 16. Automated Verification

Permanent device integration tests are located in:

    studio/tests/test_device_integration.py

The module contains 36 automated test cases.

### 16.1. Discovery tests

- Port sorting and duplicate removal.
- Initial serial state.
- Empty discovery.
- Invalid port selection.
- Selection preservation.
- Device removal.
- Discovery failure and recovery.

### 16.2. Connection tests

- Connection and disconnection.
- Duplicate connection rejection.
- Connection failure and recovery.
- Unexpected device removal and reconnection.

### 16.3. Protocol state tests

- Physical page synchronization across all 15 pages.
- Firmware restart state reset.
- Structured action events.
- Invalid and unknown event handling.

### 16.4. Event log tests

- Timestamp generation.
- History capacity.
- Snapshot independence.
- History preservation after disconnection.

### 16.5. Lifecycle tests

- Shutdown while connected.

The simulated communication tests do not require
the physical reference device to be connected.

---

## 17. Physical Verification

The maintainer validated device integration using
the actual POIDE Deck v0.4 Cardboard Edition.

Reported checks covered:

- Compatible device discovery.
- USB serial communication.
- Firmware version detection.
- Readiness detection.
- All physical navigation pages.
- Binary LED synchronization.
- Physical action events.
- Independent graphical editing navigation.
- Unexpected USB removal.
- Manual reconnection.
- Automatic runtime availability after readiness.
- Controlled application shutdown.

The final Phase 04 acceptance recorded 21 out of 21
approved physical checks across the complete application.

The final Studio regression recorded 338 passing tests.

---

## 18. Device Integration Limitations

- Automatic serial port reconnection is not implemented.
- Device discovery does not authenticate physical devices.
- The validated protocol remains the firmware v0.4 protocol.
- Graphical page navigation does not control the firmware page.
- Serial communication does not provide device authentication
  or message encryption.
- The event log is bounded and maintained in memory.
- Long-duration serial performance has not been formally measured.
- Windows 11 is the formally validated desktop platform.

## 19. Related Documentation

- [Studio README](../studio/README.md)
- [Studio User Guide](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Interface](studio-interface.md)
- [Studio Profiles](studio-profiles.md)
- [Hardware Documentation](hardware.md)
- [Firmware Documentation](firmware.md)
- [Serial Protocol](serial-protocol.md)
- [Testing and Quality Assurance](testing.md)

---

**POIDE - Building technology. Sharing knowledge.**
