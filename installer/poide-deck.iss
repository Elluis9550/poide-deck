; POIDE Deck Studio Windows Installer
; Copyright (c) 2026 POIDE
; Build using Inno Setup 6.7.3

#define MyAppName "POIDE Deck Studio"

#ifndef MyAppVersion
  #define MyAppVersion "0.1.0"
#endif

#define MyAppPublisher "POIDE"
#define MyAppURL "https://github.com/Elluis9550/poide-deck"
#define MyAppExeName "POIDE Deck Studio.exe"

[Setup]

; Application identity

AppId={{5AA2F5A6-207C-42A6-8292-AA5C24226C14}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}/issues
AppUpdatesURL={#MyAppURL}/releases

; Version metadata

VersionInfoVersion={#MyAppVersion}.0
VersionInfoCompany={#MyAppPublisher}
VersionInfoDescription=POIDE Deck Studio Windows Installer
VersionInfoProductName={#MyAppName}

; Installation scope

PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible and not arm64
ArchitecturesInstallIn64BitMode=x64compatible
DefaultDirName={localappdata}\Programs\POIDE Deck Studio
DefaultGroupName={#MyAppName}
UsePreviousAppDir=yes
UsePreviousGroup=yes
DisableDirPage=no
DisableProgramGroupPage=yes

; Appearance and branding

WizardStyle=modern
SetupIconFile=assets\poide-deck.ico
WizardImageFile=assets\wizard-image.bmp
WizardSmallImageFile=assets\wizard-small-image.bmp
DisableWelcomePage=no
LicenseFile=..\LICENSE

; Build output

OutputDir=..\dist\installer
OutputBaseFilename=POIDE-Deck-Setup
Compression=lzma2
SolidCompression=yes

; Application lifecycle

CloseApplications=yes
RestartApplications=no
SetupLogging=yes

; Uninstallation

Uninstallable=yes
CreateUninstallRegKey=yes
UninstallDisplayName={#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]

Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]

Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]

Source: "..\dist\POIDE Deck Studio\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\LICENSE"; DestDir: "{app}"; Flags: ignoreversion

[Icons]

Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; WorkingDir: "{app}"
Name: "{group}\Uninstall POIDE Deck Studio"; Filename: "{uninstallexe}"
Name: "{userdesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]

Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent


[CustomMessages]

english.StartupMigrationFailed=Unable to update the existing Windows startup registration. You can configure it from Studio Settings.
spanish.StartupMigrationFailed=No se pudo actualizar el registro de inicio de Windows. Puede configurarlo desde las preferencias de Studio.

english.StartupCleanupFailed=Unable to remove the Windows startup registration. Please review Windows startup applications.
spanish.StartupCleanupFailed=No se pudo eliminar el registro de inicio de Windows. Revise las aplicaciones de inicio.

[Code]

const
  StartupKey = 'Software\Microsoft\Windows\CurrentVersion\Run';
  StartupEntry = 'POIDE Deck Studio';


function InstalledStartupCommand: String;
begin
  Result := '"' +
    ExpandConstant('{app}\{#MyAppExeName}') +
    '"';
end;


procedure MigrateStartupRegistration;
var
  ResultCode: Integer;
begin
  Log('Synchronizing persistent Windows startup preference.');

  if Exec(
    ExpandConstant('{app}\{#MyAppExeName}'),
    '--sync-startup-registration',
    ExpandConstant('{app}'),
    SW_HIDE,
    ewWaitUntilTerminated,
    ResultCode
  ) then
  begin
    if ResultCode = 0 then
    begin
      Log('Windows startup preference synchronized.');
      Exit;
    end;

    Log('Startup synchronization returned an error.');
  end
  else
  begin
    Log('Unable to execute startup synchronization.');
  end;

  SuppressibleMsgBox(
    CustomMessage('StartupMigrationFailed'),
    mbError,
    MB_OK,
    IDOK
  );
end;


procedure RemoveInstalledStartupRegistration;
var
  RegisteredCommand: String;
  ExpectedCommand: String;
begin
  if not RegQueryStringValue(
    HKCU,
    StartupKey,
    StartupEntry,
    RegisteredCommand
  ) then
  begin
    Log('No startup registration requires removal.');
    Exit;
  end;

  ExpectedCommand := InstalledStartupCommand;

  if (
    CompareText(RegisteredCommand, ExpectedCommand) <> 0
  ) and (
    CompareText(
      RegisteredCommand,
      ExpandConstant('{app}\{#MyAppExeName}')
    ) <> 0
  ) then
  begin
    Log('Startup registration belongs to another executable.');
    Exit;
  end;

  if RegDeleteValue(
    HKCU,
    StartupKey,
    StartupEntry
  ) then
  begin
    Log('Installed startup registration removed.');
  end
  else
  begin
    Log('Startup registration cleanup failed.');
    SuppressibleMsgBox(
      CustomMessage('StartupCleanupFailed'),
      mbError,
      MB_OK,
      IDOK
    );
  end;
end;


procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    MigrateStartupRegistration;
  end;
end;


procedure CurUninstallStepChanged(
  CurUninstallStep: TUninstallStep
);
begin
  if CurUninstallStep = usPostUninstall then
  begin
    RemoveInstalledStartupRegistration;
  end;
end;
