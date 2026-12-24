@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title Knesset-Tycoon Grosslauf
echo.
echo  Knesset-Tycoon, Grosslauf (Standard, Schalter waehlbar)
echo  ==========================================
echo.

rem ---- 1. Python suchen (mindestens 3.10) ----
set "PY="
py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1 && set "PY=py -3"
if not defined PY python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1 && set "PY=python"
if not defined PY goto keinpython
for /f "delims=" %%v in ('%PY% -c "import sys; print(sys.version.split()[0])"') do echo  Python %%v gefunden

rem ---- 2. numpy ----
%PY% -c "import numpy" >nul 2>&1
if not errorlevel 1 goto numpyda
echo  numpy wird installiert ...
%PY% -m pip install --user --quiet numpy
%PY% -c "import numpy" >nul 2>&1
if errorlevel 1 goto keinnumpy
:numpyda
echo  numpy vorhanden

rem ---- 3. Helfer und neuesten Stand des Spiels von GitHub holen ----
echo  Hole den neuesten Stand von GitHub ...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ProgressPreference='SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol='Tls12'; $b='https://raw.githubusercontent.com/edguy169/Knesset-Tycoon/main/werkzeug/grosslauf/'; Invoke-WebRequest -Uri ($b+'holen.ps1') -OutFile 'holen.ps1' -UseBasicParsing; Invoke-WebRequest -Uri ($b+'grosslauf.py') -OutFile 'grosslauf.py' -UseBasicParsing"
if errorlevel 1 goto keindownload
powershell -NoProfile -ExecutionPolicy Bypass -File holen.ps1
if errorlevel 1 goto keindownload
set /p SPIEL=<ordner.txt
type stand.txt
echo.
echo.

rem ---- 4. Grosslauf ----
echo  Starte. Das Fenster offen lassen, der Rechner sollte nicht in den Ruhezustand gehen.
echo  Mit Strg+C abbrechen.
echo.
set PYTHONUTF8=1
set KT_AN=
set KT_AUS=
set "N=300"
set /p "N=Wie viele Laeufe? (Enter = 300): "
set "SCH="
set /p "SCH=Schalter KT_AN, zum Beispiel neuheit_gesicht (Enter = keine, Standard): "
if defined SCH set "KT_AN=%SCH%"
if defined SCH (echo  Starte %N% Laeufe mit KT_AN=%SCH%) else (echo  Starte %N% Laeufe auf dem Standard ohne Schalter)
%PY% grosslauf.py "%SPIEL%" %N%
echo.
echo  Fertig. Die Datei "Ergebnis Grosslauf ... .zip" in diesem Ordner bitte hochladen.
echo.
pause
exit /b 0

:keinpython
echo  Python 3.10 oder neuer wurde nicht gefunden.
echo  Bitte von https://www.python.org/downloads/ installieren und dabei
echo  "Add python.exe to PATH" anhaken. Danach diese Datei noch einmal starten.
echo.
pause
exit /b 1

:keinnumpy
echo  numpy liess sich nicht installieren. Bitte das Fenster abfotografieren und mir schicken.
pause
exit /b 1

:keindownload
echo  Download fehlgeschlagen. Bitte Internetverbindung pruefen und das Fenster abfotografieren.
pause
exit /b 1
