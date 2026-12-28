# Biology and drug discovery

What AI has done in protein science, genomics and the search for new drugs: predicting and designing proteins, reading and writing DNA, Claude Conjectures and other agent discoveries, and how AI-found drugs are doing in trials. Dangers (weapons, viruses that harm people) are in a file on misuse that is not written yet; doctors, patients and health advice in "Medicine and health care"; other sciences in "AI as a scientist - physics, materials and the lab"; the companies in their own files.

## In short

As of 2026-12-28.

- **The settled achievement is protein shape.** In 2020 AlphaFold 2 predicted the shapes of single proteins to about the width of an atom in a blind test (A1). Its makers shared the 2024 chemistry Nobel. It did not end lab work; it moved the field to harder problems (B8).
- **A prediction is still a hypothesis.** The models usually give one fixed shape, can miss the effect of a single mutation, and do worse on proteins with few known relatives (A3, A4). In the December 2026 blind test the best models from all groups together were well ahead of a plain AlphaFold 3 run on hard targets, though no single method did that well (B1), but the typical first guess at where an antibody grips its target was wrong (B2).
- **Be careful with claims about drug molecules.** Independent researchers find that success mostly comes on cases resembling known ones, and that some popular tests leak answers (B4, B6). Isomorphic Labs says its closed system does much better; no outside test was found (B5).
- **Designing proteins that stick to a target now works often, at least on some targets.** General AI models can run much of the job: in Anthropic's own test, 27% of Claude's designs bound, with at least one success on 14 of 15 targets and no matched comparison with human experts (D1). A later run matched an earlier campaign's computer scores for about $150, with no lab test (D4). Binding is the first step, not a drug. Hit rates from different groups are not comparable, and some are inflated (C5). Computer scores were poor guides in one open contest in 2024, so lab tests decide (C2).
- **AI can write working DNA in small, guided cases.** Sixteen of 285 AI-written genomes of a tiny virus that infects bacteria worked; the paper is now in *Science* (E4). Predicting how an unfamiliar cell type will respond to a genetic change remains far short of repeating the experiment (E7).
- **Claude Conjectures are leads, not discoveries.** Anthropic published several hundred in December 2026. Four early examples have support from its own lab, nobody knows what share will hold up, and biologists are split (F3, F4, F6, F7). Treat the "importance" scores as Claude's rating of how much a claim would matter if true (F5).
- **No good evidence yet that AI makes drugs succeed more often in patients.** Companies' AI-found molecules did well in early safety trials in a 2024 count, but only about average in Phase II, where drugs first have to work (H2). A 2026 expert review called the evidence of clinical impact "disappointingly limited", which it says is missing evidence, not proof of failure (H3). About nine in ten candidates entering trials failed in the 2000s and 2010s (H1).
- **The tests to watch are under way.** Rentosertib, whose target and molecule both came from AI according to its maker, began a Phase III trial, planned for 320 patients, in September 2026. Its earlier results rest on about 10 analysed patients at the top dose (H4, H5). An AI-engineered asthma antibody, against a target already known, started Phase III nine months earlier (H5).
- **When using Claude for biology:** repeat hard analyses, because wins on the hardest problems often do not repeat (G1); fetch data with fixed tools rather than letting the agent improvise (G2); and check most closely where you know least (G3). One biologist reports that ordinary biology requests are blocked unless your organization is verified (F9).

## Where sources disagree

**Are the Claude Conjectures valuable?** Derek Lowe says many are trivial, as does an unnamed Johns Hopkins professor, and a Google DeepMind researcher says science is not short of untested ideas (F6). Michael Eisen compares them to top-notch thesis proposals, and Michael Fischbach calls them ideas worth working on (F7). Both sides are judging how the ideas look. Outside labs reporting how many hold up, failures included, would settle it.

**Have models learned how drugs bind, or memorized examples?** A Basel group, one of whom also assessed CASP17, finds success mostly near known structures (B4). Isomorphic says its closed 2026 system more than doubles AlphaFold 3 on the least familiar cases (B5). Both can hold: the Basel work tested older public models. An outside blind test of Isomorphic's system would settle it.

**How good is AI antibody design?** Chai reports a binder for half of 52 targets (C3). A blind contest of 511 antibodies found successes were exceptions that did not carry over between tasks (C4). They measure different things: finding any binder to many targets, against producing strong, manufacturable antibodies to one. A repeat of the blind contest with new models would help.

**Do deep models of cells beat simple averages?** A Heidelberg group says no (E5). Shift Bioscience and Toronto say yes, once the scoring is fixed (E6). Arc's 2026 contest sits between: clear gains over an average, mostly by copying measurements from other cell lines (E7). Agreement on which scores matter, set before the test, is what is missing.

**Do AI-found drugs do better?** The 2024 count reports 80 to 90% success in Phase I, above the past average (H2). The 2026 review and Lowe say Phase II success is where to look. The review finds too little evidence to tell, and Lowe sees no change so far (H3). Larger Phase II and III results will settle it.

## Findings

### A. How AI predicts protein shape

#### A1. In 2020 AlphaFold 2 predicted single proteins to about 1 angstrom in a blind test, where the next best method managed 2.8
- **Track:** status: history | by: Google DeepMind (John Jumper and others) | from: expert | published: 2021-07-15 | checked: 2026-12-28 | shelf: never | about: biology, google, history
- **What it says:** Proteins are chains that fold into shapes, and the shape largely decides what they do. CASP is a blind contest: groups predict structures that labs have solved but not released. In 2020 AlphaFold 2 had a median backbone error of 0.96 angstrom (95% interval 0.85 to 1.16) against 2.8 for the next best; a carbon atom is about 1.4 wide. The model's own confidence score tracked its real accuracy well.
- **Source:** Highly accurate protein structure prediction with AlphaFold, https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/, results. Nobel: https://www.nobelprize.org/prizes/chemistry/2024/press-release/.
- **Kind:** measured. Developers' paper in Nature, on an independently run blind test.
- **Current?** A true record. Hassabis and Jumper shared the 2024 chemistry Nobel with David Baker, who was honoured for protein design.
- **Find on page:** "median backbone accuracy of 0.96"

#### A2. AlphaFold 2 reads which positions change together across a protein's evolutionary relatives, then builds the shape
- **Track:** status: history | by: Google DeepMind (John Jumper and others) | from: expert | published: 2021-07-15 | checked: 2026-12-28 | shelf: never | about: biology, neural-networks, transformers
- **What it says:** The input is the protein's sequence lined up with many related sequences from other organisms. If two positions tend to change together, they are probably close in space. The network keeps one table for the related sequences and one for every pair of positions, passes information between them, then places each part in 3D and repeats on its own output.
- **Source:** Highly accurate protein structure prediction with AlphaFold, https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/, the Evoformer section.
- **Kind:** documented. The developers on their own network.
- **Current?** Describes AlphaFold 2. AlphaFold 3 changed the last stage (A4).
- **Find on page:** "exchange information within the MSA and pair representations"

#### A3. AlphaFold 2 weakens when a protein has few known relatives, and does not show what a single mutation does
- **Track:** status: partly | by: EMBL-EBI; Google DeepMind | from: expert | published: undated | checked: 2026-12-28 | shelf: 365d | about: biology, accuracy | see: A4, B3
- **What it says:** Accuracy drops substantially below about 30 related sequences; beyond about 100, more add little. Used as is, the model is not sensitive to single changes, is weaker on antibodies, gives one still picture, and leaves out drugs, metals and DNA. A confident model is a hypothesis about one state.
- **Source:** Strengths and limitations of AlphaFold 2, https://www.ebi.ac.uk/training/online/courses/alphafold/an-introductory-guide-to-its-strengths-and-limitations/strengths-and-limitations-of-alphafold/; and the AlphaFold paper, https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/.
- **Kind:** documented. EMBL-EBI co-runs the AlphaFold database; the 30-sequence figure is the developers' measurement.
- **Current?** Later models handle drugs and DNA, but proteins without relatives were still a mark of hard targets in December 2026 (B3).
- **Find on page:** "not sensitive to point mutations", "median alignment depth is less than around 30 sequences"

#### A4. AlphaFold 3 added DNA, RNA and drug molecules, but can pick the wrong shape and invent order in floppy regions
- **Track:** status: partly | by: EMBL-EBI; Google DeepMind and Isomorphic Labs | from: expert | published: undated | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, diffusion, hallucination, google | see: B1, B4
- **What it says:** AlphaFold 3 (May 2024) starts from a cloud of atoms and cleans it up step by step, as image generators do. Its makers reported at least 50% better accuracy than earlier methods on proteins with other molecules. Known faults: it draws one drug target in its closed form whether or not a drug is there, sometimes draws false structure in disordered regions (usually flagged by very low confidence), got the handedness of small molecules wrong in 4.4% of one test set, and can overlap atoms.
- **Source:** What AlphaFold 3 struggles with, https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/introducing-alphafold-3/what-alphafold-3-struggles-with/; AlphaFold 3 launch post, https://blog.google/technology/ai/google-deepmind-isomorphic-alphafold-3-ai-model/. Both read in full.
- **Kind:** documented. A public training course drawing on the developers' paper; the 50% figure is the developers' own.
- **Current?** The faults describe AlphaFold 3. It is no longer the best available on hard targets (B1).
- **Find on page:** "predicts the closed conformation for both holo and apo states", "at least a 50% improvement"

### B. Where prediction stood in December 2026

#### B1. On targets chosen to be hard, the best models from all groups did well on 40 of 64 complexes, against 17 for a plain AlphaFold 3 run
- **Track:** status: current | by: CASP17 assessors (Ronan Keegan, STFC, and others) | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 365d | about: biology, benchmarks
- **What it says:** The 2026 blind contest picked targets AlphaFold 3 was expected to struggle with. Counting near-best models from all groups, 40 of 64 complexes and 29 of 39 single-chain units were "easy", against 17 of each for the assessors' AlphaFold 3 run (which covered 63 and 35). The community figure draws on far more models, chosen knowing the answer, so no single method reaches it. Nearly every group still used AlphaFold inside its method. The leading groups could not be told apart. On hard complexes the field's lead over AlphaFold 3 has grown since the 2024 round; for single chains no like-for-like gain was shown.
- **Source:** CASP17: difficult structures, https://predictioncenter.org/casp17/doc/presentations/Day-2/2.01_Ronan_Keegan_1.pdf. Slide text read in full; figures not seen.
- **Kind:** measured. Independent assessors, blind targets; conference slides, not a paper.
- **Current?** The newest round.
- **Find on page:** "community goes well beyond AlphaFold 3"

#### B2. The typical first guess at where an antibody grips its target is wrong, though a usable model often exists in the pile
- **Track:** status: current | by: CASP17 assessors (Dawid Zyla, University of Colorado; Ronan Keegan, STFC) | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, benchmarks
- **What it says:** On a 0 to 1 scale where 0.23 is barely acceptable, the median first-choice model of an antibody-target contact scored about 0.03. For 36 of 42 immune targets at least one group had an acceptable model, but the median first choice was acceptable on only 14. The usual error is a well-built antibody on the wrong patch. Treat one predicted antibody complex as unverified.
- **Source:** Immune complexes in CASP17, https://predictioncenter.org/casp17/doc/presentations/Day-2/2.02_CASP17_immune_complexes_DawidZyla.pdf; and CASP17: difficult structures, https://predictioncenter.org/casp17/doc/presentations/Day-2/2.01_Ronan_Keegan_1.pdf. Slide text of both.
- **Kind:** measured. Independent assessors, blind targets; conference slides.
- **Current?** December 2026. Design tools can still find working antibodies by testing many candidates (C3), which is a different task.
- **Find on page:** "36 / 42 targets with at least one acceptable model", "median first-model DockQ about 0.03"

#### B3. Proteins with no known relatives, unusual assemblies and small fibrils still defeat prediction
- **Track:** status: current | by: CASP17 assessors (Ronan Keegan, STFC, and others) | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 365d | about: biology, benchmarks
- **What it says:** Five of the 9 hard single-chain units had no related sequences, against 4 of 29 easy ones. Four of seven artificial proteins from David Baker's lab were hard for everyone. No group's first model got the right number of copies in a 17-part ring, and three peptide fibrils went unsolved.
- **Source:** CASP17: difficult structures, https://predictioncenter.org/casp17/doc/presentations/Day-2/2.01_Ronan_Keegan_1.pdf. Slide text read in full.
- **Kind:** measured. Independent assessors; small counts.
- **Current?** December 2026.
- **Find on page:** "5 of 9 hard", "The three peptide fibrils were not solved"

#### B4. Two tests that share an author find that predicted drug poses mostly succeed when something similar is already known
- **Track:** status: disputed | by: University of Basel and SIB (Peter Škrinjar, Janani Durairaj, Torsten Schwede); CASP17 ligand assessment | from: expert | published: 2026-12-03 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, biology, benchmarks | see: B5
- **What it says:** A pose is how a molecule sits in a protein. A 2025 study of 2,600 newer structures concluded that four leading models of the AlphaFold 3 generation largely memorize poses from training. The December 2026 contest assessor again found that most successes resemble known structures, that leading protein methods perform about the same, and that there is little power yet to pick which molecules bind. New drugs often need the unfamiliar cases.
- **Source:** CASP17 Ligands, https://predictioncenter.org/casp17/doc/presentations/Day-3/3.09_CASP17-PLI-JDurairaj.pdf, "Conclusions" (slide text; figures not seen); Have protein-ligand cofolding methods moved beyond memorisation?, https://www.biorxiv.org/content/10.1101/2025.02.03.636309v3 (abstract).
- **Kind:** measured. Academic work, but not two independent groups: Durairaj is an author of both. The contest set was small (10 protein-drug units).
- **Current?** The contest result is new. Isomorphic's system was not tested in either.
- **Find on page:** "Most successful poses resemble something in the PDB", "largely memorise ligand poses"

#### B5. Isomorphic Labs says its closed 2026 system more than doubles AlphaFold 3 on the least familiar drug poses
- **Track:** status: disputed | by: Isomorphic Labs | from: outside | published: 2026-02-10 | checked: 2026-12-28 | shelf: 120d | about: drug-discovery, google, benchmarks | see: B4
- **What it says:** On the Basel group's own test, in the cases least like the training data, Isomorphic reports more than twice AlphaFold 3's accuracy. It also claims 2.3 times more high-accuracy antibody predictions than AlphaFold 3 on a hard set, and binding-strength estimates that can beat physics simulations.
- **Source:** The Isomorphic Labs Drug Design Engine, https://www.isomorphiclabs.com/articles/the-isomorphic-labs-drug-design-engine-unlocks-a-new-frontier. Post read, not the technical report.
- **Kind:** measured. A company testing its own closed product on public tests, some of which may leak answers (B6).
- **Current?** Still its main published evidence; no outside test found.
- **Find on page:** "more than doubles the accuracy of AlphaFold 3"

#### B6. Claims that AI predicts binding strength as well as physics rest partly on tests that leak
- **Track:** status: current | by: Björn Mattsson and Pat Walters, as described by Derek Lowe; Boltz team | from: expert | published: 2026-07-21 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, benchmarks, evals, open-weights
- **What it says:** Boltz-2, an open model, reported in 2025 a correlation of 0.62 with measured binding on one set, near a standard physics method and over 1,000 times faster. In 2026 Mattsson and Walters found near-duplicates between training and test sets in this field. Models given the drug with no protein, which should tell them almost nothing, still scored fairly well. On their stricter test the popular packages did much worse. Use such scores to rank candidates, not to replace measuring.
- **Source:** Derek Lowe, "Benchmarking the Benchmarks", https://www.science.org/blogs/pipeline/feed (read in the blog's feed; the preprint could not be opened); Introducing Boltz-2, https://boltz.bio/boltz2.
- **Kind:** reported. Second-hand for the critique; Boltz-2's figures are its makers' own.
- **Current?** No rebuttal seen.
- **Find on page:** "ligand-only data sets, with no protein folded", "Boltz-2 achieves an average Pearson of 0.62"

#### B7. Google says Gemini agents got much better structures out of AlphaFold 3 by preparing its inputs
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: biology, agents, gemini-4, google
- **What it says:** The agents searched raw databases for distant relatives and tailored the input for each target. On 15 contest targets with newly released answers, the average score (1 is perfect) rose from 0.66 to 0.84, and near-experimental results from 5 to 10. The model was the same; the preparation changed.
- **Source:** How Gemini 4 is helping scientists accelerate their research, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/. Post read, not the report.
- **Kind:** measured. The company testing its own model on a subset; not a contest ranking.
- **Current?** December 2026. Google says it suits specific hard cases.
- **Find on page:** "from 0.66 to 0.84"

#### B8. A leading researcher says AlphaFold made the problems harder rather than the experimenters unnecessary
- **Track:** status: current | by: Mohammed AlQuraishi (Columbia University), interviewed by Quanta Magazine | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 365d | about: biology, jobs, forecasts
- **What it says:** AlQuraishi, whose own folding research AlphaFold overtook, says people feared AI would end experimental work; instead the field took on harder problems. The frontier is now assemblies of a few dozen proteins, which AlphaFold cannot simulate. He has moved his guess for a simulated cell from about 2050 to about 2035.
- **Source:** A Protein-Folding Expert Would Like a Word With Mathematicians, https://www.quantamagazine.org/a-protein-folding-expert-would-like-a-word-with-mathematicians-20261214/.
- **Kind:** opinion. A participant on his own field.
- **Current?** Two weeks old. In July 2026 Google broke up the AlphaFold team, after Jumper announced he was joining Anthropic (https://www.engadget.com/2225849/google-shuts-down-alphafold/); see "Google and Google DeepMind".
- **Find on page:** "the difficulty of problems that we began to tackle increased", "That’s still beyond its capabilities"

### C. Designing new proteins

#### C1. The standard recipe is: generate a shape, write a sequence for it, filter by computer, then test in the lab
- **Track:** status: current | by: Institute for Protein Design, University of Washington (Joseph Watson, David Baker and others) | from: expert | published: 2023-07-11 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, diffusion
- **What it says:** RFdiffusion turns random positions into a new protein backbone, aimed at a chosen spot on a target. ProteinMPNN writes a sequence likely to fold that way. AlphaFold 2 throws out designs it disagrees with. In 2023, with 95 designs for each of five targets, 19% passed a first binding screen, roughly 100 times the lab's older physics method on the same targets. The authors credit about a tenfold gain to RFdiffusion and another to the AlphaFold filter. A pass at that screen is a weak starting point.
- **Source:** De novo design of protein structure and function with RFdiffusion, https://pmc.ncbi.nlm.nih.gov/articles/PMC10468394/, binder section; ProteinMPNN, https://pmc.ncbi.nlm.nih.gov/articles/PMC9997061/.
- **Kind:** measured. The developers' papers, on targets they chose.
- **Current?** The pattern is still common; the 19% is a 2023 landmark.
- **Find on page:** "overall experimental success rate", "sequence recovery of 52.4%"

#### C2. In an open contest, computer scores were mostly no better than a coin flip at telling which designs would bind
- **Track:** status: partly | by: Adaptyv Bio; University of Washington (Zihao Song) | from: outside | published: 2024-12-25 | checked: 2026-12-28 | shelf: 365d | about: biology, evals | see: C3
- **What it says:** Of 400 entries chosen for testing against the cancer target EGFR, 378 were successfully produced and 53 of those bound (14%). Many entries reworked proteins already known to bind, so this is not a rate for designs from scratch. Most quality scores could not separate binders from the rest; a few did slightly better than chance. The 100 entries ranked highest by the scores did bind more often (24%, against 10% of those picked for variety), but the organizers could not say whether the scores were the reason. So testing is the bottleneck: a researcher at the University of Washington puts a design at as little as $0.01 and a test at about $100 and a week of labour.
- **Source:** Protein Design Competition: Has binder design been solved?, https://www.adaptyvbio.com/blog/po104; costs from Bringing AI agents to the bench, https://www.anthropic.com/physical-ai/university-of-washington.
- **Kind:** measured. One target, run by a firm that sells the testing; the costs are one lab's rough figures on an Anthropic page.
- **Current?** Hit rates have risen since; whether scores have become better guides was not re-tested here.
- **Find on page:** "better than a coin-flip", "costing around $100 and requiring a week"

#### C3. Chai reported antibodies from scratch for half of 52 targets, and GSK later widened its use of Chai's models
- **Track:** status: partly | by: Chai Discovery | from: outside | published: 2025-06-30 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, biology, startups, business | see: C4
- **What it says:** Testing at most 20 antibody or nanobody designs per target in one round, Chai-2 found at least one binder for 50% of targets, and 16% of designs bound. The figures are for binding only. In October 2026 GSK expanded its work with Chai after its own lab found binders to every target it tried; the number of targets was not given.
- **Source:** Introducing Chai-2, https://www.chaidiscovery.com/news/introducing-chai-2; GSK deal, https://chaidiscovery.com/news/gsk-partnership.
- **Kind:** measured. A company testing and announcing its own product; GSK's data are not public.
- **Current?** Chai-3 is now its latest model; its results were not checked.
- **Find on page:** "we achieved a 16% binding rate", "finding binders to all tested targets"

#### C4. A blind test of 511 AI antibodies found real successes, but as exceptions that did not carry over between tasks
- **Track:** status: current | by: AIntibody challenge (29 organizations), Nature Biotechnology | from: expert | published: 2026-08-19 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, biology, benchmarks
- **What it says:** All targeted one very well-known piece of the COVID virus. At improving an existing antibody, AI did well: the best beat the best lab-made version, though the average was worse and 29% did not bind at all. At picking strong antibodies from a list, every model but one did worse than choosing at random. At designing beyond the list, results varied widely and many failed to beat standard methods.
- **Source:** A blinded, prospective benchmark of in silico antibody discovery, abstract read at https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=DOI:10.1038/s41587-026-03238-6; detail from Derek Lowe, "The State of AI Antibody Design", https://www.science.org/blogs/pipeline/feed.
- **Kind:** measured. Peer reviewed, many groups, blind; one target.
- **Current?** Reflects the methods entered, not the newest models.
- **Find on page:** "worse than random clone picking", "picking random clones was shown to be just as effective"

#### C5. Published hit rates can be inflated by counting unclear lab signals as binding
- **Track:** status: current | by: Boltz | from: expert | published: 2026-06-16 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, evals
- **What it says:** Common binding tests often give ambiguous curves. Boltz found some of its own designs, classed as binders by one contract lab, did not hold up at another, and says the same issues recur in others' papers. One apparently strong binder looked hundreds of times weaker when the test was reversed. It asks for unclear signals to be called screening hits and for raw curves to be published.
- **Source:** A note on de novo binder design model evaluation, https://boltz.com/experimental-protocol. Read in full.
- **Kind:** measured. A design company reporting faults in its own and the field's results.
- **Current?** A standing caution for every hit rate in this file.
- **Find on page:** "reported as binders, which raises the apparent hit rate"

#### C6. An AI-designed enzyme has reached the efficiency of natural enzymes for one kind of reaction
- **Track:** status: current | by: Institute for Protein Design (Donghyo Kim, Seth Woodbury and others) | from: expert | published: 2025-12-03 | checked: 2026-12-28 | shelf: 365d | about: biology
- **What it says:** RFdiffusion2 is given the few atoms that do the chemistry and builds a protein around them. It solved 41 of 41 design puzzles on a computer, against 16 for the previous best tool. In the lab, a second design round for a metal-based reaction gave one enzyme with an efficiency common among natural ones. The 41 of 41 is a computer score, not 41 working enzymes.
- **Source:** RFdiffusion2: efficient enzymes from prompts, https://www.ipd.uw.edu/2025/12/rfdiffusion2-efficient-enzymes-from-prompts/. Institute's article read; the papers were not.
- **Kind:** measured. The developing lab on its own work.
- **Current?** One reaction family; no outside replication checked.
- **Find on page:** "solved 41 out of 41"

#### C7. David Baker's lab is investigating computer-generated numbers that appeared as data in one of its 2026 papers
- **Track:** status: current | by: Institute for Protein Design (David Baker) | from: expert | published: 2026-12-12 | checked: 2026-12-28 | shelf: 120d | about: biology, people, accuracy
- **What it says:** An outside group, Blacklight, found abnormal data in a Nature paper on designed protein cages. Baker said the lab was investigating how values made by a software random-number tool got in. An AI-agent review of over 200 of the institute's papers then raised potential concerns in three more. He took responsibility as senior author. No cause has been given, and nothing read here says the design methods in C1 are affected. Lowe reports that Blacklight found the same pattern in hundreds of papers across science.
- **Source:** Statement on Blacklight findings, https://www.ipd.uw.edu/2026/12/statement-on-this-weeks-blacklight-findings/, with updates to 17 December; Lowe, "Data Fakery" post, https://www.science.org/blogs/pipeline/feed.
- **Kind:** reported. The institute's own statement.
- **Current?** Still open in the last update read, 17 December 2026.
- **Find on page:** "how the NumPy-generated values were introduced", "analyzed over 200 papers"

### D. General AI models doing protein design

#### D1. Claude ran design campaigns by itself and 27% of its designs bound, but no human experts were run for comparison
- **Track:** status: current | by: Anthropic (Amir Shanehsazzadeh) | from: anthropic | published: 2026-08-18 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, agents, opus-4.8
- **What it says:** Given a long written protocol and open-source design tools, Opus 4.8 and Mythos Preview ran campaigns of 24 to 48 hours. Of 1,320 designs, 354 bound, covering 14 of 15 measurable targets, two of them only marginally. Rates ran from 23% to 35% depending on model and setup, and from 72 of 90 designs on one target to none of 90 on another. Anthropic's post says Claude did as well as or better than leading human experts and that 10 to 15% is typical. The report says no matched expert campaign was run and claims no superiority. People chose the targets and wrote the protocol. Only binding was tested. A later project with an unreleased model, against scorpion toxins, gave 17 binders from 211 designs, 31 of them added by the team; none has been tested for neutralizing venom.
- **Source:** Autonomous de novo protein binder design with Claude, https://assets.claude.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf; announcement, https://www.anthropic.com/research/Claude-accelerates-protein-design; scorpion post, https://www.anthropic.com/research/claude-scorpion-toxin-binder-design. Report read in parts.
- **Kind:** measured. Anthropic on its own models, not peer reviewed; two paid contract labs did the tests.
- **Current?** The largest lab-tested campaign by a general model found here.
- **Find on page:** "354 of 1,320 designs bound", "We did not run a matched campaign", "17 designs met our criteria"

#### D2. GPT-6.2 can invent protein shapes by writing code, yet is far behind specialist tools at predicting a whole structure
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: biology, drug-discovery, openai, gpt-6.2
- **What it says:** GPT-6.2 designed shapes, specialist models wrote sequences and filtered, and 35 of 322 designs (10.9%) bound, with hits on all five targets but only one on the weakest. OpenAI says this is not end-to-end design. Asked to predict structures from sequence, GPT-6.2 averaged 0.26 on a 0 to 1 scale, against 0.93 for the specialist ESMFold2. Do not compare the 10.9% with Claude's 27%: targets, tools and tests differed.
- **Source:** GPT-6 models demonstrate intrinsic protein-design capabilities, https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities. Post read, not the preprint.
- **Kind:** measured. OpenAI on its own models, with a partner lab.
- **Current?** An unreleased model scored 0.38 on the same test, so re-check.
- **Find on page:** "We tested 322 minibinders against 5 targets", "ESMFold2 averaged 0.93"

#### D3. Anthropic says a Claude model made over 30 open biology models about four times faster in under four weeks
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, science, inference, coding-agents
- **What it says:** Two staff members who knew protein modeling, but had never done this kind of low-level speed work, supervised an unreleased model. It sped up tools for predicting structures, designing proteins and reading protein and DNA sequences. The fourfold average comes with a small loss of numerical precision; with identical outputs the gain was nearly 2 times overall and about 1.6 times for structure prediction. A low-memory mode correctly predicted some assemblies of over 10,000 tokens (amino acids, nucleotides and small-molecule atoms) on one machine with several GPUs. It also ran assemblies of about 31,000 to 70,000 tokens, but those came out wrong. Anthropic has released the code.
- **Source:** How Claude is uplifting biomolecular modeling, https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling. Read in full; the technical report it links was not.
- **Kind:** measured. Anthropic testing its own model's work; no outside test was looked for.
- **Current?** Speeds compare with other versions available in September 2026, and at least one rival speed-up was not yet included.
- **Find on page:** "speeding them up roughly 4x on average" "are not predicted correctly"

#### D4. With the faster tools, single Claude agents matched an earlier campaign's computer scores for about $150, but nothing was tested in a lab
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, agents, pricing, mythos-5.1, mythos-5, opus-5
- **What it says:** Mythos 5.1, Mythos 5 and Opus 5 each designed proteins to stick to 16 targets, with one GPU, 24 hours, tools already installed, a prompt of about 1,100 words, no helper agents and no human steering. On average their middle and best designs scored about the same as an earlier Mythos 5.1 campaign that could use helpers and spend up to $10,000 a target, with about 100 times fewer GPU hours. About $150 of GPU time and Claude tokens was enough to match it; the post does not say outright that this is per target. The score, ipSAE, is a computer estimate of binding.
- **Source:** How Claude is uplifting biomolecular modeling, https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling, "Claude efficiently designs de novo protein binders". Read in full; charts not seen.
- **Kind:** measured, by computer score only. Anthropic on its own models.
- **Current?** Recent. Anthropic says ipSAE has been shown to predict lab binding, but in one 2024 contest most computer scores were poor guides (C2). Read this as matching a score, not a hit rate like the 27% in D1.
- **Find on page:** "about two orders of magnitude fewer GPU hours" "approximately $150 on GPUs and tokens"

### E. Reading and writing genomes, and simulating cells

#### E1. AlphaMissense gave a verdict on 89% of the 71 million possible single changes in human proteins
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2023-09-19 | checked: 2026-12-28 | shelf: 365d | about: biology, medicine, google
- **What it says:** It rated 57% likely harmless and 32% likely harmful, with a cutoff set for 90% precision on known disease changes. Experts had settled about 0.1%. The ratings help choose what to study; they are not a diagnosis.
- **Source:** A catalogue of genetic mutations, https://deepmind.google/blog/a-catalogue-of-genetic-mutations-to-help-pinpoint-the-cause-of-diseases/. Read in full.
- **Kind:** measured. The developer, reporting its paper in Science.
- **Current?** Now also used in a wider atlas (E2). Newer rivals were not compared.
- **Find on page:** "categorised 89% of all 71 million possible missense variants"

#### E2. DeepMind's AlphaGenome line predicts what changes in non-coding DNA do, but missed 70% of the causal ones in its own immune-cell test
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2026-11-11 | checked: 2026-12-28 | shelf: 365d | about: biology, medicine, google
- **What it says:** About 98% of human DNA does not code for protein; much of it controls genes. AlphaGenome (2025) reads up to a million letters at once. A free research atlas (September 2026) lists predicted effects for every possible single-letter change, and helped one study of 54,000 people's genomes find 22% more links between rare non-coding changes and traits. AlphaGenome 2 (November 2026) found 30% of causal changes in a map of immune cells, against 16% for the earlier model. None is validated for clinical use.
- **Source:** AlphaGenome 2, https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease; AlphaGenome Atlas, https://deepmind.google/blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome; the 2025 launch, https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/.
- **Kind:** measured. The maker testing its own models.
- **Current?** Newest version; no independent test found.
- **Find on page:** "nearly twice as many causal variants (30% vs. 16%)", "uncovered 22% more non-coding genetic associations"

#### E3. Evo 2, an open language model of DNA, can now design working gene switches from a few examples
- **Track:** status: current | by: Arc Institute and Stanford (Brian Hie, Alex Hao and others) | from: expert | published: 2026-10-29 | checked: 2026-12-28 | shelf: 365d | about: biology, open-weights
- **What it says:** Evo 2 learned from about 9 trillion DNA letters across all kinds of life, leaving out viruses that infect humans and other complex organisms. It was published in Nature in March 2026. Shown example sequences and tuned with rewards, it designed switches for brain cells: 7 of 9 were detectably active in mice, and two marked one neuron type with 73% and 95% specificity. Its protein, CRISPR, antibody and new phage designs made this way had not been lab-tested.
- **Source:** Evo 2 uses in-context learning to design de novo regulatory sequences, https://arcinstitute.org/news/evo-2-in-context-learning; Evo 2 launch, https://arcinstitute.org/news/evo2.
- **Kind:** measured. The authors on two preprints; nine designs in mice.
- **Current?** October 2026.
- **Find on page:** "seven drove detectable expression", "over 9.3 trillion nucleotides"

#### E4. AI-written genomes produced 16 working viruses that infect bacteria, from 285 tried
- **Track:** status: current | by: Arc Institute and Stanford (Samuel King, Brian Hie and others) | from: expert | published: 2025-09-17 | checked: 2026-12-28 | shelf: 365d | about: biology, bio
- **What it says:** Such viruses are called phages. The team trained Evo models further on 14,466 related sequences and used ΦX174, a tiny phage of 5,386 letters, as the template. The 16 that worked had 67 to 392 changes from their nearest natural relative, and mixes of them overcame three strains of bacteria resistant to ΦX174, after the phages had recombined and evolved over one to five rounds of growth. Outside experts were impressed but measured: Jef Boeke noted that a bacterium has about a thousand times more DNA, and J. Craig Venter called it faster trial and error. This is guided redesign of a very simple virus.
- **Source:** How We Built the First AI-Generated Genomes, https://arcinstitute.org/news/hie-king-first-synthetic-phage; reactions, https://www.technologyreview.com/2025/09/17/1123801/ai-virus-bacteriophage-life/; Science abstract (doi 10.1126/science.aec2657).
- **Kind:** measured. The authors' work, peer reviewed since; some hold related business interests.
- **Current?** Published in Science on 6 August 2026, still reporting 16 phages. Risks are in a file on misuse that is not written yet.
- **Find on page:** "This protocol enabled rapid testing of 285 designs", "just a faster version of trial-and-error"

#### E5. Seven deep-learning models did not beat very simple methods at predicting what switching genes on or off does
- **Track:** status: disputed | by: EMBL and Heidelberg University (Constantin Ahlmann-Eltze, Wolfgang Huber, Simon Anders) | from: expert | published: 2025-02-07 | checked: 2026-12-28 | shelf: 365d | about: biology, benchmarks, evals | see: E6
- **What it says:** For pairs of genes, none beat simply adding the two single effects. For genes not seen before, none beat predicting the average. The authors note they used only four datasets, all from cancer cells.
- **Source:** Deep learning-based predictions of gene perturbation effects do not yet outperform simple linear baselines, https://www.biorxiv.org/content/10.1101/2024.09.16.613342v5.full. Later in Nature Methods (August 2025).
- **Kind:** measured. Academic benchmark, peer reviewed since.
- **Current?** The models tested are old and the scoring is disputed.
- **Find on page:** "did not perform better than a simple additive model"

#### E6. Shift Bioscience and Toronto researchers answer that better scoring shows deep models do beat simple methods
- **Track:** status: disputed | by: Shift Bioscience and University of Toronto (Henry Miller, Bo Wang and others) | from: expert | published: 2025-10-21 | checked: 2026-12-28 | shelf: 365d | about: biology, benchmarks, evals | see: E5
- **What it says:** Across 14 datasets and 13 scoring methods, common scores often could not tell a good prediction from an uninformative one. Under scores that could, deep models beat average and linear baselines, and sometimes the adding method.
- **Source:** Deep Learning-Based Genetic Perturbation Models Do Outperform Uninformative Baselines, https://www.biorxiv.org/content/10.1101/2025.10.20.683304v1. Abstract only.
- **Kind:** measured. Preprint led by a company that builds such models.
- **Current?** The dispute was still open in late 2026: no agreed scoring was found.
- **Find on page:** "deep learning models do outperform uninformative baselines"

#### E7. The best "virtual cell" model of 2026 covered 44% of the gap between a plain average and a repeat experiment
- **Track:** status: current | by: Arc Institute | from: expert | published: 2026-11-19 | checked: 2026-12-28 | shelf: 365d | about: biology, drug-discovery, benchmarks
- **What it says:** In a blind contest, 805 teams predicted the effect of turning down 300 genes in three cell lines with almost no public data of this kind, though nearly all the genes had been tested in other cell lines. The winner scored 0.44, where 0 is the average response and 1 is repeating the experiment; the next two scored 0.33. Arc stresses this is not accuracy. Much of the signal comes from copying results measured in other cell lines. The part specific to a new cell type, which is the point of a virtual cell, "remains largely missing".
- **Source:** Virtual Cell Challenge 2026: Winners and Wrap-Up, https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up. Read in full.
- **Kind:** measured. Blind contest by a nonprofit that builds such models.
- **Current?** Newest round; Arc says models improved a lot on 2025.
- **Find on page:** "covered 44% of the distance", "remains largely missing"

### F. Claude as a discoverer, and Claude Conjectures

#### F1. Claude agents noticed an overlooked phage enzyme system with CRISPR-like repeats; its function is unknown
- **Track:** status: current | by: Anthropic (Peter Yoon, Matthew Durrant and others) | from: anthropic | published: 2026-09-23 | checked: 2026-12-28 | shelf: 365d | about: biology, science, agents, multi-agent
- **What it says:** From one prompt, about 950 agents searched a DNA database for 21 hours. One noticed a repeating pattern beside a gene for an enzyme that copies RNA into DNA. The enzyme was already known; the pattern and a partner gene apparently were not. Lab work showed the repeats are made into short RNAs. Similar systems can be programmed to edit DNA, but this one has not been shown to do anything yet.
- **Source:** Claude discovers a novel enzyme system with CRISPR-like repeats, https://www.anthropic.com/research/claude-discovers-novel-enzyme-system. Read in full.
- **Kind:** measured. Anthropic's lab on its own model; preprint, with a provisional patent.
- **Current?** Awaiting experiments on function.
- **Find on page:** "roughly 950 agents using 210 million tokens", "don’t yet know its function"

#### F2. A Claude Conjecture is a claim Anthropic's scientists find well supported but that no experiment has confirmed
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: biology, science, agents, multi-agent
- **What it says:** Teams of Claude agents combed public genome and protein data for anything novel. Other agents attacked each lead, then scientists refined the best. The open catalog holds several hundred, from genetic codes read eight letters at a time to possible natural gene editors. Anthropic says some "will undoubtedly prove false" and others may already be known.
- **Source:** Introducing Claude Conjectures, https://www.anthropic.com/conjectures. Read in full.
- **Kind:** documented. Anthropic on its own program.
- **Current?** Launched 17 December 2026; searches continue.
- **Find on page:** "Some will undoubtedly prove false"

#### F3. About 2.3 million leads were narrowed to 270 conjectures, with people doing the last steps
- **Track:** status: current | by: Anthropic (Peter Yoon, Matthew Durrant, Nicholas Perry and others) | from: anthropic | published: 2026-12-18 | checked: 2026-12-28 | shelf: 365d | about: biology, science, multi-agent, mythos-5.2
- **What it says:** Agents flagged about 331,000 leads as promising and posted about 60,000 for people to see. Scientists engaged with about 2,000; 17 of them reviewed about 690 of the highest ranked. Some searches used expert feedback, so the list is not purely autonomous work. Most of it came from two unreleased models, "Model 4" and "Model 7".
- **Source:** Scaling agentic discovery reveals anomalous biological phenomena, https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1.full.pdf. Read in parts.
- **Kind:** measured. Anthropic preprint on its own models, not peer reviewed.
- **Current?** First version.
- **Find on page:** "we engaged with ~2,000", "approximately 2.3 million unique leads"

#### F4. Anthropic's lab found support for four conjectures, and says nobody yet knows how often they hold
- **Track:** status: current | by: Anthropic (Peter Yoon and others) | from: anthropic | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: biology, science
- **What it says:** An E. coli enzyme broke down the substance Claude proposed, which suggests its natural role, unknown for over 50 years. Four of 24 members of a new RNA-guided family (FRIDGE) cut DNA where predicted. Three of 12 coral enzymes degraded virus DNA. All five self-splicing animal protein segments tried did splice. These were chosen early examples, so they give no success rate. The announcement calls the evidence preliminary.
- **Source:** Scaling agentic discovery, https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1.full.pdf, verification section and discussion.
- **Kind:** measured. Anthropic testing its own claims; it has filed provisional patents on two of the four.
- **Current?** No outside replication found.
- **Find on page:** "at a larger scale is needed to learn how often conjectures hold"

#### F5. The "hundreds of fours" are Claude's own ratings of importance if true, not of truth
- **Track:** status: current | by: Anthropic (Eric Kauderer-Abrams, Peter Yoon and others) | from: anthropic | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: biology, judges, evals, multi-agent
- **What it says:** On a 1 to 5 scale, 4 is described as a contender for discovery of the year and 5 as Nobel level; there were no fives. The rater assumes the claim is true. The headline that newer models find about 50 times more top-rated leads per token rests on the same kind of rating, by "Model 7", itself the strongest model compared. In another test, given the right data with names hidden, models usually re-derived the curated claims. That shows the reasoning repeats, not that it is right.
- **Source:** Scaling agentic discovery, https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1.full.pdf, methods; podcast, https://www.anthropic.com/podcast/the-latest-from-our-biology-team.
- **Kind:** measured. Graded by the maker's own model. Samples were regraded by other Claude models; that result was not seen.
- **Current?** As of December 2026.
- **Find on page:** "All grading was performed by Model 7", "We have hundreds of fours right now"

#### F6. Critics say many conjectures are trivial and that untested ideas were never what biology lacked
- **Track:** status: disputed | by: Derek Lowe (Science, In the Pipeline); critics quoted by MIT Technology Review | from: expert | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: biology, science, anthropic-company | see: F7
- **What it says:** Lowe, a drug chemist, grants the finds are not all trivial but says many are, with no overarching theme. A maths proof can be checked by machine; "nothing gets solved in biology" without bench work. An unnamed Johns Hopkins professor called them "trivialities" and a waste of time, and a Google DeepMind researcher said science is not short of unverified conjectures.
- **Source:** Derek Lowe, "The Claude Conjectures and the Real World of Biology", https://www.science.org/blogs/pipeline/feed (read in the feed); Why biologists sense an AI reckoning ahead, https://www.technologyreview.com/2026/12/21/1154381/why-biologists-sense-an-ai-reckoning-ahead/.
- **Kind:** opinion. Lowe is a long-standing skeptic of AI hype; the DeepMind researcher works for a rival.
- **Current?** Days after launch, before any outside test.
- **Find on page:** "Nothing gets solved in biology", "by a shortage of unverified conjectures"

#### F7. Other biologists find many of the ideas credible, and one compares them to top thesis proposals
- **Track:** status: disputed | by: MIT Technology Review (James O'Donnell), quoting Michael Eisen and Nikolay Kukushkin; Anthropic, quoting Michael Fischbach | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: biology, science, anthropic-company | see: F6
- **What it says:** Eisen (UC Berkeley) called the system an automated way to generate "top notch" thesis proposals for graduate students. Kukushkin (NYU) found the number of credible ideas unsettling, with a mix of awe and worry about his own role. Fischbach (Stanford) said they challenge the view that AI cannot produce new ideas.
- **Source:** Why biologists sense an AI reckoning ahead, https://www.technologyreview.com/2026/12/21/1154381/why-biologists-sense-an-ai-reckoning-ahead/; Introducing Claude Conjectures, https://www.anthropic.com/conjectures.
- **Kind:** reported. Quoted views; Anthropic chose the Fischbach quote.
- **Current?** These judge promise, not truth.
- **Find on page:** "an automated way to generate top notch", "People will look back on this"

#### F8. Read the catalog entry, not the headline: star examples carry serious limits, and some overlook earlier work
- **Track:** status: current | by: Anthropic (Claude Conjectures); Derek Lowe | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 120d | about: biology, science, accuracy
- **What it says:** The shark-smell entry says abundance alone does not show a role in smell, and that the new family's share fell below half in three of six species once another candidate group was counted. The proposed "X11", a closer microbial relative of complex cells, is known only from RNA in mud and may be misplaced. A proposed 23rd genetically encoded amino acid rests on public data alone. Lowe found an entry on a cancer cell line that did not appear to cite the work that first raised the problem.
- **Source:** Shark entry, https://conjectures.claude.com/genome-gazing/22; X11 entry, https://conjectures.claude.com/genome-gazing/161; Lowe, https://www.science.org/blogs/pipeline/feed.
- **Kind:** measured. Computer analysis of public data; the limits are the catalog's own.
- **Current?** Both entries untested by experiment; Chicago is testing the shark claim.
- **Find on page:** "Abundance alone does not establish a role in smell", "the genome of X11 has not been sequenced", "cite the relevant literature that already identified"

#### F9. Anthropic is now tool-maker, funder and rival to biologists, and some no longer trust it
- **Track:** status: current | by: MIT Technology Review (James O'Donnell); James Dewar (Vanderbilt), The Scientist | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: anthropic-company, biology, bio, privacy, claude-lineup
- **What it says:** A Berkeley researcher alleged a conjecture came from his chats with Claude; an Anthropic researcher denied it, and no evidence was reported. Lowe was told that Claude Science conversations, files and drafts are not used for training. Dewar wrote in November that Claude refused a plain request to find the same type of enzyme Anthropic had just announced (F1), and that he still lacked access to its verification program, which loosens biology limits for approved organizations.
- **Source:** Why biologists sense an AI reckoning ahead, https://www.technologyreview.com/2026/12/21/1154381/why-biologists-sense-an-ai-reckoning-ahead/; Anthropic's Biology Work Spotlights Researchers' Need for Advanced AI Access, https://www.the-scientist.com/anthropic-s-biology-work-spotlights-researchers-need-for-advanced-ai-access-75223.
- **Kind:** reported. The copying claim is unproven; Dewar is one affected researcher.
- **Current?** Unresolved. Dewar notes that Anthropic's own program page admits its biology filters can interrupt ordinary scientific work. Limits by model change often; check before relying on this.
- **Find on page:** "an Anthropic researcher denied this", "Claude remains highly restrictive for biological research"

#### F10. Grants of $120,000 plus Claude credits are open for testing, which one genomics researcher thinks is too little time for most
- **Track:** status: current | by: Anthropic; Tom Ellis (Imperial College London), quoted by MIT Technology Review | from: anthropic | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: biology, funding, anthropic-company
- **What it says:** Up to $100 million in all, one grant per conjecture: $120,000 in cash (up to $20,000 of it overhead) and $100,000 in Claude credits. Applicants need an academic or nonprofit post and a Claude Team or Enterprise plan. Labs own their results and are asked to share them, failures included, within six months. Ellis guesses 90% cannot be tested in that time and money, because they concern organisms few labs keep.
- **Source:** Introducing Claude Conjectures, https://www.anthropic.com/conjectures, "How to apply"; Why biologists sense an AI reckoning ahead, https://www.technologyreview.com/2026/12/21/1154381/why-biologists-sense-an-ai-reckoning-ahead/.
- **Kind:** documented. The 90% is one researcher's guess.
- **Current?** Open, no fixed deadline; review starts in the first week of January 2027.
- **Find on page:** "initial award of $120,000 in cash", "testable in six months"

### G. How far to trust AI on biology tasks

#### G1. Claude solved up to 30% of data problems that stumped expert panels, but its hardest wins often do not repeat
- **Track:** status: partly | by: Anthropic (discovery team) | from: anthropic | published: 2026-04-29 | checked: 2026-12-28 | shelf: 365d | about: biology, benchmarks, evals, nondeterminism, opus-4.6 | see: G2
- **What it says:** BioMysteryBench has 99 questions on real, messy data. Up to five experts tried each; 23 beat them all, and the best model, Mythos Preview, solved 30% of those. Each was tried five times. Of the problems Opus 4.6 solved at all, it got 86% at least four times in five on the easier set, but only 44% on the hard set. Run hard problems several times.
- **Source:** Evaluating Claude with BioMysteryBench, https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench. Read in full; charts not seen.
- **Kind:** measured. Anthropic's own test on its own models; 23 hard problems is few.
- **Current?** Models since then were not checked.
- **Find on page:** "topping out at a 30% solve rate", "collapses to 44%"

#### G2. Agents often fetched the wrong set of virus sequences; a fixed search tool brought every system to 90% or more
- **Track:** status: partly | by: Laura Luebbert, Pardis Sabeti and others, with Anthropic | from: anthropic | published: 2026-06-04 | checked: 2026-12-28 | shelf: 365d | about: biology, agents, accuracy, evals, sonnet-4, gpt-5.5 | see: G1
- **What it says:** On 120 hand-checked database queries, accuracy without the tool ran from 16.9% (Claude Sonnet 4) to 91.3% (GPT-5.5). With a tool that filters the same way every time, all reached at least 90%. It matters because a bad set can look fine: in one Sonnet 4 example, wrong sets moved the estimated origin of the 2014 Ebola outbreak from January to April 2014, or back to 1922.
- **Source:** Deterministic access to global viral sequence data, https://arxiv.org/abs/2606.06749 (abstract); Paving the way for AI agents in biology, https://www.anthropic.com/research/agents-in-biology.
- **Kind:** measured. Preprint by the tool's builders.
- **Current?** Newer models need the tool less, but the authors still found their errors consequential.
- **Find on page:** "ranged from 16.9% for Claude Sonnet 4 to 91.3%", "pushed the inferred TMRCA back to 1922"

#### G3. In Anthropic's own projects, Claude's mistakes cost most where the scientists were least able to spot them
- **Track:** status: current | by: Anthropic (biology team; Cody Tranbarger) | from: anthropic | published: 2026-11-04 | checked: 2026-12-28 | shelf: 365d | about: biology, delegation, oversight, agents
- **What it says:** With Claude's help a team new to the method solved the structure of a "vault", a hollow protein shell, from a phage. But a protocol Claude wrote cost two weeks, and the team lost most time in areas it did not know. In a drug project, two statements in Claude's review of lab data that the team counts as errors went unnoticed for more than four days, and one is still unsettled. The team concludes that it checked the decisions in emails more reliably than the facts beneath them.
- **Source:** Investigating vault particles with Claude, https://www.anthropic.com/research/investigating-vault-particles-with-claude; LAMA2 report, https://assets.claude.com/52e1f5d50c47ca3818f56704c27cf19e59b62e77.pdf, "Working with Claude".
- **Kind:** reported. Teams describing their own work; two projects.
- **Current?** Late-2026 models. The team judged the gains far larger than the losses.
- **Find on page:** "set the project back by two weeks", "went unnoticed for more than 4 days"

#### G4. Claude argued against the method that worked, then suggested the shortcut that helped cut a three-day purification to about 90 minutes
- **Track:** status: current | by: Anthropic (biology team) | from: anthropic | published: 2026-11-04 | checked: 2026-12-28 | shelf: 365d | about: biology, science, productivity, delegation
- **What it says:** To isolate vaults (G3) made in E. coli, the scientists chose a column that sorts particles by size. Claude objected that clumps of misfolded protein would come out alongside the vaults. They went ahead, and Claude then helped by recommending a column and ways to track the protein. Later it proposed loading the contents of broken cells straight onto the column, with no cleaning first. The team was reluctant, since this can clog or contaminate costly columns, but it worked. Going from cells to a sample ready for the microscope took about 90 minutes; the usual method, developed for vaults from complex cells, takes about three days. Others had already isolated vaults on such columns.
- **Source:** Investigating vault particles with Claude, https://www.anthropic.com/research/investigating-vault-particles-with-claude. Read in full.
- **Kind:** reported. Anthropic's own lab on one project; no side-by-side comparison is given in the post.
- **Current?** Late-2026 models. A useful pair of examples: judge Claude's objections and its odd ideas alike by a cheap test.
- **Find on page:** "takes about 90 minutes from cells to microscopy grid" "Claude first argued against taking the chromatography approach"

### H. Drugs: what has reached patients

#### H1. The bar AI has to beat: about 91% of drug candidates entering trials failed in the 2000s and the 2010s
- **Track:** status: current | by: Derek Lowe (Science, In the Pipeline), on a 2026 review paper | from: expert | published: 2026-07-24 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, medicine
- **What it says:** Trials run in phases: Phase I checks safety in a few people, Phase II looks for effect, Phase III tests it at scale. Pooled estimates put failure at 90% in the 1960s, about 80% in the 1970s and 1980s, 88% in the 1990s and 91% since.
- **Source:** Derek Lowe, "Clinical Failure Rates Over the Decades: Yikes", https://www.science.org/blogs/pipeline/feed (read in the feed; the paper was not opened).
- **Kind:** reported. Second-hand; older figures are less certain.
- **Current?** The background for any claim that AI raises success.
- **Find on page:** "so if you quote a failure rate of 91%"

#### H2. In a 2024 count, AI-found molecules passed Phase I 80 to 90% of the time but Phase II only about 40%, roughly average
- **Track:** status: partly | by: Boston Consulting Group (Madura Jayatunga, Christoph Meier and others), in Drug Discovery Today | from: expert | published: 2024-04-30 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, medicine | see: H3
- **What it says:** The authors take the Phase I rate, well above the industry's past average, as a sign that AI is good at making molecules with drug-like properties. Phase II, on a limited sample, was comparable to past averages. So the evidence points to better-behaved molecules, not to better choices of what to treat.
- **Source:** How successful are AI-discovered drugs in clinical trials?, abstract read at https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=DOI:10.1016/j.drudis.2024.104009. Abstract only.
- **Kind:** measured. A small, early count of the pipelines of AI-focused companies, by consultants at Boston Consulting Group; how "AI-discovered" was defined and who paid were not checked.
- **Current?** Often quoted without the Phase II half. No update with 2026 data found.
- **Find on page:** "AI-discovered molecules have an 80-90% success rate"

#### H3. A 2026 expert review called the evidence that AI has improved clinical results "disappointingly limited"
- **Track:** status: current | by: Nature Reviews Drug Discovery (Andreas Bender and others); Derek Lowe | from: expert | published: 2026-08-07 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, medicine
- **What it says:** The authors blame models built without the clinic in mind, messy lab data and badly defined problems, and want tools judged by whether they improve decisions. As quoted by Lowe, they call it absence of evidence, not evidence of absence, and point to Phase II success as the place to look.
- **Source:** Artificial intelligence in drug discovery, abstract read at https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=DOI:10.1038/s41573-026-01496-2; Lowe, "So How Is AI Drug Discovery Doing, Really?", https://www.science.org/blogs/pipeline/feed.
- **Kind:** opinion. A peer-reviewed perspective by people in the field.
- **Current?** Nothing read since shows a Phase II effect.
- **Find on page:** "evidence of their clinically relevant impact is, so far, disappointingly limited"

#### H4. The best-known AI drug's hopeful lung result rests on about 10 analysed patients at the top dose
- **Track:** status: current | by: Insilico Medicine (sponsor), ClinicalTrials.gov record | from: outside | published: 2025-12-02 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, medicine
- **What it says:** Rentosertib was given for 12 weeks to people with a fatal lung-scarring disease; 71 took part and safety was the main goal. Lung capacity rose 98 mL on the top dose (10 analysed) and fell 20 mL on placebo (14 analysed). The ranges of the adjusted estimates overlap: minus 9 to plus 187 mL against minus 98 to plus 82. The lowest dose did no better than placebo. Severe health problems of any cause were recorded in 8 of 18 at the top dose, against 4 of 17 on placebo. This justifies a bigger trial; it does not show the drug works.
- **Source:** Study NCT05938920 results, https://clinicaltrials.gov/api/v2/studies/NCT05938920. Published in Nature Medicine in June 2025 (not opened).
- **Kind:** measured. The company's trial of its own drug, from the public registry.
- **Current?** A September 2026 paper on "biological age" in the same patients is a lab-marker result, not a health benefit.
- **Find on page:** "Absolute Change From Baseline in FVC"

#### H5. At least two AI-made drugs are in Phase III; which was "first" depends on what counts as AI-made
- **Track:** status: current | by: Insilico Medicine; Generate Biomedicines; ClinicalTrials.gov | from: outside | published: 2026-09-09 | checked: 2026-12-28 | shelf: 120d | about: drug-discovery, medicine
- **What it says:** Rentosertib began a 52-week, placebo-controlled trial in China in September 2026, planned for 320 patients. Insilico says AI found both its target and its molecule, and calls it the first Phase III of a generative-AI drug. But Generate's GB-0895, an asthma antibody engineered with AI against an already proven target, started two 786-person trials from December 2025. Zasocitinib, a pill designed with physics-based computing rather than generative AI, has already finished three Phase III psoriasis trials. The registry held no Phase III results for any of the three drugs.
- **Source:** Insilico release, https://www.prnewswire.com/news-releases/insilico-medicine-doses-first-patient-in-genesis-ipf-3-the-worlds-first-phase-iii-trial-of-a-generative-ai-driven-innovative-drug-302873749.html; AI Drug Discovery Faces Its Reality Check, https://www.genengnews.com/topics/artificial-intelligence/ai-drug-discovery-faces-its-reality-check/; ClinicalTrials.gov records NCT07687459, NCT07276724, NCT07359846, NCT06088043, NCT06108544 and NCT06973291.
- **Kind:** reported. Company statements, with dates and sizes from the public registry.
- **Current?** The registry estimates rentosertib's main result for October 2029. Zasocitinib results may be published elsewhere; that was not checked. The description of how it was designed is background knowledge, not from the pages linked here.
- **Find on page:** "expected to enroll a total of 320 participants", "undergoing evaluation in two Phase III SOLAIRIA studies"

#### H6. Other AI companies show the usual mix of early signals, dropped programs and drugs not yet in people
- **Track:** status: current | by: Recursion Pharmaceuticals and Insilico Medicine, from trial records and a release | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: drug-discovery, medicine, startups, google, funding
- **What it says:** Recursion, an AI drug pioneer, ended trials of three drugs (REC-2282, REC-3964 and one use of REC-4881), giving "sponsor decision" and not safety as the reason. REC-994 finished its trial; its 12-month disability scores were about the same as placebo in groups of 16 to 19, and it is no longer on the company's pipeline page. On the hopeful side, Insilico's cancer pill ISM6331 shrank tumours in 4 of 22 mesothelioma patients whose response could be judged in an early trial with no control group; its headline 40% is 2 of 5 at the top dose. Isomorphic Labs, the AlphaFold spin-off, raised $5 billion in November 2026 but had started no human trial by 4 December.
- **Source:** Registry list for Recursion, https://clinicaltrials.gov/api/v2/studies?query.spons=Recursion+Pharmaceuticals&pageSize=40&fields=NCTId,BriefTitle,Phase,OverallStatus,WhyStopped,StartDate,LeadSponsorName,EnrollmentCount; REC-994 record NCT05085561; ISM6331, https://www.prnewswire.com/news-releases/insilico-medicine-reports-40-orr-at-130-mg-for-pan-tead-inhibitor-ism6331-designed-using-generative-ai-in-heavily-pretreated-mesothelioma-at-esmo-2026-302919241.html; Isomorphic, https://www.technologyreview.com/2026/12/04/1150713/heres-how-ai-is-hijacking-the-drug-industry-from-the-inside/.
- **Kind:** measured. Registry data, a company's own release and journalism. A few programs, not a success rate.
- **Current?** Recursion still lists four drugs in human trials.
- **Find on page:** "Study was terminated due to sponsor decision", "two of five response-evaluable participants", "has yet to initiate any human trials"

#### H7. AI has found antibiotic candidates that work in mice, though only 2 of 80 designs against one germ could be made
- **Track:** status: current | by: MIT (James Collins lab) | from: expert | published: 2025-08-14 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, biology, medicine
- **What it says:** In 2025 the lab generated over 36 million possible molecules. Of 80 chosen against gonorrhoea, only two could be made; one worked in mice. Of 22 made against staph, six were strongly active and one cleared a resistant skin infection in mice. Earlier, in 2020, a model picked halicin from about 6,000 existing compounds. None of this is evidence in people.
- **Source:** Using generative AI, researchers design compounds that can kill drug-resistant bacteria, https://news.mit.edu/2025/using-generative-ai-researchers-design-compounds-kill-drug-resistant-bacteria-0814; halicin, https://news.mit.edu/2020/artificial-intelligence-identifies-new-antibiotic-0220.
- **Kind:** measured. University news on two papers in Cell.
- **Current?** Human trials were not thoroughly searched for; none was found.
- **Find on page:** "Only two of these could be synthesized", "a powerful new antibiotic compound"

#### H8. Anthropic is developing drugs itself; its work is mostly pre-human, and its mouse result is a small pilot
- **Track:** status: current | by: Anthropic (Cody Tranbarger and others) | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: drug-discovery, anthropic-company, medicine
- **What it says:** Anthropic bought Mithril Medicine, a one-person firm working on rare muscular dystrophies, and says a drug could be ready for human trials "as soon as late 2028" if candidates hold up. In its mouse report, one of two test antibodies roughly doubled muscle force, in 7 mice against 4 (P = 0.057 by litter). That closed about 40% of the gap to healthy mice, and body weight stayed about half of normal.
- **Source:** Early progress on accelerating drug development with Claude, https://www.anthropic.com/research/early-progress-drug-development; LAMA2 report, https://assets.claude.com/52e1f5d50c47ca3818f56704c27cf19e59b62e77.pdf.
- **Kind:** measured. The company on its own program, not peer reviewed.
- **Current?** October 2026.
- **Find on page:** "as soon as late 2028", "P = 0.057"

#### H9. Two firms working with Anthropic report large early gains, without a controlled comparison or a false-alarm rate
- **Track:** status: current | by: Anthropic, with BigHat and Enveda | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 365d | about: drug-discovery, business, productivity
- **What it says:** BigHat's best antibody variants bound over 10 times more tightly than the two originals, after about 1,010 were tested in about 10 weeks; how a team without Claude would have done is not reported. At Enveda, Claude caught all 11 issues people had found in 1,061 pages of manufacturing documents and seven more, and cut people's review time from over 25 hours to under three. False alarms were not reported.
- **Source:** Early progress on accelerating drug development with Claude, https://www.anthropic.com/research/early-progress-drug-development, case studies. The partners' own reports could not be read.
- **Kind:** reported. The model maker's summary of partners' early results.
- **Current?** Early, not peer reviewed.
- **Find on page:** "about 1,010 variants", "caught all 11 issues"

## Not covered

- **Late gaps.** Web search ran out before the final checks, which used known addresses, feeds and registries. Work outside the US, UK and China may be missing.
- **Outside tests of the Claude Conjectures** and of Anthropic's enzyme and vault results. None was found.
- **An up-to-date success rate by trial phase** for AI-found drugs; the only count is from 2024 (H2). Phase III results for zasocitinib were not looked up beyond the registry.
- **CASP17 results on RNA and on moving shapes**, whose slides could not be read as text.
- **Full text of several journal papers** (rentosertib, the 2026 expert review, the antibody contest), read as abstracts, registry data or through a commentator.
- **Drug regulation of AI**, crops, and brain mapping.
- **Watermarks for designed proteins** (Google's SynthID Bio, September 2026) belong with a file on misuse that is not written yet.
