FOLGEAUFTRAG zu Bericht Fable v9 (Test v120, Stand e563e75). Alles aus dem ersten Auftrag und den früheren Folgeaufträgen gilt weiter, hier steht nur das Neue.

Anlass
Der Nutzer fragt, warum der echte Absturz der Arbeitspartei nicht entsteht. Ich habe auf deinem Stand 4 Probeläufe bis April 2019 gemacht (Startwerte 1 bis 4, PYTHONHASHSEED=0).
- Herzog bleibt in allen 4 Läufen Chef. Shaffir und Ashkenazi fordern heraus und verlieren.
- Herzogs Beliebtheit steht von 2015 bis 2019 fest bei 44, Lapids bei 45 (uebergabe/diag/chefs.py, Startwert 3, Awoda und Yesh Atid).
- Gabbay bleibt bei Kulanu.
- Die Zionistische Union spaltet sich in 1 von 4 Läufen. Sie hat im April 2019 21 bis 34 Sitze (echt Awoda 6).
- Lauf 1 hat Knessetwahlen im Oktober 2015, Dezember 2016 und Mai 2018, Lauf 2 im Dezember 2015. Der Verlaufstest zählt erst ab 2016 und prüft nur das 10-%-Quantil, eine zweite Wahl 2015 sieht er gar nicht.
- Fehler in kern/politiker.py. chef_nach_wahl setzt beim Rücktritt chef auf False, danach nimmt nachfolge den Zurückgetretenen wieder, weil er nicht mehr Chef ist und den höchsten Politikerwert hat (Lauf 1, 12.10.2015 "Herzog tritt nach der Niederlage zurück", direkt danach "Herzog wird Chef").

Die echte Kette, an der das Modell scheitert
1. 2016 verhandelt Herzog über den Eintritt in Netanyahus Regierung, die Partei zerstreitet sich, die Union fällt in den Umfragen deutlich unter ihr Ergebnis, Yesh Atid liegt zeitweise vor ihr.
2. Juli 2017 Wahl des Vorsitzes nach vier Jahren, Herzog wird mit 16,8 % nur Dritter, Peretz 32,7 %, Gabbay 27,1 %, Gabbay gewinnt die Stichwahl mit 52,4 % (Times of Israel, Wikipedia).
3. Januar 2019 löst Gabbay die Union mit Livni auf.
4. Gantz gründet, die Wähler, die Netanyahu ablösen wollen, gehen zur stärksten Herausforderin, Awoda fällt auf 6.
Im Modell bricht die Kette schon bei 1. Der Chef einer Oppositionspartei bewegt sich zwischen den Wahlen nicht (Beliebtheit ändert sich nur am Wahltag über Ergebnis gegen Erwartung, über Skandale und über das Ressort). Ein Chef gilt nur als schwach, wenn seine Partei bei der letzten Wahl Sitze verloren hat. Die Union hat 2015 Sitze gewonnen, also ist Herzog vier Jahre unangreifbar, egal wie die Umfragen stehen.

Punkte (Reihenfolge ist dir überlassen, Ergebnis zählt)

1. Fehler beheben. nachfolge schließt den zurückgetretenen Chef aus (alt nie Nachfolger seiner selbst).

2. Test verschärfen, nicht lockern. Neue feste Prüfung in tests/verlauf/auswertung.py, Knessetwahlen vom 17.03.2015 bis 30.06.2018, echt 0. Grün, wenn höchstens ein Viertel der Läufe dort eine Wahl hat (S). Die bestehende Prüfung 2016 bis 2018 bleibt. Begründung ist die Abschlussbedingung "bis April 2019 nah am echten Verlauf". Eine Wahl Ende 2018 oder Anfang 2019 ist echt nah dran (die Wahl April 2019 war selbst vorgezogen), eine zweite Wahl im Jahr 2015 ist absurd.

3. Beliebtheit des Chefs folgt den Umfragen. An jedem Umfragetermin bekommt der Chef jeder Partei einen Stoß nach der Änderung des Umfrageschnitts seiner Liste seit dem letzten Termin, Startwert 0,5 je Sitz, höchstens 3 je Termin (S, eichen). Bei gemeinsamen Listen nach dem Anteil der Partei wie in beliebtheit.wahl. Gilt für alle Chefs, auch den Ministerpräsidenten. Kein Doppelzählen mit beliebtheit.wahl, die belohnt am Wahltag nur die Überraschung gegen die letzten Umfragen. Doc-Änderung eintragen (Tab Originalspiel und Politiker, Beliebtheit).

4. Schwacher Chef auch nach Umfragen. Ein Chef gilt zusätzlich als schwach, wenn der Umfrageschnitt seiner Liste mindestens ein Viertel unter ihrem letzten Wahlergebnis liegt (S). Wirkt über die bestehenden Regeln für Egoist und Karrierist (Doc Gegen den Chef). Die Sperren (Ruhe ein Jahr, Verlierer wartet, Schonfrist nach Wahlsieg) bleiben. Doc-Änderung eintragen.

5. Bonus für das Amt je Lager (deine offene Entscheidung 1). Freigegeben mit zwei Bedingungen.
   a) Nur die beiden Lager, die den Ministerpräsidenten stellen können. Arabische Listen und die Haredim als eigenes Lager bekommen keinen Bonus.
   b) Kein harter Wechsel an die stärkste Liste, sonst springt der Bonus Woche für Woche zwischen zwei fast gleich starken Listen. Innerhalb des Lagers gilt die Chance Stimmen zum Quadrat durch die Summe der Quadrate im Lager, mal Knappheit zwischen den beiden Lagern. Die stärkste Liste bekommt so das meiste, eine aufholende Herausforderin wächst stetig hinein.
   Danach den Start neu eichen. Die 7 Punkte der Union sollen aus dem Ausgangswert in diesen Bonus wandern, also Stimmen sein, die der jeweils stärksten Herausforderin folgen, nicht feste Bindung. Doc-Änderung eintragen.

6. Messen und im Bericht zeigen (Diagnose, keine festen Tests, keine Sonderregel für Awoda, Herzog oder Gabbay).
   - Umfrageverlauf der Union bzw. Awoda und von Yesh Atid 2016 bis 2018 gegen die echten Umfragen (Wikipedia, Opinion polling for the April 2019 Israeli legislative election), Mitte und Band über die Läufe.
   - Chefwechsel bei Awoda bis April 2019 (echt Juli 2017), Anteil der Läufe und Weg (Herausforderung, Rücktritt).
   - Spaltung der Union vor April 2019 (echt Januar 2019), Anteil der Läufe.
   - Anteil der Läufe, in denen im April 2019 nicht die Liste mit Awoda die stärkste Mitte-Liste ist (echt Gantz).
   - Stürze von Parteichefs je Lauf vorher und nachher. Echt 2015 bis April 2019 etwa zwei (Awoda 2017, Meretz 2018), mehr Stürze sind kein Ziel an sich.
   Gabbay als Person ist nicht nötig. Es reicht, dass irgendein Herausforderer Herzog ablösen kann, wenn die Partei in den Umfragen fällt.

7. Nachrangig, erst nach 1 bis 6 und nur, wenn es ohne neue Sonderregel geht. Heute verhandelt der Ministerpräsident nur nach, wenn die Koalition zu wenig Sitze hat. Echt hat Netanyahu 2016 mit 61 Sitzen erweitert (Gespräche mit Herzog, dann Lieberman). Prüfe, ob eine Erweiterung bei knapper Mehrheit im Doc steht oder als Mechanismus fehlt, und berichte. Nicht bauen ohne Rückfrage.

Grundregel wie bisher. Falsch herum gezeigtes Verhalten ist ein Fehler im Modell und wird im Modell behoben, nicht über Ausgangswert oder Bindung ausgeglichen. Testlauf unter 20 Minuten. Jede Doc-Änderung mit Nummer in uebergabe/doc_aenderungen.md. Bericht als Bericht Fable v10, Problemliste v10.
