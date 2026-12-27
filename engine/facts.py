"""Facts of the report, counted a second time from the EU's own files and the made-up shipments, without the notebooks. python3 facts.py ../checks/facts.json <folder with dv.xlsx, bm.xlsx, price.html>"""
import csv, html, json, os, re, sys
import openpyxl
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data"); sys.path.insert(0, D); RAW = sys.argv[2]
import settings as S  # noqa: E402
rd = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding="utf-8"))); F = []
def add(i, dax, v, tol=.02): F.append({"id": i, "dax": dax, "value": round(float(v), 6), "tol": tol, "source": "facts.py"})
def text(i, dax, want): add(i, f'IF ( {dax} = "{want}", 1, 0 )', 1)
n = lambda x: None if x in (None, "", "-", "N/A", "see below") else float(str(x).replace(",", "."))
W = openpyxl.load_workbook(os.path.join(RAW, "dv.xlsx"), data_only=True, read_only=True); V = {}
for s in W.sheetnames[2:-1]:
    for r in W[s].iter_rows(min_row=3, values_only=True):
        c = str(r[0] or "").replace(" ", "")
        if c[:4].isdigit():
            try: v = n(r[4])
            except ValueError: v = None
            if v is not None: V.setdefault(s, {})[c] = (v, str(r[5]).strip("() "))
OTH = next(s for s in V if s.startswith("_Other")); B = {}; last = None
for r in openpyxl.load_workbook(os.path.join(RAW, "bm.xlsx"), data_only=True, read_only=True)["Benchmarks"].iter_rows(min_row=2, values_only=True):
    if str(r[0] or "").strip().isdigit(): last = str(r[0]).strip(); first = n(r[2])
    if last and r[4] is not None: B[last, str(r[5] or "").strip("() ")] = (first, n(r[4]))
page = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", html.unescape(open(os.path.join(RAW, "price.html"), encoding="utf-8").read()))); PR = {int(a): float(b) for a, b in re.findall(r"Q(\d) 2026 \d+ \w+ 202\d (\d\d\.\d\d)", page)}
assert PR == S.PRICES, (PR, S.PRICES)
def eu(origin, code):
    for sheet in (origin, OTH):
        hit = [k for k in V.get(sheet, {}) if code.startswith(k)]
        if hit: k = max(hit, key=len); v, r = V[sheet][k]; return sheet, v, max(0, v * 1.1 - .975 * B[code, r][1])
P = {p[0]: p for p in S.PRODUCTS}; L = {x["code"]: x for x in rd("carbon_letter.csv")}; LP = {p[0]: p for p in S.PAPERS}
def own(prod, letter, mill): _, code, _, mat, per, making = P[prod]; return max(0, making + per * mill - .975 * (next(v[0] for k, v in B.items() if k[0] == code) + per * B[mat, LP[letter][4]][1]))
ship = rd("shipments.csv"); by = {}
for x in ship: by[x["Buyer"]] = by.get(x["Buyer"], 0) + float(x["Tonnes"])
NUM = {x["letter"]: float(x["mill_number"]) for x in rd("carbon_with_letter.csv")}; YES = {k for k, x in L.items() if x["status"] == "ACCEPTED"}; R = []
for x in ship:
    t = float(x["Tonnes"]); e = PR[(int(x["ShipDate"][5:7]) + 2) // 3] * t * (by[x["Buyer"]] > 50); a = e * eu("Malaysia", P[x["Product"]][1])[2]; o = e * own(x["Product"], x["PaperId"], NUM[x["PaperId"]] if x["PaperId"] in YES else LP[x["PaperId"]][5]); R.append((x, t, a, o if x["PaperId"] in YES else a, min(a, o)))
def block(tag, w, rows):
    f = lambda m: f"CALCULATE ( [{m}], {w} )" if w else f"[{m}]"; a, b, c = (sum(r[i] for r in rows) for i in (2, 3, 4))
    for m_, v in (("Shipments", len(rows)), ("Tonnes Shipped", sum(r[1] for r in rows)), ("No Letter", a), ("Today", b), ("All Letters", c), ("Cut So Far", a - b), ("Still To Win", b - c)): add(f"{tag} {m_}", f(m_), v)
block("all", "", R); add("per tonne today", "[Per Tonne Today]", sum(r[3] for r in R) / sum(r[1] for r in R)); add("buyers outside", "[Buyers Outside]", sum(v <= 50 for v in by.values()))
add("letters", "[Letters]", len(L)); add("accepted", "[Letters Accepted]", len(YES)); add("sent back", "[Letters Sent Back]", sum(x["status"] == "REFUSED" for x in L.values()))
for p in P: block(p, f'Product[Product] = "{p}"', [r for r in R if r[0]["Product"] == p])
for b in by: block(b, f'Buyer[Buyer] = "{b}"', [r for r in R if r[0]["Buyer"] == b]); text(b + " rule", f'CALCULATE ( [Buyer Rule], Buyer[Buyer] = "{b}" )', "Pays" if by[b] > 50 else "Too small to pay")
name = lambda k: LP[k][1] + ", " + LP[k][2].lower()
for k in L: block(k, f'Letter[Letter] = "{name(k)}"', [r for r in R if r[0]["PaperId"] == k])
win = {k: sum(r[3] - r[4] for r in R if r[0]["PaperId"] == k) for k in L}; top = max(win, key=win.get); text("next letter", "[Next Letter]", name(top)); add("next letter cut", "[Next Letter Cut]", win[top])
SHORT = {"Viet Nam": "Vietnam", "Korea, Republic of (South Korea": "South Korea"}
for p, (_, code, *_x) in P.items():
    q = f'Product[Product] = "{p}"'; h = eu("Malaysia", code); add(p + " Malaysia tonne", f"CALCULATE ( [Malaysia Tonne], {q} )", h[2] * PR[3]); add(p + " Malaysia number", f"CALCULATE ( [Malaysia EU Number], {q} )", h[1], 1e-6); add(p + " Malaysia tonne, another origin clicked", f"CALCULATE ( [Malaysia Tonne], {q}, 'Origin Cost'[Origin] = \"Japan\" )", h[2] * PR[3])
    mine = [s for s in V if s != OTH and any(code.startswith(k) for k in V[s])]; add(p + " own numbers", f"CALCULATE ( [Own Numbers], {q} )", len(mine)); text(p + " note", f"LEFT ( CALCULATE ( [Listed Note], {q} ), 19 )", "The EU file has a n" if h[0] == "Malaysia" else "The EU file has no ")
    for s in mine: o = SHORT.get(s, s.split(",")[0]); add(f"{p}, {o}", f"CALCULATE ( [Origin Tonne], {q}, 'Origin Cost'[Origin] = \"{o}\" )", eu(s, code)[2] * PR[3])
    c = [own(p, k, NUM[k]) * PR[3] for k in L if LP[k][2] == P[p][2]]; add(p + " letter low", f"CALCULATE ( [Lowest Letter Tonne], {q} )", min(c)); add(p + " letter high", f"CALCULATE ( [Highest Letter Tonne], {q} )", max(c))
    for k in L:
        if LP[k][2] == P[p][2]: add(f"{p} {k} tonne", f'CALCULATE ( [Letter Tonne], {q}, Letter[Letter] = "{name(k)}" )', own(p, k, NUM[k]) * PR[3])
json.dump({"facts": F, "outcomes": {}}, open(sys.argv[1], "w"), indent=1); print(len(F), "facts;", {f["id"]: f["value"] for f in F[:12]}, name(top), round(win[top]))
