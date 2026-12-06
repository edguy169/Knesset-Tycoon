# Bericht v7, 6. Dezember 2026, 11 Uhr (Folgeauftrag zu Bericht v6 samt Ersatz für Punkt 4, Stand v113)

Einzelheiten in doc_aenderungen.md (65 bis 72) und in der Problemliste v7.

## Das Kritische zuerst

| Befund | Zahl | was ich getan habe |
| --- | --- | --- |
| Flügel allein drehen die Richtung nicht um | Meretz im Friedenslager 19, 19, 22 %, Otzma in einem eigenen Flügel 9, 5, 4 % | Ursache gemessen. Bei den Kompromisslosen wiegt die Bindung (Unterschied 0,6, mal Streuung 3) viel mehr als die Nähe (0,04 bis 0,3). Die Bindung sammelt sich jetzt im nächsten Flügel, dann Meretz 22, 31, 41 % |
| Die feste Prüfung ist rot | 2 Umkehrungen von 22 Prüfungen | nicht behoben und nicht umgangen. Ich hatte die Prüfung zwischendurch so eingegrenzt, dass sie grün geworden wäre, das habe ich zurückgenommen, die Frage steht jetzt bei den Entscheidungen |
| Der Likud verliert durch die Flügel | April 2019 Mitte 28,5 statt 33 (echt 35), vier Bänder des Likud jetzt außerhalb | nicht behoben |
| Laufzeit 23,6 Minuten | Grenze 20 | der Rechner ist heute langsamer, die Flügel selbst kosten 7 % |
| Gantz konnte fast nie gründen | 0 von 12 Läufen | zwei Fehler gefunden und berichtigt, jetzt 22 von 36 Läufen. Seine Partei bleibt klein (3,9 % in der ersten Wahl) |

## Die Punkte der Reihe nach

| Nr. | Ergebnis |
| --- | --- |
| 1 | Richtungen stehen als Wert in den Daten (für Milieus mit einem Flügel genau die bisher geratenen, Ergebnis gleich). Zentrum mit Friedenslager und liberaler Mitte, Traditionelle mit sozialem Flügel (Shas dort 26, 67, 84 %), Nationalreligiöse mit radikaler Rechter. Meretz ohne Ausgangswert 3,4 bis 5,3 % je nach Rechnung (vorher 1,7). Im Verlauf Meretz ohne Sitz 8, 6, 2 von 36 (vorher 26, 20, 15), Arbeitspartei April 2019 14 Sitze (vorher 24, echt 6) |
| 2 | Kulanus Wähler sind zu 39 bis 47 % Traditionelle. Sie bleiben wegen Nähe und Kandidat, nicht wegen Bindung. Das Doc lastet eine Kennzahl nicht dem Ressort an, im Code kommt bei Kulanu nichts an |
| 3 | Gantz gewinnt nur Pragmatische (12 bis 15 %), Prinzipientreue 3 bis 4 %, Kompromisslose 0 bis 1 %, weil eine neue Partei Bindung 0 hat und sein Kandidatenwert höchstens 0,22 ist. Abgehalten hat ihn vor allem ein Rand, er steht bei der Religion genau auf der Grenze des Zentrums |
| 4 | Erwartete Koalition gebaut. Allein dreht sie die Richtung nicht (Meretz 17,5, 12,3, 3,9 %), mit den Flügeln zusammen 22,7, 27,0, 37,3 %. Arbeitspartei bei den Kompromisslosen des Zentrums 33 auf 7 %. Im Verlauf Meretz 5 Sitze, Arbeitspartei 14, Yesh Atid 13, Kulanu 9, Jüdisches Heim 11, Gantz 0 (April 2019, Mitte) |
| 5 | Listentest 2015 grün mit Tkumas Stärke aus der Startumfrage des Spiels |
| 6 | Die arabische Liste zerbricht im Spiel meist nicht (20 von 36 Läufen zu viert), deshalb fehlt der Verdruss, die Beteiligung liegt April 2019 bei 56 bis 78 % statt 49 %. Unruhen 2,7 je Lauf in zwölf Jahren |
| 7 | 7 von 9 Stürzen treffen Netanyahu als amtierenden Ministerpräsidenten nach einer Wahl mit Verlusten, das Amt zählt in der Abstimmung nicht |
| 8 | Problemliste v7, Bericht v7 |

## Was im Code anders ist als bei v111

| Stelle | Änderung | Doc |
| --- | --- | --- |
| daten/daten_2015.json, kern/modell.py | Flügel, Richtung als Daten, Bindung je Flügel, Anteile je Flügel im Ergebnis | 65 |
| kern/milieus.py, kern/wahlkampf.py | erwartete Koalition, auch in der Eichung der Startwahl (Schalter KT_AUS=koal_erw) | 68 |
| kern/politiker.py | Spielraum am Rand der Spanne bei der Gründung, Abkühlung für Mitgründer | 67 |
| kern/vt/block3.py | Startwert Tkuma im Listentest | 69 |
| kern/vt/abgeleitet.py | Lagerwert schneller, Ergebnis gleich | 72 |
| tests/test_richtung.py | neue feste Prüfung | 65 |
