"""Fiktive Geschichte Israels 1948 bis 2015 nach echtem Vorbild. Daten, Sitze und Gründe sind echt, Namen sind erfunden."""
import json
# echt, fiktiv, Bedeutung (nur Parteien, die es 2015 nicht mehr gibt)
ALT = [("Mapai","Poalei HaAretz","Arbeiter des Landes"),("Mapam","Poalim Meuchadim","Vereinte Arbeiter"),("Ahdut HaAvoda","Achvat Poalim","Bruderschaft der Arbeiter"),("Rafi","Reshimat HaBonim","Liste der Erbauer"),
 ("Alignment","Brit HaPoalim","Bund der Arbeiter"),("One Israel","Yachdav","Gemeinsam"),("Herut","HaDror","Die Freiheit"),("General Zionists","HaMerkaz HaTzioni","Das zionistische Zentrum"),("Progressive Party","HaKidma","Der Fortschritt"),
 ("Liberal Party","HaEzrach","Der Bürger"),("Independent Liberals","Ezrachim Atzmaim","Unabhängige Bürger"),("Gahal","Gush HaDror","Block der Freiheit"),("Free Centre","HaMerkaz HaAtzmai","Die unabhängige Mitte"),("National List","Reshimat HaUma","Liste der Nation"),
 ("NRP","Dat VeUma","Religion und Nation"),("Mizrachi","Merkaz HaRuach","Zentrum des Geistes"),("HaPoel HaMizrachi","Poalei HaRuach","Arbeiter des Geistes"),("United Religious Front","Chazit HaEmuna","Front des Glaubens"),
 ("Agudat Yisrael","Agudat HaTorah","Verein der Tora"),("Poalei Agudat Yisrael","Poalei HaTorah","Arbeiter der Tora"),("Religious Torah Front","Chazit HaTorah","Front der Tora"),("Degel HaTorah","Keren HaTorah","Strahl der Tora"),("Morasha","Moreshet HaTorah","Erbe der Tora"),
 ("Maki","Brit Aduma","Roter Bund"),("Rakah","Brit Aduma Chadasha","Neuer roter Bund"),("Sephardim","Edat Sfarad","Gemeinde Sefarads"),("Yemenite Association","Edat Teiman","Gemeinde der Jemeniten"),("WIZO","Nashim Tzioniot","Zionistische Frauen"),("Fighters' List","Lochamim","Kämpfer"),
 ("arabische Listen","arabische Listen","kleine Listen, verbündet mit Poalei HaAretz"),("HaOlam HaZeh","Kol HaRechov","Stimme der Straße"),("Ratz","Zchuyot","Rechte"),("Moked","Tikvat Shalom","Hoffnung auf Frieden"),("Sheli","Shalom LeKulam","Frieden für alle"),("Dash","Tnuat HaMifne","Bewegung der Wende"),("Shinui","Mifne","Wende"),
 ("Shlomtzion","Shalom BeBitachon","Frieden in Sicherheit"),("Flatto-Sharon","Reshimat Yachid","Einzelliste"),("Tehiya","HaZricha","Der Aufgang"),("Tami","Moreshet Sfarad","Erbe Sefarads"),("Telem","Tzav HaSha'a","Gebot der Stunde"),("Yahad","Lev HaUma","Herz der Nation"),("Ometz","Tushiya","Tatkraft"),("Kach","HaEgrof","Die Faust"),
 ("Progressive List for Peace","Kidma VeShalom","Fortschritt und Frieden"),("Arab Democratic Party","Karama","Würde"),("Tzomet","Parashat Drachim","Scheideweg"),("Moledet","Admat HaUma","Boden der Nation"),("Yisrael BaAliyah","Olei HaAretz","Einwanderer des Landes"),("Third Way","Shvil HaZahav","Goldener Mittelweg"),
 ("United Arab List","Shura mit Nida","gemeinsame Liste"),("Centre Party","HaMerkaz HaChadash","Die neue Mitte"),("Gesher","Kesher","Verbindung"),("One Nation","Kol HaOvdim","Stimme der Arbeitenden"),("National Union","HaLiga HaLeumit","Die nationale Liga"),("Kadima","Hal'a","Weiter"),("Gil","HaVatikim","Die Älteren"),("Yiud","Matara","Ziel"),("Independence","Derech Atzmait","Eigener Weg")]
PERS = [("David Ben-Gurion","Daniel Bar-Giora"),("Moshe Sharett","Mordechai Shamai"),("Levi Eshkol","Leib Eshed"),("Yigal Allon","Yiftach Arnon"),("Golda Meir","Gila Magen"),("Yitzhak Rabin","Yehoshua Ravid"),("Menachem Begin","Mendel Barkai"),("Yitzhak Shamir","Yechezkel Shachar"),("Ariel Sharon","Amnon Shoresh"),("Ehud Olmert","Elad Ornan"),
 ("Chaim Weizmann","Chanan Weissberg"),("Yitzhak Ben-Zvi","Yehuda Ben-Tzur"),("Zalman Shazar","Zelig Shachor"),("Ephraim Katzir","Elimelech Kedar"),("Yitzhak Navon","Yaakov Nahon"),("Chaim Herzog","Chanoch Horesh"),("Ezer Weizman","Elazar Weissberg"),("Moshe Katsav","Menashe Karmon")]
BG,SH,ES,MA,RA,BE,SR,PE,NA,BR,SO,OL = "Daniel Bar-Giora","Mordechai Shamai","Leib Eshed","Gila Magen","Yehoshua Ravid","Mendel Barkai","Yechezkel Shachar","Shmuel Perlman","Boaz Nachmani","Eitan Brosh","Amnon Shoresh","Elad Ornan"
# Wahl: Knesset, Datum, Beteiligung, Sitze
W = [
(1,"25. Januar 1949","86,9 %","Poalei HaAretz 46, Poalim Meuchadim 19, Chazit HaEmuna 16, HaDror 14, HaMerkaz HaTzioni 7, HaKidma 5, Edat Sfarad 4, Brit Aduma 4, arabische Listen 2, Lochamim 1, Nashim Tzioniot 1, Edat Teiman 1"),
(2,"30. Juli 1951","75,2 %","Poalei HaAretz 45, HaMerkaz HaTzioni 20, Poalim Meuchadim 15, Poalei HaRuach 8, HaDror 8, Brit Aduma 5, arabische Listen 5, HaKidma 4, Agudat HaTorah 3, Edat Sfarad 2, Poalei HaTorah 2, Merkaz HaRuach 2, Edat Teiman 1"),
(3,"26. Juli 1955","82,8 %","Poalei HaAretz 40, HaDror 15, HaMerkaz HaTzioni 13, Dat VeUma 11, Achvat Poalim 10, Poalim Meuchadim 9, Chazit HaTorah 6, Brit Aduma 6, HaKidma 5, arabische Listen 5"),
(4,"3. November 1959","81,6 %","Poalei HaAretz 47, HaDror 17, Dat VeUma 12, Poalim Meuchadim 9, HaMerkaz HaTzioni 8, Achvat Poalim 7, Chazit HaTorah 6, HaKidma 6, arabische Listen 5, Brit Aduma 3"),
(5,"15. August 1961","81,4 %","Poalei HaAretz 42, HaDror 17, HaEzrach 17, Dat VeUma 12, Poalim Meuchadim 9, Achvat Poalim 8, Brit Aduma 5, Agudat HaTorah 4, arabische Listen 4, Poalei HaTorah 2"),
(6,"2. November 1965","83,0 %","Brit HaPoalim 45, Gush HaDror 26, Dat VeUma 11, Reshimat HaBonim 10, Poalim Meuchadim 8, Ezrachim Atzmaim 5, Agudat HaTorah 4, arabische Listen 4, Brit Aduma Chadasha 3, Poalei HaTorah 2, Kol HaRechov 1, Brit Aduma 1"),
(7,"28. Oktober 1969","81,2 %","Brit HaPoalim 56, Gush HaDror 26, Dat VeUma 12, Agudat HaTorah 4, Ezrachim Atzmaim 4, Reshimat HaUma 4, arabische Listen 4, Brit Aduma Chadasha 3, Poalei HaTorah 2, Kol HaRechov 2, HaMerkaz HaAtzmai 2, Brit Aduma 1"),
(8,"31. Dezember 1973","78,6 %","Brit HaPoalim 51, Maoz 39, Dat VeUma 10, Chazit HaTorah 5, Ezrachim Atzmaim 4, Brit Aduma Chadasha 4, Zchuyot 3, arabische Listen 3, Tikvat Shalom 1"),
(9,"17. Mai 1977","79,2 %","Maoz 43, Brit HaPoalim 32, Tnuat HaMifne 15, Dat VeUma 12, Chashal 5, Agudat HaTorah 4, Shalom BeBitachon 2, Shalom LeKulam 2, Reshimat Yachid 1, arabische Listen 1, Poalei HaTorah 1, Zchuyot 1, Ezrachim Atzmaim 1"),
(10,"30. Juni 1981","77,8 %","Maoz 48, Brit HaPoalim 47, Dat VeUma 6, Agudat HaTorah 4, Chashal 4, HaZricha 3, Moreshet Sfarad 3, Tzav HaSha'a 2, Mifne 2, Zchuyot 1"),
(11,"23. Juli 1984","78,8 %","Brit HaPoalim 44, Maoz 41, HaZricha 5, Dat VeUma 4, Chashal 4, Keter Sfarad 4, Mifne 3, Zchuyot 3, Lev HaUma 3, Kidma VeShalom 2, Agudat HaTorah 2, Moreshet HaTorah 2, Moreshet Sfarad 1, HaEgrof 1, Tushiya 1"),
(12,"1. November 1988","79,7 %","Maoz 40, Brit HaPoalim 39, Keter Sfarad 6, Agudat HaTorah 5, Zchuyot 5, Dat VeUma 5, Chashal 4, HaZricha 3, Poalim Meuchadim 3, Parashat Drachim 2, Admat HaUma 2, Mifne 2, Keren HaTorah 2, Kidma VeShalom 1, Karama 1"),
(13,"23. Juni 1992","77,4 %","HaPoalim 44, Maoz 32, Oz 12, Parashat Drachim 8, Dat VeUma 6, Keter Sfarad 6, Brit HaTorah 4, Chashal 3, Admat HaUma 3, Karama 2"),
(14,"29. Mai 1996","79,3 %","HaPoalim 34, Maoz 32, Keter Sfarad 10, Dat VeUma 9, Oz 9, Olei HaAretz 7, Chashal 5, Brit HaTorah 4, Shvil HaZahav 4, Shura mit Nida 4, Admat HaUma 2"),
(15,"17. Mai 1999","78,7 %","Yachdav 26, Maoz 19, Keter Sfarad 17, Oz 10, Olei HaAretz 6, Mifne 6, HaMerkaz HaChadash 6, Dat VeUma 5, Brit HaTorah 5, Shura mit Nida 5, HaLiga HaLeumit 4, Artzeinu 4, Chashal 3, Watan 2, Kol HaOvdim 2"),
(16,"28. Januar 2003","67,8 %","Maoz 38, HaPoalim 19, Mifne 15, Keter Sfarad 11, HaLiga HaLeumit 7, Oz 6, Dat VeUma 6, Brit HaTorah 5, Chashal 3, Kol HaOvdim 3, Watan 3, Olei HaAretz 2, Shura mit Nida 2"),
(17,"28. März 2006","63,5 %","Hal'a 29, HaPoalim 19, Maoz 12, Keter Sfarad 12, Artzeinu 11, HaLiga HaLeumit 9, HaVatikim 7, Brit HaTorah 6, Oz 5, Shura mit Nida 4, Chashal 3, Watan 3"),
(18,"10. Februar 2009","64,7 %","Hal'a 28, Maoz 27, Artzeinu 15, HaPoalim 13, Keter Sfarad 11, Brit HaTorah 5, HaLiga HaLeumit 4, Shura mit Nida 4, Chashal 4, HaBayit HaLeumi 3, Oz 3, Watan 3"),
(19,"22. Januar 2013","67,8 %","Maoz mit Artzeinu 31, Machar 19, HaPoalim 15, HaBayit HaLeumi 12, Keter Sfarad 11, Brit HaTorah 7, HaDerech 6, Oz 6, Shura mit Nida 4, Chashal 4, Watan 3, Hal'a 2")]
WAHLEN = []
for n, d, b, s in W:
    e = [(x.rsplit(" ", 1)[0], int(x.rsplit(" ", 1)[1])) for x in s.split(", ")]
    assert sum(v for _, v in e) == 120, (n, sum(v for _, v in e))
    WAHLEN.append({"knesset": n, "datum": d, "beteiligung": b, "sitze": e})
K1="Poalei HaAretz, Chazit HaEmuna, HaKidma, Edat Sfarad"; K7="Poalei HaAretz, Dat VeUma, Poalim Meuchadim, Achvat Poalim, HaKidma"; K10="Poalei HaAretz, Dat VeUma, Achvat Poalim, Poalei HaTorah"; K4="Poalei HaAretz, HaMerkaz HaTzioni, HaKidma, Merkaz HaRuach, Poalei HaRuach"
K13="Brit HaPoalim, Dat VeUma, Poalim Meuchadim, Ezrachim Atzmaim, Poalei HaTorah, ab 1967 Gush HaDror und Reshimat HaBonim"; K19="Maoz, Dat VeUma, Agudat HaTorah, Moreshet Sfarad, Tzav HaSha'a, HaZricha"; K21="Brit HaPoalim, Maoz, Dat VeUma, Agudat HaTorah, Keter Sfarad, Mifne, Tushiya"; K25="HaPoalim, Oz, Keter Sfarad, Matara"
REG = [
("vorläufig",BG,"Poalei HaAretz","Poalei HaAretz, Poalim Meuchadim, Poalei HaRuach, Merkaz HaRuach, HaMerkaz HaTzioni, Agudat HaTorah, Edat Sfarad","14. Mai 1948","10. März 1949","erste Wahl"),
("1.",BG,"Poalei HaAretz",K1,"10. März 1949","1. November 1950","Rücktritt, Streit über den Zuschnitt der Ministerien"),
("2.",BG,"Poalei HaAretz",K1,"1. November 1950","8. Oktober 1951","verlorene Abstimmung über religiöse Schulen, Neuwahl"),
("3.",BG,"Poalei HaAretz","Poalei HaAretz, Merkaz HaRuach, Poalei HaRuach, Agudat HaTorah, Poalei HaTorah","8. Oktober 1951","24. Dezember 1952","religiöse Parteien treten aus"),
("4.",BG,"Poalei HaAretz",K4,"24. Dezember 1952","26. Januar 1954","Ministerpräsident zieht sich zurück"),
("5.",SH,"Poalei HaAretz",K4,"26. Januar 1954","29. Juni 1955","HaMerkaz HaTzioni verweigert das Vertrauen"),
("6.",SH,"Poalei HaAretz","Poalei HaAretz, Merkaz HaRuach, Poalei HaRuach","29. Juni 1955","3. November 1955","Wahl"),
("7.",BG,"Poalei HaAretz",K7,"3. November 1955","7. Januar 1958","Rücktritt, Geheimnisse aus dem Kabinett wurden bekannt"),
("8.",BG,"Poalei HaAretz",K7,"7. Januar 1958","17. Dezember 1959","Streit über Waffen an Westdeutschland, Neuwahl"),
("9.",BG,"Poalei HaAretz",K7,"17. Dezember 1959","2. November 1961","Affäre im Verteidigungsministerium, Neuwahl"),
("10.",BG,"Poalei HaAretz",K10,"2. November 1961","26. Juni 1963","Rücktritt des Ministerpräsidenten"),
("11.",ES,"Poalei HaAretz",K10,"26. Juni 1963","22. Dezember 1964","Rücktritt, Streit in der eigenen Partei"),
("12.",ES,"Poalei HaAretz",K10,"22. Dezember 1964","12. Januar 1966","Wahl"),
("13.",ES,"Brit HaPoalim",K13,"12. Januar 1966","17. März 1969","Tod des Ministerpräsidenten"),
("14.",MA,"Brit HaPoalim","Brit HaPoalim, Gush HaDror, Dat VeUma, Ezrachim Atzmaim","17. März 1969","15. Dezember 1969","Wahl"),
("15.",MA,"Brit HaPoalim","Brit HaPoalim, Dat VeUma, Ezrachim Atzmaim, bis 1970 Gush HaDror","15. Dezember 1969","10. März 1974","Wahl"),
("16.",MA,"Brit HaPoalim","Brit HaPoalim, Dat VeUma, Ezrachim Atzmaim","10. März 1974","3. Juni 1974","Rücktritt nach dem Bericht zum Jom-Kippur-Krieg"),
("17.",RA,"Brit HaPoalim","Brit HaPoalim, Ezrachim Atzmaim, Zchuyot, ab Oktober 1974 Dat VeUma","3. Juni 1974","20. Juni 1977","Bruch mit Dat VeUma, Neuwahl"),
("18.",BE,"Maoz","Maoz, Dat VeUma, Agudat HaTorah, Tnuat HaMifne","20. Juni 1977","5. August 1981","Wahl"),
("19.",BE,"Maoz",K19,"5. August 1981","10. Oktober 1983","Rücktritt des Ministerpräsidenten"),
("20.",SR,"Maoz",K19,"10. Oktober 1983","13. September 1984","Moreshet Sfarad fordert Neuwahl"),
("21.",PE,"Brit HaPoalim",K21,"13. September 1984","20. Oktober 1986","vereinbarter Wechsel im Amt"),
("22.",SR,"Maoz",K21,"20. Oktober 1986","22. Dezember 1988","Wahl"),
("23.",SR,"Maoz","Maoz, Brit HaPoalim, Dat VeUma, Keter Sfarad, Agudat HaTorah, Keren HaTorah","22. Dezember 1988","11. Juni 1990","Misstrauensvotum"),
("24.",SR,"Maoz","Maoz, Dat VeUma, Keter Sfarad, Agudat HaTorah, Keren HaTorah, HaZricha, Parashat Drachim, Admat HaUma","11. Juni 1990","13. Juli 1992","rechte Partner treten aus, Neuwahl"),
("25.",RA,"HaPoalim",K25,"13. Juli 1992","22. November 1995","Ministerpräsident ermordet"),
("26.",PE,"HaPoalim","HaPoalim, Oz, Matara","22. November 1995","18. Juni 1996","Wahl"),
("27.",NA,"Maoz","Maoz mit Kesher und Parashat Drachim, Keter Sfarad, Dat VeUma, Olei HaAretz, Shvil HaZahav, Brit HaTorah","18. Juni 1996","6. Juli 1999","Mehrheit verloren, Neuwahl"),
("28.",BR,"Yachdav","Yachdav, Keter Sfarad, Oz, Olei HaAretz, HaMerkaz HaChadash, Dat VeUma, Brit HaTorah","6. Juli 1999","7. März 2001","Rücktritt, Direktwahl verloren"),
("29.",SO,"Maoz","Maoz, HaPoalim, Keter Sfarad, HaMerkaz HaChadash, Dat VeUma, Brit HaTorah, Olei HaAretz, HaLiga HaLeumit mit Artzeinu","7. März 2001","28. Februar 2003","HaPoalim tritt aus, Neuwahl"),
("30.",SO,"Maoz, ab 2005 Hal'a","Maoz, Mifne, HaLiga HaLeumit, Dat VeUma, später HaPoalim und Agudat HaTorah","28. Februar 2003","4. Mai 2006","Spaltung von Maoz, Schlaganfall des Ministerpräsidenten, Neuwahl"),
("31.",OL,"Hal'a","Hal'a, HaPoalim, Keter Sfarad, HaVatikim, bis 2008 Artzeinu","4. Mai 2006","31. März 2009","Rücktritt wegen Ermittlungen, Neuwahl"),
("32.",NA,"Maoz","Maoz, Artzeinu, Keter Sfarad, HaPoalim (später Derech Atzmait), HaBayit HaLeumi, Brit HaTorah","31. März 2009","18. März 2013","Streit über den Haushalt, Neuwahl"),
("33.",NA,"Maoz","Maoz, Artzeinu, Machar, HaBayit HaLeumi, HaDerech","18. März 2013","14. Mai 2015","zwei Minister entlassen, Neuwahl")]
PRAES = [("Chanan Weissberg","Februar 1949","November 1952","im Amt gestorben"),("Yehuda Ben-Tzur","Dezember 1952","April 1963","im Amt gestorben"),("Zelig Shachor","Mai 1963","Mai 1973","Ende der Amtszeit"),("Elimelech Kedar","Mai 1973","Mai 1978","Ende der Amtszeit"),("Yaakov Nahon","Mai 1978","Mai 1983","Ende der Amtszeit"),
 ("Chanoch Horesh","Mai 1983","Mai 1993","Ende der Amtszeit"),("Elazar Weissberg","Mai 1993","Juli 2000","Rücktritt"),("Menashe Karmon","August 2000","Juli 2007","Rücktritt wegen Ermittlungen"),("Shmuel Perlman","Juli 2007","Juli 2014","Ende der Amtszeit"),("Rafael Rubin","Juli 2014","","")]
MP = [(BG,"Poalei HaAretz","Mai 1948","Januar 1954"),(SH,"Poalei HaAretz","Januar 1954","November 1955"),(BG,"Poalei HaAretz","November 1955","Juni 1963"),(ES,"Poalei HaAretz, dann Brit HaPoalim","Juni 1963","Februar 1969"),("Yiftach Arnon (vorläufig)","Brit HaPoalim","Februar 1969","März 1969"),(MA,"Brit HaPoalim","März 1969","Juni 1974"),(RA,"Brit HaPoalim","Juni 1974","Juni 1977"),(BE,"Maoz","Juni 1977","Oktober 1983"),(SR,"Maoz","Oktober 1983","September 1984"),
 (PE,"Brit HaPoalim","September 1984","Oktober 1986"),(SR,"Maoz","Oktober 1986","Juli 1992"),(RA,"HaPoalim","Juli 1992","November 1995"),(PE,"HaPoalim","November 1995","Juni 1996"),(NA,"Maoz","Juni 1996","Juli 1999"),(BR,"Yachdav","Juli 1999","März 2001"),(SO,"Maoz, dann Hal'a","März 2001","April 2006"),(OL,"Hal'a","April 2006","März 2009"),(NA,"Maoz","März 2009","")]
PART = {
"Maoz":[("1948","Mendel Barkai gründet HaDror"),("1965","HaDror und HaEzrach bilden Gush HaDror"),("1973","Gush HaDror, HaMerkaz HaAtzmai und Reshimat HaUma schließen sich zu Maoz zusammen, 39 Sitze"),("1977","erster Wahlsieg, Mendel Barkai wird Ministerpräsident"),("1983","Yechezkel Shachar folgt als Vorsitzender und Ministerpräsident"),("1984","Regierung mit Brit HaPoalim, Wechsel im Amt nach zwei Jahren"),("1992","Wahlniederlage, 32 Sitze"),("1993","Boaz Nachmani wird Vorsitzender"),("1996","Boaz Nachmani wird Ministerpräsident"),("1999","Wahlniederlage, Amnon Shoresh wird Vorsitzender"),("2003","38 Sitze"),("2005","Amnon Shoresh verlässt Maoz und gründet Hal'a, Boaz Nachmani wird wieder Vorsitzender"),("2006","nur 12 Sitze"),("2009","Boaz Nachmani wird wieder Ministerpräsident"),("2013","gemeinsame Liste mit Artzeinu, 31 Sitze")],
"HaPoalim":[("1930","Gründung als Poalei HaAretz"),("1949","46 Sitze, Daniel Bar-Giora ist Ministerpräsident"),("1965","Liste Brit HaPoalim mit Achvat Poalim, Reshimat HaBonim spaltet sich ab"),("1968","Zusammenschluss mit Achvat Poalim und Reshimat HaBonim zu HaPoalim"),("1969","56 Sitze mit Poalim Meuchadim, das beste Ergebnis aller Zeiten"),("1977","erstmals in der Opposition"),("1992","Yehoshua Ravid gewinnt, 44 Sitze"),("1995","Ministerpräsident Yehoshua Ravid wird ermordet"),("1999","Eitan Brosh gewinnt mit der Liste Yachdav"),("2011","Eitan Brosh gründet Derech Atzmait"),("2013","15 Sitze, Ilan Horesh wird Vorsitzender")],
"HaBayit HaLeumi":[("1902","Gründung der Vorläuferin Merkaz HaRuach"),("1956","Merkaz HaRuach und Poalei HaRuach werden Dat VeUma"),("1977","12 Sitze, erstmals Regierung mit Maoz"),("2008","Dat VeUma geht in HaBayit HaLeumi auf"),("2009","3 Sitze"),("2012","Netanel Barzilai wird Vorsitzender"),("2013","12 Sitze mit Hitchadshut")],
"Keter Sfarad":[("1984","Gründung, 4 Sitze"),("1990","Avraham Dadon fädelt das Misstrauensvotum gegen Yechezkel Shachar mit ein"),("1999","17 Sitze, das beste Ergebnis"),("2013","11 Sitze, Avraham Dadon kehrt als Vorsitzender zurück")],
"Brit HaTorah":[("1912","Gründung der Vorläuferin Agudat HaTorah"),("1988","Keren HaTorah spaltet sich ab"),("1992","Agudat HaTorah und Keren HaTorah treten als Brit HaTorah an, 4 Sitze"),("2013","7 Sitze")],
"Oz":[("1973","Zchuyot zieht mit 3 Sitzen ein"),("1992","Zchuyot, Poalim Meuchadim und Mifne bilden Oz, 12 Sitze"),("2009","3 Sitze"),("2012","Zehavit Gilad wird Vorsitzende"),("2013","6 Sitze")],
"Artzeinu":[("1999","Arkady Lebedev gründet Artzeinu, 4 Sitze"),("2006","11 Sitze"),("2009","15 Sitze, Arkady Lebedev wird Außenminister"),("2013","gemeinsame Liste mit Maoz")],
"Chashal":[("1948","Gründung der Vorläuferin Brit Aduma"),("1965","Spaltung in Brit Aduma und Brit Aduma Chadasha"),("1977","Brit Aduma Chadasha tritt mit Partnern als Chashal an, 5 Sitze"),("2013","4 Sitze")],
"Shura":[("1996","Gründung, Liste mit Karama, 4 Sitze"),("2006","gemeinsame Liste mit Nida"),("2013","4 Sitze mit Nida")],"Watan":[("1995","Gründung"),("1999","2 Sitze"),("2013","3 Sitze")],"Nida":[("1996","Amin Tarabin gründet Nida"),("2006","gemeinsame Liste mit Shura")],
"HaDerech":[("2012","Talia Levanon verlässt Hal'a und gründet HaDerech"),("2013","6 Sitze"),("Dezember 2014","Talia Levanon wird entlassen, gemeinsame Liste mit HaPoalim")],"Kol Echad":[("2014","Meni Kadosh, früher Maoz, gründet Kol Echad")],
"Machar":[("2012","Yoav Linder gründet Machar"),("2013","19 Sitze, Eintritt in die Regierung"),("Dezember 2014","Yoav Linder wird entlassen, die Regierung zerbricht")],"Hitchadshut":[("1998","Gründung als Teil von HaLiga HaLeumit"),("2013","gemeinsame Liste mit HaBayit HaLeumi")]}
if __name__ == "__main__":
    json.dump({"hinweis":"Fiktive Geschichte vor dem Start, nach echtem Vorbild. Daten, Sitze und Gründe echt, Namen erfunden.","namen_parteien":ALT,"namen_personen":PERS,"wahlen":WAHLEN,"regierungen":[dict(zip(("nr","ministerpraesident","partei","koalition","von","bis","ende"),r)) for r in REG],"praesidenten":PRAES,"ministerpraesidenten":MP,"parteien":PART}, open("/home/claude/kt_design/chronik_vor_2015.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
