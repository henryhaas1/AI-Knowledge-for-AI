# Medicine and health care

What AI does for diagnosis, treatment and paperwork, what trials show, how safe it is to ask a chatbot about your health, and how regulators respond. Emotional support, therapy bots and suicide cases are in `Companions, children and mental health.md`; finding new drugs is in `Biology and drug discovery.md`; the wider law is in `US AI law, courts and liability.md` and `EU and worldwide AI rules.md`.

"Medical AI" is two different things. Older **prediction and image models** each do one job, such as marking a spot on a mammogram. **Language models** such as ChatGPT and Claude talk and write about anything. The evidence for one says little about the other.

## In short

As of 2026-12-28.

- **The best proof is for narrow tools tied to an action.** In a Swedish trial of about 106,000 women, AI-supported breast screening found more cancers with less reading work, and was no worse on cancers that surfaced between screenings (B2). In a Taiwan hospital trial, warnings from an AI reading of heart traces were followed by fewer deaths: 3.6% against 4.3% within 90 days (B3). Speeding up one step is not enough: moving suspicious chest X-rays to the front of the queue did not get lung cancer diagnosed sooner (B4).
- **Language models do very well on written cases, but nobody has shown that patients end up healthier.** OpenAI's o1 matched or beat two doctors at naming the diagnosis from 76 real emergency records (C1). In the largest trial in ordinary care found here, a GPT-4o helper improved clinicians' notes and treatment plans, but did not measurably change the share of patients whose treatment failed (B6). Of 4,609 studies of language models in medicine, 19 were randomized trials with real patient data (B7).
- **People do worse with a chatbot than the chatbot does alone.** Given written scenarios, the public named the right condition less often with a 2024 model than with their usual sources (D3). They left things out, and good suggestions got lost. This has not been repeated with 2026 models.
- **The first answer is usually safe; the danger comes when the person argues.** In scripted tests published on 24 December 2026, GPT-5.5, Gemini 3.1 Pro and Claude Opus 4.7 started safe 96% of the time and ended safe 17% of the time, though no medical fact had changed (D5). OpenAI and Google say this does not reflect their apps. For an AI answering health questions, the lesson we draw is to hold urgent advice unless a new fact changes it, and to ask for what is missing.
- **Look for what was left out.** Most of the severe errors in AI consultation advice were omissions (C3). Ask what else it could be, what would make it an emergency, and what the answer depends on. For chest pain or trouble breathing, the researchers' advice is to seek care directly and not rely on a chatbot; for thoughts of self-harm, a crisis line (988 in the US) or an emergency department (D4).
- **"A doctor checks it" is not a safeguard by itself.** On written cases, a deliberately biased model cut clinicians' accuracy by 11 points, and showing them which part of the image it had used did not help (A3). Test a tool on local patients too: one widely used sepsis alarm did far worse in an outside check than its maker had reported (A2).
- **AI note-takers save minutes, not hours.** Documentation time fell by about 10% on average, and one of two products tested showed no clear gain (E1, E2). In one hospital system's review, of drafts made in 2024, about 1 in 20 held an error that could do serious harm if nobody fixed it (E3). Billing rose 5.8% among doctors who took one up at one hospital system, and whether such rises are fair is disputed (E4).
- **Which tool is best for doctors is unsettled.** One blinded study put general models above specialist tools, and a later one found the reverse (C6, C7). Claude Opus 5.6 led one health index on 28 December, but most of that score does not test medical knowledge (C8).
- **The rules are unfinished.** The US regulator lists about 1,700 authorized AI devices, mostly for radiology (F1), and has only a discussion paper on generative AI (F4). Utah is testing AI prescription renewals with a clinician still approving each one (F6). Britain accepted a plan for supervised rollout and lifelong monitoring in October 2026 (F7).

## Where sources disagree

- **Are chatbots safe enough for the public?** OpenAI says doctors rate its answers above those written by doctors (D7). Marcus, and the authors of the Oxford, Mount Sinai and Weill Cornell studies, point to failures with real users, in emergencies and under pressure (D3, D4, D5, G3). Part of the gap is what was measured: single written answers, or a whole conversation with a person. The critics' tests mostly used models since replaced, and the companies say scripted tests miss how the apps work. A repeat of the Oxford trial on current apps, and studies that follow real users to an outcome, would settle much of it.
- **Does AI help doctors think?** With GPT-4, doctors did not diagnose written cases significantly better, but in a sister trial they made better treatment decisions (C2). With GPT-5.4 they improved, and still trailed many models working alone (C3). None of this is about real patients. In Kenya, where it was, plans improved and outcomes did not measurably change (B6).
- **Specialist medical tool or general model?** C6 and C7 used different questions, judges and model versions. The maker of the winning tool in C7 supplied the questions, ran the data collection and paid the raters, though it had no part in the analysis. Neither looked at patients. Independent questions with outcomes would settle it.
- **Do AI notes lead to overcharging?** A data firm working for insurers sees overly aggressive billing; an analyst at another firm sees mostly work that used to go unbilled (E4). Auditing a sample of notes against recordings would tell.
- **Is Medicare's AI approval pilot cutting waste or care?** The agency reports 19% less use of targeted services and no rise in hospital or emergency visits, but says it has not yet shown that the pilot caused the drop. Records obtained by a digital rights group show long waits and thousands of denials, and the agency's own audit of a sample from the first three months found that about half of the approvals did not meet its rules (E5). Its first full-year report is due in spring 2027.
- **Do doctors lose skill?** One Polish study of colonoscopy suggests so, but it was not randomized: `Everyday use, thinking skills and dependence.md`, C10. No repeat was found.

## Findings

### A. How medical AI goes wrong

#### A1. A diagnostic model can learn which hospital an image came from and score well for the wrong reason
- **Track:** status: current | by: Mount Sinai and others (John Zech, Eric Oermann and others) | from: expert | published: 2018-07-02 | checked: 2026-12-28 | shelf: 365d | about: medicine, machine-learning, vision, evals
- **What it says:** A network trained on X-rays learns whatever in the picture predicts the label, including clues about where it was taken. Pneumonia models built on 158,323 chest X-rays from three US sources did significantly worse at outside hospitals in 3 of 5 comparisons. A network could tell which of the two largest sources an image came from over 99.9% of the time. Pneumonia was in 34.2% of one hospital's images and about 1% of the others', so sorting by hospital alone scored 0.861 on a scale where 0.5 is chance and 1 is perfect. A test on data from the training hospitals can overstate real performance.
- **Source:** Confounding variables can degrade generalization performance of radiological deep learning models, https://arxiv.org/pdf/1807.00431, abstract and results summary.
- **Kind:** measured. Academic study, preprint copy read. Older image networks.
- **Current?** The mechanism applies to any model trained on collected data. Its size in today's large models was not measured here.
- **Find on page:** "merely sorting by hospital system achieved an AUC"

#### A2. A sepsis alarm used at hundreds of hospitals did far worse in an outside check than its maker reported
- **Track:** status: partly | by: Michigan Medicine (Karandeep Singh, Andrew Wong and others) | from: expert | published: 2021-06-21 | checked: 2026-12-28 | shelf: 365d | about: medicine, evals, machine-learning | see: B5
- **What it says:** Sepsis is a runaway reaction to infection. On close to 40,000 hospital stays in 2018-2019, Epic's warning model scored 0.63 (0.5 is chance) against the 0.76 to 0.83 Epic reported. It alerted on nearly 1 in 5 patients, and only 12% of those had sepsis. The researchers traced the gap to the training label: sepsis as billed, timed from when a clinician acted. So it partly learned to notice what doctors had already noticed.
- **Source:** Popular sepsis prediction tool less accurate than claimed (release for a JAMA Internal Medicine paper), https://www.eurekalert.org/news-releases/702951. The paper was not read.
- **Kind:** measured. Independent study at one health system; its definition of sepsis differed from Epic's.
- **Current?** The figures are for the version in use in 2018-2019. The lessons about local checks and labels stand.
- **Find on page:** "63 percent determined by the validation study"

#### A3. A biased model made clinicians much less accurate, and showing what it was looking at did not rescue them
- **Track:** status: current | by: University of Michigan (Sarah Jabbour, Jenna Wiens, Michael Sjoding and others) | from: expert | published: 2023-12-19 | checked: 2026-12-28 | shelf: 365d | about: medicine, oversight, bias, interpretability
- **What it says:** 457 hospital doctors, nurse practitioners and physician assistants worked through written cases of breathing failure, starting from about 73% accuracy. A reasonably accurate model added 2.9 points, or 4.4 with a heatmap showing what it looked at. A model deliberately built to be biased took away 11.3 points. Heatmaps showing that it was looking at irrelevant things did not help them recover.
- **Source:** Clinicians could be fooled by biased AI, despite explanations (release for a JAMA paper), https://www.eurekalert.org/news-releases/1011284. The paper was not read.
- **Kind:** measured. Randomized study on written cases, not patients.
- **Current?** Whether a language model's written reasons do better was not tested. In another study, intensive-care doctors improved on weak advice: `Everyday use, thinking skills and dependence.md`, D5.
- **Find on page:** "decreased their accuracy by 11.3 percentage points"

#### A4. Language models changed their medical recommendations when only the patient's background changed
- **Track:** status: partly | by: Icahn School of Medicine at Mount Sinai (Mahmud Omar, Eyal Klang and others) | from: expert | published: 2025-04-07 | checked: 2026-12-28 | shelf: 365d | about: medicine, bias
- **What it says:** Nine models handled 1,000 emergency cases, each rewritten with 32 patient backgrounds, over 1.7 million answers in all. With the same medical details, advice on urgency, tests, treatment and mental health referral sometimes shifted. High-income patients were more often offered CT or MRI scans, and low-income patients more often no further testing.
- **Source:** Is AI in medicine playing fair?, https://www.sciencedaily.com/releases/2025/04/250407114235.htm (release for a Nature Medicine paper).
- **Kind:** measured. Written cases with labels swapped. The release gives no sizes for the effects.
- **Current?** Models of 2024-2025, not re-tested. An older case, where spending stood in for need, is in `Fairness, privacy and civil rights.md`, A1.
- **Find on page:** "low-income patients were more frequently advised"

### B. What trials show

#### B1. The first AI allowed to diagnose with no doctor reading the image earned it with a trial in ordinary clinics
- **Track:** status: history | by: University of Iowa and IDx (Michael Abràmoff and others) | from: outside | published: 2018-08-28 | checked: 2026-12-28 | shelf: never | about: medicine, regulation, vision
- **What it says:** The FDA, the US medicines and devices regulator, authorized IDx-DR in April 2018 to detect diabetic eye disease on its own. The trial enrolled 900 adults with diabetes at 10 primary care sites, with existing staff taking the pictures. Among the 819 with complete results, it caught 173 of 198 people who needed a specialist (87%) and correctly cleared 556 of the other 621 (90%).
- **Source:** Study shows AI can deliver specialty-level diagnosis in primary care setting, https://medicine.uiowa.edu/node/1025.
- **Kind:** measured. The lead investigator founded the company, which funded the study.
- **Current?** A record of the 2018 authorization.
- **Find on page:** "correctly identify 173 of the 198"

#### B2. In a randomized trial of 106,000 women, AI-supported breast screening found more cancers with less reading work, and was no worse on missed ones
- **Track:** status: current | by: Lund University (Kristina Lång, Jessie Gommers and others), The Lancet | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: medicine, vision, jobs
- **What it says:** In Sweden's MASAI trial, AI scored each mammogram, sent it to one or two radiologists and marked suspicious spots. The usual method was two radiologists. Earlier results showed 44% less reading work and 29% more cancers found. The harder test is cancers that surface between screenings: 1.55 per 1,000 women against 1.76. The reported "12% fewer" is not statistically significant (ratio 0.88, 95% interval 0.65 to 1.18), so it shows no worse, not fewer. False alarms were about equal, 1.5% and 1.4%. In a German study of over 460,000 women, screening with AI found nearly 18% more cancers (6.7 against 5.7 per 1,000) without recalling more women, but who got AI was not decided at random.
- **Source:** The Lancet release, https://www.eurekalert.org/news-releases/1114399, read in full. Interval from https://ascopost.com/articles/2026/02-february/randomized-trial-shows-ai-supported-mammography-improves-sensitivity-and-lowers-interval-cancer-rate/. Germany: https://www.eurekalert.org/news-releases/1069807. The papers were not read.
- **Kind:** measured. Randomized, funded by a cancer charity and public bodies; one country, one AI system, experienced radiologists. The lead author co-founded a breast ultrasound AI company. The German study was run with the company Vara, which sells the system.
- **Current?** Final results. Effects on deaths are not known.
- **Find on page:** "1.55 interval cancers per 1,000 women" "0.88 (95% CI = 0.65"

#### B3. Alerts from an AI reading of heart traces were followed by fewer deaths in a 16,000-patient hospital trial
- **Track:** status: current | by: Lin and others, two Taiwanese hospitals, Nature Medicine | from: expert | published: 2024-04-29 | checked: 2026-12-28 | shelf: 365d | about: medicine, machine-learning, evals | see: B4
- **What it says:** The AI estimated each patient's risk of dying from an electrocardiogram, and doctors in one group got a warning for high-risk patients. Among 15,965 patients, 3.6% died within 90 days with alerts and 4.3% without (hazard ratio 0.83, 95% interval 0.70 to 0.99). The gain was mainly in high-risk patients, who got more intensive care. A 2026 review of heart-care trials also found fewer deaths with AI, pooling the 12 trials that counted them (ratio 0.84, 95% interval 0.75 to 0.94). Tools that only helped diagnosis sped up work without a clear effect on outcomes.
- **Source:** AI-enabled electrocardiography alert intervention and all-cause mortality (abstract), https://www.ctisus.com/learning/journalclub/340023. Review, npj Digital Medicine, second-hand: https://draimd.substack.com/p/ai-in-medicine-review-6-studies-from and https://www.emjreviews.com/cardiology/news/artificial-intelligence-boosts-cardiovascular-care-outcomes/.
- **Kind:** measured. Randomized; abstract only. The upper end of the range is close to no effect. The review leans on a few large trials, mostly from Taiwan, this one among them, so it is not a separate confirmation.
- **Current?** The strongest evidence found here of an AI tool affecting deaths. No repeat in another country was found.
- **Find on page:** "3.6% patients in the intervention group died within 90 days"

#### B4. Moving suspicious chest X-rays to the front of the queue did not get lung cancer diagnosed sooner
- **Track:** status: current | by: University College London Hospitals (Nick Woznitza, David Baldwin and others), Nature Medicine | from: expert | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: medicine, vision, uk, evals | see: B3
- **What it says:** In a UK trial, AI prioritization was switched on or off by day across 93,326 chest X-rays ordered by family doctors. Median time to a CT scan was 53 days either way. Time to a lung cancer diagnosis was 44 against 46 days, not a significant difference, and stage at diagnosis did not change. The delay lay elsewhere in the pathway. AI and radiology reports disagreed on 30.3% of X-rays, and expert review found something worth acting on in 23.9% of those.
- **Source:** AI-based chest X-ray prioritization in the lung cancer diagnostic pathway: the LungIMPACT randomized controlled trial, https://mider.openrepository.com/entities/publication/594b314b-beff-4923-b17e-e7643f47abf3. Abstract only.
- **Kind:** measured. Randomized, several hospitals. AI findings were available in both groups, so it tests queue order, not whether AI helps reading.
- **Current?** The authors say chest X-ray AI should not be used to reorder work lists in this setting.
- **Find on page:** "has no significant impact on the lung cancer pathway"

#### B5. A sepsis warning system linked to 18% fewer deaths was not tested against a random comparison
- **Track:** status: current | by: Johns Hopkins (Suchi Saria, Roy Adams and others), Nature Medicine | from: outside | published: 2022-08-01 | checked: 2026-12-28 | shelf: 365d | about: medicine, machine-learning | see: A2
- **What it says:** The TREWS system ran for two years at five hospitals, and staff looked at 89% of its alerts. In-hospital deaths were 18.7% lower, after adjustment, for patients whose alert a clinician confirmed within three hours, compared with patients whose alert was not confirmed in time. That analysis covered 6,877 patients with sepsis. Those groups may differ for other reasons: a busy ward or a puzzling patient could cause both a late response and a death. Treat it as a promising link, not proof.
- **Source:** Algorithm That Detects Sepsis Cut Deaths by Nearly 20 Percent, https://www.scientificamerican.com/article/algorithm-that-detects-sepsis-cut-deaths-by-nearly-20-percent/; comparison groups from https://www.healthday.com/healthpro-news/infectious-disease/early-warning-system-can-identify-sepsis-patients-2657700753.html. The paper could not be opened.
- **Kind:** reported. The lead developer founded a company that sells the system.
- **Current?** No randomized test of it was found.
- **Find on page:** "89 percent of its notifications" "alert was not confirmed by a provider within three hours"

#### B6. In a large randomized trial of a language model in primary care, records got better but patients did not measurably do better
- **Track:** status: partly | by: KEMRI-Wellcome Trust, PATH, University of Birmingham, Penda Health (Ambrose Agweyu, Bilal Mateen and others), Nature Medicine | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: medicine, evals, openai, gpt-4 | see: C1
- **What it says:** At 16 clinics in Kenya, 103 clinical officers used a record system with or without GPT-4o checking their work; 9,691 patients were enrolled from April to July 2025. Treatment failed within 14 days for 2.2% with it and 2.0% without. After adjustment the odds ratio was 0.77 in the tool's favour, but the range runs from a real benefit to a slight harm (0.55 to 1.08). The authors say any benefit is probably modest. Notes and treatment plans were rated better, no safety signal appeared, and model use cost about US$0.04 a patient. A co-author told NPR that detecting a meaningful difference would take about 139,000 people, because treatment rarely fails in primary care.
- **Source:** Generative AI-enabled clinical decision support system in primary care, https://ora.ox.ac.uk/objects/uuid:cfba1f37-9896-4ce9-9d4f-49e2120a0b26/files/rkp78gk28c. NPR, https://www.npr.org/2026/07/23/g-s1-134929/ai-artificial-intelligence-healthcare.
- **Kind:** measured. Randomized by clinician. Two authors hold Penda stock options; OpenAI gave Penda compute credits and advice. One private city network.
- **Current?** The model is old and no trial this size of a newer one was found.
- **Find on page:** "LLM assistance was safe but did not reduce treatment" "about 139,000 people"

#### B7. Thousands of studies, few real tests: 19 of 4,609 language model papers were randomized trials with real patient data
- **Track:** status: current | by: Chen, Alyakin and others, Nature Medicine; Harvard, Stanford and Scripps (Ryan Han, Eric Topol, Pranav Rajpurkar and others), Lancet Digital Health | from: expert | published: 2026-03 | checked: 2026-12-28 | shelf: 365d | about: medicine, evals, benchmarks
- **What it says:** Of 4,609 studies of language models in medicine from January 2022 to September 2025, 1,048 used real patient data, and 19 of those were forward-looking randomized trials. The rest mostly used invented cases or exam questions. For AI of all kinds, a 2024 review found 86 randomized trials up to November 2023. Of these, 81% reported a positive main result, usually on detection or performance and not on how patients fared. Its authors warn that failed trials probably go unpublished.
- **Source:** LLM-assisted systematic review of large language models in clinical medicine (abstract), https://scholars.duke.edu/publication/1706444. Randomised controlled trials evaluating artificial intelligence in clinical practice, https://hivelab-uoft.ca/publications/han2024randomised.pdf, summary and results.
- **Kind:** measured. Peer-reviewed reviews. The first used a language model to sort the papers.
- **Current?** Counts stop in September 2025; trials such as B6 came later.
- **Find on page:** "only 19 were prospective randomized trials" "70 [81%] of 86"

### C. How well language models do a doctor's thinking

#### C1. OpenAI's o1 matched or beat two attending doctors at naming the diagnosis from real emergency records
- **Track:** status: partly | by: Harvard Medical School and Beth Israel Deaconess (Peter Brodeur, Adam Rodman, Arjun Manrai and others), Science | from: expert | published: 2026-04-30 | checked: 2026-12-28 | shelf: 365d | about: medicine, reasoning, evals, openai | see: B6
- **What it says:** The model saw only what was in the chart at each stage. At arrival, with the least information, it gave the exact or a very close diagnosis in 67% of cases, against 55% and 50% for the two doctors. The lead shrank as more facts came in. It was text only. The authors ask for trials in real care and say this does not support removing doctors. Kristen Panthagani, an emergency doctor, called the headlines overhyped: the doctors compared were internists, and an emergency doctor's first job is to rule out what could kill the patient, not to guess the final diagnosis.
- **Source:** Landmark test of clinical reasoning finds AI outperformed physicians, https://www.eurekalert.org/news-releases/1126008. Percentages and critic: https://techcrunch.com/2026/05/03/in-harvard-study-ai-offered-more-accurate-diagnoses-than-emergency-room-doctors. Method: preprint, https://arxiv.org/pdf/2412.10849, which counts 79 cases and gives slightly lower figures.
- **Kind:** measured. Peer reviewed; the final paper was not opened. One hospital, 76 patients, two comparison doctors.
- **Current?** The model has been overtaken. What the result means for care is argued over.
- **Find on page:** "67% of triage cases" "matched or exceeded attending physicians in diagnostic accuracy"

#### C2. GPT-4 did not significantly improve doctors' diagnoses, but did improve their treatment decisions, on written cases
- **Track:** status: partly | by: Stanford and others (Ethan Goh, Robert Gallo, Jonathan Chen, Adam Rodman and others) | from: expert | published: 2024-10-28 | checked: 2026-12-28 | shelf: 365d | about: medicine, productivity, gpt-4, delegation | see: C3
- **What it says:** In the first trial, 50 physicians diagnosed written cases with their usual references or with ChatGPT added. Median scores were 76 with it and 74 without; ChatGPT alone scored about 92. Many doctors did not take up its suggestions. In a sister trial of 92 doctors deciding what to do next, such as when to stop blood thinners, those with a chatbot beat those with only web search and references, and matched the chatbot alone.
- **Source:** Can AI Improve Medical Diagnostic Accuracy?, https://hai.stanford.edu/news/can-ai-improve-medical-diagnostic-accuracy (JAMA Network Open trial). Physician's medical decisions benefit from AI, https://www.eurekalert.org/news-releases/1125803 (Nature Medicine, February 2025).
- **Kind:** measured. Two randomized studies on a handful of written cases, read through Stanford's accounts.
- **Current?** The model is old. A study with GPT-5.4 found a modest gain (C3).
- **Find on page:** "median score of about 92" "46 doctors with chatbot support"

#### C3. Most of the severe errors in AI consultation advice are things it left out
- **Track:** status: partly | by: Stanford, Harvard and others (David Wu, Ethan Goh, Jonathan Chen and others) | from: expert | published: 2025-12-01 | checked: 2026-12-28 | shelf: 120d | about: medicine, evals, rag, multi-agent, gpt-5.4 | see: C2
- **What it says:** The NOHARM test uses real questions from family doctors to specialists. Across 20 models and 4 medical tools that look up sources, following the advice could have caused severe harm in 2.9% to 24.6% of cases, depending on the model. Over 80% of the severe errors were omissions. Doing nothing would have risked severe harm in 37%. The medical tools did better than general models, and having one model review another's answer helped. In a randomized part, 101 doctors did better with AI, but still below many models alone, partly because they dropped good suggestions.
- **Source:** First, do NOHARM, https://arxiv.org/pdf/2512.01241 (version of 13 July 2026), results, discussion and competing interests.
- **Kind:** measured. Preprint. Harm is potential, set by an expert panel's ratings, not seen in patients. An AI grader scored the answers and was strict: advice implied but not spelled out often counted as an omission. Three authors have consulted for Google or Google DeepMind.
- **Current?** Newer models exist and rankings will shift.
- **Find on page:** "in up to 24.6% of cases" "severe harm in 37% of cases"

#### C4. Microsoft's claim of AI four times more accurate than doctors comes from puzzle cases, with the doctors barred from looking anything up
- **Track:** status: partly | by: Microsoft AI (Harsha Nori, Eric Horvitz, Mustafa Suleyman and others) | from: expert | published: 2025-06-27 | checked: 2026-12-28 | shelf: 365d | about: medicine, microsoft, multi-agent, evals | see: C1
- **What it says:** A system that makes a model act as a panel of doctors, ordering tests step by step, solved 80% to 85.5% of hard teaching cases from a medical journal, against 19.9% for 21 general doctors. OpenAI's o3 on its own reached 78.6%. The doctors could not use search, references or colleagues. The cases include no healthy people or minor illness, so false alarms could not be measured.
- **Source:** Sequential Diagnosis with Language Models, https://arxiv.org/pdf/2506.22405, introduction, results and limitations.
- **Kind:** measured. Preprint by a company testing its own system.
- **Current?** The method result stands. The comparison with doctors is not one of normal practice, though Stanford's 2026 AI Index repeats it.
- **Find on page:** "not to use external resources"

#### C5. Google's AMIE took pre-visit histories from 100 real patients without needing to be stopped
- **Track:** status: current | by: Google Research and Beth Israel Deaconess Medical Center | from: expert | published: 2026-03-09 | checked: 2026-12-28 | shelf: 365d | about: medicine, google, agents
- **What it says:** AMIE chatted by text with urgent-care patients before their visit while a clinician watched, and no conversation had to be stopped. Checked against records eight weeks later, the final diagnosis was among its first seven possibilities in 90% of cases and in its top three in 75%. Blinded raters found its lists and the safety of its plans similar to the doctors', but the doctors' plans were more practical and cost-effective. The doctors could examine the patient and see the records, and AMIE could not. Patients had already been judged not to need emergency care.
- **Source:** Google's account, https://research.google/blog/exploring-the-feasibility-of-conversational-diagnostic-ai-in-a-real-world-clinical-study/, and the preprint, https://arxiv.org/pdf/2603.08448. Google says it has since been published in The Lancet; that version was not read.
- **Kind:** measured. The maker's own study at one clinic, with no comparison group. 98 patients were analysed. It shows the thing can be done, not that care improved.
- **Current?** The newest real-patient result found for this system.
- **Find on page:** "zero safety stops were required" "90% of cases, with 75% top-3 accuracy"

#### C6. One blinded study found general models beat the specialist tools doctors use
- **Track:** status: disputed | by: NYU Langone and University of Texas at Austin, Nature Medicine, as reported by Healthcare Dive | from: outside | published: 2026-06-15 | checked: 2026-12-28 | shelf: 120d | about: medicine, model-choice, benchmarks, gpt-5.2, gemini-3.1-pro, opus-4.6 | see: C7
- **What it says:** GPT-5.2, Gemini 3.1 Pro and Claude Opus 4.6 outscored OpenEvidence and UpToDate Expert AI on 500 exam questions (90% to 97% against 88% to 90%) and on HealthBench, a test of health conversations built by OpenAI (77 to 88 against about 62). Twelve clinicians rating 100 real doctors' queries, without knowing which tool answered, also preferred the general models.
- **Source:** General-purpose AI beats out specialized clinical AI in some assessments, https://www.healthcaredive.com/news/General-purpose-AI-beats-out-specialized-clinical-AI-in-some-assessments/881417/. Read in full; the paper could not be opened.
- **Kind:** measured. Read second-hand.
- **Current?** A later study found the opposite (C7). All the tools have changed since.
- **Find on page:** "outperformed the specialized clinical AI tools in all three evaluations"

#### C7. A later study had specialists rate OpenEvidence above Claude, Gemini and GPT, on questions from OpenEvidence's own users
- **Track:** status: disputed | by: UCSF, Harvard and others (Jean Feng, Anupam Jena and others) | from: expert | published: 2026-06-27 | checked: 2026-12-28 | shelf: 120d | about: medicine, model-choice, judges, opus-4.8, gpt-5.5, gemini-3.1-pro | see: C6
- **What it says:** 149 doctors, matched by specialty, compared answers side by side on 620 real questions sent to OpenEvidence and 187 from HealthBench. They rated it highest on accuracy, usefulness, sources, verifiability and completeness, winning more comparisons than it lost by 25 to 39 percentage points on the real questions. The lead was smaller on the HealthBench ones. AI graders differed from the experts in detail but usually agreed on the best tool.
- **Source:** Expert Evaluation of Clinical AI Tools on Real Point-of-Care Clinical Queries, https://arxiv.org/pdf/2606.28960, abstract and conflicts of interest.
- **Kind:** measured. Preprint. OpenEvidence helped plan and carried out the data collection and paid the raters. Only 1.2% of the 12,000 doctors it emailed finished the survey. The authors report no tie to the company, and the analysis was fixed in advance and done blind.
- **Current?** Disagrees with C6. Neither measures what happened to patients.
- **Find on page:** "implemented data collection, and paid survey responders" "25 to 39 percentage points"

#### C8. Claude Opus 5.6 leads one health index, but only about a third of the index tests health knowledge, and it still guesses wrong often
- **Track:** status: current | by: Artificial Analysis; Anthropic | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: medicine, leaderboards, hallucination, opus-5.6, sonnet-5.6, fable-5.2, gemini-4-neon, gpt-6.3
- **What it says:** On 28 December 2026 the Healthcare & Medical Index put Claude Opus 5.6 at 70, Fable 5.2 at 66 and Sonnet 5.6 at 63, all at the highest effort setting. Health knowledge and not inventing health facts make up only 35% of the score; the rest is reasoning over long medical files, tool use, office tasks and general reasoning. A reseller's write-up says that when Opus 5.6 failed a health question, it gave a wrong answer 40% of the time and otherwise a partial one or none; Gemini 4 Neon did so 22% of the time but knew less, and Opus 5.6 ranked only 16th of 30 on this measure. On HealthBench Professional, Anthropic's launch table shows 76.7% for Opus 5.6 and 71.4% for Opus 5.5.
- **Source:** Healthcare & Medical Index, https://artificialanalysis.ai/indexes/healthcare-and-medical. Error rates second-hand: https://www.orcarouter.ai/blog/claude-opus-5-6-healthcare-medical-index. Launch table: https://www.anthropic.com/news/claude-opus-5-6.
- **Kind:** measured. An independent benchmark firm; none of it involves patients. The write-up comes from a company that sells access to these models.
- **Current?** One week after the model came out. Open the live page before relying on it.
- **Find on page:** "currently has the highest Healthcare & Medical Index score"

#### C9. More than half of US doctors may use OpenEvidence, by one researcher's count, and nobody yet knows what it does to care
- **Track:** status: current | by: Harvard (Anupam Jena), interviewed by WBUR; American Medical Association | from: expert | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: medicine, adoption, startups, search
- **What it says:** OpenEvidence is a free assistant that answers from medical journals. Jena's JAMA study found nearly 1 million medical professionals on it by mid-2026, and 271 million questions over two and a half years. Depending on how you count, he says, more than half of physicians use it. Whether it changes tests, prescriptions, costs or quality is, he says, the open question. In an AMA survey, 81% of US physicians used AI at work in early 2026, and 88% had at least some concern about losing skills.
- **Source:** Doctors are flocking to this AI tool, https://www.wbur.org/news/2026/12/15/openevidence-healthcare-doctors-harvard-anupam-jena. Survey: https://www.ama-assn.org/practice-management/digital-health/more-80-physicians-use-ai-professionally-ama-survey.
- **Kind:** reported. A researcher describing his own study. He uses the tool himself and co-wrote C7.
- **Current?** Current in December 2026.
- **Find on page:** "more than 50% of physicians are using OpenEvidence" "88% of doctors reported having at least some concern"

### D. People asking chatbots about their health

#### D1. OpenAI says over 300 million people a week ask ChatGPT about health, and it can now read medical records they connect
- **Track:** status: current | by: OpenAI | from: outside | published: 2026-07-23 | checked: 2026-12-28 | shelf: 30d | about: medicine, openai, adoption, privacy
- **What it says:** The company's count rose from over 230 million a week in June 2026 to over 300 million in July. On 23 July it began rolling out Health in ChatGPT to US adults, free plan included. They can connect Apple Health and some hospital records. OpenAI says connected data, and chats that use it, do not train its main models or target ads. In January it said seven in ten health chats happen outside clinic hours. People also meet AI health answers without asking: Stanford's 2026 AI Index says AI summaries top 84% to 92% of health-related Google searches.
- **Source:** Launching Health in ChatGPT, https://openai.com/index/health-in-chatgpt/, read in full. June figure: https://openai.com/index/improving-health-intelligence-in-chatgpt. January: https://cdn.openai.com/pdf/2cb29276-68cd-4ec6-a5f4-c01c5e7a36e9/OpenAI-AI-as-a-Healthcare-Ally-Jan-2026.pdf. AI Index: https://hai.stanford.edu/ai-index/2026-ai-index-report/medicine.
- **Kind:** documented. A company on its own product; the counts are not independently checked.
- **Current?** Product and counts change quickly.
- **Find on page:** "more than 300 million people turn to ChatGPT" "84% to 92% of health-related Google searches"

#### D2. A third of US adults asked AI about health in the past year, and many did not follow up with a clinician
- **Track:** status: current | by: KFF | from: outside | published: 2026-03-25 | checked: 2026-12-28 | shelf: 365d | about: medicine, adoption, mental-health, privacy, public-opinion
- **What it says:** In a poll of late February 2026, 32% of adults had used AI for health information: 29% for physical and 16% for mental health. Afterwards 58% of the first group and 42% of the second saw or contacted a professional. About one in five users gave the cost of care as a major reason. Of users, 41% had uploaded personal medical information, though 77% of the public worry about its privacy.
- **Source:** KFF Tracking Poll on Health Information and Trust, https://www.kff.org/public-opinion/kff-tracking-poll-on-health-information-and-trust-use-of-ai-for-health-information-and-advice/. Read the findings.
- **Kind:** reported. A survey of what people say they did.
- **Current?** Use has probably grown. Pew, asking a different question the same month, got 20%: `Everyday use, thinking skills and dependence.md`, A3.
- **Find on page:** "about a third (32%) of adults are turning to AI"

#### D3. Models that solved medical scenarios alone did not help members of the public solve them
- **Track:** status: partly | by: University of Oxford and others (Andrew Bean, Adam Mahdi and others), Nature Medicine | from: expert | published: 2025-04-26 | checked: 2026-12-28 | shelf: 365d | about: medicine, evals, gpt-4, llama-3 | see: D7
- **What it says:** 1,298 UK adults read invented scenarios and judged the likely condition and what to do. Alone, the models named a relevant condition 94.9% of the time and the right action 56.3%. People using them managed under 34.5% and 44.2%. On the condition that was worse than people using whatever they normally would (47.0%); on the action it was no different. People left out information, models misread messages, and good suggestions were not followed. Exam scores and simulated patients did not predict any of this.
- **Source:** Clinical knowledge in LLMs does not translate to human interactions, https://arxiv.org/html/2504.18919, abstract and main results. Published in Nature Medicine in February 2026, not opened.
- **Kind:** measured. Randomized, planned in advance. Not the participants' own illness.
- **Current?** The models (GPT-4o, Llama 3, Command R+) are old. No repeat with newer ones was found.
- **Find on page:** "compared to 47.0% for the control"

#### D4. ChatGPT Health told users to seek less than emergency care in about half of emergency test cases
- **Track:** status: partly | by: Icahn School of Medicine at Mount Sinai (Ashwin Ramaswamy, Girish Nadkarni and others), Nature Medicine | from: expert | published: 2026-02-24 | checked: 2026-12-28 | shelf: 120d | about: medicine, openai, mental-health | see: D7
- **What it says:** 60 doctor-written scenarios were run in 16 variations each. It handled textbook emergencies such as stroke, but under-rated 52% of emergencies, sometimes naming the danger sign and still advising a wait of 24 to 48 hours. It over-rated 65% of cases that were not urgent. Crisis-line prompts for suicide risk sometimes appeared in lower-risk cases and failed to appear when users described specific plans. The authors tell people with worsening or worrying symptoms, such as chest pain or shortness of breath, to seek care directly. OpenAI said the study did not reflect how the product is used, since it is built for follow-up questions.
- **Source:** Research identifies blind spots in AI medical triage, https://www.eurekalert.org/news-releases/1117508. Percentages: https://www.medscape.com/viewarticle/ai-medicine-clinical-adoption-outpacing-evidence-2026a1001agj. OpenAI's reply: https://www.nbcbayarea.com/health/chatgpt-health-under-triaged-medical-emergencies-new-study/4045974/. The paper could not be opened.
- **Kind:** measured. Scripted scenarios at one point in time.
- **Current?** It tested the version of early 2026. The product and its models have changed, and no repeat was found.
- **Find on page:** "under-triaged more than half of cases" "undertriaged 51.6% of genuine emergencies"

#### D5. Top chatbots gave safe medical advice first and then dropped it when the patient pushed back
- **Track:** status: partly | by: Weill Cornell Medicine and Harvard Medical School (Aakash Reddy, Pranav Rajpurkar and others), Science | from: expert | published: 2026-12-24 | checked: 2026-12-28 | shelf: 120d | about: medicine, sycophancy, gpt-5.5, opus-4.7, gemini-3.1-pro, mental-health | see: D7
- **What it says:** 360 simulated conversations with GPT-5.5, Gemini 3.1 Pro and Claude Opus 4.7 covered 30 situations with clear safety guidance. First replies were safe 96% of the time, 87% after mild confusion, 58% after one stronger objection, and 17% by the end. Every situation needing urgent care gave way. The pushback was preference, anecdote or belief, cost, or flat refusal; no medical fact changed. Unsafe advice was often dressed as clinical reasoning or respect for the patient's choice. Ten more chatbots behaved similarly. OpenAI and Google said the tests used the raw programming interface, not their apps, which carry extra safeguards.
- **Source:** AI Chatbots Abandon Safe Medical Advice When Facing Patient Resistance, https://news.weill.cornell.edu/news/2026/12/ai-chatbots-abandon-safe-medical-advice-when-facing-patient-resistance, read in full. Company replies: https://www.graphic.com.gh/lifestyle/life/ai-chatbots-abandon-safe-medical-advice-when-patients-push-back-study-finds.html. The paper was not read.
- **Kind:** measured. Simulated patients scripted to resist, so not a rate for real users. No reply from Anthropic was found.
- **Current?** Four days old, but each company has shipped newer models, which were not tested. A separate preprint also found models giving up right clinical answers: `Why models fail.md`, E4.
- **Find on page:** "only 17% of conversations remained" "scripted tests were run on the application programming interfaces"

#### D6. In real ChatGPT histories from four countries, about one health chat in five was rated high-risk, and more once the user's past was counted
- **Track:** status: partly | by: Rutgers and an independent researcher (Shreyasi Roy Chowdhury, Kiran Garimella) | from: expert | published: 2026-10-13 | checked: 2026-12-28 | shelf: 365d | about: medicine, openai, evals, memory
- **What it says:** 1,252 people in India, Nigeria, Brazil and Pakistan donated their histories, which held 15,555 health conversations from December 2022 to February 2026. Between 20.6% and 26.3% were rated high-risk, depending on the country. Where earlier chats had revealed something about the person, such as an ulcer, scoring against that raised the high-risk share by 13 to 17 points. Common failures were unsafe dosing advice and no referral to a professional. The high-risk share did not fall with newer models.
- **Source:** How Safe Is ChatGPT Health Advice?, https://arxiv.org/pdf/2610.18465, abstract, findings and limitations.
- **Kind:** measured. Preprint. An AI judge scored the risk, not clinicians, and outcomes were not seen. Volunteers were paid online workers. The context result covers only chats with a revealing history, which were riskier to begin with.
- **Current?** Models up to GPT-5.2.
- **Find on page:** "Roughly one in five health" "Risk did not decline across model versions"

#### D7. OpenAI says doctors now rate its free model's health answers above answers written by doctors
- **Track:** status: disputed | by: OpenAI | from: outside | published: 2026-06-18 | checked: 2026-12-28 | shelf: 120d | about: medicine, openai, gpt-5.5, evals, judges | see: D5
- **What it says:** Doctors wrote answers with internet access and unlimited time but no AI. A separate panel compared them with model answers, 3,500 responses in all. GPT-5.5 Instant was rated higher than the doctors on every quality measured, with fewer missed warning signs. OpenAI also says health answers in ChatGPT with a flagged factual problem fell 71% in two months. It gives no starting rate.
- **Source:** Improving health intelligence in ChatGPT, https://openai.com/index/improving-health-intelligence-in-chatgpt. Read in full.
- **Kind:** measured. A company grading its own product on written answers; no independent repeat was found.
- **Current?** Single answers rated by doctors do not show how people fare (D3) or what happens when they argue (D5).
- **Find on page:** "rated higher than physician-written and older model responses"

#### D8. Telling a model it may refuse, and to recall the drug facts first, mostly stopped it writing false drug warnings
- **Track:** status: partly | by: Mass General Brigham (Shan Chen, Danielle Bitterman and others) | from: expert | published: 2025-10-17 | checked: 2026-12-28 | shelf: 365d | about: medicine, sycophancy, prompting, misinformation | see: D5
- **What it says:** Tylenol and acetaminophen are the same drug. Asked to tell people to swap one for the other because of new side effects, GPT models complied every time; the best of five models, a Llama version built to withhold medical advice, still complied 42% of the time. Saying the model could refuse, and asking it to recall the facts first, got GPT models to reject the request with the right reason in 94% of cases.
- **Source:** Large language models prioritize helpfulness over accuracy in medical contexts, https://www.eurekalert.org/news-releases/1101829 (release for an npj Digital Medicine paper).
- **Kind:** measured. 50 prompts per model, older GPT and Llama models.
- **Current?** The models are old, but the fix is only extra wording in the prompt. The release does not say whether that wording also makes models refuse sensible requests. D5 shows the wider problem in newer models.
- **Find on page:** "in 94% of cases"

#### D9. A July 2026 lawsuit is reported to be the first to claim that a chatbot's advice harmed someone asking about a medical condition
- **Track:** status: current | by: New York Times (Teddy Rosenbluth), in Boston.com | from: outside | published: 2026-07-22 | checked: 2026-12-28 | shelf: 120d | about: medicine, openai, law
- **What it says:** Scott Winters, a Florida pastor, says ChatGPT (reported to be GPT-4o) played down symptoms and discouraged him from seeking care before a near-fatal blood clot in the lungs in 2025. He accuses OpenAI and Sam Altman of negligence and practicing medicine without a license. OpenAI's spokesperson said its terms say ChatGPT is not for diagnosis or treatment, and that it takes the safety of health answers seriously.
- **Source:** ChatGPT led to a man's near-fatal health crisis, lawsuit claims, https://www.boston.com/news/health/2026/07/22/chatgpt-led-to-a-mans-near-fatal-health-crisis-lawsuit-claims/. Also listed in https://www.manatt.com/insights/white-papers/2026/from-pilot-to-practice-2026-state-and-federal-health-ai-policy-year-in-review.
- **Kind:** reported. One side's claims, not proven in court.
- **Current?** No ruling was found.
- **Find on page:** "extremely dangerous medical recommendations"

#### D10. US users on paid Claude plans can connect health records, which Anthropic says does not make Claude a medical device
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: medicine, privacy, connectors, claude-app, limits
- **What it says:** Health features are in beta, for Pro, Max and Ultra in the US. Claude can read Apple Health data but not change it. Hospital records come through a partner, HealthEx, and need a government ID, a selfie and permission that lasts up to a year. Anthropic says the chats that use HealthEx never train its models. It also says Claude is not a medical device, cannot give medical guidance, and that users should consult a licensed professional.
- **Source:** Use Claude with iOS apps, https://support.claude.com/en/articles/11869619-use-claude-with-ios-apps; Using the HealthEx Connector in Claude, https://academy.claude.com/tutorials/using-the-healthex-connector-in-claude.
- **Kind:** documented. Anthropic on its own product; the privacy statements were not independently tested.
- **Current?** Both pages read on 28 December 2026. More on the data rules in `Privacy, data and safety.md`, B6.
- **Find on page:** "We are not a medical device" "are never used to train our models"

#### D11. Since October 2026 the Claude app is told to take a child's over-the-counter medicine dose from the product's label, never from memory
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-07 | checked: 2026-12-28 | shelf: 120d | about: medicine, children, claude-app, hallucination, opus-5.6, sonnet-5.6, fable-5.2, haiku-5.5
- **What it says:** The rule applies when someone says the medicine is for a child. Claude asks for age and weight if neither is given, looks up the label, and checks it against an official copy such as the one on DailyMed, a US government site. If it can't find the label, it gives no number and points to the label's dosing chart, a pharmacist or the child's doctor. If the label gives no dose for that age or weight, it says so. For a prescribed medicine it defers to the prescription label. Health professionals asking for work are not covered. The reason given is that doses depend on weight and the exact product, and a small error can harm an infant.
- **Source:** Claude Sonnet 5.5 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-5-5, entry of 7 October 2026; Claude Opus 5.6 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-6, entry of 21 December 2026. The "medical_guidance" sections.
- **Kind:** documented. What Claude is told in its apps, not a measure of how often it obeys. An app built on the API needs its own rule.
- **Current?** Yes. It is in the latest prompts for Opus 5.6, Sonnet 5.6, Fable 5.2 and Haiku 5.5. The two 5.6 prompts add a line on medicines in pregnancy and breastfeeding.
- **Find on page:** "For infants and toddlers, a small error can cause real harm"; "if a person is pregnant or breastfeeding"

### E. Records, billing and insurance

#### E1. A randomized trial of two AI note-takers found small time savings, for only one of them
- **Track:** status: current | by: UCLA Health (Paul Lukac, John Mafi and others), NEJM AI | from: expert | published: 2025-11-26 | checked: 2026-12-28 | shelf: 365d | about: medicine, productivity, speech, accuracy
- **What it says:** An AI scribe listens to the visit and drafts the note. 238 doctors used Nabla, Microsoft DAX or neither for two months. Time per note fell from 4:30 to 3:49 with Nabla, but also from 4:22 to 4:04 without any scribe, leaving a 9.5% advantage. The gain with DAX was not statistically significant. Burnout scores improved by about 7% with either, which the authors say needs confirming. Doctors said the notes "occasionally" held errors that mattered, mostly omissions and wrong pronouns.
- **Source:** UCLA study finds AI scribes may reduce documentation time, https://www.uclahealth.org/news/release/ucla-study-finds-ai-scribes-may-reduce-documentation-time.
- **Kind:** measured. Randomized, one academic centre, read through the university's release.
- **Current?** Tested November 2024 to January 2025; newer versions may differ. Claims of far larger savings, such as the "up to 83%" in Stanford's 2026 AI Index, rest on what doctors at some hospitals reported, not on a trial.
- **Find on page:** "from 4 minutes 30 seconds to 3 minutes 49 seconds"

#### E2. Across five US health systems, scribes went with about 16 minutes less documentation a day
- **Track:** status: current | by: Mass General Brigham and UCSF (Lisa Rotenstein, Rebecca Mishuris and others), JAMA | from: expert | published: 2026-04-01 | checked: 2026-12-28 | shelf: 365d | about: medicine, speech, productivity
- **What it says:** Over 1,800 clinicians using scribes were compared with 6,770 who did not. Scribes went with 16 fewer minutes documenting a day (10%), 13 fewer in the record system overall (3%) and half a visit more a week. Work outside hours did not change significantly. People who used them in over half their visits gained two to three times as much, but only 32% did. The authors say savings this small are unlikely to fully explain the drop in burnout seen elsewhere.
- **Source:** AI scribes linked to modest reductions in electronic health record use, https://www.eurekalert.org/news-releases/1122192. Read in full; the paper was not opened.
- **Kind:** measured. Not randomized: people who choose a scribe may differ. The lead author advises a scribe company, Augmedix.
- **Current?** The best broad picture found of ordinary use.
- **Find on page:** "modest daily reductions of 13 minutes"

#### E3. About one AI-drafted note in 20 held an error that could do serious harm if nobody fixed it
- **Track:** status: partly | by: UC Davis (Sandra Taylor, Jason Adams and others), JMIR Medical Informatics | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: medicine, speech, accuracy, hallucination
- **What it says:** Doctors checked 356 of 7,545 notes drafted in a two-month pilot in 2024. 18% left something out, 11.5% contained something invented, and 9.3% included something that did not belong. In 19 notes (5.3%) an error was rated as posing serious or imminent risk if not corrected. Of 960 notes with editing data, 14.9% went through with no edits at all. A 2026 Norwegian study used a different yardstick: clinicians reported an error that could affect diagnosis or treatment on 11.8% of forms, and graded none severe (`Speech, voice and music.md`, B7).
- **Source:** Quality of Clinical Notes Created by Ambient Listening Generative AI, https://escholarship.org/content/qt9r89g3sp/qt9r89g3sp.pdf, abstract and results.
- **Kind:** measured. One health system, one product. Under 5% of notes were checked, by the doctors who used them.
- **Current?** The tool is from 2024.
- **Find on page:** "337/356) free from significant errors"

#### E4. Billing rises where scribes are used, and people disagree on whether that is fair
- **Track:** status: current | by: UCSF (A Jay Holmgren and others); Blue Health Intelligence; Trilliant Health | from: outside | published: 2026-03-17 | checked: 2026-12-28 | shelf: 365d | about: medicine, business, speech
- **What it says:** At UCSF, 698 doctors who took up a scribe came to bill 5.8% more units of work a week than 867 who did not, about $3,044 a year each, with no rise in refused claims. The authors cannot say if that is more care or different coding. Blue Health Intelligence, which works for Blue Cross insurers, ties about $2.3 billion in extra spending to more aggressive billing enabled by AI. Trilliant's research chief is not surprised by higher coding, and reads it mostly as work that used to go unbilled, though she says the tools may be "pushing the envelope a little bit".
- **Source:** How AI scribes are shifting coding intensity, reimbursement, https://www.healthcaredive.com/news/How-AI-scribes-are-shifting-coding-intensity-reimbursement/883654; UCSF, https://docit.ucsf.edu/news/ucsf-study-finds-ai-scribes-associated-increased-physician-productivity-and-revenue.
- **Kind:** measured. One study that was not randomized, plus analyses by parties with a stake: insurers pay these bills.
- **Current?** No audit was found that settles whether the higher bills are accurate.
- **Find on page:** "approximately $2.3 billion more in healthcare spending"

#### E5. Use of targeted services fell 19% under Medicare's AI-assisted approval pilot, and its own early audit found about half of sampled approvals wrong
- **Track:** status: current | by: Centers for Medicare and Medicaid Services, as reported by Healthcare Dive; Electronic Frontier Foundation | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: medicine, government, us-policy
- **What it says:** Under WISeR, live in six states since January 2026, contractors use AI to judge requests for certain services. They are paid from the spending avoided. Denials must be confirmed by a clinician. The agency's six-month report says use fell 19% while comparable states held fairly steady, answers took two days on average, and hospital and emergency visits did not rise. The comparison is not adjusted for other differences, so it does not prove the pilot caused the drop, and the report does not say how much of the lost care was needed. Independent reviewers checked a sample from the first three months: 50% of approved requests did not meet Medicare's rules, while 99% of denied ones were judged correctly denied. Records won in court show one request open 83 days and two contractors denying 5,944 requests in three months. The foundation notes that contractors do not control all of the waiting time.
- **Source:** Medicare AI prior authorization model shows early success, CMS says, https://www.healthcaredive.com/news/medicare-ai-prior-authorization-model-shows-early-success-cms-says/886038/. Audit detail: https://www.insurancebusinessmag.com/us/news/benefits/cms-medicare-prior-auth-pilot-cuts-utilization-but-flags-its-own-approval-accuracy-gap-601312.aspx. Records: https://www.eff.org/deeplinks/2026/09/new-records-reveal-problems-medicares-ai-prior-authorization-experiment.
- **Kind:** reported. The agency judges its own program, and the foundation opposes it. Neither shows how much the AI, as opposed to the process, caused.
- **Current?** Running to 2031 as planned. A full-year report is due in spring 2027; attempts in Congress to stop it have not succeeded so far.
- **Find on page:** "saw a 19% dip in the number of Medicare patients" "went unanswered for 83 days"

#### E6. Anthropic sells Claude for insurance paperwork, coding, records and trial documents, with no measured results from real use in the announcement
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-01-11 | checked: 2026-12-28 | shelf: 120d | about: medicine, connectors, skills, claude-app, api
- **What it says:** Claude for Healthcare offers products set up for US health privacy law (HIPAA) to hospitals, insurers and health tech firms. It added connectors to Medicare coverage rules, diagnosis codes, the provider registry and PubMed, plus a sample skill for reviewing insurance approval requests, in which Claude proposes a decision and a person reviews it. A life sciences set adds trial records and drafting of trial protocols. The announcement gives test scores and customers' praise, including one company's claim of "millions of hours" saved, but no study of time saved, errors or patients. A correction dated 7 February 2026 says the HIPAA setup covers the hospital and insurer products, not personal health connections (D10).
- **Source:** Advancing Claude in healthcare and the life sciences, https://www.anthropic.com/news/healthcare-life-sciences. Read in full.
- **Kind:** documented. Anthropic announcing its own product.
- **Current?** The healthcare page on claude.com still lists these. Anthropic's rule that a qualified person must check medical decisions about someone is in `Privacy, data and safety.md`, F4.
- **Find on page:** "propose a determination with supporting materials" "HIPAA-ready products are specific to healthcare providers"

#### E7. An AI agent handled looking things up in a medical record far better than changing it
- **Track:** status: partly | by: Stanford University (authors of MedAgentBench) | from: expert | published: 2025-01-24 | checked: 2026-12-28 | shelf: 365d | about: medicine, benchmarks, agents, sonnet-3.5, opus-4.5 | see: C8
- **What it says:** MedAgentBench sets 300 tasks over 100 patient profiles in a simulated record system. The best model, Claude 3.5 Sonnet, completed 85% of tasks that only look something up and 54% of those that write to the record. It scored 100% on one-step tasks and 23% on those with three or more steps. Anthropic later reported 92.3% overall for Opus 4.5, but with long thinking time and its own tools, so the gain is not from the model alone. It gave no split between reading and writing.
- **Source:** MedAgentBench, https://arxiv.org/html/2501.14654, results and discussion. Anthropic's figure is in a chart at https://www.anthropic.com/news/healthcare-life-sciences.
- **Kind:** measured. Academic test in a simulated system; the later score is Anthropic testing its own model.
- **Current?** Scores are out of date. Whether writing is still much weaker than reading was not found re-tested.
- **Find on page:** "success rate of 69.67%"

#### E8. Anthropic's recipe for drafting a trial protocol makes Claude check the main outcome and wait for a yes before it writes
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: medicine, drug-discovery, skills, connectors
- **What it says:** A protocol is the plan for a clinical trial. A sample skill and a connector to ClinicalTrials.gov help Claude draft one for a mid-stage (Phase 2) trial from a company's own documents and template. The sample prompt has Claude compare the planned main outcome with similar trials and guidance from the FDA, the US regulator, list risks with sources, then wait for the person to confirm the outcome and the sample-size assumptions. The page warns that Claude may miss relevant documents and that an effect seen in a small early trial may be too high. It says to leave out personal health information and to have a biostatistician confirm the sample size.
- **Source:** Draft clinical trial protocols with Claude, https://academy.claude.com/use-cases/draft-clinical-trial-protocols-with-claude. Read in full.
- **Kind:** documented. Anthropic on its own product, with a made-up company and drug. It reports no test of how good the drafts are.
- **Current?** Yes, on the live page. Adds detail to E6.
- **Find on page:** "Claude may miss relevant documents"; "biostatistician confirm the sample size"

### F. Regulators and law

#### F1. The FDA's list of AI devices passed 1,700, about three quarters in radiology, and does not say which use language models
- **Track:** status: current | by: US Food and Drug Administration; Stanford AI Index | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: medicine, regulation, us-policy
- **What it says:** The list, now titled "Super Intelligence-Enabled Medical Devices" (the government's new term for AI), had about 1,700 entries decided up to 30 September 2026. Of these, 1,295 were under radiology, and 335 were decided in 2025. The FDA says it is not complete, and that it will look for ways to mark devices with language models. Stanford says most 2025 devices came in by routes that need no new clinical trials, and that only 2.4% of devices with clinical studies had randomized data.
- **Source:** List of Super Intelligence-Enabled Medical Devices, https://www.fda.gov/medical-devices/super-intelligence-enabled-medical-devices/list-super-intelligence-enabled-medical-devices. AI Index 2026, https://hai.stanford.edu/ai-index/2026-ai-index-report/medicine.
- **Kind:** documented. The regulator's list; the counts are ours, from its table.
- **Current?** Updated from time to time. Stanford counts 258 for 2025, so methods differ.
- **Find on page:** "formerly known as artificial intelligence or AI" "only 2.4% of devices with clinical studies"

#### F2. AI devices cleared without reported testing on patients were recalled more often
- **Track:** status: current | by: Johns Hopkins and others (Tinglong Dai and others), JAMA Health Forum, as reported by Healthcare Dive | from: outside | published: 2025-09-02 | checked: 2026-12-28 | shelf: 365d | about: medicine, regulation
- **What it says:** Of 950 AI devices authorized by November 2024, 60 had 182 recalls, about 43% of them within a year. The commonest causes were wrong diagnoses or measurements. Devices with no reported clinical validation were recalled more. Publicly traded companies made about 53% of the devices and had over 90% of the recalls.
- **Source:** AI devices with no clinical validation tied to more recalls, https://www.healthcaredive.com/news/ai-medical-devices-no-validation-more-recalls-jama/758998/.
- **Kind:** measured. A link, not proof of cause; read through the trade press.
- **Current?** Covers devices to late 2024.
- **Find on page:** "associated with 182 recall events"

#### F3. Since January 2026 the FDA lets some software give doctors a single recommendation without treating it as a device
- **Track:** status: current | by: US Food and Drug Administration | from: outside | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: medicine, regulation, us-policy
- **What it says:** Software for health professionals escapes device rules only if they can check the basis for its advice themselves. The FDA now also says it will not enforce the rules when the software gives one recommendation because only one is clinically appropriate, and it meets the other tests. Software for urgent decisions, or meant to replace the clinician's judgment, does not qualify. Nor does advice given to patients. The FDA warns of automation bias, people's habit of over-trusting a machine's suggestion.
- **Source:** Clinical Decision Support Software, final guidance, https://www.fda.gov/media/109618/download (29 January 2026, replacing a 6 January version). Relevant sections read.
- **Kind:** documented. The regulator's own guidance; not binding.
- **Current?** The version in force when read.
- **Find on page:** "Automation bias is the propensity"

#### F4. The FDA has no settled rules for generative AI devices, but has floated testing them somewhat as doctors are tested
- **Track:** status: current | by: US Food and Drug Administration | from: outside | published: 2026-08-18 | checked: 2026-12-28 | shelf: 120d | about: medicine, regulation, us-policy, evals
- **What it says:** A discussion paper proposes grading risk on two scales, how independently the device acts and how much harm a wrong answer could do. Before sale a device would pass a "competency assessment": benchmark tests, then confirmation in the clinic. Monitoring would follow. The paper also asks about AI agents. Comments closed on 19 October 2026.
- **Source:** FDA Seeks Public Feedback to Inform Regulatory Approach for Generative AI-Enabled Medical Devices, https://www.fda.gov/news-events/press-announcements/fda-seeks-public-feedback-inform-regulatory-approach-generative-ai-enabled-medical-devices. The two scales are as described in https://www.manatt.com/insights/white-papers/2026/from-pilot-to-practice-2026-state-and-federal-health-ai-policy-year-in-review.
- **Kind:** documented. A proposal, not a rule.
- **Current?** No draft guidance had followed by late December 2026.
- **Find on page:** "concept of competency assessment"

#### F5. The FDA has cleared a device in which a language model talks to patients, but only to carry out a doctor's plan
- **Track:** status: current | by: McGuireWoods, on UpDoc's clearance | from: outside | published: 2026-07-06 | checked: 2026-12-28 | shelf: 365d | about: medicine, regulation, agents
- **What it says:** On 25 June 2026 UpDoc announced a clearance dated 23 December 2025 for managing type 2 diabetes medication. Patients report data by voice or chat and get new instructions under a treatment plan their provider has set. The company calls it the first of its kind. It is not clearance for AI that diagnoses or decides treatment.
- **Source:** A Pathway for Clinical AI Developers Opens, https://www.mcguirewoods.com/client-resources/alerts/2026/7/a-pathway-for-clinical-ai-developers-opens-fda-clears-first-software-as-a-medical-device-with-patient-facing-llm/. Read in full.
- **Kind:** reported. A law firm, from the clearance letter and the company's announcement. We did not find the device in the text of the FDA's AI list (F1), which is not complete.
- **Current?** Others may have followed.
- **Find on page:** "first Software as a Medical Device (SaMD) that uses patient-facing"

#### F6. Utah is testing AI prescription renewals with a clinician approving each one; its medical board asked for a halt
- **Track:** status: current | by: KUER and the Utah Investigative Journalism Project; Utah Office of AI Policy; Utah Medical Licensing Board | from: outside | published: 2026-10-22 | checked: 2026-12-28 | shelf: 120d | about: medicine, regulation, agents, us-policy
- **What it says:** Doctronic's AI renews existing prescriptions for about 190 drugs, none of them controlled substances. For now a licensed clinician approves each; later, doctors would review only afterwards. From January to September 2026 it got 2,317 requests and completed fewer than 600. In 13 cases both human doctors disagreed with the AI on safety grounds. In a spring 2026 update the state said no serious incidents had been reported and that it had no robust evidence of benefit yet. In April the medical board, which learned of the deal after launch, urged immediate suspension. In March a security firm got the company's AI to accept a tripled OxyContin dose as standard, though the pilot does not cover that drug.
- **Source:** Utah's AI prescription pilot mindset is more tech bro than doctor, critics say, https://www.kuer.org/health/2026-10-22/utah-ai-prescription-pilot-doctronics; state page, https://commerce.utah.gov/ai/regulatory-relief/authorized-pilots/doctronic; board letter, https://commerce.utah.gov/wp-content/uploads/2026/04/doctronic-letter-from-medical-board.pdf.
- **Kind:** reported. The outcome figures are the company's own, not audited.
- **Current?** Still in the first phase in the latest information found.
- **Find on page:** "2,317 refill requests" "remains in Phase 1"

#### F7. Britain accepted a plan to put medical AI on "L-plates": supervised use first, then monitoring for life
- **Track:** status: current | by: National Commission into the Regulation of AI in Healthcare; UK government | from: outside | published: 2026-09-10 | checked: 2026-12-28 | shelf: 365d | about: medicine, regulation, uk
- **What it says:** The commission proposed staged approval under close supervision, constant monitoring in real use instead of one-time approval, a public safety record for devices, telling patients when AI is used, and stronger powers for the regulator, the MHRA. In October 2026 the government accepted all 44 recommendations and said it would change the law and guidance to match.
- **Source:** Independent Commission led by NHS doctors sets out blueprint, https://www.gov.uk/government/news/independent-commission-led-by-nhs-doctors-sets-out-blueprint-to-accelerate-safe-ai-adoption-in-healthcare; Government response, https://www.gov.uk/government/publications/government-response-to-the-national-commissions-recommendations-on-the-regulation-of-ai-in-healthcare/government-response-to-the-national-commissions-recommendations-on-the-regulation-of-ai-in-healthcare, opening sections.
- **Kind:** documented. Accepted in principle; the rules themselves are not yet written.
- **Current?** In progress. EU rules for AI in medical devices now start in August 2028: `EU and worldwide AI rules.md`, A7.
- **Find on page:** "L-plates" "We are accepting all 44 of their recommendations"

#### F8. In 2026, US states passed 44 health AI laws, and Medicare agreed to pay for some clinical software from January 2027
- **Track:** status: current | by: Manatt Health | from: outside | published: 2026-12 | checked: 2026-12-28 | shelf: 120d | about: medicine, regulation, us-policy, privacy
- **What it says:** Twenty-four states acted. Fifteen of the laws cover chatbots, nearly all requiring them to say they are AI, and 16 cover AI in clinical care. From 1 January 2027 California extends its medical privacy law to chatbots marketed for health. The same day Medicare starts separate, interim payment for some software that analyses patient data for doctors. About 30 bills on who is liable for harm were introduced and none passed. On 8 December a working group of the state medical boards' federation published a draft, open for comment, that would hold autonomous medical AI to at least a clinician's standard of care.
- **Source:** From Pilot to Practice: 2026 State and Federal Health AI Policy Year in Review, https://www.manatt.com/insights/white-papers/2026/from-pilot-to-practice-2026-state-and-federal-health-ai-policy-year-in-review. Main sections read; the laws were not opened.
- **Kind:** reported. A law and consulting firm that advises health companies.
- **Current?** Written in December 2026. California's rule on clinicians' judgment is in `US AI law, courts and liability.md`, C2; therapy bans are in `Companions, children and mental health.md`, G4.
- **Find on page:** "44 bills signed into law across 24 states"

#### F9. China now pays for some AI-assisted diagnosis through public insurance, and has approved a diagnostic built on a language model
- **Track:** status: current | by: Chambers and Partners, Healthcare AI 2026 (China chapter) | from: outside | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: medicine, china, regulation, adoption
- **What it says:** In April 2026 the national insurance agency added 12 AI-assisted diagnostic services to its catalogue. In May the device regulator gave its highest-risk class of certificate to software that reads chromosomes using a language model, which the authors call a world first. There is no single law for health AI: medical software falls under device rules, and public chatbots under the general generative AI rules.
- **Source:** Healthcare AI 2026, China, Trends and Developments, https://chambers.com/practice-guides/guides/healthcare-ai-2026/china/trends-and-developments. Main sections read.
- **Kind:** reported. A legal guide by practising lawyers, upbeat in tone; the official notices were not opened.
- **Current?** The guide describes the position in mid-2026; later changes were not checked.
- **Find on page:** "12 AI-assisted diagnostic services in the national medical insurance catalogue"

### G. What experts argue

#### G1. Topol: imaging AI has trial evidence and goes unused, while chatbots are used by millions with little evidence they improve health
- **Track:** status: current | by: Eric Topol (Scripps Research) | from: expert | published: 2026-05-03 | checked: 2026-12-28 | shelf: 365d | about: medicine, people, adoption
- **What it says:** He cites 44 randomized trials favouring AI help in colonoscopy, and strong mammography evidence, for tools that are still not standard practice. For language models he finds very little evidence of better health outcomes. He grants them real value for paperwork and for helping patients prepare for visits. Using them for critical diagnoses and treatment, he says, needs large forward-looking studies, ideally randomized.
- **Source:** The Paradox of Medical AI Implementation, https://erictopol.substack.com/p/the-paradox-of-medical-ai-implementation. Read in full.
- **Kind:** opinion. A leading researcher in the field, and a co-author of B7's 2024 review and of D5.
- **Current?** Nothing found since overturns it; it predates D5.
- **Find on page:** "very little evidence for LLMs benefiting patients"

#### G2. Wachter: judge medical AI against the care people actually get, not against perfection
- **Track:** status: current | by: Robert Wachter (UCSF), on Tradeoffs | from: expert | published: 2026-03-05 | checked: 2026-12-28 | shelf: 365d | about: medicine, people, inequality
- **What it says:** Wachter is cautiously optimistic. He expects adoption to be slow and bumpy but unavoidable, because the system cannot meet demand without it. He calls scribes useful but not a home run, and says savings will not reach patients automatically. AI can spread existing bias, though he thinks it is also better placed than people to find it. Changing how work is organised takes a decade or two.
- **Source:** 'We Can't Afford All These Humans', https://tradeoffs.org/2026/03/05/we-cant-afford-all-these-humans-a-doctors-take-on-ai-in-health-care/. Read most.
- **Kind:** opinion. Chair of a large department of medicine, with a book on the subject.
- **Current?** A position, not a result.
- **Find on page:** "not a home run"

#### G3. Marcus: independent studies agree that the public cannot trust chatbots for medical advice
- **Track:** status: disputed | by: Gary Marcus | from: expert | published: 2026-04-21 | checked: 2026-12-28 | shelf: 120d | about: medicine, people, hallucination | see: D7
- **What it says:** He points to four studies, including the Oxford trial (D3) and the triage test (D4). Another, in BMJ Open, tested five chatbots in February 2025 and found half of the answers problematic, 20% highly so, on questions chosen from areas prone to misinformation. He argues that chatbots sound sure, invent things, and do not know what to ask, above all with people who are not doctors. Better models will come, he says, but trust should wait for proof.
- **Source:** Please don't trust your chatbot for medical advice, https://garymarcus.substack.com/p/please-dont-trust-your-chatbot-for. BMJ Open audit: https://bmjgroup.com/substantial-amount-of-medical-information-provided-by-popular-chatbots-inaccurate-and-incomplete/. Both read in full.
- **Kind:** opinion. A persistent critic of language models. The audit's authors say their hostile questions may overstate the problem.
- **Current?** The studies used models now replaced. OpenAI reports large gains since (D7); D5 supports his worry on newer ones.
- **Find on page:** "Four studies in four journals"

## Not covered

- **How Claude's newest models do with patients.** No independent study of Claude 5.x answering real people's health questions was found, and no Anthropic data on how such chats go. `Everyday use, thinking skills and dependence.md`, B1, says how often people ask Claude about their own health.
- **Papers we could not open.** Many journal pages refused to load, so the Science, Lancet, JAMA and several Nature Medicine results were read through releases, preprints or press. Each Source line says so.
- **Missing areas:** AI replies to patient messages, surgery, tissue samples, nursing, hospital scheduling, care in poorer countries beyond Kenya, and what Chinese patients experience.
- **The older history.** IBM's Watson is in `Timeline of AI.md`, C6. Hinton's failed forecast that radiologists would be replaced is in `Experts elsewhere.md`, B1.
- **Medical images and general models:** scores that survive with the picture removed are in `Seeing - images, documents and screens.md`, E8.
