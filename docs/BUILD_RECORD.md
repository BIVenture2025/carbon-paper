# Build record: Carbon Paper

Built on 27 and 28 December 2026.

## Sources
| Used | Source |
|---|---|
| Default values for 121 countries and "other countries", with the corrections of 2026 | European Commission, Excel file of 122 tables, 10,910 values; law: Regulation (EU) 2025/2621 as corrected by (EU) 2026/1740 |
| Benchmarks: the part of the carbon that is still free | European Commission, Excel file; law: Regulation (EU) 2025/2620 |
| Certificate prices for the first three quarters of 2026: €75.36, €75.28, €82.32 | European Commission, price page |
| Factory, buyers, mills, letters, 180 shipments | Made up. `data/make_sample.py` writes them, the same every time |

The EU files are free to use under CC BY 4.0.

## The rule, for goods of 2026
| Case | Certificates for one tonne of product |
|---|---|
| Nothing proven | EU value x 1.10, minus 97.5% of the EU benchmark |
| Proven | Own making + metal per tonne x the mill's number, minus 97.5% of the benchmark for that way of making it |

Cost = tonnes x certificates x the price of the quarter. A buyer who brings in 50 tonnes a year or less is outside the rule.

## Decisions
| Decision | Why |
|---|---|
| Show the cost before asking for the letter | A mill has to pay a verifier. It helps to know what the letter is worth |
| A person accepts each letter | The app can read a number. It cannot tell if the paper is good |
| The flow warns when the letter is for another year | It is easy to miss, and it is one of my three test letters |
| Fabric reads the EU files again on every run | The EU corrected its values once in 2026 already |
| "Origin in the EU file", never "clean" or "dirty" | A default value is a rule for missing proof, not a measurement of a plant |

## Checks
| Check | Result |
|---|---|
| My formula against three published examples for bolts | Same to the cent: 467.79, 139.54 and 325.26 euros per tonne |
| Lists in SharePoint against the files | 193 rows, 1,438 values read back, 0 different |
| Fabric: copy job and pipeline | About 1 minute, and 2.5 to 3 minutes. Run twice |
| Three letters sent from the app | Question by email in about a minute. Two accepted, one sent back with a note, all three answers in the list |
| The app against Fabric, after the two letters | Both €162,723 |
| Report figures against a second count from the EU's files, online | 441 of 441 |

## Faults found while building
| Fault | Found by |
|---|---|
| My plan said about €92 for a bolt with a proven number. It is €83 | Reading the benchmark for proven numbers in the regulation. It is another column than the one for unproven goods |
| The copy job was set to add the lists to the old rows instead of replacing them | Reading its settings |
| One sort setting passed two checkers and was refused online | Putting the report online |

## Limits
- An estimate, not an EU declaration. Not customs or legal advice.
- Six products, goods of 2026. The free part gets smaller every year.
- A carbon price already paid in the country of origin can be deducted. Not in here.
- The 50 tonne limit counts everything a buyer brings in. I only see our own shipments.
- What the factory itself adds (0.08 and 0.12 t) and the waste (5 to 6%) are my choice. In real life these need proof too.
- I made up the mills' numbers. A real letter can also be higher than the EU's number.
- A flow run ends after 30 days at most, so a question cannot wait longer. Without an answer the letter stays "being checked".
- I sent the letters as pictures already attached in the list. Taking the photo with a phone is not tested in this app.
