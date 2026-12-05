# Bericht Fable v5, Stand 5. Dezember 2026, 23:15 Uhr (v102 bis v104)

Antwort auf den Folgeauftrag zu v4, Punkte 1 bis 9. Stand im Repo Branch fable ist v104. Alle elf Einzeltests grün, Verlaufstest 19 Minuten, 5 Werte außerhalb des Bands. Stand aller Punkte in Problemliste v5, Regeländerungen in doc_aenderungen.md Punkte 47 bis 52.

## Kritisches zuerst

1. Das neue Lager im Regierungswillen bringt die Wahlen 2019 bis 2022 erstmals ins Band, treibt aber die Wahlen 2015 bis 2026 von Mitte 8 auf Mitte 10 (echt 7).
2. Die Ziele „mehr knapp Gescheiterte" und „mehr Stimmen unter der Hürde" sind mit keinem der drei Mittel erreicht (0,06 je Wahl und 2,8 %).
3. Meretz verschwindet nicht mehr, liegt aber fast immer klar unter der Hürde und verzichtet gegen eine Zusage von Awoda.
4. Die Rettung ist weiter nicht in die Schätzung der Parteien eingerechnet, weil der Listentest 2015 sonst rot wird.
5. Der Verlaufstest liegt bei 19 Minuten. v102 und v103 lagen bei 20 und 21 Minuten, das ist durch schnellere Prüfungen wieder unter der Grenze.

## Punkt für Punkt

| Nr. | Auftrag | Ergebnis |
| --- | --- | --- |
| 1 | Meretz | Ursache war der kostenlose Anschluss, sobald die Chance zu scheitern über 10 % lag. Keine einzelne Version, eigenständig blieb Meretz schon ab v80 nur in 5 bis 12 Läufen. Anschluss jetzt in 2 statt 18 Läufen |
| 2 | Wert der Eigenständigkeit | Befund des anderen Claude bestätigt. Gebaut, 10 plus 40 mal stärkste Bindung, mal Typ des Chefs. Abwägung statt fester Auflösung gebaut |
| 3 | Zufall am Wahltag | Verdacht bestätigt für mittlere Listen (Yesh Atid, Kulanu gut 1 Punkt). Wurf je Liste 0,08. Fehler gefunden, der Wurf auf die Beteiligung wirkte gar nicht, berichtigt |
| 4 | Vorsicht der Parteien | Falsch heraus kam Jüdisches Heim mit Tkuma. Listen von 2013 ergänzt. Rest nicht gelöst, Tkuma verlässt die Liste mit eingerechneter Rettung in 9 von 60 Läufen |
| 5 | Große Koalitionen | Ursache gemessen, das Lager nach Milieus zählte Zionistische Union und Yesh Atid zum Likud. Neu abgegrenzt. Die Zerlegung der Summe je Verhandlung habe ich nicht gemacht |
| 6 | Platz 1 für drei Parteien | gebaut, greift nie, zurückgenommen. Ursache ist das Fenster des Gesprächs |
| 7 | Rotation | Ursache aus dem Code, letztes Gegenangebot im engen Fenster |
| 8 | Haredim, arabische Listen | Ursachen gemessen, nichts geändert |
| 9 | Problemliste v5, Bericht v5 | geschrieben |

## Getestet und zurückgenommen

| Versuch | Warum zurück |
| --- | --- |
| Parteien rechnen die Rettung ein, mit den Listen von 2013 | Listentest 2015 weiter rot (Tkuma) |
| Auslöser Platz 1 für drei Parteien (v103) | kein einziger Fall, Lauf über 20 Minuten |

## Verlauf der Tests

| Test | Änderung | außerhalb | Laufzeit |
| --- | --- | --- | --- |
| v102 | Eigenständigkeit, Abwägung | 6 | 20,1 Min. |
| v103 | dazu Wahltag, Lager im Regierungswillen, Dreierliste | 10 | 21 Min. |
| v104 | ohne Dreierliste, schnellere Prüfungen | 5 | 19 Min. |

Die Zahl der Werte außerhalb schwankt zwischen gleichartigen Tests um 2 bis 4.

## Schneller gemacht (ohne Änderung des Verhaltens)

| Stelle | Was |
| --- | --- |
| Prüfung auf Anschluss und Fusion | bricht ab, wenn die erste Seite unter −15 liegt |
| Chance zu regieren in der Listenverhandlung | Streuung je Liste einmal statt je Wurf (7 Millionen Aufrufe je Lauf) |
| Probeumfrage der Gründer | alle 12 statt 8 Wochen (das ändert das Verhalten leicht) |
