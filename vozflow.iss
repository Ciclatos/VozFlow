; Inno Setup Script para VozFlow
; Genera un instalador profesional .exe

#define MyAppName "VozFlow"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Carlos"

[Setup]
AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\VozFlow
DisableProgramGroupPage=yes
OutputDir=installer
OutputBaseFilename=VozFlow_Setup
SetupIconFile=vozflow-app\assets\icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Archivos de la aplicacion
Source: "vozflow-app\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "INSTALAR.bat"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\VozFlow"; Filename: "{app}\Iniciar VozFlow.bat"; IconFilename: "{app}\assets\icon.ico"
Name: "{autodesktop}\VozFlow"; Filename: "{app}\Iniciar VozFlow.bat"; IconFilename: "{app}\assets\icon.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\INSTALAR.bat"; Description: "Instalar VozFlow ahora"; Flags: postinstall skipifsilent waituntilterminated

[UninstallDelete]
Type: filesandordirs; Name: "{app}"
