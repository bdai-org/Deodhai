@echo off
setlocal
set "AHK_SCRIPT=%~dp0Deodhai_BDAI_INSCRIPT_v1.1.ahk"
for %%P in ("%ProgramFiles%\AutoHotkey\v2\AutoHotkey64.exe" "%ProgramFiles%\AutoHotkey\v2\AutoHotkey32.exe" "%LocalAppData%\Programs\AutoHotkey\v2\AutoHotkey64.exe") do (
    if exist %%P (start "" %%P "%AHK_SCRIPT%" & exit /b 0)
)
where AutoHotkey64.exe >nul 2>nul && (start "" AutoHotkey64.exe "%AHK_SCRIPT%" & exit /b 0)
echo AutoHotkey v2 not installed. Use python_ime\Typing_IME.pyw (requires zero extra installs!)
pause
