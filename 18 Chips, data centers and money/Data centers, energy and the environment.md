# Data centers, energy and the environment
What AI's buildings use and what that does to other people: electricity, energy per question, where sites go, how they are powered, electricity prices, water, air and climate, and the politics. Chips and compute deals are in `AI chips and the supply chain.md`, spending and the bubble question in `AI business, funding and the bubble question.md`, Anthropic's finances in `Anthropic the company.md`, and laws on AI itself in `US AI law, courts and liability.md`.

Units: a watt-hour (Wh) is a small amount of energy, about what a television uses in 45 seconds. A terawatt-hour (TWh) is a trillion of them. A gigawatt (GW) is a rate of use, roughly one large nuclear reactor running flat out.

## In short
As of 2026-12-28.

- **One chat question uses little energy.** OpenAI's own metering puts the median ChatGPT or Codex query at 0.33 Wh. Its mean is 2.9 Wh, because heavy users dominate, so use the mean for totals and the median for a typical person. Engineers have cut the cost fast: Google reports a 33-fold fall in energy per median text prompt in one year. Both are companies measuring themselves (B1, B2).
- **Agents are a different scale.** One heavy Claude Code user estimates about 150 Wh per typed prompt and 600 Wh for a median session; another's median session came to about 41 Wh. Tokens were counted but energy was inferred, because Anthropic publishes none. If you want to use less, shorten long agent runs and use smaller models for simple work; skipping chat questions changes little (B4, B5).
- **The world total is small, but local shares are not.** Data centers used about 1.5% of world electricity in 2025, heading for about 3% in 2030 in the IEA's central case. They already took 23% of Ireland's metered electricity in 2025. For the US, Berkeley Lab projects 11.8% in 2030, up from 4.7% in 2024, with a stress-test range of 9.5% to 15.3% (C1, C2, C5).
- **Whether they raise household bills depends on the place and the rules.** Fast-growing US states mostly saw real average prices fall from 2019 to 2025, but a utility-level study finds data center arrivals raised rates, and models find higher wholesale costs, most of all where supply is short. In PJM, the mid-Atlantic grid, the December 2026 auction hit its price cap and still bought 16.3 GW less than PJM's reliability target (E1, E2, E3, E4, E5).
- **"Pay their own way" is now US law, but it leaves a gap.** A December 2026 act makes large computing sites pay the costs of serving them. It does not set the wholesale prices that extra demand pushes up, and its rules are not written yet (E6).
- **Water is a local problem more than a national one.** By OpenAI's estimate, most of the water behind a query is used at power plants, not on site. Planned Texas sites that reported a figure would withdraw about 0.1% of the water the state used in 2024, but nine of them account for about two-thirds of that. Ask about peak-day use, source and cooling type; ignore any figure that doesn't state its boundaries (A3, F1, F2, F3).
- **Emissions are rising despite clean-power pledges.** Amazon, Google, Microsoft and Meta all reported double-digit percentage increases for 2025. Check whether a figure is "market-based" (after clean-power contracts) or "location-based" (the actual grid): for the electricity Google buys, the two differ about fivefold (F4, F5).
- **On-site gas is the newest worry.** Over 115 GW is announced for US data centers, but only 4.9 GW was running by autumn 2026. A satellite study put nitrogen oxide pollution from one xAI plant, then running unpermitted temporary turbines, at about 19 times what the permit for its permanent setup implies (D2, F6).
- **The backlash is now political power, but how much it has delayed is disputed.** Voters favored tighter limits in 46 of 47 local measures in 2026, and New York signed a statewide pause on 23 December. One tracker counts about $198 billion of projects blocked or delayed in half a year. An analyst firm that sells data to the industry, writing before the elections, found only about 2.3 GW truly delayed by local pauses and New York's earlier order. Texas has lifted its permit pause (G2, G3, G4, G5, G6).

## Where sources disagree

- **Do data centers raise electricity prices?** Berkeley Lab (state averages) and the utility-funded EPRI find neutral or slightly lower retail prices up to 2024 or 2025 (E1). The MIT working paper (E2) finds a rise, using utilities instead of states and comparing before and after a data center arrives. The Dallas Fed (E3) and PJM's monitor (E4) find higher wholesale costs, which are only part of a bill and reach households late. Two things explain much of the gap: spreading fixed grid costs lowers prices where there is spare capacity, and scarcity raises them where there isn't. Bills after the 2025 to 2029 PJM auctions, studied utility by utility, would help settle it.
- **How big will demand be?** Berkeley Lab's US figure for 2030 (649 TWh) is far above the roughly 430 TWh in the IEA's 2025 report. Much turns on chip shipments and how busy inference servers are, which nobody outside the companies can check (A2, C1, C2). Metered data would settle it; US federal reporting starts in 2027 (E6).
- **Is AI's water use a real problem?** Andy Masley and SemiAnalysis compare yearly totals with farming and find it small. Shaolei Ren and colleagues look at the hottest day in one town's pipes and find a serious cost. Both can be right, since they measure different things (F2, F3). Public peak-day figures by site would settle the local cases.
- **Is local opposition stopping the buildout?** Data Center Watch counts about $198 billion of projects blocked or delayed in the first half of 2026. SemiAnalysis, which sells data to the industry, says only about 2.3 GW truly slips, because most pauses miss projects already approved (G5, G6). The two also count different things: one counts projects hit by any opposition, the other only delays caused by formal pauses. Counting what opens in 2027 and 2028 would settle it.
- **Do host towns gain?** One study finds 100 to 200 jobs in a typical county and no wage gain, another finds wages and jobs up about 4 to 5% in cities and almost nothing in rural counties (G7).
- **How much energy does an agent use?** The two public estimates differ about 15-fold per session, mostly because the users worked differently (B5). Only per-token figures from Anthropic or OpenAI would settle it.

## Findings

### A. How a data center uses power and water

#### A1. A data center's power is the computers plus an overhead for cooling and losses, and at the best sites the overhead is about 10%
- **Track:** status: current | by: OpenAI (Steven Chun and others) | from: expert | published: 2026-12-09 | checked: 2026-12-28 | shelf: never | about: data-centers, energy
- **What it says:** Most electricity goes to the computing equipment (chips, memory, networking, storage), typically over 70% of the total. The rest mainly moves heat away, plus electrical losses. The usual yardstick is power usage effectiveness (PUE): total energy divided by computing energy, so 1.1 means 10% extra. Berkeley Lab models a 2024 US average of 1.45 across all data centers and 1.145 for those serving AI equipment. Google reports 1.09 for its own fleet in 2025.
- **Source:** Inference Water and Energy Use, https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf, section 1.1.1; United States Data Center Energy Usage Report: 2025 Update, https://www.energy.gov/documents/united-states-data-center-energy-usage-report-2025-update, section 3.5; Google 2026 Environmental Report, https://sustainability.google/files/google-2026-environmental-report.pdf. Relevant sections read.
- **Kind:** documented. A definition; the averages are a national lab's model and Google's report on itself.
- **Current?** The definition is stable. The averages move a few hundredths a year.
- **Find on page:** "ratio of total energy use in a data center"; "average national PUE of 1.145"; "fleet-wide average PUE of 1.09"

#### A2. Nobody outside the companies knows how busy AI servers are, and that is a main reason forecasts differ
- **Track:** status: current | by: Lawrence Berkeley National Laboratory (Sarah J. Smith and others) | from: expert | published: 2026-06-18 | checked: 2026-12-28 | shelf: 365d | about: data-centers, energy, inference
- **What it says:** A server's yearly electricity depends on its rated power, how often it is busy, and what it draws while idle. The lab assumes training servers are busy 80% of the time. Servers answering users (inference) are assumed to reach only about 20% by 2030, because they must be sized for rush hours; the 2024 edition assumed 40%. Raising the idle power and use assumed for inference servers lifts the 2030 forecast by over 20%, more than any other single change tested.
- **Source:** United States Data Center Energy Usage Report: 2025 Update, https://www.energy.gov/documents/united-states-data-center-energy-usage-report-2025-update, sections 2 and 3.4. Relevant sections read.
- **Kind:** measured. A model; the utilization figures rest on expert feedback, and the authors say verifiable data is lacking.
- **Current?** Yes. OpenAI's December 2026 paper (B1) gave no utilization figure.
- **Find on page:** "utilization of AI inference servers is"; "lack of verifiable data to confirm typical inference"

#### A3. Most of a query's water is used at power plants, and saving water on site usually costs electricity
- **Track:** status: current | by: OpenAI (Steven Chun and others) | from: expert | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: environment, data-centers, openai
- **What it says:** Some sites cool by evaporating water, which saves power. Closed-loop sites recirculate it and use almost none day to day, but often need more electricity, which can move the water use to a power plant. For the median ChatGPT or Codex query OpenAI estimates 0.002 mL on site and 0.91 mL at US power plants. The means are 0.97 mL and 11 mL. The power-plant figures cover US sites only. Counting no water for hydropower dams cuts them to 0.55 mL and 5.7 mL.
- **Source:** Inference Water and Energy Use, https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf, sections 1.1.2, 3.4 and 4. Read.
- **Kind:** measured. A company on its own traffic, data not released. Three-quarters of the on-site water data are regional averages, not site readings.
- **Current?** Yes. The Texas audit found the same trade-off between water and power (F3).
- **Find on page:** "0.91 mL of indirect water"; "closed-loop system decreases direct water use"

### B. Energy per question

#### B1. OpenAI puts the median ChatGPT or Codex query at 0.33 Wh and the mean nearly nine times higher
- **Track:** status: current | by: OpenAI (Steven Chun and others) | from: expert | published: 2026-12-09 | checked: 2026-12-28 | shelf: 120d | about: energy, inference, openai, environment
- **What it says:** From a 0.1% sample of July 2026 queries (text, image and audio) and site records covering over 27% of its serving capacity: median 0.33 Wh, 90th percentile 2.7 Wh, mean 2.9 Wh. A few heavy users pull the mean up. The count includes processors, cooling and idle machines. It leaves out API traffic (under 10% of tokens), training, and building the hardware. Mean energy per query fell 27% from March to July 2026, even as tokens per query rose.
- **Source:** Inference Water and Energy Use, https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf, sections 3 and 4. Read in full.
- **Kind:** measured. A company measuring itself, not peer reviewed. An outside reviewer checked the method but not the data.
- **Current?** The newest measurement from a real service.
- **Find on page:** "median total energy use is 0.33 Wh"; "The mean query uses 2.9 Wh"

#### B2. Google's median Gemini text prompt used 0.24 Wh in 2025, and a narrower count would have shown 0.10
- **Track:** status: current | by: Google (Cooper Elsworth, Jeff Dean and others) | from: expert | published: 2025-08-21 | checked: 2026-12-28 | shelf: 365d | about: energy, inference, google
- **What it says:** In May 2025 the median text prompt in the Gemini app used 0.24 Wh and 0.26 mL of on-site water. A narrower count, like those in some earlier estimates, gives 0.10 Wh: it covers less equipment and looks only at busier machines. Google also reports a 33-fold fall in energy per median prompt over 12 months, which it credits to software. The lesson: per-query figures compare only when they count the same things.
- **Source:** Measuring the environmental impact of delivering AI at Google Scale, https://arxiv.org/pdf/2508.15734. Method and results read in part.
- **Kind:** measured. A company measuring itself; preprint. Median and text only, so it says nothing about heavy use or video.
- **Current?** Likely lower now. OpenAI's figure (B1) includes images, audio and a wider boundary, so it does not show that one service is more efficient.
- **Find on page:** "text prompt consumes 0.24 Wh of energy"; "33x reduction in energy consumption"

#### B3. The old claim of 3 Wh per ChatGPT question was about ten times too high for typical chats
- **Track:** status: history | by: Epoch AI (Josh You) | from: expert | published: 2025-02-07 | checked: 2026-12-28 | shelf: never | about: energy, inference
- **What it says:** The 3 Wh figure came from a 2023 estimate based on older chips and long answers. Epoch recalculated about 0.3 Wh for a typical GPT-4o question. The same method put a 10,000-token input near 2.5 Wh and a 100,000-token input near 40 Wh, so length matters far more than the act of asking.
- **Source:** How much energy does ChatGPT use?, https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use. Main text read.
- **Kind:** measured. A calculation from public facts, not metering.
- **Current?** Later company figures landed close to it (B1, B2). By chance the mean across OpenAI's 2026 traffic is also near 3 Wh, for a different reason: heavy use, not typical questions.
- **Find on page:** "likely consume roughly 0.3 watt-hours"; "require almost 40 watt-hours of energy"

#### B4. Reasoning tasks used about 25 times the energy of chat in a lab test, and video far more
- **Track:** status: current | by: University of Michigan ML.ENERGY (Jae-Won Chung and others) | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: energy, inference, reasoning, video, images
- **What it says:** Across 46 open models on two Nvidia chip types, a problem-solving answer averaged 4,625 joules against 184 for ordinary chat (about 1.3 Wh against 0.05 Wh). It wrote about ten times as many tokens, and long answers fill memory so fewer can be served at once. Making one video took 26 thousand to 1.16 million joules, one to two orders of magnitude more than an image.
- **Source:** Diagnosing Inference Energy Consumption with the ML.ENERGY Leaderboard v3.0, https://ml.energy/blog/measurement/energy/diagnosing-inference-energy-consumption-with-the-mlenergy-leaderboard-v30/; paper, https://arxiv.org/abs/2601.22076. Blog sections and abstract read.
- **Kind:** measured. University benchmark. Chip energy only, open models only, so don't compare the absolute numbers with B1 or B2.
- **Current?** The ratios should last longer than the joules.
- **Find on page:** "mean 4,625 J vs. 184 J"; "Generating a single video consumes 26 kJ"

#### B5. A coding agent session can use over a hundred times a chat question's energy, by two users' estimates
- **Track:** status: current | by: Zeke Hausfather (The Climate Brink); Simon P. Couch | from: expert | published: 2026-08-05 | checked: 2026-12-28 | shelf: 120d | about: energy, claude-code, agents, coding-agents, environment
- **What it says:** Climate scientist Zeke Hausfather logged eight weeks of heavy Claude Code use: 1,138 prompts set off over 14,000 model calls and 3.2 billion tokens, 96% of them the agent re-reading its own context. He estimates 150 Wh per prompt (60 to 290) and about 600 Wh for a median session. Simon Couch's median session was much smaller: 24 calls and about 41 Wh. Hausfather's year would emit about 370 kg of CO2, roughly 2% of an average American's footprint.
- **Source:** The real energy use of agentic AI, https://www.theclimatebrink.com/p/the-real-energy-use-of-agentic-ai; Electricity use of AI coding agents, https://www.simonpcouch.com/blog/2026-01-20-cc-impact/. Both read.
- **Kind:** measured. Tokens were counted; energy per token was borrowed from outside estimates. Two enthusiasts, not typical users. Couch calls his "napkin math".
- **Current?** No company figure for agent sessions replaces it. OpenAI's 2.9 Wh mean mixes Codex with a mass of short chats, so it does not contradict these.
- **Find on page:** "around 150 Wh per prompt"; "median Claude Code session consumes 41 Wh"

#### B6. Chat alone can't explain the planned buildout, and no company has said what the rest is for
- **Track:** status: current | by: International Energy Agency | from: expert | published: 2026-04-16 | checked: 2026-12-28 | shelf: 365d | about: energy, inference, agents, reasoning, video
- **What it says:** Energy per AI task has recently fallen at least tenfold a year, but video, reasoning and agent tasks can use hundreds or thousands of times more than a simple text question. Ten billion questions a day at 1 Wh each would take about 3.6 TWh a year, under 1% of data center use. So most planned capacity must be for something else: training, video, agents or business use. The companies have not given a breakdown.
- **Source:** Key Questions on Energy and AI, https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf, Box 2.1; executive summary, https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary. Both read.
- **Kind:** measured. An intergovernmental agency's arithmetic on company figures.
- **Current?** OpenAI has since measured a mean of 2.9 Wh. Using that (this file's arithmetic) gives about 10.6 TWh, about 2%, so the point holds.
- **Find on page:** "dropping by at least an order of magnitude annually"; "imply annual electricity consumption of roughly 3.6 TWh"

#### B7. Training one OpenAI flagship, spread over its queries so far, came to 2.43 Wh each
- **Track:** status: current | by: OpenAI (Steven Chun and others) | from: expert | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: energy, pretraining, openai
- **What it says:** OpenAI divided the metered energy of one recent pretraining run by every ChatGPT, Codex and API query that model had served by 7 October 2026. The result had been falling 34% a month and keeps falling while the model is in use. It covers only the main training run, not later tuning or experiments. The total energy and the model's name are not given.
- **Source:** Inference Water and Energy Use, https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf, section 4.2. Read.
- **Kind:** measured. Company's own unreleased data on one model.
- **Current?** Yes. OpenAI advises against adding it to the per-query figure, since the sum is unfinished. It does show training is not negligible early in a model's life.
- **Find on page:** "amortized per-query energy use is 2.43 Wh"

### C. How much in total, and where

#### C1. Data centers used about 1.5% of the world's electricity in 2025, and the IEA expects about 3% in 2030
- **Track:** status: current | by: International Energy Agency | from: expert | published: 2026-04-16 | checked: 2026-12-28 | shelf: 365d | about: data-centers, energy, forecasts
- **What it says:** The IEA counts 485 TWh in 2025, up 17% in a year, with AI-focused sites up 50%. Its central case is 950 TWh in 2030. AI-focused sites were about a third of the 2025 total, or roughly 0.5% of world electricity, by Our World in Data's reading of the IEA numbers. Shortages of chips, grid equipment and connections make much faster growth before 2030 less likely.
- **Source:** Key Questions on Energy and AI, executive summary, https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary, read in full; How much energy do data centers and artificial intelligence use?, https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use, main text read. 2020 study, from the university summary: https://www.mccormick.northwestern.edu/news/articles/2020/02/data-centers-use-less-energy-than-you-think.html.
- **Kind:** measured. Estimates, not meter readings. S&P's 2025 figure is about 60% higher, largely because it includes cryptocurrency mining.
- **Current?** The latest IEA outlook, close to its 2025 one. Past alarms were wrong: a 2020 study in Science found use had stayed roughly flat through the 2010s as efficiency kept pace. That is no longer happening.
- **Find on page:** "roughly doubling from 485 TWh in 2025"; "around 0.5% of the world"; "kept energy use roughly flat"

#### C2. Berkeley Lab projects data centers will take 11.8% of US electricity in 2030, up from 4.7% in 2024
- **Track:** status: current | by: Lawrence Berkeley National Laboratory (Sarah J. Smith, Arman Shehabi and others) | from: expert | published: 2026-06-18 | checked: 2026-12-28 | shelf: 365d | about: data-centers, energy, us-policy, forecasts
- **What it says:** The reference case goes from 192 TWh in 2024 to 649 TWh in 2030, a third of all US demand growth. The range of 521 to 843 TWh (9.5% to 15.3%) stacks every low or every high assumption together. The authors call it a stress test, so it is not a likelihood range. The model works from expected equipment shipments and does not check whether the grid could supply the power.
- **Source:** United States Data Center Energy Usage Report: 2025 Update, https://www.energy.gov/documents/united-states-data-center-energy-usage-report-2025-update. Summary, results and conclusion read.
- **Kind:** measured. National lab model, paid for by the Energy Department.
- **Current?** Replaces the lab's 2024 report (6.7% to 12% by 2028). It is well above the roughly 430 TWh in the IEA's 2025 report; the lab says the gap shows how much depends on assumed chip shipments.
- **Find on page:** "accounting for 4.7% of total U.S. electricity"; "Compounded Uncertainty Range of 521"

#### C3. Epoch AI's satellite tracker finds 16.5 GW of computing capacity at 101 large AI sites
- **Track:** status: current | by: Epoch AI | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: data-centers, compute, energy
- **What it says:** As of 22 December 2026 those sites total about 21.4 GW with cooling, and typically draw 60 to 80% of that. The largest by power are SpaceXAI's Colossus 2 in Memphis (1,246 MW), Amazon's New Carlisle, Indiana, site used by Anthropic (1,037 MW), Meta's Prometheus in Ohio (833 MW) and OpenAI's Stargate in Abilene, Texas (824 MW). Epoch estimates it covers 44% of the world's AI computing.
- **Source:** Data on AI data centers, https://epoch.ai/data/ai-data-centers. Read.
- **Kind:** measured. Independent estimates from imagery and permits. Epoch expects them to be right within a factor of 1.4 about 80% of the time, and coverage could be 29 to 79%.
- **Current?** A live page. For why announced gigawatts are not running hardware, see `AI chips and the supply chain.md`.
- **Find on page:** "combined 16.5 GW of IT power capacity"

#### C4. Data centers cluster, so a few regions carry most of the load
- **Track:** status: current | by: International Energy Agency | from: expert | published: 2026-04-16 | checked: 2026-12-28 | shelf: 365d | about: data-centers, energy
- **What it says:** The US holds about half of world capacity. Where clusters form, data centers can be 20 to 30% of local demand, against 1.5% worldwide. Over half of planned capacity is going into existing clusters. In Virginia nearly all of it is, while Texas is growing new ones. AI sites are less remote than often thought: 19 of 21 giant US sites are within 65 km of a city of 100,000 or more.
- **Source:** Key Questions on Energy and AI, https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf, section 3. Read.
- **Kind:** measured. Agency analysis of commercial project lists; announced projects often don't get built.
- **Current?** Yes. This is why world averages settle few local arguments.
- **Find on page:** "as much as 20-30% of electricity demand"; "19 of these 21 hyperscale AI data centres"

#### C5. Ireland's data centers used 23% of its metered electricity in 2025, and new ones must now bring their own supply
- **Track:** status: current | by: Central Statistics Office, Ireland; Commission for Regulation of Utilities | from: outside | published: 2026-07-07 | checked: 2026-12-28 | shelf: 365d | about: data-centers, energy, regulation, eu
- **What it says:** The share was 5% in 2015. Homes used 28% in 2025. After years of near-frozen connections around Dublin, the regulator set a new policy in December 2025. New sites must provide generation or storage matching their full demand, and meet at least 80% of yearly use from additional Irish renewables, with six years to get there.
- **Source:** Data Centres Metered Electricity Consumption 2025, https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/; CRU decision, https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/. Both read; the full decision was not.
- **Kind:** measured. Official meter data, all data centers and not only AI.
- **Current?** Latest yearly figures. The grid operator forecasts 31% of demand by 2034.
- **Find on page:** "rose to 23% in 2025 from 5% in 2015"; "at least 80% of their annual demand"

#### C6. China's data centers are a smaller share of its power, and estimates of their growth differ about twofold
- **Track:** status: current | by: China Policy (Beijing advisory firm); Carbon Brief (Yuan Ye) | from: outside | published: 2026-07-30 | checked: 2026-12-28 | shelf: 365d | about: china, data-centers, energy
- **What it says:** China Policy gives 170 TWh in 2025, 1.6% of national demand, growing near 40% a year. An energy official expects about 800 TWh by 2030, against roughly 400 to 600 TWh in estimates a year or so older. China steers new sites to the windy, sunny west and requires new sites at its national hubs to get 80% of power from renewables. Coal still supplies most electricity in the east, where most sites are.
- **Source:** pricing China's AI+ energy plan, https://chinapolicy.substack.com/p/pricing-chinas-ai-energy-plan; Explainer: How China is managing the rising energy demand from data centres, https://www.carbonbrief.org/explainer-how-china-is-managing-the-rising-energy-demand-from-data-centres/ (April 2025). Both read.
- **Kind:** reported. Second-hand accounts of Chinese officials and state sources; definitions vary.
- **Current?** Best found in English. The IEA's count for 2024 was lower, about 100 TWh.
- **Find on page:** "reached 170 TWh in 2025"; "400TWh to 600TWh of electricity"

#### C7. Anthropic forecast in 2025 that US AI would need at least 50 GW by 2028, and asked Washington to clear the way
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-07-21 | checked: 2026-12-28 | shelf: 365d | about: energy, data-centers, compute, forecasts, us-policy, anthropic-company
- **What it says:** Anthropic projected that training one leading model would take a 2 GW site in 2027 and a 5 GW site in 2028. With several developers, that is 20 to 25 GW for training and at least as much for serving users. For comparison, the largest single site Epoch tracked in December 2026 had about 1.2 GW of computing capacity (C3). The report says connecting new generation takes 4 to 6 years and that China added over 400 GW of all kinds in 2024, about ten times the US. It asks for sites on federal land, which would skip state and local zoning, and for quicker permits.
- **Source:** Build AI in America, https://www.anthropic.com/news/build-ai-in-america; report, https://assets.claude.com/0dc382a2086f6a054eeb17e8a531bd9625b8e6e5.pdf. Page read in full, report in most parts.
- **Kind:** opinion. A forecast from a company that wants the capacity built, in a paper asking for policy help.
- **Current?** Anthropic's February 2026 post softened the date to "the next several years". 2027 and 2028 will test it.
- **Find on page:** "anticipate using 2GW and 5GW data"; "at least 50GW of power capacity"; "need for state and local zoning"

### D. Where the power comes from

#### D1. Renewables and gas should supply most data center power in 2030, with emissions doubling by 2035
- **Track:** status: current | by: International Energy Agency | from: expert | published: 2026-04-16 | checked: 2026-12-28 | shelf: 365d | about: energy, environment, data-centers, forecasts
- **What it says:** The IEA projects over 1,000 TWh of generation for data centers in 2030. Renewables supply about 360 TWh, gas about 340 (more than double today), coal about 20% of the total (mostly in China) and nuclear nearly 120 TWh. Emissions reach around 350 million tonnes in 2035, about 2% of the world electricity sector's.
- **Source:** Key Questions on Energy and AI, https://www.iea.org/files/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf, section 5; executive summary, https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary. Read.
- **Kind:** measured. An agency projection.
- **Current?** Yes, but if all the US on-site gas now announced were built, those plants alone would emit about as much (D2).
- **Find on page:** "more than double to around 340 TWh by 2030"; "reaching around 350 million tonnes in 2035"

#### D2. US developers have announced over 115 GW of their own gas plants, but under 5 GW was running by autumn 2026
- **Track:** status: current | by: MIT Technology Review (Casey Crownhart), with Cleanview and BloombergNEF data | from: outside | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: energy, data-centers, environment
- **What it says:** Grid connections can take years, so developers build "behind-the-meter" plants on site. Cleanview counted 4.9 GW operating and 15.8 GW under construction. If everything planned in the US were built, BloombergNEF estimates 345 million tonnes of CO2-equivalent a year by 2035, 152 million more than using the grid. The IEA expects far less to happen: 15 to 27 GW worldwide by 2030. On-site plants cost more and must be overbuilt by 30 to 70% to be reliable.
- **Source:** Data centers are getting their own natural-gas power plants, https://www.technologyreview.com/2026/11/24/1149622/data-centers-natural-gas/; IEA executive summary, https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary. Both read in full.
- **Kind:** reported. Press account of private data firms.
- **Current?** Counts vary: Columbia researchers put operating capacity near 2 GW in mid-2026 (E6).
- **Find on page:** "4.9 gigawatts of behind-the-meter gas projects"; "15‑27 GW of onsite natural gas"

#### D3. Three closed US nuclear plants are being revived, two with contracts from Microsoft and Google, and none was found to be running yet
- **Track:** status: current | by: Associated Press, via Michigan Public | from: outside | published: 2026-10-16 | checked: 2026-12-28 | shelf: 120d | about: energy, data-centers, microsoft, google
- **What it says:** Microsoft has a 20-year contract behind the restart of a reactor at Three Mile Island, now called Crane, hoped for in 2027. Google is backing Duane Arnold in Iowa, aimed at early 2029. Palisades in Michigan began loading fuel in August 2026, then stopped after a fuel assembly tilted; its contracts call for service by March 2027.
- **Source:** US reviving shuttered nuclear plants, https://www.michiganpublic.org/transportation-infrastructure/2026-10-16/united-states-nuclear-plants-palisades-michigan. Read.
- **Kind:** reported. Dates are the owners' targets.
- **Current?** No later status was found. Nuclear is a slow, small part of the supply before 2030 (D1).
- **Find on page:** "restart Duane Arnold by early 2029"

#### D4. US grids could take 76 to 126 GW of new demand if it switched off briefly at peaks
- **Track:** status: current | by: Duke University Nicholas Institute (Tyler Norris and others) | from: expert | published: 2025-03-27 | checked: 2026-12-28 | shelf: 365d | about: energy, data-centers
- **What it says:** Grids are built for rare peaks and run at about 53% of peak on average. New demand that cuts back enough to lose 0.25% of its yearly use could total 76 GW without raising seasonal peaks; at 1%, 126 GW. This is the case for giving flexible data centers faster connections. The December 2026 US law points the same way, with cheaper transmission rates for interruptible service (E6).
- **Source:** Rethinking Load Growth, author's slides, https://www.iso-ne.com/static-assets/documents/100021/march_clg_meeting_speaker_norris_03_27_25.pdf. Slides read; the report page could not be opened.
- **Kind:** measured. University analysis of past demand. It ignores local line limits, so it is an upper guide and not a promise for any site.
- **Current?** Still a common reference. Most planned Texas sites instead expect to run near full power all year (F3).
- **Find on page:** "US power systems operate at 53% avg. load factor"

#### D5. One analyst estimates that about 60% of the power behind Anthropic's known US sites is gas
- **Track:** status: current | by: Pawel Czyzak | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 120d | about: energy, environment, data-centers, anthropic-company
- **What it says:** A third-party project mapped 19 US sites linked to Anthropic. About 26% of that capacity is on-site gas, and adding the gas in the grid power for the rest gives about 60%. The map covers 5.9 to 9.6 GW of computing capacity, of roughly 15 GW reportedly contracted, and leaves out capacity rented from Google and Microsoft. Anthropic does not say which data centers it uses, and he calls the result "somewhat speculative".
- **Source:** The power behind Anthropic's IPO, https://paczyzak.substack.com/p/the-power-behind-anthropics-ipo. Read in full.
- **Kind:** opinion. One analyst's estimate, including sites not yet built, so it is not a measure of what runs Claude today.
- **Current?** A snapshot. No energy or emissions figures from Anthropic itself were found.
- **Find on page:** "is on-site gas"; "all the above is somewhat speculative"

### E. Electricity prices and who pays

#### E1. US states where demand grew fastest mostly saw real electricity prices fall from 2019 to 2025
- **Track:** status: disputed | by: Lawrence Berkeley National Laboratory and The Brattle Group (Ryan Wiser and others) | from: expert | published: 2026-07 | checked: 2026-12-28 | shelf: 365d | about: energy, economy, data-centers | see: E2
- **What it says:** After inflation, the average US price was about 3% higher in 2025 than in 2019, and the household price 5.6% higher. Average prices across all customers fell in the fastest-growing states, because fixed grid costs were spread over more sales. Large data center load did not change that pattern. For households the link is much weaker. The authors warn the past need not repeat, and point to PJM (E4). EPRI, a research institute funded largely by utilities, found much the same for 2015 to 2024: each 10% rise in data center load lowered household rates by about 0.4%.
- **Source:** Retail Electricity Price Trends and Drivers, 2026 edition, July update, https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf. Relevant slides read. EPRI's result is from Berkeley Lab's summary, https://eta-publications.lbl.gov/sites/default/files/2026-11/lbnl_lllreview_122026.pdf; its own file did not load.
- **Kind:** measured. National lab comparison of states; it shows association, not cause. EPRI's funders gain from new demand.
- **Current?** Good through 2025. It can't see the later PJM auctions reaching bills.
- **Find on page:** "Past need not be prelude"; "highest growth generally saw average"; "approximately 0.4% for every 10% increase"

#### E2. A utility-level study finds that data centers arriving raised household rates 2.1% on average, and 5.2% at investor-owned utilities
- **Track:** status: disputed | by: MIT CEEPR working paper (Robyn Meeks, Jacquelyn Pless, Zhiyuan Qi, Zhenxuan Wang) | from: expert | published: 2026-06-19 | checked: 2026-12-28 | shelf: 365d | about: energy, economy, data-centers, regulation | see: E1
- **What it says:** The authors compared US utilities before and after data centers arrived, from 2010 to 2024. Average prices rose 2.7%. The rise was concentrated in investor-owned utilities, where households paid about $88 more a year, and was larger in states with deregulated generation. It was much smaller at public utilities and absent at cooperatives. So who owns and regulates the utility matters as much as the data center.
- **Source:** Who Pays for Growth? Evidence from Data Centers and the Grid, https://ceepr.mit.edu/wp-content/uploads/2026/06/MIT-CEEPR-WP-2026-13.pdf. Abstract and size-of-effect section read.
- **Kind:** measured. Designed to show cause; a working paper, not peer reviewed.
- **Current?** The authors say these are not forecasts, and most giant AI sites came later. Georgia Tech researchers found about 5% in a smaller set of counties (G7).
- **Find on page:** "prices by 2.7%, with effects of 2.1%"; "not forward-looking projections"

#### E3. A Dallas Fed model finds data centers had raised US wholesale prices 6.9% by 2025, and 15% in northern Virginia
- **Track:** status: current | by: Federal Reserve Bank of Dallas working paper (Owen Kay, Robert Reaser, Reid Taylor) | from: expert | published: 2026-10-09 | checked: 2026-12-28 | shelf: 365d | about: energy, economy, data-centers
- **What it says:** The authors simulated 23 US power markets hour by hour, with and without data centers. In their preferred scenario the national effect reaches 12.3% by 2028; if data centers run less hard it is 5.2%. They then asked whether spreading fixed costs would cancel it on household bills. Even assuming no new grid spending, it could have helped in many regions but likely fell far short in others.
- **Source:** Processing Power: The Effect of Data Centers on Wholesale Electricity Markets, https://www.dallasfed.org/~/media/documents/research/papers/2026/wp2606r1.pdf. Introduction and retail section read.
- **Kind:** measured. A simulation in a preliminary paper; how hard data centers run is assumed.
- **Current?** Revised October 2026, first issued in March. Wholesale power is only one part of a bill.
- **Find on page:** "wholesale prices by 6.9 percent nationally"; "fell far short"

#### E4. PJM's independent monitor blames data centers for $29.4 billion of capacity costs over four auctions
- **Track:** status: current | by: Monitoring Analytics (Joseph Bowring), PJM's independent market monitor | from: expert | published: 2026-11 | checked: 2026-12-28 | shelf: 120d | about: energy, data-centers, economy, us-policy
- **What it says:** PJM runs the grid from the mid-Atlantic to Illinois and pays power plants in advance to be available. The monitor re-ran past auctions without data centers and found they added $29.4 billion, or 46% of all charges for 2025/26 to 2028/29. That includes forecast sites that may never open; the monitor calls those forecasts unverified and overstated. It wants data centers to bring their own supply or be served through a separate auction.
- **Source:** State of the Market Report for PJM, January through September 2026, https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf, relevant passages read; 46% share from https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626, read in full.
- **Kind:** measured. The official watchdog's calculation, used to argue for its own proposal.
- **Current?** Leaves out the December 2026 auction (E5), which it expected to add $5 to 10 billion.
- **Find on page:** "irreversible increase of $29.4 billion"; "46% of the $63.6 billion"

#### E5. PJM's December 2026 auction hit its price cap and still fell 16.3 GW short of the reliability target
- **Track:** status: current | by: PJM Interconnection | from: outside | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: energy, data-centers, us-policy
- **What it says:** The auction buys supply for 2029/30. The shortfall against PJM's reliability target grew from 6.8 to 16.3 GW, and the reserve margin was 7.1% in the auction itself, or 8% counting utilities that supply themselves, against a 20.4% target. PJM cites more demand and less supply on offer, partly because plants signed deals outside the auction. PJM still expects to meet demand in normal conditions; the risk is on extreme days.
- **Source:** 2029/2030 Base Residual Auction Report, https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf, summary read; PJM Auction Falls 16.3 GW Short, https://www.datacenterknowledge.com/ai-data-centers/pjm-auction-falls-16-3-gw-short-of-needed-power-as-data-center-demand-grows, read.
- **Kind:** documented. The operator's own results.
- **Current?** Latest auction. Five states' consumer offices, backed by the monitor, say the forecast counts speculative projects; regulators had not ruled by 24 December.
- **Find on page:** "16,313.3 MW UCAP below the RTO"; "FERC had not issued a final decision"

#### E6. A December 2026 US law makes big computing sites pay the costs of serving them, but not the higher market prices they cause
- **Track:** status: current | by: Congressional Research Service; Columbia Center on Global Energy Policy (Douglas Arent, Vivek Shastry) | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: data-centers, energy, regulation, us-policy
- **What it says:** The Bipartisan American Affordability and Jobs Act, signed on 3 December, covers permitting broadly. Its data center parts require large sites to pay all associated utility costs and to give financial guarantees or contributions up front. They also tell the federal regulator to have them charged for both existing and new transmission, with rules due by early 2028. Data centers' use will be reported separately. The research service calls the effect on household rates unclear. Columbia researchers note such rules skip wholesale energy and capacity prices, a main driver of increases in PJM.
- **Source:** Data Center Provisions in the Act, https://www.everycrsreport.com/reports/IN12768.html; How the Midterm Results Could Affect Data Center Growth, https://www.energypolicy.columbia.edu/how-the-midterm-results-could-affect-data-center-growth-and-electricity-prices-qa/. Both read in full. Signing date: https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-trump-signs-bipartisan-american-affordability-and-jobs-act-into-law/.
- **Kind:** documented. Nonpartisan summary on a mirror site; the Columbia part is analysis of the bill before it passed.
- **Current?** It goes beyond the voluntary White House pledge of March 2026, which seven AI companies signed.
- **Find on page:** "computational load owners or operators pay for all"; "may therefore be insufficient on their own"

#### E7. Anthropic promised in February 2026 to cover price rises its data centers cause, but not yet for the capacity it leases in existing sites
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-02-11 | checked: 2026-12-28 | shelf: 120d | about: energy, data-centers, anthropic-company
- **What it says:** Anthropic says it will pay 100% of the grid upgrades needed to connect its sites and bring new generation online to match them. Until that runs, it will estimate and cover the effect on prices. This applies to sites developed with partners for its own work. For space leased in existing data centers it is only "exploring" options, and The Register notes it leases a great deal. The post gives no sum, method or reporting schedule. Its stock-listing papers, as quoted in the press, warn that data centers could push up local gas prices, and reportedly make no matching promise on gas.
- **Source:** Covering electricity price increases from our data centers, https://www.anthropic.com/news/covering-electricity-price-increases; The Register's report, https://www.theregister.com/on-prem/2026/02/12/anthropic-says-its-datacenters-wont-spike-your-leccy-bill/4350440; on the filing, https://dailycaller.com/2026/10/27/anthropic-ipo-data-centers-natural-gas-prices-paul-cicio-christopher-louney. All read in full; the filing itself could not be opened.
- **Kind:** documented. A company's promise. No outside check of delivery was found.
- **Current?** The October 2026 papers reportedly repeat the electricity promise.
- **Find on page:** "We will pay for 100% of the grid upgrades"; "doesn't apply to leased capacity"; "This competition could drive up the price"

### F. Water, air and climate

#### F1. Water estimates for the same US data centers can differ about 24-fold just from how the study is designed
- **Track:** status: current | by: University of California, Santa Barbara (Eric Masanet) | from: expert | published: 2026-10-03 | checked: 2026-12-28 | shelf: 365d | about: environment, data-centers
- **What it says:** A review of 31 studies shows that choices found in the literature, such as how to count hydropower dams, could move an estimate of US water use in 2030 about 24-fold. That is a worked example using the highest and lowest assumptions, not a gap between two published totals. A famous example is the "500 mL bottle for 10 to 50 answers": a 2023 estimate for GPT-3 that assumed its energy use and included power-plant water. OpenAI's 2026 estimates are far lower for a typical query: a median of 0.91 mL at power plants and almost nothing on site, with means of 11 mL and 0.97 mL (A3). Closed-loop cooling does not always mean zero water.
- **Source:** Estimating data center water use: Best practices and critical questions, https://arxiv.org/pdf/2610.04735, abstract and cooling section read; Making AI Less Thirsty, https://arxiv.org/pdf/2304.03271, estimates read.
- **Kind:** measured. A preprint review by a long-standing researcher in the field.
- **Current?** Yes. Before using any figure, ask: on site or with power plants, withdrawn or evaporated, average or peak day, which model and year?
- **Find on page:** "roughly 24-fold difference in"; "a 500ml bottle of water for roughly 10"

#### F2. The water strain is on peak days in host towns, even if national totals are small
- **Track:** status: current | by: UC Riverside and Caltech (Yuelin Han, Pengfei Li, Adam Wierman, Shaolei Ren); Andy Masley; SemiAnalysis | from: expert | published: 2026-03-03 | checked: 2026-12-28 | shelf: 365d | about: environment, data-centers, forecasts
- **What it says:** Ren's group estimates US data centers would need 697 to 1,451 million gallons a day of new public water capacity through 2030 if water intensity stays at its 2024 level, or 227 to 604 if it falls 10% a year. New York City's supply averages about 1,000. That is pipe and treatment capacity for the hottest days, not water used all year. On yearly totals, Masley estimates AI took about 0.04% of the freshwater the US consumed in 2023, power plants included, by assuming AI was a fifth of data center use. SemiAnalysis puts the giant Colossus 2 at about 2.5 burger restaurants, counting the beef.
- **Source:** Small Bottle, Big Pipe, https://arxiv.org/abs/2603.02705, abstract only; The AI water issue is fake, https://andymasley.com/writing/the-ai-water-issue-is-fake/, national section; From Tokens to Burgers, https://newsletter.semianalysis.com/p/from-tokens-to-burgers-a-water-footprint, free part.
- **Kind:** measured. A preprint projection, against an independent writer and an industry analyst firm.
- **Current?** Masley's share rests on 2023 and he gives it large error bars, and use has grown since. He agrees single sites need careful planning.
- **Find on page:** "697-1,451 million gallons per day"; "0.04% of America"; "346 million gals/year"

#### F3. A 2026 Texas audit found planned water use small statewide but concentrated in a few sites
- **Track:** status: current | by: Electric Reliability Council of Texas (ERCOT) | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 365d | about: data-centers, environment, energy, us-policy
- **What it says:** Of 429 proposed sites, 325 reported planned withdrawals: 4.4 billion gallons a year, about 0.1% of Texas's 2024 use. Nine sites account for about two-thirds, and six of those are in the Dallas-Fort Worth region, where supplies are already projected to fall short in a repeat of the worst drought on record. They would add about 3% to that gap. Most plan closed-loop cooling, which often uses more electricity on hot days. Developers expect 184 GW of peak demand by 2032, twice the grid's record, but two-thirds have no customer signed. They expect about 74,000 permanent jobs, one for every eight construction jobs.
- **Source:** Data Center State and Community Impact Report 2026, https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, executive summary read.
- **Kind:** documented. Developers' own answers, not verified by ERCOT. A quarter gave no water figure, so totals are a lower bound. It leaves out sites already running.
- **Current?** The most detailed state survey found. ERCOT says not every project will be built.
- **Find on page:** "amounts to about 0.1% of Texas"; "two-thirds have no end-use customer"

#### F4. Amazon, Google, Microsoft and Meta all reported double-digit emissions growth for 2025, and Meta is rethinking its 2030 goal
- **Track:** status: current | by: Trellis (Heather Clancy) | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 365d | about: environment, energy, data-centers, meta, google, microsoft, amazon
- **What it says:** Reported increases were Meta 45%, Microsoft 25%, Google 18% and Amazon 16% (which includes its shops and deliveries). Company sustainability leaders name AI data centers as the main cause. Much of Meta's rise came from buying equipment and building, not from electricity alone. Meta says it is re-evaluating its 2030 net-zero date. The other three say they are keeping their pledges.
- **Source:** Meta contemplates net-zero timeline reset as emissions spike, https://trellis.net/article/meta-2026-sustainability-report/. Read in full; the company reports, except Google's (F5), were not.
- **Kind:** reported. Each company's own accounting, with different scopes, so don't rank them on these numbers.
- **Current?** Latest yearly reports.
- **Find on page:** "Meta acknowledges that it’s time to consider"

#### F5. Google's emissions from electricity look five times larger when counted by the actual grid
- **Track:** status: current | by: Google | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: energy, environment, google, data-centers
- **What it says:** In 2025 Google's data centers used 42.4 TWh, up from 30.6. Its emissions from bought energy were 15.1 million tonnes by the real mix of the grids it uses, up from 11.1. After subtracting clean-power contracts ("market-based") they were 2.8 million, slightly down. Both are standard methods. A company can truthfully report falling emissions from power while drawing much more from fossil-heavy grids. Water consumption rose 34%.
- **Source:** Google 2026 Environmental Report, https://sustainability.google/files/google-2026-environmental-report.pdf, data tables read in part.
- **Kind:** documented. A company on itself; covers all of Google, not only AI.
- **Current?** Latest report (calendar 2025).
- **Find on page:** "11,067,100 15,148,700"; "30,637,100 42,415,800"

#### F6. A satellite study puts nitrogen oxide pollution from xAI's gas plant at about 19 times what its permit for permanent turbines implies
- **Track:** status: current | by: Kevin Gauld, Daniel Varon and others (PNAS) | from: expert | published: 2026-08-23 | checked: 2026-12-28 | shelf: 120d | about: environment, data-centers, xai, law
- **What it says:** The Southaven, Mississippi, plant feeds the Colossus 2 data center. A NASA satellite instrument put its nitrogen oxide emissions at 870 kg an hour after February 2026 (give or take 165). The March 2026 permit for 41 permanent, well-controlled turbines implies about 47. But Mississippi has let the site run up to 69 "temporary" turbines without permits since August 2025, so this compares the site as it ran with the permitted design. It does not by itself show a breach of that permit. A separate preprint estimates about four early deaths a year, mostly outside Mississippi.
- **Source:** Quantifying AI data center nitrogen oxide emissions from space, https://arxiv.org/abs/2608.22153, and health preprint, https://arxiv.org/abs/2611.06115, abstracts only; court ruling, https://mississippifreepress.org/mississippi-court-rejects-spacexs-bid-to-throw-out-suit-alleging-clean-air-act-violations-in-southaven/, and permit decision, https://www.mississippifreepress.org/mississippi-regulators-uphold-permit-authorizing-permanent-turbines-at-spacex-southaven-plant/, read.
- **Kind:** measured. Emissions peer reviewed; deaths modelled.
- **Current?** On 30 October 2026 a federal judge refused to dismiss the NAACP's lawsuit and rejected the claim that the turbines are exempt. The state upheld the 41-turbine permit on 10 November. No ruling on switching turbines off was found.
- **Find on page:** "times higher than expected from the facility"; "estimated four premature deaths yearly"; "was not (and is not) exempted"

#### F7. A model puts the health cost of US data centers' air pollution at $12 to 21 billion a year by 2028
- **Track:** status: current | by: UC Riverside, RIT and Caltech (Yuelin Han, Shaolei Ren, Adam Wierman and others) | from: expert | published: 2026-06-08 | checked: 2026-12-28 | shelf: 365d | about: environment, data-centers, energy
- **What it says:** It models fine particles and other pollution from power plants and diesel backup generators. The high-growth case gives about 1,300 early deaths and 600,000 asthma symptom cases in 2028. The burden is uneven: households in the worst-hit county bear about seven times the national average.
- **Source:** Health-Informed Computing, https://arxiv.org/pdf/2412.06288 (version 4). Abstract and results read in part.
- **Kind:** measured. A model of all data centers, not only AI, and not observed illness.
- **Current?** Current estimate; no independent replication was looked for.
- **Find on page:** "1,300 premature deaths"; "$11.7 billion and $20.9 billion in 2028"

### G. Politics and local effects

#### G1. Seven in ten Americans oppose an AI data center in their area, more than oppose a nuclear plant
- **Track:** status: current | by: Gallup (Jeffrey Jones) | from: outside | published: 2026-05-13 | checked: 2026-12-28 | shelf: 120d | about: public-opinion, data-centers
- **What it says:** In March 2026, 71% opposed one locally, 48% strongly, against 53% for a nuclear plant. Majorities of every party were opposed. Half of opponents named heavy use of resources such as water and energy. A summer poll by Public First and ITIF, a technology policy group, found 46% opposed and 26% in support. Wording and answer choices differ, but both found data centers less welcome than the other projects they asked about.
- **Source:** Americans Oppose AI Data Centers in Their Area, https://news.gallup.com/poll/709772/americans-oppose-data-centers-area.aspx; second poll, https://www.route-fifty.com/artificial-intelligence/2026/09/data-centers-are-americans-least-favored-development-poll-finds/415751/. Both read.
- **Kind:** measured. National surveys.
- **Current?** The November votes point the same way (G2). For opinion on AI in general, see `What people think of AI - opinion, ethics and faith.md`.
- **Find on page:** "far less than the 71% opposed"; "46% oppose data centers in their communities"

#### G2. In 2026 voters backed tighter limits in 46 of 47 local data center measures, and critics won key governorships
- **Track:** status: current | by: Columbia Center on Global Energy Policy (Douglas Arent, Vivek Shastry) | from: expert | published: 2026-11-19 | checked: 2026-12-28 | shelf: 365d | about: elections, public-opinion, data-centers, us-policy
- **What it says:** Democrats won both houses of Congress and flipped Texas, Georgia, Ohio, Iowa and Nevada, and several winners had promised pauses or conditions (Texas, Georgia, Ohio) or a review of tax breaks (Nevada). The authors estimate slowdowns could affect up to about 50 GW over two to three years, under 10 GW if pauses are short and developers win over locals, or nearly 100 GW if every pledge in 20 states became policy. About 185 GW is announced in those states.
- **Source:** How the Midterm Results Could Affect Data Center Growth and Electricity Prices, https://www.energypolicy.columbia.edu/how-the-midterm-results-could-affect-data-center-growth-and-electricity-prices-qa/. Read in full.
- **Kind:** reported. Election results plus the authors' own scenarios.
- **Current?** New governors take office in 2027, and some will need their legislatures. The wider election is in `AI in 2026 month by month.md`, F3.
- **Find on page:** "voters favored greater limits on data center development"

#### G3. New York signed a statewide pause on large data centers into law on 23 December 2026
- **Track:** status: current | by: WAMC Northeast Public Radio (Jon Campbell) | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 30d | about: data-centers, regulation, us-policy
- **What it says:** Governor Hochul signed the legislature's bill on a deal to amend it in January. The amended pause would cover new sites of 36 MW or more and last until six months after a grid study due in July 2027. The bill passed in June set 20 MW, and her own July order set 50 MW. The deal also limits tax breaks and bars discounted hydropower.
- **Source:** NY Gov. Hochul cuts deal to sign data center moratorium bill, https://wamc.org/news/2026-12-24/ny-gov-hochul-cuts-deal-to-sign-data-center-moratorium-bill. Read in full.
- **Kind:** reported. The amendments are agreed but not passed.
- **Current?** Check after January 2027. New York is a modest market, so the signal matters more than the gigawatts (G6).
- **Find on page:** "compromise moratorium applying to new data centers"

#### G4. Texas paused data centers in August 2026, then lifted its permit pause and let its first batch of projects go forward to a grid study
- **Track:** status: current | by: Ballotpedia; The Texas Tribune (Paul Cobler); Foley & Lardner | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 30d | about: data-centers, energy, regulation, us-policy
- **What it says:** Governor Abbott, a Republican who had courted the industry, stopped new grid approvals on 3 August until an audit was done, and environmental permits in September. The permit pause ended on 13 November. On 10 December the grid operator published its survey of developers (F3) and a separate eligibility check, which let 234 of 252 large projects (about 156 GW, not all data centers) into the first batch study, starting in January 2027. That is not permission to connect, and the batch is only part of a queue of about 474 GW. Abbott lost to Gina Hinojosa, who campaigned for a moratorium.
- **Source:** Five states have active moratoriums, https://news.ballotpedia.org/2026/12/03/five-states-have-active-moratoriums-on-data-center-permitting-or-tax-incentives/; Texas large loads, https://www.foley.com/insights/publications/2026/12/texas-large-loads-batch-zero-now-governs-transmission-planning-for-new-large-loads/; Data center approvals halted, https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/. All read. Election: https://www.lex18.com/politics/america-votes/voters-elected-governors-to-curb-data-centers-lowering-bills-for-gas-and-groceries-is-harder.
- **Kind:** reported.
- **Current?** What regulators decided at their 17 December meeting, and what Hinojosa will do, were not found.
- **Find on page:** "he subsequently lifted it on Nov. 13"; "234 of 252 large-load projects"

#### G5. A tracker counts about $198 billion of US data center projects blocked or delayed in the first half of 2026
- **Track:** status: disputed | by: Data Center Watch, via Bisnow (Sasha Jones) | from: outside | published: 2026-09-21 | checked: 2026-12-28 | shelf: 120d | about: data-centers, public-opinion, regulation | see: G6
- **What it says:** It lists at least 75 projects worth about $130 billion in the first quarter and 45 worth nearly $68 billion in the second. More than 840 opposition groups exist, in every state but Hawaii. By Ballotpedia's count, six states had a pause in force on 2 December: New York and Oregon on some permits, and Ohio, Arizona, Massachusetts and Illinois on tax breaks. Maine's legislature passed the first statewide ban, but its governor vetoed it.
- **Source:** U.S. Data Center Opposition Blocks $68B In Q2 Projects, https://www.bisnow.com/news/national/data-center-community-relations/community-backlash-upends-billions-of-dollars-in-new-data-center-projects, free part; Ballotpedia, https://news.ballotpedia.org/2026/12/03/five-states-have-active-moratoriums-on-data-center-permitting-or-tax-incentives/. The tracker's own report was not opened.
- **Kind:** reported. "Blocked or delayed" mixes dead projects with short holds, and dollar values are developers' announcements.
- **Current?** Third-quarter figures were not found.
- **Find on page:** "at least 45 projects valued at nearly $68B"; "six of which were still active"

#### G6. SemiAnalysis found that local pauses and New York's order truly delayed only about 2.3 GW as of September 2026
- **Track:** status: disputed | by: SemiAnalysis (Maya Barkin, Dylan Patel and others) | from: expert | published: 2026-09-15 | checked: 2026-12-28 | shelf: 120d | about: data-centers, regulation, forecasts | see: G5
- **What it says:** The firm matched over 300 local moratoriums to projects one by one. About 20 GW sat inside a restricted area, but only 1.5 GW was slipping, plus about 0.8 GW from New York's order. Pauses usually freeze new applications, stop at city lines, or expire before a project needs the permit. The total leaves out Texas, where it saw perhaps three to four months of delay for projects waiting on the grid. It forecast 38 GW of new US computing capacity in 2027.
- **Source:** Everyone Says Datacenter Moratoriums Are Killing the US Buildout. We disagree, https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums. Free part read.
- **Kind:** measured. Its database is for sale and its clients include the industry, so the method can't be checked in full.
- **Current?** Written before the elections and New York's law. The authors say wider bans could change the picture.
- **Find on page:** "roughly 2.3 GW of planned capacity is genuinely delayed"

#### G7. Host counties gain some jobs, but studies disagree on how many, and rural ones gain least
- **Track:** status: current | by: Brookings (Dany Bahar, Greg Wright); Georgia Tech (Daniel Yue, Yiyang Zeng) | from: expert | published: 2026-08-10 | checked: 2026-12-28 | shelf: 365d | about: jobs, economy, data-centers
- **What it says:** Bahar and Wright compared places that got data centers with places where one was cancelled. They find roughly 100 to 200 jobs in a typical county, no wage gain, and home prices up 2 to 5%. Yue and Zeng compared counties before and after their first one, against similar counties. They find employment up about 4% and wages 5.5% in metropolitan counties, almost nothing in rural ones, and electricity prices up about 5% where they could measure it.
- **Source:** New evidence on data center employment effects, https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/; Data centers boost jobs 4% in cities, https://fortune.com/2026/07/14/data-centers-urban-rural-jobs-study/. Both read.
- **Kind:** measured. Summaries by the authors of their own papers. Amazon, Google, Meta and Microsoft are donors to Brookings, which says they had no influence. Brookings already revised its results once in 2026.
- **Current?** Open. A third paper (NBER 35194, abstract only) also finds local gains, with higher house prices, water use and, later, electricity prices.
- **Find on page:** "imply roughly 100-200 jobs"; "employment jumped by about 4.1%"

#### G8. Trump urges towns to accept data centers, while Sanders and Ocasio-Cortez want a national halt
- **Track:** status: current | by: President Donald Trump; Senator Bernie Sanders and Representative Alexandria Ocasio-Cortez | from: outside | published: 2026-08-31 | checked: 2026-12-28 | shelf: 120d | about: data-centers, us-policy, regulation, public-opinion
- **What it says:** In August Trump wrote that places refusing data centers would end up "backwards and poor". In October he added that companies should pay communities a "dividend". The March 2026 bill from Sanders and Ocasio-Cortez would halt new AI data centers until Congress passes wide AI safeguards. Brookings scholars answer that pauses can buy time but don't replace oversight.
- **Source:** Trump defends data centers, https://www.wtoc.com/2026/08/31/trump-defends-data-centers-saying-people-who-oppose-them-will-end-up-backwards-poor/; Trump shifts approach, https://www.newsweek.com/trump-shifts-approach-to-data-centers-as-political-backlash-grows-12598353; the bill, https://www.sanders.senate.gov/press-releases/news-sanders-ocasio-cortez-announce-ai-data-center-moratorium-act; Data center moratoriums are not a substitute for oversight, https://www.brookings.edu/articles/data-center-moratoriums-are-not-a-substitute-for-oversight. All read.
- **Kind:** opinion. Politicians' positions.
- **Current?** The bill did not pass and would need to be introduced again in 2027.
- **Find on page:** "end up being backwards and poor"; "pay the community, and/or individuals"

#### G9. The EU will grade data centers on energy and water, with first labels expected in 2027
- **Track:** status: current | by: European Commission | from: outside | published: 2026-09-21 | checked: 2026-12-28 | shelf: 120d | about: data-centers, energy, environment, eu, regulation
- **What it says:** The rating covers individual sites above 500 kW and includes energy, water, waste heat reuse and clean power. The Commission also opened a consultation on minimum standards, which are not yet rules. At the same time the EU wants to triple its data center capacity in five to seven years.
- **Source:** Making data centres energy efficient thanks to a new EU rating system, https://commission.europa.eu/news-and-media/news/making-data-centres-energy-efficient-thanks-new-eu-rating-system-2026-09-21_en. Read in full.
- **Kind:** documented. The Commission describing its own plan.
- **Current?** Parliament and member states had two months to object. Whether it has entered into force was not confirmed. Other EU rules are in `EU and worldwide AI rules.md`.
- **Find on page:** "expected to be displayed in 2027"

## Not covered

- **First-hand figures from Anthropic.** It publishes no energy, water or emissions data that could be found. Its stock-listing papers could not be opened, so what is said here about them (E7) comes from press reports.
- **What PJM's last auctions do to household bills,** and the monitor's analysis of the December 2026 one.
- **Texas after 17 December 2026,** and what the new governors do in 2027.
- **Most of the world.** Ireland, China and the EU's rating plan are here briefly. The Gulf, India, Southeast Asia, Latin America and the UK are not.
- **Noise, heat, land and electronic waste,** and the emissions from making chips and buildings.
- **AI's possible climate benefits,** such as running grids better. The IEA report (C1) has a chapter on it that was not reviewed.
- **Small reactors, geothermal and data centers in space.**
