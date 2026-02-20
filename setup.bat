@echo off
REM JARVIS AI Setup Script for Windows

echo.
echo ====================================
echo JARVIS AI Setup Script
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Python found. Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo WARNING: Some dependencies failed to install
    echo Try installing pyaudio manually if it failed:
    echo pip install pipwin
    echo pipwin install pyaudio
)

echo.
echo [2/4] Creating .env file from template...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please edit it with your API key.
) else (
    echo .env file already exists.
)

echo.
echo [3/4] Verifying installation...
python -c "import pyttsx3; import speech_recognition; print('✓ Core modules verified')"

if errorlevel 1 (
    echo ERROR: Installation verification failed
    pause
    exit /b 1
)

echo.
echo [4/4] Setup complete!
echo.
echo ====================================
echo NEXT STEPS:
echo ====================================
echo.
echo 1. Edit .env file and add your API key (optional):
echo    - Get OpenAI key: https://platform.openai.com/api-keys
echo    - OR Get Groq key: https://console.groq.com/keys
echo.
echo 2. Run JARVIS:
echo    python jarvis.py
echo.
echo 3. Speak clearly when prompted to "Listening..."
echo.
echo 4. Say "exit" or "goodbye" to quit
echo.
echo ====================================
echo.
pause
