# POIDE Deck — Studio Application Settings

<div align="center">

  <img src="../assets/branding/banner.jpg"
       width="100%"
       alt="POIDE Deck">

  <img src="https://img.shields.io/badge/Studio-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Settings-JSON-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Schema-v1-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio_Tests-683_Passed-2E7D32?style=for-the-badge">

  <p><strong>Persistent preferences, startup configuration and session recovery</strong></p>

  <p>
    <a href="../README.md">Main Project</a> |
    <a href="studio.md">Studio Overview</a> |
    <a href="studio-architecture.md">Studio Architecture</a> |
    <a href="studio-background.md">Background Operation</a>
  </p>

</div>

---

## Overview

POIDE Deck Studio provides persistent application settings
that allow users to configure startup behavior, device
connection preferences and profile recovery.

Application settings are maintained independently from
user profiles and device firmware configuration.

Preferences remain available across application restarts,
Windows sessions and supported application distributions.

## Settings Interface

Application preferences are accessible through the
Settings button located in the Studio toolbar.

The Settings dialog organizes preferences into three
functional categories:

- Application startup.
- Device connection.
- Startup profile.

The dialog also displays information about the preferred
physical device.

Settings are edited using a temporary configuration
snapshot before being applied.

| Operation | Behavior |
|---|---|
| Save | Validates and persists modified preferences. |
| Cancel | Discards unapplied modifications. |
| Restore Defaults | Restores the default values in the editing session. |

Application preferences are not modified merely by
opening the Settings dialog.

Concurrent profile operations are prevented while
the settings interface is active.

## Settings Storage

Studio stores application preferences in a dedicated
user-specific application data directory.

On Windows, the settings file is located at:

    %LOCALAPPDATA%\POIDE\POIDE Deck Studio\settings.json

The application data directory is resolved through
Qt's platform-specific standard paths.

This location is independent of:

- The repository directory.
- The current working directory.
- The standalone distribution directory.
- The Windows installation directory.
- User profile storage locations.

Application settings are shared between supported source,
standalone and installed executions within the same
Windows user environment.

## Settings Schema

Application settings use a versioned JSON schema.

The current schema version is 1.

| Property | Type | Default |
|---|---|---|
| schema_version | Integer | 1 |
| start_with_windows | Boolean | false |
| start_in_background | Boolean | false |
| auto_connect | Boolean | false |
| auto_reconnect | Boolean | false |
| preferred_port | String | Empty |
| preferred_device_id | String | Empty |
| profile_mode | String | empty |
| default_profile_path | String | Empty |
| last_profile_path | String | Empty |

The schema is represented internally by an immutable
ApplicationSettings data model.

Updates produce a new validated settings snapshot instead
of modifying the existing object directly.

### Default Configuration

    {
        "schema_version": 1,
        "start_with_windows": false,
        "start_in_background": false,
        "auto_connect": false,
        "auto_reconnect": false,
        "preferred_port": "",
        "preferred_device_id": "",
        "profile_mode": "empty",
        "default_profile_path": "",
        "last_profile_path": ""
    }

## Application Startup Preferences

### Start with Windows

The start_with_windows preference controls whether
POIDE Deck Studio starts automatically when the
current Windows user signs in.

Windows startup integration is implemented through
a per-user registry entry located at:

    HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run

The registration entry is named:

    POIDE Deck Studio

Administrative privileges are not required for the
application's per-user startup registration.

### Start in Background

The start_in_background preference allows Studio to
initialize directly in the system tray without displaying
the main application window.

This preference is independent of Windows startup
registration.

Studio can therefore start in the background when launched
manually or automatically.

Background startup requires an available system tray.

If the system tray is unavailable, Studio displays its
main window instead.

For additional information, see
[Studio Background Operation](studio-background.md).

## Windows Startup Integration

The WindowsStartupService coordinates operating system
startup registration.

The startup command depends on the application
execution environment.

| Execution environment | Startup command |
|---|---|
| Source development | pythonw.exe with the Studio entry point. |
| Standalone distribution | Packaged Studio executable. |
| Installed distribution | Installed Studio executable. |

Source execution uses pythonw.exe to avoid opening
an additional console window during startup.

Executable and script paths are handled independently
of the current working directory.

Disabling Windows startup removes the corresponding
registry entry.

Availability of Windows startup integration is exposed
to the Settings interface.

Unsupported platforms are handled without modifying
the corresponding preference.

## Startup Registration Consistency

The SettingsController coordinates application settings
persistence with Windows startup registration.

When the Windows startup preference changes:

1. The existing registration state is inspected.
2. The requested registry modification is performed.
3. The updated application settings are persisted.
4. The active settings snapshot is replaced.

If registry modification fails, the settings update
is rejected.

If settings persistence fails after registry modification,
the controller attempts to restore the previous
registration state.

Rollback failures are reported explicitly.

Changes to unrelated application preferences do not
modify Windows startup registration.

Restoring persistent application defaults also removes
an enabled Windows startup registration when required.

## Device Connection Preferences

### Automatic Connection

The auto_connect preference allows Studio to attempt
a connection to a compatible physical device during
application initialization.

Automatic connection uses the stored device identity
when available.

Connection requests are performed after startup profile
recovery and application initialization.

### Automatic Reconnection

The auto_reconnect preference enables recovery after
an unexpected device disconnection.

Automatic reconnection is independent of automatic
startup connection.

Disabling automatic connection does not implicitly
disable automatic reconnection.

Intentional device disconnection is respected.

### Preferred Port

The preferred_port property records the most recent
successfully recognized device communication port.

Example:

    COM5

Windows may assign a different COM port to the same
physical USB device.

Consequently, a preferred port is not considered a
persistent physical device identifier.

### Preferred Device Identity

The preferred_device_id property stores a persistent
USB identity derived from the device metadata.

The identity follows this format:

    VID:PID:SERIAL_NUMBER

Example:

    10C4:EA60:0001

A persistent identity allows Studio to recognize a
previously used device after COM port reassignment.

Devices without a USB serial number do not receive
a persistent identity.

Ambiguous identities are handled conservatively to
avoid connecting to an unintended device.

Device preferences are remembered only after the
firmware reaches the Ready state.

## Startup Profile Preferences

The profile_mode property determines which profile
Studio attempts to recover during application startup.

| Mode | Behavior |
|---|---|
| empty | Starts without recovering a saved profile. |
| last | Restores the most recently remembered profile, when available. |
| default | Restores the explicitly selected default profile. |

### Default Profile

The default_profile_path property stores the absolute
path of the profile selected by the user.

The Settings dialog provides a native file selection
interface for choosing an existing JSON profile.

Profile path selection validates:

- Local file URLs.
- Absolute filesystem paths.
- Existing files.
- JSON file extensions.

Selecting a profile file does not modify its contents
or immediately persist application preferences.

Profile content validation occurs through the existing
profile loading system.

### Last Profile

The last_profile_path property records the most recently
remembered successfully opened or saved profile.

The SessionService monitors profile changes and only
remembers profiles associated with an existing profile
file and a clean editing state.

Unsaved profile changes are not recorded as a
recoverable profile state.

Startup recovery does not overwrite the remembered
last profile merely by restoring a configured profile.

## Startup Recovery

Studio evaluates the configured profile mode during
application initialization.

The SessionService is responsible for recovering
the selected startup profile.

Recovery includes:

- Resolving the configured profile path.
- Checking that the path is absolute.
- Checking that the target file exists.
- Opening the profile through StudioController.
- Reporting unsuccessful recovery operations.

Invalid or unavailable startup profiles are handled
without terminating the application.

Automatic startup connection is skipped when the
required startup recovery fails or application settings
could not be loaded successfully.

This prevents automatic device operation with an
unexpected profile configuration.

## Settings Validation

Application settings are validated before persistence.

Validation covers:

- Supported schema versions.
- Expected property types.
- Supported startup profile modes.
- Valid string values.
- Unexpected configuration properties.
- Invalid JSON documents.
- Duplicate JSON properties.

Boolean preferences are required to contain actual
Boolean values.

The schema version cannot be modified through the
SettingsController partial update interface.

Missing properties in compatible settings documents
are initialized using their default values.

This permits previously stored configuration files
to remain compatible with newly introduced preferences.

## Persistence and Error Handling

ApplicationSettingsService manages settings loading
and persistence.

Settings are serialized using JSON and UTF-8 encoding.

Persistence uses temporary files and atomic
replacement to reduce the risk of incomplete writes.

When persistence fails:

- The active settings snapshot remains unchanged.
- The failure is reported to the controller.
- Temporary persistence resources are cleaned up.
- Existing recoverable configuration is preserved.

Invalid or corrupted settings files are not silently
overwritten during loading.

Studio reports configuration errors instead of
automatically replacing user data.

## Architecture

| Component | Responsibility |
|---|---|
| application_paths.py | Resolves user-specific application data paths. |
| application_settings.py | Defines the immutable settings model and validation rules. |
| application_settings_service.py | Loads and persists application settings. |
| settings_controller.py | Coordinates preferences, validation and QML integration. |
| session_service.py | Handles startup profile recovery and profile history. |
| windows_startup_service.py | Manages Windows startup registration. |
| device_connection_service.py | Applies automatic connection and reconnection preferences. |
| serial_ports.py | Discovers compatible devices and persistent USB identities. |
| SettingsDialog.qml | Provides the graphical settings interface. |
| StudioToolbar.qml | Provides access to application preferences. |
| Main.qml | Coordinates settings access and protected operations. |
| main.py | Coordinates settings initialization and startup services. |

The settings architecture is implemented within
POIDE Deck Studio.

POIDE Deck Core and the device firmware do not depend
on application preference storage.

## Separation from User Profiles

Application settings and user profiles serve different
purposes.

| Application settings | User profiles |
|---|---|
| Application startup behavior. | Physical button assignments. |
| Connection preferences. | Action configurations. |
| Preferred device identity. | Page-specific assignments. |
| Startup profile selection. | User-defined profile contents. |
| Stored in application data. | Stored in user-selected files. |

Changing application preferences does not modify
user profile contents.

Opening or saving a profile does not modify unrelated
application preferences.

## Distribution Compatibility

Persistent application settings are supported across
the following execution environments:

- Source development.
- Standalone Windows distribution.
- Installed Windows distribution.

Application preferences and personal profiles remain
independent of application installation files.

The Windows installer preserves existing user settings
and migrates an existing Windows startup registration
to the installed executable.

Uninstallation preserves application settings and
personal profile files.

## Validation

Application settings were validated through automated
tests and manual Windows acceptance testing.

Validation covered:

- Application data directory resolution.
- Default settings initialization.
- Settings schema validation.
- Backward compatibility.
- Atomic persistence.
- Settings persistence failures.
- Windows registry integration.
- Startup registration rollback.
- Startup profile recovery.
- Native profile selection.
- Persistent USB device identification.
- Automatic connection and reconnection preferences.
- Graphical settings operations.

The application settings implementation milestone
completed the following regression results:

| Test suite | Passed |
|---|---:|
| Studio | 683 |
| Core | 680 |
| Total | 1363 |

The implementation was subsequently validated during
standalone packaging, Windows installation and clean
Windows Sandbox execution.

No changes to POIDE Deck Core or device firmware
were required.

## Related Documentation

- [Studio Overview](studio.md)
- [Studio Architecture](studio-architecture.md)
- [Studio Background Operation](studio-background.md)
- [Studio Device Integration](studio-device.md)
- [Studio Profiles](studio-profiles.md)
- [Studio Runtime](studio-runtime.md)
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
