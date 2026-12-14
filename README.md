# Europe entry screen: where a mid-size renewables IPP can get in, and how

Built for an early-to-mid development IPP working in solar, wind and storage. Compiled on 14 December 2026. Every figure carries its publisher, its URL and the date it was checked at source.

## What this answers

Which European markets a mid-size IPP can actually enter, ranked, with the one number that decides each one, and then the five that pass with a concrete entry plan: the product, the scarce asset and its cost, who holds it and who decides, the offtake route, the entry cost before capex, the realistic timeline, and the one thing that would kill the case.

## The rule

- **Enter** needs both: a revenue route that pays above capture, and a connection route open to a new entrant.
- **Watch** means one of the two is missing, or the answer depends on a decision not yet taken.
- **No** means both are missing, or the market is closed or too small.

Each country is scored 1 to 3 on four tests: revenue per MWh (r), connection right (k), development and permitting (d), exit and finance (x). The scores are our judgement, applied to the sourced facts in `facts.json`; they are not published figures and they are not presented as such.

## The result

39 markets screened. Three pass: **Spain, Greece, Poland**. Eight are on watch: Italy, Portugal, Serbia, Romania, Turkey, Sweden, Finland, United Kingdom. Twenty-eight are a no.

The top five, in order:

1. **Spain**. Buy ready-to-build solar at EUR 38,000/MWp and co-locate a battery. The capacity market is the upside and has no published call.
2. **Poland**. Wind-led, with solar plus storage second. The connection ticket is PLN 30/kW and 80 GW of capacity is being reissued.
3. **Greece**. Standalone four-hour batteries. DAPEEP models EUR 157,057/MW/yr for a two-hour unit in 2026; the state allocated 4.7 GW of merchant connections in November from 831 applications.
4. **Italy**. Watch. Buy authorised projects, never originate a connection: 595 GW is queued and the MACSE contract fell 12% between the first and second auctions.
5. **Portugal**. Watch. The grid title comes only from a state auction (750 MVA of storage), and the capacity mechanism that would pay for firmness was pre-notified to Brussels on 19 November 2026.

Serbia and Turkey are the next two and both fall short for a reason stated in `top5.json`: a CfD round that has not been called, and a fixed tariff at USD 0.0325/kWh behind a currency.

## What is not settled

- Spain's firmness coefficient for solar hybrids is unknown until a convocatoria is published. It decides whether the Spanish product is a battery with a solar farm attached or a solar farm with a battery.
- The Portuguese capacity mechanism needs European Commission approval. Nothing in Lisbon controls the date.
- Italy's third MACSE round will show whether the price decline is a trend or a one-off.
- Greece's merchant battery revenue rests on a DAPEEP model, not on a year of operating data for a merchant fleet. The first merchant units are only now being built.
- This is an entry screen, not a financial model. No project revenue, capex or return is calculated here, and no figure is our own sum.

## The files

- `countries.json`: the screen. One row per market with the decisive number, source, date, verdict and four scores.
- `facts.json`: one row per published figure.
- `top5.json`: the five entry plans and the two that just miss.
- `tests.json`, `routes.json`, `breakers.json`, `news.json`: the four tests, revenue routes, risks and news log.
- `index.html`: the dashboard, which reads the JSON so it updates as the store grows.
- `europe-entry-screen.xlsx`: the Excel copy, one sheet per view.
