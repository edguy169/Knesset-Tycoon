Folgeauftrag Opus zu Bericht v47 v1 (Knesset-Tycoon, Branch fable, 17. Dezember 2026)

Arbeitskopie wie in Bericht v47 (Zweig fable). Nicht anhalten, auch nicht wegen vollem Gesprächsplatz. Dann Zwischenbericht ablegen und weiterarbeiten, bis der Auftrag erfüllt ist. Fragen an Pascal stellen und parallel an allem weiterarbeiten, was nicht an der Frage hängt. Nach jedem Schritt committen und pushen auf fable. Nächste Nummern doc_aenderungen 358, Fragen FCF, Problemliste 138, Bericht v48.

ZIEL

Der Likud ist im Zielrahmen. Offen sind Blau-Weiß (an den Wahlen 20 statt ab 30) und die zwei größten Listen (51 statt ab 62). Der Zielrahmen aus Nachtrag 1 zu v46 gilt weiter. Gemessen werden Blau-Weiß und die zwei größten an jeder echten Knessetwahl im Spiel von 2019 bis 2022 (bw2.py) und zusätzlich an den festen Tagen.

1. ENTSCHEIDUNGEN ZU BERICHT v47, IN DEN STANDARD

| Punkt | Entscheidung |
| --- | --- |
| Bindung mal 2,67 mit eigener Eichung | ja, Standard |
| FCD, Bonus für das Amt bei Prinzipientreuen und Kompromisslosen 0,25 | ja, Standard |
| FCE, 356 Kern der Mitglieder nie aufgeben | ja, Standard |
| 354 Treue gehört der Person | bleibt Standard |
| FCB (355), FBZ (350), FBV (353), FCC (357) | nein, bleiben hinter ihren Schaltern |

Den Kandidaten aus v47 (KT_BIND_FAKTOR=2.67 KT_AMT_PRINZ=0.25 KT_AMT_KOMPR=0.25 KT_AN=kern_mitglieder, Daten uebergabe/diag/kandidat_v47) als Standard in Code und Daten übernehmen, ohne Schalter. Einträge in doc_aenderungen. Gleichheit prüfen (Lauf 0 gleich v634 Lauf 0). Betroffene feste Tests laufen lassen.

2. LAGERBINDUNG (Normfrage, von Pascal zum Test freigegeben, Vorschlag hinter Schalter, nicht Standard)

Befund aus v47. Im Doc gilt die Bindung „vor allem dem Lager, an die einzelne Partei schwächer“, wer wechselt, wechselt „zuerst zu einer anderen Partei seines Lagers“ (Parteiidentifikation, Ablauf). Im Code hat jede Partei eine eigene Bindung, die Bindung ans Lager entsteht nur, wenn eine Gruppe an mehreren Parteien zugleich hängt, eine neue Partei startet bei 0. Für einen Wähler der Arbeitspartei ist Gantz damit so fremd wie der Likud. Mit Faktor 2,67 wiegt seine Bindung etwa 1,2, der Bonus für das Amt bringt Gantz höchstens 1,0, er kann diese Wähler nie holen (Bericht v47, 5e). Echt bleiben die Lager stabil, die Mitte baut sich aber immer wieder um (Kadima 2006 aus dem Stand 29 Sitze, Yesh Atid 2013 19, Blau-Weiß 2019 35, die Arbeitspartei 2019 von 24 auf 6).

Regel (S, gilt für alle Parteien)

| Teil | Regel |
| --- | --- |
| Bindung im Nutzen | Gewicht der Bindung mal ((1 minus L) mal Bindung der Gruppe an diese Partei plus L mal die höchste Bindung der Gruppe an eine Partei im selben Lager) |
| Lageranteil L | 2/3 (S), dazu 1/3 und 1/2 messen, um den Verlauf zu sehen |
| Lager | dasselbe Lager wie bei der Wahl des Regierungschefs (Positionen, 198, große Koalition 345), zum jeweiligen Zeitpunkt |
| Partei mit der höchsten Bindung im Lager | bleibt genau wie heute (das Maximum ist sie selbst) |
| andere Parteien im Lager, auch neue | bekommen den Lageranteil sofort |
| anderes Lager | nichts, wer das Lager wechselt, muss gegen die volle Bindung an. Die Lager bleiben so stabil wie heute |
| laufende Bilanz | unverändert je Partei (ein Viertel auf das Ziel nach jeder Wahl) |
| gemeinsame Liste | wie heute, die Liste zählt mit ihrer besten Partei |

a) Bauen hinter Schalter (KT_AN=lagerbindung, KT_LAGER_ANTEIL), Startbindung und Versatz am Wahltag für jede Stufe von L eigens eichen (nur Daten).
b) Messen auf dem neuen Standard aus Punkt 1, 72 Läufe (Startwert 0 und 100), für L 2/3, dann 1/3 und 1/2. Alle Punkte des Zielrahmens gegen den neuen Standard und echt.
c) Zusätzlich zeigen
- Arbeitspartei, Yesh Atid, Meretz und Partei Gantz an den Wahlen 2019 bis 2022 (Mitte, 10 %, 90 %), wohin die Wähler der Arbeitspartei im Säkularen Zentrum gehen
- in wie vielen Wahlen Gantz und Yesh Atid gemeinsam antreten, und wie sich die Summe für Yesh Atid in der Listenverhandlung ändert (Sitze, Spitze, Rotation)
- Likud gegen Partei Bennett, Lager JH, Abspaltungen und Kulanu (Risiko: Likud-Wähler wechseln im Lager leichter), nach Milieu wie in v47
- Haredim (Band, Shas, UTJ), weil pragmatische Ultraorthodoxe über den Lageranteil leichter zu anderen Parteien im Lager gehen könnten. Fallen die Haredim weiter aus dem Band, die Ursache zeigen und eine Lösung nach Doc als Frage vorschlagen, keine Regel nur für die Haredim
- Meretz in test_richtung, Startwahl (Block, jede Liste auf einen Sitz, Likud und Kulanu in Prozent), Absurdes
d) Erreicht eine Stufe den Zielrahmen nicht, die Lücke wie in v47 zerlegen (welcher Teil des Nutzens hält die Wähler wo) und einen Mechanismus nach Doc vorschlagen, bauen und messen. Keine Regel nur für einzelne Parteien.
e) Eintrag in doc_aenderungen als Vorschlag (Abschnitt Parteiidentifikation), Standard erst nach Pascals Entscheidung.

3. ABSCHLUSS

a) Gesamtlauf der festen Tests am Ende auf dem neuen Standard und auf der besten Stufe der Lagerbindung. Sonst nur betroffene Testdateien. Feste Tests nie lockern, hängt ein Test an einem alten Wert, melden, nicht anpassen.
b) „Stand für den Großlauf“ angeben, wenn alle 12 festen Tests grün sind. Empfehlen, ob der Großlauf auf dem neuen Standard oder mit Lagerbindung laufen soll.
c) Bericht v48 mit Abschnitten zu 1 bis 3, Zieltabelle oben.
