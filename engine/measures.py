"""The report's measures and DAX functions, each with a description."""
FM = {"int": "#,0", "one": "#,0.0", "pct": "0%", "eur": "€#,0", "tco": "0.000", "two": "0.00"}
COLOURS = [("Quiet", "ink"), ("Muted", "ink_2"), ("Accent", "anchor"), ("Soft", "ink_3")]
HOME = "Malaysia"
FUNCTIONS = [
    ("Local.Setting", "( settingName : STRING )", "LOOKUPVALUE ( Setting[Value], Setting[Setting], settingName )", "One value from the settings table. @param settingName the name as stored."),
    ("Local.Euro", "( amount : DOUBLE )", "FORMAT ( amount, \"€#,0\" )", "An amount in euros as words. @param amount the number."),
    ("Local.LettersWith", "( answerCode : STRING )", "CALCULATE ( COUNTROWS ( Letter ), KEEPFILTERS ( Letter[Answer Code] = answerCode ) ) + 0", "Letters with one answer. @param answerCode the answer as stored."),
    ("Local.HomeCost", "( )", "CALCULATE ( SUM ( 'Origin Cost'[Cost Per Tonne] ), 'Origin Cost'[Origin] = \"Malaysia\" )", "Cost of one tonne from Malaysia with the EU's number, for the picked product."),
]
M = []
def m(name, dax, fmt, folder, doc): M.append((name, dax, fmt, folder, doc))
# ---- the bill
m("Shipments", "COUNTROWS ( Shipment )", "int", "The bill", "Shipments in the filter.")
m("Tonnes Shipped", "SUM ( Shipment[Tonnes] )", "int", "The bill", "Tonnes shipped to Europe.")
m("No Letter", "SUM ( Shipment[Cost No Letter] )", "eur", "The bill", "Cost with the EU's number for everything, euros.")
m("Today", "SUM ( Shipment[Cost Today] )", "eur", "The bill", "Cost with the letters accepted so far, euros.")
m("All Letters", "SUM ( Shipment[Cost All Letters] )", "eur", "The bill", "Cost if every mill proves the number it expects, euros.")
m("Per Tonne Today", "DIVIDE ( [Today], [Tonnes Shipped] )", "eur", "The bill", "Cost today for each tonne shipped, euros.")
m("Buyers Outside", "COUNTROWS ( FILTER ( Buyer, [Tonnes Shipped] <= Local.Setting ( \"Limit\" ) ) ) + 0", "int", "The bill", "Buyers at or under the limit, who pay nothing.")
m("Buyer Rule", "IF ( NOT ISBLANK ( [Shipments] ), IF ( SUM ( Shipment[Buyer Pays] ) > 0, \"Pays\", \"Too small to pay\" ) )", "", "The bill", "If the buyer is inside the rule.")
# ---- letters
m("Cut So Far", "[No Letter] - [Today]", "eur", "Which letter", "What the accepted letters took off, euros.")
m("Still To Win", "[Today] - [All Letters]", "eur", "Which letter", "What the missing letters could take off, euros.")
m("Letters", "COUNTROWS ( Letter )", "int", "Which letter", "Letters in the filter.")
m("Letters Accepted", "Local.LettersWith ( \"ACCEPTED\" )", "int", "Which letter", "Letters a person accepted.")
m("Letters Sent Back", "Local.LettersWith ( \"REFUSED\" )", "int", "Which letter", "Letters a person sent back.")
m("Next Letter", "MAXX ( TOPN ( 1, VALUES ( Letter[Letter] ), [Still To Win], DESC, Letter[Letter], ASC ), Letter[Letter] )", "", "Which letter", "The missing letter that could cut most.")
m("Next Letter Cut", "MAXX ( VALUES ( Letter[Letter] ), [Still To Win] )", "eur", "Which letter", "What the next letter could take off, euros.")
# ---- same product
m("Origin Tonne", "SUM ( 'Origin Cost'[Cost Per Tonne] )", "eur", "Same product", "Cost of one tonne with the EU's number, euros. For one product and one origin.")
m("Malaysia Tonne", "Local.HomeCost ( )", "eur", "Same product", "One tonne from Malaysia with the EU's number, euros. Does not follow a click on an origin.")
m("Malaysia EU Number", "CALCULATE ( SUM ( 'Origin Cost'[EU Number] ), 'Origin Cost'[Origin] = \"Malaysia\" )", "tco", "Same product", "The EU's number for Malaysia, tonnes of CO2 per tonne.")
m("Own Numbers", "CALCULATE ( COUNTROWS ( 'Origin Cost' ), 'Origin Cost'[Listed As] <> \"Other countries\", REMOVEFILTERS ( 'Origin Cost'[Origin] ) )", "int", "Same product", "Origins with a number of their own in the EU file.")
m("Letter Tonne", "AVERAGE ( 'Letter Cost'[Cost Per Tonne] )", "eur", "Same product", "One tonne with the mill's number, euros.")
m("Letter Number", "AVERAGE ( 'Letter Cost'[Mill Number] )", "two", "Same product", "The mill's number, tonnes of CO2 per tonne of material.")
m("Lowest Letter Tonne", "CALCULATE ( MIN ( 'Letter Cost'[Cost Per Tonne] ), REMOVEFILTERS ( Letter ) )", "eur", "Same product", "One tonne with the mill's number, the lowest of our mills, euros.")
m("Highest Letter Tonne", "CALCULATE ( MAX ( 'Letter Cost'[Cost Per Tonne] ), REMOVEFILTERS ( Letter ) )", "eur", "Same product", "One tonne with the mill's number, the highest of our mills, euros.")
m("Listed Note", "VAR ListedAs = CALCULATE ( SELECTEDVALUE ( 'Origin Cost'[Listed As] ), 'Origin Cost'[Origin] = \"Malaysia\" )\nRETURN\n\tIF ( ListedAs = \"Malaysia\", \"The EU file has a number for Malaysia\", \"The EU file has no number for Malaysia, so it uses the one for other countries\" )", "", "Same product", "Which list the number comes from.")
m("Colour Origin", "IF ( SELECTEDVALUE ( 'Origin Cost'[Origin] ) = \"Malaysia\", [Colour Accent], [Colour Soft] )", "", "Colours", "Malaysia in the accent colour, the others in grey.")
# ---- words
m("Headline Bill", "Local.Euro ( [Today] ) & \" at Europe's border so far in 2026. With no letters: \" & Local.Euro ( [No Letter] )", "", "Headlines", "Headline of the bill page.")
m("Headline Letters", "IF ( [Next Letter Cut] > 0, \"Ask next for the letter of \" & [Next Letter] & \". It could cut \" & Local.Euro ( [Next Letter Cut] ), \"Every letter in this view is accepted\" )", "", "Headlines", "Headline of the letters page.")
m("Headline Same", "\"Nothing proven: one tonne of \" & SELECTEDVALUE ( Product[One Of It], \"a product\" ) & \" from Malaysia costs \" & Local.Euro ( [Malaysia Tonne] )", "", "Headlines", "Headline of the same product page; follows the pick.")
m("Ref No Letter", "FORMAT ( [Shipments], \"#,0\" ) & \" shipments, \" & FORMAT ( [Tonnes Shipped], \"#,0\" ) & \" tonnes\"", "", "Card notes", "Shipments and tonnes.")
m("Ref Today", "FORMAT ( [Letters Accepted], \"0\" ) & \" of \" & FORMAT ( [Letters], \"0\" ) & \" letters accepted\"", "", "Card notes", "Letters accepted.")
m("Ref All", "\"If each mill proves its number\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "What it assumes.")
m("Ref Outside", "\"50 tonnes a year or less\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "The rule.")
m("Ref Cut", "FORMAT ( DIVIDE ( [Cut So Far], [No Letter] ), \"0%\" ) & \" of the bill with no letters\"", "", "Card notes", "Share cut.")
m("Ref Still", "\"From the letters we do not have\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "Where it comes from.")
m("Ref Accepted", "\"A person said yes\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "Who decides.")
m("Ref Back", "IF ( [Letters Sent Back] > 0, \"The letter was for another year\", \"None in this view\" )", "", "Card notes", "Why it was sent back.")
m("Ref Malaysia", "FORMAT ( [Malaysia EU Number], \"0.000\" ) & \" t of CO2 per tonne\"", "", "Card notes", "The EU's number.")
m("Ref Own", "\"In the EU file, for this product\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "Where it is counted.")
m("Ref Letter Low", "\"The lowest of our made-up mills\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "Which mill.")
m("Ref Letter High", "\"The highest of our made-up mills\"  // dax-ok: STATIC_TEXT a card note must be a measure", "", "Card notes", "Which mill.")
MEASURES = M
