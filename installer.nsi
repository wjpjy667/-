Unicode true
!include "MUI2.nsh"

Name "历史粘贴板"
OutFile "历史粘贴板_Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\历史粘贴板"
RequestExecutionLevel user
SetCompressor /SOLID lzma

!define MUI_ABORTWARNING

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

!insertmacro MUI_LANGUAGE "SimpChinese"

Section "Install"
    SetOutPath "$INSTDIR"
    File "历史粘贴板.exe"

    CreateDirectory "$SMPROGRAMS\历史粘贴板"
    CreateShortCut "$SMPROGRAMS\历史粘贴板\历史粘贴板.lnk" "$INSTDIR\历史粘贴板.exe"
    CreateShortCut "$SMPROGRAMS\历史粘贴板\卸载.lnk" "$INSTDIR\uninstall.exe"

    CreateShortCut "$DESKTOP\历史粘贴板.lnk" "$INSTDIR\历史粘贴板.exe"

    WriteUninstaller "$INSTDIR\uninstall.exe"

    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory" "DisplayName" "历史粘贴板"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory" "UninstallString" "$INSTDIR\uninstall.exe"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory" "DisplayIcon" "$INSTDIR\历史粘贴板.exe"
    WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory" "Publisher" "历史粘贴板"
    WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory" "NoModify" 1
    WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory" "NoRepair" 1
SectionEnd

Section "Uninstall"
    Delete "$INSTDIR\历史粘贴板.exe"
    Delete "$INSTDIR\uninstall.exe"
    RMDir "$INSTDIR"

    Delete "$SMPROGRAMS\历史粘贴板\历史粘贴板.lnk"
    Delete "$SMPROGRAMS\历史粘贴板\卸载.lnk"
    RMDir "$SMPROGRAMS\历史粘贴板"

    Delete "$DESKTOP\历史粘贴板.lnk"

    DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\ClipboardHistory"
SectionEnd
