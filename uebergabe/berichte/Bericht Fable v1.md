# Bericht Fable v1 (5. Dezember 2026)

Arbeit auf dem Branch fable seit dem Abend des 4. Dezember. Einzelheiten in uebergabe/Problemliste v2.md, alle Regeländerungen als Suchen und Ersetzen in uebergabe/doc_aenderungen.md, die Tests unter uebergabe/berichte/ (verlauf_basis_fable_v1, v50 bis v63).

## Das Kritische zuerst

| Punkt | Befund |
| --- | --- |
| nicht fertig | von 27 Bandwerten liegen 6 außerhalb (Basis vom 4. Dezember mit der alten Messung 9, mit der neuen Messung 4 bis 5 bei 18 Läufen). Offen sind vor allem die arabischen Listen, Yesh Atid und Meretz, der Zerfall des Likud nach 2021 und die Zahl der Wahlen 2019 bis 2022 |
| die Basis war besser, als sie aussah, und schlechter | der alte Test verglich Umfragen mit Wahlergebnissen. Richtig gemessen lag der Likud schon vorher oft im Band. Dafür zeigte der alte Test nicht, dass die erste Neuwahl im Mittel schon Mitte 2016 kam und dass Parteien reihenweise verschwinden |
| 18 Läufe reichen nicht | Mitte und Bänder schwanken zwischen zwei Tests mit demselben Code um 2 bis 4 Sitze. Für Entscheidungen 36 Läufe nehmen (16,5 Minuten) |
| Toleranz | die arabischen Listen bei 10 Sitzen in drei Wahlen halte ich nur für erreichbar, wenn die Vereinte Liste im Spiel öfter zerfällt. Das ist eine eigene Regel (Streit um Plätze auf einer Liste), die es noch nicht gibt |

## Was gelöst ist

| Problem | Lösung | Messung |
| --- | --- | --- |
| Test misst falsch | Wahlabsicht mit Amtsbonus am echten Wahltag, dazu frühe Wahlen, Stürze, fehlende Parteien | |
| erste Neuwahl Mitte 2016 | Neuwahlanreiz aus Sitzen plus Trend, laufender Haushalt statt Vorjahr | Wahlen 2016 bis 2018 im Band, 2015 bis 2026 Mitte 7 bis 8 (echt 7) |
| arabische Beteiligung 78 % Ende 2015 | Empörung nur für neu eintretende Parteien, Verdruss dämpft die Empörung | Mitte 15 statt 16 Sitze, 2019b und 2020 im Band |
| Otzma mit 65 % der Nationalreligiösen | Ausgangswert durchgehend je Partei | Otzma 2019 3,4 bis 4 statt 6,9 Sitze |
| Likud mit UTJ auf einer Liste | Vorauswahl gegen jede Partei einer Liste (stand im Doc, fehlte im Code) | keine solche Liste mehr gesehen |
| Netanyahu 2016 gestürzt | Wahlbilanz, Politikerwert durch 5, Schonfrist nach der ersten Wahl | vor 2019 in 2 statt 5 von 18 Läufen |
| Starttests rot | Eichung am Modulende, mit Teilung, von null, mit Toleranz | alle Tests einzeln grün |
| Abstürze und Hänger | leerer Flügel abgefangen, Minderheitsregierungen begrenzt | 36 Läufe ohne Abbruch |
| Zionistische Union ohne Ausgangswert bei 10 % | Wirtschaft in der Mitte auch ohne Kernachse (stand im Doc), Kandidatengewicht 1,0 | ohne Ausgangswert mit Amtsbonus Fehler 45 statt 97, ZU 15 % |

## Was offen ist (Reihenfolge nach Wirkung)

| Nr | Problem | nächster Schritt |
| --- | --- | --- |
| 27 | Likud zerfällt nach 2021 | Bindung 1,5 im Verlauf testen, Anschluss groß an klein prüfen, Wechsel des Chefs in andere Parteien verhindern |
| 5, 25, 26 | Yesh Atid und Meretz verschwinden, Mitte fehlt | Meretz an der Hürde (Abzug, Sog der ZU, Wirtschaft −55), Laune für Oppositionsparteien, Bindung von Yesh Atid |
| 9 | arabische Listen 15 statt 10 bis 13 | Regel für den Zerfall gemeinsamer Listen |
| 22 | 40 bis 160 Parteiwechsel je Lauf | Annahme von Wechslern (Kulanu nimmt fast jeden), Groll aus übergangenen Ämtern |
| 4 | Wahlen 2019 bis 2022 Mitte 2 statt 5 | hängt am Patt der Blöcke, also an 25 |
| 1 | Kulanu bleibt bei 11 bis 12 Sitzen | hängt an 22 und 27 |
| 12 | Rotation in 2 von 36 | nicht untersucht |
| 10, 11, 13 bis 19 | wie in Problemliste v1 | nicht bearbeitet |

## Entscheidungen für Pascal

| Frage | Worum es im Spiel geht | Vorschlag |
| --- | --- | --- |
| Kandidatengewicht 1,0 statt 2,3 | wie stark ein beliebter Spitzenkandidat Stimmen bringt. Mit 2,3 war der Likud ohne Netanyahu nur halb so groß | bei 1,0 bleiben, der Start 2015 wird damit doppelt so gut erklärt |
| Groll gegen die eigene Partei halb | ein Abgeordneter ärgert sich über Gesetze seiner eigenen Partei weniger als über die der anderen | übernehmen, der Likud verlor sonst 15 bis 20 Leute in vier Jahren |
| Politikerwert durch 5 und Wahlbilanz bei der Chefwahl | ein bekannter Chef, der Wahlen gewinnt, ist schwer zu stürzen, ein Verlierer leicht | übernehmen |
| Verdruss dämpft die Empörung | wer wütend ist, aber glaubt, dass Wählen nichts bringt, bleibt zu Hause | übernehmen, erklärt April 2019 besser (54 statt 64 %, echt 49) und kostet 2026 4 Punkte |
| Ausgangswert je Partei ohne Sonderrechnung | jede Partei hat einen festen Startbonus, egal auf welcher Liste | übernehmen, die alte Rechnung war die Ursache für Otzma |
| Protestpartei der Ultraorthodoxen, Rat oder Rabbiner | nicht untersucht | bleibt beim Vorschlag Rabbiner aus v1 |
| P neu (Ausgangswert je Partei und Milieu) | nicht eingebaut. Die einfachere Fassung (je Partei, überall gleich) hat das Problem mit Otzma gelöst | P neu vorerst nicht |
| Bindung 1,5 | noch nicht im Verlauf getestet | offen, als Nächstes |
