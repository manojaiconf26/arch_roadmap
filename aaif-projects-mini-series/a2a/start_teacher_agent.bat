@echo off
echo Starting Teacher Agent...
cd teacher_agent
call ..\.venv\Scripts\activate.bat
python __main__.py
