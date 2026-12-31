@echo off
chcp 65001 >nul
title Knesset Tycoon Eichrunde 1
cd /d "%~dp0"
if not exist umgebung\Scripts\python.exe (
  echo Einmalige Vorbereitung, dauert etwa eine Minute
  py -3 -m venv umgebung || python -m venv umgebung || goto fehler
  umgebung\Scripts\python.exe -m pip install --quiet --disable-pip-version-check "numpy>=2.0" || goto fehler
)
umgebung\Scripts\python.exe "spiel\uebergabe\eich12\start.py" %*
echo.
pause
exit /b 0
:fehler
echo.
echo Das hat nicht geklappt. Bitte den Text oben kopieren und schicken.
pause
exit /b 1
