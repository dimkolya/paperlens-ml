@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
set PYTHONUTF8=1
if not exist ".venv\Scripts\python.exe" (
  call Setup.cmd silent
  if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -u run.py %*
if errorlevel 1 goto failed
exit /b 0
:failed
echo.
echo Не удалось запустить PaperLens. Подробности выше. Для восстановления запустите Setup.cmd.
pause
exit /b 1
