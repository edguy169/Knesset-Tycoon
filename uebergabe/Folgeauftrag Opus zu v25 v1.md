FOLGEAUFTRAG ZU BERICHT V25. Stand d8cf42f auf fable. Prompt Opus v1, seine Grundregeln und die Folgeaufträge zu v24 gelten weiter. Du arbeitest ohne Pause, bis die Abschlussbedingung erfüllt ist. Offene Fragen stellst du im Bericht und arbeitest an allem weiter, was nicht an ihnen hängt. Ist nichts mehr übrig, baust du die Vorschläge zu den offenen Fragen hinter Schaltern, misst sie und legst die Ergebnisse vor, statt den Zug zu beenden.

ENTSCHEIDUNGEN

1. DU ja, in den Standard. Das setzt nur das Doc um („der Computer nimmt die beste nach Wert“). Dass danach fast keine Rotationen mehr vorkommen (2 von 36, Band ab 4), ist ein Folgefehler. Echt gab es Rotationen nur, wenn keine andere Mehrheit da war. Zerleg danach, warum es im Spiel 2020 und 2021 so oft eine andere Option ohne Rotation gibt (Kulanu, fehlendes Patt, siehe 2 und 3).

2. DS nicht so, wie du vorschlägst. Kein neues Kerninteresse für die Russischsprachigen. Das Doc regelt den Fall schon im Abschnitt Prioritäten. Ein Gesetz rückt nach oben, wenn es Kerninteresse eines Milieus ist, das die eigenen Zielmilieus nicht mögen, und die Partei dagegen steht, „So kommt bei Yesh Atid und Yisrael Beiteinu der Wehrdienst nach vorn“. Im Code ist die Regel gebaut (kern/vt/abgeleitet.py, gegnerschaft und prioritaeten), wirkt aber nur mit dem Zusatz „--gegner“ in der Kommandozeile, im Spiel also seit dem ersten Stand nie. Das ist ein Widerspruch zwischen Doc und Code, kein neuer Mechanismus. Schalte die Regel im Spiel ein (Schalter KT_AUS=gegnerschaft für die Einzelmessung). Prüf, ob sie bei Yisrael Beiteinu und Yesh Atid wirklich greift. Sie verlangt, dass die Zielmilieus der Partei das Milieu im Schnitt mit −1 oder schlechter sehen. Liegt der Schnitt wegen eines zweiten Zielmilieus (etwa der Drusen) darüber, meldest du das und schlägst vor, wie das Doc zu lesen ist, ohne anzuhalten. Gegenproben keine Regierung des rechten Lagers mit Yisrael Beiteinu und den Haredim nach April und September 2019, fünf Wahlen 2019 bis 2022 häufiger, frühe Wahlen bleiben bei höchstens 7.

3. DR nein. Der Likud bleibt bei Religion und Staat bei +20. Das ist im Doc genau die Stufe „Status quo erhalten, Tradition im öffentlichen Raum“ und war die echte Linie des Likud, 0 bis +10 hieße den Status quo lockern. Prüf stattdessen die Spanne der Säkularen Peripherie bei Religion und Staat (−60 bis −10). Nach ihr will dort niemand den Status quo. Halte sie an Umfragen (IDI, Pew, Ü mit Quelle) zur Haltung säkularer Wähler aus der Peripherie, vor allem Mizrahim, zu Schabbat, Ehe und Rabbinat. Zeigen die Quellen, dass ein erheblicher Teil den Status quo will, misst du eine breitere Spanne bis +20 hinter einem Schalter, mit neuer Eichung der Startwahl, und legst das Ergebnis als Frage vor. Die Spanne steht so im Doc, deshalb kommt sie nicht ohne meine Entscheidung in den Standard. Gegenproben Kulanu in den Entwicklungsstädten 7,6 (2015) und 4,2 % (April 2019), Likud dort 37,8 und 44,0 %, Kulanu in den Umfragen 2018 etwa 6 Sitze, Mittepartei über 30 (feste Prüfung).

4. DZ ja, in den Standard. Das ist kein neuer Mechanismus, sondern der Grundsatz von 213 (Parteien rechnen wie die Wähler), angewandt auf die Wahlbeteiligung. Gegenproben, die Vereinte Liste findet nach Zerfall und Einbruch der Beteiligung wieder zusammen (echt September 2019), die Spaltung mit Ra'am 2021 bleibt möglich, Ra'am 2026 ohne Sitz nicht häufiger.

5. DY, Anteil der Themenwähler 0,10. Lieber 1 % richtig verteilt als 2,7 % falsch verteilt. Miss 0,10 ohne DX. Russischsprachige und Peripherie dürfen höchstens etwa 5 % Zehut wählen.

6. DX in dieser Form nicht. Die Fans des Chefs sollen über Bekanntheit und Beliebtheit kommen, und die Formel dafür gibt es (kern/modell.py, Kandidat mit Beliebtheit je Milieu, 10 je Stufe des Verhältnisses, Änderung 56 aus v337, dazu der Bonus „einer von uns“, zeta). Zwei Werte darin sehen falsch aus.
   a. In der Tabelle REL_MIL, die diese Formel liest, steht das Verhältnis eines Milieus zu sich selbst auf 0 (etwa Nationalreligiöse zu Nationalreligiöse). In VERHAELTNIS steht das eigene Milieu auf +2 (etwa Russischsprachige zu Russischsprachige). Mit 0 bekommt ein Politiker im eigenen Milieu keinen Aufschlag, Feiglin hat dort 35 statt 55. Prüf am Doc und an doc_aenderungen (56), was gemeint war. Ist es ein Versehen, behebst du es mit neuer Eichung der Startwahl.
   b. zeta steht in der Eichung auf 0 (daten/waehler_2015.json). Der Bonus würde genau die Fans treffen, die politisch nah am Kandidaten liegen, auch außerhalb seines Milieus. Kläre, ob die Eichung ihn bewusst auf 0 gesetzt hat und warum. Ein Wert über 0 ist nur als Frage mit Messung möglich, weil er alle Kandidaten trifft.
   Gegenprobe Feiglin bringt Zehut bei den Nationalreligiösen und Nahestehenden etwas, im Land bleibt er unbeliebt. Der Flügel 223 bleibt aus, solange er test_richtung rot macht, und kommt in die Problemliste.

7. DT (koalitionsgerichtetes Wählen) bleibt aus und kommt in die Problemliste. Deine Aussage, die Forschung finde den Effekt nur bei den Parteien, die die Koalition bestimmen, ist nicht belegt. In der Zusammenfassung von Bargsted und Kedar steht nur ein je nach Partei unterschiedlicher Effekt, und ihre These ist breiter (Wähler wählen das kleinere Übel unter den möglichen Partnern). Prüf bei Gelegenheit den Volltext (AJPS 53 (2), 307 bis 323), bei welchen Parteien der Effekt 2006 auftrat. Auf die großen Parteien begrenzt wäre F dasselbe wie die vorhandene Sammlung hinter dem Kandidaten für das Amt und zählte doppelt.

8. Doc-Tabellen. Die veralteten Werte bei Otzma in den Tabellen der Positionen berichtigst du nach dem Text daneben, Yachad trägst du nach. In doc_aenderungen eintragen.

REIHENFOLGE
1. DU und DS (Gegnerschaft) einzeln messen, dann zusammen in den Standard.
2. DZ.
3. DY und DX a und b.
4. Spanne der Peripherie (Punkt 3) messen und vorlegen.
5. Rotationen 2020 und 2021 zerlegen (Punkt 1).
6. Dauer. Der Standard muss unter 1200 s liegen (Tests über 20 Minuten sind rot), mit DU waren es 1152 s. Liegt er nach allen Schritten darüber, weiter umbauen ohne Änderung am Ergebnis.
7. Alles zusammen messen, dann die Problemliste weiter abarbeiten, bis die Abschlussbedingung erfüllt ist.

BERICHT
Bericht v26 und Problemliste v26, nach jedem Schritt fortschreiben, committen und pushen.
