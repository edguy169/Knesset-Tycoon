@echo off
rem Baut Knesset-Tycoon.exe in den Ordner dist\Knesset-Tycoon
cd /d "%~dp0"
py -3.13 -m venv umgebung || py -3 -m venv umgebung
call umgebung\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt || goto fehler
python -m PyInstaller --noconfirm knesset_tycoon.spec || goto fehler
echo.
echo Fertig. Das Spiel liegt in dist\Knesset-Tycoon\Knesset-Tycoon.exe
pause
exit /b 0
:fehler
echo.
echo Das hat nicht geklappt. Bitte den Text oben kopieren und schicken.
pause
exit /b 1
