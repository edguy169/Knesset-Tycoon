"""66 Grobe Merkmale der Politiker zum Start (Haare, Bart, Brille, Kopfbedeckung), alles andere bleibt aus dem Namen gewürfelt.
frisur Männer 0 kurz, 1 Seitenscheitel, 2 Haarkranz, 3 Glatze, 4 volles Haar. Frauen 0 kinnlang, 1 lang, 2 hochgesteckt, 3 kurz. haar ist die Farbe
vor dem Ergrauen, grau wie weit es 2015 schon grau ist (0 bis 1)."""
S, D, B, L, R_, BL = "#1E1814", "#2B211B", "#4A3222", "#6B4A2F", "#9B4A2A", "#C9A060"
def m(haar=D, grau=.5, frisur=0, bart="", brille=False, **k): return dict(haar=haar, grau=grau, frisur=frisur, bart=bart, brille=brille, **k)
SCHWARZ = "#15171E"
VORBILD = {
 "Benjamin Netanyahu": m(L, .9, 1, krawatte=True), "Moshe Ya'alon": m(B, .9, 2, brille=True), "Tzipi Hotovely": m(D, 0, 1), "Silvan Shalom": m(D, .3, 1), "Gilad Erdan": m(D, .1, 0),
 "Yisrael Katz": m(D, .7, 1), "Yuval Steinitz": m(B, .5, 1), "Miri Regev": m(S, 0, 1), "Ze'ev Elkin": m(D, .1, 0, "kurz", kopf="kippa", tuch="#2B3A67"), "Yariv Levin": m(D, .2, 0, brille=True),
 "Danny Danon": m(D, .5, 0), "Ayoob Kara": m(D, .6, 2, "schnurr"), "Gideon Sa'ar": m(D, .2, 1, brille=True), "Yehuda Glick": m(R_, .1, 2, "lang", True, kopf="kippa", tuch="#6B4A2F"), "Miriam Feirberg": m(BL, .1, 3),
 "Nir Barkat": m(L, .7, 0), "Isaac Herzog": m(D, .4, 1, krawatte=True), "Shelly Yachimovich": m(B, .1, 0), "Amir Peretz": m(D, .6, 0, "schnurr"), "Eitan Cabel": m(D, .5, 0), "Stav Shaffir": m(R_, 0, 1),
 "Itzik Shmuli": m(D, 0, 0), "Omer Bar-Lev": m(L, .9, 0), "Merav Michaeli": m(S, 0, 2, kleid=SCHWARZ), "Erel Margalit": m(D, .6, 3), "Saleh Saad": m(D, .5, 0, "schnurr"),
 "Yair Lapid": m(D, .6, 4, krawatte=False, kleid=SCHWARZ), "Ofer Shelah": m(B, .6, 3), "Yael German": m(L, .6, 3, brille=True), "Meir Cohen": m(D, .7, 0), "Yaakov Peri": m(B, 1, 1), "Ron Huldai": m(B, 1, 2),
 "Yona Yahav": m(B, 1, 1, "schnurr"), "Yehiel Lasri": m(D, .6, 0), "Moshe Kahlon": m(D, .7, 2), "Yoav Galant": m(D, .3, 0), "Avi Gabbay": m(D, .5, 0), "Eli Alalouf": m(D, 1, 1, brille=True), "Akram Hasson": m(D, .4, 0, "schnurr"),
 "Ruvik Danilovich": m(D, .1, 0), "Aryeh Deri": m(D, .5, 0, "kurz", kopf="kippa", tuch=SCHWARZ, krawatte=True), "David Azoulay": m(D, .8, 0, "lang", kopf="hut"), "Yaakov Margi": m(D, .5, 0, "kurz", kopf="kippa", tuch=SCHWARZ),
 "Naftali Bennett": m(L, .2, 2, kopf="kippa", tuch="#2B3A67"), "Ayelet Shaked": m(D, 0, 1), "Eli Ben-Dahan": m(D, .9, 0, "lang", kopf="kippa", tuch="#2B3A67"), "Avigdor Lieberman": m(L, .7, 2, "kurz"),
 "Orly Levy": m(L, 0, 1), "Hamad Amar": m(D, .4, 0, "schnurr"), "Yaakov Litzman": m(B, 1, 0, "lang", kopf="hut"), "Moshe Gafni": m(D, .9, 0, "lang", True, kopf="hut"), "Tzipi Livni": m(BL, 0, 0), "Yoel Hasson": m(D, .1, 0),
 "Zehava Gal-On": m(B, .2, 3), "Tamar Zandberg": m(B, 0, 1), "Ayman Odeh": m(D, .3, 0), "Dov Khenin": m(B, .7, 2, brille=True), "Masud Ghnaim": m(D, .3, 0, "kurz"), "Mansour Abbas": m(D, .1, 0, "kurz"),
 "Ali Sallam": m(D, .7, 0), "Jamal Zahalka": m(D, .7, 0, brille=True), "Haneen Zoabi": m(S, 0, 0), "Uri Ariel": m(B, 1, 0, "kurz", kopf="kippa", tuch="#3D4A5C"), "Bezalel Smotrich": m(D, 0, 0, "kurz", kopf="kippa", tuch="#F1EDE4"),
 "Ahmad Tibi": m(S, .1, 1, brille=True), "Eli Yishai": m(D, .5, 0, "kurz", True, kopf="kippa", tuch=SCHWARZ), "Itamar Ben-Gvir": m(D, 0, 0, "kurz", True, kopf="kippa", tuch="#F1EDE4"),
 "Benzi Gopstein": m(D, .2, 0, "lang", kopf="kippa", tuch="#F1EDE4"), "Baruch Marzel": m(D, .7, 0, "lang", kopf="kippa", tuch="#F1EDE4"), "Moshe Feiglin": m(D, .5, 0, "kurz", True, kopf="kippa", tuch="#6B4A2F"),
 "Reuven Rivlin": m(B, 1, 2, krawatte=True), "Gabi Ashkenazi": m(D, .5, 0), "Benny Gantz": m(D, .5, 0), "Ehud Barak": m(D, .7, 2), "Raed Salah": m(D, .8, 0, "lang", kopf="kippa", tuch="#F1EDE4"),
 "Daphni Leef": m(B, 0, 1), "Shimon Peres (Ruhestand)": m(B, 1, 1, krawatte=True)}
