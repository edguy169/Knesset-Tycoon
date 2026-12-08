# Bericht v24 (9. Dezember 2026, Übernahme von Fable, Auftrag vom 8. Dezember mit der Entscheidung DM, Zwischenbericht, wird nach jedem Schritt fortgeschrieben)

## Das Kritische zuerst

| Nr | Befund | Zahl |
| --- | --- | --- |
| 1 | Die Dauer ist auf dieser Maschine rot, schon beim alten Standard. Derselbe Code wie v200 (alle 36 Läufe gleich bis aufs Bit) braucht hier 1460 statt 1225 Sekunden. Die Maschine hat 2 Kerne wie vorher, ein einzelner Lauf ist etwa 20 % langsamer | 1460 s (Grenze 1200) |
| 2 | 213 kostet viel Rechenzeit. Die Parteien rechnen jede gemeinsame Liste im Wählermodell durch, auch bei jeder Prüfung von Anschluss und Fusion (alle 4 Wochen). Lauf 9 allein mit 213 97,8 s, ohne 69,6 s. 685 Rechnungen je Lauf zu je etwa 30 ms | etwa plus 40 % je Lauf |
| 3 | Die Abschlussbedingung ist nicht erreicht | siehe Problemliste v24 |

Zu 1 und 2. Die Dauer ist eine feste Prüfung und wird nicht gelockert. Ich baue die Rechnung schneller, ohne Ergebnisse zu ändern (Prüfung bitgleich an einzelnen Läufen), und messe die Ergebnisse der Schritte bis dahin weiter. Die Dauer dieser Zwischenläufe gilt nicht.

## Stand je Punkt des Auftrags

| Punkt | Stand |
| --- | --- |
| 1 Standard neu (v204) | erledigt. Ergebnis gleich v200, 1460 s. Rohdaten uebergabe/daten/verlauf_v204, Text uebergabe/berichte/verlauf_v204.txt, amtliche Wahldaten uebergabe/daten/wahl_echt |
| 2 211, 212, 213 im Standard | im Code umgestellt, doc_aenderungen angepasst, feste Tests laufen |
| 3 DL (216) | gebaut, im Standard an, Messschalter KT_AUS=anklage_einmal, Messung folgt |
| 4 214, 215 | offen |
| 5 Kulanu | offen |
| 6 Patt | offen. Im Doc gibt es keinen Zustand Notlage. Es gibt die Einheitsregierung im Krieg (ab Anlass 50 treten Oppositionsparteien ohne Forderungen ein) und Corona als festes Ereignis ab Februar 2020 (nur Weltwirtschaft) |
| 7 alles zusammen, Stärke 1,5 | offen |
| Laufzeit | neu, siehe oben |

## Ablage

| Was | Wo |
| --- | --- |
| amtliche Ergebnisse je Ort 2015 und April 2019 | uebergabe/daten/wahl_echt (LIESMICH.md), gelesen mit uebergabe/diag/echt/wahl_echt_lesen.py (Pfade auf das Repo umgestellt, Landessummen geprüft) |
| Rohdaten der Läufe | uebergabe/daten/verlauf_vNNN (je Lauf eine JSON-Datei, dazu dauer.txt) |

## Quellen

- Likud und Kulanu, gemeinsame Liste beschlossen am 28. und 29. Mai 2019, Kulanu am 31. Juli 2019 im Likud aufgegangen (Wikipedia, September 2019 Israeli legislative election; Jerusalem Post, 28. Mai 2019). Im Februar 2019 hatte Kahlon eine gemeinsame Liste noch abgelehnt (Times of Israel, Liveblog 21. Februar 2019).
