FOLGEAUFTRAG ZU BERICHT V29. Stand a35af2e auf fable. Prompt Opus v1, seine Grundregeln und alle Folgeaufträge gelten weiter. Du arbeitest ohne Pause, bis die Abschlussbedingung erfüllt ist. Fragen stellst du im Bericht und arbeitest an allem weiter, was nicht an ihnen hängt. Ist nichts mehr übrig, baust du die Vorschläge zu den offenen Fragen hinter Schaltern, misst sie und legst die Ergebnisse vor, statt den Zug zu beenden.

PARALLELE PRÜFUNG
Ein zweiter Agent prüft gleichzeitig den ganzen Code gegen das Doc (Übergangsformeln, offene Vorschläge, die als Standard laufen, Doc-Regeln hinter Schaltern). Er ändert keinen Code und legt nur die Datei uebergabe/Pruefung Doc gegen Code v1.md auf fable ab. Du machst diese Prüfung nicht selbst und fasst die Datei nicht an. Vor jedem Push holst du mit git pull --rebase. Seine Ergebnisse bekommst du später als eigenen Folgeauftrag.

ENTSCHEIDUNGEN

1. ABWÄGUNG BEI GRÜNDUNGEN NACH DEM DOC (Widerspruch zwischen Doc und Code, keine neue Regel)
   Das Doc (Gründung durch Parteilose, Abwägung) sagt, der Parteilose vergleicht seine geschätzte Stärke aus eigenen Umfragen mit den Angeboten der Parteien. Den Wert der eigenen Partei rechnet er wie die Summe beim Beitritt, mit Nähe voll, Milieu +10 und der Aussicht als Chef, dazu die Spitze, mal der Chance über die Hürde. Er gründet, wenn das mehr ist als das beste Angebot und seine jetzige Partei. Der Code (kern/politiker.py, gruend_wert und gruendungen, im Kommentar selbst „Übergang“) rechnet nur Milieu 10 plus Spitze mal Hürdenchance gegen ein festes Angebot von 20. Eine Partei mit 4 Sitzen ist darin so viel wert wie eine mit 30, und ein Egoist gründet schon bei etwa 30 % Chance auf die Hürde. Ob sein Lager schon voll ist, zählt nur über die Hürde, und was ihm eine große Partei bieten würde, gar nicht.
   Bau.
   a. Die Aussicht als Chef wächst mit den erwarteten Sitzen am Wahltag (aus der Probeumfrage, die alle anderen Parteien einschließt) und mit der Chance aufs Mitregieren. Damit sinkt der Ertrag einer Gründung von selbst, wenn das eigene Lager schon voll ist.
   b. Das Gegenangebot ist das beste echte Angebot einer Partei an ihn (Summe beim Beitritt, mit Listenplatz und Aussicht auf ein Amt), nicht 20.
   c. Prüf dasselbe bei der Abspaltung und beim Austritt. Wer in einer Partei sitzt, vergleicht nach dem Doc mit seiner jetzigen Partei. Steht dort ebenfalls ein fester Wert, gilt dasselbe.
   d. Danach misst du die Schwelle der Bekanntheit mit 40 und mit 60. Steuern soll die Abwägung, nicht die Schwelle. Gründet ein Danon mit der richtigen Abwägung auch bei 40 nicht, legst du vor, welcher Wert ins Doc soll. Die Schwelle ist dann keine Bremse mehr, sondern nur noch die Bedingung, überhaupt bekannt genug zu sein.
   Gegenproben. Gantz gründet weiter in fast allen Läufen. Personenparteien aus dem Likud selten (echt keine 2019 bis 2022 außer Sa'ar 2020, der nach einer verlorenen Vorwahl ging). Ya'alon (Telem) und Barak (Demokratisches Israel) 2019 möglich. Orly Levy und Shelah gründeten echt als Abgeordnete. Prüf, ob sie im Spiel über Abspaltung oder Austritt gehen und ob ihre Bekanntheit zu den Quellen passt, statt die Schwelle an sie anzupassen. Likud 2019 bis 2026 im Band und ohne Abstürze, Parteien in der Knesset je Wahl 10 bis 13.

2. EREIGNIS LISTEN 7 WOCHEN VOR DER WAHL, GRÜNDUNG BIS 8 WOCHEN DAVOR (EL)
   Der Stichtag, an dem der Wahlkampf beginnt, bleibt 14 Wochen vor der Wahl (echt der 101. Tag). Das Ereignis Listen rückt von 16 auf 7 Wochen vor der Wahl, wie die echte Frist für die Listen 47 Tage vor der Wahl (im April 2019 am 21. Februar). Gründer mit Neuheitsbonus dürfen nach 192 bis 8 Wochen vor dem Ereignis Listen gründen, also etwa 15 Wochen vor der Wahl, wie Gantz (27. Dezember 2018), Bennett (29. Dezember 2018) und Sa'ar (8. Dezember 2020). Doc ändern (Ablauf vor jeder Wahl, 192) und in doc_aenderungen eintragen.
   Prüf alles, was am Ereignis Listen hängt, und zieh es sinnvoll mit (Auflösung schwacher Parteien, Abrechnung des Verdrusses, Anwerben in den 26 Wochen vor dem Ereignis Listen, Gründungsfenster, Fristen bei vorgezogenen Wahlen mit Ereignis Listen und Stichtag nach der Auflösung). Prüf außerdem Geld und Ausgabengrenze einer Partei, die kurz vor oder nach dem Stichtag gegründet wird, weil sich die Grenze nach den Sitzen am Stichtag richtet. Echt geben 2019 auch neue Listen Wahlkampfgeld aus.
   Gegenproben. Gantz beim Ereignis Listen klar vor Lapid und auf Platz 1 der gemeinsamen Liste, Blau-Weiß April 2019 etwa 35 Sitze, Mittepartei über 30 (feste Prüfung), Arbeitspartei etwa 4,4 %, Kulanu etwa 4 Sitze, Neue Rechte unter oder knapp an der Hürde, Rotation im Bereich, Wahlen 2019 bis 2022, Stimmteilungsabkommen 2 Wochen vor der Wahl unverändert, Startwahl unverändert.

3. EI nein, bleibt aus. EK später, kommt in die Problemliste mit der Frage, ob Otzma unter Ben Gvir über die Regel der Zielmilieus aus dem Chef (ziele_aus_chef) die Traditionellen erreicht. Ben Gvir stammt aus einer traditionellen Familie. Prüf das, wenn Punkt 1 und 2 erledigt sind, ohne neuen Mechanismus.

REIHENFOLGE
1. Punkt 1 bauen und messen, dann in den Standard.
2. Punkt 2 bauen und messen, dann in den Standard.
3. Beides zusammen, feste Tests grün, Dauer unter 1200 s (heute 1179, mehr Parteien kosten Zeit, dann umbauen, keine Grenze).
4. Problemliste weiter, bis die Abschlussbedingung erfüllt ist.

BERICHT
Bericht v30 und Problemliste v30, nach jedem Schritt fortschreiben, committen und pushen.
