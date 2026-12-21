Nachtrag 2 zum Folgeauftrag Opus zu Bericht v64 v1 (Knesset-Tycoon, Branch fable, 21. Dezember 2026)

Gilt ab sofort und für alle weiteren Runden. Ersetzt in Punkt 6a „dann 300 Läufe hier“. Nicht anhalten, auch nicht wegen vollem Gesprächsplatz.

GRUND

Großläufe über 300 (und mehr) laufen auf Pascals Rechner, nicht hier. Lange Läufe hier verbrauchen Pascals Wochenlimit. Das war von Anfang an so gedacht, „300 Läufe hier“ in den Aufträgen zu v63 und v64 war ein Fehler im Auftrag. Hier nur Messungen auf 72 Läufen (0 bis 35, 100 bis 135) und einzelne Läufe zum Zerlegen.

AUFTRAG

a) Die laufende Messung über 300 Läufe sofort abbrechen. Was schon fertig ist, nicht auswerten.
b) Den Stand G12 (G11 mit den Berichtigungen aus Punkt 1 bis 5, mit dem Gegenvorschlag zu FDX, alter Satz nur für Parteien ohne Sitz in der laufenden Knesset) auf fable als Standard committen und pushen, so dass der Starter („Grosslauf starten v3.bat“ auf main, holt fable HEAD, läuft ohne Schalter) genau G12 rechnet. Alles, was noch als Frage an Pascal offen ist, bleibt aus dem Standard. Auf 72 Läufen prüfen, dass der Standard ohne Schalter gleich G12 mit Schaltern ist.
c) Ein Gesamtlauf der festen Tests auf diesem Commit. Feste Tests nie lockern.
d) Kurzbericht im Chat „bereit für den Großlauf“ mit Commit, was G12 enthält, welche Fragen offen sind. Pascal startet dann den Großlauf und lädt die ZIP hoch.
e) Bis die ZIP kommt, an allem weiterarbeiten, was nicht an ihr hängt (Nachtrag 1, Fragen, Bericht v65 ohne die Werte des Großlaufs).
f) Wenn die ZIP da ist, unter uebergabe/grosslauf/ auf main ablegen und mit zielrahmen.py auswerten. Läufe auf Pascals Rechner sind nicht bitgleich zu hier (Bericht v63 v2), deshalb einen auffälligen Lauf zum Zerlegen hier mit demselben Startwert nachrechnen und prüfen, ob das Muster auftritt. Wenn nicht, ähnliche Fälle in den 72 hier suchen. Dann Bericht v65 fertig.
