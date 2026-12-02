
# POIDE Deck — Serial Protocol

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Serial-115200_Baud-E5BA99?style=for-the-badge">

  <p><strong>Hardware and software communication reference</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="../core/README.md">Core Documentation</a> |
    <a href="hardware.md">Hardware</a> |
    <a href="firmware.md">Firmware</a>
  </p>

</div>

---

## 1. Overview

POIDE Deck separates physical input detection from
desktop automation.

The ESP32 sends human-readable events over a USB
serial connection.

POIDE Deck Core receives these events, converts them
into structured Python objects, validates their contents
and executes the actions configured by the user.

The firmware does not need to know which applications,
keyboard shortcuts or websites are associated with
individual action identifiers.

The current firmware implements outbound messages only.

It does not read host commands, acknowledge messages
or implement a communication handshake.

| Property | Value |
| :--- | :--- |
| Reference firmware | v0.4 — Cardboard Edition |
| Desktop implementation | POIDE Deck Core v0.1.0 |
| Protocol status | Experimental |
| Communication direction | ESP32 to host |
| Available pages | 15 |
| Action switches per page | 6 |
| Available action identifiers | 90 |

The serial protocol remained unchanged throughout
Phase 03 — POIDE Deck Core.

The firmware version does not constitute a separately
negotiated protocol version.

---

## 2. Connection Settings

| Parameter | Value |
| :--- | :--- |
| Transport | USB Serial |
| Baud rate | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Firmware message encoding | ASCII-compatible text |
| Core decoding | UTF-8 |
| Framing | LF; CRLF also supported |
| Direction | ESP32 to host |
| Core read timeout | 0 seconds |
| Core idle polling delay | 10 ms |

The communication settings are commonly represented as:

```text
115200 baud, 8N1
```

The firmware uses the Arduino serial defaults.

Core implements the corresponding communication
settings through PySerial.

Port names depend on the host operating system
and connected hardware.

COM5 was used during development but is not a
fixed requirement.

---

## 3. Device Detection

The reference Cardboard Edition uses a Silicon Labs
CP210x USB-to-UART bridge.

| Identifier | Value |
| :--- | :--- |
| USB-to-UART bridge | Silicon Labs CP210x |
| Vendor ID (VID) | `0x10C4` |
| Product ID (PID) | `0xEA60` |
| Reference development port | COM5 |

POIDE Deck Core uses VID and PID matching to
identify supported serial candidates.

### Detection behavior

- If exactly one supported candidate is detected,
  Core selects its port automatically.
- If multiple supported candidates are detected,
  Core provides interactive port selection.
- If no supported candidate is detected, Core cannot
  establish an automatically selected connection.
- Users can specify a serial port manually.

Example:

```powershell
python main.py --demo --port COM5
```

Execute this command from the `core/` directory.

VID and PID matching does not authenticate the
device or guarantee that it is running POIDE Deck
firmware.

Other ESP32 development boards may use different
USB-to-UART bridges and require manual port selection.

---

## 4. Message Framing

Firmware messages are transmitted as individual
human-readable text lines.

Each message is terminated by a line ending.

Core uses LF as the message delimiter and supports
CRLF through subsequent text normalization.

A serial read does not necessarily contain one
complete message.

For example, the following message:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

May arrive in multiple fragments:

```text
[ACTION] ID:
 01 | PAGE: 1
 | SW: 1
```

Alternatively, a single serial read may contain
multiple complete messages.

The host must assemble received bytes before
interpreting their contents.

Incomplete messages must not be treated as
complete protocol events.

---

## 5. Message Reference

| Message | Meaning |
| :--- | :--- |
| `=== POIDE DECK v0.4 ===` | Firmware startup banner |
| `[TEST] Probando LEDs` | Startup LED test begins |
| `[LED] Valor 1 \| GPIO 4` | LED test diagnostic |
| `[PAGE] 01/15 \| BIN: 0001` | Current page and binary representation |
| `[SYSTEM] READY` | Firmware initialization complete |
| `[NAV] PREV` | Previous page selected |
| `[NAV] NEXT` | Next page selected |
| `[ACTION] ID: 01 \| PAGE: 1 \| SW: 1` | Action switch pressed |

The Spanish diagnostic strings are preserved exactly
as emitted by firmware v0.4.

These messages represent physical events and device
information, not executable commands.

---

## 6. Startup Sequence

The firmware performs an initialization sequence
before beginning normal switch scanning.

Expected output:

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

A leading blank line precedes the startup banner.

The firmware tests each LED individually for
500 ms.

After the individual tests, all four LEDs are
illuminated for 1000 ms.

The initial page is then restored to page 1.

Normal button scanning begins after firmware
setup completes.

### Startup behavior on the host

Opening the serial port may reset certain ESP32
development boards.

This behavior may be associated with the board's
DTR and RTS circuitry.

Additional bootloader messages may appear before
the POIDE Deck startup banner.

Core does not require the complete startup
sequence to be received before processing valid
action events.

The startup banner and READY message are
informational.

They do not constitute authentication or a
required communication handshake.

---

## 7. Action Events

Action messages are generated when one of the six
physical action switches is pressed.

General format:

```text
[ACTION] ID: XX | PAGE: P | SW: S
```

Examples:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 06 | PAGE: 1 | SW: 6
[ACTION] ID: 07 | PAGE: 2 | SW: 1
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

### Field definitions

| Field | Range | Firmware format |
| :--- | :--- | :--- |
| ID | 1–90 | Two decimal digits |
| PAGE | 1–15 | Decimal, not zero-padded |
| SW | 1–6 | One decimal digit |

### Identifier calculation

```text
Action ID = (Page - 1) * 6 + SW
```

The action identifier must correspond to both
the page and physical switch contained in the
same message.

### Complete action identifier mapping

| Page | SW1 | SW2 | SW3 | SW4 | SW5 | SW6 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 01 | 02 | 03 | 04 | 05 | 06 |
| 2 | 07 | 08 | 09 | 10 | 11 | 12 |
| 3 | 13 | 14 | 15 | 16 | 17 | 18 |
| 4 | 19 | 20 | 21 | 22 | 23 | 24 |
| 5 | 25 | 26 | 27 | 28 | 29 | 30 |
| 6 | 31 | 32 | 33 | 34 | 35 | 36 |
| 7 | 37 | 38 | 39 | 40 | 41 | 42 |
| 8 | 43 | 44 | 45 | 46 | 47 | 48 |
| 9 | 49 | 50 | 51 | 52 | 53 | 54 |
| 10 | 55 | 56 | 57 | 58 | 59 | 60 |
| 11 | 61 | 62 | 63 | 64 | 65 | 66 |
| 12 | 67 | 68 | 69 | 70 | 71 | 72 |
| 13 | 73 | 74 | 75 | 76 | 77 | 78 |
| 14 | 79 | 80 | 81 | 82 | 83 | 84 |
| 15 | 85 | 86 | 87 | 88 | 89 | 90 |

Each identifier represents a configurable action slot.

The identifier itself does not specify which
software action should be executed.

### Switch behavior

An action event is emitted when an action switch
transitions to a stable LOW state after the
30 ms debounce interval.

Holding an action switch does not generate
automatic repetitions.

Release events are not transmitted.

The switch must be released before another
press can generate a new action event.

---

## 8. Navigation Events

Navigation is controlled by two dedicated switches.

| Switch | Function | Message |
| :--- | :--- | :--- |
| SW7 | Previous page | `[NAV] PREV` |
| SW8 | Next page | `[NAV] NEXT` |

Navigation is circular.

Moving backward from page 1 selects page 15.

Moving forward from page 15 selects page 1.

Each navigation message is followed by a page
message containing the new page and its binary
representation.

Example:

```text
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
[NAV] NEXT
[PAGE] 01/15 | BIN: 0001
```

Navigation events do not directly trigger desktop
automation actions.

The navigation switches are not included in
the 90 configurable action slots.

---

## 9. Page Events

Page messages report the active navigation page.

General format:

```text
[PAGE] PP/15 | BIN: BBBB
```

Examples:

```text
[PAGE] 01/15 | BIN: 0001
[PAGE] 08/15 | BIN: 1000
[PAGE] 15/15 | BIN: 1111
```

### Field definitions

| Field | Requirement |
| :--- | :--- |
| Current page | Two decimal digits |
| Total pages | 15 |
| Binary value | Exactly four binary digits |
| Bit order | Most significant bit first |

### Binary representation

| Page | Binary | Active LED weights |
| ---: | :---: | :--- |
| 1 | `0001` | 1 |
| 2 | `0010` | 2 |
| 3 | `0011` | 2, 1 |
| 4 | `0100` | 4 |
| 5 | `0101` | 4, 1 |
| 6 | `0110` | 4, 2 |
| 7 | `0111` | 4, 2, 1 |
| 8 | `1000` | 8 |
| 9 | `1001` | 8, 1 |
| 10 | `1010` | 8, 2 |
| 11 | `1011` | 8, 2, 1 |
| 12 | `1100` | 8, 4 |
| 13 | `1101` | 8, 4, 1 |
| 14 | `1110` | 8, 4, 2 |
| 15 | `1111` | 8, 4, 2, 1 |

Page 0 and the binary representation `0000`
are not used for normal navigation.

The binary value must mathematically correspond
to the decimal page number.

Page events provide navigation information.

Core currently logs these events but does not
maintain an independent active-page state machine.

---

## 10. System, Firmware and Diagnostic Events

### 10.1. Firmware identification

```text
=== POIDE DECK v0.4 ===
```

The startup banner identifies the firmware version.

Core extracts the version from recognized banners
using two numeric version components separated
by a period.

Example structured representation:

```python
FirmwareEvent(version="0.4")
```

Recognition of a version string does not imply
that its firmware version is supported.

Automatic compatibility negotiation is not
currently implemented.

### 10.2. System status

```text
[SYSTEM] READY
```

Indicates that firmware initialization has
completed.

READY is the system status recognized by
the current parser.

Example structured representation:

```python
SystemEvent(status="READY")
```

### 10.3. Diagnostic messages

```text
[TEST] Probando LEDs
[LED] Valor 1 | GPIO 4
[LED] Valor 2 | GPIO 22
[LED] Valor 4 | GPIO 23
[LED] Valor 8 | GPIO 13
```

The current parser recognizes TEST and LED
diagnostic categories.

Their textual contents are preserved.

The host does not interpret diagnostic messages
as executable commands.

Diagnostic message recognition does not constitute
verification of electrical conditions or confirmation
that a physical LED is operating correctly.

---

## 11. Host Implementation

<img align="right" src="../assets/mascot/developer.png"
     width="170" alt="POIDE software developer">

POIDE Deck Core implements serial reception,
structured event parsing and action execution
as independent components.

The firmware remains responsible for detecting
physical input and managing navigation.

The desktop software remains responsible for
interpreting events and executing user-configured
actions.

<br clear="all">

### Communication architecture

```mermaid
flowchart TD
    A[Physical Switch] --> B[ESP32 Firmware]
    B --> C[USB Serial]
    C --> D[SerialManager]
    D --> E[EventParser]
    E --> F[PoideCore]

    F --> G{Event Type}
    G -->|ActionEvent| H[ActionEngine]
    G -->|Other recognized events| I[INFO Logging]
    G -->|InvalidEvent| J[WARNING Logging]
    G -->|UnknownEvent| K[DEBUG Logging]

    L[JSON Configuration] --> M[ConfigManager]
    M --> F
    F -->|Apply bindings| H

    H --> N[Registered Action]
    N --> O[ActionResult]
    O --> P[Execution Logging]
```

### Component responsibilities

| Component | Responsibility |
| :--- | :--- |
| `SerialManager` | Detect devices and receive serial messages |
| `EventParser` | Interpret and validate decoded messages |
| `DeckEvent` | Represent structured events |
| `PoideCore` | Coordinate application lifecycle and event handling |
| `ActionEngine` | Resolve and execute configured actions |
| `ConfigManager` | Load and validate persistent configurations |

The corresponding implementation is available in:

```text
core/poide_core/
```

---

## 12. SerialManager

Source file:

[`core/poide_core/serial_manager.py`](../core/poide_core/serial_manager.py)

SerialManager provides the transport layer
between the ESP32 and POIDE Deck Core.

It uses PySerial for device enumeration
and serial communication.

### Public interface

| Method or property | Responsibility |
| :--- | :--- |
| `list_devices()` | Enumerate available serial ports |
| `find_candidates()` | Identify supported serial candidates |
| `connect()` | Establish a serial connection |
| `read_line()` | Receive and assemble complete messages |
| `is_connected` | Report the local connection state |
| `disconnect()` | Close the connection and clear buffered data |

### Non-blocking reception

The serial connection uses a read timeout
of zero seconds.

Available bytes are accumulated in a persistent
buffer.

Complete messages are extracted using LF
as the delimiter.

Remaining data is retained for subsequent
read operations.

Decoded messages use UTF-8 with replacement
handling for invalid byte sequences.

Surrounding whitespace is removed during
message normalization.

### Receive buffer

| Property | Value |
| :--- | :--- |
| Internal buffer representation | Bytearray |
| Reference buffer threshold | 4096 bytes |
| Message delimiter | LF |
| Text decoding | UTF-8 |
| Read mode | Non-blocking |

The implementation includes basic overflow
protection for incomplete buffered messages.

However, the current threshold does not establish
a strict maximum length for every complete
newline-terminated message.

The mechanism is not a comprehensive resource
exhaustion protection system.

### Idle polling

When no complete message is available, the
Core listening loop waits approximately 10 ms
before continuing.

This delay reduces unnecessary CPU activity
during idle periods.

It does not represent a guaranteed end-to-end
event processing latency.

### Connection state

The `is_connected` property represents the
local state of the serial connection.

It does not guarantee that the physical device
is still connected or responsive.

---

## 13. Event Models

Source file:

[`core/poide_core/events.py`](../core/poide_core/events.py)

POIDE Deck Core converts recognized serial
messages into structured Python objects.

Eight event models are currently implemented.

| Event model | Attributes |
| :--- | :--- |
| `ActionEvent` | action_id, page, switch |
| `NavigationEvent` | direction |
| `PageEvent` | page, total_pages, binary |
| `SystemEvent` | status |
| `FirmwareEvent` | version |
| `DiagnosticEvent` | category, message |
| `UnknownEvent` | raw |
| `InvalidEvent` | raw, reason |

Additional types include:

- `EventType`: enumeration of event categories.
- `NavigationDirection`: enumeration of NEXT and PREV.
- `DeckEvent`: union of the eight event models.

Each event exposes a `type` property identifying
its category.

### Event immutability

Event models use Python dataclasses with:

```python
@dataclass(frozen=True)
```

This prevents ordinary reassignment of event
attributes after construction.

Immutability improves predictability between
components.

However, dataclass construction does not
automatically validate all field types or
semantic relationships.

Events constructed directly in Python can still
contain invalid data.

For this reason, ActionEngine performs additional
defensive validation before executing an action.

---

## 14. EventParser

Source file:

[`core/poide_core/event_parser.py`](../core/poide_core/event_parser.py)

EventParser is responsible for interpreting
complete decoded serial messages.

Its public parsing interface is:

```python
parse(message: str) -> DeckEvent
```

### Parsing procedure

1. Normalize surrounding whitespace.
2. Identify the message category.
3. Match the corresponding message format.
4. Validate syntax.
5. Validate semantic relationships where applicable.
6. Return a structured event.

The parser uses precompiled regular expressions
and complete-message matching.

It is independent of the serial connection
and does not execute operating system actions.

### Event classification

| Classification | Meaning |
| :--- | :--- |
| Recognized and valid | Message satisfies the supported format and validation rules |
| Invalid | Recognized category contains malformed or inconsistent data |
| Unknown | Message does not correspond to a recognized protocol category |

Malformed messages belonging to recognized
categories produce `InvalidEvent` objects.

Unrecognized messages produce `UnknownEvent`
objects.

These classifications allow the receiver to handle
unexpected input without treating it as an action.

### Stateless operation

EventParser does not maintain navigation state.

It validates individual messages independently.

For example, an action event containing page 15
can be accepted even when the immediately preceding
page message referred to page 1.

The parser verifies the internal consistency of
each event, not the temporal consistency of the
entire event sequence.

---

## 15. Protocol Validation

### 15.1. Action validation

The parser verifies that:

- The action identifier contains two decimal digits.
- The action identifier is between 1 and 90.
- The page is between 1 and 15.
- The switch is between 1 and 6.
- The action identifier matches the page and switch.

The firmware emits unpadded page numbers in
ACTION messages.

For receiver compatibility, EventParser also accepts
one- or two-digit page fields, including a leading zero.

Valid firmware message:

```text
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

Valid receiver-compatible representation:

```text
[ACTION] ID: 01 | PAGE: 01 | SW: 1
```

Invalid examples:

```text
[ACTION] ID: 00 | PAGE: 1 | SW: 1
[ACTION] ID: 91 | PAGE: 15 | SW: 6
[ACTION] ID: 01 | PAGE: 0 | SW: 1
[ACTION] ID: 01 | PAGE: 16 | SW: 1
[ACTION] ID: 01 | PAGE: 1 | SW: 7
[ACTION] ID: 90 | PAGE: 1 | SW: 1
```

The final example contains individually plausible
field values but fails their mathematical
relationship.

### 15.2. Page validation

The parser verifies that:

- The current page contains two decimal digits.
- The current page is between 1 and 15.
- The total page count is exactly 15.
- The binary representation contains four bits.
- The binary value matches the current page.

Valid:

```text
[PAGE] 15/15 | BIN: 1111
```

Invalid:

```text
[PAGE] 00/15 | BIN: 0000
[PAGE] 16/15 | BIN: 1111
[PAGE] 01/16 | BIN: 0001
[PAGE] 15/15 | BIN: 0001
[PAGE] 01/15 | BIN: 001
```

### 15.3. Navigation validation

Supported messages:

```text
[NAV] NEXT
[NAV] PREV
```

Other navigation directions are not supported.

Example invalid message:

```text
[NAV] LEFT
```

### 15.4. System validation

The supported system state is:

```text
[SYSTEM] READY
```

Other system states are not defined by the current
firmware protocol.

### 15.5. Firmware banner validation

The recognized banner includes a numeric version
with two components.

Example:

```text
=== POIDE DECK v0.4 ===
```

A valid banner format does not guarantee
compatibility with the identified firmware.

### 15.6. Diagnostic validation

TEST and LED messages are recognized as
diagnostic events.

Their textual content is not semantically
interpreted as hardware instructions.

### 15.7. Unknown messages

ESP32 bootloader output and unrelated text
may be received through the serial connection.

Example:

```text
rst:0x1 (POWERON_RESET)
```

Such messages are classified as unknown when
they do not match a supported protocol category.

Unknown messages do not trigger actions.

---

## 16. Using the Actual Python Parser

The earlier illustrative reference parser has
been superseded by the functional EventParser
implementation introduced during Phase 03.

Developers should use the existing Core parser
rather than maintain a separate interpretation
of the protocol.

The following examples assume that the Python
environment is configured and the working
directory is `core/`.

### 16.1. Parse a valid action

```python
from poide_core.event_parser import EventParser

parser = EventParser()

event = parser.parse(
    "[ACTION] ID: 01 | PAGE: 1 | SW: 1"
)

print(event)
```

Expected output:

```text
ActionEvent(action_id=1, page=1, switch=1)
```

### 16.2. Parse a page event

```python
event = parser.parse(
    "[PAGE] 15/15 | BIN: 1111"
)

print(event)
```

Expected output:

```text
PageEvent(page=15, total_pages=15, binary='1111')
```

### 16.3. Validate an inconsistent action

```python
from poide_core.events import InvalidEvent

event = parser.parse(
    "[ACTION] ID: 90 | PAGE: 1 | SW: 1"
)

assert isinstance(event, InvalidEvent)

print(event.reason)
```

The parser rejects the event because the
action identifier does not correspond to
the supplied page and switch.

### 16.4. Handle unknown messages

```python
from poide_core.events import UnknownEvent

event = parser.parse(
    "rst:0x1 (POWERON_RESET)"
)

assert isinstance(event, UnknownEvent)

print(event.raw)
```

### 16.5. Dispatch events by type

```python
from poide_core.event_parser import EventParser
from poide_core.events import (
    ActionEvent,
    InvalidEvent,
    UnknownEvent,
)

parser = EventParser()

messages = [
    "[ACTION] ID: 01 | PAGE: 1 | SW: 1",
    "[PAGE] 15/15 | BIN: 1111",
    "[ACTION] ID: 90 | PAGE: 1 | SW: 1",
    "Unknown serial message",
]

for message in messages:
    event = parser.parse(message)

    if isinstance(event, ActionEvent):
        print("Valid action:", event.action_id)

    elif isinstance(event, InvalidEvent):
        print("Invalid message:", event.reason)

    elif isinstance(event, UnknownEvent):
        print("Unknown message:", event.raw)

    else:
        print("Recognized event:", event)
```

These examples use the actual parser implementation.

They do not open a serial connection or execute
desktop actions.

---

## 17. Event Handling in PoideCore

PoideCore coordinates serial reception,
event interpretation and action execution.

During normal operation:

1. SerialManager provides a complete message.
2. EventParser converts it into a structured event.
3. PoideCore receives the event.
4. PoideCore classifies and logs the event.
5. Valid ActionEvent objects are passed to ActionEngine.
6. ActionEngine validates and executes the assigned action.
7. The execution result is logged.

### Logging behavior

| Event classification | Logging level |
| :--- | :--- |
| Recognized and valid | INFO |
| Invalid | WARNING |
| Unknown | DEBUG |

Unknown events normally remain hidden under
the default INFO logging configuration.

Example recognized event:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
```

Example page event:

```text
[INFO] [EVENT:PAGE] PageEvent(page=15, total_pages=15, binary='1111')
```

Example invalid message:

```text
[WARNING] [INVALID] ...
```

The exact warning text depends on the detected
validation error.

### Execution eligibility

| Event model | Triggers action execution |
| :--- | :---: |
| ActionEvent | Yes, subject to validation and assignment |
| NavigationEvent | No |
| PageEvent | No |
| SystemEvent | No |
| FirmwareEvent | No |
| DiagnosticEvent | No |
| UnknownEvent | No |
| InvalidEvent | No |

Only valid action events are eligible to
trigger configured desktop behaviors.

---

## 18. Integration with ActionEngine

ActionEngine receives structured ActionEvent
objects rather than raw serial commands.

The engine performs defensive validation
before resolving an action assignment.

The firmware supplies:

- Action identifier.
- Navigation page.
- Physical switch number.

The configuration supplies:

- Registered action type.
- Action-specific parameters.

The serial message does not directly supply
application paths, keyboard combinations,
URLs or executable instructions.

### Example assignment

A physical event:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
```

Can be associated with the following
configuration binding:

```json
{
    "action_id": 1,
    "action_type": "keyboard.hotkey",
    "parameters": {
        "keys": ["ctrl", "c"]
    }
}
```

Changing the binding to:

```json
{
    "action_id": 1,
    "action_type": "debug.log",
    "parameters": {
        "message": "POIDE Deck is alive!"
    }
}
```

Changes its desktop behavior without
modifying the serial protocol.

### Execution results

| Status | Meaning |
| :--- | :--- |
| SUCCESS | Action completed without raising an exception |
| UNASSIGNED | No action is assigned to the identifier |
| UNKNOWN_ACTION | Required implementation is not registered |
| INVALID_PARAMETERS | Action parameters failed validation |
| EXECUTION_ERROR | Unexpected validation or execution error |
| INVALID_EVENT | Event is not a valid action event |

Example successful execution:

```text
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Example unassigned action:

```text
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

An unassigned action is a normal condition.

A successful execution result does not guarantee
that every external operating system effect
was completed successfully.

### Configuration startup behavior

Core loads and applies the selected configuration
before establishing serial communication.

An invalid configuration prevents normal startup.

Loading or applying a configuration does not
execute any of its assigned actions.

---

## 19. Complete Event Pipeline Example

The diagnostic demonstration provides a safe
way to verify the communication pipeline.

From the `core/` directory:

```powershell
python main.py --demo
```

Or specify the serial port manually:

```powershell
python main.py --demo --port COM5
```

Example startup output:

```text
[INFO] Demo actions configured
[INFO] POIDE Deck Core v0.1.0 initialized
[INFO] Connected to COM5 at 115200 baud
[INFO] Listening for serial events
```

Example structured startup events:

```text
[INFO] [EVENT:FIRMWARE] FirmwareEvent(version='0.4')
[INFO] [EVENT:PAGE] PageEvent(page=1, total_pages=15, binary='0001')
[INFO] [EVENT:SYSTEM] SystemEvent(status='READY')
```

Additional diagnostic events may also appear.

### Assigned action

Press SW1 on page 1:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=1, page=1, switch=1)
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

### Unassigned action

Press SW3 on page 1:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=3, page=1, switch=3)
[INFO] [EXECUTION] ID: 03 | UNASSIGNED
```

### Navigation

Press SW7 from page 1 to navigate
to page 15.

The navigation and page events are logged,
but no desktop action is executed.

### Final action identifier

Press SW6 on page 15:

```text
[INFO] [EVENT:ACTION] ActionEvent(action_id=90, page=15, switch=6)
[INFO] [DEBUG ACTION] POIDE Deck is alive!
[INFO] [EXECUTION] ID: 90 | SUCCESS | debug.log
```

This demonstrates the complete communication
and execution path without launching
external applications or sending keyboard input.

---

## 20. Connection Lifecycle and Recovery

### 20.1. Normal connection

Core selects or receives a serial port,
establishes the connection and begins
processing incoming messages.

The serial connection remains open during
normal operation.

### 20.2. Controlled shutdown

Press Ctrl+C in the terminal running Core.

KeyboardInterrupt is handled by the
application entry point.

Core closes its serial connection and
finalizes execution.

Example output:

```text
[INFO] Shutdown requested
[INFO] Serial connection closed
[INFO] POIDE Deck Core stopped
```

### 20.3. Physical disconnection

Disconnecting the ESP32 while Core is running
may cause a serial communication exception.

During development on Windows, a physical
disconnection produced a ClearCommError
associated with PermissionError 13.

This error was observed in the specific
development environment.

Its exact representation may vary between
systems, drivers and serial devices.

Core handles serial communication errors
through its application-level exception
handling and cleanup mechanisms.

### 20.4. Reconnection

Automatic reconnection is not implemented
in Core v0.1.0.

To recover from a physical disconnection:

1. Stop Core if it is still running.
2. Reconnect the USB data cable.
3. Verify the available serial port.
4. Start a new Core session.

Example:

```powershell
python main.py --demo
```

If the device receives a different port
name, update the manual port argument.

A new connection does not recover or replay
events that may have been lost during
the previous session.

---

## 21. Automated Validation

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="POIDE testing and debugging">

The serial transport and event interpretation
layers were validated during the first
milestones of Phase 03.

The implementation was tested using pytest
and simulated serial communication.

Physical hardware acceptance testing was
performed separately by the project maintainer.

<br clear="all">

### Dedicated automated test suites

| Test file | Cases |
| :--- | ---: |
| `test_serial_manager.py` | 15 |
| `test_event_parser.py` | 145 |
| `test_event_integration.py` | 5 |
| **Total** | **165** |

The complete Phase 03 test suite includes
additional communication and event processing
checks through the action and configuration
integration tests.

### SerialManager test coverage areas

- Initial connection state.
- Device enumeration and candidate detection.
- Serial connection establishment.
- Disconnection and cleanup.
- Non-blocking message reception.
- Fragmented message assembly.
- Multiple messages.
- Basic receive buffer overflow protection.

### EventParser test distribution

| Category | Cases |
| :--- | ---: |
| Valid action events | 90 |
| Invalid action events | 10 |
| Valid page events | 15 |
| Invalid page events | 6 |
| Navigation events | 6 |
| System events | 2 |
| Firmware events | 2 |
| Diagnostic events | 6 |
| Unknown messages | 5 |
| Additional parser behavior | 3 |
| **Total** | **145** |

All 90 valid action identifier combinations
were tested.

All 15 valid binary page representations
were tested.

### Event integration tests

Five additional tests validate:

- Logging of recognized events.
- Logging of invalid events.
- Logging of unknown events.
- Filtering unknown events under INFO logging.
- Integrated serial reception and event processing.

### Running the dedicated suites

From the `core/` directory:

```powershell
python -m pip install -r requirements-dev.txt
```

Run the serial transport tests:

```powershell
python -m pytest tests/test_serial_manager.py -q
```

Run the parser tests:

```powershell
python -m pytest tests/test_event_parser.py -q
```

Run the event integration tests:

```powershell
python -m pytest tests/test_event_integration.py -q
```

Run all three dedicated suites:

```powershell
python -m pytest tests/test_serial_manager.py tests/test_event_parser.py tests/test_event_integration.py -q
```

The expected number of cases across these
three suites is 165.

### Complete regression

```powershell
python -m pytest -q
```

Recorded final Phase 03 result:

```text
680 passed in 1.49s
```

Validation environment:

- Windows 11.
- Python 3.11.9.
- Core v0.1.0.
- Reference firmware v0.4.

Validation date: November 30, 2026.

No formal percentage of code coverage has
been measured.

---

## 22. Physical Hardware Validation

The communication and event processing layers
were validated using the original Cardboard
Edition prototype.

| Milestone | Acceptance checks passed |
| :--- | ---: |
| 03.02 — Serial device communication | 9/9 |
| 03.03 — Event parsing and validation | 11/11 |
| 03.04 — Action execution engine | 13/13 |
| 03.05 — Built-in keyboard shortcuts | 19/19 |
| 03.06 — Application and browser launchers | 20/20 |
| 03.07 — Persistent JSON configuration | 25/25 |

These figures represent separate milestone
acceptance sessions.

Some scenarios were deliberately repeated
during multiple milestones.

They should not be interpreted as unique,
non-overlapping hardware test cases.

Validation included:

- Automatic device detection.
- Manual serial port selection.
- Startup event reception.
- Action identifier interpretation.
- Navigation in both directions.
- Circular page navigation.
- Binary LED indication.
- Assigned and unassigned action handling.
- Controlled shutdown.
- Physical disconnection.
- Recovery through a new application session.

The physical results were reported by
the project maintainer.

They do not represent independent hardware
or software certification.

---

## 23. Verification Checklist

The following checklist is intended for
developers reproducing the hardware and
communication implementation.

### Firmware verification

- [ ] Open Serial Monitor at 115200 baud.
- [ ] Reset the ESP32.
- [ ] Verify the firmware startup banner.
- [ ] Verify the LED test diagnostics.
- [ ] Verify the READY message.
- [ ] Verify the initial page representation.
- [ ] Press SW1 on page 1 and verify ID 01.
- [ ] Press SW6 on page 15 and verify ID 90.
- [ ] Verify navigation wraparound in both directions.
- [ ] Hold an action switch and verify no automatic repeats.
- [ ] Release a switch and verify no release event is emitted.
- [ ] Verify that binary page values match the LED indicators.

### Core verification

- [ ] Close Arduino Serial Monitor.
- [ ] Start Core using the diagnostic demonstration.
- [ ] Verify automatic or manual device selection.
- [ ] Verify recognized firmware and system events.
- [ ] Verify action event interpretation.
- [ ] Verify successful assigned action execution.
- [ ] Verify normal handling of unassigned actions.
- [ ] Verify that navigation does not execute actions.
- [ ] Verify controlled shutdown using Ctrl+C.
- [ ] Verify reconnection through a new session.

### Parser verification

- [ ] Parse a valid action event.
- [ ] Reject a mathematically inconsistent action event.
- [ ] Reject an invalid action identifier.
- [ ] Parse a valid page event.
- [ ] Reject an incorrect binary representation.
- [ ] Recognize NEXT and PREV navigation events.
- [ ] Recognize firmware and diagnostic messages.
- [ ] Classify unrelated text as UnknownEvent.

These checkboxes are reproduction instructions,
not pre-completed validation records.

---

## 24. Troubleshooting

| Symptom | Suggested check |
| :--- | :--- |
| Device not detected | USB data cable, serial drivers and device VID/PID |
| Automatic detection fails | Specify the serial port manually |
| Access denied | Close Serial Monitor and other serial applications |
| Unreadable serial output | Verify 115200 baud and the selected port |
| Startup messages missing | Reset the device if necessary |
| Additional bootloader messages | Normal on some ESP32 startup sequences |
| Invalid action event | Verify identifier, page and switch consistency |
| Invalid page event | Verify the decimal and binary page values |
| Unknown messages not displayed | Default logging level is INFO |
| Action is unassigned | Verify the active JSON configuration |
| No desktop effect | Inspect the configured action and execution result |
| Configuration prevents startup | Correct the JSON or use the diagnostic demo |
| Device disconnected | Reconnect and restart Core |

When diagnosing communication issues, begin
with the diagnostic demonstration:

```powershell
python main.py --demo
```

This mode ignores the default configuration
and does not execute keyboard or application
launcher actions.

It allows the serial communication pipeline
to be evaluated independently of personal
action assignments.

---

## 25. Security Considerations

The serial protocol is intended to communicate
physical input events.

It does not implement a remote command
execution interface.

Core interprets recognized messages through
structured validation and resolves actions
through explicitly registered implementations
and user-configured bindings.

The firmware cannot directly supply arbitrary
application commands through the defined
ACTION message format.

However, an untrusted serial device capable
of producing valid action messages could
trigger actions already configured on the host.

The current protocol does not authenticate
the sender.

### Recommended practices

- Connect only trusted devices.
- Review configurations before loading them.
- Use trusted executable paths.
- Test keyboard actions in controlled applications.
- Avoid unnecessary administrative privileges.
- Keep PyAutoGUI's failsafe mechanism enabled.
- Review logs before sharing them publicly.
- Stop Core before modifying hardware connections.

Protocol validation reduces malformed input
handling risks but does not establish a
comprehensive security boundary.

Core does not implement an action execution
sandbox.

---

## 26. Current Limitations

### 26.1. Firmware protocol

Firmware v0.4 uses an experimental,
human-readable communication protocol.

It does not implement:

- Checksums or message integrity verification.
- Sequence numbers.
- Message acknowledgments.
- Message retransmission.
- Unique device authentication.
- Host command reception.
- Bidirectional application communication.
- Communication handshakes.
- Protocol version negotiation.
- Explicit switch release events.
- Periodic heartbeat messages.

The startup banner identifies the firmware
version but is not a negotiated protocol version.

### 26.2. Host serial implementation

The current SerialManager implementation
has the following limitations:

- VID/PID matching identifies candidates,
  not authenticated POIDE Deck devices.
- Interactive selection between multiple candidates
  has not been validated with multiple physical Decks.
- No automatic reconnection.
- No guaranteed detection of an unresponsive
  but still open serial connection.
- Basic receive buffer overflow protection
  rather than a strict complete-message size limit.
- Limited resynchronization after buffer overflow.
- Potential loss of events during disconnection
  or device initialization.

### 26.3. Event processing

The current parser and event handling
implementation does not provide:

- Temporal validation between consecutive events.
- Independent host-side navigation state tracking.
- Firmware compatibility enforcement.
- Semantic interpretation of diagnostic contents.
- Authentication or authorization of individual events.
- Event deduplication or replay protection.

InvalidEvent and UnknownEvent retain the
normalized message, not necessarily the exact
original byte sequence.

### 26.4. Execution behavior

Action processing is synchronous.

Long-running actions may temporarily delay
the processing of subsequent serial events.

No formal latency, throughput or stress
benchmarks have been performed.

The communication implementation has been
validated on Windows 11.

Linux and macOS compatibility have not
been established.

---

## 27. Protocol Evolution

Future protocol changes should preserve the
separation between hardware input detection
and desktop action execution.

When modifying the protocol, developers should:

1. Document the proposed message format.
2. Define the expected field types and ranges.
3. Define semantic validation requirements.
4. Evaluate compatibility with existing firmware
   and desktop software.
5. Update the corresponding event models.
6. Update EventParser where necessary.
7. Add automated validation and integration tests.
8. Perform physical hardware acceptance testing.
9. Update the protocol documentation.

Changes to desktop action types do not
necessarily require changes to the serial protocol.

For example, adding another keyboard action
or application behavior can be implemented
entirely within the desktop software.

The current protocol remains unchanged from
firmware v0.4.

---

## 28. Related Documentation

| Document | Purpose |
| :--- | :--- |
| [Main Project](../README.md) | Project overview and roadmap |
| [POIDE Deck Core](../core/README.md) | Desktop software reference |
| [Getting Started](getting-started.md) | Hardware and software installation |
| [Hardware Documentation](hardware.md) | Components and GPIO assignments |
| [Firmware Documentation](firmware.md) | ESP32 firmware implementation |
| [Changelog](../CHANGELOG.md) | Project development history |
| [AI Usage Declaration](../AI-USAGE.md) | AI-assisted development transparency |
| [Project Licensing](../LICENSING.md) | Licensing scope and conditions |

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Building technology. Sharing knowledge.</strong></p>

  <sub>Designed and developed in Colombia.</sub>

</div>
