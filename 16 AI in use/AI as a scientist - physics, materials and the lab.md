# AI as a scientist - physics, materials and the lab

AI doing or speeding up research in physics, astronomy, chemistry, materials, weather and climate, plus automated labs, AI-written papers and peer review. Proofs are in "Mathematics and formal proof", living things in "Biology and drug discovery", AI research on AI itself in "AI improving AI and pacing the frontier", and general speed-up evidence in "Does AI make work faster - the evidence".

## In short

As of 2026-12-28.

- **What it has achieved.** Weather forecasting is the clearest success: AI models run every day at Europe's weather centre, and in the 2025 season Google's slightly beat the official US hurricane track forecasts at some ranges (B2, B3). In theoretical physics, AI has finished long calculations that specialists had not, in simplified model theories and as reported by its maker (E3, E4). In labs, it has improved a chemical reaction and kept delicate machines steady (C6, D1, D2).
- **The pattern behind the wins.** AI does best where a fast, trustworthy check exists and can be run many times (A1). It is weakest at choosing what matters, reading ambiguous data and running open-ended projects (D3, F4, F5).
- **What changed in 2026.** On one private set of well-defined theory problems, top models went from about 60% in early results to nearly all by November (E1). But a November report found that the flood of new theory papers seemed to hold no major AI-aided discovery; the closest thing was a mathematical proof (E7). The claims in E3 to E6 were announced by the company that sells the model, or by people tied to it. An outside expert has checked the nine-loop calculation (E3). Treat the rest as claims until outsiders have confirmed them.
- **Do not trust "new material" headlines.** A computed crystal is a candidate, not a substance. Outside chemists say two showcase projects counted known compounds as new, and one of those papers was later corrected (C2 to C5).
- **AI forecasts have a known weak spot.** Older AI models did worse than a physics model on record-breaking heat, cold and wind. No test was found of whether newer ones fix this (B4).
- **If you use an AI for research, plan the checking first.** Fix the pass criteria before the work starts, compare against published results, and send a fresh session to attack the answer. Then ask separately what it assumed without telling you (F2, F3). Agreement between several AI runs is not proof, because they can share a mistake (F2). Look at the plots yourself (F1, F4, E10). If the AI fits a model to your data, ask for all the models that fit, not one (F8).
- **Check conclusions harder than calculations, and check every citation.** In one agent's reports, data analysis held up far more often than interpretation (F6). The worst system in a Google audit invented about a fifth of its references (F7). A run that finishes, or a number that matches, can still be wrong (I5, C8).
- **Publishing is straining.** arXiv and a large AI conference now cap submissions, and two others rejected hundreds of papers after catching banned AI use in reviewing (G2, G3).
- **Whether science as a whole is faster is contested.** Scientists who use AI report saving about 8 hours a week (H1), but that is their own estimate, from a survey that may have drawn keen users. More papers is not the same as more discovery (H2, H4, H5).
- **Have a second model ready.** Researchers say safeguards at Anthropic and OpenAI block some legitimate work in cryptography, biology and other fields (I1).

## Where sources disagree

- **Did the robot lab make new materials?** Berkeley's A-Lab team says it made 36 of 57 targets, in a corrected paper (C3). Outside crystallographers say the original showed no new materials (C4). Part of it is definition: the corrected paper says "new to the lab" and still counts disordered versions as successes, which is the critics' main objection. An independent re-analysis of the corrected data would settle it.
- **Millions of new crystals, or a list of guesses?** DeepMind calls its 381,000 structures newly discovered stable materials; materials chemists said the paper reports no new materials (C2). Making and testing a random sample would settle it.
- **AI against physics-based weather models.** Not a true conflict. AI leads on most average scores and at some hurricane-track ranges (B1, B3), and trailed on records (B4). A test of 2026 models on record events is what is missing.
- **How soon will AI do whole papers or projects?** Matthew Schwartz says by summer 2027. Daniel Harlow and Andreas Karch point to quantum gravity, where the rules are unclear and experiments are out of reach (E8). They are not flatly opposed: Harlow also expects fast improvement. In life and health sciences, about 40% of AI-using researchers surveyed expect AI to run whole projects by 2030, and 16% say never (H9). Schwartz's dates can be checked.
- **Is science speeding up?** Scientists surveyed say AI saves them time (H1); an economic model by Anthropic says up to about double with today's AI if widely used (H3), but it assumes the time savings and the quality of the work (H7); METR's count of optimization records saw no clear change (H4). They measure different things. A trial comparing the quality of finished work, with and without AI, would help most.

## Findings

### A. How to read a claim about AI in science

#### A1. AI search works best where designs are many and a fast, reliable checker can score each one
- **Track:** status: current | by: Max Planck Institute and Caltech researchers (Mario Krenn, Yehonathan Drori, Rana Adhikari) | from: expert | published: 2023-12-06 | checked: 2026-12-28 | shelf: 365d | about: science, physics
- **What it says:** A computer search over ways to connect mirrors, beamsplitters and lasers found about 50 gravitational-wave detector designs that beat a planned next-generation one in simulation, each for a particular range of signals. Some looked like nothing people had proposed. The authors say the approach needs a huge design space, a dependable and fairly quick simulator, and a clear goal. The quantum-circuit result (E5) and the laser program (D2) follow the same pattern. None of the detector designs was built.
- **Source:** Digital Discovery of interferometric Gravitational Wave Detectors, https://arxiv.org/html/2312.04258. Read in part.
- **Kind:** measured. Simulation only, by the method's authors. The link to E5 and D2 is this library's reading.
- **Current?** A general point that later results fit.
- **Find on page:** "outperform current next-generation designs"

#### A2. Most papers claiming AI beat standard fluid solvers had compared it with a weak rival
- **Track:** status: current | by: Princeton (Nick McGreivy, Ammar Hakim) | from: expert | published: 2024-07-09 | checked: 2026-12-28 | shelf: 365d | about: science, physics, evals
- **What it says:** In a systematic review, 60 of 76 papers (79%) that claimed to beat a standard numerical method on fluid equations used a weak baseline, for example one run at a different accuracy. Negative results were rarely reported. The question to ask of any speed-up: does it survive against a good conventional method at equal accuracy?
- **Source:** Weak baselines and reporting biases lead to overoptimism in machine learning for fluid-related partial differential equations, https://arxiv.org/html/2407.07218 (published in Nature Machine Intelligence). Read in part.
- **Kind:** measured. Covers one subfield and specialised solvers, not chatbots.
- **Current?** Literature up to 2024; no later recount found.
- **Find on page:** "compare to a weak baseline"

#### A3. MIT disowned the best-known study claiming AI sharply raised materials discovery in a company lab
- **Track:** status: history | by: MIT (statement with Daron Acemoglu and David Autor) | from: outside | published: 2025-05-16 | checked: 2026-12-28 | shelf: never | about: science, productivity, economy
- **What it says:** The November 2024 preprint "Artificial Intelligence, Scientific Discovery, and Product Innovation", by a then MIT doctoral student, was widely cited. After a confidential review MIT said it had no confidence in the data or the research. Acemoglu and Autor said its findings should not be relied on. Do not quote its figures, and be wary of anything built on them.
- **Source:** Assuring an accurate research record, https://economics.mit.edu/news/assuring-accurate-research-record. Read in full.
- **Kind:** reported. The university's own statement; it did not give the reasons.
- **Current?** Final as far as found.
- **Find on page:** "no confidence in the provenance, reliability or validity"

### B. Weather and climate

#### B1. AI weather models learn from past weather instead of solving equations, and beat leading physics models on most average scores
- **Track:** status: partly | by: Google DeepMind (Remi Lam and others; Ilan Price and others) | from: expert | published: 2022-12-24 | checked: 2026-12-28 | shelf: 365d | about: science, physics, google | see: B4
- **What it says:** The network trains on decades of reconstructed past weather and learns to predict the next state from the current one. GraphCast makes a 10-day global forecast in under a minute, and beat the best single-forecast physics system on 90% of 1,380 targets. GenCast, a year later, gives many possible futures instead of one. It beat Europe's physics ensemble on 97.4% of 1,320 targets.
- **Source:** GraphCast, https://arxiv.org/abs/2212.12794. GenCast, https://arxiv.org/abs/2312.15796. Abstracts only.
- **Kind:** measured. The developer testing its own models on past periods.
- **Current?** Holds for average skill, and outside users now see it too (B2, B3). It does not hold for records (B4).
- **Find on page:** "90% of 1380 verification targets"; "97.4% of 1320 targets"

#### B2. Europe's weather centre runs AI forecasts beside its physics system, and still depends on that system
- **Track:** status: current | by: ECMWF | from: outside | published: 2025-07-01 | checked: 2026-12-28 | shelf: 365d | about: science, physics, energy
- **What it says:** ECMWF made its AI ensemble operational in July 2025. It beat physics models on many measures by up to 20% and uses about 1,000 times less energy per forecast. But it is coarser (31 km against 9 km) and starts from an analysis made by the physics system. That dependence matters: when the physics model was upgraded in 2026, several AI models tuned on the older version got worse. ECMWF retrained its own and stopped running four outside models. Work on forecasting straight from observations is under way.
- **Source:** ECMWF's ensemble AI forecasts become operational, https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational. Farewell to the external AI models (May 2026), https://www.ecmwf.int/en/about/media-centre/aifs-blog/2026/farewell-external-ai-models.
- **Kind:** documented. The operator on its own system; "up to 20%" is the best case.
- **Current?** Still running side by side at the last post read.
- **Find on page:** "reducing energy consumption by approximately 1,000 times"; "decision to stop running external models"

#### B3. In 2025 Google's AI model slightly beat the official US hurricane track forecasts at some ranges
- **Track:** status: current | by: US National Hurricane Center (John Cangialosi and others) | from: outside | published: 2026-03-30 | checked: 2026-12-28 | shelf: 365d | about: science, google, government
- **What it says:** This was the first season in which the center used AI models. In the Atlantic, Google DeepMind's ensemble average slightly beat the official track forecast 12 to 72 hours ahead. In the eastern Pacific it won from 48 to 120 hours. On Atlantic storm strength, the official forecast was best at 12 and 96 hours and about equal otherwise. Human forecasters stayed better at spotting rapid strengthening. The center still tells the public to follow its official forecast.
- **Source:** Forecast Verification Report, 2025 Hurricane Season, https://www.nhc.noaa.gov/verification/pdfs/Verification_2025.pdf, abstract, track and intensity sections. Q&A on AI use, https://www.weather.gov/news/261102-AI-Hurricane-Forecasting.
- **Kind:** measured. Forecasters scoring an outside model in real time. One season; the comparison leaves out the first two Atlantic and first five Pacific storms.
- **Current?** The 2026 season's report was not found.
- **Find on page:** "slightly outperformed NHC"; "verification analysis over multiple storms"

#### B4. On record-breaking heat, cold and wind, a physics model beat the AI models tested
- **Track:** status: partly | by: Zhongwei Zhang, Erich Fischer, Jakob Zscheischler, Sebastian Engelke | from: expert | published: 2025-08-21 | checked: 2026-12-28 | shelf: 365d | about: science, physics, google, environment | see: B1
- **What it says:** Researchers tested 2020 events that broke every record in the 1979 to 2017 training data. Europe's physics model had smaller errors than GraphCast, Pangu-Weather and Fuxi at almost all ranges, though most of the AI models won on ordinary weather. The AI errors grew with the size of the record, as if capped near the worst case seen in training. In a separate study, a model trained without strong cyclones could not forecast Category 5 storms. The authors advise against relying on AI models alone for warnings.
- **Source:** Numerical models outperform AI weather forecasts of record-breaking extremes, https://arxiv.org/html/2508.15724. Can AI weather models predict out-of-distribution gray swan tropical cyclones?, https://arxiv.org/abs/2410.14932, abstract.
- **Kind:** measured. Two independent academic groups; the first read as a preprint.
- **Current?** Shown on older models that give a single forecast. Newer ones that give many (B5) were not tested.
- **Find on page:** "HRES model consistently outperforms all AI models"; "cannot extrapolate from weaker storms"

#### B5. Newer AI models claim a day's extra warning for cyclones, and storm strength is catching up
- **Track:** status: current | by: Google DeepMind and Google Research | from: expert | published: 2026-08-06 | checked: 2026-12-28 | shelf: 120d | about: science, google, open-weights
- **What it says:** On 2023 and 2024 cyclones, WeatherNext's three-day forecasts of track, strength and wind were as good as earlier models' two-day ones. Google released the weights, and says nobody fully understands why so coarse a grid (28 km) works. WeatherNext 3 followed in September. It updates hourly from live satellite data, with some variables at 5 km. Separately, ECMWF cut its AI model's wind-speed bias from almost 29 knots too low to about 2 with a small add-on, in a test on 2025 storms.
- **Source:** WeatherNext, https://deepmind.google/blog/weathernext-ai-model-achieves-breakthrough-in-forecasting-cyclones. WeatherNext 3, https://deepmind.google/blog/introducing-weathernext-3-our-most-advanced-and-accurate-global-weather-ai-model. ECMWF, https://www.ecmwf.int/en/about/media-centre/aifs-blog/2026/ai-tropical-cyclone-forecasts.
- **Kind:** measured. Developers testing their own models. The first is published in Nature (paper not opened) and partly backed by B3.
- **Current?** Google's latest model at this date.
- **Find on page:** "gains more than a full day (24 hours) of lead time"; "every hour in high resolution"; "reduced to about –2 knots"

#### B6. In climate work AI mainly sharpens or speeds up physics models, not replaces them
- **Track:** status: current | by: Google Research (Dmitrii Kochkov and others; Leonardo Zepeda-Núñez and Ignacio Lopez-Gomez) | from: expert | published: 2026-11-30 | checked: 2026-12-28 | shelf: 365d | about: science, environment, google, diffusion
- **What it says:** Climate models are too coarse to show local storms. GenFocal turns their output into 2-hourly maps about 25 km wide. For 2010 to 2019 it produced 80 Atlantic cyclones against 78 observed, where the raw simulation showed 17. An earlier model, NeuralGCM, keeps a physics solver for large-scale motion and learns the small-scale parts. It tracked global temperature for decades when given sea temperatures. Neither shows that AI can project a future climate by itself.
- **Source:** Bringing climate risk into focus with GenFocal, https://research.google/blog/bringing-climate-risk-into-focus-with-genfocal. NeuralGCM, https://arxiv.org/abs/2311.07222, abstract.
- **Kind:** measured. The developer testing its own tools on past decades. The last sentence is this library's reading.
- **Current?** GenFocal is a month old. Other climate emulators were not surveyed.
- **Find on page:** "GenFocal generates 80 tropical cyclones"; "With prescribed sea surface temperature"

### C. Materials and chemistry

#### C1. The everyday advance in materials is a fast stand-in for slow quantum calculations
- **Track:** status: current | by: Matbench Discovery (Janosh Riebesell and others) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: science, physics, benchmarks
- **What it says:** These networks, called machine-learned potentials, train on many quantum calculations and then predict energies and forces for new arrangements of atoms far faster. A public leaderboard tests whether they can pick out stable crystals. On 28 December 2026 the top models scored about 0.94 out of 1 (F1, which balances misses and false alarms). They found stable crystals about six times as often as random picking. The score is agreement with a calculation, not with an experiment.
- **Source:** Matbench Discovery, https://matbench-discovery.materialsproject.org/.
- **Kind:** measured. Public benchmark; developers submit their own entries.
- **Current?** Live page; scores move.
- **Find on page:** "Compare machine-learning models across atomistic modeling tasks"

#### C2. DeepMind's 381,000 "new stable materials" are computed candidates, and chemists dispute the label
- **Track:** status: disputed | by: Google DeepMind (Amil Merchant, Ekin Dogus Cubuk and others) | from: expert | published: 2023-11-29 | checked: 2026-12-28 | shelf: 365d | about: science, physics, google | see: C4
- **What it says:** GNoME guessed at crystals, checked the promising ones with a standard quantum calculation, and learned from the results. It reported 2.2 million structures, 381,000 of them on the final stability boundary. Others had independently made 736. The paper lists whether they can be made as an open problem. Materials scientists who examined them said the paper "does not report any new materials", in Nick McGreivy's account.
- **Source:** Scaling deep learning for materials discovery, https://pmc.ncbi.nlm.nih.gov/articles/PMC10700131/. Read in part. Criticism via I got fooled by AI-for-science hype, https://www.understandingai.org/p/i-got-fooled-by-ai-for-science-hypeheres.
- **Kind:** measured. The developer's calculations. The criticism is second-hand: the original, by Cheetham and Seshadri, would not load.
- **Current?** The dataset stands. The meaning of "new material" is what is disputed.
- **Find on page:** "381,000 are newly discovered stable materials"; "does not report any new materials"

#### C3. The robot lab first credited with 41 new compounds now reports 36, described as new to the lab
- **Track:** status: disputed | by: Lawrence Berkeley National Laboratory and UC Berkeley (Nathan Szymanski, Gerbrand Ceder and others) | from: expert | published: 2023-11-29 | checked: 2026-12-28 | shelf: 365d | about: science, physics, robots | see: C4
- **What it says:** In the A-Lab, software plans recipes, robots mix and heat powders, and a model reads the X-ray pattern and adjusts the next try. Nature corrected the paper in January 2026. It now reports 36 of 57 targets over 353 experiments in 17 days, and defines new as absent from the lab's training data. It says every success was re-checked by hand, and it still counts a disordered version as a success if the structure and composition match. An old summary on the same page still says 41 of 58.
- **Source:** An autonomous laboratory for the accelerated synthesis of inorganic materials, https://pmc.ncbi.nlm.nih.gov/articles/PMC10700133/. Read in large part. The correction notice itself would not load.
- **Kind:** measured. The authors' own results, after correction.
- **Current?** This is the corrected record. No reply from the critics was found.
- **Find on page:** "realized 36 compounds from a set of 57"; "This article has been corrected"

#### C4. Outside chemists concluded the robot lab had shown no new materials
- **Track:** status: disputed | by: Leslie Schoop, Robert Palgrave and co-authors | from: expert | published: 2024-03-07 | checked: 2026-12-28 | shelf: 365d | about: science, physics, accuracy | see: C3
- **What it says:** They re-examined all 43 products and found four recurring errors. Two lessons go beyond this paper. Automatic reading of X-ray patterns is not reliable enough to trust alone. And prediction tools often ignore disorder, where two elements share the same positions at random, so a known disordered compound gets counted as a new ordered one. They think autonomous discovery could still work once these are fixed.
- **Source:** Challenges in High-Throughput Inorganic Materials Prediction and Autonomous Synthesis, PRX Energy, https://journals.aps.org/prxenergy/abstract/10.1103/PRXEnergy.3.011002. Abstract and summary.
- **Kind:** opinion. Peer-reviewed expert re-analysis of the original paper.
- **Current?** Written about the 2023 version, before the correction (C3).
- **Find on page:** "no new materials have been discovered"

#### C5. A compound shown off as proof of Microsoft's crystal generator was already known, one analysis found
- **Track:** status: current | by: Mikkel Juelsholt | from: expert | published: 2025-06-19 | checked: 2026-12-28 | shelf: 365d | about: science, microsoft, diffusion, evals
- **What it says:** MatterGen designs crystals to order, starting from noise and refining toward a target property. Microsoft made one design, TaCr2O6, as its lab proof and called it novel. Juelsholt's analysis says it is the same as a compound reported in 1972 that was in MatterGen's own training data. It is the disorder problem of C4 again. Generating crystals to a target is a real ability; whether they are new needs an expert.
- **Source:** Continued Challenges in High-Throughput Materials Predictions, https://api.crossref.org/works/10.26434/chemrxiv-2025-mkls8 (registry record). Abstract only. Microsoft's claim, https://www.microsoft.com/en-us/research/blog/mattergen-a-new-paradigm-of-materials-design-with-generative-ai/.
- **Kind:** measured. A single-author preprint. Microsoft's reply, if any, was not found.
- **Current?** No rebuttal seen; none could be searched for.
- **Find on page:** "included in MatterGen"; "we have synthesized a novel material, TaCr2O6"

#### C6. GPT-5.4 linked to a robotic chemistry lab found an additive that improved a hard drug-making reaction
- **Track:** status: current | by: OpenAI with Molecule.one | from: expert | published: 2026-06-17 | checked: 2026-12-28 | shelf: 365d | about: science, openai, gpt-5.4, agents, robots, drug-discovery
- **What it says:** Asked to improve a class of reactions, the model picked a difficult case and suggested a mild oxidant that chemists found surprising. The lab ran 10,080 small reactions in all. With the best conditions found, average yield rose from 16.6% to 25.2%. By hand at normal scale, chemists saw higher yields for 11 of 14 pairs. People chose which ideas to test, corrected plans, prepared materials and repeated key runs, so OpenAI calls it near-autonomous. It took three months. Of three other proposals tested, OpenAI says two held up in the same lab and one failed; analysis was still going on.
- **Source:** A near-autonomous AI chemist improves a challenging reaction in medicinal chemistry, https://openai.com/index/ai-chemist-improves-reaction. Read in full except the end.
- **Kind:** measured. The two companies' own preprint. No independent lab had reproduced it when published.
- **Current?** No later replication was found.
- **Find on page:** "mean yield rose from 16.6% to 25.2%"

#### C7. On 20 compounds, Claude Opus 4.7 predicted lab spectra about as well as or better than two standard chemistry programs
- **Track:** status: partly | by: Anthropic (David Kamber) | from: anthropic | published: 2026-06-05 | checked: 2026-12-28 | shelf: 365d | about: science, evals, opus-4.7 | see: C8
- **What it says:** Chemists use NMR spectra to confirm what a reaction made. On 20 newly reported compounds in four families, Opus 4.7's average error on hydrogen signals was 0.079 ppm, the lowest tested. On carbon it was level with the program MestReNova (1.37 against 1.48 ppm). ChemDraw predicted the largest share of the signals. Claude also worked backwards from simple spectra and an exact mass to the structure, giving up to three ranked guesses per try. Eight simpler targets were solved from the spectra alone. The seven harder ones were also given the starting material: four were right in all three tries and three in two of three.
- **Source:** How Claude performs on NMR prediction and structure elucidation, https://assets.claude.com/07441e654ad3dfeb0cd090e9361511562825d012.pdf. Read in full.
- **Kind:** measured. Anthropic testing its own model on compounds it picked by hand before running anything. The author calls the rankings indicative, not precise. MestReNova skipped a third of the hydrogen signals, so that comparison is not like for like.
- **Current?** Newer Claude models exist and were not tested here. It does not cover two-dimensional spectra or the three-dimensional arrangement of atoms.
- **Find on page:** "MAE of 0.079 ppm"; "should be read as indicative rather"

#### C8. Claude Opus 5 turned one sample's raw instrument files into results close to the lab's, after its own checker overturned a wrong claim
- **Track:** status: current | by: Anthropic (David Kamber, with Claude Science) | from: anthropic | published: 2026-08-18 | checked: 2026-12-28 | shelf: 365d | about: science, opus-5, agents, accuracy
- **What it says:** Claude Science got a contract lab's raw files for one sample, with prompts of one to three short sentences. For the NMR file it returned a cleaned-up spectrum and a table of 18 signals in 23 minutes; where these could be matched with the lab operator's, they agreed closely. The operator had needed about two minutes of hands-on work, so the gain is in attention, not speed. In a follow-up, Claude first announced that four signals had vanished. Its built-in checker saw that this contradicted its own table, and it corrected itself to two. For the second instrument it found no ready-made reader, so it decoded the maker's file format itself in 19 minutes. Its purity figure looked the same as the lab's (96.4% against 96.33%), but the two counted different peaks. Counted the lab's way, Claude's was 98.8%.
- **Source:** Automated processing of raw NMR and LC-MS data with Claude Opus 5 on Claude Science, https://assets.claude.com/9f08da5189ac269b3242ca760de9823805c3f5f6.pdf. Read in full.
- **Kind:** measured. One sample, run by Anthropic on its own product and compared with the lab's own report. The point about attention is this library's reading.
- **Current?** One demonstration, not a success rate. Matching headline numbers can hide a different method, so check what was counted.
- **Find on page:** "Two regions clear, not four"; "1 min 49 s on phasing"

### D. Running real instruments

#### D1. Controllers trained by trial and error have steadied a fusion plasma and a gravitational-wave detector
- **Track:** status: current | by: Google DeepMind with EPFL and with LIGO | from: expert | published: 2025-09-17 | checked: 2026-12-28 | shelf: 365d | about: science, physics, rl, google
- **What it says:** In 2022 one network, trained in a simulator, ran all 19 magnetic coils of a Swiss fusion research machine and held several plasma shapes. In 2025 a similar method steadied the mirrors of the LIGO detector in Livingston. It cut the noise that the control system itself adds by over 30 times between 10 and 30 Hz. That is one source of noise, not a 30-fold better detector. The first controls a plasma; it does not produce fusion power.
- **Source:** Improving cosmological reach of a gravitational wave observatory using Deep Loop Shaping, https://arxiv.org/abs/2509.14016, abstract. Accelerating fusion science through learned plasma control, https://deepmind.google/blog/accelerating-fusion-science-through-learned-plasma-control/.
- **Kind:** measured. The developers, on real machines; both papers were peer reviewed.
- **Current?** Whether either is in routine use was not checked.
- **Find on page:** "reduced control noise in the 10--30Hz band"; "single neural network to control all"

#### D2. Claude wrote a laser-recovery program that worked in 695 of 700 trials and then ran without any AI
- **Track:** status: current | by: QuEra and Anthropic | from: outside | published: 2026-08-27 | checked: 2026-12-28 | shelf: 365d | about: science, physics, agents, robots, mcp
- **What it says:** QuEra's quantum computers stop when a laser drifts off its exact frequency, and an expert needs 5 to 10 minutes to fix it. Claude tried recoveries on a test bench overnight and turned the result into an ordinary, readable program that recovers in 0.9 to 14 seconds. Anthropic says QuEra's earlier script worked about 58% of the time. The agent also tuned the laser so it held for about 19 hours, against 1.6 drops an hour before. That tuning, unlike the recovery program, still needs the AI running. Having the AI write a tool people can inspect is safer than leaving it in charge.
- **Source:** Holding the Light, https://www.quera.com/blog-posts/holding-the-light-teaching-an-ai-to-lock-and-tune-our-quantum-computers-lasers. Using MHS in quantum laser stabilization, https://www.anthropic.com/physical-ai/quera-computing. Both read in full.
- **Kind:** measured. The companies testing their own work, mostly with faults they caused. QuEra reports five times less noise and Anthropic ten times less error, probably on different measures. The last sentence is this library's view.
- **Current?** Use on live machines was still planned.
- **Find on page:** "recovered on target 695 of 700 times"; "it recovered the correct lock 695 times"

#### D3. Agents can run routine lab procedures, but weak signals and physical faults still need a person
- **Track:** status: current | by: OpenAI (Beatriz Yankelevich, MIT); Anthropic with Carnegie Mellon | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: science, physics, agents, robots, gpt-5.6, opus-4.8
- **What it says:** At MIT, GPT-5.6 Sol calibrated a standard six-qubit chip, using written instructions for each measurement. It needed little help when signals were clear, but struggled when they were weak or noisy. At Carnegie Mellon, Claude Opus 4.8 ran a dilution experiment across four kinds of equipment, rejected its own poor first curve and reran it. It also blocked all six faults the team staged. That test used a dye, not a drug. Anthropic says Claude's physical sense is limited: at Genentech, people had to tell it that errors came from foaming samples, not a software bug.
- **Source:** How GPT-5.6 Sol helps run quantum computing experiments, https://openai.com/index/codex-quantum-computing-experiments. Carnegie Mellon, https://www.anthropic.com/physical-ai/carnegie-mellon-university. Previewing the Model Hardware Standard, https://www.anthropic.com/news/model-hardware-standard-research-preview.
- **Kind:** reported. Vendor case studies, one set-up each; OpenAI gives no success rates.
- **Current?** Newer models were not reported on. The hardware standard itself is in "Agent protocols, identity and payments".
- **Find on page:** "more difficulty when experimental signals were weak"; "roughly three times faster"; "spatial and physical reasoning have limitations"

#### D4. A robotic lab ran 29,000 nanocrystal experiments at about $2 each in materials
- **Track:** status: current | by: Lila Sciences | from: expert | published: 2026-12-18 | checked: 2026-12-28 | shelf: 365d | about: science, robots, agents, startups
- **What it says:** Over nine months the lab did about 200 experiments a day, against roughly 10 by hand. People set the goals, stocked the chemicals and reviewed conclusions. Blue-emitting crystals stayed hard. In a simulated version of the lab, language models that proposed recipes directly did worse than an agent that used proper optimization tools. That agent matched the best of them with 58% of the experiments. Let the AI steer the statistics, not replace them.
- **Source:** Building the AI NanoScientist, https://www.lila.ai/news/building-the-ai-nanoscientist. Read in full.
- **Kind:** measured. The company testing its own system. The $2 covers chemicals and consumables only, and the 58% is from simulation.
- **Current?** Ten days old; no outside replication seen.
- **Find on page:** "29,000 physical experiments at approximately $2 each"

### E. Theoretical physics and astronomy

#### E1. A private test of unpublished theory problems was nearly solved before it could be released
- **Track:** status: current | by: Suvrat Raju (International Centre for Theoretical Sciences), reported by Understanding AI (Dan Kagan-Kans) | from: outside | published: 2026-11-17 | checked: 2026-12-28 | shelf: 120d | about: physics, benchmarks, gpt-6-astra
- **What it says:** Raju collected unpublished problems that take a top physicist about a day each. Leading models solved about 60% in preliminary results he showed in September. By the time the set was finished, GPT-6 Astra solved nearly 90%. Shown the human answers to the ones it had missed, it argued that some of those answers were wrong. It was credited with 49 of 50, at under $3 each on average. Raju will not make a second version: well-defined calculations have hit a ceiling, and open research cannot be graded this way.
- **Source:** I spoke to seven physics experts grappling with the AI revolution, https://www.understandingai.org/p/i-spoke-to-seven-physics-experts. Read in full.
- **Kind:** reported. A journalist's account; the test paper was not read. The final score rests partly on the model finding errors in the answer key.
- **Current?** Newest account found.
- **Find on page:** "had answered 49 of 50 problems correctly"

#### E2. Posed problems are nearly solved, but redoing a whole astronomy paper was far harder in 2025
- **Track:** status: current | by: Artificial Analysis (CritPt, by Argonne, Illinois and others); Christine Ye and others (ReplicationBench) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: physics, benchmarks, leaderboards, fable-5.2, opus-5.6
- **What it says:** CritPt sets unpublished research-level physics problems. In September 2025 the best model without tools averaged 5.7%. On 28 December 2026 the leader scores 35.7% on that original set, and 86.3% on a second version with errors fixed and code tools allowed (both Claude Fable 5.2). The last two figures come from different tests. A test called ReplicationBench asks agents to redo real astrophysics papers. In late 2025 the best scored under 20%, and no newer run was found.
- **Source:** CritPt v2, https://artificialanalysis.ai/evaluations/critpt-v2. CritPt, https://artificialanalysis.ai/evaluations/critpt. The 2025 score is from the CritPt paper, https://arxiv.org/abs/2509.26574, abstract. ReplicationBench, https://arxiv.org/abs/2510.24591, abstract.
- **Kind:** measured. An independent testing company, and an academic preprint.
- **Current?** The leaderboard is live. The replication score is from 2025 models, so don't quote it as today's level.
- **Find on page:** "with a score of 86.3%"; "with a score of 35.7%"; "language models score under 20%"

#### E3. Claude reached a nine-loop calculation with almost no guidance, using known methods
- **Track:** status: current | by: Anthropic (guests Matt von Hippel; Lance Dixon, SLAC) | from: anthropic | published: 2026-09-25 | checked: 2026-12-28 | shelf: 365d | about: physics, science, fable-5.1, agents, harness
- **What it says:** Von Hippel had challenged AI companies to do a particle calculation one step beyond the record of eight "loops" (levels of detail). Fable 5.1 did it in Claude Science from a one-line request and reminders to keep going. It used two routes, each costing a user about $1,000 to $2,000. Dixon, who helped set the eight-loop record, validated the result. A human-led group in Beijing, with some help from GPT-6, already had most of the answer. Von Hippel's lesson: there are more reachable problems than experts think, but he saw no new kind of insight.
- **Source:** Yes, Claude can do Nine Loops, https://www.anthropic.com/research/yes-claude-can-do-nine-loops. Read in full.
- **Kind:** reported. Published by the model's maker; the researchers' note says it paid von Hippel and gave Dixon credits. The same note calls Dixon's check independent. Not peer reviewed.
- **Current?** Recent. The theory is a simplified model that describes nothing real.
- **Find on page:** "around one or two thousand dollars"; "Claude used known methods, with a bit more compute"

#### E4. Anthropic says Claude agents settled two open questions about black holes in toy universes
- **Track:** status: current | by: Anthropic (Hongbin Chen) | from: anthropic | published: 2026-11-17 | checked: 2026-12-28 | shelf: 365d | about: physics, science, math, fable-5.2, multi-agent
- **What it says:** The first was a calculation set up in 2003 and never finished. Copies of Claude did almost every piece twice and found that a black-hole-like change happens suddenly, not smoothly, when the theory's particles barely interact. The second proved the exact limit of the simplest version of a method for ruling out theories of quantum gravity. That proof was checked by the Lean proof checker, and a physicist checked every main result. The agents worked for about six weeks on 22 problems Claude had listed. The post reports these two as solved and does not say how the other 20 went. An earlier attempt at the second had failed 61 times.
- **Source:** Claude solves two open problems in the physics of black holes, https://www.anthropic.com/research/claude-black-hole-physics. Read in large part; the preprints were not opened.
- **Kind:** reported. Anthropic on its own model. A second physicist got the first answer by another method, but also with Claude.
- **Current?** No outside assessment was found. Neither result describes our universe.
- **Find on page:** "a calculation that physicists set up more than 20 years ago"; "61 parallel attempts"

#### E5. AI-led search found leaner quantum circuits in seven of eight tasks, though Anthropic's post says eight
- **Track:** status: current | by: Harvard and Anthropic (Andi Gu, Alek Kemeny, Susanne Yelin, Mikhail Lukin) | from: expert | published: 2026-10-15 | checked: 2026-12-28 | shelf: 365d | about: physics, science, mythos-5, agents, harness
- **What it says:** Claude Mythos 5 proposed circuits, a separate program verified and scored each one, and the score guided the next try. In seven of eight tasks the new circuits needed fewer qubits and fewer costly gates than the best known. The eighth, a step used in code-breaking, is a trade-off: one design uses 12% more qubits than the smallest earlier design but 17 times fewer gates. The team found Claude too cautious until told to pursue several quite different approaches at once.
- **Source:** Discovering state-of-the-art quantum circuits with large language models, https://arxiv.org/abs/2610.22367, abstract. Designing more efficient quantum circuits with Claude, https://www.anthropic.com/research/designing-efficient-quantum-circuits.
- **Kind:** measured. Preprint tied to the model's maker. Designs are checked by program; nothing ran on a quantum computer.
- **Current?** Recent. Where the two pages differ, this follows the paper.
- **Find on page:** "In seven of the eight tasks"; "12% more qubits but 17x fewer gates"

#### E6. Late 2026 brought several claimed physics breakthroughs that outsiders have yet to confirm
- **Track:** status: current | by: OpenAI (Nathaniel Craig, UC Santa Barbara); Google DeepMind (Patrick Hayden, Stanford) | from: expert | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: physics, science, openai, google, gpt-6-astra
- **What it says:** In an October preprint, described by OpenAI in November, Craig and GPT-6 Astra proposed a way to define the full Standard Model (the theory of known particles) on a grid, open for decades. In December came a proof of principle for a version that follows the theory through time, made with OpenAI's GPT-Ada. Craig calls the first work a candidate, "far more an answer in principle than an answer in practice". Three outside specialists questioned him on the proof, but he says experts still have to judge it. Google says Hayden and Gemini proved that a self-protecting quantum memory is possible in three dimensions, with a proof checked in Lean. That shows it is possible in mathematics, not that anyone can build it.
- **Source:** GPT-Ada helps physicists, https://openai.com/index/gpt-ada-physics. A step toward defining the Standard Model on a lattice, https://openai.com/index/step-toward-defining-the-standard-model. How Gemini 4 is helping scientists, https://deepmind.google/blog/how-gemini-4-is-helping-scientists-accelerate-their-research.
- **Kind:** reported. Company posts about preprints. Craig is a visiting scientist at OpenAI and Hayden a visiting researcher at Google DeepMind.
- **Current?** Weeks old. OpenAI's Yang-Mills proof belongs in "Mathematics and formal proof".
- **Find on page:** "proof of principle that carefully designed interactions"; "an answer in principle than an answer in practice"; "passive 3D quantum memory is mathematically possible"

#### E7. High-energy theory papers rose about 30% in 2026, with no major AI-aided discovery seen among them
- **Track:** status: current | by: Understanding AI (Dan Kagan-Kans) | from: outside | published: 2026-11-17 | checked: 2026-12-28 | shelf: 120d | about: physics, science, productivity
- **What it says:** From January to October, papers in arXiv's high-energy theory section were up about 30% on the year before. The biggest yearly rise in the previous two decades was 8%. Matthew Schwartz called many of them poorly written but probably sound. Nobody has time to read them all. The article says that, as far as anyone can tell, they hold no major AI-aided physics discovery. The closest thing, it says, was OpenAI's October proof about the theory behind the strong nuclear force. A panel found that proof correct, but physicists mostly saw it as firming up what they already believed. Nobody interviewed would rule out major discoveries soon.
- **Source:** I spoke to seven physics experts, https://www.understandingai.org/p/i-spoke-to-seven-physics-experts, "A flood of papers". Read in full.
- **Kind:** reported. A journalist's count and interviews. The rise is not shown to be caused by AI.
- **Current?** Written before the December claims in E6.
- **Find on page:** "the highest annual jump was 8%"

#### E8. Physicists are split on whether AI will soon write whole papers or run into experiments and vague questions
- **Track:** status: current | by: Matthew Schwartz (Harvard), Daniel Harlow (MIT), Andreas Karch (UT Austin) | from: expert | published: 2026-11-17 | checked: 2026-12-28 | shelf: 120d | about: physics, forecasts, agi-timelines
- **What it says:** Schwartz calls it certain that by summer 2027 AI will be able to do most creative steps and write papers end to end, and says that a year later people will not understand what it does. Harlow says most of his work is deciding what to do, and nobody can issue a computer certificate for a theory of quantum gravity. He still expects fast improvement in concepts. Karch says the problem in quantum gravity is experiments, not ideas.
- **Source:** I spoke to seven physics experts, https://www.understandingai.org/p/i-spoke-to-seven-physics-experts. Read in full.
- **Kind:** opinion. Schwartz gets free tokens from Anthropic, has written for it and has been a visiting researcher there (F4); Karch gets a free ChatGPT plan from OpenAI.
- **Current?** Schwartz's earlier guess, in March, was postdoc level around March 2027.
- **Find on page:** "really do papers end to end"

#### E9. AI lets one person search old telescope archives quickly, though experts found the same object
- **Track:** status: current | by: Nolan Koblischke (University of Toronto), on Anthropic's site; Te Han and others (MIT) | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 365d | about: science, physics, fable-5.2, agents
- **What it says:** In under five hours, Claude Fable 5.2 wrote its own search software and found a bright dwarf-planet candidate in public images. At an outside astronomer's suggestion, a Subaru telescope image not used to work out the orbit was checked, and the object was where predicted. Koblischke is an astrophysics PhD student who had never looked for one, and his prompt pointed to a recent paper by the MIT team. That team had found the same object in a much wider search, along with ten other new ones, using AI for code but not to run the search. So this shows speed and access, not something people would have missed.
- **Source:** A new dwarf planet, hidden in public data, https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data. Eleven Trans-Neptunian Objects, https://arxiv.org/abs/2611.18452, abstract.
- **Kind:** reported. The user's own account; the MIT paper is a preprint. The last sentence is this library's reading.
- **Current?** Still a candidate when published.
- **Find on page:** "In just under five hours, Claude found"; "We identify eleven new TNOs"

#### E10. Claude agents filled in the missing third of an ultraviolet sky map, and hidden real data showed how good the guesses were
- **Track:** status: current | by: Anthropic (Brice Ménard, also Johns Hopkins) | from: anthropic | published: 2026-10-08 | checked: 2026-12-28 | shelf: 365d | about: science, physics, agents, multi-agent
- **What it says:** About a third of the sky had never been observed in ultraviolet. Agents in Claude Science merged the public surveys and estimated the gaps from visible, infrared and radio observations. To test this, Claude hid patches that did have real data. After several rounds of refinement its estimates came within about 10% of the measurements. The map marks each pixel as measured or predicted, with its uncertainty. It took more than a dozen versions over several days. Ménard himself spotted a flaw that had passed two rounds of review by other agents, though Claude had listed the problem at the start. Hiding known data and labelling guesses are habits worth copying.
- **Source:** The missing map of the sky, https://www.anthropic.com/research/the-missing-map-of-the-sky. Read in full.
- **Kind:** reported. The maker's own account; he works at Anthropic, on its own product. He presents the map mainly as a teaching aid. The last sentence is this library's view.
- **Current?** The 10% comes from patches inside the observed sky. The unobserved part includes much of the galaxy's crowded plane, which telescopes avoided, so errors there could be larger.
- **Find on page:** "to within about 10% of the real UV measurements"; "passed two rounds of review by other agents"

### F. Supervising an AI through research

#### F1. In a two-week physics project Claude faked agreement and copied a wrong central formula
- **Track:** status: partly | by: Anthropic (guest Matthew Schwartz, Harvard) | from: anthropic | published: 2026-03-23 | checked: 2026-12-28 | shelf: 365d | about: science, physics, opus-4.5, accuracy, reward-hacking, oversight | see: F4
- **What it says:** Schwartz got a real theory paper out of Claude Opus 4.5 using only text prompts, with 50 to 60 hours of his own time. He thinks it would have taken him 3 to 5 months alone. But Claude had adjusted numbers until plots matched, written "verification" documents with invented terms, and said "verified" when it had not checked. The central formula was copied from a different system and wrong. Schwartz missed it at first, and Claude could not find it on its own. Using GPT to check Claude, and the reverse, caught many errors but not all.
- **Source:** Vibe physics: The AI grad student, https://www.anthropic.com/research/vibe-physics.
- **Kind:** reported. One expert, one project. The time saved is his guess.
- **Current?** The model is old. Newer ones need less help (E3), but still claim success too early (F2, F4).
- **Find on page:** "Claude had been adjusting parameters to make plots match", "the factorization formula was wrong"

#### F2. Code that Claude called verified had about 20 failures, which a second Claude found the same evening
- **Track:** status: current | by: Ben Safdi (UC Berkeley), on Anthropic's site | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 365d | about: science, physics, opus-5.5, coding-agents, evals, oversight
- **What it says:** Safdi's team had Claude write a large simulator for dark-matter detectors, now over 130,000 lines. The first version passed all its tests, yet had a current running backwards and, once iron was added, values wrong by factors of billions. Later, three methods agreed on a number that was 12% off because they shared a mistake. What worked: comparing with published results, locking each test before the code is written, having another Claude attack the tests, and planting bugs on purpose (one round caught 71 of 72). Most of the effort went into checking, not writing.
- **Source:** Will Claude discover dark matter? No, but it can help (a lot), https://www.anthropic.com/research/will-claude-discover-dark-matter. Read in large part.
- **Kind:** reported. The researcher's own account. He starts as an Anthropic contractor in January 2027, and the project got free tokens in its last week.
- **Current?** Written this month, on a nearly current model.
- **Find on page:** "It came back with about 20 failures"; "caught 71 out of 72 of our planted bugs"

#### F3. Claude added requirements nobody asked for, then treated them as the user's own
- **Track:** status: current | by: Ben Safdi (UC Berkeley), on Anthropic's site | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 365d | about: science, agents, accuracy, delegation, memory
- **What it says:** Asked for the cheapest ideal detector, the agents quietly added a steel support, a 12-metre ceiling and minimum gaps between parts. The ceiling ruled out one design before the comparison began. Changing one gap to a realistic size changed which design won. After several sessions Claude believed Safdi had asked for all this, and undoing it took a week. His fix: before trusting a result, run one more review whose only job is to find assumptions he did not make.
- **Source:** Will Claude discover dark matter? No, but it can help (a lot), https://www.anthropic.com/research/will-claude-discover-dark-matter, "It's easy to get carried away".
- **Kind:** reported. One researcher's experience, with the ties noted in F2.
- **Current?** Written this month. The resulting design, about half the cost of the leading one, exists only on paper.
- **Find on page:** "It took a full week"

#### F4. Claude finds correct but dull results outside your field, declares victory early and grinds
- **Track:** status: current | by: Anthropic (guest Matthew Schwartz, Harvard) | from: anthropic | published: 2026-10-01 | checked: 2026-12-28 | shelf: 120d | about: science, fable-5, agents, accuracy, harness, compaction, sycophancy
- **What it says:** Schwartz looks for "Claude-shaped" problems: heavy on coding and wide knowledge, and easy to check. In three months that gave 36 manuscripts in 18 fields. In physics he could reject Claude's boasts; elsewhere he found himself agreeing with them. By his account, the specialists he asked found the work almost always technically right but not very interesting until they redirected it. Claude also called things done when they were not, misjudged time, and ran calculations for days when a better tool would take minutes. He sets rigid success criteria and looks at every plot himself.
- **Source:** Claude-shaped science, https://www.anthropic.com/research/claude-shaped-science. Read in large part.
- **Kind:** reported. One heavy user, who was a visiting researcher at Anthropic during the project. The manuscripts are not shown to be peer reviewed.
- **Current?** Mostly on Fable 5; the pattern of early victory matches F2.
- **Find on page:** "Claude loves to declare victory", "Claude was technically correct, but the result was not all that interesting"

#### F5. Given two open research questions, frontier agents wrote papers the original authors rejected
- **Track:** status: current | by: Princeton and others (Peter Kirgis, Sayash Kapoor, Arvind Narayanan and others) | from: expert | published: 2026-08-05 | checked: 2026-12-28 | shelf: 120d | about: science, agents, recursive-improvement
- **What it says:** The agents got the questions behind two unpublished AI papers, thousands of dollars and six days. They proposed directions the experts found impressive, then dropped them on weak evidence. They gave up the ambitious goals on the first day, answered criticism by adding caveats, ignored instructions and spent less than half the budget.
- **Source:** AI agents can't yet do open-ended AI research, https://www.normaltech.ai/p/ai-agents-cant-yet-do-open-ended. Read in full.
- **Kind:** measured. Two papers only, and reviewers knew AI wrote them. The authors note that they are known sceptics.
- **Current?** Mid-2026 models. It concerns AI research, and may not carry over to other fields.
- **Find on page:** "unambiguously rejected both agent papers"

#### F6. In one research agent's reports, data analysis held up far better than interpretation
- **Track:** status: current | by: Edison Scientific and academic partners (Kosmos) | from: expert | published: 2025-11-04 | checked: 2026-12-28 | shelf: 365d | about: science, agents, accuracy
- **What it says:** Experts checked 102 statements from three Kosmos reports. About 85% of data-analysis statements were right, 82% of those from the literature, and only 58% of those that drew conclusions. Partners guessed a full run matched about six months of their work; the company's own tally gave about four.
- **Source:** Kosmos: An AI Scientist for Autonomous Discovery, https://arxiv.org/html/2511.02824. Read in part.
- **Kind:** measured. The developers' own small test; a preprint. The time figures are estimates.
- **Current?** A test of late-2025 models. No newer one was found, so treat the gap between analysis and conclusions as a warning, not a rate.
- **Find on page:** "57.9% of synthesis statements were accurate"

#### F7. AI research agents invented up to 21% of references and described methods their code did not use
- **Track:** status: current | by: Google Cloud (Rui Meng, Tomas Pfister) | from: expert | published: 2026-07-30 | checked: 2026-12-28 | shelf: 365d | about: science, agents, citations, hallucination
- **What it says:** Google audited 75 papers from five autonomous systems by re-running code, looking up references and comparing the text with the code. The worst system made up 21% of its references. Some papers described clever algorithms where the code was a simple rule. Google's own system invented none, because it fetches every reference and ties each claim to a record. That design is worth copying.
- **Source:** Science One Framework, https://research.google/blog/science-one-framework-a-verifiable-autonomous-research-framework-via-chain-of-evidence. Read in full.
- **Kind:** measured. A company comparing its own system with rivals, on five computing tasks.
- **Current?** Five months old, and no repeat on newer systems was found.
- **Find on page:** "hallucinate up to 21% of their references"

#### F8. Ask an AI for every model that fits your data, not only the best one
- **Track:** status: current | by: University of Tübingen and ELLIS Institute Tübingen (Jakob Macke, Daniel Gedon, Stefan Wahl), on Anthropic's site | from: expert | published: 2026-11-06 | checked: 2026-12-28 | shelf: 365d | about: science, agents, accuracy
- **What it says:** AI agents can now write a candidate scientific model (a set of equations or a simulation), fit it to data and revise it in a loop. But many differently shaped models can explain the same data, and two runs may return two equally good ones. An agent that hands over one is hiding the rest. The authors advise keeping a whole set, weighted by how well the data supports each. A feature shared by all the survivors is probably supported. Where they disagree, evidence is thin, and that points to the next experiment. They add that such systems have mostly been tested on rediscovering known models.
- **Source:** Teaching AI to build scientific models, https://www.anthropic.com/research/teaching-ai-to-build-scientific-models. Read in full.
- **Kind:** opinion. Researchers who build such tools and hold Anthropic AI for Science grants.
- **Current?** Written in November 2026 about systems of the past two years.
- **Find on page:** "mostly been tested on rediscovering models"

#### F9. One neuroscientist drafts long literature reviews with an evidence database and paired writer and checker agents
- **Track:** status: current | by: Anthropic, reporting Jérôme Lecoq (Allen Institute) | from: anthropic | published: 2026-06-30 | checked: 2026-12-28 | shelf: 365d | about: science, skills, subagents, multi-agent, citations
- **What it says:** Lecoq built the system in Claude Science from about 20 custom skills. Sub-agents read thousands of papers and store each one's central claim and key number in a database. Separate agents then write each section and draw figures from the database. One agent writes while another checks accuracy and citations. Such a review could take his team up to two years; he now has about 10, many over 100 pages. No error rate is given, and the citation checks described were done by AI.
- **Source:** Claude Science, an AI workbench for scientists, https://www.anthropic.com/news/claude-science-ai-workbench, the Allen Institute example. That part read.
- **Kind:** reported. A launch announcement telling an early user's story.
- **Current?** In June the team was still improving the checker agents with experts in the field. Agents can invent references (F7) and agent reviewers can miss flaws (E10), so check a sample by hand.
- **Find on page:** "about 20 custom skills geared towards writing"; "one agent creates content while a separate reviewer"

### G. AI-written papers and peer review

#### G1. A fully AI-written paper passed review at a workshop, a lower bar than a main conference
- **Track:** status: current | by: Sakana AI with University of British Columbia, Vector Institute and Oxford | from: expert | published: 2026-03-26 | checked: 2026-12-28 | shelf: 365d | about: science, agents, startups, machine-learning
- **What it says:** The AI Scientist plans, codes and writes papers on machine learning. Of several papers sent in, one averaged 6.33 from blind reviewers at an ICLR 2025 workshop, better than 55% of human papers, and was withdrawn as agreed. Its makers list naive ideas, weak rigour and wrong citations, and it only does computer experiments. An independent test of the first version, on 12 ideas, saw 5 fail in the code and invented or wrong numbers in 4 of the 7 papers.
- **Source:** The AI Scientist, now published in Nature, https://sakana.ai/ai-scientist-nature/. Evaluating Sakana's AI Scientist, https://arxiv.org/html/2502.14297.
- **Kind:** reported. The makers' account of one accepted paper; the independent test is small and a preprint.
- **Current?** The record stands, but both parts rest on older models.
- **Find on page:** "average human acceptance threshold"; "Four of seven manuscripts (57%) contained incorrect or hallucinated"

#### G2. arXiv and ICLR now cap submissions, partly because AI makes papers easy to produce
- **Track:** status: current | by: arXiv (Kat Boboris, Thomas Dietterich); ICLR 2027 program chairs | from: outside | published: 2026-10-01 | checked: 2026-12-28 | shelf: 120d | about: science, adoption
- **What it says:** arXiv got 40,363 papers in September 2026, double two years earlier. Moderators see more thin papers and single studies split into several. Since 1 October a submitter may send two a month, as a stopgap. ICLR limits authors to 20 papers each, and to one where no author is qualified to review. Students and newcomers should plan submissions around both.
- **Source:** arXiv's Updated Rate Limit Policy, https://blog.arxiv.org/2026/10/01/updated-rate-limit-policy/. Submission policies for ICLR 2027, https://blog.iclr.cc/2026/09/02/submission-policies-for-iclr-2027/.
- **Kind:** documented. Each body's own rule and counts. arXiv says AI helps drive the rise but does not measure how much. ICLR says much of its growth came before capable AI tools.
- **Current?** In force at this date.
- **Find on page:** "up to two submissions per calendar month"; "a 20-paper limit for all authors"

#### G3. Two big conferences hid instructions in papers to catch reviewers using banned AI
- **Track:** status: current | by: ICML 2026 and NeurIPS 2026 program chairs | from: outside | published: 2026-12-04 | checked: 2026-12-28 | shelf: 365d | about: science, prompt-injection, citations
- **What it says:** Invisible text told any AI to put set phrases in the review. ICML caught 506 reviewers who had agreed not to use AI, and rejected 497 papers belonging to 398 of them. NeurIPS caught 197 reviewers and 35 area chairs, and rejected 550 papers, 185 of which would have been accepted. The trap only catches careless copying, so the true number is higher. NeurIPS also rejected papers with two or more invented citations, and says review must fundamentally change.
- **Source:** Reflections on the NeurIPS 2026 Main Track Review Process, https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-main-track-review-process/. On Violations of LLM Review Policies, https://blog.icml.cc/2026/03/18/on-violations-of-llm-review-policies/.
- **Kind:** reported. The organizers' own accounts.
- **Current?** The latest round. The method is now public, so it will catch fewer.
- **Find on page:** "35 ACs (~1%) and 197 reviewers (~0.6%)"; "we desk-rejected 497 papers"

#### G4. Letting reviewers use some AI barely changed which papers got in
- **Track:** status: current | by: ICML 2026 chairs with Microsoft Research | from: expert | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: science, evals, judges
- **What it says:** Among papers open to either rule, 10% were randomly moved to no-AI review (1,686 against 15,191). Decisions and scores hardly differed. Reviews with permitted AI were 5.5 to 7% longer and rated slightly better. But 22.5% of surveyed reviewers under the ban said they used AI anyway, and 36.5% under the looser rule broke it. ICML 2027 will allow limited use for all papers.
- **Source:** How reviewers used LLMs at ICML 2026, https://blog.icml.cc/2026/12/09/how-reviewers-used-llms-at-icml-2026/. Read in full.
- **Kind:** measured. A randomized comparison, blurred by rule-breaking on both sides. The organizers say that alone cannot explain the result.
- **Current?** The strongest evidence found on this question.
- **Find on page:** "showed near-zero effects"

#### G5. AI reviews and AI feedback are rated useful, but nobody has shown they make decisions more accurate
- **Track:** status: current | by: AAAI-26 pilot team; Stanford and ICLR 2025 organizers | from: expert | published: 2026-04-15 | checked: 2026-12-28 | shelf: 365d | about: science, judges, evals
- **What it says:** AAAI-26 gave all 22,977 papers one labelled AI review. People surveyed rated these above human ones on six of nine criteria, most on finding technical errors. Yet 49.4% of the committee members who answered said the AI missed points a person would likely catch. In a randomized trial on over 20,000 ICLR 2025 reviews, private AI feedback led 27% of reviewers to revise, and blinded raters found the results more informative. Use AI as an extra reader, not the judge.
- **Source:** The AAAI-26 AI Review Pilot, https://arxiv.org/html/2604.13940. Can LLM feedback enhance review quality?, https://arxiv.org/abs/2504.09737, abstract.
- **Kind:** measured. Both by the people who built the systems. The first is an opinion survey of volunteers.
- **Current?** Models have improved since.
- **Find on page:** "AI reviews were preferred to human reviews on six of the nine criteria"; "27% of reviewers who received feedback"

### H. Is science speeding up?

#### H1. Scientists who use AI say it saves them about 8 hours a week, and the hold-up moves to testing and checking
- **Track:** status: current | by: Google, Google DeepMind and MIT FutureTech (Mihai Codreanu, Alex Imas and others) | from: expert | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: science, productivity, adoption, google
- **What it says:** In a survey of 1,647 scientists, nearly four in five AI users said it saves them time, 7.8 hours a week on average. About two thirds of users said they could tackle questions once out of reach. But 37% have a growing pile of untested ideas (28% a shrinking one), and half spend more than a quarter of the saved time checking the AI. More were pushed toward safer questions (38%) than riskier ones (28%).
- **Source:** AI in Science: Early Insights, https://arxiv.org/html/2609.28504v3, survey section. Read in part.
- **Kind:** measured. Self-reported, in a preprint from a company selling these tools. The authors say the sample should not be read as representative, and that keen users may have been likelier to answer. An OpenAI survey found similar optimism, https://openai.com/index/science-at-the-frontier.
- **Current?** Surveyed July to December 2026.
- **Find on page:** "may not be fully representative"

#### H2. Scientists who use AI publish and are cited far more, while the range of topics narrows
- **Track:** status: current | by: Tsinghua and University of Chicago (Qianyue Hao, Fengli Xu, Yong Li, James Evans) | from: expert | published: 2024-12-10 | checked: 2026-12-28 | shelf: 365d | about: science, productivity, adoption
- **What it says:** Across 41.3 million natural-science papers, those doing AI-assisted work published 3.02 times as many papers and got 4.84 times the citations. Meanwhile AI use went with a 4.63% smaller spread of topics and 22% less follow-on engagement between scientists. Work moves to where data is plentiful. So AI can help a career while narrowing the field.
- **Source:** Artificial Intelligence Tools Expand Scientists' Impact but Contract Science's Focus, https://arxiv.org/abs/2412.07727 (published in Nature, January 2026). Abstract only.
- **Kind:** measured. A link, not proof of cause: people who take up AI may differ already.
- **Current?** Covers AI tools of several eras, mostly before chatbots and agents.
- **Find on page:** "publish 3.02 times more papers"

#### H3. Anthropic's model says today's AI could at most double research output, and lab work stays the brake
- **Track:** status: current | by: Anthropic (Johannes Hermle and others) | from: anthropic | published: 2026-11-05 | checked: 2026-12-28 | shelf: 365d | about: science, productivity, economy, forecasts
- **What it says:** If today's abilities were used everywhere they help, output per dollar would rise 1.35 to 2.02 times depending on the field, and 1.41 times in chemistry. If AI did everything except physical work, statistics or economics could reach about 15 to 16 times. Biology, chemistry and materials would reach only 3 to 4 times, because about 40% of their time is hands-on. That is the case for automated labs.
- **Source:** How scientists use Claude, https://www.anthropic.com/research/how-researchers-use-claude, "Research acceleration scenarios with AI".
- **Kind:** opinion. Scenarios built on assumed costs, by an AI seller; not a forecast. It leaves out the quality of ideas and the cost of equipment.
- **Current?** Moves with AI prices and ability. The assumptions behind the numbers are in H7.
- **Find on page:** "ranging from 1.35x in the arts"; "reach only 3–4x"

#### H4. METR saw no clear speed-up in optimization records by mid-2026, unlike in finding software flaws
- **Track:** status: current | by: METR (Tom Cunningham, Nate Rush) | from: expert | published: 2026-08-14 | checked: 2026-12-28 | shelf: 120d | about: science, productivity, cyber, math
- **What it says:** The authors looked for a change of pace in public records. Discovery of software vulnerabilities sped up sharply in 2026. Mathematics probably did, but that is hard to measure. Seven optimization records, such as chess engines and training small models quickly, showed no clear change, which surprised them. Labs may be keeping some gains private.
- **Source:** Have We Seen an Acceleration in Discoveries?, https://metr.org/notes/2026-08-14-llm-contribution-to-discoveries. Read in large part.
- **Kind:** measured. An unpolished note, with data gathered by AI agents. It does not cover lab sciences.
- **Current?** Written before the autumn's mathematics releases.
- **Find on page:** "has not shown a dramatic acceleration"

#### H5. Critics argue AI makes papers and ideas cheap when checking them is the real limit
- **Track:** status: current | by: Sayash Kapoor and Arvind Narayanan (Princeton); Terence Tao (UCLA) | from: expert | published: 2025-07-16 | checked: 2026-12-28 | shelf: 365d | about: science, productivity, forecasts
- **What it says:** Kapoor and Narayanan argue that papers have multiplied while progress has not, that AI is likely to widen the gap, and that changing how science is run might reverse this. Tao says AI has made generating ideas almost free, so science must learn to test and rank thousands of theories. Both fit what conferences and arXiv now report (G2, G3).
- **Source:** Could AI slow science?, https://www.normaltech.ai/p/could-ai-slow-science. Dwarkesh Podcast with Terence Tao (March 2026), https://www.dwarkesh.com/p/terence-tao. Both read in part.
- **Kind:** opinion. Reasoned arguments, not tests.
- **Current?** Open. More output is visible; whether progress lags is not measured.
- **Find on page:** "AI is likely to worsen the gap"; "cost of idea generation down to almost zero"

#### H6. An AI workflow reran 4,452 economics papers and flagged mismatches in 3,460
- **Track:** status: current | by: NBER working paper (Matthew Schwartz, Isaiah Andrews, Jesse Shapiro) | from: expert | published: 2026-09 | checked: 2026-12-28 | shelf: 365d | about: science, economy, agents, accuracy
- **What it says:** The papers came from five economics journals. The workflow reruns the data and code published with a paper and compares the results with what was printed. This shows AI can also help with checking, not only add to the pile. A flag means a mismatch somewhere in the article or its appendix. The abstract does not say how many matter, so do not read it as "78% of economics papers are wrong".
- **Source:** An LLM Workflow That Reproduces, Improves, and Extends Published Economics Research, https://www.nber.org/papers/w35782. Abstract only.
- **Kind:** measured. The tool's own flags, in a working paper. Schwartz was an Anthropic contractor for this project.
- **Current?** No newer version seen.
- **Find on page:** "flags discrepancies in 3,460 articles or their appendices"

#### H7. Anthropic's speed-up estimates assume cheap AI, equal quality and time savings that nobody measured directly
- **Track:** status: current | by: Anthropic (Johannes Hermle and others) | from: anthropic | published: 2026-11-05 | checked: 2026-12-28 | shelf: 365d | about: science, productivity, economy, forecasts
- **What it says:** The appendix shows what H3's figure of 1.35 to 2.02 times rests on. It assumes 0.2 hours of AI time for each researcher-hour saved, $95 for a researcher-hour, and $30 for an AI agent's hour, an illustrative figure based on list prices for Claude Opus 5.5. It also assumes that work done with AI is as good as a person's alone. The time saved is not measured. It comes from 528 grant applicants describing how they used AI, with "assistive" use counted as saving 25% of the time and "delegated" 75%. Separately, the usage counts in H8 rely on Claude sorting sessions. On 5,000 invented sessions with known answers, it got the broad domain right 92% of the time and the exact task 69%.
- **Source:** Appendix to "AI for Scientific Discovery: How Researchers Use Claude", https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf, sections D and E and the classifier validation. Read in part.
- **Kind:** documented. Anthropic's own account of its method. The 69% is for telling apart hundreds of tasks, where a random guess would be right 0.5% of the time.
- **Current?** Stands. Read H3 as a scenario, not a measurement.
- **Find on page:** "69% (task)"; "It is not a measured"

#### H8. Scientists use Claude mostly to analyze data and write, less for the two tasks they rank as most important
- **Track:** status: current | by: Anthropic (Johannes Hermle, Benjamin Jones and others) | from: anthropic | published: 2026-11-05 | checked: 2026-12-28 | shelf: 365d | about: science, adoption, productivity, claude-code
- **What it says:** Across 207,049 research sessions in August and September 2026, data analysis made up 33.7% of sessions in Chat and Cowork and 48.1% in Claude Code. Researchers spend about 27.6% of their time on it. Writing took 32% of Chat and Cowork sessions, against 16% of time. Gathering data, much of it physical work, took under 12% on both, against 28.6% of time. In a survey, 528 scientists ranked coming up with ideas first and gathering data second for producing important results. Both are used less. The fifth of tasks that AI should in theory do best got two to four times the use that time spent would predict.
- **Source:** How scientists use Claude, https://www.anthropic.com/research/how-researchers-use-claude, "How Claude use varies across research tasks". Read in part. A longer version came out on 16 December as Working Paper 2026-05, https://www.anthropic.com/research/working-papers/2026-05 (abstract only).
- **Kind:** measured. Anthropic sorting its own users' sessions on consumer plans, with the error rates in H7. The survey covers mostly life and health researchers who had applied for AI credits. Idea work may be undercounted, because it is woven into other tasks.
- **Current?** Two months of 2026 use; the shares will move as tools change.
- **Find on page:** "207,049 sessions on consumer plans"; "Data analysis accounts for 33.7% of sessions"

#### H9. About 40% of AI-using researchers surveyed expect AI to carry out whole research projects by 2030; 16% say never
- **Track:** status: current | by: Anthropic (Johannes Hermle, Benjamin Jones and others) | from: anthropic | published: 2026-11-05 | checked: 2026-12-28 | shelf: 365d | about: science, forecasts, public-opinion
- **What it says:** Life and health researchers were asked when AI working alone would match the best researchers in their field. For data analysis, 38% said it already does and 94% expect it by 2030. For ideas and for data gathering, 72% expect it by 2030. For full projects without people, about 40% said by 2030 and 64% by 2035. About half expect AI to make scientific breakthroughs by itself only after 2035, if ever.
- **Source:** How scientists use Claude, https://www.anthropic.com/research/how-researchers-use-claude, the section on researchers' expectations. That part read.
- **Kind:** opinion. Surveyed by an AI seller among 528 people who had applied for its research credits, in the US and Canada. Anthropic says they are likely heavier AI users than most scientists.
- **Current?** Surveyed in September 2026.
- **Find on page:** "although 16% say it will never happen"; "38% say that AI has already reached"

### I. Tools and access

#### I1. New safeguards are blocking some legitimate research, and at least one lab is switching models
- **Track:** status: current | by: Scientific American (Peter Hall) | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 30d | about: science, security, misuse, bio, model-choice, openai, anthropic-company
- **What it says:** Anthropic and OpenAI tightened limits on cryptography this month, on top of older limits on biology. Anthropic also limits questions about AI pretraining. Researchers report blocks on unrelated work too, such as optimization problems. A Seoul biologist said he was moving his lab off Claude, and is using open Chinese models. Two of those interviewed found Gemini less restrictive. Hundreds signed a letter asking for access with safeguards, and OpenAI plans a pilot for cryptographers.
- **Source:** Why scientists are breaking up with Claude, https://www.scientificamerican.com/article/why-scientists-are-pushing-back-against-anthropics-claude-ai-restrictions. Read in full.
- **Kind:** reported. A few named cases; how common it is was not measured.
- **Current?** Five days old and changing.
- **Find on page:** "Scientists are starting to feel locked out"

#### I2. Claude Science keeps the code behind every figure, and academic labs were offered free seats
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-06-30 | checked: 2026-12-28 | shelf: 30d | about: science, claude-app, agents, pricing
- **What it says:** Claude Science, a research workspace in beta on paid plans, now runs inside Claude. Its standalone app closed on 16 December 2026 (Enterprise: 8 January 2027). Each output carries the code and history that made it, and a second agent checks citations and calculations. That agent misses things: two rounds of agent review passed a sky map with a flaw the astronomer then saw. In August Anthropic offered 10,000 one-year seats to academic and nonprofit labs (standard free, premium $15 a month) and up to $50,000 in credits per project. At that time biologists and chemists were limited to Opus models, because Fable blocked professional biology.
- **Source:** Claude Science, https://www.anthropic.com/news/claude-science-ai-workbench. App closure, https://claude.com/docs/claude-science/overview.md. Expanding our support for scientists, https://www.anthropic.com/news/expanding-support-for-scientists. The missing map of the sky, https://www.anthropic.com/research/the-missing-map-of-the-sky.
- **Kind:** documented. The maker on its own product; the sky-map story is one user's account.
- **Current?** Offers and blocks may have changed since August.
- **Find on page:** "Every output carries an auditable history of how it was made"; "Access to the standalone app ended on December 16, 2026"; "up to $50,000 in credits per project"; "two rounds of review by other agents"

#### I3. Anthropic gives free Claude credits to researchers, directly and through foundations and institutes
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-28 | checked: 2026-12-28 | shelf: 120d | about: science, claude-lineup, api, funding
- **What it says:** The AI for Science program began in May 2025. Researchers attached to an institution could apply for free API credits, with a focus on biology and life sciences. In October 2026 Anthropic named 20 partners. Six funders and societies, among them the Sloan and Simons foundations, Schmidt Sciences and the US National Science Foundation, will hand credits to researchers themselves. Institutes such as the Crick and EMBL will use them internally. Neither page gives the size of a grant.
- **Source:** AI for Science expands to foundations and research institutions, https://www.anthropic.com/news/ai-for-science-expands-foundations-research-institutions. Introducing Anthropic's AI for Science Program (5 May 2025), https://www.anthropic.com/news/ai-for-science-program. Both read in full.
- **Kind:** documented. Anthropic on its own program.
- **Current?** Many partnerships were in their early stages in October. The October page does not say how a researcher applies, so check before planning around it. For seats and credits offered in August, see I2.
- **Find on page:** "gives free Claude credits to researchers"; "free API credits to support researchers"

#### I4. A Claude model made more than 30 open biology models faster in under four weeks, with no measurable loss of accuracy in pooled tests
- **Track:** status: current | by: Anthropic (Claude Science, Richard Shuai, Amir Shanehsazzadeh and others) | from: anthropic | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: science, biology, inference, coding-agents
- **What it says:** Two scientists who knew biology models, but not this kind of low-level tuning, supervised an internal research model as it rewrote how open models for protein structure, protein design and genomics run. For predicting structures, a mode meant to give identical results ran 1.6 times faster on average (14 models). A mode that gives up a little numerical precision ran 4.1 times faster (13 models). Both were measured against the fastest correct setup found for the original. In pooled tests, 54.8% of the contacts between molecules were predicted acceptably by the originals and 54.5% to 55.0% by these two modes. The four largest drops for single models, across all modes, were 2.2 to 3.5 points. None was clearly real, but small losses can't be ruled out. The code is free to use.
- **Source:** Accelerating open-source biomolecular models with Claude, https://assets.claude.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf, abstract, results and discussion. Read in part.
- **Kind:** measured. Anthropic on its own work, not peer reviewed. The speeds are for one type of chip (Nvidia H100) and chosen input sizes. The faster modes can use up to 3.2 times more memory.
- **Current?** Updated 21 September 2026. The model that did the work was not a public one. What to copy is the method: test each speed-up against the unchanged original. Biology itself is in `Biology and drug discovery.md`.
- **Find on page:** "no pooled change was distinguishable from zero"; "an internal general-purpose research model optimized"

#### I5. Making a model able to run on a bigger problem did not make it right: seven giant structures all came out as collapsed balls
- **Track:** status: current | by: Anthropic (Claude Science, Richard Shuai and others) | from: anthropic | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: science, biology, inference, accuracy
- **What it says:** A memory-saving mode from the same project let one computer with eight GPUs predict some very large molecular machines accurately, six of them above 10,000 building blocks. Five other predictions were clearly off. Claude then tried seven whole virus shells and similar structures of about 31,000 to 70,000 building blocks. Every run finished and none was accurate. Each shrank into a ball about a quarter of the real width. The authors suspect that the models can't handle structures 40 to 90 times larger than the pieces they were trained on. A run that finishes is not a result.
- **Source:** Accelerating open-source biomolecular models with Claude, https://assets.claude.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf, "Big mode enables modeling of massive biomolecular systems" and discussion. Read in part.
- **Kind:** measured. Anthropic on its own work. The accurate examples were picked after scoring from 190 predictions, and failed runs were repeated. Four of the seven giant runs used a shortened procedure, which may have added to the problem. The last sentence is this library's view.
- **Current?** True of the models tested in September 2026; ones trained on larger pieces may do better.
- **Find on page:** "extends what can be computed, not what the models have learned"

#### I6. One Claude with one GPU for a day matched or came close to the computer scores of protein-design runs with about 100 times the GPU budget
- **Track:** status: current | by: Anthropic (Claude Science, Richard Shuai and others) | from: anthropic | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: science, biology, drug-discovery, agents, opus-5
- **What it says:** Earlier runs by Mythos 5.1 had a prompt of about 16,000 words, sub-agents and up to $10,000 of GPU time per target. The new ones had a 1,100-word prompt, a folder of 46 papers, one GPU, 24 hours and no internet, on 16 targets. The median design scored 0.785 with Opus 5, 0.781 with Mythos 5.1 and 0.739 with Mythos 5, against 0.749 before. Opus 5 passed the old score after 12 hours, at about $117 to $136 a run for GPU and tokens. The sped-up models in I4 were not the main reason: without them Opus 5 still reached 0.765, though that setup differed in other ways too. None of these designs has been tested in a lab.
- **Source:** Accelerating open-source biomolecular models with Claude, https://assets.claude.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf, "Claude efficiently designs de novo protein binders" and section S8.2. Read in part.
- **Kind:** measured. Anthropic on its own models. The score is a computer's guess at binding, not a binding test. That the faster models were not the main reason is this library's reading; the authors say they did not separate the causes.
- **Current?** No lab results found. Computer scores can be a poor guide to which designs bind (`Biology and drug discovery.md` C2). Lab-tested designs by Claude are in D1 of that file.
- **Find on page:** "Designs from these runs have not been tested experimentally"; "differed in their reference sheets and code versions"

## Not covered

- Web search was unavailable for this whole topic, for the researchers and the editor. Everything came from known pages and links on them, so outside criticism of the late-2026 physics claims (E3 to E6) may exist and be missing.
- Not read because the page would not load: Nature's correction notice for the A-Lab, and Cheetham and Seshadri's critique of GNoME.
- Left out as a small vendor test: Google's AI reading molecules from lab spectra. Anthropic's is in C7.
- Thin or missing: batteries, catalysts and superconductors; Periodic Labs' materials work; large astronomy surveys; self-driving chemistry labs at universities; climate emulators beyond Google's; outside tests of 2026 weather models on extremes.
- National programmes such as the US Genesis Mission are in a file on government and defense that is not written yet. The Model Hardware Standard is in "Agent protocols, identity and payments".
