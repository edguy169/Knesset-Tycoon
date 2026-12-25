@echo off
cd /d "%~dp0"
title Knesset-Tycoon
set PYTHONUTF8=1
if exist umgebung\Scripts\python.exe goto start
echo.
echo  Erster Start, das Spiel wird eingerichtet. Das dauert ein bis zwei Minuten.
echo.
set "PY="
py -3.13 -c "1" >nul 2>&1 && set "PY=py -3.13"
if not defined PY py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)" >nul 2>&1 && set "PY=py -3"
if not defined PY python -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)" >nul 2>&1 && set "PY=python"
if not defined PY goto keinpython
%PY% -m venv umgebung || goto fehler
umgebung\Scripts\python -m pip install --quiet --disable-pip-version-check "numpy>=2.0" || goto fehler
umgebung\Scripts\python -m pip install --quiet --disable-pip-version-check "pywebview>=6.0"
if errorlevel 1 echo  Das eigene Fenster liess sich nicht einrichten, das Spiel oeffnet sich im Browser.
:start
echo  Das Spiel startet. Dieses Fenster bitte offen lassen.
umgebung\Scripts\python start.py || goto fehler
exit /b 0
:keinpython
echo  Python 3.11 oder neuer wurde nicht gefunden.
echo  Bitte von https://www.python.org/downloads/ installieren und dabei
echo  "Add python.exe to PATH" ankreuzen. Danach diese Datei noch einmal starten.
pause
exit /b 1
:fehler
echo.
echo  Das hat nicht geklappt. Bitte dieses Fenster abfotografieren und schicken.
pause
exit /b 1
