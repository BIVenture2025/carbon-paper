#!/usr/bin/env python3
"""provision_sp.py - three lists on the site: products with the EU values, letters, and shipments, with the made-up rows. Creates only what is missing, loads only an empty list, reads every value back. m365 must be signed in.
provision_sp.py [--site] [--load]"""
import csv, datetime as dt, json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(H, "..", "data"); SCH = json.load(open(os.path.join(H, "schema.json"), encoding="utf-8")); SITE = SCH["site"]; NOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
q = lambda s: '"' + str(s).replace('"', '\\"') + '"'
def m(*a, check=True):
    p = subprocess.run("m365 " + " ".join(a), shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NOW)
    if check and p.returncode: raise RuntimeError(" ".join(a)[:200] + " | " + p.stderr[-500:])
    return p.stdout if p.returncode == 0 else None
js = lambda *a: json.loads(m(*a, "--output json") or "[]")
XML = {"DateOnly": "Type='DateTime' Format='DateOnly'", "DateTime": "Type='DateTime' Format='DateTime'", "Number": "Type='Number'", "Note": "Type='Note' NumLines='6' RichText='FALSE'", "Text": "Type='Text' MaxLength='255'", "Photo": "Type='Thumbnail'"}
if "--site" in sys.argv:
    if m("spo site get", "--url", q(SITE), check=False) is None: print("site", m("spo site add", "--type CommunicationSite", "--url", q(SITE), "--title", q("Factory Floor (made-up factory, sample data)"), "--lcid 1033").strip())
    print("zone before", m("request --method get --url", q(SITE + "/_api/web/regionalsettings/timezone"), "--accept", q("application/json;odata=nometadata"), check=False))
res = {}; tmp = tempfile.mkdtemp(); have = {l["Title"] for l in js("spo list list", "--webUrl", q(SITE), "--properties Title")}
for name, L in SCH["lists"].items():
    if name not in have: m("spo list add", "--webUrl", q(SITE), "--title", q(name), "--baseTemplate GenericList")
    there = {f["InternalName"] for f in js("spo field list", "--webUrl", q(SITE), "--listTitle", q(name), "--query", q("[].{InternalName:InternalName}"))}
    for c, k in L["columns"].items():
        if c not in there: m("spo field add", "--webUrl", q(SITE), "--listTitle", q(name), "--xml", q(f"<Field {XML[k]} DisplayName='{c}' Name='{c}' StaticName='{c}'/>"))
    for c in L["index"]: m("spo field set", "--webUrl", q(SITE), "--listTitle", q(name), "--internalName", q(c), "--Indexed true")
    n0 = int(js("spo list get", "--webUrl", q(SITE), "--title", q(name), "--properties ItemCount")["ItemCount"])
    want = list(csv.DictReader(open(os.path.join(DATA, L["source"]), encoding="utf-8")))
    if "--load" in sys.argv and n0 == 0:
        f = os.path.join(tmp, "x.csv"); cols = ["Title"] + [c for c in L["columns"] if any(str(r.get(c, "")) for r in want)]
        with open(f, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh); w.writerow(cols)
            for r in want: w.writerow([(str(r.get(c, "")) + {"DateOnly": " 12:00:00", "DateTime": ":00"}.get(L["columns"].get(c), "")) if str(r.get(c, "")) else "" for c in cols])
        m("spo listitem batch add", "--webUrl", q(SITE), "--listTitle", q(name), "--filePath", q(f))
    F = [c for c, k in L["columns"].items() if k != "Photo"]; got = js("spo listitem list", "--webUrl", q(SITE), "--listTitle", q(name), "--fields", q(",".join(["Id", "Title"] + F))); by = {g["Title"]: g for g in got}; bad = []; cells = miss = 0
    for r in want:
        g = by.get(r["Title"])
        if g is None: miss += 1; continue
        for c in F:
            k = L["columns"][c]; a, b = str(r.get(c, "") or ""), g.get(c); cells += 1
            if k == "Number": ok = (a == "" and b is None) or (a != "" and b is not None and float(a) == float(b))
            elif k in ("DateOnly", "DateTime"):
                loc = (dt.datetime.fromisoformat(b.replace("Z", "+00:00")).replace(tzinfo=None) + dt.timedelta(hours=8)).strftime("%Y-%m-%d %H:%M") if b else ""; ok = a == (loc if k == "DateTime" else loc[:10])
            else: ok = a == (b or "")
            if not ok and len(bad) < 5: bad.append((r["Title"], c, a, b))
    res[name] = dict(was=n0, source=len(want), items=len(got), first_id=min([g["Id"] for g in got], default=None), last_id=max([g["Id"] for g in got], default=None), missing=miss, cells_compared=cells, different=bad); print(name, res[name], flush=True)
json.dump(res, open(os.path.join(H, "provision_result.json"), "w"), indent=1)
