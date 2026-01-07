@echo off
REM Image Encryption Tool - Windows Launcher
REM This batch file runs the Image Encryption Tool on Windows

echo ========================================
echo Image Encryption Tool - Starting...
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Python found! Checking dependencies...
echo.

REM Install required packages
echo Installing required packages (Pillow and NumPy)...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo.
    echo WARNING: Some packages may not have installed correctly.
    echo The program might not work properly.
    echo.
)

echo.
echo Launching Image Encryption Tool...
echo.

REM Run the Python program
python image_encryptor.py

REM If program exits, show message
if errorlevel 1 (
    echo.
    echo Program encountered an error.
    echo Please check the error message above.
    echo.
)

pause
