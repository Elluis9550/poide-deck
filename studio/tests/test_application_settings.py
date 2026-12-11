"""Tests for the immutable application settings model."""

from dataclasses import asdict, replace, FrozenInstanceError

import pytest

from poide_studio.application_settings import ApplicationSettings


def test_default_settings():
    settings = ApplicationSettings()

    assert settings.schema_version == 1

    assert settings.start_with_windows is False
    assert settings.start_in_background is False
    assert settings.auto_connect is False
    assert settings.auto_reconnect is False

    assert settings.preferred_port == ""
    assert settings.preferred_device_id == ""

    assert settings.profile_mode == "empty"
    assert settings.default_profile_path == ""
    assert settings.last_profile_path == ""


@pytest.mark.parametrize(
    "field",
    [
        "start_with_windows",
        "start_in_background",
        "auto_connect",
        "auto_reconnect",
    ],
)
@pytest.mark.parametrize("value", [True, False])
def test_valid_boolean_preferences(field, value):
    settings = ApplicationSettings(**{field: value})

    assert getattr(settings, field) is value


@pytest.mark.parametrize(
    "field",
    [
        "start_with_windows",
        "start_in_background",
        "auto_connect",
        "auto_reconnect",
    ],
)
@pytest.mark.parametrize(
    "value",
    [None, 0, 1, "true", "false"],
)
def test_invalid_boolean_preferences(field, value):
    with pytest.raises(ValueError):
        ApplicationSettings(**{field: value})


@pytest.mark.parametrize(
    "value",
    [True, False, 0, 2, -1, "1", None],
)
def test_invalid_schema_versions(value):
    with pytest.raises(ValueError):
        ApplicationSettings(schema_version=value)


@pytest.mark.parametrize(
    "mode",
    ["empty", "last", "default"],
)
def test_valid_profile_modes(mode):
    values = {"profile_mode": mode}

    if mode == "default":
        values["default_profile_path"] = r"C:\Profiles\Default.json"

    settings = ApplicationSettings(**values)

    assert settings.profile_mode == mode


@pytest.mark.parametrize(
    "mode",
    ["invalid", "", "DEFAULT", None, 1],
)
def test_invalid_profile_modes(mode):
    with pytest.raises(ValueError):
        ApplicationSettings(profile_mode=mode)


def test_default_profile_requires_path():
    with pytest.raises(ValueError):
        ApplicationSettings(
            profile_mode="default",
            default_profile_path="",
        )


@pytest.mark.parametrize(
    "field",
    [
        "preferred_port",
        "preferred_device_id",
        "default_profile_path",
        "last_profile_path",
    ],
)
@pytest.mark.parametrize(
    "value",
    [None, True, 123, "invalid\x00value"],
)
def test_invalid_string_preferences(field, value):
    with pytest.raises(ValueError):
        ApplicationSettings(**{field: value})


@pytest.mark.parametrize(
    "field,value",
    [
        ("preferred_port", "COM5"),
        ("preferred_device_id", "10C4:EA60:0001"),
        ("default_profile_path", r"C:\Profiles\Default.json"),
        ("last_profile_path", r"C:\Profiles\Last Profile.json"),
        ("last_profile_path", r"C:\Perfiles\Configuración.json"),
    ],
)
def test_valid_string_preferences(field, value):
    settings = ApplicationSettings(**{field: value})

    assert getattr(settings, field) == value


def test_settings_are_immutable():
    settings = ApplicationSettings()

    with pytest.raises(FrozenInstanceError):
        settings.auto_connect = True


def test_independent_settings_replacement():
    original = ApplicationSettings()

    updated = replace(
        original,
        auto_connect=True,
        preferred_port="COM5",
    )

    assert original.auto_connect is False
    assert original.preferred_port == ""

    assert updated.auto_connect is True
    assert updated.preferred_port == "COM5"


def test_replacement_revalidates_settings():
    settings = ApplicationSettings()

    with pytest.raises(ValueError):
        replace(settings, auto_connect="true")


def test_settings_serialization_round_trip():
    original = ApplicationSettings(
        start_with_windows=True,
        start_in_background=True,
        auto_connect=True,
        auto_reconnect=True,
        preferred_port="COM5",
        preferred_device_id="10C4:EA60:0001",
        profile_mode="default",
        default_profile_path=r"C:\Profiles\Default.json",
        last_profile_path=r"C:\Profiles\Last.json",
    )

    restored = ApplicationSettings(**asdict(original))

    assert restored == original


def test_serialized_snapshot_is_independent():
    settings = ApplicationSettings()

    document = asdict(settings)

    document["auto_connect"] = True
    document["preferred_port"] = "COM5"

    assert not settings.auto_connect
    assert settings.preferred_port == ""


def test_device_identity_survives_port_reassignment():
    original = ApplicationSettings(
        preferred_port="COM5",
        preferred_device_id="10C4:EA60:0001",
    )

    updated = replace(
        original,
        preferred_port="COM12",
    )

    assert updated.preferred_port == "COM12"
    assert updated.preferred_device_id == original.preferred_device_id
    assert original.preferred_port == "COM5"


def test_previous_settings_format_remains_compatible():
    document = {
        "schema_version": 1,
        "preferred_port": "COM5",
        "auto_connect": True,
    }

    settings = ApplicationSettings(**document)

    assert settings.preferred_port == "COM5"
    assert settings.preferred_device_id == ""
    assert settings.auto_connect is True
    assert settings.schema_version == 1
