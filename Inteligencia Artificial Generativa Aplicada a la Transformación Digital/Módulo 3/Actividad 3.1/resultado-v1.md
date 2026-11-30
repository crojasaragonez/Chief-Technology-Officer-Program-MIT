**Short answer: I found no consequential development in the past week (Nov 3–10, 2026) that changes auction data sources, access, scraping methods, platform practices or business models, in Costa Rica or elsewhere.** One Costa Rican item is worth watching, and a few items outside the window are noted as background.

This is based on web searches and their result summaries; I did not open the articles or inspect the Boletín Judicial or Registro Nacional sites directly. A quiet technical change there (markup, login, rate limits) would not show up in news; your ETL logs are the better detector.

## Worth watching: Poder Judicial 2027 budget (Costa Rica)

- **What changed (reported):** On Nov 10, President Laura Fernández agreed to review the restrictions on roughly ₡30,000 million of the judiciary's 2027 budget after meeting the Supreme Court president, and a technical working group will be set up ([Infobae](https://www.infobae.com/costa-rica/2026/11/10/laura-fernandez-acepta-revisar-restricciones-al-presupuesto-judicial-y-acuerda-reforzar-lucha-contra-el-crimen-organizado/), [Trivisión](https://trivisioncr.com/noticias-de-politica/gobierno-revisara-restricciones-presupuestarias-del-poder-judicial/)). Separately, the 2027 national budget is reported paused by two precautionary measures and cannot be voted before Nov 29 ([Trivisión](https://trivisioncr.com/noticias-de-politica/presupuesto-nacional-2027-queda-en-pausa-por-dos-medidas-cautelares/)).
- **Earlier warnings:** The judiciary had said the cuts could close offices and stall digital projects ([La Nación](https://www.nacion.com/sucesos/poder-judicial-identifica-los-servicios-mas/XBB2FHHOCZEK5I6IHIHZMU6UKI/story/), [El Observador](https://observador.cr/poder-judicial-insiste-en-que-recortes-propuestos-por-hacienda-afectan-sus-presupuestos-y-servicios-en-2026-y-2027/)). Outlets report different cut figures.
- **Why it matters (my analysis):** The Poder Judicial has published the Boletín Judicial itself since 2023 and runs the collection courts, so a squeeze could slow edict publication or auction scheduling. Nothing I found mentions the Boletín or the juzgados de cobro specifically.
- **Follow-up:** Recheck after Nov 29. A cheap early signal would be tracking edicts per day and the lag between edict and auction date in your own data.

## Background, outside the one-week window

- **Delinquency is rising (demand-side):** Sugef data cited by CRHoy show 90-day arrears going from 2.02% (Jul 2025) to 2.32% (Aug 2026). La Nación reported in October sharp increases at BCR and Banco Popular, still under the 3% threshold ([CRHoy](https://crhoy.com/economia/aumento-en-morosidad-refleja-desaceleracion-de-la-economia/), [La Nación](https://www.nacion.com/economia/banco-popular-y-bcr-afrontan-fuerte-aumento-de/NJWTBSAJ75FPNO2MGG2O3DZX6E/story/)). My read is that this points to more auction volume in 2027, with a lag.
- **Bill 25.745 (electronic cédulas hipotecarias):** An August 2026 bill covering issuance and judicial execution of electronic mortgage bonds ([text](https://d1qqtien6gys07.cloudfront.net/wp-content/uploads/2026/08/25745.pdf)). I found no movement this week and could not confirm its status.
- **Online judicial auctions (bill 19.722):** No sign of revival; the only material is the old Corte Plena report ([Poder Judicial](https://actualidadjudicial.poder-judicial.go.cr/vol211/noticias_judiciales/nj13.html)).
- **Registro Civil access gating (unverified):** A third-party guide says the TSE has required a user account, with logged queries, for online person searches since Oct 9, 2026 ([crtramites.com](https://crtramites.com/crear-usuario-registro-civil-costa-rica/)). It only matters if you query that source, but it would be a precedent for gating public registries.
- **Competitors:** TicoRemates, RemateJusto, rematejudicialcr, Remate360 and RJC are all active, with no launch or pricing announcement found this week ([TicoRemates](https://ticoremates.com/), [RemateJusto](https://rematejusto.com/), [rematejudicialcr](https://rematejudicialcr.com/en/), [Remate360](https://www.remate360.app/), [RJC](https://rematesrjc.com/)).

## Latin America and international

Nothing new this week.

- **Argentina:** The Supreme Court's electronic auction system (mandatory since Oct 2025) had 1,078 registered bidders and 301 auctions as of a June 2026 balance ([Justicia.ar](https://www.justicia.ar/novedades/4483/2026/06/subastas-electronicas-judiciales-modelo-consolidado)). Mendoza launched its own in May 2026 ([Poder Judicial Mendoza](https://jusmendoza.gob.ar/justicia-de-mendoza-lanza-sistema-de-subastas-judiciales-electronicas/)).
- **Peru:** Law 32297 makes electronic judicial auctions the default; the start date I saw (July 24, 2026) comes from a secondary source ([juris.pe](https://juris.pe/?p=86795)).
- **Scraping law (US):** No new ruling on court or auction data. An October commentary covers a federal ruling that terms of use alone did not make a scraper of public data liable ([NatLawReview](https://natlawreview.com/article/can-you-prevent-ai-scraping-your-website-data-district-court-says-answer-lies)). It is not directly transferable to Costa Rica.

The transferable pattern is that when courts move auctions online they add a central bidder registry and an official portal, which changes the data source and narrows the value of pure edict aggregation. That is not imminent in Costa Rica on the evidence found.
