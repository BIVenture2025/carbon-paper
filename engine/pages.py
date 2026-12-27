"""The four pages, built with kit/lib/ds_kit.py. All pages use the Finance profile, palette Ink."""
FOOT = "Shipments, buyers, mills and letters are made up. EU values and prices: European Commission, CC BY 4.0. Weekend Project 7 of 10, Yeong Wai Son"
def pages(D, P):
    s, b, num = P.s, P.b, P.num
    K = lambda **k: D.Kit("ink", "finance", base_profile="finance", **k)
    NAV = 480; out = {}
    def tiles(k, box):
        t = k.t
        return k._v("slProduct", "slicer", box, {"queryState": {"Values": {"projections": [{**k.col("Product", "Product"), "active": True}]}}},
                 {"data": [{"properties": {"mode": s("Basic")}}], "selection": [{"properties": {"singleSelect": b(True), "strictSingleSelect": b(True)}}],
                  "general": [{"properties": {"orientation": num(1), "filter": {"filter": {"Version": 2, "From": [{"Name": "p", "Entity": "Product", "Type": 0}], "Where": [{"Condition": {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "p"}}, "Property": "Product"}}], "Values": [[{"Literal": {"Value": "'Hex bolts'"}}]]}}}]}}}}],
                  "header": [{"properties": {"show": b(True), "text": s("One tonne of what?"), "textSize": num(t["size"]["body"]), "fontFamily": s(t["text"]), "fontColor": P.color(t["ink_2"])}}],
                  "items": [{"properties": {"textSize": num(t["size"]["body"]), "fontFamily": s(t["text"]), "fontColor": P.color(t["ink"])}}]}, alt="Pick one of the six products.")
    # ------------------------------------------------ 1 The bill
    k = K(header=48); g = k.grid; g.row("cards", k.t["card_px"], section=False); g.row("main", None)
    out["PageBill"] = ("The bill", k, k.shell("Headline Bill", ("text", "January to September 2026. " + FOOT), nav_width=NAV) + [
        k.card("kpis", g.at("cards", 0, 12), [("No Letter", "No letters: the EU's numbers", "Ref No Letter"), ("Today", "Today", "Ref Today"), ("All Letters", "With every letter", "Ref All"), ("Buyers Outside", "Buyers who pay nothing", "Ref Outside")],
               "Four figures: the bill with no letters, today, with every letter, and buyers who pay nothing."),
        k.chart("products", "clusteredBarChart", g.at("main", 0, 6), k.col("Product", "Product"), [k.m("No Letter", "No letters"), k.m("Today", "Today")], ("text", "The bill by product, euros"), ("text", "Without letters, and with the ones accepted so far"), "Bar chart of the bill by product, with no letters and today.", colours=["ink_3", "anchor"], legend=True, labels=True, units=1, precision=0, sort=P.by_measure("_Measures", "No Letter")),
        k.table("buyers", g.at("main", 6, 6), [k.col("Buyer", "Buyer"), k.m("Tonnes Shipped", "Tonnes"), k.m("No Letter", "No letters, €"), k.m("Today", "Today, €"), k.m("Buyer Rule", "EU rule")], ("text", "The buyer in Europe pays"), ("text", "And will ask us why. A buyer at or under 50 tonnes a year is outside the rule"),
                "Table of the buyers with tonnes, the bill with no letters and today, and if the buyer pays.", sort=P.by_measure("_Measures", "No Letter"), words=("Buyer Rule",))])
    # ------------------------------------------------ 2 Which letter
    k = K(header=48); g = k.grid; g.row("cards", k.t["card_px"], section=False); g.row("main", None)
    out["PageLetters"] = ("Which letter", k, k.shell("Headline Letters", ("text", "January to September 2026. " + FOOT), nav_width=NAV) + [
        k.card("kpis", g.at("cards", 0, 12), [("Cut So Far", "Cut so far", "Ref Cut"), ("Still To Win", "Still to win", "Ref Still"), ("Letters Accepted", "Letters accepted", "Ref Accepted"), ("Letters Sent Back", "Letters sent back", "Ref Back")],
               "Four figures: cut so far, still to win, letters accepted, and letters sent back."),
        k.chart("cuts", "barChart", g.at("main", 0, 5), k.col("Letter", "Letter"), [k.m("Cut So Far", "Cut so far"), k.m("Still To Win", "Could still cut")], ("text", "What each letter is worth, euros"), ("text", "At the number the mill expects, until its letter is accepted"), "Stacked bar chart of what each letter cut or could still cut.", colours=["anchor", "ink_3"], legend=True, value_axis=True, units=1, precision=0, sort={"sort": P.by_measure("_Measures", "Cut So Far")["sort"] + P.by_measure("_Measures", "Still To Win")["sort"]}),
        k.table("letters", g.at("main", 5, 7), [k.col("Letter", "Mill"), k.col("Letter", "Material"), k.col("Letter", "How it is made"), k.m("Shipments", "Shipments"), k.m("No Letter", "No letter, €"), k.m("All Letters", "With letter, €"), k.col("Letter", "Answer")], ("text", "The letters"), ("text", "A letter counts only after a person has accepted it"),
                "Table of the letters with mill, material, shipments, cost without and with the letter, and the answer.", sort=P.by_measure("_Measures", "No Letter"))])
    # ------------------------------------------------ 3 Same product
    k = K(header=48); g = k.grid; g.row("pick", 80); g.row("cards", k.t["card_px"], section=False); g.row("main", None)
    out["PageSame"] = ("Same product", k, k.shell("Headline Same", ("text", "At the price of July to September 2026, €82.32 a certificate. " + FOOT), nav_width=NAV) + [
        tiles(k, g.at("pick", 0, 7)),
        k.text("why", g.at("pick", 7, 5), "Listed Note", "body", colour="ink_2", alt="If the EU file has a number for Malaysia."),
        k.card("kpis", g.at("cards", 0, 12), [("Malaysia Tonne", "From Malaysia, nothing proven", "Ref Malaysia"), ("Highest Letter Tonne", "With a letter, highest", "Ref Letter High"), ("Lowest Letter Tonne", "With a letter, lowest", "Ref Letter Low"), ("Own Numbers", "Origins with their own number", "Ref Own")],
               "Four figures of the picked product: Malaysia with nothing proven, with a letter highest and lowest, and origins with their own number."),
        k.chart("origins", "clusteredColumnChart", g.at("main", 0, 8), k.col("Origin Cost", "Origin"), [k.m("Origin Tonne", "One tonne")], ("text", "One tonne with the EU's number, by origin in the EU file, euros"), ("text", "Malaysia in blue. It is what the EU uses when nothing is proven, not what a plant really emits"), "Column chart of the cost of one tonne by origin, with Malaysia in another colour.", colour_by="Colour Origin", value_axis=True, units=1, precision=0, sort=P.by_measure("_Measures", "Origin Tonne")),
        k.table("mills", g.at("main", 8, 4), [k.col("Letter", "Mill"), k.m("Letter Number", "Mill's number"), k.m("Letter Tonne", "One tonne, €"), k.col("Letter", "Answer")], ("text", "The same product with a letter"), ("text", "Made-up mills, real EU rule and price"), "Table of the mills with their number and the cost of one tonne.", sort=P.by_measure("_Measures", "Letter Tonne"))])
    # ------------------------------------------------ 4 Guide
    k = K(header=48); g = k.grid; g.row("top", 160); g.row("low", 208, section=False); g.row("made", None, section=False)
    out["PageGuide"] = ("Guide", k, k.shell(("text", "Weekend Project 7 of 10. How to read this report, and what is made up"), ("text", FOOT + ". An estimate, not customs advice"), nav_width=NAV) + [
        k.table("pages", g.at("top", 0, 12), [k.col("Guide Page", "Page"), k.col("Guide Page", "Question", "Question it answers"), k.col("Guide Page", "How to use it")], ("text", "Pages"), None, "Table of the pages and the question each one answers.", sort=P.by_column("Guide Page", "Page")),
        k.table("words", g.at("low", 0, 5), [k.col("Word", "Term"), k.col("Word", "Meaning")], ("text", "Words"), None, "Table of terms and what they mean.", sort=P.by_column("Word", "Term")),
        k.table("assume", g.at("low", 5, 7), [k.col("Assumption", "Assumption"), k.col("Assumption", "Used"), k.col("Assumption", "Basis", "What it means")], ("text", "What is made up, what is real, and what I assumed"), None, "Table of the assumptions and what they mean.", sort=P.by_column("Assumption", "Assumption")),
        k.table("made", g.at("made", 0, 12), [k.col("Build Step", "Part"), k.col("Build Step", "What it does"), k.col("Build Step", "Why it is there")], ("text", "How it works"), None, "Table of the parts and why each one is there.", sort=P.by_column("Build Step", "Part"))])
    return out
