# Standard des Spiels (Folgeauftrag zu Bericht v61 v2, Punkt 3 b, 20. Dezember 2026). G10 hält den Zielrahmen (Likud ab 29, Blau-Weiß 30,
# Haredim an der ersten Wahl bei den Stimmen, 12 von 12 feste Tests grün, nichts Absurdes), deshalb gilt alles aus G10 als Standard:
# 375 mit 364 und 386, 353, 378, 381, 382, 384, 385 mit 2,0, 387, 388, 391, 392, 393, 396, 397, 398, 399, 400 mit 223 und der Berichtigung
# der Eichung, 401 zweite Fassung, 402, 403. Die Schalter bleiben einzeln abschaltbar mit KT_OHNE=name, KT_STANDARD=alt rechnet wie vor
# diesem Stand (nur 366, 367, 370, 371). Die Eichung dazu liegt in daten/vg_fluegel_gegen.json und daten/eich_wahltag_gegen.json (s582)
import os as _os
STANDARD_AN = ("fluegel_quellen", "amt_abstimmung", "anklage_liberal", "start_neu", "neu2015_doc", "mitte_ohne_richtung", "sperre_ermittlung",
               "aerger_ziel", "lager_ziel", "fluegel_ki", "bindung_start_ziel", "liste_huerde", "rat_treu", "verzicht_runde", "ya_shinui",
               "rabbiner_liste", "zehut_fluegel", "zehut_abspaltung", "aus_ueberall", "amt_vorsprung2", "nl_likud",
               "abzug_ermittlung",   # G11 (408 FDW)
               "huerde_aufloesen_ohne_sitz",   # G12 (413, FDX Gegenvorschlag, Nachtrag 2 zu v64)
               "ruhe_startdaten",   # G13 (412, Entscheidung zu v65)
               "verhasst_grenze")   # G13 (414, Folgeauftrag zu v65 Punkt 1 a)
STANDARD_WERTE = {"KT_NEU_BONUS": "2.0", "KT_POS_ACHSEN": "S=2.67", "KT_AMT_ZWISCHEN": "0"}   # G11 (410 FDT)
if _os.environ.get("KT_STANDARD", "") != "alt":
    _an = [x for x in (_os.environ.get("KT_AN") or "").split(",") if x]
    _ohne = set(filter(None, (_os.environ.get("KT_OHNE") or "").split(",")))
    _os.environ["KT_AN"] = ",".join(dict.fromkeys(_an + [x for x in STANDARD_AN if x not in _ohne]))
    for _k, _v in STANDARD_WERTE.items(): _os.environ.setdefault(_k, _v)
