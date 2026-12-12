# Bericht v34 (12. Dezember 2026, Folgeauftrag zu Bericht v33, wird nach jedem Schritt fortgeschrieben)

## Für den Nachfolger

| Was | Stand |
| --- | --- |
| Ausgang | Standard v356, Stand b0bd5b5, Verlauf und Messungen bis v368 in Bericht v33 |
| Jetzt | Schritt 1, Entscheidungen 1 bis 8 eingebaut (272 bis 279), feste Tests und Messung v369 laufen |
| Parallel | Prüfung Doc gegen Code durch einen zweiten Agenten, die Datei fasse ich nicht an, vor jedem Push git pull --rebase |
| Nächste Nummer | doc_aenderungen 280, Fragen ab FV, Problemliste ab 67 |
| Messschalter für den alten Stand | KT_AUS=anklage_junior (FT), ueberlaeufer (FE), amt_entzug (FI), unruhen_anschlag (FM), ki_nation_arab (FD), liste_gleich (FU) |
| Vorschläge hinter Schaltern | KT_AN=kleine_ministerien (B, dazu klein_kopf FQ verworfen, jh_justiz FS), streit (FH, bleibt aus), levy_prinz (alt, ersetzt durch Schritt FJ) |
| Startwerte | Gegenproben zu einzelnen Personen mit beiden Sätzen (KT_SAAT_VERSATZ=0 und 100, 72 Läufe) |

## Schritt 1, Entscheidungen 1 bis 8

| Nr | Entscheidung | Umsetzung | doc_aenderungen |
| --- | --- | --- | --- |
| FT | angeklagter Egoist nicht als Juniorpartner | Standard, KT_AUS=anklage_junior | 272 |
| FE | Gesetz gegen Überläufer (seit 1991) | Standard, KT_AUS=ueberlaeufer | 273 |
| FI | Verlust des eigenen Ressorts wie gebrochene Zusage | Standard, KT_AUS=amt_entzug | 274 |
| FM | Unruhen wie ein mittlerer Anschlag | Standard, KT_AUS=unruhen_anschlag | 275 |
| FD | Nationalstaatsgesetz Kerninteresse der arabischen Bürger | in daten/daten.json (KI_MIL), KT_AUS=ki_nation_arab, Wählermodell unverändert | 276 |
| FU | Partner einer Liste binden wie ihr stärkster Partner | Standard, KT_AUS=liste_gleich | 277 |
| FC | Regel gilt, Prüffall berichtigt, kein Ressort Wohnen | nur Doc | 278 |
| FO | radikale Flügel in Punkten jenseits der Spanne | schon so gebaut (269) | 279 |

## Fragen an Pascal

| Nr | Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- | --- |
| FF (aus v33) | Levin und Hotovely auf prinzipientreu? | beide kompromisslos in den Daten, ohne Beleg für einen Austritt oder eine Abstimmung gegen die Partei | ja |
| FS (aus v33) | Justiz 2015 beim Jüdischen Heim | offen bis die Verteilungsregel aus Punkt B steht | neu messen nach B |
