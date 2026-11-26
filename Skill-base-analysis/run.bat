@echo off
cd /d "%~dp0"
title AI-Powered Skill Gap Analysis System
echo =====================================================================
echo Starting SkillGap Analysis System...
echo =====================================================================
echo.
echo Launching application on http://127.0.0.1:8000 ...
echo The browser will open automatically once the server is ready.
echo.

where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    python app.py
    goto end
)

where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    py app.py
    goto end
)

if exist "%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe" (
    "%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe" app.py
    goto end
)

echo [ERROR] Python was not found in your system PATH.
echo Please install Python or ensure it is added to your PATH.

:end
echo.
echo Server closed.
pause


