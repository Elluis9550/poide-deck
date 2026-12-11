"""Persistent application preferences for POIDE Deck Studio."""

from dataclasses import dataclass


SETTINGS_SCHEMA_VERSION = 1

PROFILE_MODES = frozenset({
    "empty",
    "last",
    "default",
})


@dataclass(frozen=True, slots=True)
class ApplicationSettings:
    """Validated and immutable Studio application preferences."""

    schema_version: int = SETTINGS_SCHEMA_VERSION

    start_with_windows: bool = False
    start_in_background: bool = False

    auto_connect: bool = False
    auto_reconnect: bool = False

    preferred_port: str = ""
    preferred_device_id: str = ""

    profile_mode: str = "empty"

    default_profile_path: str = ""
    last_profile_path: str = ""

    def __post_init__(self) -> None:
        """Validate application settings."""

        if (
            type(self.schema_version) is not int
            or self.schema_version != SETTINGS_SCHEMA_VERSION
        ):
            raise ValueError(
                "Unsupported application settings schema version."
            )

        boolean_fields = (
            "start_with_windows",
            "start_in_background",
            "auto_connect",
            "auto_reconnect",
        )

        for field in boolean_fields:
            if type(getattr(self, field)) is not bool:
                raise ValueError(
                    f"{field} must be a boolean."
                )

        string_fields = (
            "preferred_port",
            "preferred_device_id",
            "profile_mode",
            "default_profile_path",
            "last_profile_path",
        )

        for field in string_fields:
            value = getattr(self, field)

            if not isinstance(value, str):
                raise ValueError(
                    f"{field} must be a string."
                )

            if "\x00" in value:
                raise ValueError(
                    f"{field} contains an invalid character."
                )

        if self.profile_mode not in PROFILE_MODES:
            raise ValueError(
                "Unsupported profile startup mode."
            )

        if (
            self.profile_mode == "default"
            and not self.default_profile_path.strip()
        ):
            raise ValueError(
                "Default profile mode requires a profile path."
            )
