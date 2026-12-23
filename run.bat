@echo Activating Virtual environment
call ".venv\scripts\activate.bat"

echo Running Pytest...
pytest -s -v --html .\reports\test_report.html --browser chrome
pause