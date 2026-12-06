FOLGEAUFTRAG zu Bericht Fable v9 (Test v120, Stand e563e75). Ersetzt die Folgeaufträge zu v9 v1 und v2 vollständig. Alles aus dem ersten Auftrag und den früheren Folgeaufträgen gilt weiter, hier steht nur das Neue.

Ziel dieser Runde
Den Absturz der Arbeitspartei 2015 bis 2019 als Kettenreaktion aus allgemeinen Mechanismen entstehen lassen, so wie er echt entstand. Bisher wurde das Problem nur über die Wähler angegangen (Ausgangswert, Bonus für das Amt, Platz 1, Mittepartei) und die Sturzregeln nur in die Gegenrichtung (Netanyahu seltener stürzen, Doc-Änderung 71). Die Kette selbst hat noch niemand nachgebaut. Dafür fehlen Mechanismen, die du entwirfst. Keine Sonderregel für Awoda, Herzog, Gabbay, Livni oder Gantz. Jeder neue Mechanismus gilt für jede Partei und jede Regierung und muss im übrigen Verlauf stabil bleiben (alle festen Tests grün, ohne Lockerung, Netanyahu-Stürze höchstens wie bisher erlaubt, keine absurden Verläufe).

Befund aus meinen Probeläufen auf deinem Stand (Startwerte 1 bis 4, PYTHONHASHSEED=0, bis April 2019)
- Herzog bleibt in allen 4 Läufen Chef. Shaffir und Ashkenazi fordern heraus und verlieren.
- Herzogs Beliebtheit steht von 2015 bis 2019 fest bei 44, Lapids bei 45 (uebergabe/diag/chefs.py, Startwert 3, Awoda und Yesh Atid).
- Gabbay bleibt bei Kulanu.
- Die Zionistische Union spaltet sich in 1 von 4 Läufen. Sie hat im April 2019 21 bis 34 Sitze (echt Awoda 6).
- Lauf 1 hat Knessetwahlen im Oktober 2015, Dezember 2016 und Mai 2018, Lauf 2 im Dezember 2015. Der Verlaufstest zählt erst ab 2016 und prüft nur das 10-%-Quantil, eine zweite Wahl 2015 sieht er gar nicht.
- Fehler in kern/politiker.py. chef_nach_wahl setzt beim Rücktritt chef auf False, danach nimmt nachfolge den Zurückgetretenen wieder, weil er nicht mehr Chef ist und den höchsten Politikerwert hat (Lauf 1, 12.10.2015 "Herzog tritt nach der Niederlage zurück", direkt danach "Herzog wird Chef").

Die echte Kette (Quellen Times of Israel, Jerusalem Post, Globes, Wikipedia, selbst nachprüfen und im Bericht verlinken)
1. Mai 2015 regiert Netanyahu mit 61 Sitzen.
2. 2016 will er die Mehrheit verbreitern und verhandelt öffentlich mit Herzog über den Eintritt der Union. Die Partei zerstreitet sich darüber. Der Streit ging nicht um den Likud allein, sondern um die Regierung als Ganzes mit den Parteien rechts vom Likud. Yachimovich nannte sie in jeder Hinsicht eine rechte Regierung, in die Awoda ohne Bedingungen für Ämter hineinkriecht. Herzog selbst sagte später, die Union würde neu beraten, wenn Netanyahu sich vom Jüdischen Heim trennt. Dazu kam der Vorwurf, die Union gebe ihre Rolle als Alternative zum Likud auf (Margalit).
3. Netanyahu nimmt stattdessen Lieberman auf, Yisrael Beiteinu bekommt das Verteidigungsministerium. Ya'alon verliert es und geht, Gabbay tritt aus Protest als Minister zurück und verlässt Kulanu.
4. Die Union fällt in den Umfragen deutlich unter ihr Ergebnis, Yesh Atid liegt zeitweise vor ihr.
5. Juli 2017 Wahl des Vorsitzes. Herzog wird mit 16,8 % nur Dritter, Peretz 32,7 %, Gabbay 27,1 %, Gabbay gewinnt die Stichwahl mit 52,4 %.
6. Januar 2019 löst Gabbay die Union mit Livni auf.
7. Gantz gründet, die Wähler, die Netanyahu ablösen wollen, gehen zur stärksten Herausforderin, Awoda fällt auf 6.

Was dem Modell fehlt (nach Doc v338 und deinem Code)
- Zu 2 und 3. Der Ministerpräsident verhandelt nur nach, wenn die Koalition ihre Mehrheit verloren hat (Doc Nachverhandlung). Eine Erweiterung bei knapper Mehrheit gibt es nicht.
- Zu 2. Gespräche über einen Regierungseintritt kosten nichts. Wähler und Gruppen reagieren erst beim Eintritt (Doc Ärger über Koalitionen, Doc Gruppen bei Bündnissen, Doc-Änderung 75). Doc-Änderung 75 misst dabei nur das Lager als Etikett, nicht wie weit die ganze Regierung mit allen Partnern von den eigenen Wählern weg ist.
- Zu 4. Der Chef einer Oppositionspartei bewegt sich zwischen den Wahlen nicht. Beliebtheit ändert sich nur am Wahltag (Ergebnis gegen Erwartung), über Skandale und über das Ressort.
- Zu 5. Ein Chef gilt nur als schwach, wenn seine Partei bei der letzten Wahl Sitze verloren hat. Die Union hat 2015 Sitze gewonnen, also ist Herzog vier Jahre unangreifbar, egal was passiert.
- Zu 7. Die Stimmen gegen Netanyahu (7 Punkte der Union 2015) stecken im Ausgangswert und wandern in die Bindung, statt der stärksten Herausforderin zu folgen.

Aufgaben (Reihenfolge ist dir überlassen, Ergebnis zählt)

1. Fehler beheben. nachfolge schließt den zurückgetretenen Chef aus.

2. Test verschärfen, nicht lockern. Neue feste Prüfung in tests/verlauf/auswertung.py, Knessetwahlen vom 17.03.2015 bis 30.06.2018, echt 0. Grün, wenn höchstens ein Viertel der Läufe dort eine Wahl hat (S). Die bestehende Prüfung 2016 bis 2018 bleibt. Eine Wahl Ende 2018 oder Anfang 2019 ist echt nah dran (die Wahl April 2019 war selbst vorgezogen), eine zweite Wahl im Jahr 2015 ist absurd.

3. Mechanismus entwerfen, Erweiterung bei knapper Mehrheit. Eine Regierung mit knapper Mehrheit versucht, sich zu verbreitern, mit dem bestehenden Verhandlungssystem (wie Nachverhandlung, Angebote, Summen, verdeckter Wert), Angebote auch an Parteien des anderen Lagers. Mein Startvorschlag, ab höchstens 62 Sitzen alle 26 Wochen ein Versuch (S). Wann der Ministerpräsident das will, sollst du aus seiner Lage ableiten (Abhängigkeit von einzelnen Abgeordneten oder Partnern, rote Linien, Umfragen), nicht aus einer festen Zahl, wenn das stabil geht. Die Ressorts der Neuen gehen von bisherigen Ministern ab, deren Groll läuft über die bestehenden Regeln (gebrochene Zusage, Austritt). Vorbild Mai 2016.

4. Mechanismus entwerfen, Kosten von Gesprächen über einen Regierungseintritt. Maß ist nicht das Lager als Etikett, sondern die ganze Regierung, in die die Partei eintreten würde, mit jedem einzelnen Partner. Ein Bündnis allein mit dem Likud kostet die Union wenig, eine Regierung mit dem Jüdischen Heim und weiteren Parteien rechts davon viel. Dafür die bestehenden Größen nutzen, keine neuen.
   a) Wähler. Grundlage ist der Ärger über Koalitionen (Doc, Abschnitt Ärger über Koalitionen), sachlich nach dem Abstand jedes Partners auf Kern- und Nebenachsen und Kerninteressen, nach Identität über die Milieu-Verhältnisse. Ernsthafte Gespräche (die Partei lehnt das Angebot nicht sofort ab) kosten schon einen Teil dessen, was der Eintritt kosten würde, mein Startvorschlag die Hälfte (S). Tritt sie danach ein, gilt der volle Wert, insgesamt nicht mehr als beim Eintritt allein.
   b) Partei. Die Gruppen der Partei bekommen Groll gegen die eigene Partei und gegen den Chef nach derselben Rechnung wie bei Bündnissen (Doc, Summe eines Bündnisses, Zeile Gruppen, je Stufe Abneigung +15) und nach dem sachlichen Abstand zu den Partnern auf ihren Kernachsen, für Gespräche wieder ein Teil davon (S). Der Groll wirkt über die bestehenden Wege (Flügel, Überzeugter fordert heraus statt auszutreten, Strippenzieher, Abspaltung).
   c) Doc-Änderung 75 (Bindung mit Bedingung) prüfen. Statt Regierung des anderen Lagers als Etikett dasselbe Maß wie in a, also die ganze Regierung mit ihren Partnern. Umstellen, wenn die Gegenproben das tragen, sonst berichten, woran es scheitert.
   Die Rolle als Herausforderin geht bei einem Eintritt schon über Punkt 7 verloren (sie ist dann nicht mehr die stärkste Liste gegen den Ministerpräsidenten), nicht doppelt zählen.
   Gegenproben. Kulanu, Jüdisches Heim, Shas und UTJ treten 2015 ohne großen Ärger bei, Yisrael Beiteinu 2016 ebenso. Blau Weiß bricht 2020 nach dem Eintritt in Netanyahus Regierung. Gilt auch umgekehrt (rechte Partei in einer Regierung mit Linken, Yamina 2021).

5. Beliebtheit des Chefs folgt den Umfragen. An jedem Umfragetermin bekommt der Chef jeder Partei einen Stoß nach der Änderung des Umfrageschnitts seiner Liste seit dem letzten Termin. Mein Startvorschlag 0,5 je Sitz, höchstens 3 je Termin (S, eichen). Bei gemeinsamen Listen nach dem Anteil der Partei wie in beliebtheit.wahl. Gilt für alle Chefs, auch den Ministerpräsidenten. Kein Doppelzählen mit beliebtheit.wahl, die am Wahltag nur die Überraschung gegen die letzten Umfragen belohnt.

6. Schwacher Chef auch nach Umfragen. Ein Chef gilt zusätzlich als schwach, wenn der Umfrageschnitt seiner Liste mindestens ein Viertel unter ihrem letzten Wahlergebnis liegt (S). Wirkt über die bestehenden Regeln für Egoist und Karrierist (Doc Gegen den Chef). Prüfe auch, ob die Abstimmung über den Vorsitz die Lage spiegelt (Gruppen mit Groll gegen den Chef, Partei in den Umfragen abgestürzt). Echt verlor Herzog mit 16,8 %, im Modell gewinnt er jede Abstimmung. Die Sperren (Ruhe ein Jahr, Verlierer wartet, Schonfrist nach Wahlsieg) bleiben.

7. Bonus für das Amt je Lager (deine offene Entscheidung 1). Freigegeben mit zwei Bedingungen.
   a) Nur die beiden Lager, die den Ministerpräsidenten stellen können. Arabische Listen und die Haredim als eigenes Lager bekommen keinen Bonus.
   b) Kein harter Wechsel an die stärkste Liste, sonst springt der Bonus Woche für Woche zwischen zwei fast gleich starken Listen. Innerhalb des Lagers gilt die Chance Stimmen zum Quadrat durch die Summe der Quadrate im Lager, mal Knappheit zwischen den beiden Lagern.
   Danach den Start neu eichen. Die 7 Punkte der Union sollen aus dem Ausgangswert in diesen Bonus wandern, also Stimmen sein, die der jeweils stärksten Herausforderin folgen, nicht feste Bindung.

8. Wenn die Glieder einzeln stehen, prüfen, ob die Kette als Ganzes läuft, und Lücken mit weiteren allgemeinen Mechanismen schließen, wenn du welche findest (zum Beispiel Trennung einer gemeinsamen Liste unter einem neuen Chef, der mit dem Partner Groll hat oder ihn als Last sieht). Jeden neuen Mechanismus mit Vorbild und Gegenprobe an einem zweiten echten Fall begründen, damit er keine verkleidete Sonderregel ist. Gegenproben bieten sich an, Likud und Kulanu 2015 bis 2019 (keine Abspaltung, kein Sturz), Yesh Atid 2016 bis 2018 (Aufstieg in den Umfragen), Gantz und Lapid 2020 (Bruch von Blau Weiß nach dem Eintritt in Netanyahus Regierung).

9. Messen und im Bericht zeigen (Diagnose, keine neuen festen Tests außer Punkt 2).
   - Je Glied der Kette der Anteil der Läufe, in denen es bis April 2019 eintritt. Erweiterungsversuch des Ministerpräsidenten (echt 2016), ernsthafte Gespräche einer Partei des anderen Lagers (echt Union 2016), Chefwechsel bei Awoda (echt Juli 2017, mit Weg), Spaltung der Union (echt Januar 2019), stärkste Mitte-Liste im April 2019 nicht die Liste mit Awoda (echt Gantz).
   - Umfrageverlauf der Union bzw. Awoda und von Yesh Atid 2016 bis 2018 gegen die echten Umfragen (Wikipedia, Opinion polling for the April 2019 Israeli legislative election), Mitte und Band über die Läufe.
   - Stürze von Parteichefs je Lauf vorher und nachher. Echt 2015 bis April 2019 etwa zwei (Awoda 2017, Meretz 2018). Mehr Stürze sind kein Ziel an sich.
   - Die Kette soll ein wahrscheinlicher Verlauf sein, nicht der einzige. Gabbay als Person ist nicht nötig, irgendein Herausforderer reicht.

Grundregel wie bisher. Falsch herum gezeigtes Verhalten ist ein Fehler im Modell und wird im Modell behoben, nicht über Ausgangswert oder Bindung ausgeglichen. Jeder neue Mechanismus und jede Formel mit Nummer in uebergabe/doc_aenderungen.md, mit Abschnitt im Doc, neuem Text, Vorbild und Messung. Testlauf unter 20 Minuten. Bericht als Bericht Fable v10, Problemliste v10. Zwischenberichte nur, wenn eine Entscheidung des Nutzers nötig ist, sonst durcharbeiten, bis die Kette steht oder klar ist, woran sie scheitert.
