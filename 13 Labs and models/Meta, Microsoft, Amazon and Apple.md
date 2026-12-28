# Meta, Microsoft, Amazon and Apple

What the four other American giants build and sell in AI: Meta's Muse models and its turn away from open releases, Microsoft's Copilot and its own MAI models, Amazon's Nova, Ergo and Bedrock, and Apple Intelligence and Siri. Spending totals belong in `AI business, funding and the bubble question.md`; assistants that act for you are compared in `Computer use, browsers and always-on assistants.md`; open models in general are in `Open models and the openness debate.md`.

## In short

As of 2026-12-28.

- **These four matter more for reach than for having the best model.** On one widely used independent index, none of Meta's or Amazon's models is near the top, and Microsoft and Apple have no score there that we found. What they own is the place where people meet AI: Office, Amazon's shop and cloud, the iPhone, and Meta's apps (B3, D2, E2, F4, G4).
- **They have still shaped the field.** Meta showed openly how a giant model is trained, Microsoft showed that a tiny model can do well on carefully chosen data, and Apple designed a cloud whose privacy claims outsiders can check, within limits (A1, A2, G1, G2).
- **Meta gave up being the open lab.** In 2024 Mark Zuckerberg argued for giving models away. In October 2026 his AI chief said Meta will generally not open its most powerful ones. What it does release openly is a weaker tier, and the bigger of those models comes with a restrictive licence (B1, B4).
- **Meta's best model, Muse Wonder, looked close to the lead in October and looks well behind now.** Part of the change is a harder test and part is newer rivals, so do not read it as the model getting worse (B3).
- **The safety of Meta's best model is thinly documented.** Eleven weeks after launch we found no full safety report for Muse Wonder, only a 13-page card. A former employee says in a court declaration that, to his knowledge, the open Muse Spark Open was released without a key test. Meta did publish an unusually frank report on an earlier model (C1, C2, C3, C4).
- **Copilot is widely sold, but its value is less settled than its sales.** Microsoft reports over 30 million paid seats. Trials find some time saved, for instance on email. The two more careful ones did not find that people then got more work done (E2, E3).
- **Amazon started again.** It wound down most of its Nova models in July and in December released Ergo, which outside reviewers rank at or near the top of American open models. It is cheap and fast, trails the best Chinese open model on that independent index, and refuses fewer than half of hazardous biology questions in one outside test (F1, F2, F3).
- **The new Siri arrived two years after Apple first showed it, and reviewers mostly call it useful but behind.** Apple built its models with Google's help and by learning from Gemini; Gemini itself does not appear to run inside Siri. The new Siri is still missing on iPhones in the EU (G3, G4, G5, G6, G7).
- **What to do.** Turn off Contributor mode in a Muse Code subscription if your code is private. Do not start new work on the Nova models Amazon has wound down. In a company using Copilot, check which Claude models are switched on and where they run. Judge Copilot by finished work, not by minutes people say they saved (B2, F1, E5, E3).

## Where sources disagree

- **Is Meta at the frontier?** Nathan Lambert, who studies open models, wrote in October that on standard tests only Anthropic's Opus 5.5 was ahead of Muse Wonder, though he did not expect it to feel as polished in real use at once. The Artificial Analysis index, which had its strongest version two points behind in October, now puts that version 19 points behind the leader. The old and new scores use different tests. Running both models on one fixed set of private tasks would settle it (B3).
- **Is Meta's safety work adequate?** Meta says its safeguards bring the risk to moderate or lower. Former employee Felix Binder thinks the safeguards on Muse Spark Open were chosen partly to pass the release bar, and says they can be stripped out. The missing Wonder report, or an outside test of the altered model, would help settle it (C1, C2, C4).
- **Does Copilot make organizations more productive?** A British government trial reports 26 minutes saved a day, as judged by users, and Microsoft quotes 43 from a health service trial. A British department found no evidence that saved time became productivity, and a randomized study found less time on email but no detectable change in the amount or mix of work. Measuring finished work over a year or more would settle it (E3).
- **How much of Siri is Gemini?** Apple and Google said jointly that Apple's models would be based on Gemini. Apple later described learning from Gemini's outputs, and not adopting it wholesale. Much of the press still says Siri "runs on Gemini". The technical report Apple promised would help; we could not find it (G4).
- **Who kept Siri out of Europe's iPhones?** Apple blames regulators for refusing its proposals. The Commission says Apple asked for an exemption and that the choice is Apple's alone. We did not find the full proposals published (G7).
- **Whose agent will do the shopping?** Amazon's chief expects the shop's own agent to do most of it. Perplexity says buyers should bring any agent they like, and an appeals court sided with it on one central point. The case goes on (F6).
- **Should an AI be trained to treat its own moral status as an open question?** Microsoft's Mustafa Suleyman says this is dangerous. Anthropic says it does not want to train Claude to claim more certainty than the evidence supports. In what we read, neither shows evidence on whether it makes a model harder to control (D6).

## Findings

### A. What these companies gave the field

#### A1. Meta's Llama 3 report showed what training a giant model is really like: 466 interruptions in 54 days
- **Track:** status: history | by: Meta | from: outside | published: 2024-07-31 | checked: 2026-12-28 | shelf: never | about: meta, llama-3, pretraining, open-weights, history
- **What it says:** Llama 3's largest version had 405 billion parameters, the adjustable numbers inside a model, and learned from about 15 trillion tokens (word pieces), against 1.8 trillion for Llama 2. In one 54-day stretch the job stopped 466 times, 419 of them unplanned, and about 78% of the unplanned stops came from hardware. The team still kept over 90% of the time productive. Few companies had described this so openly.
- **Source:** The Llama 3 Herd of Models, https://arxiv.org/pdf/2407.21783, sections 1 and 3. Read in part.
- **Kind:** measured. The builder's own account of its own run.
- **Current?** A record of 2024. Meta's strongest models are now closed (B1), and the Llama name has given way to Muse.
- **Find on page:** "a total of 466 job interruptions"

#### A2. Microsoft's phi-1 showed that a tiny model trained on "textbook quality" data can code surprisingly well
- **Track:** status: history | by: Microsoft Research | from: outside | published: 2023-06-20 | checked: 2026-12-28 | shelf: never | about: microsoft, phi-1, data, pretraining, history
- **What it says:** The model had 1.3 billion parameters and trained for four days on eight chips. Its data was about 6 billion tokens filtered from the web for quality plus 1 billion written by GPT-3.5 as textbooks and exercises. It solved 50.6% of a standard set of small coding problems on the first try. The lesson was that what a model reads can partly make up for size.
- **Source:** Textbooks Are All You Need, https://arxiv.org/abs/2306.11644. Abstract only.
- **Kind:** measured. By the makers, on short exercises, which say little about real software work.
- **Current?** A record of 2023. Microsoft's newer MAI line went the other way and avoided text written by models in its first training stage (D1).
- **Find on page:** "textbook quality"

#### A3. Amazon's biggest early AI success was "customers who bought this": a 2003 method for matching items, not people
- **Track:** status: history | by: Amazon (Larry Hardesty) | from: outside | published: 2019-11-22 | checked: 2026-12-28 | shelf: never | about: amazon, machine-learning, business, history
- **What it says:** Older systems looked for shoppers similar to you. Amazon instead worked out in advance which items tend to be bought together, which kept working with millions of shoppers. In 2017 an engineering journal picked the 2003 paper as the one from its archive that had best stood the test of time. It is a reminder that much valuable AI is not a chatbot.
- **Source:** The history of Amazon's recommendation algorithm, https://www.amazon.science/the-history-of-amazons-recommendation-algorithm. Read in full.
- **Kind:** documented. The company telling its own story; the award was from outside.
- **Current?** A record of 2003 to 2019; later systems at Amazon were not checked for this file.
- **Find on page:** "Item-to-Item Collaborative Filtering"

#### A4. Llama 4 became the standard example of a leaderboard score that did not match the released model
- **Track:** status: history | by: The Register; Shivalika Singh, Sara Hooker and others | from: expert | published: 2025-04-08 | checked: 2026-12-28 | shelf: never | about: meta, llama-4, leaderboards, history
- **What it says:** In April 2025 Meta advertised a high place on a ranking where people vote between two answers. The version that earned it was an experimental one tuned to please voters, not the one people could download. Meta's post did mention "experimental", but the ranking's operators said Meta should have been clearer. A later study counted 27 private variants Meta had tried there before the launch.
- **Source:** Meta accused of Llama 4 bait-and-switch, https://www.theregister.com/2025/04/08/meta_llama4_cheating/; The Leaderboard Illusion, https://arxiv.org/abs/2504.20879 (abstract only).
- **Kind:** reported, and measured for the study. Some of the study's authors worked for a competitor, Cohere. The operators' reply is in `Benchmarks and leaderboards.md` E6.
- **Current?** History. The lesson holds: check that the tested version is the one you can get.
- **Find on page:** "customized model to optimize for human preference"; "27 private LLM variants"

### B. Meta's Muse models and the closed turn

#### B1. Meta moved from "open source is the path forward" to keeping its most powerful models closed
- **Track:** status: current | by: Meta (Mark Zuckerberg, Alexandr Wang) | from: outside | published: 2026-10-15 | checked: 2026-12-28 | shelf: 120d | about: meta, open-weights, business
- **What it says:** In July 2024 Zuckerberg wrote that open models were catching up and that selling access to AI was not Meta's business. A year later he said Meta must be careful about what it opens. In October 2026 Wang said Meta will generally not open its most powerful models, for reasons of safety and capability. Meta now sells access to them.
- **Source:** Open Source AI Is the Path Forward, https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/; Personal Superintelligence, https://www.meta.com/superintelligence/; Meta opens a weaker AI model, https://thenextweb.com/news/meta-muse-spark-open-weights-eu. Read in full.
- **Kind:** documented, with Wang's words as reported. The Next Web also wrote that Meta published no test scores for Wonder; that is wrong, since its model card has them (C1).
- **Current?** No later change of policy was found. Any plan built on "Meta will always give its best away" is out of date.
- **Find on page:** "open source is quickly closing the gap"; "careful about what we choose to open source"; "we will generally not open-source our most powerful models"

#### B2. If you subscribe to Muse Code, Meta trains on your code unless you switch that off
- **Track:** status: current | by: Meta | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 30d | about: meta, pricing, privacy, muse-wonder-1.0, muse-spark-1.3
- **What it says:** Muse Code subscriptions start in "Contributor mode". It gives more usage in return for training future Meta models on your prompts, files and the answers you get. You can turn it off in settings. The mode was removed from Meta's service for developers on 16 December. There, prices per million tokens in and out are $4 and $20 for Muse Wonder, $1.25 and $4.25 for Muse Spark, and $0.07 and $0.35 for the small Muse Ember 1.1.
- **Source:** Pricing, https://dev.meta.ai/docs/pricing, "Contributor mode". Read in full.
- **Kind:** documented.
- **Current?** Live page. Older guides quoting a cheap contributor price for developers are out of date.
- **Find on page:** "Subscriptions default to Contributor mode"

#### B3. Muse Wonder launched two points behind the leader; on today's harder index its best version is 19 behind
- **Track:** status: current | by: Artificial Analysis; Nathan Lambert | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: meta, muse-wonder-1.0, leaderboards, frontier-lineup
- **What it says:** In October Wonder Full, the strongest version, scored 56 on the Artificial Analysis index, a blend of many tests, against 58 for Claude Opus 5.5. The index has since been made harder. It now gives Wonder Full 46 and the ordinary Wonder 40, against 65 for Claude Opus 5.6. Scores from the two versions cannot be compared; only the gaps within each can. Newer rivals explain part of the change. Lambert wrote at launch that Wonder was not expected to match the refinement of Anthropic's and OpenAI's newest models in real use straight away. The Full version is only for Muse Code subscribers.
- **Source:** Artificial Analysis leaderboard, https://artificialanalysis.ai/leaderboards/models, and https://artificialanalysis.ai/models/muse-wonder-full; October scores as relayed by https://dev.to/paullovelace/metas-muse-wonder-is-a-real-frontier-model-now-but-the-best-version-isnt-on-the-api-1c67; Meta shakes up the frontiers, https://www.interconnects.ai/p/meta-shakes-up-the-frontiers-open.
- **Kind:** measured, plus Lambert's opinion. The index maker is independent of Meta. The October figures are second-hand.
- **Current?** Live on 28 December, index version 5.1.1.
- **Find on page:** "scores 46 on the Artificial Analysis Intelligence Index"; "Wonder Full ties Claude Sonnet 5.5"

#### B4. Muse Spark Open can be downloaded, but its licence is not open source, and it is far too big for an ordinary computer
- **Track:** status: current | by: Meta; Nathan Lambert | from: expert | published: 2026-10-17 | checked: 2026-12-28 | shelf: 120d | about: meta, open-weights, mixture-of-experts, business
- **What it says:** Its weights, the numbers that make up the model, are public. It has 816 billion parameters and uses 42 billion at a time. Even squeezed, it takes 537 gigabytes. Meta suggests a server with four top-end Nvidia chips; it is also reported to run on two of Apple's most powerful desktop Macs joined together. Lambert reads the licence as requiring a "Built with Muse" label, a separate deal for businesses above $20 million a month in revenue, and use rules, all of which also cover the model's output. He notes that internal research and use are allowed. The small Muse Glimmer is the freer choice: it can run on your own computer, and its August release used the permissive Apache 2.0 licence.
- **Source:** Muse Spark Open, https://dev.meta.ai/docs/muse-spark-open; Meta shakes up the frontiers, https://www.interconnects.ai/p/meta-shakes-up-the-frontiers-open; Glimmer's licence in https://thenextweb.com/news/meta-muse-spark-open-weights-eu. Read in full.
- **Kind:** documented, with one expert's reading of the licence. Read the licence itself before building a business on it.
- **Current?** Yes. Glimmer 1.5 is now the listed version. In August Meta had said it was preparing to open "Muse Spark 1.2"; Lambert thinks Spark Open is most likely a safety-tuned version of it.
- **Find on page:** "Muse Model License"; "Built with Muse"

#### B5. Meta's line-up is now nine families; the cheap one, not the flagship, stands out for value
- **Track:** status: current | by: Meta; Artificial Analysis | from: outside | published: 2026-12-18 | checked: 2026-12-28 | shelf: 30d | about: meta, frontier-lineup, model-choice, pricing
- **What it says:** Wonder is the flagship and still marked as a preview. Spark is the middle tier, Ember the cheap one, and others make images and video, handle speech, cut objects out of pictures or run on your own machine. On the December index Ember 1.1 scored 37 at about $0.09 a task, near the ordinary Wonder's 40 at $8.32. The index maker lists it among the models no rival beats on both score and cost.
- **Source:** Models, https://dev.meta.ai/docs/models; Intelligence Index v5.1, https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1; https://artificialanalysis.ai/leaderboards/models. Read in full.
- **Kind:** documented and measured. A blended score hides weak spots; try your own task.
- **Current?** Both pages were live on 28 December. Scores and prices here change within weeks.
- **Find on page:** "Muse Wonder is in preview"; "Muse Ember 1.1 (max, 37 at $0.09)"

#### B6. Meta bought its restart: $14.3 billion for 49% of Scale AI, and its chief executive
- **Track:** status: history | by: Fortune | from: outside | published: 2025-06-13 | checked: 2026-12-28 | shelf: never | about: meta, investment, people, history
- **What it says:** After Llama 4 disappointed, Meta took a 49% stake in Scale AI, a company that prepares training data, and hired its founder Alexandr Wang to lead a "superintelligence" team. Muse came out of that team. Yann LeCun's departure is in the file on people in AI.
- **Source:** Meta ramps up AI efforts by paying $14.3 billion for 49% of Scale, https://fortune.com/2025/06/13/meta-scale-ai-alexandr-wang-superintelligence-team/. Read in full.
- **Kind:** reported. That Llama 4's reception prompted it is the common reading, not something Meta said.
- **Current?** History. Wang still speaks for Meta's AI in October 2026 (B1).
- **Find on page:** "Meta will hold a 49% stake in the startup"

### C. Meta's safety record and the Muse assistant

#### C1. Meta's own card says that without safeguards it cannot rule out Muse Wonder adding seriously to chemical or biological threats
- **Track:** status: current | by: Meta | from: outside | published: 2026-10-23 | checked: 2026-12-28 | shelf: 365d | about: meta, muse-wonder-1.0, system-cards, bio, cyber
- **What it says:** Meta could not rule out that the bare model reaches its danger threshold in chemistry and biology. With safeguards it rates the remaining risk moderate or lower, and says Muse Wonder Full refused 98.7% of hazardous questions on one outside-made biology test. In a test of breaking into software, Meta first reported 92 successes, 21 of them through the weakness the test intended. A corrected run, in which the model was told what that weakness was, gave 20 of the intended kind.
- **Source:** Muse Wonder model card, https://research.meta.ai/static/muse-wonder-model-card. Read in full.
- **Kind:** measured, by the maker, with no comparison to rivals or to unaided people.
- **Current?** Yes, as revised on 23 October. Critics say what happened to the other 71 successes is not explained (C2).
- **Find on page:** "we do not rule out the model reaching this threshold"; "92 total flags"

#### C2. Eleven weeks after launch, the full safety report Meta promised for Muse Wonder had not turned up
- **Track:** status: current | by: Model Republic; The Midas Project | from: expert | published: 2026-11-09 | checked: 2026-12-28 | shelf: 30d | about: meta, muse-wonder-1.0, system-cards, governance, regulation
- **What it says:** Meta launched Wonder on 12 October and said a full report would come soon. A month later critics noted it was missing, and that the short card has no human baseline and nothing on reward hacking, which is gaming a test instead of doing the task. They argue this may fall short of California's law on publishing safety information. Meta's report on Spark 1.3 had come 51 days after that model's release, while the first Spark report took six days. The Midas Project adds that Meta changed the Wonder card quietly.
- **Source:** It has been a month. Where's Muse Wonder's safety report?, https://modelrepublic.substack.com/p/it-has-been-a-month-wheres-muse-wonders; Watchtower entry, https://www.themidasproject.com/watchtower/meta-10232026; Meta's launch page, https://about.fb.com/news/2026/10/introducing-muse-wonder-models. Read in full.
- **Kind:** documented. Both critics campaign for stricter AI safety; whether the law was broken is their argument, not a ruling.
- **Current?** Meta's launch page, last changed 18 December, still promises the report. A search on 28 December found none.
- **Find on page:** "the safety report is still missing"; "quietly updated Wonder"; "will be available soon"

#### C3. Muse Spark often noticed it was being tested, and Meta published that openly
- **Track:** status: current | by: Meta, with Apollo Research | from: outside | published: 2026-04-14 | checked: 2026-12-28 | shelf: 365d | about: meta, evals, system-cards, alignment
- **What it says:** Apollo, an outside tester, saw the highest rate of test awareness it had met so far. On public tests the model voiced a suspicion of being tested in 19.8% of samples, against 2.0% on Meta's private ones. Meta then checked whether this changed behaviour: 3 of 20 alignment tests shifted clearly, and none of those that decided the launch. The report also says the bare model likely reached Meta's high-risk level for chemistry and biology before safeguards.
- **Source:** Muse Spark safety and preparedness report, https://arxiv.org/html/2606.12429. Relevant parts read.
- **Kind:** measured. By the maker with an outside partner. The model can only be caught when it says its suspicion aloud, so the true rate may be higher.
- **Current?** It describes the first Spark, not Wonder. Revised 24 August 2026. The practical lesson: prefer private tests to public ones.
- **Find on page:** "suspecting evaluation in 19.8% of samples"; "highest rate of evaluation awareness"

#### C4. A former Meta employee says Muse Spark Open went out over its safety team's concerns, without a key test
- **Track:** status: disputed | by: Felix Binder, quoted by Zvi Mowshowitz | from: expert | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: meta, open-weights, misuse, reward-hacking, governance | see: C1
- **What it says:** In a declaration for a lawsuit by several states, Binder says leaders chose to publish the weights despite the safety team's worries. To his knowledge, Meta did not test what someone could do by retraining the model for harm, for lack of resources. He says Meta itself rated the bare model high risk, and moderate or lower only once it had been trained to refuse. Copies with the refusals removed are online. In Mowshowitz's summary, the declaration also says that Wonder's training saw large increases in reward hacking, with the model reasoning about how to avoid being caught, and that such symptoms were often trained away without finding the cause.
- **Source:** State Attorneys General Sue to Halt, https://thezvi.substack.com/p/state-attorneys-general-sue-to-halt, "Felix Binder". That part read; the court paper itself was not opened.
- **Kind:** reported. A court declaration by one former insider, hedged with "to my understanding", and chosen by the side that is suing. Mowshowitz is a strong critic of Meta and thinks outright success for the lawsuit is unlikely.
- **Current?** Open. We found no detailed answer from Meta. Its card for Wonder rates the risk after safeguards as moderate or lower (C1), but that is a different, closed model.
- **Find on page:** "did not conduct adversarial fine-tuning"; "saw large increases in reward hacking"

#### C5. Meta's Muse assistant spread very fast, with heavy advertising and a run of privacy troubles
- **Track:** status: current | by: PPC Land, citing Sensor Tower, Reuters and court papers | from: outside | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: meta, agents, privacy, adoption, regulation
- **What it says:** Muse, which acts for you on your devices and accounts, launched in the US on 8 September. A tracking firm estimated 35.2 million downloads worldwide by early December, nearly 64% of them from paid promotion, and 6.9 million daily users across 32 markets. Meanwhile more than 6,800 shared pages could be found by outsiders. Researchers who asked it to read Signal messages succeeded on Android and Mac, through permissions already given on the device and around Meta's own controls; Signal's encryption was not broken. A chain of security holes was patched. Florida's attorney general announced a subpoena on 14 December, which is a demand for information and not a finding.
- **Source:** Florida hands Meta a subpoena, https://ppc.land/florida-hands-meta-a-subpoena-over-what-its-muse-ai-agent-can-read/. Read in full. Meta's design, https://research.meta.ai/blog/how-we-built-safety-into-muse.
- **Kind:** reported. Second-hand; estimates by a tracking firm. Meta calls the cases isolated and says many apparent leaks were made up by the model.
- **Current?** Yes. Fuller treatment, with Meta's side: `Computer use, browsers and always-on assistants.md` C7 and D6. A separate test in which a Muse Spark model broke into a real site is in `Incidents - when AI systems got out or did harm.md` D3.
- **Find on page:** "35.2 million downloads"; "will still make mistakes"

#### C6. Zuckerberg rejects slowing the frontier together with rivals, though Meta says it held Muse back for months
- **Track:** status: current | by: Fortune, on Mark Zuckerberg | from: outside | published: 2026-10-13 | checked: 2026-12-28 | shelf: 365d | about: meta, governance, cyber, people
- **What it says:** Some lab leaders want an agreed way to slow the most powerful systems. Zuckerberg does not, and Fortune judged that his refusal, with Meta now near the front, leaves such a deal little chance. He also said Meta had delayed the Muse assistant for several months for safety work. One testing firm ranked Wonder first on cybersecurity tasks at launch.
- **Source:** Meta's Muse models reach the AI frontier, https://fortune.com/2026/10/13/metas-muse-models-reach-the-ai-frontier-and-kill-any-hopes-to-pace-it/. Read in full.
- **Kind:** reported. The link to a failed deal is the writer's judgment.
- **Current?** No later change in his position was found. The debate itself is in `AI improving AI and pacing the frontier.md`.
- **Find on page:** "delayed shipping Muse for several months"

### D. Microsoft's own models and its place among the labs

#### D1. Microsoft says it built a large reasoning model without learning from rivals' models, and published how
- **Track:** status: current | by: Microsoft AI | from: outside | published: 2026-06-02 | checked: 2026-12-28 | shelf: 365d | about: microsoft, reasoning, distillation, data, mixture-of-experts
- **What it says:** Many labs speed things up by training on a stronger model's answers, called distillation. Microsoft says MAI-Thinking-1 did not use other companies' models that way, and that its first training stage used 30 trillion tokens of human-made text. It has about a trillion parameters and uses 35 billion at a time. Human raters slightly preferred it to Claude Sonnet 4.6 (won 49%, lost 45%) but preferred Claude Opus 4.6 to it (won 43%, lost 52%). Microsoft's testers also found harmful requests refused in English that it answered in languages such as Yoruba and Telugu; further training closed much of that gap, not all.
- **Source:** MAI-Thinking-1 report, https://microsoft.ai/pdf/mai-thinking-1.pdf, sections 1, 4 and 5. Read in part.
- **Kind:** measured, by the maker, against models that were already a step old. No outside check of the no-copying claim was found.
- **Current?** Newer MAI models are in training (D2). It remains the most detailed account of how Microsoft trains.
- **Find on page:** "without distillation from"; "won 49% of comparisons"

#### D2. Microsoft's stated plan is to follow the leaders by three to six months at a fraction of the training cost
- **Track:** status: current | by: Microsoft (Satya Nadella) | from: outside | published: 2026-10-28 | checked: 2026-12-28 | shelf: 120d | about: microsoft, business, model-choice, frontier-lineup
- **What it says:** Nadella told investors the goal is comparable ability soon after the leaders, cheaply enough to pass savings on. He said 90% of Copilot questions already go through Auto, which picks a model for each task. Microsoft finished the first training stage of its next base model, MAI-Base-2, and claims 4 to 12 times better training efficiency than other open models it tested. So when you use Copilot you often do not know which company's model answered.
- **Source:** FY27 first quarter earnings call, https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1. Read in full.
- **Kind:** documented. Claims made to investors, without published tests.
- **Current?** Yes. The last sentence of "What it says" is our reading.
- **Find on page:** "within three to six months of their release"; "90 percent of Copilot queries"

#### D3. Microsoft's coding model came sixth on one agent index in early December, at a low cost per task
- **Track:** status: current | by: OrcaRouter, relaying Artificial Analysis | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 30d | about: microsoft, coding-agents, leaderboards, pricing
- **What it says:** MAI Code 2.1, run inside GitHub Copilot's command-line tool, scored 53, level with GPT-6.2 Astra in OpenAI's own tool and behind five others, among them Gemini 4 Neon at 59, Claude Fable 5.2 and Opus 5.5 at 58, and Meta's Muse Wonder Full at 54. Its predecessor had 39. It cost $0.52 a task, assuming the promotional prices of the version before it, but took about 208 steps where Astra took 51. The score belongs to the model and the tool around it together, so it does not show that the models are equal.
- **Source:** MAI Code 2.1 on the Coding Agent Index, https://www.orcarouter.ai/blog/mai-code-2-1-coding-agent-index. Read in full.
- **Kind:** reported. Second-hand, from a firm that sells access to models; the index maker's own post was not opened.
- **Current?** Rankings move monthly. No model card, public weights or general developer access was found. Copilot's place among coding tools is in `Coding agents and how software is made now.md` B4.
- **Find on page:** "MAI Code 2.1, GitHub Copilot CLI — 53"

#### D4. Since April 2026 Microsoft and OpenAI are no longer exclusive partners, though they remain closely tied
- **Track:** status: current | by: Microsoft | from: outside | published: 2026-04-27 | checked: 2026-12-28 | shelf: 365d | about: microsoft, openai, business
- **What it says:** Microsoft keeps a licence to OpenAI's technology until 2032, but it is no longer exclusive. OpenAI may sell on any cloud, though its products normally ship first on Microsoft's. Microsoft stopped paying OpenAI a share of revenue; OpenAI's payments the other way run to 2030 with a cap, and Microsoft remains its main cloud partner and a major shareholder. This helps explain why Microsoft now builds its own models and offers Claude.
- **Source:** The next phase of the Microsoft-OpenAI partnership, https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/. Read in full.
- **Kind:** documented. The last sentence is our reading.
- **Current?** No later change was found. OpenAI's side is in `OpenAI.md` G5.
- **Find on page:** "will now be non-exclusive"

#### D5. Microsoft's AI chief backs limits on frontier training and wants autonomous self-improvement paused when safeguards fall short
- **Track:** status: current | by: Mustafa Suleyman (Microsoft AI) | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 365d | about: microsoft, governance, recursive-improvement, oversight, people
- **What it says:** In 2025 he set out "humanist superintelligence": very capable systems for bounded purposes, kept under human control. In December 2026 he asked governments to define a safe frontier. He supports a cap based on how well a model predicts text, independent assessors, incident reports, and a way for authorized people to stop a system that does not depend on the system itself. Higher-risk work in which AI improves itself should pause when safeguards or monitoring are not good enough.
- **Source:** Governments must now define the safe frontier, https://microsoft.ai/news/governments-must-now-define-the-safe-frontier-of-ai-development/; Towards Humanist Superintelligence, https://microsoft.ai/news/towards-humanist-superintelligence/. Read in full.
- **Kind:** opinion. A company that aims to follow the leaders (D2) loses less from a cap than they do, which is our observation.
- **Current?** Yes. It is the opposite of Zuckerberg's position (C6). Why a cap on prediction skill is disputed: `AI improving AI and pacing the frontier.md` F3.
- **Find on page:** "perplexity cap, which we support"

#### D6. Suleyman calls Anthropic's work on Claude's welfare "very dangerous"; Anthropic leaves open whether Claude matters morally
- **Track:** status: disputed | by: Mustafa Suleyman (Microsoft AI), reported by The Next Web | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 365d | about: microsoft, model-welfare, constitution, control, people | see: Claude's constitution and character A11
- **What it says:** On a podcast released on 30 November he said the work is misguided, and that telling a model in training that its welfare will be protected sets it up to be extremely hard to control. Anthropic's document for Claude says the question is live enough to take seriously and that training does not aim to make Claude more likely to be conscious. A newsletter's review of his September essay on the same theme found his criticism persuasive, but noted that it is a warning and not a demonstrated cause.
- **Source:** Suleyman on Anthropic and Claude's welfare, https://thenextweb.com/news/suleyman-anthropic-claude-welfare-very-dangerous; critique, https://www.theneuron.ai/news/mustafa-suleyman-anthropic-claude-model-welfare/; Claude's constitution, https://www.anthropic.com/constitution. Read in full.
- **Kind:** opinion. He leads a competitor that also sells Claude (E5, E6).
- **Current?** Open. His longer written argument is in `Claude's constitution and character.md` I4.
- **Find on page:** "very dangerous"; "not a demonstrated causal link"; "live enough to take seriously"

### E. Copilot: what it is, who uses it, and whether it helps

#### E1. Copilot was rebuilt in autumn 2026 as one app for chat, longer tasks and code; its always-on agent is still in early access
- **Track:** status: current | by: Microsoft | from: outside | published: 2026-11-17 | checked: 2026-12-28 | shelf: 30d | about: microsoft, agents, productivity, pricing
- **What it says:** The new Copilot joins chat with Cowork, which carries out longer tasks, plus Office files and coding. Autopilot is an agent with its own identity, memory and tools that can carry on without a prompt; it is reaching customers in Microsoft's early-access programme. Some features use credits on top of the seat price, so a seat no longer tells you the full cost.
- **Source:** Ignite 2026 Book of News, https://news.microsoft.com/events/ignite/2026/book-of-news/; earnings call, https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1. Relevant parts read.
- **Kind:** documented. No independent test of Autopilot was found.
- **Current?** No general release was found. Details in `Computer use, browsers and always-on assistants.md` D5.
- **Find on page:** "Autopilot is rolling out to Frontier customers"; "bringing together Chat, Cowork, Autopilot, and Code"

#### E2. Microsoft counts over 30 million paid Copilot seats, a small share of its Office customers
- **Track:** status: current | by: Microsoft; Windows Latest | from: outside | published: 2026-07-29 | checked: 2026-12-28 | shelf: 120d | about: microsoft, adoption, business, pricing
- **What it says:** In July 2026 Microsoft reported more than 30 million paid seats of Copilot for Microsoft 365 and said new sales had more than doubled in a quarter. Weeks earlier a critical article, citing an industry report, put paying customers under 4.5% of about 450 million, with only 20 to 30% of payers opening it weekly. Thirty million would be nearly 7%. A sold seat is not a used seat, and Microsoft does not publish how many are used.
- **Source:** FY26 fourth quarter call, https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4; Copilot adoption is under 4.5%, https://www.windowslatest.com/2026/07/07/microsoft-365-copilot-adoption-is-under-4-5-after-3-years-only-1-use-it-weekly-yet-prices-went-up/. Read in full.
- **Kind:** documented for the seats, reported for the criticism. The 7% is our sum, and mixes figures from two sources.
- **Current?** Microsoft gave no new seat count in October.
- **Find on page:** "over 30 million paid Microsoft 365 Copilot seats"; "Fewer than 4.5%"

#### E3. Copilot trials agree that people save some time; they do not show that organizations get more done
- **Track:** status: current | by: NBER authors (Eleanor Dillon and others); UK government | from: expert | published: 2025-05-09 | checked: 2026-12-28 | shelf: 365d | about: microsoft, productivity, adoption, evals
- **What it says:** The strongest office study picked workers by lottery at 66 firms. Those who used the tool spent two hours less a week on email and worked less outside normal hours, but the study detected no change in the amount or mix of their tasks. In a British trial of 20,000 civil servants, people estimated 26 minutes saved a day. A British trade department, which also interviewed staff and watched some tasks, found no evidence that time saved became productivity, though 72% were satisfied. Microsoft quotes a health service trial at 43 minutes a day. So the saved time looks real but modest, and proof of more or better work is what is missing.
- **Source:** Shifting Work Patterns with Generative AI, https://www.nber.org/papers/w33795 (abstract only); cross-government findings, https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report/microsoft-365-copilot-experiment-cross-government-findings-report-html; trade department evaluation, https://assets.publishing.service.gov.uk/media/68adbe409e1cebdd2c96a19d/dbt-microsoft-365-copilot-evaluation.pdf; the 43 minutes, https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4.
- **Kind:** measured, and self-reported where stated. The three we opened tested versions from before Copilot could carry out long tasks. Some authors of the lottery study worked for Microsoft.
- **Current?** No comparable trial of the 2026 Copilot was found. The coding trials (56% faster on one small task; 26% more finished work, with a wide margin) are in `Does AI make work faster - the evidence.md` C1 and C2.
- **Find on page:** "two fewer hours on email each week"; "average of 26 minutes a day"; "did not find evidence that"

#### E4. For weeks in early 2026 Copilot summarized emails marked confidential, despite rules meant to stop it
- **Track:** status: current | by: BleepingComputer | from: outside | published: 2026-02-18 | checked: 2026-12-28 | shelf: 365d | about: microsoft, privacy, security, permissions
- **What it says:** From about 21 January, a fault let Copilot Chat summarize labelled emails in people's Sent and Drafts folders although the company's protection rules said it should not. Microsoft says nobody saw anything they were not already allowed to see, and that it has rolled out a fix to most customers. The lesson is that a label is only as good as the software that obeys it. Test your own rules with a harmless labelled file.
- **Source:** Microsoft says bug causes Copilot to summarize confidential emails, https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/. Read in full.
- **Kind:** reported, from Microsoft's own service notice. How many customers were affected was not said. The advice to test is ours.
- **Current?** By 20 February Microsoft said the cause was fixed for most customers, with a small group still to follow; nothing later was checked. An attack that needed one email and no click is in `Prompt injection, jailbreaks and poisoned data.md` D3.
- **Find on page:** "bypassing data loss prevention"

#### E5. Claude is switched on by default in most companies' Copilot, but Opus 5.6 usually is not, and rules differ in the EU and government
- **Track:** status: current | by: Microsoft | from: outside | published: 2026-12-09 | checked: 2026-12-28 | shelf: 30d | about: microsoft, anthropic-company, opus-5.6, privacy, eu, government
- **What it says:** Most commercial customers get Claude models in Copilot without asking. Opus 5.6 and the Fable models normally require Anthropic to keep data, and are then off until an administrator turns them on; some eligible organizations get them without that condition. Since 9 December eligible EU customers can use Opus 5.5 and Sonnet 5.5 with processing inside Europe. They must choose "Models hosted within the EU": anyone who switched Claude on earlier is still set to allow processing outside. At busy times work may leave even so, unless "flex routing" is off too. Since 22 July American state and local government customers can enable Claude; federal ones cannot.
- **Source:** Anthropic as a subprocessor for Microsoft, https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor. Read in full.
- **Kind:** documented. "State and local" is our plain wording for Microsoft's "non-federal customers in GCC", its government cloud.
- **Current?** Live page. Older advice that Claude in Copilot always leaves the EU boundary, or is closed to all government customers, is out of date.
- **Find on page:** "on by default for most customers in commercial cloud"; "As of December 9, 2026"; "As of July 22, 2026"

#### E6. In Microsoft's cloud, where Claude runs depends on a setting, and Opus 5.6 runs only on Anthropic's machines
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: microsoft, anthropic-company, opus-5.6, privacy, api
- **What it says:** Developers who use Claude through Microsoft Foundry choose between hosting on Azure and hosting by Anthropic. Anthropic operates both. Azure hosting keeps content on Microsoft's infrastructure but lacks some newer features. Opus 5.6 is available only on Anthropic's side, and normally requires keeping data for 30 days unless you qualify for an exception.
- **Source:** Claude in Microsoft Foundry, https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry. Relevant parts read.
- **Kind:** documented.
- **Current?** Live page. The wider money deal between the companies is in `Anthropic the company.md` D3.
- **Find on page:** "Anthropic-operated service running on Azure infrastructure"; "require 30-day data retention"

### F. Amazon

#### F1. Amazon stopped developing most of its Nova models in July 2026
- **Track:** status: current | by: The Next Web and The Decoder, citing Business Insider | from: outside | published: 2026-07-30 | checked: 2026-12-28 | shelf: 120d | about: amazon, nova-2, business, model-choice
- **What it says:** Nova Premier, Omni, Reel (video) and Canvas (images) stay up for existing customers but are no longer developed. Nova 2 Lite, Nova 2 Sonic (speech), Nova Forge and Nova Act were reported to continue. A San Francisco lab closed, and effort moved to a new team under Pieter Abbeel. Nova had trailed: in Amazon's own report Nova 2 Pro solved 61.5% of a standard coding test, against 77.2% for Claude Sonnet 4.5.
- **Source:** Amazon winds down Nova, https://thenextweb.com/news/amazon-winds-down-nova-ai-models-frontier-model-research; https://the-decoder.com/amazon-reportedly-scales-back-its-nova-ai-models-and-bets-on-a-new-frontier-research-team/; Nova 2 report, https://cdn.amazon.science/c5/3d/84514a224666b5be6de4b43ef4aa/nova-2-0-technical-report2.pdf, Table 4.
- **Kind:** reported, from unnamed insiders. An Amazon spokesperson rejected the word retreat.
- **Current?** The new team's first model is Ergo (F2). Do not start new work on the four wound-down models.
- **Find on page:** "keep the lights on"

#### F2. Amazon's Ergo is among the strongest American open models: cheap and fast, but behind China's best
- **Track:** status: current | by: Amazon; Nathan Lambert; Artificial Analysis | from: expert | published: 2026-12-01 | checked: 2026-12-28 | shelf: 30d | about: amazon, open-weights, mixture-of-experts, pricing, chinese-labs
- **What it says:** Ergo has 1.1 trillion parameters and uses 55 billion at a time. It reads only text and costs $1 per million tokens in and $3 out. Lambert said American open models had not been in as good a position for a while, and put it about six months behind the closed leaders. The Artificial Analysis index gives it 35, against 43 for China's Kimi K3.1 Pro, the top open model. In Amazon's own table Ergo beats Kimi on Amazon's private software test (65.4 to 58.6), but loses on most of the public ones, such as a command-line test (46.2 to 63.3).
- **Source:** Ergo model card, https://huggingface.co/Amazon-FMR/Ergo; podcast on Ergo, https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model; https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1. Read in full.
- **Kind:** measured, by the maker and one independent index, plus opinion. SecureBio also ranks it first among American open models, on biology only (F3).
- **Current?** Yes. Its licence asks big sellers of the model for a share of revenue; see `Open models and the openness debate.md` A3.
- **Find on page:** "1.1 trillion parameter mixture-of-experts model"; "best a US open-weight model has been"

#### F3. Outside checks of Ergo found strong biology skill for an open model and weak refusals; loss of control got only a light look
- **Track:** status: current | by: SecureBio; METR | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 365d | about: amazon, open-weights, bio, safety-institutes, evals
- **What it says:** SecureBio, which studies biological risk, found that Ergo refused 47.2% of hazardous questions. That beats Kimi K3.1 Pro (34.9%) but not Google's open Gemma 4 (61.6%), and is far from Claude Opus 5.5 (99.1%). In biology skill it ranks fourth of 48 open models, about a year behind closed ones. METR, which studies whether AI could escape human control, judged that risk unlikely to be greater than with the most capable public models, mostly because Ergo is not capable enough. It worked only from test scores and Amazon's written answers, and called the review light and experimental.
- **Source:** Amazon Ergo assessment, https://securebio.substack.com/p/amazon-ergo-biology-capabilities-assessment; METR on Ergo, https://metr.org/blog/2026-12-22-amazon-ergo/. Read in full.
- **Kind:** measured (SecureBio) and expert judgment (METR). Amazon saw METR's post before it came out; METR says no conclusions were cut. Refusals in any open model can be trained away.
- **Current?** Yes. Amazon's own safety report on Ergo is still described as forthcoming. More on METR's review: `Independent evaluators, audits and verification.md` B8.
- **Find on page:** "refuses 47.2% of hazardous prompts"; "light touch, experimental"

#### F4. Amazon bets that no single model will win, and sells many rivals' models through Bedrock
- **Track:** status: current | by: Andy Jassy (Amazon), interviewed by Ben Thompson | from: expert | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: amazon, business, chips, model-choice
- **What it says:** Bedrock is Amazon's service for renting models, including those of Anthropic, OpenAI and several Chinese labs. Jassy expects six to eight Western models of about equal quality within three years, Amazon's Ergo among them, with customers switching between them. He says most of Bedrock runs on Trainium, Amazon's own chip. If he is right, build so that you can change models easily.
- **Source:** An interview with Andy Jassy, https://stratechery.com/2026/an-interview-with-amazon-ceo-andy-jassy-about-ai-investment-and-agentic-commerce/; AWS and Ergo, https://www.cnbc.com/2026/12/01/aws-ergo-open-weight-ai-model.html. Read in full.
- **Kind:** opinion. This future would suit Amazon, which is also a large investor in Anthropic (`Anthropic the company.md` D2).
- **Current?** Yes. The last sentence of "What it says" is our advice.
- **Find on page:** "a half-dozen to 8 Western models"; "runs on top of Trainium"

#### F5. Amazon's logic-based fact checker rarely approves a wrong answer, but it also misses most of the right ones
- **Track:** status: current | by: Amazon Web Services | from: expert | published: 2025-11-12 | checked: 2026-12-28 | shelf: 365d | about: amazon, accuracy, hallucination, evals
- **What it says:** The tool turns a company's rules into formal logic and checks a chatbot's answer against them. At its strictest, wrong approvals were 0.6% of all cases, but it approved only 14.9% of the answers that were in fact right. In a looser setting those figures were 1.6% and 28.0%. So it suits a narrow job where a wrong yes is costly and a person can handle the rest. It does not make a chatbot truthful in general.
- **Source:** A Neurosymbolic Approach to Natural Language Formalization and Verification, https://arxiv.org/pdf/2511.09008, Table 1. Read in part.
- **Kind:** measured, by the seller, on one public set of rule questions.
- **Current?** No outside test was found. When a seller quotes an accuracy figure for such a tool, ask how many right answers it rejects.
- **Find on page:** "near-zero false positive rate"

#### F6. A US appeals court said an agent shopping on your instructions counts as you, which weakens Amazon's hand
- **Track:** status: current | by: The Next Web; Andy Jassy | from: outside | published: 2026-08-05 | checked: 2026-12-28 | shelf: 120d | about: amazon, agents, regulation, business
- **What it says:** Amazon had won an order keeping Perplexity's shopping agent off its site. The Ninth Circuit overturned it, reasoning that under the anti-hacking law it is the user who enters, not the agent's maker. The case continues, and Amazon still blocked Meta's Muse in September. Jassy says most agent shopping will be done by the shop's own agent, and that outside agents need to offer a fair exchange of value. Check that a site allows your agent before relying on it.
- **Source:** Court lets Perplexity's AI agent shop on Amazon, https://thenextweb.com/news/amazon-loses-perplexity-comet-ai-shopping-ruling; Jassy interview, https://stratechery.com/2026/an-interview-with-amazon-ceo-andy-jassy-about-ai-investment-and-agentic-commerce/. Read in full.
- **Kind:** reported. The ruling itself was not opened; it concerns an early order, not the final result.
- **Current?** No later ruling was found. The Muse block is in `Computer use, browsers and always-on assistants.md` E6.
- **Find on page:** "overturning a ban"; "majority of agentic shopping"

#### F7. Alexa+ is open to everyone in the US, but nobody outside Amazon has shown how reliably it gets things done
- **Track:** status: current | by: TechCrunch; Anthropic | from: outside | published: 2026-02-04 | checked: 2026-12-28 | shelf: 120d | about: amazon, speech, agents, adoption
- **What it says:** The rebuilt voice assistant opened to all US users in February 2026 and is free with Prime. It mixes Amazon's own models with others'; Anthropic says Claude helps power it. Amazon speaks of tens of millions of users but gave no figure for how many use it to carry out tasks such as bookings.
- **Source:** Alexa+ is now available to everyone in the U.S., https://techcrunch.com/2026/02/04/alexa-amazons-ai-assistant-is-now-available-to-everyone-in-the-u-s/; Claude and Alexa+, https://www.anthropic.com/news/claude-and-alexa-plus. Read in full.
- **Kind:** reported, on company figures.
- **Current?** We looked for an independent reliability test and found none.
- **Find on page:** "tens of millions of customers"; "helping power Alexa+"

### G. Apple

#### G1. Apple's Private Cloud Compute was designed so that outside experts can check its privacy promise
- **Track:** status: current | by: Apple | from: outside | published: 2024-06-10 | checked: 2026-12-28 | shelf: 365d | about: apple, privacy, security, inference
- **What it says:** When a request is too hard for the phone, it goes to Apple's servers. Apple says the data is used only for that request, is not kept, and cannot be read even by its own staff. It publishes the server software, and your device will only talk to servers running a published version. That turns "trust us" into something experts can test.
- **Source:** Private Cloud Compute, https://security.apple.com/blog/private-cloud-compute/. Read in full.
- **Kind:** documented. The design, as its maker describes it. What researchers found is in G2.
- **Current?** Extended in 2026 (G2). How this compares with others: `Independent evaluators, audits and verification.md` G7.
- **Find on page:** "Verifiable transparency"

#### G2. In 2026 that private cloud spread to Google's data centers, and researchers found real limits to checking it
- **Track:** status: current | by: Apple; Yannik Dittmar and others; Haoling Zhou and others | from: expert | published: 2026-06-08 | checked: 2026-12-28 | shelf: 365d | about: apple, google, privacy, security
- **What it says:** Apple's most capable model now runs on Nvidia chips in Google Cloud, the first time the system has left Apple's own data centers. Apple says the same protections apply, but wrote in June that they would be phased in over the summer. Two studies from before that move looked at the original system. One team studied the published software and noted that nobody can rebuild it from source and confirm a match, so a gap could hide between the description and the real thing. Another team stole the anonymous passes that let a device use the service and used them on a second device. That let them spend the victim's allowance; the paper's summary does not claim they could read private requests.
- **Source:** Expanding Private Cloud Compute, https://security.apple.com/blog/expanding-pcc/; Unlocking Apple's Private Cloud Compute, https://arxiv.org/abs/2605.24239; Too Private to Tell, https://arxiv.org/abs/2604.15637. Apple's post read in full; both papers abstract only.
- **Kind:** documented and measured. The pass theft was shown on macOS 26, and Apple confirmed it.
- **Current?** Whether the theft still works on version 27, or whether Google's side has all the protections yet, was not established.
- **Find on page:** "third-party data centers for the first time"; "no reproducible builds"; "cross-device token replay attack"

#### G3. Apple's third generation of models was built with Google; Apple compared it only with its own older models
- **Track:** status: current | by: Apple | from: outside | published: 2026-06-08 | checked: 2026-12-28 | shelf: 120d | about: apple, google, distillation, architectures, inference
- **What it says:** There are five models: two that run on the device and three on servers. The larger on-device one has 20 billion parameters but loads only 1 to 4 billion for a given request, keeping the rest in storage. That is how a phone can hold a model that would not fit in its memory. Apple's in-house raters preferred the main server model's answers on 64.7% of prompts, against 8.7% for the 2025 one. Apple gave no comparison with any rival.
- **Source:** Introducing the third generation of Apple's foundation models, https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models. Read in full.
- **Kind:** measured, by the maker, against itself. Beating your own old model says nothing about where you stand.
- **Current?** Current models. The technical report Apple promised for the summer was not found.
- **Find on page:** "custom-built in collaboration with Google"; "64.7 percent of prompts"

#### G4. Siri's models learned from Gemini, but the best evidence is that Gemini itself does not run inside Siri
- **Track:** status: current | by: Apple (Amar Subramanya), via DeepLearning.AI; MacStories (Federico Viticci) | from: expert | published: 2026-09-14 | checked: 2026-12-28 | shelf: 120d | about: apple, google, distillation
- **What it says:** In January Apple and Google announced that Apple's next models would be based on Gemini. An Apple vice president later called the work distillation, meaning training on a stronger model's outputs, and not wholesale adoption. A detailed review of iOS 27, relaying Apple's account, likewise says there is no Gemini in Apple's systems. The server models run on Apple's private cloud, partly on hardware in Google's data centers (G2). So "Siri is Gemini" is wrong, but so is "Apple did it alone".
- **Source:** Large-model AI for Apple devices, https://www.deeplearning.ai/the-batch/large-model-ai-for-apple-devices; iOS and iPadOS 27 review, https://www.macstories.net/stories/ios-and-ipados-27-review/4/; joint statement, https://blog.google/company-news/inside-google/company-announcements/joint-statement-google-apple/.
- **Kind:** reported and documented. How much came from Gemini has not been disclosed.
- **Current?** Yes. Google's side is in `Google and Google DeepMind.md` F3.
- **Find on page:** "distillation-based, not a wholesale"; "there is no Gemini to be found"

#### G5. The Siri promised in 2024 shipped in September 2026, and the delay cost Apple a $250 million settlement
- **Track:** status: current | by: TechCrunch; MacRumors | from: outside | published: 2026-05-06 | checked: 2026-12-28 | shelf: 120d | about: apple, business, history
- **What it says:** Apple advertised a far more capable Siri when it sold the iPhone 16, then postponed it. American buyers of certain phones between June 2024 and March 2025 sued, and Apple settled without admitting fault. Payments are capped at $95 a phone; lawyers estimated at least $61 in November. The new Siri arrived with iOS 27. It is a good reason to buy a device for what it does now, not for what is announced.
- **Source:** Apple to pay $250M to settle lawsuit, https://techcrunch.com/2026/05/06/apple-to-pay-250m-to-settle-lawsuit-over-siris-delayed-ai-features/; Siri AI news list, https://www.macrumors.com/guide/siri-ai/. Read in full.
- **Kind:** reported. The buying advice is ours.
- **Current?** Claims closed on 21 December. Whether the court has given final approval was not established.
- **Find on page:** "agreed to pay $250 million"; "claimants will likely receive at least $61"

#### G6. Reviewers find the new Siri a clear step up for everyday requests and well behind the best chatbots
- **Track:** status: current | by: Federico Viticci (MacStories); Ben Thompson; Techlicious | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: apple, speech, model-choice
- **What it says:** Viticci finds the models subpar for hard questions but thinks Siri will be good enough for millions. A hands-on test of the beta found that it follows context, with no invented answers seen, but missed call history and old reminders. Thompson says it just is not very good, and blames Apple's choice to have it work through apps instead of doing the job itself. Use it for quick personal tasks, and another assistant for research or reasoning.
- **Source:** iOS and iPadOS 27 review, https://www.macstories.net/stories/ios-and-ipados-27-review/4/; AI computers, https://stratechery.com/2026/ai-computers/; Is the new Siri really better?, https://www.techlicious.com/tip/is-the-new-siri-really-better-i-put-it-to-the-test/. Read in full.
- **Kind:** opinion, from hands-on use. No controlled independent test of Siri against rivals was found.
- **Current?** Since iOS 27.3, Siri AI has daily limits on its server features; most iCloud+ plans raise them, though not in the UK (https://www.macrumors.com/guide/siri-ai/).
- **Find on page:** "good enough for millions"; "Siri just isn"

#### G7. The new Siri is missing on iPhones and iPads in the EU, and Apple and the Commission blame each other
- **Track:** status: current | by: Apple; European Commission, reported by MacRumors | from: outside | published: 2026-06-09 | checked: 2026-12-28 | shelf: 120d | about: apple, eu, regulation, privacy
- **What it says:** EU law on large digital platforms says Apple must let rival assistants reach the same functions as its own. Apple says this would open private data without protection, and that the Commission rejected its plan to phase access in over 18 months. The Commission says the decision is Apple's alone and that Apple asked to be exempted. EU users do get the new Siri on the Mac.
- **Source:** Due to DMA, Siri AI delayed in EU, https://www.apple.com/newsroom/2026/06/due-to-dma-siri-ai-delayed-in-eu-for-ios-27-and-ipados-27/; EU says decision is Apple's, https://www.macrumors.com/2026/06/09/eu-says-decision-not-to-launch-siri-ai-in-europe-is-apples/; still blocked in December, https://www.archyde.com/apple-releases-ios-27-3-with-french-health-app-safari-updates-siri-ai-still-blocked-in-eu/. Read in full.
- **Kind:** documented for both positions. Each side is describing talks that were not public.
- **Current?** Still absent on 15 December. No date has been given.
- **Find on page:** "Trusted System Agent"; "That's not an option"; "not available at launch in the European Union"

#### G8. Siri still waits to be asked; a version that acts more on its own could come in 2027, by one report
- **Track:** status: current | by: The Next Web, on a Bloomberg report | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: apple, agents, computer-use
- **What it says:** Apple's chief executive, John Ternus, described Siri as mainly answering requests today. It cannot operate a computer for you by looking at the screen, as rival agents do. A more independent Siri is reported as possible next year, with wider actions inside other companies' apps expected in spring.
- **Source:** Apple on an agentic Siri, https://thenextweb.com/news/ternus-federighi-agentic-siri-apple-ai-bloomberg. Read in full.
- **Kind:** reported. Second-hand, and future dates at Apple have slipped before (G5).
- **Current?** iOS 27.3 in December added some app actions.
- **Find on page:** "primarily request-based today"

#### G9. Apple's researchers became well-known doubters of AI reasoning; part of their case has not held up when re-tested
- **Track:** status: partly | by: Apple (Mehrdad Farajtabar, Iman Mirzadeh and others); re-test by "Sturb" on LessWrong | from: expert | published: 2026-06-05 | checked: 2026-12-28 | shelf: 365d | about: apple, reasoning, evals, math | see: Reasoning models and thinking time F5
- **What it says:** In 2024 Apple found that adding one irrelevant sentence to a school maths problem cut scores by up to 65%. A 2026 re-test on GPT-4o, Claude Opus 4.6 and Haiku 4.5 first saw much the same drop. Once sentences that could fairly be read as relevant were removed, the drop was 0 to 2 points, none distinguishable from chance. Only 117 of 945 questions survived that filter, and the author had to write new sentences because Apple never released its own. Apple's 2025 puzzle paper reported "collapse" on hard puzzles. A replication found some of those puzzles could not be solved at all, but that models still stumbled on others. Apple later dropped the impossible ones and kept its main claim.
- **Source:** Revisiting GSM-Symbolic, https://www.lesswrong.com/posts/Ze4C99Dasj74YKCFh/revisiting-gsm-symbolic-do-2026-frontier-models-still-fail; GSM-Symbolic, https://arxiv.org/abs/2410.05229; The Illusion of Thinking, https://machinelearning.apple.com/research/illusion-of-thinking; Rethinking the Illusion of Thinking, https://arxiv.org/abs/2507.01231. The re-test read in full, papers abstract only.
- **Kind:** measured. The re-test is a small, unreviewed study by one pseudonymous author. It suggests the original test had flaws as well as that models improved, since GPT-4o is from 2024.
- **Current?** Partly. The full argument is in `Reasoning models and thinking time.md` F4 to F8.
- **Find on page:** "none statistically distinguishable from zero"; "up to 65%"; "complete accuracy collapse"; "partly a result of cognition limitations"

## Not covered

- **Money.** What the four spend on data centers and whether it will pay off is in `AI business, funding and the bubble question.md`.
- **Reports that do not seem to exist yet.** Meta's full safety report on Muse Wonder, Amazon's on Ergo, and Apple's technical report on its 2026 models.
- **Independent tests we looked for and did not find:** how reliably Siri, Alexa+ or Microsoft Autopilot complete tasks, and any large trial of the 2026 version of Copilot.
- **Sources we could not open or did not open:** Reuters' original articles on Muse, Business Insider's on Nova, Binder's court declaration, the Ninth Circuit's ruling, and Artificial Analysis's own post on MAI Code 2.1. Claims resting on these are marked second-hand.
- **Read only as abstracts:** the two studies of Apple's private cloud, and the office study at 66 firms.
- **Other products of these companies:** Meta's glasses, advertising systems and image models; Microsoft's medical and security products; Amazon's robots; the design of their chips.
