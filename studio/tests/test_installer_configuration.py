"""Permanent Windows installer configuration tests."""

from pathlib import Path
import re
from uuid import UUID

import pytest

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
INSTALLER = ROOT / "installer"
SPEC = INSTALLER / "poide-deck.iss"
ASSETS = INSTALLER / "assets"


@pytest.fixture(scope="module")
def specification():
    return SPEC.read_text(encoding="utf-8-sig")


@pytest.fixture(scope="module")
def setup(specification):
    section = specification.split("[Setup]", 1)[1]
    section = section.split("[Languages]", 1)[0]

    return dict(
        line.strip().split("=", 1)
        for line in section.splitlines()
        if "=" in line
        and not line.strip().startswith(";")
    )


def test_installer_specification_exists():
    assert SPEC.is_file()


def test_permanent_application_identifier(setup):
    expected = "5AA2F5A6-207C-42A6-8292-AA5C24226C14"

    assert setup["AppId"] == "{{" + expected + "}"
    assert str(UUID(expected)).upper() == expected


@pytest.mark.parametrize(
    "directive,expected",
    [
        ("AppName", "{#MyAppName}"),
        ("AppPublisher", "{#MyAppPublisher}"),
        ("PrivilegesRequired", "lowest"),
        ("ArchitecturesAllowed", "x64compatible and not arm64"),
        ("ArchitecturesInstallIn64BitMode", "x64compatible"),
        ("DefaultDirName", r"{localappdata}\Programs\POIDE Deck Studio"),
        ("UsePreviousAppDir", "yes"),
        ("UsePreviousGroup", "yes"),
        ("DisableDirPage", "no"),
        ("WizardStyle", "modern"),
        ("DisableWelcomePage", "no"),
        ("LicenseFile", r"..\LICENSE"),
        ("OutputDir", r"..\dist\installer"),
        ("OutputBaseFilename", "POIDE-Deck-Setup"),
        ("Compression", "lzma2"),
        ("SolidCompression", "yes"),
        ("CloseApplications", "yes"),
        ("RestartApplications", "no"),
        ("SetupLogging", "yes"),
        ("Uninstallable", "yes"),
        ("CreateUninstallRegKey", "yes"),
        ("UninstallDisplayName", "{#MyAppName}"),
        ("UninstallDisplayIcon", r"{app}\{#MyAppExeName}"),
    ],
)
def test_setup_directives(setup, directive, expected):
    assert setup[directive] == expected


@pytest.mark.parametrize(
    "directive,filename",
    [
        ("SetupIconFile", "poide-deck.ico"),
        ("WizardImageFile", "wizard-image.bmp"),
        ("WizardSmallImageFile", "wizard-small-image.bmp"),
    ],
)
def test_branding_resource_reference(
    setup, directive, filename
):
    assert setup[directive] == f"assets\\{filename}"
    assert (ASSETS / filename).is_file()


@pytest.mark.parametrize(
    "size",
    [16, 24, 32, 48, 64, 128, 256],
)
def test_installer_icon_resolutions(size):
    with Image.open(ASSETS / "poide-deck.ico") as icon:
        assert icon.format == "ICO"
        assert (size, size) in icon.ico.sizes()


@pytest.mark.parametrize(
    "filename,dimensions",
    [
        ("wizard-image.bmp", (164, 314)),
        ("wizard-small-image.bmp", (55, 55)),
    ],
)
def test_wizard_image_format(filename, dimensions):
    with Image.open(ASSETS / filename) as image:
        assert image.format == "BMP"
        assert image.mode == "RGB"
        assert image.size == dimensions


@pytest.mark.parametrize(
    "language,filename",
    [
        ("english", "compiler:Default.isl"),
        ("spanish", r"compiler:Languages\Spanish.isl"),
    ],
)
def test_supported_installer_languages(
    specification, language, filename
):
    assert (
        f'Name: "{language}"; MessagesFile: "{filename}"'
        in specification
    )


def test_complete_standalone_distribution_included(
    specification
):
    expected = (
        r'Source: "..\dist\POIDE Deck Studio\*"; '
        r'DestDir: "{app}"; '
        r'Flags: ignoreversion recursesubdirs createallsubdirs'
    )

    assert expected in specification


def test_license_included(specification):
    assert (ROOT / "LICENSE").is_file()
    assert r'Source: "..\LICENSE"; DestDir: "{app}"' in specification


def test_optional_desktop_shortcut(specification):
    assert re.search(
        r'Name: "desktopicon";.*Flags: unchecked',
        specification,
    )

    assert "{userdesktop}" in specification
    assert "Tasks: desktopicon" in specification


def test_start_menu_shortcut(specification):
    assert (
        r'Name: "{group}\{#MyAppName}"; '
        r'Filename: "{app}\{#MyAppExeName}"'
    ) in specification


def test_uninstaller_shortcut(specification):
    assert 'Filename: "{uninstallexe}"' in specification


def test_postinstall_application_launch(specification):
    assert "Flags: nowait postinstall skipifsilent" in specification


def test_no_recursive_user_data_deletion(specification):
    assert "[UninstallDelete]" not in specification
    assert "[InstallDelete]" not in specification


def test_no_duplicate_registry_registration(specification):
    assert "[Registry]" not in specification


def test_setup_version_override_supported(specification):
    assert "#ifndef MyAppVersion" in specification
    assert '#define MyAppVersion "0.1.0"' in specification
