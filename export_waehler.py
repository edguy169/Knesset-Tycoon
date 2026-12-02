"""Einmaliger Export des geeichten Wählermodells (Stand ar1) in Datendateien für den Spielkern."""
import sys, json
sys.path.insert(0, "/home/claude/scripts/b10"); sys.path.insert(0, "/home/claude/scripts/rechentest")
import os; os.chdir("/home/claude/scripts/b10")
src = open("kommunal_sim.py", encoding="utf-8").read(); src = src[:src.index("MAYOR =")]
sys.argv = ["x"]; exec(src)
WB = G["WBET"] if "WBET" in G else {}
reg = {r: {"wb": R["wb"], "anteile": R["anteile"]} for r, R in D["regionen"].items()}
np.savez_compressed("/home/claude/spiel/daten/waehler_2015.npz", u=np.where(np.isfinite(u), u, -1e9), ok=V["ok"], wts=V["wts"], tau=tau, cw=cw)
json.dump({"parteien": PART, "gruppen": GR, "listen_namen": LN, "partei_liste": [int(x) for x in PL], "listen": G["LISTEN"], "asc": asc,
           "eta": P["eta"], "zeta": P["zeta"], "regionen": reg, "anteile": D["anteile"], "beteiligung": D["beteiligung"],
           "tfak": WB.get("tfak", {})}, open("/home/claude/spiel/daten/waehler_2015.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
print(len(PART), len(GR), u.shape, list(reg)[:5], G["LISTEN"])
