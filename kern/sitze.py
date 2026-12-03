"""Sitzverteilung nach Bader-Ofer (d'Hondt) mit Hürde und Stimmteilungsabkommen."""


def dhondt(votes, seats):
    alloc = {k: 0 for k in votes}
    if not votes: return alloc   # keine Liste über der Hürde
    for _ in range(seats):
        best = max(votes, key=lambda k: (votes[k] / (alloc[k] + 1), votes[k]))
        alloc[best] += 1
    return alloc


HUERDE = 0.0325   # v338 Sperrklausel, ändert sich mit dem Gesetz

def bader_ofer(votes, others=0.0, threshold=None, seats=120, agreements=()):
    if threshold is None: threshold = HUERDE
    """votes: Liste -> Stimmen. others: Stimmen für Listen außerhalb des Modells.
    agreements: Paare von Listen, die bei den Restsitzen als eine zählen."""
    valid = sum(votes.values()) + others
    passed = {k: v for k, v in votes.items() if v >= threshold * valid}
    units, members = {}, {}
    used = set()
    for a, b in agreements:
        if a in passed and b in passed:
            key = a + " + " + b
            units[key] = passed[a] + passed[b]
            members[key] = [a, b]
            used |= {a, b}
    for k, v in passed.items():
        if k not in used:
            units[k] = v
            members[k] = [k]
    unit_seats = dhondt(units, seats)
    result = {k: 0 for k in votes}
    for u, n in unit_seats.items():
        if len(members[u]) == 1:
            result[members[u][0]] = n
        else:
            sub = dhondt({m: passed[m] for m in members[u]}, n)
            result.update(sub)
    return result


if __name__ == "__main__":
    echt = {"Likud": 985408, "Zionistische Union": 786313, "Vereinte Liste": 446583, "Yesh Atid": 371602,
            "Kulanu": 315360, "Jüdisches Heim": 283910, "Shas": 241613, "Yisrael Beiteinu": 214906,
            "UTJ": 210143, "Meretz": 165529, "Yachad": 125158}
    andere = 4210884 - sum(echt.values())
    abk = [("Likud", "Jüdisches Heim"), ("Yisrael Beiteinu", "Kulanu"), ("Zionistische Union", "Meretz"), ("Shas", "UTJ")]
    print(bader_ofer(echt, andere, agreements=abk))
