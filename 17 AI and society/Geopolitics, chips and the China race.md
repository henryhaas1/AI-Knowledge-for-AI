# Geopolitics, chips and the China race
How the US and China compete over the computing power behind AI: export controls, smuggling, the 18-day order that took Claude Fable 5 offline, other countries' attempts at independence, and whether a treaty could be checked. The labs, the size of the model gap and distillation (training on a rival model's answers) are in `Chinese AI labs.md`. How chips work and who makes them is in `AI chips and the supply chain.md`. China's domestic AI rules and the UN track are in `EU and worldwide AI rules.md`.

## In short
As of 2026-12-28.

- **Computing power is the lever because chips can be counted.** They are physical, made by very few firms, and can be withheld. Ideas and model files cannot be controlled that way. (A1)
- **The US lead in computing is large, but shrinks at each step.** One December estimate has the US side making 73 times as much as China in 2026, the US holding 11 times as much, and US firms using about 8 times as much. The authors favor tighter controls. (A2)
- **That has not produced an equally large lead in models.** Two estimates put China roughly 6 to 9 months behind. No one has shown how large a lead would be enough. (A4, D3, F6)
- **Controls have probably slowed China, and have not stopped it.** A US commission credits them with buying time. Critics say they helped build China's own chip industry. No study found shows what China would have built without them. (D1, D2)
- **The law is changing this week.** A bill passed 331 to 0 would lock in a ban on selling China the best chips. Trump says he will let it become law unsigned, most likely on 2 January 2027. It is not law today. Check before relying on any rule here. (B4)
- **Renting was a big gap, and it is now partly closed.** Since 19 November 2026, large rentals of US chips to Chinese firms in data centers abroad need a US license. Data centers inside the US are not covered. One study expects Chinese firms to replace most of what they lose, so that their rented computing in 2030 is only about a fifth lower. (B3, D4)
- **Smuggled chips are a smaller share than they were.** Epoch has them falling from about 9% of new world supply in early 2025 to under 1% in autumn 2026. Part of that is the world total growing: the number of chips fell by about a third over the first year, then dropped sharply in the last quarter counted. Whether that drop is real or better hidden is open. (C1, C2, C3)
- **A US order can switch off a hosted model for everyone.** It happened to Fable 5 and Mythos 5 in June 2026, and the order gave no reason specific to the models. If your work depends on one model, keep a tested fallback from a different supplier. (E1, E2, E4)
- **No country fully controls its own AI supply, and most lean on the US.** Most "sovereign" projects name a foreign partner, usually an American one. Carnegie's advice to middle-sized powers is to bargain for access and keep some capacity in reserve. (G1, G3)
- **Washington says the trade truce is extended to July 2027, but the paperwork was not done.** As of 23-24 December, China's pause on its widest rare-earth controls still formally ended on 10 January. (H1)
- **There is a US-China AI dialogue on paper and no treaty in sight.** Inspectors could count known chips today. Finding small hidden sites is the weak point, and most ways of proving what chips are doing still need years of work. (H2, H3, H5, H6)

## Where sources disagree
- **Do export controls work?** The US-China Economic and Security Review Commission says they are the main thing slowing China, and that they did not cause its push for self-reliance but did make it more urgent (D1). Rakesh Kumar, and Trump, say they backfired by pushing China to build its own (D2). Kyle Chan sits between: keep what exists, but expect less from each new step (D3). Settling it would take a credible estimate of what China would have built without controls. None was found.
- **Is smuggling fading?** Epoch says the share fell sharply (C2). SemiAnalysis says 2026 trade data show it on a huge scale (C3). Part of this is not a real conflict: in Epoch's own figures the number of smuggled chips fell by only about a third between early 2025 and early 2026, while the share fell by more than half. The live question is the autumn drop. Later customs data and court cases would help.
- **Is renting chips to China a leak or a leash?** The Commerce Department and the authors of the compute studies treat it as a leak (B3, D4). Dylan Patel and the Dragonometry newsletter say it keeps China dependent and can be cut off (D5). It turns on whether rented chips speed up China's best models more than they slow its chip industry.
- **Is a "12 to 24 month lead" a sensible goal?** Anthropic says yes (F5). Jeffrey Ding says the case rests on assumed short timelines and a false choice between two futures (F5). Zilan Qian says no lead may ever feel big enough (F6).
- **Was the Fable order lawful?** Lawfare's author found a plausible legal basis. A former State Department lawyer called its breadth unprecedented. No court ruling was found (E2). The dispute over how serious the security hole was is in `Claude model history.md`, E4 and E5.
- **Would threats of sabotage keep the peace?** Dan Hendrycks, Eric Schmidt and Alexandr Wang say rivals will deter each other that way (H7). RAND analysts say the trigger would be unclear and the result unstable (H8). Only a crisis would test it.

## Findings

### A. Why computing power is the lever

#### A1. Chips are the easiest part of AI to govern, though the lever weakens over time
- **Track:** status: current | by: Girish Sastry, Lennart Heim and others | from: expert | published: 2024-02-13 | checked: 2026-12-28 | shelf: 365d | about: compute, governance, chips
- **What it says:** Data, ideas and computing power all go into AI. Only computing power is easy to detect, easy to withhold and easy to count, and very few firms make the best chips. The same authors list what weakens this. Methods get more efficient, training can be spread across sites, some dangerous models are small, and controls push people to evade them or build their own chips. They also warn of risks to privacy and of concentrated power.
- **Source:** Computing Power and the Governance of Artificial Intelligence, https://arxiv.org/pdf/2402.08797, abstract, section 1 and section 5.A. Read in part.
- **Kind:** opinion. A long paper by many governance researchers, some at AI labs. An argument with evidence, not an experiment.
- **Current?** Still the standard statement of the case, and later events fit both halves of it.
- **Find on page:** "detectable, excludable, and"; "somewhat less governable"

#### A2. At the end of 2026 the US leads China 73 to 1 in chips made, 11 to 1 in chips held and 8 to 1 in chips used
- **Track:** status: current | by: Center for Technology Statecraft (Konstantin Pilz, Saif Khan) | from: outside | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: compute, china, chips, export-controls
- **What it says:** These are projections to the end of 2026. The first figure counts chips made by the US and its allies. The second counts chips sitting in each country, with a range of 7 to 17 (the authors are 80% sure it lies there). The third counts what each country's firms actually use, with a range of 5 to 12. The lead shrinks because China buys, smuggles and rents US chips. By memory speed, which matters for running models, the lead in use is about 5 to 1. In 2023 the lead in use was 3.5 to 1.
- **Source:** A US-China Net Assessment in AI Compute, https://techstatecraft.org/compute/, summary and sections 4 and 5. Read in part.
- **Kind:** measured. Estimates built from trade data, company reports and assumptions. The authors argue for tighter controls and say this is not a full weighing of costs and benefits.
- **Current?** The newest full count found.
- **Find on page:** "America accesses 8× more compute than China today"

#### A3. Much of the computing China uses is smuggled or rented, and about 2% of what it holds is fully home-made
- **Track:** status: current | by: Center for Technology Statecraft (Konstantin Pilz, Saif Khan) | from: outside | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: china, chips, compute
- **What it says:** The study measures in units of one Nvidia B300, a top 2025 chip. China holds about 1.5 million units (range 1.0 to 2.1 million). Around 550,000 were smuggled, though that could be 230,000 to over a million. Legal imports of US chips are about a fifth, or about 40% if chips are measured by memory speed instead. Only about 2% have both a Chinese processor and Chinese memory. Chinese firms also use about 670,000 units rented abroad. China's best-supplied firms still have about a tenth of what the top US firms have.
- **Source:** A US-China Net Assessment in AI Compute, https://techstatecraft.org/compute/, sections 4 and 5. Read in part.
- **Kind:** measured. The same estimates and interests as A2. Smuggling is the least certain part.
- **Current?** Figures are for the end of 2026. The new rules in B3 and B4 aim at the rented and smuggled parts.
- **Find on page:** "will use 8× as much compute as Chinese companies"

#### A4. The Institute for Progress reckons China is 6.5 months behind, and would be about 13 without copying US models
- **Track:** status: current | by: Institute for Progress (Fist, Adamson, Pilz) | from: outside | published: 2026-10-19 | checked: 2026-12-28 | shelf: 120d | about: china, compute, distillation, forecasts
- **What it says:** The authors measure China as 6.5 months behind, with the top five US labs holding about 16 times the computing of China's top five. The 13 months is not a separate measurement. They assume distillation makes up about half of the gap that would otherwise exist, and double the 6.5. The half comes from a senior Anthropic executive's estimate. DeepSeek experiments gave a similar figure, but the authors say that is not solid proof. They say a package of new controls, if adopted now, would add about 6.6 months by the end of 2027. Others think copying matters far less; see `Chinese AI labs.md`, D8 and D9.
- **Source:** How to Increase America's AI Lead Over China, https://ifp.org/how-to-increase-americas-ai-lead-over-china, summary and appendices. Read in part.
- **Kind:** measured. The 6.5 months is an estimate from data. The rest is a model tuned to fit it, by advocates of tighter controls. Pilz also co-wrote A2, so the two are not independent.
- **Current?** Uses data to autumn 2026.
- **Find on page:** "US frontier doubles every 3.3 months"

#### A5. Labs short of computing do not seem to invent their way across a tenfold gap
- **Track:** status: current | by: Epoch AI (Anson Ho) | from: outside | published: 2026-04-07 | checked: 2026-12-28 | shelf: 365d | about: compute, china, open-weights
- **What it says:** A popular story says scarcity forces clever tricks that cancel the advantage of scale. Ho finds little sign of this. Efficiency ideas spread to rich labs as well. Many big advances came from the labs with the most computing. The strongest explanation he finds for how poorer labs stay close is distillation. His own weak guess is that it narrows a tenfold gap several times over without closing it.
- **Source:** Keeping up with the GPTs, https://epoch.ai/gradient-updates/keeping-up-with-the-gpts. Read in part.
- **Kind:** opinion. A data-based essay by an independent research group, not a formal study.
- **Current?** Consistent with later gap estimates.
- **Find on page:** "ace up their sleeve"

#### A6. Huawei will make under 4% as much AI computing power as Nvidia in 2026, held back by memory
- **Track:** status: current | by: Epoch AI | from: outside | published: 2026-09-04 | checked: 2026-12-28 | shelf: 120d | about: china, chips, nvidia, forecasts
- **What it says:** Huawei's best chip has about half the performance of Nvidia's H100 from 2022. The bottleneck is high-bandwidth memory, the fast memory stacked beside AI processors, which China is only starting to make. With Chinese memory alone, Huawei could be at about 1% of Nvidia through 2028. Epoch expects each Huawei chip to stay three to four years behind Nvidia's through 2030. A 2025 estimate from the Council on Foreign Relations gave a similar 4% for 2026 under its most generous assumptions, and under 3% in its middle case. The 4% is the figure Anthropic cites.
- **Source:** Will Huawei catch up to Nvidia by 2030?, https://epoch.ai/publications/huaweis-roadmap-to-2031, key takeaways. China's AI Chip Deficit, https://www.cfr.org/articles/chinas-ai-chip-deficit-why-huawei-cant-catch-nvidia-and-us-export-controls-should-remain. Both read in part.
- **Kind:** measured. Epoch is independent. The Council's author, Chris McGuire, supports controls.
- **Current?** Two separate methods agree. More smuggled memory would raise the figure.
- **Find on page:** "less than 4%"

#### A7. China is more exposed than the US to a break in chip supply
- **Track:** status: current | by: Epoch AI (Daniel Carey) | from: outside | published: 2026-10-06 | checked: 2026-12-28 | shelf: 365d | about: chips, china, economy, geopolitics
- **What it says:** Most advanced processors are made in Taiwan. For every $1,000 China spent in 2022, about $15.20 reached chipmakers, against $5.70 for the US. In a modeled shock that combines trouble in Taiwan with a trade split between China and the West, China's advanced processor prices rise 17-fold and US prices about 20%. China's real spending falls 3%, against 0.6% for the US.
- **Source:** China is more exposed to semiconductor supply-chain disruptions than the US, https://epoch.ai/publications/china-us-semiconductor-supply-chain-exposure. Read the overview.
- **Kind:** measured. An economic model on 2022 trade tables, before the AI building boom. The author says the size is uncertain but the direction held in every test.
- **Current?** The latest estimate, on old data. US exposure may have grown since.
- **Find on page:** "2.7× the $5.7"

### B. The US rulebook

#### B1. US chip controls grew step by step from October 2022, each closing a gap in the last
- **Track:** status: current | by: Congressional Research Service | from: outside | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: export-controls, china, us-policy, history
- **What it says:** The first rules covered top AI chips and chipmaking tools. In October 2023 they were widened, because Nvidia had made chips for China just under the limit. December 2024 added high-bandwidth memory. In January 2025 the outgoing Biden team wrote a worldwide "AI Diffusion Rule" that sorted countries into tiers. The Trump team never enforced it and formally removed it in November 2026.
- **Source:** U.S. Export Controls and China: Advanced Semiconductors (R48642), https://www.everycrsreport.com/reports/R48642.html. Read in part.
- **Kind:** documented. Congress's nonpartisan research staff.
- **Current?** Updated 11 December, before the new bill passed (B4).
- **Find on page:** "chips designed for China that fell just below"

#### B2. The US opened the door to Nvidia's H200 in January 2026, but Beijing held most of them back
- **Track:** status: partly | by: US Commerce Department; Rhodium Group (Goujon, Reynolds) | from: outside | published: 2026-12-02 | checked: 2026-12-28 | shelf: 30d | about: export-controls, nvidia, china, us-policy | see: B4
- **What it says:** The H200 is a strong chip one generation behind Nvidia's Blackwell. Since 15 January, sales to China have been judged case by case instead of presumed refused. The US takes 25%. Sales to China may not exceed half of US sales, and the chips must be tested in the US. By 11 May Chinese buyers had asked for about 3.44 million H200s and similar AMD chips, and nearly 880,000 were approved, but none had shipped. In November about 600,000 were reported waiting in Hong Kong for Beijing's permission.
- **Source:** Commerce rule, https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm. Recursive Self-Denial, https://rhg.com/research/recursive-self-denial-us-tech-controls-at-a-crossroads. Hong Kong figure and 25% cut: https://www.everycrsreport.com/reports/R48642.html. All read in part.
- **Kind:** documented for the rule. The license figures were released by a House committee and reported by Rhodium, a research firm.
- **Current?** The rule stands today. The new bill would write similar conditions into law and add notice to Congress.
- **Find on page:** "no more than 50% of the total product shipped"; "3.44 million NVIDIA H200"

#### B3. Since 19 November 2026, renting large amounts of US-chip power to Chinese firms abroad needs a US license
- **Track:** status: current | by: US Commerce Department, Bureau of Industry and Security | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 30d | about: export-controls, data-centers, china, compute, us-policy
- **What it says:** Chinese firms could mostly rent chips they were not allowed to buy. Now a data center outside the US needs a license to give a firm based in China access to more than a set amount, roughly 760 of Nvidia's H100 chips. Existing providers must have a license by 17 February 2027. Applications are judged case by case. Use only for systems that recommend content is exempt if reported. The rule also requires licenses to ship top chips to Indonesia, Malaysia, Singapore, Thailand and Brazil, with an exemption for US-based companies that report. Data centers inside the US are not covered. Comments close on 19 January 2027.
- **Source:** Interim final rule, https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm, summary and sections I to III. Read in part. The H100 conversion is from https://www.chinatalk.media/p/the-remote-access-rule-will-slow.
- **Kind:** documented. The rule itself.
- **Current?** In force, but "interim", so it may change after comments. The new bill also orders a remote-access rule within 60 days.
- **Find on page:** "12,000,000 ``aggregate TPP''"

#### B4. Congress passed a law fixing the ban on selling China top AI chips, and it will most likely take effect on 2 January 2027 without Trump's signature
- **Track:** status: current | by: Kharon; Traverse; CNBC | from: outside | published: 2026-12-27 | checked: 2026-12-28 | shelf: 30d | about: export-controls, nvidia, china, us-policy, law
- **What it says:** The Export Controls Modernization Act passed the Senate without objection and the House 331 to 0, with 101 not voting. Commerce would have to refuse every license for the fastest chips, Blackwell class and up, to buyers in China and a few other countries such as Russia and Iran, and to Chinese companies on the Pentagon's military list wherever they are, which includes Alibaba, Tencent and Baidu. Such sales are already presumed refused; the bill takes away the choice. The limit could not be adjusted for 18 months. H200-class chips would need individual licenses and 15 days' notice to Congress. Trump said on 24 December he would sign, then on 27 December that he would not, but would let it become law. It reached him on 21 December. He has ten days, not counting Sundays.
- **Source:** Kharon brief, https://www.kharon.com/brief/chip-export-controls-congress-trump-china. CNBC, https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html. Timing: https://traverseintel.com/analysis/s-6088-pocket-veto-119th-congress-export-controls-bill. All read. The bill's own text could not be opened.
- **Kind:** reported. News and specialist analysis of the text. Traverse is a trade-analysis site this library has not used before.
- **Current?** Not law as of 28 December. Check on or after 2 January.
- **Find on page:** "shall deny all licenses"; "Most likely law without signature"

#### B5. The bill also orders chip tracking and a public list of model copiers, but both are softer than headlines suggest
- **Track:** status: current | by: Traverse; NPR | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 30d | about: export-controls, chips, distillation, law
- **What it says:** Within a year Commerce must require some way of confirming that exported chips have not been moved. A location signal is one option, not the only one. The text does not order a remote off switch, and Commerce can waive the section. Commerce must also publish a list of foreign firms that copied US models through mass querying. Being on that list does not by itself require a license or make a model illegal to use. Within 210 days officials must vote on whether to put those firms on the US trade blacklist, which would restrict what can be sold to them. Commerce could also impose a license by a notice to one company. Maximum civil fines rise to $1.2 million or four times the deal's value.
- **Source:** https://traverseintel.com/analysis/s-6088-ai-model-extraction-attackers-list-entity-list-vote and https://traverseintel.com/analysis/s-6088-apa-exemption-waivers-commerce-chip-rule-deadlines, both read. NPR via https://www.opb.org/article/2026/12/22/heres-whats-in-the-new-bill-limiting-nvidia-chip-sales-to-china.
- **Kind:** reported. Close readings of the bill, which this file could not check against the text. NPR's shorter account says the bill prohibits distillation; the closer reading does not support that.
- **Current?** Depends on the bill becoming law (B4).
- **Find on page:** "does not make it unlawful to use, buy or host"; "does not direct a kill switch or geofencing"

#### B6. Allies' chipmaking machines are the next fight, and one study says a wider ban would hit China's future chip output hard
- **Track:** status: current | by: Center for Technology Statecraft; TrendForce | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: export-controls, chips, eu, china
- **What it says:** Making advanced chips needs lithography machines, which print the circuits. The very best, called EUV, are already barred to China. The next best, called immersion DUV, mostly come from ASML in the Netherlands. The study says banning new ones could cut the AI chips China's printing machines can turn out in 2035 by over 70%, compared with no ban. It estimates Chinese-owned factories already had 343 by the end of March 2026. The bill gives allies 150 days, which can be extended by 90, to match US rules before Washington applies its own to their machines. The EU, the Netherlands and Japan objected.
- **Source:** https://techstatecraft.org/compute/ and TrendForce, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc. Both read in part. Reactions: https://en.wikipedia.org/wiki/Export_Controls_Modernization_Act_of_2026.
- **Kind:** measured, as a forecast by advocates of controls. ASML, which would lose sales, says limits on servicing could speed up rivals.
- **Current?** Nothing is agreed with allies yet.
- **Find on page:** "the most durable SME chokepoint after EUV"; "343"

### C. Smuggling and evasion

#### C1. Epoch's central estimate is 660,000 H100-equivalents smuggled into China by the end of 2025, about a third of its computing
- **Track:** status: current | by: Epoch AI | from: outside | published: 2026-04-29 | checked: 2026-12-28 | shelf: 120d | about: export-controls, china, chips, compute
- **What it says:** The figure translates all chips into units of one Nvidia H100. The 90% range is very wide: 290,000 to 1.6 million. It is built from court cases and press investigations, plus a guess about how many cases are caught. Trade records are a separate check, published later: from April 2024 to June 2025 China recorded $3.8 billion of servers arriving from Malaysia, while Malaysia recorded sending $0.6 billion.
- **Source:** Diversion and resale, https://epoch.ai/publications/chip-smuggling. Malaysia, https://epoch.ai/data-insights/malaysia-china-chip-smuggling. Both read in part.
- **Kind:** measured. Independent and open about its method, but smuggling is hidden by design.
- **Current?** Still the figure most often cited. C2 uses another method, customs records, and its amounts to the end of 2025 add up to about 890,000, inside the range here.
- **Find on page:** "Diversion and resale"; "via Malaysia"

#### C2. Smuggled chips fell from about 9% of new world supply in early 2025 to under 1% by autumn 2026
- **Track:** status: disputed | by: Epoch AI | from: outside | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: export-controls, china, chips | see: C3
- **What it says:** The share peaked at 8.8% in spring 2025, was under 4% for the next year, and reached 0.8% in the third quarter of 2026. Smuggled chips also doubled in price by mid-2026. The share hides something. Epoch's own numbers imply about 409,000 H100-equivalents in the first half of 2025, 236,000 in the second half, and 282,000 in the first half of 2026. The third quarter of 2026 alone was about 55,000, some 60% below the earlier quarterly pace. That last figure depends on a guess about how much extra smugglers' buyers were paying. Epoch thinks US enforcement and China's own import limits caused the drop.
- **Source:** Chips smuggled to China are a shrinking share of global compute, https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share. Read in full. Volumes are from its data.
- **Kind:** measured, from customs records, so goods never declared are missed. Epoch warns that better hiding would look like less smuggling. The point about volume is this file's reading.
- **Current?** Newest quarterly series, disputed by C3.
- **Find on page:** "fell to less than 2% of world supply"

#### C3. SemiAnalysis says 2026 trade records show large-scale smuggling is undeniable
- **Track:** status: disputed | by: SemiAnalysis | from: expert | published: 2026-12-04 | checked: 2026-12-28 | shelf: 120d | about: export-controls, china, nvidia, chips | see: C2
- **What it says:** The firm says over 1.5 gigawatts of restricted Nvidia chips have ended up in China. It points to Chinese customs records showing 75 times more server value arriving from Taiwan than Taiwan says it sent. It explains that China records where goods were made and Taiwan records where they were sent, so the gap points to servers passing through third countries such as Malaysia. The value per unit also jumped in 2026, as if ordinary servers had been replaced by AI ones.
- **Source:** No Red Flags: Jensen Is Back, But Things Have Changed, https://newsletter.semianalysis.com/p/no-red-flags-jensen-is-back-but-things. Free part read.
- **Kind:** measured. A respected chip research firm that sells its data. The detailed method is behind a paywall. The firm itself says some mismatch in trade records is normal.
- **Current?** Covers much of 2026. It does not directly answer Epoch's figure for the third quarter.
- **Find on page:** "more than 1.5GW of Nvidia chips"

#### C4. The Megaspeed affair turned smuggling into a political crisis and helped push the bill through
- **Track:** status: current | by: Rhodium Group; National Committee on US-China Relations | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 30d | about: nvidia, export-controls, china, us-policy
- **What it says:** Megaspeed is a Singapore-based cloud company and a large Nvidia customer. US officials suspect it helped restricted chips reach Chinese users. Commerce put it and six others on its trade blacklist on 23 November. Nvidia's chief, Jensen Huang, had resigned at his board's request and was reinstated the same day. Megaspeed denies wrongdoing and had not been charged as of mid-December. On 8 December prosecutors did charge a Chinese technology executive with conspiring to divert servers for it and its customers. A separate US case, from March 2026, charges a co-founder of the server maker Supermicro over $2.5 billion of Nvidia chips.
- **Source:** Recursive Self-Denial, https://rhg.com/research/recursive-self-denial-us-tech-controls-at-a-crossroads. Trump Hosts Xi at G20, https://ncuscr.substack.com/p/trump-hosts-xi-at-g20-us-china-ai. Supermicro case: https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share. All read in part.
- **Kind:** reported. Investigations are open and the charges are allegations. Claims about individuals are left out here because they are contested.
- **Current?** Moving quickly. Nvidia's side is in `AI chips and the supply chain.md`, F4.
- **Find on page:** "Megaspeed"; "Nvidia Probes Widen"

#### C5. Access to Claude is resold inside China for as little as a tenth of the official price
- **Track:** status: current | by: ChinaTalk | from: expert | published: 2026-05-05 | checked: 2026-12-28 | shelf: 120d | about: china, distillation, anthropic-company, pricing
- **What it says:** Anthropic does not sell to China. In September 2025 it also barred companies more than half owned from such places, wherever they operate. Yet resellers called "transfer stations" offer Claude openly, usually at 70 to 90% off. They split subscriptions among many users, register accounts in bulk, or quietly swap in a weaker model. Every prompt passes through the reseller, who could keep or sell it; how often that happens is unverified. A cheap reseller is a privacy and quality risk for anyone.
- **Source:** How to Buy Cheap Claude Tokens in China, https://www.chinatalk.media/p/how-to-buy-cheap-claude-tokens-in. Company rule: https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions. Both read in full.
- **Kind:** reported. Shows the market exists. It does not measure its size.
- **Current?** As of May 2026. Anthropic's enforcement since then was not checked.
- **Find on page:** "10% of the original price"; "more than 50% owned"

### D. Do the controls work?

#### D1. A US commission finds the controls are the main thing slowing China, and that they buy time, not victory
- **Track:** status: disputed | by: US-China Economic and Security Review Commission | from: outside | published: 2026-11-18 | checked: 2026-12-28 | shelf: 365d | about: export-controls, china, us-policy | see: D2
- **What it says:** The commission says China's drive for its own chips began before the controls, which did not cause it but made it more urgent. The value of the controls, it says, is the time they buy. It says US and allied strength is greatest in chips and tools. It also concedes that China makes near-leading models with much less computing, and that China has its own lever in critical minerals.
- **Source:** 2026 Annual Report, chapter 8, https://www.uscc.gov/annual-report/2026/chapter-8-silicon-to-sovereignty-chinas-bid-to-control-the-ai-tech-stack, summary and key findings. Read those parts.
- **Kind:** opinion. A body set up by Congress, with a long record of being tough on China.
- **Current?** A live argument (D2, D3).
- **Find on page:** "principal tool slowing China"; "did not drive China's indigenization efforts"

#### D2. Critics say the controls backfired by giving China's chipmakers a protected market
- **Track:** status: disputed | by: Rakesh Kumar, University of Illinois | from: expert | published: 2026-10-16 | checked: 2026-12-28 | shelf: 365d | about: export-controls, china, nvidia, business | see: D1
- **What it says:** Kumar argues that most uses of AI do not need the very best chips, and that cutting China off spurred it to invest in its own suppliers. Trump makes a similar argument against the new bill. Kumar concedes that in the short term Chinese firms cannot match Western ones on the cost of running models for customers. Fortune adds that Nvidia's share of China's data-center chips fell to 34% in the first half of 2026, and that large Chinese models now run on home-made chips. A rising home share also partly reflects fewer imports, not only more production.
- **Source:** 'I told you so', https://fortune.com/2026/10/16/china-chip-export-controls-failed-rakesh-kumar. Read the main part. Trump's view: https://www.aljazeera.com/news/2026/12/28/trump-refuses-to-sign-us-congresss-effort-to-restrict-chip-sales-to-china.
- **Kind:** opinion. An engineering professor with a long-held view. Market share is not the same as total capability (A6).
- **Current?** A live argument.
- **Find on page:** "had the opposite effect"

#### D3. Kyle Chan says existing controls work, but each new one buys less and costs more
- **Track:** status: current | by: Kyle Chan, Brookings | from: expert | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: export-controls, china, geopolitics
- **What it says:** Chan puts China six to nine months behind. He would keep today's controls and close the rental gap. He doubts the idea of selling China weaker chips to keep it hooked. He warns that further tightening invites China to use its hold on rare earths, metals needed for magnets and electronics, as an off switch of its own.
- **Source:** Is the Juice Worth the Squeeze With Export Controls?, https://foreignpolicy.com/2026/12/23/chips-ai-exports-trump-act-semiconductor. Read in full.
- **Kind:** opinion. A China technology specialist with no stake found.
- **Current?** Written two days after the bill passed.
- **Find on page:** "there is only so much juice left"

#### D4. The rental rule could delay China's best training runs by about six months by 2028, if it is enforced
- **Track:** status: current | by: ChinaTalk | from: expert | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: export-controls, data-centers, china, forecasts
- **What it says:** Rented chips are about a fifth of China's computing, and a third of the part good enough for leading models. The authors guess the rule will reach about 55% of it if it is enforced and most applications are refused. That sets China's training power back about six months by the end of 2028; the middle half of their runs gave four to nine. This is a delay in computing, not in model quality. The Center for Technology Statecraft is less hopeful. It thinks the rule touches about half of rented computing but cuts it by only about a fifth by 2030, because Chinese firms would rent elsewhere, mainly inside the US.
- **Source:** The Remote Access Rule Buys Six Months of Compute Lead, https://www.chinatalk.media/p/the-remote-access-rule-will-slow. Read the estimate and enforcement sections. The lower estimate: https://techstatecraft.org/compute/.
- **Kind:** measured. Simulations with large assumptions, by two groups that broadly favor controls.
- **Current?** Made before Congress passed its bill.
- **Find on page:** "about six months by the end of 2028"

#### D5. Others say renting to China is safer than cutting it off
- **Track:** status: current | by: Dragonometry; Dylan Patel (SemiAnalysis) | from: expert | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: export-controls, data-centers, china, business
- **What it says:** Patel argues that a Chinese lab renting abroad pays US firms, keeps its data outside China and depends on something Washington can turn off. Push it onto Huawei chips and all three are lost. The newsletter adds that a crackdown could raise tension over Taiwan. Others argue the reverse on Taiwan, that weaker computing makes China more cautious.
- **Source:** Chip hawks are fighting yesterday's war, https://dragonometry.substack.com/p/chip-hawks-are-fighting-yesterdays. Free part read. Patel's words are quoted there from a podcast not checked here.
- **Kind:** opinion. Patel's firm sells research to the chip and cloud industry.
- **Current?** Written just before the rule in B3 took the other path.
- **Find on page:** "the best thing for America"

#### D6. By 2030 the US lead in computing used could be 6 to 1 or 71 to 1, depending on policy
- **Track:** status: current | by: Center for Technology Statecraft (Konstantin Pilz, Saif Khan) | from: outside | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: forecasts, export-controls, compute, china
- **What it says:** With only the rules of November 2026, the lead rises to about 10 to 1 in 2028 and slips to 6 to 1 by 2030 (range 4 to 9). Seven targeted controls give 13 to 1 (8 to 20). Those seven plus ten broader ones give 71 to 1 (39 to 109). The authors do not weigh the economic cost or the effect on relations with China. Rhodium's separate scenarios end 2030 at 3 or 5 to 1 if Washington turns to deal-making, and at 5 or 17 to 1 if it enforces firmly. Which of each pair depends on how fast China's own chip output grows.
- **Source:** https://techstatecraft.org/compute/, figure 1 and table 1. Rhodium, https://rhg.com/research/recursive-self-denial-us-tech-controls-at-a-crossroads. Both read in part.
- **Kind:** measured, as a forecast. The top scenario makes strong assumptions, for example that China's most advanced chip production winds down by the end of 2027. The two groups count differently, so compare directions, not sizes.
- **Current?** Neither includes the new bill as passed.
- **Find on page:** "7 targeted controls and 17 comprehensive controls"

### E. The 18-day Fable order

#### E1. A one-off letter put Claude Fable 5 and Mythos 5 under export control for every foreigner on earth
- **Track:** status: history | by: US Commerce Department (Howard Lutnick) | from: outside | published: 2026-06-12 | checked: 2026-12-28 | shelf: never | about: fable-5, mythos-5, export-controls, us-policy
- **What it says:** The letter of 12 June 2026 required a license before any foreign person, anywhere, could get either model. It cited a rule about military-intelligence uses. It gave no reason specific to these models. Anthropic could not check nationality in real time, so it switched both off for everyone. US partners got Mythos 5 back on 26 June. The order was withdrawn on 30 June, 18 days after it was issued, and the public got Fable 5 back on 1 July.
- **Source:** The letter, https://www.justsecurity.org/wp-content/uploads/2026/12/June-12-BIS-Letter-to-Anthropic.pdf. Redeploying Claude Fable 5, https://www.anthropic.com/news/redeploying-fable-5. Both read in full.
- **Kind:** documented. The order itself, plus Anthropic's account.
- **Current?** Over. What the models did, and both sides' stories, are in `Claude model history.md`, E3 to E6.
- **Find on page:** "744.22(b)"; "no reliable way to verify nationality"

#### E2. Lawyers agreed the order was a first, and disagreed on how solid it was
- **Track:** status: history | by: Alan Rozenshtein (Lawfare); Brian Egan (Just Security) | from: expert | published: 2026-06-15 | checked: 2026-12-28 | shelf: never | about: export-controls, law, fable-5, governance
- **What it says:** Export law normally covers sending goods or know-how out of the country. Here it was applied to letting someone use a model that stays on US servers. Rozenshtein found the legal basis plausible but said it was unclear that use of this kind counts as an export. Egan, a former State Department legal adviser, said private letters of this type are common but none had been so broad. No court ruling on the point was found.
- **Source:** A Kill Switch for Frontier AI, https://www.lawfaremedia.org/article/a-kill-switch-for-frontier-ai. Legal Considerations, https://www.justsecurity.org/142745/law-anthropic-export-controls. Both read in full.
- **Kind:** opinion. Two lawyers writing within days. Rozenshtein has since joined Anthropic's staff.
- **Current?** Still unsettled. US licensing of models is followed in `US AI law, courts and liability.md`.
- **Find on page:** "first time that export controls have been enforced"; "is unprecedented"

#### E3. The order ended with promises from Anthropic, not a ruling on who was right
- **Track:** status: history | by: Al Jazeera; Anthropic | from: outside | published: 2026-07-01 | checked: 2026-12-28 | shelf: never | about: fable-5, governance, us-policy, anthropic-company
- **What it says:** Lutnick's closing letter said Anthropic had agreed to look for and fix security risks, work with the government on standards for coming models, and report malicious activity. Anthropic had said the government should be able to block unsafe releases, but through a fair and open legal process, and that this was not one.
- **Source:** https://www.aljazeera.com/economy/2026/7/1/us-lifts-restrictions-on-powerful-ai-models-fable-mythos-anthropic-says. Anthropic's statement, https://www.anthropic.com/news/fable-mythos-access. Both read in full.
- **Kind:** reported, plus Anthropic's own position on a case about itself.
- **Current?** A record. Whether the promises were kept was not checked.
- **Find on page:** "proactively detect and address security risks"; "transparent, fair, clear, and grounded in technical facts"

#### E4. Dean Ball's lesson: a leading US lab now needs a government green light in practice
- **Track:** status: current | by: Dean Ball, former White House AI adviser | from: expert | published: 2026-06-16 | checked: 2026-12-28 | shelf: 120d | about: governance, us-policy, fable-5, regulation
- **What it says:** Ball argued that whatever the law says, no company at the frontier can now release a model the government dislikes. He is not asking for a licensing agency. He wants Congress to pass a law that sets limits on both the industry and the government, with independent private bodies making the technical judgments. For users the lesson is plainer: a hosted model can disappear within hours with little explanation.
- **Source:** Leviathan Waking, https://www.hyperdimensional.co/p/leviathan-waking. Read in full apart from a short passage.
- **Kind:** opinion. An insider view from someone who helped write the administration's AI plan. The lesson for users is this file's.
- **Current?** No similar order against another model was found by 28 December.
- **Find on page:** "you do need an explicit green light"

### F. What each side wants

#### F1. The US plan is to sell the world American AI while denying China the best chips
- **Track:** status: current | by: White House; US Commerce Department | from: outside | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: us-policy, export-controls, geopolitics, business
- **What it says:** The July 2025 AI Action Plan calls for exporting full packages of US chips, models and software so that allies do not depend on rivals. It also calls for location checks on chips and pressure on allies to match US controls. In November 2026 Commerce named 33 ready-made groups of companies to sell such packages. No signed foreign deal under the program was found.
- **Source:** America's AI Action Plan, https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf, export sections. Commerce, https://www.trade.gov/press-release/department-commerce-designates-si-export-packages-announces-next-phase-american-si. Both read in part.
- **Kind:** documented. Official plans, which are aims and not results.
- **Current?** Still the stated policy. The H200 sales (B2) sit awkwardly with it.
- **Find on page:** "Export American AI to Allies and Partners"; "initial 33 pre-set consortia"

#### F2. China's plan is self-reliance in chips and fast use of AI across the economy
- **Track:** status: current | by: Chinese government (CSET translation) | from: outside | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: china, chips, economy, geopolitics
- **What it says:** The plan for 2026 to 2030 promises "extraordinary measures" to break through in chips and other core technology. It also backs the "AI+" drive to put AI into industry and services, and open-source AI. Chinese chipmakers have reportedly also been told to buy at least half their equipment at home. Analysts at MERICS, a European China institute, say self-reliance is the top goal whether or not the US sells chips.
- **Source:** 15th Five-Year Plan, https://cset.georgetown.edu/wp-content/uploads/t0674_15th_five_year_plan_EN.pdf, technology and AI passages. Equipment rule: a Reuters report from unnamed sources, listed in https://www.everycrsreport.com/reports/R48642.html. MERICS: https://merics.org/en/comment/chinas-next-five-year-bet-ai-self-reliance-diffusion-and-lot-hype.
- **Kind:** documented. An official plan, translated by a US university center. Ambition is not achievement (F6).
- **Current?** Runs to 2030.
- **Find on page:** "adopt extraordinary measures to promote decisive"

#### F3. China has drafted its own export controls on AI, reaching the weights of very large models
- **Track:** status: current | by: China's Ministry of Commerce, read by the Cloud Security Alliance and ChinaTalk | from: outside | published: 2026-10-16 | checked: 2026-12-28 | shelf: 30d | about: china, export-controls, open-weights, regulation
- **What it says:** The draft adds 40 technologies to China's control lists, 23 of them in AI. Weights, the files that are the model, would need permission to leave China if the model is very large, by training effort or by size, or ranks in the world's top ten. Using a Chinese model over the internet does not count as export, and models already public are excluded. A duty to register technology exports applies now. If finished as drafted, the best future Chinese open models would have to be reported and licensed before release abroad. One reading is that the license would be automatic.
- **Source:** Cloud Security Alliance, https://labs.cloudsecurityalliance.org/research/csa-research-note-china-ai-export-controls-announcement-48-2. MOFCOM's New Rules, https://www.chinatalk.media/p/mofcoms-new-ai-rules. Both read in part.
- **Kind:** reported. Two outside readings of a Chinese document not read here. How the license would work in practice is unknown.
- **Current?** Comments closed on 15 November. No final version was found by 28 December.
- **Find on page:** "draft open for comment until November 15, 2026"

#### F4. Beijing rejects calls to slow down as a way to lock in America's lead
- **Track:** status: current | by: Rest of World | from: outside | published: 2026-09-23 | checked: 2026-12-28 | shelf: 120d | about: china, geopolitics, governance, anthropic-company
- **What it says:** In September 2026 Anthropic's chief, Dario Amodei, called for leading labs to pace themselves. China's foreign ministry called this fear-mongering that would harm world cooperation. He had also asked for tighter chip limits on China, and a state-backed newspaper said the real aim was keeping US dominance. China offers its own forum, the World AI Cooperation Organization, which cannot set binding rules; see `EU and worldwide AI rules.md`, G8.
- **Source:** Dario Amodei wants to slow AI. China isn't taking orders, https://restofworld.org/2026/china-rejects-dario-amodei-anthropic-ai-slowdown-trump-xi. Read in full.
- **Kind:** reported. The essay itself is covered in `AI improving AI and pacing the frontier.md`.
- **Current?** Softer official words followed at November's summit (H2).
- **Find on page:** "confrontation and vicious competition"

#### F5. Anthropic wants democracies to hold a 12 to 24 month lead, and a China scholar calls its case dogma
- **Track:** status: current | by: Anthropic; Jeffrey Ding | from: anthropic | published: 2026-05-14 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, china, export-controls, forecasts
- **What it says:** Anthropic asks for tighter chip controls, a stop to distillation and wide export of US AI. It argues a lead gives room to work on safety, and says only 3 of 13 top Chinese labs had published safety tests as of 2025. Its claim that the US could have 11 times China's computing depends on stricter controls. Ding replies that it assumes powerful AI is about two years away, that its benefits would spread almost at once, and that only two futures exist. The lead it wants is well above today's 6 to 9 months.
- **Source:** 2028: Two scenarios for global AI leadership, https://www.anthropic.com/news/2028-ai-leadership. ChinAI #360, https://chinai.substack.com/p/anthropics-dogmatic-views-on-us-china. Both read in full. The 11 times matches https://ifp.org/the-b30a-decision, in the case where chip exports are banned and some smuggling goes on.
- **Kind:** opinion on both sides. Anthropic would gain commercially from weaker Chinese rivals.
- **Current?** Still its stated position. It backed the 2025 diffusion rule too, which is now gone.
- **Find on page:** "lock in a 12-24 month lead"; "dogma all the way down"

#### F6. No one has shown how big a lead is "enough", and fear of China may outlast any lead
- **Track:** status: current | by: Zilan Qian (GovAI); Nick Corvino (ChinaTalk) | from: expert | published: 2026-12-04 | checked: 2026-12-28 | shelf: 120d | about: china, geopolitics, forecasts, governance
- **What it says:** Qian argues that Americans often mistake China's plans for results, and that "but China" is used against any slowdown whatever the facts. Qian sees chips and memory, not electricity, as China's limit. Corvino makes a related case. Chinese labs move faster by following, like a cyclist riding behind another. If US labs slowed, Chinese labs would slow too, so pacing may cost less of the lead than people assume. He adds that this holds only if every leading US lab slows, which probably needs the government, and that the gap would still shrink somewhat.
- **Source:** Why the US May Never Feel Comfortable Pacing, https://www.chinatalk.media/p/why-the-us-may-never-feel-comfortable. If US AI slows down, https://www.chinatalk.media/p/if-us-ai-slows-down-what-happens. Both read in part.
- **Kind:** opinion. Reasoned arguments. The following effect has not been tested.
- **Current?** Part of the debate Amodei's essay started.
- **Find on page:** "Strategy is not equal to actual capability"; "slows down"

### G. Sovereign AI: can other countries stand on their own?

#### G1. Most "sovereign AI" projects lean on American partners and chips
- **Track:** status: current | by: Center for a New American Security (Chavez, Chilukuri, Scanlon) | from: outside | published: 2026-08-18 | checked: 2026-12-28 | shelf: 120d | about: geopolitics, data-centers, nvidia, investment
- **What it says:** Sovereign AI means a country controlling its own AI computing, data or models. The center counted 184 projects. The Middle East and East Asia have over 80% of the disclosed money. More than three in five projects name a foreign partner, and four in five of those involve a US company. Nvidia chips appear in 45% of infrastructure projects. The share with no disclosed foreign partner has grown from 31% to 37% since April 2026. The center says no country, not even the US, can control every part of AI.
- **Source:** Sovereign AI Index, https://interactives.cnas.org/reports/sovereign-ai-index. Read the main findings.
- **Kind:** measured. A hand-built count using data to June 2026. Money totals mix announced and spent. The center is a Washington security think tank and had corporate funding for the index.
- **Current?** Newest count found.
- **Find on page:** "gap between sovereign aspiration and capacity remains vast"

#### G2. The Gulf bought its way in: the UAE got license-free chips in July 2026
- **Track:** status: current | by: US Commerce Department | from: outside | published: 2026-07-14 | checked: 2026-12-28 | shelf: 120d | about: export-controls, geopolitics, data-centers, investment
- **What it says:** From 10 July 2026 the United Arab Emirates government and approved companies can import advanced US chips without a license each time. The rule points to close military ties and to Emirati investment in the US of over $1 trillion. Other buyers in the country still need licenses. It shows access to chips being used as a reward between governments.
- **Source:** Federal Register, https://www.govinfo.gov/content/pkg/FR-2026-07-14/html/2026-14132.htm. Read in part.
- **Kind:** documented. The rule itself. The last sentence is this file's reading.
- **Current?** In force as far as found.
- **Find on page:** "license-free access to advanced computing"

#### G3. Carnegie's advice to middle powers: bargain for access now, and keep the means to build quickly later
- **Track:** status: current | by: Carnegie Endowment (Anton Leicht, Sam Winter-Levy) | from: expert | published: 2026-09-28 | checked: 2026-12-28 | shelf: 365d | about: geopolitics, compute, governance
- **What it says:** The authors think countries such as Germany, India, Japan and the UK cannot race the US and should not simply rely on it. They suggest "breakout capacity": enough chips, power and people to build a model near the best in a hurry if access is cut. They guess that would take a few percent of world computing, which is still more than these countries have. Meanwhile they should negotiate firm access terms.
- **Source:** AI Breakout Capacity, https://carnegieendowment.org/research/2026/09/artificial-intelligence-ai-development-breakout-germany-india-japan-uk-middle-power. Opening sections read.
- **Kind:** opinion. A think-tank proposal that no country has tried.
- **Current?** Written with the June order in mind.
- **Find on page:** "rationed, conditioned, and switched on or off"

#### G4. The Fable order alarmed Europe and Britain, and gave local suppliers a sales pitch
- **Track:** status: current | by: BankInfoSecurity (David Meyer); Mistral | from: outside | published: 2026-06 | checked: 2026-12-28 | shelf: 120d | about: eu, uk, fable-5, geopolitics
- **What it says:** Britain's AI minister said the most advanced AI had been cut off by another country's decision. French politicians of different parties called for European alternatives. In August the French lab Mistral began offering processing kept inside a chosen region, and talked of up to 1 gigawatt of computing by 2030. That is a plan, and small beside US builders.
- **Source:** https://www.bankinfosecurity.com/us-anthropic-export-controls-sparks-sharp-eu-reaction-a-31972. Mistral, https://mistral.ai/news/regional-inference-open-models-new-compute. Both read in part.
- **Kind:** reported, plus a company describing its own product. Reactions are not policy.
- **Current?** Whether budgets followed the words was not checked.
- **Find on page:** "cut off from everyone in Britain"; "In-region inference"

### H. Truce, talks and treaties

#### H1. Washington says the trade truce with China now runs to 10 July 2027, but the orders behind it had not been renewed
- **Track:** status: current | by: Associated Press (PBS); Traverse | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 30d | about: geopolitics, china, export-controls, us-policy
- **What it says:** US officials announced on 23 December that both sides had agreed a six-month extension. China's embassy had not commented when it was reported. The truce holds back two big weapons. One is a US rule extending blacklists to companies half owned by listed firms. The other is China's October 2025 rare-earth controls. Each pause has its own legal notice, and as of 23-24 December both still ran out on 10 January 2027. China's April 2025 licensing of seven rare earths was never paused. China has threatened countermeasures over the chip bill.
- **Source:** https://www.pbs.org/newshour/politics/trump-administration-says-the-u-s-and-china-have-agreed-to-extend-their-trade-truce-for-6-months. https://traverseintel.com/analysis/busan-truce-extension-china-rare-earth-suspension-january-10. Both read.
- **Kind:** reported. News of the announcement and a close reading of the notices.
- **Current?** Check for renewal notices after 10 January. Older pages say the truce itself ends then.
- **Find on page:** "until July 10, 2027"; "names no measure"

#### H2. Washington and Beijing agreed an AI incident channel in September, and talks had stalled by December
- **Track:** status: current | by: Al Jazeera; Business Standard on the Financial Times; Chinese foreign ministry | from: outside | published: 2026-12-14 | checked: 2026-12-28 | shelf: 30d | about: geopolitics, china, governance, us-policy
- **What it says:** At the Washington summit the White House announced a "communication channel" for AI incidents. In November, China's account of a meeting in Shenzhen said both should keep AI under human control. Official sessions expected in November and December did not happen. The Financial Times reported that Beijing was angered that the rental rule (B3) came out without warning. After the leaders' dinner in Miami on 15 December, China said Trump was "willing" to export more chips. The White House had not confirmed that.
- **Source:** https://www.aljazeera.com/news/2026/9/26/china-us-to-open-ai-communication-channel-after-summit-white-house-says. https://www.business-standard.com/world-news/china-us-ai-talks-hit-roadblock-ahead-of-trump-xi-g20-meeting-report-126121400162_1.html. https://www.fmprc.gov.cn/eng/xw/zyxw/202611/t20261119_12063139.html. https://ncuscr.substack.com/p/trump-hosts-xi-at-g20-us-china-ai.
- **Kind:** reported. Each government tells the story its own way.
- **Current?** No limits, inspections or binding terms were found.
- **Find on page:** "communication channel"; "have stalled"; "under human control"

#### H3. Two experts say a treaty is unlikely now, and suggest building toward one while keeping chip controls
- **Track:** status: current | by: Matt Sheehan and Scott Singer (Carnegie), Foreign Affairs | from: expert | published: 2026-11-27 | checked: 2026-12-28 | shelf: 120d | about: geopolitics, china, governance, existential-risk
- **What it says:** The authors think neither side trusts the other enough for a treaty. They propose four things at once: strict chip controls, safety rules at home, working-level talks on shared dangers such as losing control of a model, and money for ways to check compliance. They also want a crackdown on distillation. Repeated talks would also show each side how the other sees the risks.
- **Source:** The U.S.-China Endgame on AI, https://www.foreignaffairs.com/china/ai-us-china-endgame-tech-catastrophe-sheehan-singer. Read in full.
- **Kind:** opinion. Specialists in Chinese AI policy.
- **Current?** The December stall (H2) fits their doubt.
- **Find on page:** "The prospects of a treaty are currently slim"

#### H4. A 2023 design showed how a limit on training could be checked in principle
- **Track:** status: current | by: Yonadav Shavit | from: expert | published: 2023-03-20 | checked: 2026-12-28 | shelf: 365d | about: compute, governance, monitoring, chips
- **What it says:** The plan has three parts. Chips save occasional snapshots of what they are training. Labs keep records that let an inspector confirm the snapshots match the claimed training run. Regulators track who owns chips so that none go missing. It aims to catch large forbidden runs without reading a lab's secrets.
- **Source:** What does it take to catch a Chinchilla?, https://arxiv.org/abs/2303.11341. Abstract only.
- **Kind:** opinion. A technical proposal, not a working system.
- **Current?** Still the starting point for later work (H5).
- **Find on page:** "Verifying Rules on Large-Scale Neural Network Training"

#### H5. Inspectors could locate declared chips today; most ways of proving what the chips are doing need years of research
- **Track:** status: current | by: Machine Intelligence Research Institute; Ansari | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 365d | about: governance, chips, monitoring, compute
- **What it says:** The institute's review finds some checks are ready if inspectors may enter sites, such as counting chips. Most are not. Even so, it judges that checking many kinds of agreement is probably possible soon, if governments want it enough to allow inspections. Chips that can only do certain jobs, or shared data centers both sides trust, need years of development. One add-on security device might take under two. A 2026 survey of features built into chips reaches a matching result: the ones a treaty would need most are the least mature.
- **Source:** Mechanisms to Verify International Agreements About AI Development, https://arxiv.org/pdf/2506.15867, executive summary. Hardware-Level Governance of AI Compute, https://arxiv.org/abs/2604.04712, abstract only.
- **Kind:** opinion. Expert reviews. The institute campaigns for a halt to advanced AI, so its caution about readiness cuts against its own cause, and its optimism about feasibility does not.
- **Current?** Start-ups are trying to close the gap (H6).
- **Find on page:** "requiring years of R&D first"; "are also the least mature"

#### H6. Small hidden sites are the weak point, and only about 50 people work on the problem
- **Track:** status: current | by: How to Catch a GPU authors; South China Morning Post (in The Star) | from: expert | published: 2026-09-27 | checked: 2026-12-28 | shelf: 120d | about: monitoring, governance, data-centers, compute
- **What it says:** A site with about 10,000 H100-class chips draws around 10 megawatts and can mostly be spotted if nobody hides it. Below that, the odds fall fast, and even large sites cannot be ruled out if concealed. Start-ups are testing tools, but at tiny scale: in September one began an 18-month trial on 16 chips in Sweden. A policy head at that start-up guesses about 50 people in the world work on verification. Another researcher in the field says something workable could be built in 6 to 12 months. Beijing has rejected US location tracking on chips.
- **Source:** How to Catch a GPU, https://arxiv.org/html/2607.22619v1, sections 5.3 and 6. Can the US and China verify an AI deal?, https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/27/can-the-us-and-china-verify-an-ai-deal-start-ups-are-starting-to-build-the-tools. First read in part, second in full.
- **Kind:** measured as estimates, and reported. The 50 is one person's guess, and people in this field gain from more interest in it.
- **Current?** Newest work found.
- **Find on page:** "cannot be ruled out with full confidence"; "only around 50 people"

#### H7. Hendrycks, Schmidt and Wang say the threat of sabotage will stop any dash for dominance
- **Track:** status: disputed | by: Dan Hendrycks, Eric Schmidt, Alexandr Wang | from: expert | published: 2025-03-07 | checked: 2026-12-28 | shelf: 365d | about: geopolitics, defense, security, existential-risk | see: H8
- **What it says:** They call it mutual assured AI malfunction, after the cold war idea that nuclear powers deter each other. If one state seems about to gain total dominance through AI, rivals could sabotage its project, from hacking to strikes on data centers. Knowing this, no state would try. They add keeping chips from terrorists and staying competitive.
- **Source:** Superintelligence Strategy, https://arxiv.org/abs/2503.05628. Abstract only.
- **Kind:** opinion. A safety researcher, a former Google chief and the then head of Scale AI, a defense contractor.
- **Current?** Still widely discussed and still untested.
- **Find on page:** "met with preventive sabotage by rivals"

#### H8. RAND analysts answer that sabotage threats would be unclear, and could make war more likely
- **Track:** status: disputed | by: RAND (Rehman, Mueller, Mazarr) | from: expert | published: 2025-03-13 | checked: 2026-12-28 | shelf: 365d | about: geopolitics, defense, security | see: H7
- **What it says:** Nuclear deterrence was about using weapons, which is easy to see. This idea is about building something, and nobody could agree when the line is crossed. Rivals would hide their work, misread each other and feel pushed to strike early. The authors prefer talks on clear danger points and promises not to use AI in certain ways, such as interfering with nuclear command.
- **Source:** Seeking Stability in the Competition for AI Advantage, https://www.rand.org/pubs/commentary/2025/03/seeking-stability-in-the-competition-for-ai-advantage.html. Read in full.
- **Kind:** opinion. Defense scholars at a research group largely funded by the US government.
- **Current?** No reply that settles it was found.
- **Find on page:** "unlikely that states will have a clear sense"

## Not covered
- **The final fate of the chip bill.** It was not law on 28 December, and its text could not be opened. Everything in B4 and B5 comes from other people's readings.
- **What China does next.** Countermeasures were threatened, not announced. China's draft AI export list was not final.
- **A neutral estimate of what controls achieve.** The most detailed numbers come from groups that favor controls, and two of the main studies share an author. No full weighing of costs and benefits was found.
- **Chinese-language sources.** China's position is read through official translations and Western analysts.
- **National programs in depth.** India, Saudi Arabia, South Korea, Japan and the EU's own building plans get only the totals in G1.
- **Military use of AI.** See a file on government and defense that is not written yet. A reported agreement that humans must take part in military AI decisions could not be opened.
- **How large the model gap is, and how it is measured.** See `Chinese AI labs.md`, section C.
