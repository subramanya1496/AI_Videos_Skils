@echo off
cd /d "%~dp0"
call cb\Scripts\activate.bat
python make_voice.py %*
echo.
pause
