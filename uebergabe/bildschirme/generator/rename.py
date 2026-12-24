import json, glob, re, os
from portraet import setze
P = "/home/claude/kt_design/project"
pol = json.load(open("/home/claude/kt_design/pol_namen.json", encoding="utf-8"))
pol.update({"Baruch Marzel": "Binyamin Maor", "Ali Salam": pol.get("Ali Sallam", "Adnan Sabbagh"), "Dov Zur": pol.get("Dov Tzur", "Dani Tzarfati"), "Chanoch Seibert": pol.get("Hanoch Zeibert", "Hillel Zilber")})
PARTEI = [("Zionistische Union", "HaBrit HaTzionit"), ("Vereinte Liste", "Jamia"), ("Jüdischem Heim", "HaBayit HaLeumi"), ("Jüdisches Heim", "HaBayit HaLeumi"), ("Jüdischen Heim", "HaBayit HaLeumi"),
          ("Yisrael Beiteinu", "Artzeinu"), ("Yesh Atid", "Machar"), ("Likud", "Maoz"), ("Awoda", "HaPoalim"), ("Hatnua", "HaDerech"), ("Hadash", "Chashal"),
          ("Ra'am", "Shura"), ("Balad", "Watan"), ("Ta'al", "Nida"), ("Kulanu", "Kol Echad"), ("Tkuma", "Hitchadshut"), ("Shas", "Keter Sfarad"), ("UTJ", "Brit HaTorah"),
          ("Meretz", "Oz"), ("Otzma", "Magen Yehudi"), ("Yachad", "Nachalat Avot"), ("Zehut", "Ribonut")]
TEXTE = json.load(open("/home/claude/kt_design/texte.json", encoding="utf-8"))
# Nachnamen allein, wo nur der Nachname steht
NACH = {}
for echt, fikt in pol.items():
    NACH[echt.split()[-1]] = fikt.split()[-1]
for f in glob.glob(f"{P}/*.dc.html"):
    a = open(f, encoding="utf-8").read()
    for echt in sorted(pol, key=len, reverse=True):
        a = a.replace(echt, pol[echt])
    for echt, fikt in PARTEI:
        a = re.sub(r'(?<![A-Za-zÄÖÜäöüß])' + re.escape(echt) + r'(?![A-Za-zÄÖÜäöüß])', fikt, a)
    for echt in ("Lapid", "Kahlon", "Herzog", "Netanyahu", "Livni", "Bennett", "Deri", "Lieberman", "Huldai", "Barkat"):
        a = re.sub(r'(?<![A-Za-z])' + echt + r'(?![A-Za-z])', NACH[echt], a)
    a = re.sub(r'(\d) %', '\\1\u00a0%', a)
    a = re.sub(r'(\d)\. (Januar|März|November|Oktober|Juni|Mai)(?![a-z])', '\\1.\u00a0\\2', a)
    a = re.sub(r">([^<>]+)<", lambda m: ">" + m[1].replace(m[1].strip(), TEXTE[m[1].strip()]) + "<" if m[1].strip() in TEXTE else m[0], a)
    a = setze(a, os.path.basename(f)[:-8])
    open(f, "w", encoding="utf-8").write(a)
print("umbenannt")
