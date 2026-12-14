# -*- coding: utf-8 -*-
# Europe entry screen: country verdicts, facts, tests, routes, breakers, news.
# Every fact row carries publisher, url, date checked at source.

CHECKED = "2026-12-14"

C = []
def c(code, name, region, verdict, num, numlab, why, src, url, date, r, k, d, x):
    C.append(dict(code=code, name=name, region=region, verdict=verdict, num=num,
                  numlab=numlab, why=why, src=src, url=url, date=date,
                  r=r, k=k, d=d, x=x, score=r+k+d+x))

# ENTER
c("ES","Spain","South-west","enter","EUR 38,000/MWp",
  "ready-to-build solar price, down 68% in two years",
  "Pipeline is cheap to buy and the capacity market is the upside once a convocatoria is published; 323.9 MW of batteries built against more than 35,000 MW holding permits.",
  "nTeaser data via ION Analytics","https://ionanalytics.com/insights/infralogic/spanish-solar-project-prices-plummet-as-bess-values-soar/","2026-06-04",3,3,2,3)
c("GR","Greece","South-east","enter","EUR 157,057/MW/yr",
  "modelled 2026 revenue for a two-hour battery, main case",
  "Batteries earn from four markets at once, the state has already paid 888 MW of storage CfDs, and the next 4.7 GW wave was allocated in November from 831 applications. Elsewedy already owns a 50 MW unit here.",
  "DAPEEP study via Balkan Green Energy News","https://balkangreenenergynews.com/first-greek-batteries-to-claim-up-to-eur-157-000-per-mw-in-2026/","2026-02-17",3,2,2,2)
c("PL","Poland","Central","enter","PLN 30/kW",
  "grid deposit for the first 100 MW of connection",
  "The cheapest connection ticket in Europe and 80 GW reissued in six months, but solar captures 0.60 of baseload, so the asset is wind-led with solar plus storage second.",
  "PSE grid act summary, via the Poland store","https://www.pse.pl/biuro-prasowe/aktualnosci/-/asset_publisher/fwWgbbtxcZUt/content/ustawa-sieciowa-przynosi-efekty-pse-podsumowuja-pol-roku-dzialania-uc84","2026-12-01",2,3,2,2)
# WATCH
c("IT","Italy","South","watch","EUR 80,000-166,000/MWp",
  "ready-to-build solar price in Q2 2026, the highest in Europe",
  "The best exit in Europe and a storage capacity market that pays, but 595 GW sits in the connection queue and the last MACSE auction cleared 37% below the reserve.",
  "nTeaser via pv magazine Italia","https://www.pv-magazine.it/2026/07/23/progetti-rtb-nteaser-in-tre-mesi-saliti-da-72-000-150-000-e-mwp-a-80-000-166-000-e-mwp/","2026-07-23",3,1,2,3)
c("PT","Portugal","South-west","watch","750 MVA",
  "battery grid capacity on offer, the only way in",
  "New merchant generation requests have been suspended since 2020, so entry means winning a state auction. The capacity mechanism was pre-notified to Brussels on 19 November, which is the thing that would turn battery revenue into a fixed payment.",
  "Government of Portugal","https://portugal.gov.pt/gc25/comunicacao/comunicados/arrancam-novos-leiloes-de-capacidade-sobrante-e-armazenamento-autonomo","2026-10-26",2,1,2,2)
c("RS","Serbia","Western Balkans","watch","645 MW",
  "awarded against a 424.8 MW quota in the second auction",
  "Solar cleared at EUR 50.9-59/MWh against a EUR 72 ceiling, so the contract is thin but bankable. The third round has still not been called and 18 GW sits in the connection queue.",
  "Balkan Green Energy News","https://balkangreenenergynews.com/serbia-allocates-entire-quota-at-second-auctions-investors-to-install-645-mw-of-wind-solar/","2025-02-21",2,2,2,1)
c("RO","Romania","South-east","watch","EUR 136,000-719,000/MW",
  "starting price for connection capacity arriving 2032 or later",
  "Zero MW was offered before 2032 in the first capacity auction, so the connection right costs more than the plant in the dearest zones. The CfD has about 740 MW of quota left and no fourth round.",
  "Transelectrica auction, via the Romania store","https://www.auranova.io/insights/romania-grid-auction-first-round-2026","2026-11-12",2,1,2,2)
c("TR","Turkey","Non-EU","watch","USD 0.0325/kWh",
  "20-year tariff after 60 months of merchant sales",
  "A 26.9 GW solar market adding 2.1 GW in six months, and YEKA rounds that a mid-size IPP can win. The fixed tariff is low and paid in lira terms, so the case rests on the merchant period and on the exchange rate.",
  "pv magazine","https://www.pv-magazine.com/2026/11/04/turkiye-awards-785-mw-of-solar-in-latest-yeka-tender/","2026-11-04",2,2,2,1)
c("SE","Sweden","Nordic","watch","335 hours",
  "below zero in SE4 in 2026 to 9 December",
  "Merchant only, and the south is the most negative-price market in Europe. Entry is onshore wind in the north against a corporate PPA, not solar anywhere.",
  "Evora Market","https://evora-labs.com/market/negative-hours","2026-12-09",1,2,2,2)
c("FI","Finland","Nordic","watch","60 hours",
  "negative day-ahead hours in 2026 to October, against 459 in 2025",
  "Merchant only and no support scheme. A wind and storage case can work on a PPA, but a solar case cannot.",
  "KYOS European Power Analytics","https://power.kyos.com/negative-prices/FI","2026-11-01",1,2,2,2)
c("UK","Great Britain","Non-EU","watch","381.4 GW",
  "in the connection queue, 8.3 times peak demand",
  "A deep CfD market and the best exit liquidity in Europe, but the queue reform (Gate 2) decides who gets a connection and the answer for a new entrant today is not soon.",
  "NESO via kilovolt.io","https://kilovolt.io/queue/","2026-01-31",2,1,1,3)
# NO
c("BG","Bulgaria","South-east","no","88%",
  "of 381 published substations take no new generation",
  "New renewables are merchant-only and the grid is the wall. One thing would change it: a CfD scheme with volume, which the market reform has promised but not yet delivered.",
  "GridChecker (ESO data)","https://gridchecker.com/countries/bg","2026-11-30",1,1,2,2)
c("HR","Croatia","South-east","no","8 GW",
  "in the transmission queue, against roughly 4 GW of peak demand",
  "Premiums are small and irregular (420 MW awarded in 2024, no wind winners) and 215 of 485 distribution substations take no new generation.",
  "Power Trading News Europe / HEP ODS","https://electricity.trade/croatias-grid-queue-reaches-8-gw-of-solar-wind-and-data-centres/","2026-12-02",1,1,2,2)
c("HU","Hungary","Central","no","253.9 of 702 MVA",
  "grid capacity awarded in the December wind tender",
  "The state now sells grid capacity by tender rather than supporting output, and only 36% of what was offered found a buyer. Solar is saturated and curtails.",
  "MEKH result via Economx","https://www.economx.hu/magyar-gazdasag/2026/12/13/kihirdettek-a-szeleromu-tender-eredmenyet-36-szazaleka-kelt-el/","2026-12-13",2,1,2,1)
c("IE","Ireland","North-west","no","14.7 GW",
  "contracted with EirGrid and not yet connected",
  "RESS works and pays, but the connection is the scarce good and it is already spoken for. Entry means buying a contracted project, not developing one.",
  "EirGrid via kilovolt.io","https://kilovolt.io/queue/","2026-08-05",2,1,1,2)
c("EE","Estonia","Baltic","no","EUR 24.18-42.80/MWh",
  "guaranteed revenue in the last subsidised onshore wind auction",
  "The support scheme is closing and the last round bought 830 GWh at prices that leave no development margin. The market is small and interconnected with Latvia and Finland.",
  "Ministry of Climate via The Voice of Renewables","https://voiceofrenewables.com/estonias-last-subsidised-onshore-wind-tender-clears-830-gwh-at-prices-from-e24-mwh/","2026-12-01",1,2,2,1)
c("AT","Austria","Central","no","EUR 64.2/MWh",
  "volume-weighted average award in the September solar tender",
  "The tender pays below capture for a solar-heavy market and the grid is the constraint. No route for a new entrant that is not a local utility or a fund.",
  "EAG Abwicklungsstelle via pv magazine","https://www.pv-magazine.com/2026/10/23/austria-allocates-173-mw-at-average-price-of-e0-0642-kwh-in-ground-mounted-pv-tender/","2026-10-23",2,1,2,1)
c("NL","Netherlands","North-west","no","76 GW",
  "waiting for transport capacity across TenneT and the regional operators",
  "SDE++ has EUR 8bn a year and still cannot buy a connection. Congestion, not subsidy, is the binding constraint.",
  "Netbeheer Nederland via kilovolt.io","https://kilovolt.io/queue/","2026-06-30",2,1,1,2)
c("BE","Belgium","North-west","no","4,555 MW at EUR 50,000/MW",
  "the capacity auction demand curve for 2026/27",
  "Money is in firm capacity, not in energy, and the grid is congested in the places a solar or battery project would want. No route for a new entrant at scale.",
  "CREG auction auditor report","https://www.creg.be/sites/default/files/assets/Publications/Decisions/b3121Annexe.pdf","2025-10-24",2,1,1,2)
c("DE","Germany","Central","no","4.38 ct/kWh",
  "lowest awarded bid in the July 2026 solar auction",
  "Auctions are oversubscribed at prices a developer cannot build on, negative hours are rising, and the connection queue is not even published nationally.",
  "Bundesnetzagentur","https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2026/20260818_Solar1.html","2026-08-18",1,1,1,3)
c("FR","France","West","no","9x",
  "oversubscribed: 8,341 MWc bid for 925 MWc offered",
  "The tender is the only route and it is nine times oversubscribed. A mid-size IPP without a French development book cannot compete for it.",
  "DGEC via pv magazine France","https://www.pv-magazine.fr/2026/10/09/appel-doffres-solaire-ppe2-une-concurrence-record-des-prix-en-chute-et-un-palmares-qui-bouscule-les-acteurs-historiques/","2026-10-09",2,1,1,2)
c("ME","Montenegro","Western Balkans","no","250 MW",
  "solar auction being re-run after the first tender failed",
  "A ticket that fits a mid-size IPP, but the first round produced no valid bids and 3 GW of connection agreements are already signed. Worth watching, not entering.",
  "WB Energy Week","https://wbenergyweek.com/news/montenegro-250-mw-solar-auction/","2026-10-20",2,2,1,1)
c("CZ","Czechia","Central","no","0 MW",
  "of wind support auctioned in 2026, after three years of annual rounds",
  "The ministry cancelled this year's auction on cost grounds. No support, a slow permitting system and a grid that is closed in the main load centres.",
  "oEnergetice","https://oenergetice.cz/en/renewable-energy/new-czech-wind-farms-to-get-no-state-support-this-year-ministry-rules-out-auction","2026-12-07",1,1,1,1)
c("SK","Slovakia","Central","no","0 MW",
  "auctioned under the CfD framework introduced in 2026",
  "The legal framework arrived in 2026; the auctions have not. Too early to price, and the grid is tight.",
  "Bird & Bird","https://www.twobirds.com/en/insights/2026/slovak-republic/the-end-of-the-subsidy-era-in-renewable-energy-legal-and-regulatory-aspects-of-the-introduction-of-c","2026-06-23",2,1,1,1)
c("LT","Lithuania","Baltic","no","1 bid",
  "in the second 700 MW offshore tender, which was void",
  "Offshore is the growth route and the state cannot get two bidders. Onshore is small and merchant. Not an entry market for a new IPP.",
  "LRT","https://www.lrt.lt/en/news-in-english/19/2705304/lithuania-s-second-offshore-wind-farm-tender-declared-void-with-only-one-bid-received","2025-10-08",1,2,1,1)
c("LV","Latvia","Baltic","no","0 MW",
  "of state support for wind, by the minister's own account",
  "Merchant only in a 1.8 GW system. ELWIND is a joint offshore project with Estonia and is not an entry route for a mid-size IPP.",
  "Baltic News Network","https://bnn-news.com/latvia-wont-pamper-wind-energy-developers-must-rely-on-themselves-267092","2025-04-24",1,2,1,1)
c("DK","Denmark","Nordic","no","60 GW",
  "of applications and inquiries for new consumption and production",
  "Ten times the country's peak demand in inquiries, mostly data centres and Power-to-X. The grid decides, and it is not deciding in a developer's favour.",
  "Energinet via kilovolt.io","https://kilovolt.io/queue/","2026-06-30",1,1,1,2)
c("NO","Norway","Nordic","no","26 GW",
  "of new consumption connection requests received in 2026 alone",
  "No operating support and a queue made of data centres and industry. The power surplus ends in the early 2030s, but that is a 2030s entry case.",
  "Statnett via kilovolt.io","https://kilovolt.io/queue/","2026-10-15",1,1,1,1)
c("CH","Switzerland","Non-EU","no","30%",
  "maximum investment grant for large PV, one-off",
  "Capital grant, not revenue support, in a small market with slow permitting. No route for a utility-scale IPP.",
  "Swiss Federal Office of Energy","https://www.bfe.admin.ch/en/promotion-of-photovoltaic-systems","2026-11-01",1,1,1,1)
c("SI","Slovenia","Central","no","1 MW",
  "cap on the investment subsidy for self-consumption and batteries",
  "Support stops at 1 MW of self-consumption, so there is no utility-scale route. The grid is the second wall.",
  "Borzen, JP-OVE-05","https://borzen.si/enkratne-subvencije/obnovljivi-viri-energije/soncne-elektrarne/subvencije-za-proizvodnjo-elektrike-iz-soncne-energije-in-hranilnike-jp-ove-05","2026-04-02",1,1,1,1)
c("CY","Cyprus","Non-EU","no","2031",
  "the new completion date for the Great Sea Interconnector",
  "An isolated system until the cable lands, and the cost is now unknown. Market too small for a utility-scale IPP before interconnection.",
  "CERA via Sigmalive","https://en.sigmalive.com/great-sea-interconnector-cost-unknown-as-delay-grows/","2026-10-21",1,1,1,1)
c("MT","Malta","Non-EU","no","225 MW",
  "capacity of the second interconnector with Sicily",
  "A 0.6 GW system with one 200 MW link and a second one financed but not yet built. No utility-scale entry case.",
  "European Investment Bank","https://www.eib.org/en/press/all/2026-151-eib-backs-with-eur100-million-malta-s-energy-transition-through-second-electricity-interconnector-with-italy","2026-04-23",1,1,1,1)
c("LU","Luxembourg","West","no","2 tender calls",
  "for PV, one investment aid and one market premium, in 2026",
  "National calls for small projects in a 1 GW system. Not a market, a subsidy scheme.",
  "Guichet.lu","https://guichet.public.lu/en/citoyens/actualites/2026/juillet/31-appel-projets-photovoltaique.html","2026-07-31",1,1,1,1)
c("AL","Albania","Western Balkans","no","180-210 MW",
  "of solar added in 2025, the whole year",
  "A new auction is promised for end-2026 or early 2027 with EBRD help, but the market adds a couple of hundred MW a year and is hydro-dominated.",
  "pv magazine","https://www.pv-magazine.com/2026/03/13/albania-adds-over-180-mw-of-solar-in-2025/","2026-03-13",1,2,1,1)
c("MK","North Macedonia","Western Balkans","no","0 MW",
  "auctioned under CfDs, which the new 2026 law introduces but has not yet used",
  "Feed-in premiums only so far, a new law in August 2026 that promises auctions and PPAs, and a small grid.",
  "pv magazine Europe","https://www.pveurope.eu/markets/nikola-bitrak-renewables-law-new-phase-north-macedonia","2026-08-24",1,2,1,1)
c("XK","Kosovo","Western Balkans","no","105 MW",
  "first auction, now in construction at Kramovik",
  "One auction, one winner, a 1.5 GW system. Too small and too thin for a mid-size IPP.",
  "Kosovo Ministry of Economy","https://me.rks-gov.net/en/blog/construction-launched-at-kramovik-105-mw-solar-park-following-ministry-of-economy-auction/","2026-07-15",1,1,1,1)
c("BA","Bosnia and Herzegovina","Western Balkans","no","18.1 GW",
  "of solar and wind in the connection pipeline",
  "Three times existing generation capacity in applications against a grid that cannot absorb it. Elsewedy is already researching this market separately; the screen says the queue is the problem, not the resource.",
  "Serbia Energy","https://serbia-energy.eu/bosnias-18-1-gw-renewables-queue-puts-grid-stability-and-storage-in-focus/","2026-11-10",1,1,1,1)
c("MD","Moldova","Non-EU","no","170 MW",
  "of wind awarded at 1.25 lei/kWh for 15 years",
  "A real auction with a real price, in a 1 GW system next to a war. The ticket fits; the country risk does not.",
  "Moldova Ministry of Energy","https://www.energie.gov.md/ro/content/sapte-proiecte-eoliene-cu-o-capacitate-totala-de-170-mw-desemnate-castigatoare-cadrul","2026-08-14",2,1,1,1)
c("UA","Ukraine","Non-EU","no","EUR 300m",
  "RAMP UP price stabilisation mechanism for about 1 GW",
  "Donor money is de-risking new build, but war risk, grid damage and counterparty risk put this outside an entry decision for 2027.",
  "reNEWS","https://www.renews.biz/other-news/finance/germany-and-norway-back-ukraine-renewables-scheme/","2026-10-12",1,1,1,1)

RANK_ORDER = ["ES","GR","PL","IT","PT","RS","RO","TR","SE","FI","UK","BG","HR","HU","IE","EE","AT","NL","BE","DE","FR","ME","CZ","SK","LT","LV","DK","NO","CH","SI","CY","MT","LU","AL","MK","XK","BA","MD","UA"]
