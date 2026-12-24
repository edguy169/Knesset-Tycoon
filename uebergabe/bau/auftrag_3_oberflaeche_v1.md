# Auftrag 3 v1, die Oberfläche

Du baust im Spiel Knesset-Tycoon (Python) die Oberfläche. Sie läuft mit HTML und CSS in einem eigenen Fenster (pywebview) und wird später mit PyInstaller für Windows verpackt.

Arbeitsordner /home/claude/bau/oberflaeche, Branch bau-oberflaeche. Lies zuerst uebergabe/bau/schnittstelle_v1.md, sie ist verbindlich. Die 73 Entwürfe sind von Pascal angesehen und die Vorlage, Aufbau, Farben und Texte übernimmst du genau. Sie liegen in /home/claude/bau/entwuerfe (HTML, dazu kt.css in /home/claude/bau/generator), als Bild in /home/claude/bau/bilder, die Generatoren in /home/claude/bau/generator (portraet.py zeichnet Politiker, logos.py Parteilogos und Zeichen der Ressorts, s_spiel.py die Karte). Was auf jedem Bildschirm steht, steht im Konzept /home/claude/bau/konzept.md im Teil „Bildschirme“ und in uebergabe/doc_aenderungen.md 416 bis 424. Die Zahlen in den Entwürfen sind Beispiele, im Spiel kommt jede Zahl aus dem Spielstand.

## Was entsteht, in dieser Reihenfolge

| Stufe | Inhalt |
| --- | --- |
| A | Gerüst. oberflaeche/fenster.py, js_api, Seitenwechsel ohne Neuladen, kt.css, Schrift Heebo mitgeliefert (kein Laden aus dem Netz), Sprachdatei de und en mit Umschalten im Menü, start.py, attrappe.py. Dazu ein kleiner lokaler Server nur zum Testen, damit Chrome dieselben Seiten rendern kann |
| B | Rahmen, Menü, Spielstart, Gründung, Aussehen, Optionen, Speichern und Laden. Hauptansicht, Nachrichten, Karte, Kalender |
| C | alle Bildschirme zum Lesen mit echten Daten aus dem Spielstand, Partei, Politiker, Profil, Mitglieder, Gebäude, Finanzen, Wahlkampf, Umfragen, Lage des Landes, Milieus, Parlament, Politik, Gesetz, Kabinett in allen Rollen, Ressorts, Verteidigung, Archiv |
| D | alle Bildschirme, auf denen entschieden wird, über pruefen, ausfuehren, fragen und antworten. Solange die Attrappe eine Aktion nicht kann, ist der Knopf gesperrt |
| E | Editor, Zuschauer, mehrere Spieler mit Hinweis, wer am Zug ist, Verpacken mit PyInstaller vorbereiten (Spec-Datei und kurze Anleitung für Windows, gebaut wird auf Pascals Rechner) |

## Vorgaben für die Anzeige

- Weiß und Blau wie in den Entwürfen. Keine kleinen erklärenden Unterzeilen unter Einträgen. Keine Gedankenstriche, keine Doppelpunkte in Sätzen, verständliches Deutsch.
- Nur erfundene Namen, nie die Namen aus dem Code. Keine echten Logos, keine Namen von US-Präsidenten.
- Erfolgschancen nur als Farbe, nie als Zahl. Verdecktes, etwa Gruppen ohne eigene Umfrage, bleibt verdeckt wie im Konzept beschrieben.
- Fenster ab 1280 mal 720 bedienbar, nichts abgeschnitten, Text passt in jeden Kasten, auch auf Englisch.

## Fertig, wenn

- jeder der 73 Entwürfe eine Seite im Spiel hat, Liste mit Stand in uebergabe/bau/bildschirme_stand.md
- ein Test rendert jede Seite in Chrome (google-chrome ist da) auf Deutsch und Englisch mit echtem Spielstand aus Woche 1, 30, 100 und 200 und meldet Fehler in der Konsole, überlaufenden Text und fehlende Schlüssel
- du die gerenderten Seiten selbst neben den Entwürfen angesehen hast
- `python3 tests/abdruck.py 60` gleich ist, auch nachdem alle Ansichten einmal aufgerufen wurden

## Arbeitsweise

Es gelten die gemeinsamen Regeln am Ende der Schnittstelle. Du änderst nichts in kern. Fehlt dort etwas zum Lesen, schreibe es unter „Schnittstelle“ in deinen Bericht. Die Maschine hat 2 Kerne und zwei andere Agenten arbeiten gleichzeitig, also höchstens ein Prozess mit Rechnung zugleich. Lade Spielstände für Tests einmal vor, statt sie für jede Seite neu zu rechnen. Schau in den Branches bau-spieler und bau-speichern ab und zu nach (git fetch) und ersetze die Attrappe Stück für Stück durch das Echte, sobald es dort steht. Committe nach jeder Stufe und pushe den Branch bau-oberflaeche. Halte nicht an, auch nicht, weil dein Gesprächsplatz knapp wird. Lege dann einen Zwischenbericht ab und arbeite weiter, bis der Auftrag erfüllt ist. Fragen an Pascal sammelst du im Bericht mit einem Vorschlag, in einfachen Worten, und baust solange den Vorschlag markiert ein.

Bericht auf Deutsch, kompakt, nach uebergabe/bau/bericht_3_oberflaeche.md. Inhalt Stand je Stufe, was nicht geht, Fragen, Änderungen der Schnittstelle. Sag ehrlich, was nicht geprüft ist. Commit-Endung
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
