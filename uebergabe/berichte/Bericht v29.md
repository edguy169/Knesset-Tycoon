# Bericht v29 (10. Dezember 2026, Folgeauftrag zu Bericht v28, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v253, Stand 0040580 |
| Entscheidungen | 236 keine Grenze für Parteien, 237 frühere Spitzenleute behalten die Bekanntheit, EF, EG, EH und 227 aus |
| Reihenfolge | 1 236 und 237 einzeln, dann zusammen in den Standard. 2 Stärke von Gantz beim Ereignis Listen (a Position Hosen L'Yisrael, b Zeitpunkt der Gründung und Regel 192, c Liste mit Lapid aus der Stärke). 3 Problemliste (Rotation, Wahlen 2019 bis 2022, Ben Gvir). 4 Dauer und alles zusammen |
| Arbeitsweise | Fragen kommen in den Bericht, gearbeitet wird ohne Halt weiter |
| Nächste Nummer | doc_aenderungen 238, Fragen ab EI |

## Schritt 1, Bau

236. Beide Grenzen sind im Code aus (kern/politiker.py, zu_viele_parteien gibt ohne KT_AN=partei_grenze immer falsch zurück, die Grenze von 2 Gründungen je Legislatur gilt nur noch mit diesem Schalter). Auch der Austritt einzeln statt als Gruppe ab 20 Parteien und die Prüfung beim Streit um die Richtung hängen an derselben Funktion. Doc-Text in doc_aenderungen 236.

237. Wer eines der höchsten Ämter hat oder hatte, ist markiert (Feld spitzenamt, in den Daten 13 Personen, im Spiel jeder, der Ministerpräsident, Präsident, Verteidigung, Finanzen oder Äußeres bekommt, dazu Quereinsteiger aus dem Generalstab). Die Bekanntheit sinkt bei ihnen nicht mehr. Probe Lauf 3, Ende 2018 Gantz 90, Ashkenazi 90, Ya'alon 90, Barak 95, Lapid 95.

Quellenprüfung Generalstabschef. In einer Umfrage von Kanal 2 im November 2015 lag Gantz im Zweikampf mit 44 % vor Netanyahu mit 32 % (Jerusalem Post, 21. November 2015). Im Peace Index Ende 2018 nannten 39 % der jüdischen Israelis Gantz als Wunsch für das Amt des Ministerpräsidenten, nach Netanyahu mit 46 % (IDI). Wer im Zweikampf mit dem amtierenden Ministerpräsidenten vorn liegt, ist fast allen bekannt. 80 ist zu niedrig. Neu 90 als Mindestwert früherer Generalstabschefs zum Start und 85 bis 95 für neue Quereinsteiger aus dem Generalstab (Ü). Zum Vergleich in den Daten Minister 80, Lapid und Lieberman 95.

Messungen laufen (v258 nur 236, v259 nur 237, v260 beide, danach feste Tests).
