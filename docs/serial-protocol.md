# POIDE Deck — Serial Protocol

> Firmware v0.4 · Experimental protocol · POIDE

[Back to README](../README.md) | [Hardware documentation](hardware.md)

## 1. Overview

POIDE Deck separates physical input detection from desktop automation. The ESP32 sends human-readable events over USB serial. POIDE Deck Core is planned to consume these events and execute user-configured actions.

The current firmware implements outbound messages only. It does not read host commands, acknowledge messages, or implement a handshake.

## 2. Connection settings

| Parameter | Value |
| --- | --- |
| Transport | USB serial |
| Baud rate | 115200 |
| Data bits | 8 |
| Parity | None |
| Stop bits | 1 |
| Encoding | ASCII for current messages |
| Framing | LF; receivers should also accept CRLF |
| Direction | ESP32 to host |

The 8N1 settings follow the Arduino serial defaults. Port names depend on the host operating system.

## 3. Message reference

| Message | Meaning |
| --- | --- |
| `=== POIDE DECK v0.4 ===` | Startup banner |
| `[TEST] Probando LEDs` | Startup LED test begins |
| `[LED] Valor 1 \| GPIO 4` | LED test diagnostic |
| `[PAGE] 01/15 \| BIN: 0001` | Current page and binary representation |
| `[SYSTEM] READY` | Initialization complete |
| `[NAV] PREV` | Previous page selected |
| `[NAV] NEXT` | Next page selected |
| `[ACTION] ID: 01 \| PAGE: 1 \| SW: 1` | Action button pressed |

The Spanish diagnostic strings are preserved exactly as emitted by firmware v0.4.

### Startup sequence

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

A leading blank line precedes the banner. Each LED is tested for 500 ms, followed by a 1000 ms all-LED test. The initial page is 1. Button scanning begins after setup completes.

### Action events

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

| Field | Range | Format |
| --- | --- | --- |
| ID | 1–90 | Two decimal digits |
| PAGE | 1–15 | Decimal, not zero-padded |
| SW | 1–6 | Decimal |

```text
Action ID = (Page - 1) × 6 + SW
```

An action is emitted when a button transitions to a stable LOW state after the 30 ms debounce interval. Holding a button does not generate automatic repeats. Release events are not transmitted.

### Navigation events

SW7 selects the previous page; SW8 selects the next page. Navigation wraps around at pages 1 and 15. Each navigation message is followed by a page message.

```text
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
[NAV] NEXT
[PAGE] 01/15 | BIN: 0001
```

The page number in PAGE messages is zero-padded to two digits. BIN contains four bits, most significant first. Page 0 is not used.

## 4. Host implementation guidelines

These are proposed receiver requirements, not implemented firmware features.

- Buffer incoming bytes until LF and remove an optional trailing CR.
- Ignore blank lines and safely handle unknown or malformed messages.
- Validate action ID, page and switch ranges and their mathematical consistency.
- Validate page binary representation against the decimal page.
- Use PAGE messages to update displayed navigation state, not to execute actions.
- Use ACTION messages to trigger only explicitly configured actions.
- Do not execute arbitrary commands received over serial.
- Handle disconnection and reconnection without assuming a startup banner will always be received.
- Opening a serial port may reset some ESP32 development boards; allow initialization time.
- Use a bounded receive buffer and avoid processing incomplete lines as complete events.

### Reference parser (Python)

```python
import re

ACTION = re.compile(r"\[ACTION\] ID: ([0-9]{2}) \| PAGE: ([0-9]{1,2}) \| SW: ([1-6])")
PAGE = re.compile(r"\[PAGE\] ([0-9]{2})/15 \| BIN: ([01]{4})")


def parse_line(line):
    line = line.rstrip("\r\n")
    match = ACTION.fullmatch(line)
    if match:
        action_id, page, switch = map(int, match.groups())
        if 1 <= page <= 15 and 1 <= action_id <= 90:
            if action_id == (page - 1) * 6 + switch:
                return {"type": "action", "id": action_id,
                        "page": page, "switch": switch}
        return None

    match = PAGE.fullmatch(line)
    if match:
        page = int(match[1])
        if 1 <= page <= 15 and int(match[2], 2) == page:
            return {"type": "page", "page": page}
        return None

    if line in ("[NAV] PREV", "[NAV] NEXT"):
        return {"type": "navigation", "direction": line.split()[1]}
    if line == "[SYSTEM] READY":
        return {"type": "ready"}
    return None
```

This illustrative parser expects complete decoded lines. It is not the desktop core and does not open a serial port or execute actions.

## 5. Verification checklist

- [ ] Open the serial monitor at 115200 baud and reset the device.
- [ ] Verify the startup diagnostics and READY message.
- [ ] Press SW1 on page 1 and verify action ID 01.
- [ ] Press SW6 on page 15 and verify action ID 90.
- [ ] Verify navigation wraparound in both directions.
- [ ] Hold an action button and verify no automatic repeats.
- [ ] Release a button and verify no release event is emitted.
- [ ] Verify the binary page value matches the LED indicators.

## 6. Current limitations

Firmware v0.4 uses an experimental, human-readable protocol. It does not implement checksums, sequence numbers, acknowledgments, device identification, command reception, or protocol negotiation. The startup banner identifies the firmware version but is not a negotiated protocol version. Future protocol changes should be documented before the desktop core depends on them.

---

**POIDE — Building technology. Sharing knowledge.**
