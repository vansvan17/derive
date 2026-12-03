@echo off
rem Start derive on this computer only. Extra arguments are passed on (--port N, --no-browser, --data FOLDER).
cd /d "%~dp0"
set PYTHONUTF8=1
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 -m derive.web %*
) else (
  python -m derive.web %*
)
