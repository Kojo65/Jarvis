@echo off
REM JARVIS Launcher Script
cd /d "%~dp0"
call jarvis_env\Scripts\activate.bat
python jarvis.py
pause
