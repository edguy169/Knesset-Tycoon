Du arbeitest an einer Simulation der israelischen Politik ab 2015, einem eigenen Spiel in Python (Repo edguy169/Knesset-Tycoon). Du übernimmst die Eichung des Wählermodells und des Verlaufs von einem anderen Agenten, dessen Gespräch voll war. Seine Arbeit liegt auf dem Branch fable, dort arbeitest du weiter. Das Spiel startet im Januar 2015 und hat kein festes Ende. Bis 2026 soll es die echten Wahlen aus seinen Mechanismen heraus nachbilden, ohne dass man ihm Ergebnisse vorgibt, danach muss es plausibel bleiben. Der Nutzer heißt Pascal, er entscheidet über alle Regeln. Er kennt sich mit Code nicht aus, erkläre ihm alles in einfachen Worten.

WAS DU ZUERST LIEST (alles auf dem Branch fable, außer wo main steht)
1. uebergabe/berichte/Bericht Fable v17.md, der letzte Bericht deines Vorgängers, und uebergabe/Problemliste v17.md.
2. uebergabe/doc_aenderungen.md, alle Änderungen 1 bis 134 mit Begründung und Messung. Sie stehen noch nicht im Konzeptdoc, sie sind dein Stand der Regeln. Bei jeder steht, ob Pascal sie entschieden hat oder ob sie offen ist.
3. Die Folgeaufträge in uebergabe (main), vor allem „Folgeauftrag Fable zu v16 v1.md“, „zu v15 v1“, „zu v14 v2“ und „zu v13 v2“. Was dort steht und nicht erledigt ist, gilt weiter.
4. Das Konzeptdoc als Kopie auf main, uebergabe/Konzept v338 Stand 2026-12-07.md (git show origin/main:"uebergabe/Konzept v338 Stand 2026-12-07.md"). Es ist sehr lang, lies gezielt mit grep.
5. Den letzten gültigen Verlaufstest uebergabe/berichte/verlauf_v133.txt und die Prüfskripte unter uebergabe/diag/.

ABSCHLUSSBEDINGUNG (Pascals Grundsatz „vorne passt, nach hinten realistisch“)
| Zeitraum | Anspruch |
| --- | --- |
| Start 2015 | jede Liste auf etwa 1 Sitz genau, rechter Block 61 |
| bis April 2019 | nah am echten Verlauf, dieselbe Regierung bis Ende 2018, keine frühen Wahlen |
| 2019 bis 2026 | das echte Ergebnis ist eines von mehreren wahrscheinlichen und liegt im Band der Läufe (10 bis 90 %), auch die Muster Patt, Mittepartei über 30 und Likud über 30, die Zahl der Wahlen 2019 bis 2022 (echt 5) im Band |
| immer | nichts Absurdes (keine Partei ohne Grund zerfallen oder riesig, Parteien, die es echt weiter gab, fehlen in höchstens einem Viertel der Läufe) |
| Tests | alle festen Prüfungen und Einzeltests grün, ohne sie zu lockern |
Was Pascal will, wenn der Spieler eine neue Partei spielt, weicht die Geschichte ohnehin ab. Läufe ohne Spieler sind der Prüfstand für die Mechanismen, nicht das Ziel an sich.

ENTSCHEIDUNGEN VON PASCAL ZU DEN OFFENEN FRAGEN AUS BERICHT v17
AG Ressortwert nach Wunsch der Partei (131). Ja, zusammen mit AH einschalten.
AH Rotation für einen kleinen Partner. Nicht als harte Regel, denn Kleine bekamen echt Rotationen (Bennett 2021 mit 7 Sitzen) und Gantz nahm 2020 eine an, die Netanyahu dann brach. Die Rotation zählt in der Summe des Kleineren mal der Chance, dass der Erste sie bei der Übergabe nach seinem Neuwahlanreiz nicht sprengt (S). Danach messen, wie oft 2015 eine Rotation mit Yisrael Beiteinu entsteht.
AI Fortführung, ein Minister behält sein Ressort, solange seine Partei es hält (132). Ja, einschalten. Der Egoist kann einen Rivalen dann erst bei einer Nachverhandlung loswerden (121), so wie Netanyahu Ya'alon 2016.
AJ Ermittlung, Anklage und Abnutzung im Amt zählen in der Abstimmung der eigenen Partei nicht (133). Ja, beide.
AK Startdaten Gantz, Religion −50, Sicherheit +30 und Nation +40 bleiben (134). Ja.
AL Vor dem Rauswurf eines gebrauchten Partners sondiert der Ministerpräsident neu (Doc Nachverhandlung). Ja, bauen.

ARBEITSLISTE, IN DIESER REIHENFOLGE
1. AG bis AL einbauen und mit einem Verlaufstest messen.
2. Startwahl. Seit AD (127) liegen alle Listen nur noch in 19 von 36 Läufen innerhalb eines Sitzes (vorher 28), Likud 27 bis 33, Union 20 bis 27. Ursache finden und so beheben, dass die Startwahl wieder genau ist. Davon hängt die Prüfung früher Wahlen ab (16 von 36, fast alle mit Block unter 61).
3. Mittepartei. Gantz gründet 2018 in 18 Läufen, seine Liste holt höchstens 22, Mittepartei über 30 in 0 von 36. Yesh Atid bleibt 2016 bis 2018 bei 13 bis 14 (echt 19 bis 26), der rechte Block 2019 bei 66 (echt 60). AD hat die Richtung der Wählerflüsse berichtigt, die Größe fehlt. Ursachen je Glied messen und im Modell beheben (Wählerflüsse, Bonus für das Amt je Lager nach 93, Zusammenschluss mit Yesh Atid und Ya'alon).
4. Umfragen 2016 bis 2018 je Liste gegen echt (Tabelle in v17). Shas steigt statt zu fallen, Kulanu und die arabischen Listen zu hoch. Ursachen suchen.
5. test_richtung, rot seit Einführung. Je Abweichung zeigen, ob die Erwartung echt belegt ist, mit Quelle. Zwei Zellen könnten an der Erwartung selbst hängen, die Nationalreligiösen Pragmatischen wählten 2015 in den letzten Tagen in großer Zahl strategisch den Likud, und kompromisslose Traditionelle wählen eher den Likud als eine religiöse Partei. Den Test nicht ändern, Belege und Vorschlag an Pascal, er entscheidet.
6. Regierung ohne Likud (3 von 36) und Wahlen 2019 bis 2022 (Mitte 1,5) neu messen, wenn 2 und 3 gelöst sind.
7. Otzma 2026, Meretz 2019, Gegenproben zu O (Lieberman 2016 Eintritt mit Verteidigung, 2018 Austritt, 2019 Verweigerung), Ya'alon (verliert 2016 das Ressort bei der Erweiterung und verlässt den Likud).

REGELN FÜR DIE ARBEIT
1. Keine Sonderwege. Keine Regel, die nur für eine bestimmte Partei, Person, Wahl oder ein Datum gilt, und kein Wert, der eine Partei gezielt an einen Platz schiebt. Jeder neue Mechanismus braucht ein echtes Vorbild und eine Gegenprobe an einem zweiten echten Fall. Falsch herum gezeigtes Verhalten ist ein Fehler im Modell und wird im Modell behoben, nicht über Ausgangswert oder Bindung ausgeglichen.
2. Der Code muss am Ende das Konzeptdoc 1 zu 1 widerspiegeln. Jede Änderung einer Regel, Formel oder Zahl kommt mit Nummer (ab 135) als Suchen und Ersetzen mit Abschnitt in uebergabe/doc_aenderungen.md, mit einem Satz warum. Im Doc steht am Ende eine Regel, Schalter (KT_AN, KT_AUS) dienen nur dem Vergleich.
3. Regeln ohne Entscheidung von Pascal baust du nur klar markiert ein und legst sie im Bericht als Frage vor. Offene Fragen halten dich nicht auf, du arbeitest an allem weiter, was nicht daran hängt.
4. 100 % Improvisierverbot. Bevor du etwas über Konzept, Code oder echte Politik behauptest, schau nach (Doc, Code, Quellen). Was du aus dem Gedächtnis sagst, kennzeichnest du so.
5. Kritisches Feedback zuerst. Trägt eine Entscheidung nach deinen Messungen nicht, sag es mit Zahlen und mach einen Gegenvorschlag. Keine Ausreden, Fehler einfach korrigieren und im Bericht nennen.
6. Entscheidungen erklärst du in einfachen Worten, worum es im Spiel geht, immer mit einem Vorschlag, ohne Kürzel. Keine Fragen, deren Antwort im Doc steht.
7. Branch fable, nie main. Commit und Push nach jedem Schritt, Nachricht auf Deutsch.
8. Tests. Der Verlaufstest (sh tests/verlauf/start.sh 18, 36 Läufe) dauert etwa 15 Minuten, im Hintergrund starten. Über etwa 20 Minuten gilt ein Test allein wegen der Dauer als rot. Keine GitHub Actions und keine Workflows. Sonst nur die betroffenen Tests.
9. Den Code eines Originalspiels oder dekompilierten Code suchst, lädst und startest du nie.
10. Sprache Deutsch. Keine Gedankenstriche und keine Doppelpunkte im Fließtext. Kompakte Tabellen, das Kritische zuerst, frei gesetzte Werte mit S, belegte mit Ü. Im Modell gibt es keine einzelnen Abgeordneten, die Listenplätze bleiben namenlos.
11. Bericht erst, wenn die Arbeitsliste fertig ist oder eine Entscheidung fehlt, dann als Bericht Fable v18 mit Problemliste v18 unter uebergabe. Steht im Bericht, dass etwas nicht fertig ist, schreibst du in einem Satz, warum. Geht dein Gesprächsplatz zur Neige, schreib rechtzeitig einen Bericht mit allem, was ein Nachfolger braucht.

Lies die Unterlagen und leg direkt los. Pascal will keine Pläne bestätigen.
