@echo off
chcp 65001 >nul

:: Set Tcl/Tk library paths
echo Setting Tcl/Tk library paths...
set TCL_LIBRARY=D:\Program Files\Python313\tcl\tcl8.6
set TK_LIBRARY=D:\Program Files\Python313\tcl\tk8.6

echo TCL_LIBRARY=%TCL_LIBRARY%
echo TK_LIBRARY=%TK_LIBRARY%

:: Use virtual environment Python
echo Using virtual environment Python...
set VENV_PYTHON=.\venv\Scripts\python.exe

:: Check if virtual environment exists
if not exist "%VENV_PYTHON%" (
    echo Error: Virtual environment not found at %VENV_PYTHON%
    echo Please create virtual environment first using: python -m venv venv
    pause
    exit /b 1
)

:: Check virtual environment Python version
echo Checking virtual environment Python version...
"%VENV_PYTHON%" --version
if %errorlevel% neq 0 (
    echo Error: Virtual environment Python not working
    pause
    exit /b 1
)

:: Start the application using virtual environment Python
echo Starting AI Exam Generator...
"%VENV_PYTHON%" main.py

:: Keep window open
echo Press any key to close the window...
pause