@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 goto python
py -3 Personic.py %*
goto done
:python
python Personic.py %*
:done
if errorlevel 1 pause
