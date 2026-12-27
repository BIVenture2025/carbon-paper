# Carbon Paper: what will our carbon cost at Europe's border?

*Weekend Project 7 of 10: one factory floor, one question a week, one more tool each time.*

Since 2026, a buyer in Europe pays for the carbon in the steel and aluminium he brings in (CBAM). When the seller proves nothing, the EU uses its own number. A letter from the mill, checked by an approved verifier, can replace it. This project works out what each shipment costs both ways, and shows which mill to ask first.

**[Open the live report](https://app.powerbi.com/view?r=eyJrIjoiMDgyNDBiMzYtYzBkYy00NDg5LThmYTctOTdhMWUwNmMwYzYxIiwidCI6IjQ5MDk0YTAyLTRjNzktNGEyYy1iZDdmLThlZTBmMjgzN2Y0MSJ9)**, no sign-in needed.

**Rebuild guide:** https://biventure2025.github.io/carbon-paper/docs/guide.html

![Which letter to ask for next](docs/img/letters.jpg)

## What came out

| One tonne of steel hex bolts, July to September 2026 | The buyer pays |
|---|---|
| From Malaysia, nothing proven | €325 |
| From Vietnam, nothing proven | €140 |
| From Malaysia, steel from a blast furnace, proven (2.25 t of CO2 per tonne) | €83 |
| From Malaysia, steel from a scrap furnace, proven (0.35 t) | €28 |

The first two are the EU's own numbers. The EU file has a number for bolts for 32 origins of 121, and Malaysia is not one of them, so it gets the one for "other countries". That is the EU's rule for goods without proof. **It says nothing about how a plant in any country really works.**

On 180 made-up shipments, two accepted letters bring the bill from €315,859 to €162,723. All seven would bring it to €70,207.

## What is real, and what is made up

- **Real:** the EU's values, benchmarks and certificate prices for 2026, and the rule as I read it in the regulations.
- **Real:** the app, the flow and the Fabric pipeline. I sent three letters through them. Two were accepted, one was sent back because it was for the wrong year.
- **Made up:** the factory, the buyers, the four mills, their letters and their numbers, and the 180 shipments.
- **My choice:** what the factory itself adds when it makes a bolt (0.08 t of CO2 per tonne of steel, 0.12 for aluminium), and 5 to 6% waste.

## Use it

| I want to | Do this |
|---|---|
| See the report | Open `report/P54_CarbonPaper.pbip` in Power BI Desktop and press **Refresh**. The data travels inside the model |
| Try all of it | Lists, app, flow, Fabric. The [guide](https://biventure2025.github.io/carbon-paper/docs/guide.html) has the steps, about an hour |

## How it is built

| Folder | What is in it |
|---|---|
| `fabric/` | Two notebooks: one reads the EU's 122 tables, the other one prices every shipment |
| `app/` | The Power Apps screens as text |
| `solution/`, `flow/` | The Power Automate flow as a package with two settings, and as one JSON file to read |
| `sharepoint/` | The three lists as a schema, and the script that makes and fills them |
| `data/` | The made-up shipments and letters, the script that writes them, and the results from Fabric |
| `engine/` | Writes the Power BI model and report, and counts 441 figures again without the notebooks |
| `report/` | The finished Power BI project: 40 measures, 4 DAX functions, 4 pages |
| `checks/` | The expected figures, the query that reads them from the model, and the tool that compares |
| `kit/` | The theme generator and helpers the page builder uses |
| `docs/` | Rebuild guide and build record |

## Known limits

It is an estimate, not an EU declaration, and I am not a customs adviser. It covers six iron, steel and aluminium products of 2026. The free part shrinks every year, so 2027 will cost more. A carbon price already paid in the country of origin can be deducted, and that is not in here.
The full list is in [docs/BUILD_RECORD.md](docs/BUILD_RECORD.md).

## Licence and contact

Code: MIT. EU values, benchmarks and prices: © European Commission, [CBAM legislation and guidance](https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-legislation-and-guidance_en), CC BY 4.0. The Excel files are for information; the regulations are the law. An independent exercise, no link with the Commission.

Built by Yeong Wai Son, Kuala Lumpur · [Portfolio](https://biventure2025.github.io)
