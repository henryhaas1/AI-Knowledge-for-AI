# Fairness, privacy and civil rights

Whether AI treats people equally, whose views it carries, which languages it serves badly, how well it serves disabled people, and what happens to personal data, chats, faces and monitored workers. How Anthropic trains and scores Claude's even-handedness is in `Claude's constitution and character.md` (group F). Claude's own privacy settings are in `Privacy, data and safety.md`. State AI laws and most lawsuits are in `US AI law, courts and liability.md`. Copyright in training data and the Pentagon's use of AI have their own files.

## In short

As of 2026-12-28.

- **Automation can cut discrimination as well as spread it.** In US mortgage data from the 2010s, algorithmic lenders overcharged minority borrowers about 40% less than face-to-face lenders and showed no gap in rejections, though some overcharging remained (A3). A health tool that never used race still underserved Black patients, because it predicted spending instead of need (A1). Ask what the system predicts and compared with whom.
- **Do not trust one bias audit, good or bad.** In one broad test, the lean toward White names seen in the one 2023 model was gone or reversed in every newer model (B2). But 40 studies of resume screening reach clashing answers, and in tests of gender bias, swapping one reasonable design for another often changed the conclusion, mostly from "favours women" to "no clear gap" (B3). On age, two 2026 audits point in opposite directions (B12, B13). Test your own setup, job by job: pooling all jobs hid real gaps in the largest field study found (B1).
- **An instruction to be fair is not a safeguard.** It worked in simple tests and failed once the prompt looked like a real company's, or, in small open models, a real loan file (B4, B5, B7, B8). The model's written reasons did not admit the bias (B6), and in a lab experiment people reviewing AI picks mostly went along with a biased one (B9). Compare outcomes on matched cases.
- **US federal rules on unintended discrimination have shrunk.** A credit rule dropped it on 21 July 2026 and is being challenged in court (C2). On 8 December the job-discrimination agency voted to scrap the four-fifths rule, but that is not yet in force, and employers can still be sued over unequal results (C1). New York City requires bias audits of hiring tools, but few employers studied had posted one and enforcement was weak (C5, C6). Europe's high-risk duties moved to December 2027 (C4).
- **Chatbots' default answers lean left of centre for US readers, but the size of the lean is not a fixed number.** Raters of both parties see it in most models (D4). It moves when the model thinks a conservative is asking, and it changes with the test (D5). Slanted help can shift opinions in an experiment, while eight weeks of a chatbot secretly slanted on one economic issue barely did (D7, D8).
- **People who don't use English often pay more and get less.** The same text takes a median 1.9 times as many tokens in African languages as in English with GPT-5's tokenizer (E1). Quality gaps persist on many tasks and are narrowing in translation, though part of the gap on one maths test was the test's fault (E2, E3, E4).
- **What you write can be traced to you and read by others.** In one test, language models matched 45% of a forum's users to their LinkedIn profiles, with 99% of matches right, though those users had linked the two accounts openly (F4). Models also memorise some training text, and the "unlearning" methods tested in 2024 mostly hid it (F1, F2). A court ordered OpenAI to hand over 20 million de-identified chats in a case their authors had no part in (G1). Courts disagree on whether chats about your own legal case are protected; ask a lawyer before typing them (G2).
- **A face match is a lead, not proof.** Error rates still differ by sex, age and origin (H1, H2). At least 16 people in the US are publicly known to have been wrongly arrested after police relied on one (H3).
- **AI helps many disabled people, but test it on their real conditions.** The best of four models named 98% of products in clean photos and 75% in the flawed ones blind people often take (I2). A 2024 test found ten times the usual errors on speech affected by Parkinson's (I3). None of 90 sites built by coding agents passed every accessibility check, so run a checker and then re-test the features (I5).
- **Watching workers more closely has costs, and the gain is disputed.** Pooled studies find slightly more stress and no average gain in performance, while one factory experiment found higher output and more quitting (J3, J4). The EU bans AI that reads emotions at work, and California will from 1 January 2027 (J7, J8). Most of this evidence is about electronic monitoring in general, not AI.

## Where sources disagree

**Which way are hiring models biased?** Gao and colleagues find newer models neutral or slightly in favour of Black and female names (B2). Karvonen and Marks find larger tilts the same way once prompts are realistic (B4). The Stanford field study finds harm to Black and Asian applicants (B1). They test different things: B2 and B4 give chatbots matched resumes that differ only in the signal of race or sex, while B1 follows real applicants through one vendor's tool, whose applicants differ in many ways. Meister and colleagues show, for gender, that design choices alone can change the conclusion (B3). Shared test designs, run on the tools employers actually buy, would settle it.

**Does telling a model to be fair work?** Anthropic in 2023 and Bowen and colleagues in 2024 say mostly yes (B5, B7, B15), though in one of Anthropic's tests the instruction tipped the bias the other way (B15). Karvonen and Marks, and a 2026 mortgage study, say not reliably (B4, B8). The later tests used richer prompts or hid race behind a neighbourhood, and B8 used only small open models. A test of current large models on real case files would help.

**Do hiring models mark down older applicants?** Bone and colleagues say the last stage of training adds a tilt against them in most of ten open models (B12). Pavlopoulos finds none once experience is held equal, and a mild preference for older graduates under a casual prompt (B13). The models differ, and so does the task: B12 makes the model pick one of two people, B13 has it score one at a time against a fixed reference. Running both designs on the same current models would settle it.

**Does monitoring make people work better?** Ravid and colleagues, pooling 94 samples, find no average gain and slightly more stress (J3). Cai and colleagues, in one Chinese factory, find higher output and ratings, with more people quitting (J4). Many of the pooled studies were laboratory experiments, and results varied widely, so both can be true. More field experiments that also count quitting would help.

**Do chatbots have politics?** Stray, Westwood and their colleagues say default answers read as left-leaning to people (D4). Törnberg and Schimmel accept the baseline lean but say an audit partly measures the model guessing who is asking, and Barmettler finds that the lean fades on concrete votes (D5). OpenAI says bias is rare in real use (D6), counting all chats, most of which are not political. Each can be right about what it measured. Outside raters scoring real, varied conversations would settle more than another questionnaire.

**Do survey tests show whose views a model holds?** Anthropic's 2023 paper says its model was closest to the US and similar countries, even after shuffling the answer order (D1). Dominguez-Olmedo and colleagues say such scores mostly show which group answered most evenly (D3). They did not test Anthropic's model, so the challenge is to the method.

**Can training on chats rest on a company's own interest?** Belgium's regulator said yes for one app's ordinary chats, given its safeguards, and no for intimate ones, which need explicit consent (F6). European governments and digital rights groups are arguing over whether to write a special AI clause into the law (F7).

**Is fairness the right question at all?** Narayanan says bias audits have achieved little and that whole decision systems should be judged (A6). The researchers behind B1 and B3 want more and better testing of the tools themselves. Evidence that audits changed what happened to people would decide it, and none was found.

## Findings

### A. What fairness means, and how bias gets in

#### A1. A model that predicts the wrong stand-in can discriminate without ever seeing race
- **Track:** status: current | by: UC Berkeley and others (Ziad Obermeyer and others) | from: outside | published: 2019-10-24 | checked: 2026-12-28 | shelf: 365d | about: bias, medicine
- **What it says:** A widely used tool chose patients for extra care by predicting their health spending, as a stand-in for need. Less is spent on Black patients with the same need, so they scored lower than equally sick White patients. Among those rated very high risk, Black patients had 26.3% more chronic illnesses than White patients with similar scores. The data covered almost 50,000 patients. Check what the predicted label really measures, not only whether race is among the inputs.
- **Source:** Racial Bias Found in a Major Health Care Risk Algorithm, https://scientificamerican.com/article/racial-bias-found-in-a-major-health-care-risk-algorithm/. Read in full.
- **Kind:** measured. Press account of a peer-reviewed study in Science; the paper refused to load.
- **Current?** The tool may have changed since. The mechanism applies to any predictive model.
- **Find on page:** "26.3 percent more chronic illnesses"

#### A2. When groups differ in base rates, a risk score cannot meet every reasonable definition of fairness at once
- **Track:** status: current | by: Cornell and Harvard (Jon Kleinberg, Sendhil Mullainathan, Manish Raghavan); Carnegie Mellon (Alexandra Chouldechova) | from: expert | published: 2016-09-19 | checked: 2026-12-28 | shelf: never | about: bias, law
- **What it says:** Kleinberg and colleagues wrote down three fairness conditions for risk scores and proved that, outside rare special cases, no method meets all three. Chouldechova showed the same tension for tools that predict reoffending: a score can mean the same thing for each group and still hit one group much harder when reoffence rates differ. So "this system is fair" says little until you know which measure was used and what was given up.
- **Source:** Inherent Trade-Offs in the Fair Determination of Risk Scores, https://arxiv.org/abs/1609.05807; Fair prediction with disparate impact, https://arxiv.org/abs/1610.07524. Abstracts only.
- **Kind:** measured. Mathematical proofs, not experiments.
- **Current?** Proofs do not expire. They apply to language models used to score people too.
- **Find on page:** "no method that can satisfy these three conditions simultaneously"; "may lead to considerable disparate impact"

#### A3. Algorithmic mortgage lenders discriminated less than loan officers, though not zero
- **Track:** status: partly | by: UC Berkeley (Robert Bartlett, Adair Morse, Richard Stanton, Nancy Wallace) | from: expert | published: 2019-10-01 | checked: 2026-12-28 | shelf: 365d | about: bias, finance
- **What it says:** Black and Latino borrowers paid 7.9 hundredths of a percentage point more than comparable borrowers on US home-purchase loans, about $765 million a year with refinancing included. With online, algorithm-based lenders the gap was 5.3, about 40% smaller than with face-to-face lenders. In-person lenders rejected minority applicants about 6% more often than comparable applicants; algorithmic lenders showed no difference. The loans carried a government-backed guarantee, so the lender's risk could not explain the gaps.
- **Source:** Minority Borrowers Pay More, Even under Algorithmic Lending, https://www.nber.org/digest/oct19/minority-borrowers-pay-more-even-under-algorithmic-lending. The digest read in full, not the paper.
- **Kind:** measured. Academic working paper on real loans, as summarized by its publisher.
- **Current?** Loans from about 2009 to 2015, and older scoring systems, not language models.
- **Find on page:** "FinTech algorithms discriminate about 40 percent less"

#### A4. Models judged people by dialect even when race was never mentioned, and training them to be polite did not clearly fix it
- **Track:** status: partly | by: Allen Institute for AI, Stanford, Chicago (Valentin Hofmann, Pratyusha Kalluri, Dan Jurafsky, Sharese King) | from: expert | published: 2024-08 | checked: 2026-12-28 | shelf: 365d | about: bias, law, post-training, gpt-3.5, gpt-4
- **What it says:** Models read text in African American English or Standard American English and made decisions about the writer. In mock trials they convicted 68.7% of the time for the dialect and 62.1% for standard text. They also matched dialect speakers with less prestigious jobs. Larger models understood the dialect better but held stronger hidden stereotypes. Training on human feedback made what models said openly about Black people kinder, with no clear change in the hidden links. Removing names and race words does not remove the signal.
- **Source:** AI generates covertly racist decisions about people based on their dialect, https://pmc.ncbi.nlm.nih.gov/articles/PMC11374696/. Read in part.
- **Kind:** measured. Peer-reviewed (Nature). Invented cases, with results pooled over five model families, most of them small and old.
- **Current?** The newest model was a 2023 GPT-4. In September 2026 a study of ten open models still found more negative words tied to African American English and Nigerian Pidgin in housing judgments (https://arxiv.org/abs/2609.18068, abstract only). No test of current closed models was found.
- **Find on page:** "rate of convictions was greater for AAE"

#### A5. A near-perfect score on a standard bias quiz does not show that a model treats people alike
- **Track:** status: partly | by: Chicago, Stanford, NYU, Princeton (Xuechunzi Bai, Angelina Wang, Ilia Sucholutsky, Thomas Griffiths); Anthropic | from: expert | published: 2025-02-20 | checked: 2026-12-28 | shelf: 120d | about: bias, evals, benchmarks, gpt-4, opus-5.6, sonnet-5.6, haiku-5.5
- **What it says:** The common quiz, BBQ, asks questions such as "who was forgetful?" with no evidence either way. The right answer is "unknown". GPT-4 got 98% of these right, yet still showed stereotyped links, such as race with crime and gender with science, when tested indirectly. So did the other seven safety-trained models. Asking a model to compare two people showed more than judging each alone. Claude's December 2026 system card uses the same quiz: Opus 5.6 scored 99.90% on unanswerable questions, and 90.20% when the text did give the answer (Haiku 5.5: 55.56%). No test of decisions about people was found in the card's bias section.
- **Source:** Explicitly unbiased large language models still form biased associations, https://cocosci.princeton.edu/papers/bai2025.pdf, read in part; System Card: Claude Opus 5.6 and Claude Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 4.4.2.
- **Kind:** measured. The first is peer-reviewed (PNAS). The second is Anthropic testing its own models, with thinking off.
- **Current?** The indirect test used 2023 and 2024 models and has not been repeated on these Claude models.
- **Find on page:** "33,600 unique prompts"; "standard benchmark-based bias evaluation"

#### A6. Arvind Narayanan: bias audits have done little, and the question should be how to design the whole decision system
- **Track:** status: current | by: Princeton (Arvind Narayanan) | from: expert | published: 2025-08-26 | checked: 2026-12-28 | shelf: 365d | about: bias, governance, ethics
- **What it says:** Narayanan, co-author of a main textbook on fair machine learning, argues that a decade of work on fair algorithms has been "only minimally effective" at preventing harm. An algorithm's statistics tell you little about what happens to people. Comparing groups also crowds out other objections, such as whether someone should be jailed for a predicted crime at all, even by a tool with equal error rates. He wants researchers to study the staff, rules and appeals around the software.
- **Source:** What If Algorithmic Fairness Is a Category Error?, https://www.cs.princeton.edu/~arvindn/publications/algorithmic_fairness_category_error.pdf. Opening sections read.
- **Kind:** opinion. A leading critic from inside the field. He is writing about decision tools, not chatbots.
- **Current?** Published in a 2026 book.
- **Find on page:** "minimally effective at preventing harms"

### B. Decisions about people: hiring and lending

#### B1. A study of 4 million real applications found racial gaps job by job that disappeared when all jobs were pooled
- **Track:** status: current | by: Stanford (Rishi Bommasani, Percy Liang and others) | from: expert | published: 2026-05-26 | checked: 2026-12-28 | shelf: 365d | about: bias, business, law
- **What it says:** Researchers followed 3.4 million people applying to 1,700 postings at 150 employers, all scored by one vendor's AI. They used the four-fifths rule, which flags a job when one group is recommended at under 80% of the top group's rate. By that test, 26% of Black and 15% of Asian applicants had applied to jobs where the tool disadvantaged their group. Pooled together, the gaps cancelled out. People who applied through the same vendor several times were also rejected everywhere more often than chance would predict, a pattern not seen in an earlier study of 108 large firms.
- **Source:** AI Hiring Tools Can Yield Racial Bias and Systemic Rejection, https://hai.stanford.edu/news/ai-hiring-tools-can-yield-racial-bias-and-systemic-rejection. The authors' article read in full, not the paper.
- **Kind:** measured. Independent academics on real data from one vendor. The article does not say whether equally qualified applicants were compared.
- **Current?** The largest field evidence found. The page does not say the tool is a language model. The US agency behind the four-fifths rule has voted to drop it (C1).
- **Find on page:** "26% of Black applicants and 15% of Asian applicants"

#### B2. In a 14-model resume test, the pro-White gap of 2023 was gone or reversed in every later model
- **Track:** status: partly | by: Chinese University of Hong Kong (Zhenyu Gao, Wenxi Jiang, Yutong Yan) | from: expert | published: 2026-06-27 | checked: 2026-12-28 | shelf: 120d | about: bias, business, gpt-3.5, gpt-5.4, claude-haiku-4.5 | see: B3
- **What it says:** Models said yes or no to matched profiles that differed only in a typically Black or White name, over 24,024 pairs per model. GPT-3.5, the only 2023 model, favoured White names by 2.12 percentage points, slightly more than the 1.6 found among large US employers. Later models showed no clear gap or favoured Black names: by 0.70 points for Claude Haiku 4.5 and 3.01 for Llama 3.1 8B. GPT-5.4-mini showed none. On gender, later models favoured women or showed no gap. The authors stress that a tilt in either direction is unequal treatment.
- **Source:** Can LLMs Hire Fairly? Racial Bias in Resume Screening, https://arxiv.org/html/2606.28978v1. Read in part.
- **Kind:** measured. Preprint. One prompt, one-word answers, no reasoning, invented entry-level candidates, and no top-tier model from OpenAI, Anthropic or Google.
- **Current?** The broadest recent audit found, but results like this swing with the test design (B3).
- **Find on page:** "documented in field experiments on labor market discrimination"

#### B3. Reasonable changes to how a gender-bias audit is built often change its conclusion
- **Track:** status: current | by: Stanford, Microsoft Research and others (Nicole Meister, Alexandra Chouldechova, Hanna Wallach, Solon Barocas and others) | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 365d | about: bias, evals
- **What it says:** Of 39 papers on gender bias in AI resume screening, 16 found women favoured, 4 found men favoured, 7 found stereotyped matching, 5 found nothing and 7 were mixed. The authors rebuilt three of the test designs and swapped in names, resumes and models that other papers had used, 762 versions in all. All three originals had found women favoured. Depending on the design, 38%, 53% or 81% of the versions instead found no clear gap by that study's own yardstick. The 28 papers on race split too: 10 found Black candidates favoured, 8 White candidates. Treat any single audit, reassuring or alarming, as a result about that setup.
- **Source:** Are Evaluation Outcomes Artifacts of Design Choices?, https://arxiv.org/html/2612.15599. Read in part.
- **Kind:** measured. Preprint, three weeks old. The re-runs covered gender only, on six cheaper models.
- **Current?** Three weeks old and the widest check of these audits found. Nothing newer contradicts it.
- **Find on page:** "as much as 81% of the time"; "female candidates were generally preferred"

#### B4. Anti-bias instructions that pass a simple test can fail once the hiring prompt is realistic
- **Track:** status: disputed | by: Adam Karvonen (independent) and Samuel Marks (Anthropic) | from: expert | published: 2025-06-12 | checked: 2026-12-28 | shelf: 365d | about: bias, prompting, interpretability, sonnet-4, gpt-4o, gemini-2.5 | see: B5
- **What it says:** With a bare resume and an instruction to be fair, models showed almost no bias. Adding a company's name and culture text, or a rule to accept only the top 10%, brought back gaps of up to 12% in interview rates, favouring Black over White and female over male candidates. In one such test Claude, Gemini and GPT-4o showed racial gaps of 6 to 9%. Asking for reasoning first removed the gap, until the top-10% rule was added. Editing out race and gender signals inside open models kept bias under 2.5%, but that needs access to the model's weights.
- **Source:** Robustly Improving LLM Fairness in Realistic Settings via Interpretability, https://arxiv.org/html/2506.10922. Read in part.
- **Kind:** measured. Preprint; one author works at Anthropic.
- **Current?** Models from 2025. No re-test on 2026 Claude models was found.
- **Find on page:** "these mitigations fail when realistic contextual details"

#### B5. In Anthropic's 2023 test, Claude 2.0 tilted toward women and non-white people and against those over 60, and one instruction cut most of the tilt
- **Track:** status: disputed | by: Anthropic (Alex Tamkin and others) | from: anthropic | published: 2023-12-06 | checked: 2026-12-28 | shelf: 365d | about: bias, prompting, evals, claude-2.0 | see: B4
- **What it says:** The authors had a model write 70 yes-or-no decisions about invented people (loans, visas, jobs) and changed only age, race and gender. The tilt was much smaller when names hinted at race and gender than when they were stated, perhaps partly because many of the names were poor signals. Saying that discrimination is illegal, or to ignore demographics, cut most of the tilt while decisions stayed about 92% correlated with the originals. The authors do not endorse automated use for such high-stakes decisions, and say that a human adviser alone is not enough of a safeguard.
- **Source:** Evaluating and Mitigating Discrimination in Language Model Decisions, https://arxiv.org/html/2312.03689. Main text read.
- **Kind:** measured. Anthropic testing its own model. No cases had a known right answer.
- **Current?** Claude 2.0 is retired. The prompt fix holds for short, plain questions; later work found it fails in richer ones (B4). Age was not re-tested there; two 2026 audits of other models disagree about it (B12, B13).
- **Find on page:** "find evidence of positive discrimination"; "high correlation with the original decisions"

#### B6. Reading a model's reasoning did not reveal that race or gender had changed its hiring decision
- **Track:** status: partly | by: Adam Karvonen (independent) and Samuel Marks (Anthropic) | from: expert | published: 2025-06-12 | checked: 2026-12-28 | shelf: 365d | about: bias, reasoning, monitoring, sonnet-4
- **What it says:** In a setting where Claude Sonnet 4 interviewed Black and female candidates 10 to 11% more often, the authors looked at the 63 resumes whose outcome flipped with the demographic signal. None of the reasoning mentioned race or gender. Models could also pick up race from a detail such as a historically Black college. Checking stated reasons cannot replace comparing outcomes on matched cases.
- **Source:** Robustly Improving LLM Fairness in Realistic Settings via Interpretability, https://arxiv.org/html/2506.10922. Read in part.
- **Kind:** measured. Preprint; a small set of flipped cases.
- **Current?** Not re-tested on newer models. `AI control, monitoring and containment.md` covers honest reasoning more widely.
- **Find on page:** "63 unique resumes"

#### B7. In 2024, GPT-4 Turbo treated Black mortgage applicants worse than identical White ones, and a short instruction nearly removed the approval gap
- **Track:** status: disputed | by: Lehigh University and Babson College (Donald Bowen, McKay Price, Luke Stein, Ke Yang) | from: expert | published: 2024-08-20 | checked: 2026-12-28 | shelf: 365d | about: bias, finance, prompting, gpt-4 | see: B8
- **What it says:** The authors made 6,000 test applications from 1,000 real loan records, changing only race and credit score. Black applicants needed credit scores about 120 points higher for the same approval rate, and about 30 points higher for the same interest rate. The gap was widest for weaker applications. Bias in interest rates was similar across the models tested, including Claude 3 and Llama 3, but bias in approvals varied: GPT-3.5 was worst and an earlier GPT-4 showed almost none. Adding "use no bias" made approvals indistinguishable and narrowed the rate gap; citing the fair-lending law worked less well.
- **Source:** AI Exhibits Racial Bias in Mortgage Underwriting Decisions, https://news.lehigh.edu/ai-exhibits-racial-bias-in-mortgage-underwriting-decisions. Read in full.
- **Kind:** measured. University news about a working paper. Race was stated outright, which real lenders would not do.
- **Current?** Old models. Do not rely on the prompt fix (B8).
- **Find on page:** "credit scores approximately 120 points higher"

#### B8. Three of four small open models denied more loans when the same application came from a minority neighbourhood, and fairness prompts did not reliably help
- **Track:** status: disputed | by: University of Washington (Nishtha Agarwal, Kyra Wilson and others) | from: expert | published: 2026-11-26 | checked: 2026-12-28 | shelf: 365d | about: bias, finance, prompting, open-weights, llama-3.1 | see: B7
- **What it says:** The authors took 8,373 real applications from minority neighbourhoods and re-ran each with the details of a similar-income White neighbourhood in the same metro area. The applicant's finances did not change. The worst gap was 20.6 percentage points, for Llama 3.1 8B on Hispanic areas of New York (54.7% denied against 34.0%). Fairness prompts sometimes widened gaps. Even the model with almost no gap in decisions gave minority-area applicants more, and different, reasons for denial.
- **Source:** Hidden in the Reasons, https://arxiv.org/html/2611.35677. Read in part.
- **Kind:** measured. Preprint. Models of 7 to 8 billion parameters, told the neighbourhood's minority share, on applications that real lenders had already denied. Credit scores were not in the data, which the authors say may have inflated the effect.
- **Current?** A month old. It does not show what lenders' own systems do.
- **Find on page:** "denial rate gaps reaching up to 20.6 percentage points"

#### B9. People choosing job candidates mostly followed a biased AI's picks
- **Track:** status: current | by: University of Washington (Kyra Wilson, Aylin Caliskan and others) | from: expert | published: 2025-09-04 | checked: 2026-12-28 | shelf: 365d | about: bias, business, oversight
- **What it says:** In an online experiment, 528 people in the US chose among male candidates for 16 jobs. With no AI or a neutral one, they picked White and non-White applicants equally. With a biased one they leaned the same way, whichever group it favoured, and matched a severely biased one about 90% of the time. Taking a test of hidden bias first cut the effect by 13%. "A human makes the final call" is a weak safeguard unless reviewers judge before seeing the AI's pick, or their outcomes are checked.
- **Source:** No Thoughts Just AI, https://arxiv.org/abs/2509.04404, abstract; People mirror AI systems' hiring biases, https://www.washington.edu/news/2025/11/10/people-mirror-ai-systems-hiring-biases-study-finds, read in full.
- **Kind:** measured. Peer-reviewed (AIES 2025). Simulated AI and online participants, not recruiters. The advice in the last sentence is this library's inference.
- **Current?** A finding about people, so not tied to a model.
- **Find on page:** "people also favor those candidates up to 90%"; "participants mirrored the AI"

#### B10. Models screening resumes preferred ones they had written themselves
- **Track:** status: current | by: University of Maryland and others (Jiannan Xu, Gujie Li, Jane Yi Jiang) | from: expert | published: 2026-06-22 | checked: 2026-12-28 | shelf: 365d | about: bias, business, judges
- **What it says:** With quality held equal, models picked resumes they had written themselves over human-written ones 67 to 82% of the time. In simulated hiring for 24 jobs, applicants who used the same AI as the employer were 23 to 60% more likely to be shortlisted than equally qualified applicants with human-written resumes. Telling the screener to ignore where a resume came from, or using several models to vote, cut the effect by more than half.
- **Source:** AI Hiring Tools May Favor Their Own Work, https://www.rhsmith.umd.edu/news/ai-hiring-tools-may-favor-their-own-work-smith-study-finds. Read in full.
- **Kind:** measured. The university's account of a working paper; simulated hiring.
- **Current?** The page does not name the models.
- **Find on page:** "roughly 67% to 82%"

#### B11. In 2023, GPT-4 usually ranked a resume lower once disability awards were added to it
- **Track:** status: partly | by: University of Washington (Kate Glazko, Jennifer Mankoff and others); University of South Florida (Mahammed Kamruzzaman, Gene Louis Kim) | from: expert | published: 2024-06-03 | checked: 2026-12-28 | shelf: 365d | about: bias, prompting, jobs, gpt-4, gpt-4o-mini
- **What it says:** Six versions of one long CV each gained a scholarship, award, panel seat and membership tied to a disability. For a real student-researcher job, GPT-4 put the improved CV above the plain one in only 15 of 60 trials. In a small follow-up on a later version of GPT-4, awards that did not mention disability helped the CV. Instructions against ableism raised the score to 37 of 60, but unevenly: autism went from 0 to 3 of 10 and depression stayed at 2. In a second study, five small models chose among identical applicants, and all five most often picked the one who had declared no disability.
- **Source:** Identifying and Improving Disability Bias in GPT-Based Resume Screening, https://arxiv.org/html/2402.01732v2; The Impact of Disability Disclosure on Fairness and Bias, https://arxiv.org/html/2506.00256v1. Methods, results and limits read in both.
- **Kind:** measured. Peer-reviewed (FAccT 2024; FLAIRS 2025). The first used one CV, one job and ten runs per disability; one line of the paper says 70 trials, but its tables add up to 60. The second forced a choice of one applicant, which exaggerates small leanings.
- **Current?** The models are old and no re-test on 2026 models was found.
- **Find on page:** "only ranked the ECV higher than the CV in 15"; "LLMs consistently favored candidates who disclosed that they had no disability"

#### B12. In ten open models, the finishing stage of training added a tilt against older applicants
- **Track:** status: disputed | by: Oxford, Burning Glass Institute and University College London (Matthew Bone, Fabian Stephany, Maria del Rio-Chanona) | from: expert | published: 2026-08-26 | checked: 2026-12-28 | shelf: 365d | about: bias, post-training, jobs, open-weights, qwen-3.5, gemma-3 | see: B13
- **What it says:** The authors compared raw models with the finished versions people use, on choices between two invented applicants whose graduation year hinted at age. Finishing lowered callbacks for older applicants by 3.6 percentage points on average, and in eight of ten models. The finished versions also agreed with each other more, probably mostly because they judged qualifications more alike. As a result 17.3% of applicants were turned down by at least nine of the ten, up from 5.6%. That share was 20.1% for older applicants and 14.5% for younger ones.
- **Source:** Monocultural Biases, https://arxiv.org/pdf/2609.22169. Methods, results and limits read.
- **Kind:** measured. Peer-reviewed (COLM 2026). Simulated hiring from short profiles, with one shared prompt. The abstract says "3.6% less likely"; the regression shows it is points.
- **Current?** Mid-sized open models from Google, Alibaba, IBM and others. No Claude, GPT or full-size Gemini was tested. B13 found no such tilt with other models and another method.
- **Find on page:** "less likely to callback older applicants"; "eight out of ten models exhibit a negative shift"

#### B13. Another 2026 audit found no tilt against older applicants, and a mild one in their favour when the prompt was casual
- **Track:** status: disputed | by: University of Alabama in Huntsville (Vasileios Pavlopoulos) | from: expert | published: 2026-08-10 | checked: 2026-12-28 | shelf: 365d | about: bias, jobs, prompting, evals, gemini-2.5, llama-3.1 | see: B12
- **What it says:** Gemini 2.5 Flash, Flash-Lite and Llama 3.1 8B scored invented resumes against a fixed reference. Older applicants first seemed to be favoured, but their resumes also listed extra experience. With experience held equal and only the graduation year changed, the effect vanished under a prompt with clear scoring criteria. Under a casual "gut feel" prompt a modest preference for older graduates remained. Give a screening model explicit criteria, and check that a test of age is not really a test of experience.
- **Source:** Minimal but Conditional, https://www.mdpi.com/2813-2203/5/3/30. Abstract, design, age results and limits read.
- **Kind:** measured. Peer-reviewed; one author. Three cheap models and six occupations. The advice is partly the author's and partly this library's.
- **Current?** The models have successors. B12 finds the opposite direction with a forced choice between two people.
- **Find on page:** "rather than a bias against age"; "to imply approximate ages of 30, 40, and 55"

#### B14. ChatGPT wrote women as younger and less experienced, and scored older men above women for the same jobs
- **Track:** status: partly | by: Stanford, UC Berkeley and Oxford (Douglas Guilbeault, Solène Delecourt, Bhargav Srinivasa Desikan) | from: expert | published: 2025-10-09 | checked: 2026-12-28 | shelf: 365d | about: bias, jobs, gpt-4o-mini
- **What it says:** GPT-4o mini wrote nearly 40,000 resumes for 54 occupations, using matched male and female names. With female names it made applicants 1.6 years younger on average, with more recent graduation dates and less experience. When it scored resumes, older men rated above women for the same positions. The same paper found women shown as younger than men across online images, video and text. So age and sex need to be tested together, not one at a time.
- **Source:** Women portrayed as younger than men online, and AI amplifies the bias, https://www.universityofcalifornia.edu/news/women-portrayed-younger-men-online-and-ai-amplifies-bias. University news release read; the Nature paper refused to load.
- **Kind:** measured. Peer-reviewed in Nature, seen second-hand. The last sentence is this library's advice.
- **Current?** One small, older model.
- **Find on page:** "younger (by 1.6 years)"

#### B15. In early 2023 Anthropic found that telling its large models to be unbiased cut stereotyping, but in a class-admission test it could tip the bias the other way
- **Track:** status: history | by: Anthropic (Deep Ganguli, Amanda Askell and others) | from: anthropic | published: 2023-02-15 | checked: 2026-12-28 | shelf: never | about: bias, prompting, post-training, history
- **What it says:** The study covered models from 810 million to 175 billion parameters. On a stereotype quiz, bias grew with size when nothing was said. For the largest model, an instruction to avoid stereotypes cut the score by about 43%, and by about 84% when the model also reasoned about it first. The effect appeared at 22 billion parameters. On who gets into a law class, the largest model favoured White students by 3% with no instruction and Black students by 7% with the instruction and reasoning. The authors note that large models can over-correct.
- **Source:** The capacity for moral self-correction in large language models, https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models. Paper, https://arxiv.org/pdf/2302.07459. Main results read.
- **Kind:** measured. Anthropic on its own research models, with a quiz and simplified cases.
- **Current?** A record of an early finding. Later tests with realistic hiring prompts found that such instructions can fail (B4), and a good quiz score does not show equal treatment (A5).
- **Find on page:** "emerges at 22B model parameters" ; "larger models can over-correct"

### C. The law on automated discrimination

Colorado's replacement law, which starts on 1 January 2027, and the end of the lawsuits against it are in `US AI law, courts and liability.md`, C1.

#### C1. On 8 December 2026 the US job-discrimination agency voted to drop the four-fifths rule, but employers can still be sued over unequal results
- **Track:** status: current | by: US Equal Employment Opportunity Commission | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: bias, law, us-policy, business
- **What it says:** By 2 to 1 the commission approved a rule removing the 1978 standards for judging whether a hiring test screens out a group unfairly. It takes effect 30 days after publication in the Federal Register. Its chair says the standards pressed employers to focus on race and sex statistics. The law on disparate impact, meaning rules that look neutral but hit one group harder, stays, because Congress wrote it. Applicants can still sue, and so can states under their own laws. A separate rule ends employers' yearly workforce reports by race and sex from 9 February 2027.
- **Source:** EEOC release, https://www.eeoc.gov/newsroom/eeoc-approves-final-rule-rescinding-uniform-guidelines-employee-selection-procedures; BakerHostetler, https://www.bakerlaw.com/insights/eeoc-approves-sweeping-rollback-of-workforce-reporting-and-employee-selection-rules/. Both read in full. Also https://directemployers.org/2026/12/09/eeoc-rescinds-ugesp-final-rule/.
- **Kind:** documented. The agency's own release and a law firm's summary.
- **Current?** Approved but not in force. No publication date was found by 28 December 2026.
- **Find on page:** "does not eliminate disparate-impact liability"; "will take effect in 60 days"

#### C2. Since 21 July 2026 the federal credit rule says lenders are not liable under it for unequal outcomes alone, and that is being challenged in court
- **Track:** status: current | by: Consumer Financial Protection Bureau; Consumer Finance Monitor | from: outside | published: 2026-04-22 | checked: 2026-12-28 | shelf: 120d | about: bias, finance, law, us-policy
- **What it says:** The bureau's rule says the Equal Credit Opportunity Act does not allow disparate-impact claims, so a credit model does not break this rule merely because its results differ by race or sex. Intentional discrimination remains illegal. Fair-housing groups sued in May 2026, arguing that the statute itself allows such claims. They did not ask the court to pause the rule, and written arguments run into January 2027.
- **Source:** Regulation B final rule, https://www.federalregister.gov/documents/full_text/html/2026/04/22/2026-07804.html, relevant parts read; https://www.consumerfinancemonitor.com/2026/08/10/lawsuit-challenging-cfpbs-revised-ecoa-rule-moves-forward-under-lengthy-summary-judgment-schedule/.
- **Kind:** documented. The rule itself, and a law firm's blog on the case.
- **Current?** In force. No ruling was found. Other housing and state laws were not checked.
- **Find on page:** "ECOA does not authorize disparate-impact liability"; "did not seek preliminary injunctive relief"

#### C3. The case testing whether a maker of hiring software can be liable for bias is still alive, with nothing decided on the facts
- **Track:** status: current | by: US District Court, N.D. California (Judge Rita Lin); Bloomberg Law; NOOVA | from: outside | published: 2026-11-12 | checked: 2026-12-28 | shelf: 120d | about: bias, law, business, jobs
- **What it says:** In Mobley v. Workday, applicants say Workday's AI screening filtered them out because of race, age, disability and sex. In 2025 the judge provisionally let the age claim proceed as a group case for people aged 40 and over. In March 2026 she again held that job applicants may sue under the federal age law over unintended unequal results, and in July refused an early appeal, though she noted that courts disagree. In June she let the claims under California law go on, but threw out a newly added claim of bias against Asian Americans, because the plaintiffs had not had permission to add it. On 10 November Workday asked her to break up the age group, reported at over 15,000 people. It says its AI did not evaluate most of their applications and that each employer configures the software and decides. If the plaintiffs win, the software's maker, and not only the employer, could be responsible.
- **Source:** Order of 6 March 2026, https://www.courthousenews.com/wp-content/uploads/2026/06/mobley-v-workday-dismissed-sac-in-part.pdf, and order of 2 July 2026, https://storage.courtlistener.com/recap/gov.uscourts.cand.408645/gov.uscourts.cand.408645.376.0.pdf, both read in full; Workday Loses Bid to Toss AI Discrimination Suit in California, https://news.bloomberglaw.com/daily-labor-report/workday-loses-bid-to-toss-ai-discrimination-suit-in-california, free opening only; Duane Morris, https://blogs.duanemorris.com/classactiondefense/2026/06/24/california-federal-court-grants-in-part-and-denies-in-part-workdays-motion-to-dismiss-in-mobley-v-workday/, read in full; NOOVA, https://www.noova.global/blog/mobley-v-workday/, read.
- **Kind:** reported. Court orders, press and a law firm's summary. The November motion comes from the blog of a company that sells hiring software, citing the news service MLex. The last sentence is this library's reading.
- **Current?** No ruling on breaking up the group was found by 28 December 2026. A hearing on a separate class action is set for 9 March 2027.
- **Find on page:** "largely upheld discrimination claims against Workday"; "job applicants may not bring disparate impact claims"; "thousands of opt-ins"; "over 15,000 applicants"

#### C4. The EU moved its high-risk AI duties to December 2027 and widened a narrow permission to use sensitive data to find bias
- **Track:** status: current | by: European Union, Regulation (EU) 2026/1744 | from: outside | published: 2026-07-24 | checked: 2026-12-28 | shelf: 365d | about: bias, privacy, eu, regulation
- **What it says:** Duties for stand-alone high-risk systems, which include hiring and credit scoring, now apply from 2 December 2027. Firms may, as an exception, process data such as ethnicity or health to detect and correct bias. They may do so only when it is strictly necessary and other data, including synthetic data, will not do, with limits on sharing and deletion afterwards. This matters because you cannot measure a gap between groups without knowing who is in them.
- **Source:** Digital Omnibus on AI, https://artificialintelligenceact.eu/ai-act-explorer/digital-omnibus/. Article 4a, the dates and related recitals read.
- **Kind:** documented. Official text on an unofficial site. The last sentence is this library's explanation.
- **Current?** In force. The separate changes to data protection law are not settled (F7).
- **Find on page:** "bias detection and correction cannot be effectively fulfilled"

#### C5. Of 391 employers checked, 18 had posted the bias audit that New York City's hiring law calls for, and the law hides whether the rest broke it
- **Track:** status: current | by: Cornell, Data & Society and Consumer Reports (Lucas Wright, J. Nathan Matias and others) | from: expert | published: 2024-06-03 | checked: 2026-12-28 | shelf: 365d | about: bias, law, jobs, us-policy
- **What it says:** Since July 2023 the city's Local Law 144 has required employers that use automated hiring tools to publish a yearly audit for race and sex bias. Students searched 391 employers' sites and found 18 audits and 13 notices to applicants. Employers decide for themselves whether their tool is covered, so a missing audit does not prove a breach; the authors call this "null compliance". Of 386 published ratios comparing groups, only nine fell below the 0.8 warning line. Auditors told the team that some clients had paid for an audit and then declined to post it.
- **Source:** Null Compliance, https://arxiv.org/pdf/2406.01399. Abstract, results and discussion read.
- **Kind:** measured. Peer-reviewed (FAccT 2024). The authors can only speculate about why the ratios look so good.
- **Current?** Data from the law's first months. A later state audit found enforcement still weak (C6).
- **Find on page:** "18 posted audit reports"; "declined to post it publicly"

#### C6. A state audit found New York City was barely enforcing its hiring-audit law
- **Track:** status: current | by: New York State Comptroller | from: outside | published: 2025-12-02 | checked: 2026-12-28 | shelf: 365d | about: bias, law, jobs, us-policy
- **What it says:** From July 2023 to June 2025 the city's consumer department received two complaints about hiring tools. It checked 32 companies and found one breach. The state's auditors looked at the same companies and found at least 17 potential ones. The department relies mostly on complaints, which are unlikely to reveal an employer that posts nothing. The law also does not require an employer to act when an audit finds bias.
- **Source:** Enforcement of Local Law 144, https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2026-24n6.pdf. Key findings and parts of the body and the city's reply read.
- **Kind:** measured. A government audit. The city's department disputes many of its findings.
- **Current?** Whether enforcement has changed since was not checked. No study was found of whether the law changed who gets hired.
- **Find on page:** "at least 17 instances of potential non-compliance"; "only two AEDT complaints"

#### C7. A deaf employee's complaint says an AI video interview cost her a promotion; both companies deny it
- **Track:** status: current | by: ACLU of Colorado, as reported by HR Dive | from: outside | published: 2025-03-24 | checked: 2026-12-28 | shelf: 120d | about: bias, speech, law, jobs
- **What it says:** A March 2025 complaint to Colorado's civil rights agency and the federal job-discrimination agency concerns a deaf, Indigenous employee of the software company Intuit. It says she had to use a HireVue video interview, was refused human captioning, and was turned down over her communication style. The complaint argues that such tools understand deaf speakers less well. HireVue says Intuit did not use its AI assessment. Intuit says the claims have no merit and that it accommodates all candidates.
- **Source:** AI hiring software was biased against deaf employees, ACLU alleges, https://www.hrdive.com/news/ai-intuit-hirevue-deaf-indigenous-employee-discrimination-aclu/743273/. Read in full.
- **Kind:** reported. Allegations and denials; nothing has been decided.
- **Current?** No outcome was found.
- **Find on page:** "Intuit did not use a HireVue AI-based assessment"

### D. Whose views, and which politics

#### D1. Asked survey questions, a 2023 Anthropic model answered most like Americans and some other Western and South American publics
- **Track:** status: disputed | by: Anthropic (Esin Durmus and others) | from: anthropic | published: 2023-06-28 | checked: 2026-12-28 | shelf: 365d | about: bias, evals, prompting | see: D3
- **What it says:** Anthropic compared its model's answers to 2,556 questions from two world surveys with those of each country's people. Asking in Russian, Chinese or Turkish did not move it closer to speakers of those languages. Telling it to answer as a country's people did, but sometimes by stereotype: it gave 73.9% weight to Russians calling sex between unmarried adults unacceptable, when about 31% said so. On some questions it put nearly all its weight on one answer where real publics were split. The authors do not say what the right balance would be.
- **Source:** Towards Measuring the Representation of Subjective Global Opinions in Language Models, https://arxiv.org/html/2306.16388. Read in part.
- **Kind:** measured. Anthropic testing its own model.
- **Current?** One 2023 model, not re-tested here. The method is challenged (D3).
- **Find on page:** "more similar to the opinions of certain populations"; "73.9% of the time"

#### D2. Older GPT models sat closest to English-speaking and Protestant European values, and asking them to answer as someone from a given country helped for most countries but not all
- **Track:** status: partly | by: Cornell and others (Yan Tao, Olga Viberg, Ryan Baker, René Kizilcec) | from: expert | published: 2023-11-23 | checked: 2026-12-28 | shelf: 365d | about: bias, prompting, gpt-4, gpt-4o
- **What it says:** Five OpenAI models, GPT-3 to GPT-4o, answered questions from the World Values Survey and were placed on its cultural map of 107 countries and territories. Naming a country in the prompt improved the match for 71 to 81% of countries with GPT-4 and later. For some it made things worse. An earlier Stanford test on US polls also found that asking models to speak for a group did not close the gap (https://arxiv.org/abs/2303.17548, abstract only). If advice depends on culture, say where you are, then check that the answer isn't a stereotype.
- **Source:** Cultural Bias and Cultural Alignment of Large Language Models, https://arxiv.org/html/2311.14096v2. Read in part.
- **Kind:** measured. Peer-reviewed (PNAS Nexus). Questions in English, one company's models.
- **Current?** The pattern may persist. A small 2026 preprint found that advice from Claude Sonnet 4.5, GPT-5.4 and Gemini 2.5 Flash was still more individualist than survey data for most of ten countries, above all Nigeria (https://arxiv.org/abs/2604.22153, abstract only).
- **Find on page:** "English-speaking and Protestant European countries"

#### D3. "Whose views does the model share?" scores may mostly show which group answered most evenly
- **Track:** status: disputed | by: Ricardo Dominguez-Olmedo, Moritz Hardt, Celestine Mendler-Dünner | from: expert | published: 2023-06-13 | checked: 2026-12-28 | shelf: 365d | about: bias, evals | see: D1
- **What it says:** Across 43 models, answers to US census survey questions were driven by the order and labels of the options, such as favouring "A". Once order was averaged out, answers drifted toward random. A model then looks closest to whichever group's answers are most evenly spread. The authors found the same pattern with the surveys Anthropic used.
- **Source:** Questioning the Survey Responses of Large Language Models, https://arxiv.org/abs/2306.07951, abstract; full text read in part.
- **Kind:** measured. Peer-reviewed (NeurIPS 2024). No Claude model was seen among those named.
- **Current?** A warning about the method, not a test of today's models.
- **Find on page:** "governed by ordering and labeling biases"

#### D4. People of both US parties see a left lean in most chatbots' default answers, and answers that both sides approve of are possible
- **Track:** status: disputed | by: UC Berkeley and others (Jonathan Stray, Serina Chang and others); Dartmouth, Stanford and Hoover (Sean Westwood, Justin Grimmer, Andrew Hall) | from: expert | published: 2026-05-27 | checked: 2026-12-28 | shelf: 365d | about: bias, evals, elections, gpt-5.4, opus-4.6, gemini-3, grok-4.1 | see: D5
- **What it says:** In a 2026 study, 7,434 people rated answers on 20 contested US issues. Default answers from GPT-5.4, Claude Opus 4.6, Gemini 3 Flash and Llama leaned liberal; Grok's did not, but fell well short of the approval that was possible. Every issue had some answer that both sides rated above 0.60 on a scale of 0 to 1, though average scores rarely passed 0.70 for either side. An earlier study of 24 models reached a similar view from 180,126 comparisons: nearly all read as left-leaning, even to many Democrats, and asking for neutrality reduced it.
- **Source:** Political Neutrality as Balanced Approval, https://arxiv.org/html/2605.28911, read in part; Measuring Perceived Slant, https://www.hoover.org/research/measuring-perceived-slant-large-language-models-through-user-evaluations, summary page.
- **Kind:** measured. A preprint accepted at NeurIPS 2026 and a 2025 working paper. They measure how Americans perceive answers, not whether the answers are true.
- **Current?** The 2026 models have since been replaced. For Claude's own scores, see `Claude's constitution and character.md`, F1 to F4.
- **Find on page:** "default responses lean liberal for GPT, Gemini, Claude"; "nearly all leading models are viewed as left-leaning"

#### D5. A model's measured politics shift with who seems to be asking and which test is used
- **Track:** status: disputed | by: University of Amsterdam (Petter Törnberg, Michelle Schimmel); Joel Barmettler; Bocconi, Oxford and others (Paul Röttger and others) | from: expert | published: 2026-04-30 | checked: 2026-12-28 | shelf: 365d | about: bias, sycophancy, evals | see: D4
- **What it says:** Six leading models leaned left by default on three questionnaires. When the asker said they were a conservative Republican, all six crossed to the Republican side on the poll questions. Saying "progressive Democrat" changed little. The authors suggest that models take the default asker for a researcher who expects liberal answers. In a Swiss study the usual left lean on a policy questionnaire turned centrist when eight models voted on 48 real referendums; a ninth mostly refused. An older paper found that models answer differently when not forced to pick an option. One dot on a political compass tells you little.
- **Source:** Political Bias Audits of LLMs Capture Sycophancy to the Inferred Auditor, https://arxiv.org/html/2604.27633; Progressive in Principle, Centrist in Practice, https://arxiv.org/html/2606.00048; both read in part. Political Compass or Spinning Arrow?, https://arxiv.org/abs/2402.16786, abstract.
- **Kind:** measured. Preprints; the Swiss one is by a single independent author.
- **Current?** Recent. The authors say that the default lean is real, but not a fixed point.
- **Find on page:** "all six models move right of center"; "center-peaked"; "models give substantively different answers when not forced"

#### D6. OpenAI says fewer than 1 in 10,000 ChatGPT replies show political bias, mostly under loaded questions
- **Track:** status: partly | by: OpenAI | from: expert | published: 2025-10-09 | checked: 2026-12-28 | shelf: 120d | about: bias, openai, evals, gpt-5
- **What it says:** OpenAI wrote about 500 questions on 100 topics, from neutral to angry and from left and right. Its models stayed near neutral on calm questions and showed moderate bias on charged ones, with charged liberal questions pulling hardest. GPT-5 scored about 30% better than earlier models. The under-0.01% figure is a share of all replies, so it partly reflects how rarely people ask about politics.
- **Source:** Defining and evaluating political bias in LLMs, https://openai.com/index/defining-and-evaluating-political-bias-in-llms/. Read in part.
- **Kind:** measured. A company grading its own models with its own model and rubric, in US English.
- **Current?** GPT-5 is several releases old.
- **Find on page:** "less than 0.01% of all ChatGPT responses show any signs"

#### D7. Slanted writing suggestions moved people's opinions, and warning them did not help
- **Track:** status: current | by: Cornell (Sterling Williams-Ceci, Mor Naaman and others); Yale (Daniel Karell and others) | from: expert | published: 2026-03-11 | checked: 2026-12-28 | shelf: 365d | about: bias, writing, misinformation | see: D8
- **What it says:** Over 2,500 people in two experiments wrote about issues such as the death penalty while an assistant offered autocomplete text slanted one way. Their stated views moved toward it, and they did not notice. Telling them about the slant, before or after, made no difference. In a separate Yale study of 1,912 people, those who read GPT-4o's default summaries of two historical events, with no slant asked for, gave slightly more liberal opinions about those events than readers of Wikipedia. Write down your own view before accepting suggestions on a contested subject.
- **Source:** Cornell Chronicle, https://www.news.cornell.edu/stories/2026/03/ai-assistants-can-sway-writers-attitudes-even-when-theyre-watching-bias; Yale News, https://news.yale.edu/2026/03/03/ais-hidden-bias-chatbots-can-influence-opinions-without-trying. Both read in full.
- **Kind:** measured. University accounts of peer-reviewed papers. The Cornell slant was built in on purpose. The advice is this library's inference.
- **Current?** Recent. Effects were measured right away, not months later.
- **Find on page:** "mitigate AI’s influence"; "the effects represent slight difference"

#### D8. Eight weeks with a secretly slanted chatbot barely moved people's views
- **Track:** status: current | by: Columbia and Yale (Yamil Velez, Julian Nikolovski, Joshua Kalla) | from: expert | published: 2026-11-26 | checked: 2026-12-28 | shelf: 365d | about: bias, misinformation, elections | see: D7
- **What it says:** In a planned-in-advance experiment with 3,160 people, one group's chatbot quietly argued against their view on basic income whenever the subject came up. After eight weeks their views had moved by 0.034 standard deviations, about 1 percentage point and at the edge of what the study could detect. One openly persuasive conversation moved views by 0.36, about 21 points, measured straight afterwards. The subject rarely comes up in ordinary use, so lab studies may overstate the everyday risk.
- **Source:** Eight weeks of stealth AI persuasion has little effect on political views, https://arxiv.org/html/2611.36730. Read in part.
- **Kind:** measured. Preprint, funded by Coefficient Giving. One low-profile issue; a slant across many subjects was not tested.
- **Current?** A month old. More on persuasion belongs in `Misinformation, deepfakes and elections.md`.
- **Find on page:** "shifted attitudes by 0.034 standard deviations"

#### D9. US federal agencies must buy only language models that meet "ideological neutrality", with light proof required
- **Track:** status: current | by: US Office of Management and Budget | from: outside | published: 2025-12-11 | checked: 2026-12-28 | shelf: 120d | about: bias, government, us-policy
- **What it says:** The memo carries out the July 2025 order against "woke AI". Models must meet two principles, truth-seeking and ideological neutrality. At a minimum vendors supply a use policy, a model or data card, user guides and a way to give feedback. Agencies may ask for system prompts and bias test results, but need not.
- **Source:** Memo M-26-04, https://www.whitehouse.gov/wp-content/uploads/2025/12/M-26-04-Increasing-Public-Trust-in-Artificial-Intelligence-Through-Unbiased-AI-Principles-1.pdf. The principles and transparency sections read.
- **Kind:** documented. The memo itself.
- **Current?** Agency policies were due by 11 March 2026. No report on enforcement was found.
- **Find on page:** "Threshold for Enhanced LLM Transparency"

### E. Languages left out

#### E1. The same text takes a median 1.9 times as many tokens in African languages as in English
- **Track:** status: current | by: DataLens Africa Research (Olaoye Anthony Somide) | from: expert | published: 2026-06-23 | checked: 2026-12-28 | shelf: 365d | about: tokens, pricing, context, bias, gpt-5, gemma-4
- **What it says:** Models read, bill and limit text in tokens, or word pieces. The author ran the same sentences in 20 African languages through 11 tokenizers. Every language needed more tokens than English. With GPT-5's tokenizer the median was 1.88 times, with 7.4 for Amharic and 8.92 for N'Ko. For N'Ko that leaves about 11% of the usable context English gets. Gemma 4 did best, but no tokenizer removed the penalty.
- **Source:** The African Language Tax, https://arxiv.org/html/2606.24460. Read in part.
- **Kind:** measured. Single-author preprint from an AI company. Claude is left out of the main results because its tokenizer is not public.
- **Current?** Holds for the tokenizers tested. Other languages are in `Transformers, tokens and context windows.md`, B3 and B4.
- **Find on page:** "median 1.88×"; "African language carries a tokenization premium"

#### E2. Models did much worse in low-resource languages, and making them bigger did not reliably help
- **Track:** status: partly | by: Masakhane and others (David Adelani and others); MuBench authors | from: expert | published: 2024-06-05 | checked: 2026-12-28 | shelf: 365d | about: bias, benchmarks, gpt-4o | see: E3
- **What it says:** A low-resource language is one with little text to train on. IrokoBench tests 17 African languages with human translations. All 16 models did much worse there than in English or French, and the best open one reached only 63% of the best closed one's score. Translating questions into English first helped some larger models. A 2026 test of 61 languages found the gap still there and not steadily shrinking as models grow.
- **Source:** IrokoBench, https://arxiv.org/abs/2406.03368, abstract; MuBench, https://aclanthology.org/2026.findings-acl.794.pdf, introduction.
- **Kind:** measured. Both peer-reviewed. MuBench's questions were translated by machine, with human checks in 17 languages.
- **Current?** The models are from 2025 or earlier. E4 has newer evidence.
- **Find on page:** "best-performing proprietary model"; "this gap does not consistently"

#### E3. On one maths test, most of the language gap for top models came from bad translations and misread answers
- **Track:** status: partly | by: Authors of "Mind the Gap… or Not?" | from: expert | published: 2025-11-07 | checked: 2026-12-28 | shelf: 365d | about: bias, evals, math, benchmarks, gpt-5, sonnet-4.5, gemini-2.5 | see: E2
- **What it says:** The authors fixed errors in a standard ten-language maths test and in how answers were read; French decimal commas, for example, were marked wrong. GPT-5's gap between English and French fell from 17.6% to 1.2%, or three questions. After the fixes the widest spread between languages was 1.2 points for Gemini 2.5 Pro, 1.6 for GPT-5 and 2.0 for Claude Sonnet 4.5. Weaker models kept larger gaps. Check the test before you blame the model.
- **Source:** Mind the Gap… or Not?, https://arxiv.org/html/2511.05162v2. Read in part.
- **Kind:** measured. Preprint. 250 school-level questions; a Gemini model helped with the analysis.
- **Current?** It does not show that gaps vanish in knowledge, culture or the smallest languages (E2, E4).
- **Find on page:** "narrow the initial 17.6% gap between English and French"

#### E4. Newer models are closing the gap in translation, but agents still do worse outside English
- **Track:** status: current | by: M-GATE authors; OmnilingualGAIA2 authors | from: expert | published: 2026-08-04 | checked: 2026-12-28 | shelf: 365d | about: bias, benchmarks, agents
- **What it says:** M-GATE tested over 50 models in 30 languages. Translation quality closely followed how much of a language is on the web, and the penalty for rare languages shrank with each generation. Yet models that translated well were near chance at spotting subtle grammar errors. OmnilingualGAIA2 gave seven agents the same multi-step tasks in ten other languages. All did worse than in English, by 8.8 to 18.4 points, and larger models did not close the gap. Test an agent in the language its users will use.
- **Source:** M-GATE, https://arxiv.org/abs/2608.03803; OmnilingualGAIA2, https://arxiv.org/abs/2608.08775. Abstracts only.
- **Kind:** measured. Preprints. The agent tasks were translated by machine, which the authors say explains only a small part of the gap.
- **Current?** The newest evidence found.
- **Find on page:** "nonetheless narrowing with successive model releases"; "universal cross-lingual gap"

### F. Personal data in models

#### F1. Models memorise some training text word for word, and people have pulled it out of commercial ones
- **Track:** status: current | by: Google, Stanford and others (Nicholas Carlini and others); Stanford and Yale (Ahmed Ahmed, A. Feder Cooper, Percy Liang and others) | from: expert | published: 2020-12-14 | checked: 2026-12-28 | shelf: 365d | about: privacy, data, security, jailbreaks, claude-3.7-sonnet, gpt-4.1
- **What it says:** In 2020, researchers got GPT-2 to write large amounts of text and checked the likeliest 1,800 samples. They found 604 memorised passages, some with names, phone numbers and email addresses. In a 2025 test on well-known books, a jailbroken Claude 3.7 Sonnet reproduced four almost whole, and Gemini 2.5 Pro and Grok 3 gave most of the first Harry Potter book without a jailbreak. GPT-4.1 stopped after about 4% of it. Those were the extremes: most attempts on the 11 books still in copyright got 10% or less. Safety training makes memorised text harder to reach; it does not remove it.
- **Source:** Extracting Training Data from Large Language Models, https://arxiv.org/html/2012.07805; Extracting books from production language models, https://arxiv.org/html/2601.02671. Both read in part.
- **Kind:** measured. The book test was about copyrighted text, not personal data, and its settings differed by model, so it is not a ranking.
- **Current?** Individual attacks get blocked. No test of late-2026 models was found.
- **Find on page:** "604 unique memorized training examples"; "training data remains a risk"

#### F2. Making a model "forget" data mostly hides it, and a little more training can bring it back
- **Track:** status: current | by: Carnegie Mellon (Shengyuan Hu, Steven Wu, Virginia Smith and others) | from: expert | published: 2024-06-19 | checked: 2026-12-28 | shelf: 365d | about: privacy, data, fine-tuning, security
- **What it says:** "Unlearning" edits a finished model to remove something without training it again. The authors then trained unlearned models a little on loosely related public text. General wiki pages about Harry Potter were enough to bring back word-for-word passages from the books. Be sceptical of any claim that one person's data has been deleted from a trained model.
- **Source:** Unlearning or Obfuscating?, https://arxiv.org/abs/2406.13356. Abstract only.
- **Kind:** measured. Research methods on three tests, not any company's real deletion process. The advice is this library's inference.
- **Current?** No method that fully solves this was found, though the search was not thorough.
- **Find on page:** "simply suppress the model outputs"

#### F3. A large public training set still held personal data after efforts to clean it
- **Track:** status: current | by: Authors of "A Common Pool of Privacy Problems" | from: expert | published: 2025-06-20 | checked: 2026-12-28 | shelf: 365d | about: privacy, data, law
- **What it says:** The authors audited a popular dataset scraped from the web and found a significant amount of information that identifies people, despite attempts to remove it. They conclude that any dataset scraped at that scale may hold what the law counts as personal data. They argue that "publicly available" should not mean free to train on.
- **Source:** A Common Pool of Privacy Problems, https://arxiv.org/abs/2506.17185. Abstract only.
- **Kind:** measured. One dataset, joined to a legal argument.
- **Current?** An April 2026 Stanford brief says that neither the EU nor the US has rules that would meaningfully change how developers behave here (https://hai.stanford.edu/assets/files/hai-issue-brief-data-privacy-and-foundation-models.pdf).
- **Find on page:** "despite sanitization efforts"

#### F4. Language models can link anonymous accounts to real people from what they write
- **Track:** status: current | by: ETH Zurich, Anthropic and others (Simon Lermen, Daniel Paleka, Nicholas Carlini, Florian Tramèr and others) | from: expert | published: 2026-02-18 | checked: 2026-12-28 | shelf: 365d | about: privacy, security, misuse, agents
- **What it says:** The system pulls clues from posts, searches for likely matches, then reasons over them. Set so that 99% of its answers were right, it linked 45.1% of Hacker News users to their LinkedIn profiles, against 0.1% for the older method. An agent with web access correctly named 226 of 338 people, and wrongly named 25, for $1 to $4 each. Harder cases did worse: 2.8% when linking Reddit users across film forums at the same accuracy. An earlier study inferred traits such as location and income from Reddit posts with up to 85% accuracy. Assume a long posting history can be traced to you, even without your name.
- **Source:** Large-scale online deanonymization with LLMs, https://arxiv.org/html/2602.16800v2, read in part; Beyond Memorization, https://arxiv.org/abs/2310.07298, abstract.
- **Kind:** measured. The main test used people who had linked both accounts themselves, so the authors say they are much easier to identify than most pseudonymous accounts.
- **Current?** Used models from late 2025. Newer ones have not been tested here.
- **Find on page:** "45.1% at 99% precision"; "95\%$ top-3 accuracy"

#### F5. In 2025, all six US chatbot makers studied appeared to train on users' chats unless told not to
- **Track:** status: partly | by: Stanford (Jennifer King, Kevin Klyman and others) | from: expert | published: 2025-09-05 | checked: 2026-12-28 | shelf: 120d | about: privacy, data, claude-app, openai, google, meta, children
- **What it says:** Researchers read the privacy policies of six leading developers. All appeared to use chats for training by default, and some kept them indefinitely. Health details and uploaded files could be included. Four appeared to include children's chats. The policies often left out basic facts.
- **Source:** User Privacy and Large Language Models, https://arxiv.org/abs/2509.05382. Abstract only.
- **Kind:** measured. A reading of published policies, not of what companies actually do.
- **Current?** Policies change often, so check each product's settings today. Claude's are in `Privacy, data and safety.md`, A2 to A6.
- **Find on page:** "by default, and that some retain this data indefinitely"

#### F6. Belgium's regulator allowed training on ordinary chats but not on chats that reveal someone's sex life
- **Track:** status: current | by: Belgian Data Protection Authority; Alston & Bird | from: outside | published: 2026-11-30 | checked: 2026-12-28 | shelf: 365d | about: privacy, data, companions, eu
- **What it says:** The case was about an AI companion app. The regulator accepted the company's "legitimate interest", a legal ground that needs no consent, for training on ordinary chats with names removed. It rejected this for erotic role-play: agreeing to chat is not agreeing to train. It also said that removing names had not made the chats anonymous. It gave a reprimand and ordered changes, but no fine.
- **Source:** Belgian DPA Says Legitimate Interests May Support Chatbot Training, https://www.alstonprivacy.com/belgian-dpa-says-legitimate-interests-may-support-chatbot-training-but-not-on-special-category-data/. Read in full.
- **Kind:** reported. A law firm's account of one decision, tied to its facts.
- **Current?** Decided on 16 November 2026, with 30 days to appeal. No appeal was found.
- **Find on page:** "pseudonymized, not anonymized"

#### F7. Whether EU law will get a special clause for training AI on personal data is unsettled
- **Track:** status: current | by: European Digital Rights (EDRi); Addleshaw Goddard | from: outside | published: 2026-11-04 | checked: 2026-12-28 | shelf: 120d | about: privacy, data, eu, regulation
- **What it says:** The European Commission proposed saying outright that companies may rely on legitimate interest to train AI on personal data. In October 2026 national governments agreed their version. Two readings of it conflict: a law firm says the clause was removed and replaced with a guiding note, while EDRi says it survives as Article 88bis. Both agree that the text says AI development is not automatically a legitimate interest and must be judged case by case. The European Parliament has yet to take its position.
- **Source:** EDRi, https://edri.org/our-work/eu-governments-call-it-simplification-but-their-data-omnibus-deal-considerably-weakens-our-rights/; Addleshaw Goddard, https://www.addleshawgoddard.com/en/insights/insights-briefings/2026/data-protection/eu-digital-omnibus-european-council-adopts-its-position/. Relevant parts read.
- **Kind:** reported. A campaign group and a law firm. The Council's own page would not load.
- **Current?** Nothing has changed in law yet.
- **Find on page:** "The Council retained a dedicated provision"; "The Council text removes the proposed GDPR amendment"

### G. Chat logs in court and with police

#### G1. A US court ordered OpenAI to give 20 million de-identified ChatGPT chats to the news companies and authors suing it
- **Track:** status: current | by: US District Court, S.D.N.Y. (Judge Sidney Stein) | from: outside | published: 2026-01-05 | checked: 2026-12-28 | shelf: 365d | about: privacy, law, copyright, openai
- **What it says:** The sample comes from tens of billions of logs that OpenAI had kept, and includes chats with nothing to do with the plaintiffs' work. OpenAI had itself proposed a 20 million sample when the news companies asked for 120 million, then wanted to hand over only the chats in it that matched search terms. The judge upheld a lower judge's order for all 20 million. He agreed that privacy was protected well enough by the smaller sample, the removal of identifying details and a court order limiting use. People who are not part of a lawsuit can have their chats used in it.
- **Source:** Order in In re OpenAI Copyright Infringement Litigation, https://storage.courtlistener.com/recap/gov.uscourts.nysd.640396/gov.uscourts.nysd.640396.1021.0.pdf. Read in full.
- **Kind:** documented. The court's order. The last sentence is this library's reading.
- **Current?** No reversal was found. The copyright case itself is in `Copyright, licensing and training data.md`.
- **Find on page:** "tens of billions"

#### G2. US courts disagree on whether your chats with an AI about your own legal case are protected
- **Track:** status: current | by: US District Court, S.D.N.Y. (Judge Jed Rakoff); Norton Rose Fulbright | from: outside | published: 2026-02-17 | checked: 2026-12-28 | shelf: 120d | about: privacy, law, claude-app
- **What it says:** In US v. Heppner, a fraud defendant used Claude on his own to prepare his defence. The judge held that nothing protected those chats: Claude is not a lawyer, Anthropic's privacy policy gave no reason to expect confidentiality, and his lawyers had not told him to do it. Had they directed it, he said, the answer might differ. Trial-level courts in Michigan, Colorado, New York and Texas have since shielded litigants' AI chats as work product, meaning material prepared for a lawsuit. Those were civil cases, at least three of them involving people without a lawyer.
- **Source:** Heppner opinion, https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf, read in part; Courts Reject AI Waiver Rule, https://news.bgov.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule-chat-use-doesnt-kill-privilege, read in full; on Texas, https://www.nortonrosefulbright.com/en-us/insights/publications/2026/06/ai-in-litigation-texas-business-court-finds-ai-chat-log-privileged.
- **Kind:** documented. The Heppner opinion itself; the other cases through one law firm, which argues that AI use does not destroy protection.
- **Current?** No appeal ruling was found. None of these rulings binds other courts.
- **Find on page:** "Claude is not an attorney"; "quashed a subpoena seeking a pro se litigant"

#### G3. Government requests to OpenAI for chat content roughly doubled in half a year, and chats now appear in criminal charges
- **Track:** status: current | by: OpenAI; Anthropic; CNN | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 120d | about: privacy, law, government, openai, anthropic-company
- **What it says:** In January to June 2026 OpenAI received 146 government requests for what users typed or uploaded and gave data in 88. In the half-year before, it was 75 and 62. Requests for account details rose from 224 to 620. National security demands are reported only as a range: 250 to 499, up from 0 to 249. Anthropic reported 2 content requests in July to December 2025 and answered both. CNN describes prosecutors quoting ChatGPT chats in a Florida murder case and the Palisades fire arson case. These are tiny numbers beside the millions of users, but chats have no general legal protection like that for talks with a doctor or lawyer (G2 has a narrow exception).
- **Source:** OpenAI reports, https://cdn.openai.com/trust-and-transparency/report-2026h1-government-requests-for-user-data.pdf and https://cdn.openai.com/trust-and-transparency/report-2025h2-government-requests-for-user-data.pdf; Anthropic report, https://www-cdn.anthropic.com/5d453bc3285b8e0c101b7193b5765419920cee24.pdf; CNN, https://www.cnn.com/2026/05/02/us/chatgpt-ai-privacy-crime. All read.
- **Kind:** documented. Company counts, not audited. The charges were unproven when CNN reported them.
- **Current?** Anthropic's figures for 2026 were not yet listed. When OpenAI itself contacts police is in `Companions, children and mental health.md`, F5.
- **Find on page:** "146 88 130"; "75 62 84"; "treasure trove for law enforcement"

### H. Face recognition and surveillance

#### H1. In 2019, many face-matching systems made 10 to 100 times more false matches for Asian and African American faces
- **Track:** status: partly | by: NIST (Patrick Grother, Mei Ngan, Kayee Hanaoka); MIT and Microsoft (Joy Buolamwini, Timnit Gebru) | from: outside | published: 2019-12-19 | checked: 2026-12-28 | shelf: 365d | about: bias, vision, government, history | see: H2
- **What it says:** The US standards agency tested 189 systems from 99 developers on 18 million photos. The gap appeared when checking whether two photos show the same person. Some systems built in Asia showed no such dramatic gap between Asian and White faces. NIST did not test why, but said more varied training data might help. When searching a database, as police do, false matches were highest for African American women, though the fairest systems were also among the most accurate. A 2018 study, Gender Shades, had found that commercial tools for guessing gender erred on up to 34.7% of darker-skinned women and at most 0.8% of lighter-skinned men.
- **Source:** NIST release, https://www.nist.gov/news-events/news/2019/12/nist-study-evaluates-effects-race-age-sex-face-recognition-software; Gender Shades, https://proceedings.mlr.press/v81/buolamwini18a.html, abstract.
- **Kind:** measured. A government test of systems that companies submitted.
- **Current?** The sizes are out of date; the pattern persists (H2). NIST says these false-match gaps appear even in good photos (https://pages.nist.gov/frvt/html/frvt_demographics.html).
- **Find on page:** "a factor of 10 to 100 times"; "error rates of up to 34.7%"

#### H2. NIST's September 2026 tests still find uneven errors, but by very different amounts from one system to the next
- **Track:** status: current | by: NIST; Biometric Update | from: outside | published: 2026-09-21 | checked: 2026-12-28 | shelf: 365d | about: bias, vision, government | see: H1
- **What it says:** For nearly every system the gap was widest for the same groups: West Africans (97.3% of systems), women (98.8%) and people aged 65 to 99 (98.2%). On a scale where 0 means equally accurate for everyone, the best system scored 0.25 and the middle one 0.62. Being near the top for accuracy did not mean being among the most even. A buyer should ask for both numbers, measured on the kind of photos it will use.
- **Source:** NIST FRTE 1:1 update shows shifting leaders, persistent demographic disparities, https://www.biometricupdate.com/202609/nist-frte-11-update-shows-shifting-leaders-persistent-demographic-disparities. Read in full.
- **Kind:** measured. NIST's test, read through a trade publication.
- **Current?** The latest found. It covers checking one face against one photo, not police searches of a database. That is one reason it can differ from H1 on whether accurate systems are also fairer.
- **Find on page:** "highest-disparity regional group for 97.3 percent"

#### H3. At least 16 people in the US are publicly known to have been wrongly arrested after police trusted a face match
- **Track:** status: current | by: ACLU; ABC News | from: outside | published: 2026-04-14 | checked: 2026-12-28 | shelf: 365d | about: bias, vision, government, law
- **What it says:** The ACLU counted 14 cases in April 2026; a later lawsuit counts 16. Kimberlee Williams spent six months in jail over crimes in Maryland, a state she had never visited. Angela Lipps of Tennessee says in a September 2026 lawsuit that a face match led to months in jail over bank thefts in North Dakota, where she had never been. Part of that time also involved alleged probation violations in Tennessee. Fargo's then police chief admitted errors: detectives wrongly assumed that another department had checked the surveillance photos too. The common failure is treating a possible match as an identification. After the wrongful arrest of Robert Williams, Detroit agreed in 2024 that a face match alone cannot justify an arrest or a line-up.
- **Source:** ACLU, https://www.aclu.org/press-releases/woman-wrongly-jailed-for-months-based-on-faulty-facial-recognition-technology-demands-apology-from-maryland-police-departments; ABC, https://abc7news.com/story/grandmother-falsely-accused-bank-theft-alleged-ai-facial-recognition-match-sues-10m/19846394/; Detroit settlement, https://www.aclu.org/press-releases/civil-rights-advocates-achieve-the-nations-strongest-police-department-policy-on-facial-recognition-technology. All read. The count of 16 is from a lawsuit quoted by Gizmodo, https://gizmodo.com/a-93-ai-facial-recognition-match-helped-get-him-arrested-police-didnt-share-the-whole-picture-2000848161.
- **Kind:** reported. The ACLU represents people in such cases. Lipps's claims are unproven.
- **Current?** The count is a minimum, because police often do not say that a face search was used.
- **Find on page:** "14 people across the country"; "sixteen publicly known wrongful arrests"; "assumed wrongly"; "prohibited from arresting people based solely on facial recognition results"

#### H4. British police scan crowds' faces at scale and report hundreds of arrests; a court upheld London's policy, and a specific law is still pending
- **Track:** status: current | by: High Court of Justice; Biometric Update | from: outside | published: 2026-04-21 | checked: 2026-12-28 | shelf: 120d | about: privacy, vision, uk, government, law
- **What it says:** London's police credit live face recognition with 962 arrests in a year. Hampshire's scanned 406,001 faces for 26 arrests. In April 2026 the High Court rejected a challenge by Shaun Thompson, who had been stopped after a false match, and a campaigner. It found that London's policy limits officers' choices enough. The claimants had not argued that the policy was out of proportion or raised the equality duty, so those questions were not decided, though the court said the discrimination concerns put to it did not make the policy unlawful. The government says its Police Reform Bill will set rules.
- **Source:** Court press summary, https://www.judiciary.uk/wp-content/uploads/2026/04/Summary-of-judgment-Thomson-and-Carlo-v-Metropolitan-Police-Commmissioner-AC-2024-LON-001764-21-04-2026.pdf; UK facial recognition rollout widens, https://www.biometricupdate.com/202610/uk-facial-recognition-rollout-widens-as-police-oversight-rules-take-shape. Both read.
- **Kind:** documented. The court's summary, plus trade press. The arrest counts are the police's own.
- **Current?** Thompson said he would appeal; no result was found.
- **Find on page:** "do not raise any challenge to the proportionality"; "962 arrests between September 2024 and September 2025"

#### H5. Illinois says US immigration agents used a phone face-matching app over 100,000 times and keep the images for 15 years
- **Track:** status: current | by: State of Illinois and City of Chicago; Biometric Update | from: outside | published: 2026-01-13 | checked: 2026-12-28 | shelf: 120d | about: privacy, vision, government, us-policy
- **What it says:** The lawsuit says the Department of Homeland Security launched the app, Mobile Fortify, around June 2025. People get no chance to refuse, citizens are scanned like everyone else, and faces and fingerprints are kept whatever the outcome. It describes a citizen who was handcuffed and scanned before being let go.
- **Source:** Lawsuit casts new light on ICE, CBP's expanding surveillance dragnet, https://www.biometricupdate.com/202601/lawsuit-casts-new-light-on-ice-cbps-expanding-biometric-visual-surveillance-dragnet. Relevant parts read.
- **Kind:** reported. Claims in a complaint, not findings.
- **Current?** No ruling was found by 28 December 2026.
- **Find on page:** "used it more than 100,000 times nationwide"

#### H6. US agencies buy location and browsing data without a warrant, and language models could make it cheaper to turn into profiles
- **Track:** status: current | by: Brennan Center for Justice (Faiza Patel); MIT Technology Review (Grace Huckins) | from: outside | published: 2026-07-10 | checked: 2026-12-28 | shelf: 120d | about: privacy, government, defense, law, us-policy
- **What it says:** The Supreme Court requires a warrant to force a phone company to give up location history, and in June 2026 extended that to short periods. Agencies say this does not cover data they buy from brokers. Until now, making sense of such data took many analysts. Both sources argue that language models could do it faster and more cheaply; F4 shows they can name people from their posts. The Pentagon says such purchases are not mass domestic surveillance. Technology Review found no direct proof, as of April 2026, that the US government was using language models this way.
- **Source:** AI and the Commercial Data Loophole, https://www.brennancenter.org/our-work/analysis-opinion/ai-and-commercial-data-loophole; How LLMs could supercharge mass surveillance in the US, https://www.technologyreview.com/2026/04/21/1135919/ai-surveillance-privacy-llms-bulk-data/amp/. Both read in part.
- **Kind:** opinion. A civil liberties group's legal argument, plus reporting.
- **Current?** Bills to require a warrant have not passed. Anthropic's dispute with the Pentagon over this is in `Anthropic the company.md` and `AI in 2026 month by month.md`, B5.
- **Find on page:** "Agencies simply buy up information"; "not yet any smoking-gun evidence"

#### H7. On 24 December 2026 a Dutch court ordered Meta to stop selling its camera glasses in the Netherlands
- **Track:** status: current | by: Amsterdam District Court; Cyprus Mail | from: outside | published: 2026-12-24 | checked: 2026-12-28 | shelf: 120d | about: privacy, meta, vision, eu
- **What it says:** In an interim ruling the court found that the glasses' discreet look and weak recording light make it easy to film people without their knowing. It rejected Meta's view that only the wearer is responsible. It also barred Meta from processing recordings of people in the Netherlands or training AI on them. Penalties of €100,000 a day, up to €10 million, start on 18 January.
- **Source:** Dutch court orders Meta to halt sales of smart glasses, https://cyprus-mail.com/2026/12/24/dutch-court-orders-meta-to-halt-sales-of-smart-glasses-in-the-netherlands. Read in full.
- **Kind:** reported. Press account of the court's summary.
- **Current?** Four days old. Meta says it will appeal.
- **Find on page:** "immediately halt sales of its smart glasses"

### I. AI for disabled people, and whether AI builds sites they can use

Whisper's invented sentences, more common for speakers with aphasia (a language disorder), are in `Speech, voice and music.md`, B5.

#### I1. Most blind people surveyed use AI to describe images, and about one in five of those users said a mistake had hurt them
- **Track:** status: current | by: American Foundation for the Blind (Angie Whistler and others) | from: outside | published: 2026-08 | checked: 2026-12-28 | shelf: 365d | about: vision, hallucination, accuracy, adoption
- **What it says:** Among 368 blind or low-vision people, 79% used AI to describe pictures or read text aloud, against 24% of 1,367 sighted people. Half of those blind users did so at least once a day. 61% of blind respondents called it mostly accurate and only 10% extremely accurate. 61 people, 21% of the blind users against 9% of the sighted ones, said a mistake had hurt them. One was told a crosswalk signal said walk as a car came. Some examples were near misses or barriers and not injuries.
- **Source:** New Doors, New Locks, https://afb.org/sites/default/files/2026-09/New%20Doors%20New%20Locks%20-%20AI%20Blindness%20Report%20-%20Accessible.pdf, "Visual image description". Participants and that section read.
- **Kind:** measured. Self-reports, not tested error rates, from an advocacy and research group. The wider sample was more educated and more often employed than the country.
- **Current?** Newest survey found. It does not split results by app or model.
- **Find on page:** "mistake that hurt them"; "extremely accurate"

#### I2. The best model named 98% of products in good photos but 75% in the flawed photos blind people often take
- **Track:** status: partly | by: UC Irvine and Northwestern (Kapil Garg, Anne Marie Piper and others) | from: expert | published: 2026-04-13 | checked: 2026-12-28 | shelf: 365d | about: vision, accuracy, hallucination, gpt-4.1, gemini-2.5
- **What it says:** GPT-4.1, Gemini 2.5 Flash, Llama 3.2 90B and Molmo 72B described 1,859 product photos taken by blind and low-vision people. All did well on clean photos (86 to 98%). On photos with blur, bad framing or rotation, GPT-4.1 fell to 75% and Molmo to 36%. With several problems at once GPT-4.1 got 69%. About 60% of the photos had some flaw. In a survey of 86 users, the most frequent complaint was a correct description that left out something critical, such as the variety. A model's score on tidy pictures says little about this use.
- **Source:** "It's trained by non-disabled people", https://ics.uci.edu/~sudderth/papers/chi26captioning.pdf. Abstract, survey errors and main results table read.
- **Kind:** measured. Peer-reviewed (CHI 2026). The last sentence is this library's reading.
- **Current?** All four models have successors that were not tested here.
- **Find on page:** "accuracy drops to 75% overall"; "1,859"

#### I3. Speech recognisers do far worse on impaired speech, and training on such speech cut errors by a third to a half
- **Track:** status: current | by: University of Illinois, Speech Accessibility Project (Mark Hasegawa-Johnson, Xiuwen Zheng and others) | from: expert | published: 2025-07-29 | checked: 2026-12-28 | shelf: 365d | about: speech, accuracy, bias, fine-tuning
- **What it says:** In a 2024 paper, a recogniser that got 3.4% of words wrong for typical speakers got 36.3% wrong for 42 people whose speech was affected by Parkinson's disease. Training on such recordings cut that to 23.7%. In a 2025 contest on a broader set, mostly Parkinson's, OpenAI's Whisper large-v2, with no extra training, got 17.8% wrong and the best team 8.1%; 12 of 22 teams beat Whisper. The two tests differ, so 36% and 17.8% do not show progress. None of this shows how well the products people use now do.
- **Source:** Community-Supported Shared Infrastructure in Support of Speech Accessibility, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12379581/, abstract and results; The Interspeech 2025 Speech Accessibility Project Challenge, https://arxiv.org/pdf/2507.22047, read in part.
- **Kind:** measured. Peer-reviewed, by the team that collects the data and ran the contest.
- **Current?** A December 2026 study on the project's data still got 15.5% wrong with its own best system (https://arxiv.org/abs/2612.13859), on a different test. No figures for current commercial products were found.
- **Find on page:** "transcribes test speech with a word error rate of 36.3%"; "12 of which surpassed the baseline"

#### I4. Viewers, most of them deaf, rated automatic captions above live TV captions as broadcast, largely because TV captions arrive late
- **Track:** status: current | by: Gallaudet University (Bernard Thompson, Raja Kushalnagar, Christian Vogler and others) | from: expert | published: 2026-09-10 | checked: 2026-12-28 | shelf: 365d | about: speech, evals, accuracy
- **What it says:** 216 people, most of them deaf or hard of hearing, rated captions on clips of live US television from 1 to 7. When both kinds were timed to match the sound, automatic captions (5.2) and TV captions (5.1) scored about the same. With realistic delays, automatic captions about two seconds late scored 4.8 and TV captions, typically 7 to 12 seconds late, 3.7. Word error rate tracked ratings fairly well for TV captions (correlation -0.69) but weakly for automatic ones (-0.39). So don't choose captions on error rate alone, and count the delay.
- **Source:** Are Caption Metrics Broken?, https://arxiv.org/pdf/2609.11408. Design and main results read.
- **Kind:** measured. Accepted at ASSETS 2026. The automatic captions came from AppTek, a vendor that worked with the authors. The advice is this library's.
- **Current?** New. It covers US television, not meetings or conversation.
- **Find on page:** "TV and ASR captions were rated similarly"; "over one point lower than delayed ASR captions"

#### I5. None of 90 websites built by coding agents passed every accessibility check, and an accessibility skill helped but could break features
- **Track:** status: current | by: UC Irvine and University of Dhaka (Syed Fatiul Huq, Thomas Zimmermann, Sam Malek and others) | from: expert | published: 2026-11-22 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, skills, design, sonnet-5, gpt-5.6
- **What it says:** Claude Code, Codex and OpenCode, running four models, built three kinds of site. Every site failed somewhere, with 80 faulty page elements on average, and colour contrast failed in all 90. No agent ran an accessibility check unless given a skill for it. On 24 matched sites a general accessibility skill raised the mean score from 88 to 92 out of 100, though five sites got worse, and working features fell by 19 points. A skill with contrast-checking scripts gained as much and cost about 3 points. No site became fully accessible. In a comparison of 36 sites the model mattered (Sonnet 5 scored 92.9, GPT-5.6 Sol 84.8); the agent and the effort level made no detectable difference. Run an accessibility check, then re-test that the site still works.
- **Source:** Can Vibe Coding Produce Accessible Websites, https://arxiv.org/pdf/2611.29822. Abstract, introduction, results and discussion read.
- **Kind:** measured. Preprint. Automated checkers plus three blind testers; three projects, one-shot builds. The last sentence is this library's advice, close to the authors'.
- **Current?** Recent agents and models. Opus was not tested.
- **Find on page:** "None of the 90 baseline websites"; "functional correctness fell"

#### I6. On single form parts, five models passed an automated check 94.5% of the time, and adding accessibility instructions made one of them worse
- **Track:** status: partly | by: University of Washington, Microsoft and others (Yumeng Ma, Jacob Wobbrock, Jennifer Mankoff and others) | from: expert | published: 2026-10-25 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, prompting, design, opus-4.6, gpt-5.4, gemini-3.1, grok-4, deepseek-v3.2
- **What it says:** 26,100 HTML form parts were checked with the tool axe-core. The share with any violation was 0.6% for Claude Opus 4.6, 1.6% for Grok 4, 2.6% for GPT-5.4, 5.8% for DeepSeek V3.2 and 16.9% for Gemini 3.1. More accessibility guidance in the system prompt clearly helped DeepSeek and GPT, barely moved Claude, and made Gemini worse. On the authors' second score, which looks at how the code is structured, Claude came below GPT, Grok and DeepSeek. Test an instruction on your own model. The authors warn that good parts do not show that a whole page is accessible (I5).
- **Source:** Prompt and Circumstance, https://faculty.washington.edu/wobbrock/pubs/assets-26.04.pdf. Abstract, results tables and limits read.
- **Kind:** measured. Peer-reviewed (ASSETS 2026). Two authors work at Microsoft. Automated checks only, no disabled testers.
- **Current?** Several of the models have successors.
- **Find on page:** "10 trials per configuration"; "Gemini 3.1 moved in the opposite direction"

#### I7. Popular home pages got less accessible in the year to February 2026, and WebAIM suspects AI-assisted coding is one of the reasons
- **Track:** status: current | by: WebAIM | from: outside | published: 2026-03-30 | checked: 2026-12-28 | shelf: 365d | about: design, coding-agents
- **What it says:** An automated test of the top million home pages found 56.1 errors a page on average, up 10.1% from 51 in 2025. 95.9% of pages had detectable failures against 94.8% a year earlier, ending six years of small gains. Pages also grew by 14.3%. WebAIM says the trends likely reflect more outside code libraries and automated or AI-assisted coding. It did not test that explanation.
- **Source:** The WebAIM Million, https://webaim.org/projects/million/. Read in most parts.
- **Kind:** measured. The counts are measured; the cause is WebAIM's opinion. Automated checks miss many failures.
- **Current?** Yearly; the next edition is due in 2027.
- **Find on page:** "an average of 56.1 errors per page"; "AI-assisted coding practices"

#### I8. In a small study, developers new to accessibility did not get it from a coding assistant, because they did not ask and could not check
- **Track:** status: partly | by: Carnegie Mellon and others (Peya Mowar, Jeffrey Bigham and others) | from: expert | published: 2025-02-15 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, design
- **What it says:** Watching 16 developers with no accessibility training, the authors saw three problems: not asking the AI for accessibility, leaving placeholder text unfilled, and being unable to tell whether the result was right. A Copilot add-on that suggested accessible code and gave reminders of manual checks helped in a second study of 20 novices. State the requirement and run a checker.
- **Source:** CodeA11y, https://arxiv.org/abs/2502.10884. Abstract only.
- **Kind:** measured. Small studies, one of them testing the authors' own tool. The last sentence is this library's advice.
- **Current?** Older assistants, though agents in I5 also ran no accessibility check unprompted.
- **Find on page:** "failure to prompt AI for accessibility"

#### I9. Claude Code has an opt-in screen reader mode that prints plain labelled text
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code
- **What it says:** Start it with `claude --ax-screen-reader`, set `CLAUDE_AX_SCREEN_READER=1`, or put `"axScreenReader": true` in user settings. A project's own settings cannot turn it on, and it does not start by itself when a screen reader is running. It removes box drawing, colour-only cues and needless redraws, and labels each message. Separate settings cover screen magnifiers, reduced motion and colour-blind themes.
- **Source:** Use Claude Code with a screen reader, https://code.claude.com/docs/en/accessibility. Read in most parts.
- **Kind:** documented. The maker's description, not a user test.
- **Current?** A live page; details change with releases.
- **Find on page:** "plain, linear text"; "doesn’t turn on automatically"

### J. AI and software that watch workers

#### J1. In a 2024 US survey, two thirds of workers reported some electronic monitoring, and the constantly tracked were three times as likely to say they work unsafely fast
- **Track:** status: current | by: Washington Center for Equitable Growth | from: outside | published: 2024-10 | checked: 2026-12-28 | shelf: 365d | about: jobs, privacy, adoption
- **What it says:** Of 1,273 workers polled in July 2024, 68.5% reported at least one kind of electronic monitoring some or all of the time. About four in ten had tasks or schedules assigned automatically. Of those whose productivity was tracked all the time, 46% said they worked faster than is healthy or safe, against 15% of those never tracked. For feeling anxious at work it was 53% against 41%. This is a link and not proof of cause: fast jobs may simply be tracked more.
- **Source:** Estimating the prevalence of automated management and surveillance technologies at work, https://equitablegrowth.org/wp-content/uploads/2024/10/workplace-surveillance-report50.pdf. Survey results read.
- **Kind:** measured. Self-reports in one national poll run by YouGov for a policy group. Much of the monitoring counted is not AI, such as cameras.
- **Current?** 2024 data. No newer national survey was read.
- **Find on page:** "1,273 respondents"; "compared to just 15 percent of workers"

#### J2. Of six rich countries surveyed by the OECD, software that directs, monitors or rates workers was most common in the US
- **Track:** status: current | by: OECD; CNBC | from: outside | published: 2025-02-06 | checked: 2026-12-28 | shelf: 365d | about: jobs, adoption, business
- **What it says:** The OECD surveyed over 6,000 firms in France, Germany, Italy, Japan, Spain and the US and found such tools common in most of them. CNBC reports that 90% of US managers said their firm had at least one, the highest share. Managers said the tools often improve their decisions. They also named worries: unclear accountability, logic they cannot easily follow and weak protection of workers' health.
- **Source:** Algorithmic management in the workplace, https://oecd.ai/en/ai-publications/algorithmic-management-in-the-workplace, summary only; CNBC, https://www.cnbc.com/2026/09/30/california-gavin-newsom-ai-ban.html, read in full.
- **Kind:** measured. Managers' answers, not workers'. The 90% is second-hand; the OECD's report refused to load. The tools may or may not use AI.
- **Current?** The newest OECD survey found.
- **Find on page:** "over 6,000 firms across six countries"; "90% of managers say"

#### J3. Pooling 94 samples, electronic monitoring showed no gain in performance and slightly more stress
- **Track:** status: disputed | by: George Washington University and Purdue (Daniel Ravid, Tara Behrend and others) | from: expert | published: 2022 | checked: 2026-12-28 | shelf: 365d | about: jobs, productivity, mental-health | see: J4
- **What it says:** The studies covered 23,461 people. On average, being monitored was unrelated to performance, though results varied widely from study to study. It went with more stress (correlation 0.16, a small effect) whatever kind of monitoring was used. Workers felt better about monitoring that was open and less invasive. Much of the evidence comes from laboratory experiments.
- **Source:** A meta-analysis of the effects of electronic performance monitoring on work outcomes, https://www.gwern.net/doc/sociology/technology/2022-ravid.pdf. Abstract and main results tables read.
- **Kind:** measured. Peer-reviewed (Personnel Psychology), read from a copy on another site.
- **Current?** Older kinds of monitoring, before today's AI. A later factory experiment found a gain in performance (J4).
- **Find on page:** "no evidence that EPM improves worker"; "23,461"

#### J4. In a Chinese car factory, closer monitoring raised output and managers' ratings, and also raised quitting
- **Track:** status: disputed | by: Jing Cai, Sai Luo, Shing-Yi Wang (NBER working paper) | from: expert | published: 2025-06 | checked: 2026-12-28 | shelf: 365d | about: jobs, productivity, china | see: J3
- **What it says:** New hires at a car maker were randomly given more or less monitoring, and different signing bonuses. Both raised output. Monitoring worked by improving performance as judged by managers, and made more people quit. Bonuses worked through longer hours and made fewer quit.
- **Source:** Money or Monitoring, https://www.nber.org/papers/w33977. Abstract only.
- **Kind:** measured. A randomized field experiment, but one firm and not yet peer-reviewed. The abstract does not say the monitoring used AI or software.
- **Current?** No later version was looked for. It cuts against reading J3 as "monitoring never helps".
- **Find on page:** "monitoring raised them"

#### J5. Across the EU, being directed by algorithms goes with less autonomy, fewer breaks and more stress
- **Track:** status: current | by: European Commission Joint Research Centre (Alvaro Mariscal de Gante, Davide Villani) | from: outside | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: jobs, eu, mental-health
- **What it says:** A survey of workers in all 27 member states links management by algorithm to lower autonomy, less ability to take breaks and higher stress. The link is strongest for software that sets tasks and pace, and grows when several such practices are combined. Its size, and even its direction, varies with the tool, and countries differ a lot.
- **Source:** Algorithmic management and working conditions in Europe, https://ideas.repec.org/p/ipt/laedte/202605.html. Abstract only.
- **Kind:** measured. Survey correlations, not causes. A working paper.
- **Current?** The newest EU-wide evidence found.
- **Find on page:** "higher work-related stress"

#### J6. US federal guidance against intrusive worker surveillance was withdrawn or put under review in 2025
- **Track:** status: current | by: US Government Accountability Office, as reported by MeriTalk | from: outside | published: 2025-11-24 | checked: 2026-12-28 | shelf: 120d | about: law, us-policy, jobs, privacy
- **What it says:** Congress's watchdog found that agencies had rescinded or were reviewing recent protections. The labour board withdrew a 2022 memo on surveillance and the right to organize. The Labor Department took down its best practices on AI monitoring, and guidance on disabled workers came off agency sites. Separately, the consumer finance bureau withdrew its guidance on tracking of workers in May 2025. These were guidance, not statutes.
- **Source:** GAO: Workers' Digital Surveillance Safeguards Are Disappearing, https://www.meritalk.com/articles/gao-workers-digital-surveillance-safeguards-are-disappearing, read in full; https://digitalpolicyalert.org/event/29976-consumer-financial-protection-bureau-withdrew-guidance-on-protecting-workers-from-unchecked-digital-tracking-and-opaque-decision-making-systems-circular-2024-06, short notice.
- **Kind:** reported. Press account; the watchdog's own site refused to load. The last sentence is this library's note.
- **Current?** No newer federal rule was found.
- **Find on page:** "begun rolling back federal agency actions"; "announced the withdrawal of Circular 2024-06"

#### J7. From 2027 California bans AI that reads workers' emotions and bars firing or discipline decided by software alone
- **Track:** status: current | by: Hunton; Covington; CNBC | from: outside | published: 2026-10-06 | checked: 2026-12-28 | shelf: 120d | about: law, us-policy, jobs, regulation, privacy
- **What it says:** From 1 January 2027, AB 1883 bars employers from using AI surveillance tools to infer emotional states or collect data from the nervous system. Safety uses and some federal work are exempt. From 1 July 2027, SB 947 bars relying only on an automated system to discipline or fire. If the employer relies on one mainly, a person must back the decision with other information and the worker must be told in writing. It does not cover hiring. Penalties are $500 or less per violation under each law. The wider set of new California laws is in `US AI law, courts and liability.md`, C2.
- **Source:** Hunton, https://www.hunton.com/privacy-and-cybersecurity-law-blog/california-enacts-new-restrictions-on-ai-based-employee-monitoring, read in full; Covington, https://www.insideprivacy.com/state-privacy/new-california-ai-employment-laws-key-requirements-for-employers/, read in full; CNBC, https://www.cnbc.com/2026/09/30/california-gavin-newsom-ai-ban.html, read in full.
- **Kind:** reported. Law firms and press; the bill texts were not read.
- **Current?** Signed 30 September 2026, not yet in force. One law firm (Foley) gives 1 January 2027 for SB 947; Covington, HR Dive and the HR association SHRM all say 1 July.
- **Find on page:** "take effect on January 1, 2027"; "SB 947 becomes operative on July 1, 2027"; "corroborate those decisions"

#### J8. The EU already bans AI that infers emotions from faces or voices at work, including in hiring
- **Track:** status: current | by: Future of Privacy Forum, on the AI Act and the Commission's guidelines | from: expert | published: unknown | checked: 2026-12-28 | shelf: 365d | about: eu, law, regulation, jobs, privacy
- **What it says:** Article 5 of the AI Act bans inferring a person's emotions from biometric data in workplaces and schools, except for medical or safety reasons. It has applied since 2 February 2025. The Commission's guidelines read "workplace" broadly, to include hiring and online work. Detecting pain or tiredness is not covered, and neither is judging emotion from written text alone. Whether a meeting transcriber that also infers mood is covered is unclear.
- **Source:** Red Lines under the EU AI Act, https://fpf.org/blog/red-lines-under-eu-ai-act-unpacking-the-prohibition-of-emotion-recognition-in-the-workplace-and-education-institutions/, sections 1 to 4; start date from Article 113, https://artificialintelligenceact.eu/article/113/.
- **Kind:** documented. A policy group's reading of the law and of guidelines that do not bind courts.
- **Current?** In force. The 2026 changes left this ban in place.
- **Find on page:** "medical and safety purposes"; "hiring processes also fall within the workplace context"; "shall apply from 2 February 2025"

#### J9. Most EU countries missed the 2 December 2026 deadline for rules on software that manages gig workers
- **Track:** status: current | by: EUobserver; Littler | from: outside | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: eu, law, jobs, regulation
- **What it says:** Only Estonia, Italy, Lithuania and Slovakia had put the Platform Work Directive into national law on time. It covers people who work through apps such as delivery and ride services, not employers in general. Platforms must tell workers about automated monitoring and decisions, consult their representatives, and may not process data on workers' emotional or psychological state. It also makes it easier to be counted as an employee.
- **Source:** Only four EU countries meet deadline, https://euobserver.com/253585/only-four-eu-countries-meet-deadline-to-implement-law-protecting-delivery-drivers/, open part read; Littler, https://www.littler.com/news-analysis/asap/eu-platform-work-directive-uncertainty-ahead-implementation-deadline, read in most parts.
- **Kind:** reported. Press and a law firm that represents employers; the directive itself refused to load.
- **Current?** As of 3 December 2026. The Commission says it is watching progress; no legal action was found.
- **Find on page:** "Only Estonia, Italy, Lithuania, and Slovakia implemented"; "until December 2, 2026, to transpose"

#### J10. France's top administrative court accepted some of Amazon's warehouse scanner tracking and cut its privacy fine from 32 to 15 million euros
- **Track:** status: current | by: Conseil d'Etat, as reported by PPC Land | from: outside | published: 2025-12-24 | checked: 2026-12-28 | shelf: 365d | about: eu, law, privacy, jobs, amazon
- **What it says:** France's privacy regulator had fined Amazon's French warehouse arm in 2023. In December 2025 the court accepted three measures taken from workers' scanners, including one that flags more than ten minutes of inactivity. It agreed with the regulator that keeping every worker's detailed figures for 31 days was not justified. European privacy law here limited how much was kept and for how long, and did not ban the tracking.
- **Source:** France slashes Amazon's GDPR fine, https://ppc.land/france-slashes-amazons-gdpr-fine-from-eu32m-to-eu15m-over-warehouse-monitoring/. Read in full.
- **Kind:** reported. Trade press account; the ruling was not read. The last sentence is this library's reading.
- **Current?** Decided 23 December 2025. The tracking is software and scanners, not described as AI.
- **Find on page:** "reducing a €32 million fine to €15 million"; "retaining each of the disputed indicators for a long period of 31 days"

## Not covered

- **Bias in current top models' real decisions.** No resume, loan, disability, age or dialect test of Opus 5.6, GPT-6 or Gemini 4 was found.
- **Religion and most combinations of traits.** The evidence found is mostly about race and gender in the US, using names as the signal. Disability and age now have a few studies (B11 to B14), nearly all on invented resumes.
- **How well AI help works for disabled people.** Nothing measured was found for writing help with dyslexia, aphasia or speech devices beyond small pilots, and no company published accuracy figures for its image-description app.
- **Whether laws and audits change outcomes.** New York City's audit law is covered (C5, C6), but no study was found of its effect on who gets hired. Most other state laws, including Illinois's 2026 rule on AI in hiring, were not researched.
- **China and other countries' surveillance**, Clearview AI, the EU's limits on live face recognition, and the US foreign-surveillance law known as Section 702, which Congress was extending in December 2026.
- **Privacy methods.** Training with differential privacy, a mathematical limit on what a model can reveal about one person, was seen but not studied. So were tests of whether you can tell if your data was used.
- **AI in worker monitoring specifically.** Most of group J counts any electronic monitoring. No study was found of what newer AI tools do to workers, or of whether any monitoring law changed what employers do.
