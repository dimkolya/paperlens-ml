@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
set PYTHONUTF8=1
echo PaperLens. Подготовка окружения, коллекции и моделей. Для первой установки нужен интернет.
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r requirements.txt
if errorlevel 1 goto failed
set PREPARE_OPTIONS=
if /I "%~1"=="quick" set PREPARE_OPTIONS=--quick
".venv\Scripts\python.exe" -u run.py --prepare %PREPARE_OPTIONS%
if errorlevel 1 goto failed
echo Готово. Для запуска откройте Start.cmd.
if /I not "%~1"=="silent" pause
exit /b 0
:failed
echo Проверьте подключение, Python 3.12-3.14 и Ollama. Можно повторить Setup.cmd.
if /I not "%~1"=="silent" pause
exit /b 1
