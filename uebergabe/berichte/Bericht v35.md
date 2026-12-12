# Bericht v35 (12. Dezember 2026, Folgeauftrag zu Bericht v34, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v374, Stand 78a790c, Messungen bis v388 in Bericht v34 |
| Jetzt | Standard v389 (dazu 285 bis 289), feste Tests grün, Messung läuft |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 290, Fragen ab FAD, Problemliste ab 71 |
| Messschalter für den alten Stand | KT_AUS=kopf_fordert (FAA), anliegen_beitritt (FJ), tribun_kand (FV), krieg_kommunal (FY), dazu aus v34 KT_SITZ_AUFGABE=0.2 und KT_AUS=sitz_austritt |

## Schritt 1, Entscheidungen 1 bis 4 und 8

| Nr | Entscheidung | Umsetzung | doc_aenderungen |
| --- | --- | --- | --- |
| FAA | Kopf verlangt Plätze | Standard, KT_AUS=kopf_fordert | 285 |
| FJ | Beitritt ohne Anliegen mit vollem Wert (Levy 22,5) | Standard, KT_AUS=anliegen_beitritt, schwache Fassung KT_AN=anliegen_schwach | 286 |
| FV | Volkstribun als Kandidat anderthalbfach | Standard, KT_AUS=tribun_kand | 287 |
| FY | Krieg verschiebt die Kommunalwahl in den nächsten 6 Monaten um 4 Monate | Standard, KT_AUS=krieg_kommunal. Für die Knessetwahl gibt es keinen Auslöser (geprüft) | 288 |
| FF | Levin und Hotovely prinzipientreu | Startdaten | 289 |

Feste Tests auf s389 grün (12). Messung v389 (Startwerte 0 bis 35) und v390 (100 bis 135) läuft.
