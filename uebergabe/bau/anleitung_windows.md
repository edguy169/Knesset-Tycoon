# Knesset-Tycoon unter Windows bauen

| Schritt | Was zu tun ist |
| --- | --- |
| 1 | Python 3.13 von python.org installieren, beim Einrichten „Add python.exe to PATH“ ankreuzen |
| 2 | Den Branch herunterladen und den Ordner öffnen, in dem `bauen.bat` liegt |
| 3 | `bauen.bat` doppelt anklicken und warten, beim ersten Mal lädt es numpy, pywebview und PyInstaller |
| 4 | Das Spiel liegt danach in `dist\Knesset-Tycoon`. Der ganze Ordner gehört zusammen, gestartet wird `Knesset-Tycoon.exe` |

Ohne Bauen geht es auch und einfacher. `Knesset-Tycoon spielen.bat` doppelt anklicken, beim ersten Mal richtet sie alles ein. Geht das eigene Fenster nicht, öffnet sich das Spiel im Browser.

Spielstände und Einstellungen liegen in `%APPDATA%\Knesset-Tycoon`. Das Fenster nutzt Edge WebView2, das bei Windows 11 dabei ist. Fehlt es, gibt es das bei Microsoft als „WebView2 Runtime“.

Windows warnt beim ersten Start vor einer unbekannten Datei, weil sie nicht signiert ist. Dann „Weitere Informationen“ und „Trotzdem ausführen“ wählen.
