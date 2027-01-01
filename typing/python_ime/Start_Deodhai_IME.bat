@echo off
setlocal
set "SCRIPT=%~dp0Typing_IME.pyw"
where pythonw.exe >nul 2>nul && (start "" pythonw.exe "%SCRIPT%" & exit /b 0)
where pyw.exe >nul 2>nul && (start "" pyw.exe -3 "%SCRIPT%" & exit /b 0)
where python.exe >nul 2>nul && (start "" /B python.exe "%SCRIPT%" & exit /b 0)
echo ERROR: Python 3 (pythonw.exe) not found in PATH.
pause
