@echo off
echo ========================================
echo  Starting Teacher Agent System
echo ========================================
echo.

REM Check if .venv exists, if not create it
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies if requirements.txt exists
if exist "requirements.txt" (
    echo Installing dependencies...
    pip install -r requirements.txt
)

echo.
echo ========================================
echo  Starting Agents
echo ========================================
echo.
echo You need to start 3 agents in separate terminals:
echo.
echo Terminal 1 - Math Agent (port 9001):
echo   cd math_agent
echo   python __main__.py
echo.
echo Terminal 2 - English Agent (port 9002):
echo   cd english_agent
echo   python __main__.py
echo.
echo Terminal 3 - Teacher Agent (port 9000):
echo   cd teacher_agent
echo   python __main__.py
echo.
echo ========================================
echo  Or use the separate batch files:
echo   - start_math_agent.bat
echo   - start_english_agent.bat
echo   - start_teacher_agent.bat
echo ========================================
echo.
pause
