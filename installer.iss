; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{A11A2114-E236-58D0-8660-98BCE2796B5E}
AppName=LED Memory Match
AppVersion={#AppVersion}
AppVerName=LED Memory Match {#AppVersion}
DefaultDirName={autopf}\LED Memory Match
DefaultGroupName=LED Memory Match
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDMemoryMatchSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDMemoryMatch.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDMemoryMatch\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Memory Match"; Filename: "{app}\LEDMemoryMatch.exe"
Name: "{autodesktop}\LED Memory Match"; Filename: "{app}\LEDMemoryMatch.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDMemoryMatch.exe"; Description: "&Play LED Memory Match now"; Flags: nowait postinstall skipifsilent
