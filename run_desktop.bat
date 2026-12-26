@echo off
REM AquaSentinel desktop client - no browser, no server, no websocket.
cd /d "%~dp0"
python -m desktop %*
