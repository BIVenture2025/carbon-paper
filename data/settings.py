"""Every choice in one place. Factory, mills, buyers, shipments and letters are made up. EU values, benchmarks and prices are real."""
YEAR, MARKUP, FACTOR = 2026, 1.10, 0.975                  # 10% on top of an EU value in 2026; share of the EU benchmark that is still free in 2026 (97.5%)
LIMIT = 50                                                # tonnes a year: a buyer at or under it is outside the rule
PRICES = {1: 75.36, 2: 75.28, 3: 82.32}                   # EUR per certificate, by quarter of 2026, European Commission
OTHER = "Other countries"
# product: name, customs code, material it is made from, customs code of the material, tonnes of material per tonne, own making (t CO2 per tonne, made up)
PRODUCTS = [("Hex bolts", "73181582", "Wire rod", "72139149", 1.05, 0.08), ("Nuts", "73181692", "Wire rod", "72139149", 1.05, 0.08), ("Washers", "73182200", "Steel sheet", "72083900", 1.05, 0.08),
            ("Steel brackets", "73269098", "Steel sheet", "72083900", 1.05, 0.08), ("Steel frames", "73089098", "Steel sections", "72163310", 1.05, 0.08), ("Aluminium profiles", "76042990", "Aluminium billet", "76012040", 1.06, 0.12)]
# letter: id, mill, material, how the mill makes it, letter of the EU route, number the mill expects (t CO2 per tonne, made up)
PAPERS = [("CP-1", "Northmill", "Wire rod", "Blast furnace", "C", 2.25), ("CP-2", "Rivermill", "Wire rod", "Scrap furnace", "E", 0.35), ("CP-3", "Northmill", "Steel sheet", "Blast furnace", "C", 2.30), ("CP-4", "Harbourmill", "Steel sheet", "Blast furnace", "C", 2.15),
          ("CP-5", "Harbourmill", "Steel sections", "Blast furnace", "C", 2.20), ("CP-6", "Rivermill", "Steel sections", "Scrap furnace", "E", 0.38), ("CP-7", "Lakeside Smelter", "Aluminium billet", "First-time aluminium", "K", 1.65)]
BUYERS = ["Hamburg buyer", "Rotterdam buyer", "Gdansk buyer", "Lyon buyer", "Genoa buyer", "Bilbao buyer", "Aarhus buyer"]
