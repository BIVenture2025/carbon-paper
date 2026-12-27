"""get_eu_files.py - fetch the European Commission's three public files that engine/facts.py counts from. python get_eu_files.py [folder, default raw]
The Commission may correct them later. Then the figures change, and that is right."""
import os, sys, urllib.request
B = "https://taxation-customs.ec.europa.eu/"
F = {"dv.xlsx": "document/download/1c05d211-80cb-4aaa-8ef0-e08005a95d7e_en?filename=DV%20correcting%20act_final%20update_06.08.xlsx", "bm.xlsx": "document/download/9877523c-2a02-4926-a211-aefae7cf6d0d_en?filename=CBAM%20Benchmarks_20260206.xlsx", "price.html": "carbon-border-adjustment-mechanism/price-cbam-certificates_en"}
D = sys.argv[1] if len(sys.argv) > 1 else "raw"; os.makedirs(D, exist_ok=True)
for n, u in F.items():
    b = urllib.request.urlopen(urllib.request.Request(B + u, headers={"User-Agent": "Mozilla/5.0"}), timeout=120).read(); open(os.path.join(D, n), "wb").write(b); print(n, len(b), "bytes")
