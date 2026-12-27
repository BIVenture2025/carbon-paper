"""make_sample.py - 180 made-up shipments to seven made-up buyers, January to September 2026, and the seven letters. Same seed, same files."""
import csv, datetime as dt, os, random
import settings as S
H = os.path.dirname(os.path.abspath(__file__)); R = random.Random(541); D0 = dt.date(2026, 1, 5); D1 = dt.date(2026, 9, 30)
MIX = [.34, .14, .07, .20, .10, .15]; WHO = [.36, .24, .17, .12, .05, .035, .025]; SHARE = {"Wire rod": (("CP-1", .72), ("CP-2", .28)), "Steel sheet": (("CP-3", .6), ("CP-4", .4)), "Steel sections": (("CP-5", .65), ("CP-6", .35)), "Aluminium billet": (("CP-7", 1),)}
days = sorted(D0 + dt.timedelta(R.randrange((D1 - D0).days + 1)) for _ in range(180)); rows = []
for i, d in enumerate(days, 1):
    while d.weekday() == 6: d += dt.timedelta(1) if d < D1 else dt.timedelta(-1)
    p = R.choices(S.PRODUCTS, MIX)[0]; m = SHARE[p[2]]; rows.append(dict(Title=f"SH-{i:03}", ShipDate=d.isoformat(), Buyer=R.choices(S.BUYERS, WHO)[0], Product=p[0], PaperId=R.choices([x[0] for x in m], [x[1] for x in m])[0], Tonnes=f"{R.uniform(2, 12):.1f}", EUPrice=S.PRICES[(d.month - 1) // 3 + 1], RecordSource="Sample"))
def out(n, r):
    with open(os.path.join(H, n), "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, list(r[0])); w.writeheader(); w.writerows(r)
out("shipments.csv", rows)
out("papers.csv", [dict(Title=a, Mill=b, Material=c, HowMade=d, Route=e, ExpectedNumber=x, MillNumber="", Verifier="", LetterYear="", PaperStatus="NONE", RecordSource="Sample") for a, b, c, d, e, x in S.PAPERS])
if __name__ == "__main__":
    t = {}; [t.__setitem__(r["Buyer"], t.get(r["Buyer"], 0) + float(r["Tonnes"])) for r in rows]; print(len(rows), {k: round(v, 1) for k, v in t.items()}); print(sum(t.values()))
