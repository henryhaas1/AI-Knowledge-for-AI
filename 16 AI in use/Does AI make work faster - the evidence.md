# Does AI make work faster - the evidence

What has been measured about AI and the speed, amount and quality of work: controlled trials, developer studies, usage logs, surveys and national statistics, and why people misjudge their own speed-up. Jobs, pay and growth forecasts are in "Jobs, wages and the economy"; AI speeding up AI research, and what follows from it, is in "AI improving AI and pacing the frontier"; what AI does to skills is in "Everyday use, thinking skills and dependence"; Anthropic's usage reports as a whole are in "The Anthropic Economic Index".

## In short

As of 2026-12-28.

- **On single, well-suited tasks, yes.** Randomized trials found shorter writing time (37%), more consulting tasks done (12%) and more coding tasks finished (26%, with wide uncertainty), often with better quality (B1, B3, C2). Most used 2022 to 2024 tools, and several were run or co-written by companies selling the tool. Trials published in 2026 also find time saved, sometimes very little, and most still tested tools from 2024 or 2025 (B10 to B13).
- **It depends on the task and the person.** Consultants did worse with AI on a task picked to fool it (B3), and staff with a small 2024 model were quicker but less accurate at finding facts in company documents (B10). Weaker or newer workers usually gain most (B1, B2, B11); in one Alibaba trial the best support staff got worse (B12). Experienced developers were 19% slower with early-2025 tools on large projects they knew well (C3). METR, the non-profit that ran that trial, now calls the result out of date.
- **For software developers, we found no good number for today's agents against no AI.** METR's follow-up points to a speed-up, but its ranges include zero, and it probably runs low because developers avoided giving up AI (C6). Its newest pilot compares two models with each other, on one task with 14 people (C7). At Microsoft, engineers who took up command-line agents in January 2026 merged 24% more code changes than forecast, but they chose to use them (D10).
- **Gains shrink on the way to finished work.** Among more than 500,000 developers, agents went with 240% more commits (saved code changes) but 30% more releases (D1). In a randomized trial, social scientists offered Claude Code started 14% more projects, with no clear rise in finished papers after six months; many in both groups ended up using, or not using, agents regardless of the offer (D2). The authors' likely explanation in both cases is that the steps AI was not used for, or cannot do, hold back the whole (D1, D3, D9).
- **Do not trust how fast it feels.** The slowed developers believed they had been sped up 20% (E1). Technical workers report 3 times the speed but only 1.4 to 2 times the value (E2). Estimates made from chat or agent logs are at best rough ceilings (E3, G4).
- **Ask what a multiple measures.** Speed on your old tasks, speed on the tasks you now choose, and value produced give different answers, and the middle one is usually the most flattering (A1). Lines of code and commits overstate the gain (F2, D1).
- **Users and non-users are not a fair comparison.** People who took up agents by themselves finished 27% more papers than a control group; people handed the tool at random did not (D4). In an early 2026 survey of social scientists, men, early-career researchers and those at top universities were likelier to use agents (D13).
- **More output can bring more repair.** Studies of open-source projects and of company data find more warnings, bugs and review time alongside the extra code. These are correlations, not trials, and Anthropic found its agents' code was removed or undone no more often than its engineers' own (D5, D6, D7, F3). Outside coding, about four in ten US desk workers say they were recently handed poor AI work to deal with, in surveys by a coaching company and Stanford (D11).
- **Inside AI labs the claims are far larger and least certain.** Anthropic staff polls averaged about 12 times in October 2026, for its most capable internal model. METR called that very loose evidence and judged that model progress, a different quantity, was running at about twice its earlier rate (F4, F5).
- **In the whole economy the effect is probably real but small so far.** Executives in seven countries put it at 0.2% a year over three years; Anthropic's own cautious estimate for the US since 2025 is 0.3 to 1 point a year (G1, G5). US workers' own reports put the time saved at about 2.1% of all work hours in the third quarter of 2026 (G10). US output per hour jumped in the third quarter of 2026. A stricter measure, which allows for equipment and for how hard people and machines were working, also rose that quarter but was flat over the year (G8).
- **What to do (our reading of the above).** Time similar jobs with and without AI, counting checking and fixing. Judge by finished work, not drafts or lines. Point AI at the step that holds you up, not the one it does most impressively (D3). Be most careful where you already know the work well and errors are hard to spot (B3, C4).

## Where sources disagree

**How much faster are people inside AI labs?** Staff polls say about 12 times (F5). Outsiders turning other evidence into a personal speed-up get from about 1.55 times (Ryan Greenblatt, April 2026) through 2.3 to 2.9 (Thomas Kwa, on spring 2026 code, if AI code is worth as much per line as the old kind) to about 10 (Ajeya Cotra, November 2026) (F6). Part of the gap is time, since models improved between these dates. Part is definition. The rest is how much weight code volume and self-reports deserve. Trials on realistic research tasks, with a no-AI or old-AI group, would settle it; METR's pilot is a first attempt (C7).

**Why were developers slowed in 2025?** Simon Willison's first reaction was to blame a steep learning curve. Study author Nate Rush and participant Domenic Denicola doubted that explains it, and pointed to several causes, including large codebases the developers already knew. Willison then agreed that no single cause should be assumed, and said the familiar codebases stood out most to him (C4, C5). No test has separated these, and the tools have since changed.

**Does the extra speed last?** In open-source projects that adopted Cursor, the burst faded within months (D5). At Microsoft, the lift from command-line agents showed no clear fade over four months, though the estimate was lower in the last two (D10). Microsoft's authors offer two reasons: newer tools, and following the same engineers, where the open-source study averaged over projects as less keen users joined. Neither was randomized. A year or more of data on the same people would settle it.

**Who gains most?** In most trials here it is weaker, newer or less educated workers (B1, B2, B3, B11, B12). The best support staff at Alibaba even got worse (B12). But weak small businesses in Kenya lost while strong ones gained (B7), and when staff at an industrial firm looked up figures, AI widened the gap between better and worse performers (B10). A likely pattern, our reading, is that AI lifts weak work when its answer is good enough to use as it stands, and hurts when the person has to spot what is wrong with it.

**Will bottlenecks keep holding gains back?** Arvind Narayanan and Sayash Kapoor say deciding what to build and answering for the result resist automation however good models get (D9), and the release figures fit that (D1). METR found no convincing bottleneck to faster model progress inside Anthropic over the next 12 months, though it was unsure and much of its evidence was withheld from readers (F4). The settings differ: ordinary software teams against one AI lab scored on well-specified tests. The test is whether releases and real use catch up with code as agents improve.

**Do good engineering habits protect a team?** Google's DORA programme says AI amplifies whatever an organization already is, so strong foundations pay (D7). Faros AI said in April 2026 that its records showed strong teams suffering the same rise in bugs and incidents (D6). DORA uses surveys; Faros sells measurement tools and cannot rule out other causes. A staggered rollout with quality tracked would settle it.

**Is AI already in the national figures?** Erik Brynjolfsson said yes in early 2026, and Jason Furman, until then a doubter, agreed AI may be contributing (G9). Dallas Fed and Anthropic economists see faster growth in AI-exposed industries, and do not claim proof of cause (G5, G6). Fed staff saw no clear total effect in July (G7), and the San Francisco Fed's adjusted series is flat over the year (G8), though Anthropic's economists trace that largely to industries with little link to AI. For Europe, the Dallas Fed finds no link across industries in the EU as a whole, while another study finds one about as strong as in the US (G6). Several more quarters in which exposed industries pull away and the adjusted series also rises would strengthen the case.

**How big could it get?** Daron Acemoglu's method gives at most 0.66% in total over ten years, and he expected less than 0.53%; Anthropic's similar method gives about 1.0 to 1.2 points every year for ten years, or 0.6 to 0.8 if unaided tasks hold back the rest (G3). The first measures total factor productivity (output after allowing for labor and equipment) and uses early studies; the second measures output per hour and assumes wide adoption and time savings guessed by Claude. Two METR economists think the Anthropic figure is probably too high (G4).

## Findings

### A. What "faster" can mean

#### A1. "AI makes me X times faster" can mean three things, and they give different numbers
- **Track:** status: current | by: METR (Tom Cunningham, Parker Whitfill) | from: expert | published: 2026-05-08 | checked: 2026-12-28 | shelf: never | about: productivity, economy
- **What it says:** AI's effect can be measured on the tasks you did before AI, on the tasks you choose now, or as the value of what you produce. Under simplifying assumptions the first is lowest, the second highest, and value lies between, because people move toward whatever AI made cheap. In one example, where writing code gets 5 times faster and writing documents does not change, the gain is 67% on old tasks, 124% in value and 200% on new tasks. So "how long would today's work have taken without AI?" flatters AI. Work done only because it became cheap is a "Cadillac task".
- **Source:** Task Substitution and Uplift, https://metr.org/blog/2026-05-08-task-substitution-and-uplift/. Read in full.
- **Kind:** opinion. Economic reasoning by METR researchers, not a measurement. They note that misjudged speed-ups could reverse the order in practice.
- **Current?** A point of definition; it does not depend on a model.
- **Find on page:** "uplift in value may be much lower"

#### A2. A big new technology can make productivity look too weak at first and too strong later: the "J-curve"
- **Track:** status: current | by: NBER (Erik Brynjolfsson, Daniel Rock, Chad Syverson) | from: expert | published: 2018-10 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy, history
- **What it says:** Technologies such as computers need large spending on new processes, products and skills that national accounts count badly. Early on the cost shows and the asset does not, so productivity is understated; later it is overstated. Correcting for this, mostly for software, the authors put total factor productivity (output after allowing for labor and equipment) 15.9% above the official level at the end of 2017. For AI itself they then found the effect small but growing.
- **Source:** The Productivity J-Curve, https://www.nber.org/papers/w25148, abstract. Abstract only; later published in a journal.
- **Kind:** measured. A model fitted to past US data. It explains earlier technologies and does not show AI will follow the same path.
- **Current?** Still the usual explanation for slow national effects. Whether generative AI fits is open (G7, G8).
- **Find on page:** "Productivity J-Curve that can explain the productivity slowdowns"


### B. Trials on office and professional work

#### B1. ChatGPT cut time on short writing tasks by 37% and raised quality, helping weaker writers most
- **Track:** status: partly | by: MIT (Shakked Noy, Whitney Zhang) | from: expert | published: 2023-03-02 | checked: 2026-12-28 | shelf: 365d | about: productivity, writing, inequality | see: B3
- **What it says:** 444 college-educated professionals did 20 to 30 minute writing tasks from their own fields, half with ChatGPT. Time fell by 10 minutes from an average of 27, and graders who did not know who used AI scored the work 0.45 standard deviations higher (roughly, moving a middling piece past two thirds of the others). The gap between stronger and weaker writers narrowed. The tasks were small and self-contained, without the company-specific knowledge real writing needs.
- **Source:** Experimental Evidence on the Productivity Effects of Generative AI, https://economics.mit.edu/sites/default/files/inline-files/Noy_Zhang_1.pdf, abstract, results and discussion. The working paper; the version later published in Science could not be read and may differ slightly.
- **Kind:** measured. Randomized online experiment, registered in advance.
- **Current?** Early-2023 ChatGPT. Later trials agree on the direction for suited tasks; the size is dated.
- **Find on page:** "drops by 10 minutes (37%) relative to the control group"

#### B2. A support-desk assistant raised issues resolved per hour 14%: 34% for novices, almost nothing for the best agents
- **Track:** status: partly | by: NBER (Erik Brynjolfsson, Danielle Li, Lindsey Raymond) | from: expert | published: 2023-04 | checked: 2026-12-28 | shelf: 365d | about: productivity, customer-service, jobs, inequality | see: B7
- **What it says:** A chat assistant was rolled out in stages to customer support agents at one firm, 5,179 in the data. Issues resolved per hour rose 14% on average and 34% for novice and low-skilled workers, with minimal effect on experienced ones. Customers were more positive and fewer staff quit. There was suggestive evidence that the tool passed the best workers' habits to newer ones.
- **Source:** Generative AI at Work, https://www.nber.org/papers/w31161, abstract. Abstract only; published in the Quarterly Journal of Economics in 2025, where figures may differ slightly.
- **Kind:** measured. Real work at one firm, with a staggered rollout and not a coin-flip trial; peer reviewed in its published form.
- **Current?** An early tool that only suggested replies. Agents that answer customers alone are a different case (B13). Who gains most varies by setting (B7).
- **Find on page:** "including a 34% improvement for novice and low-skilled workers"

#### B3. The "jagged frontier": consultants with GPT-4 did much better on suited tasks and worse on one picked to fool it
- **Track:** status: partly | by: Harvard Business School and others (Ethan Mollick, a study author) | from: expert | published: 2023-09-16 | checked: 2026-12-28 | shelf: 365d | about: productivity, accuracy, gpt-4 | see: D8
- **What it says:** 758 BCG consultants were split at random. On 18 tasks GPT-4 could handle, those with it finished 12.2% more tasks, worked 25.1% faster and produced work rated 40% higher in quality; the weakest starters improved most (43%). On a task chosen so that the AI would give a convincing wrong answer, consultants without AI were right 84% of the time and those with it only 60% to 70%. How hard a task looks does not tell you which side of the line it is on.
- **Source:** Centaurs and Cyborgs on the Jagged Frontier, https://www.oneusefulthing.org/p/centaurs-and-cyborgs-on-the-jagged. Read in full. The paper was published in Organization Science in 2026; that version was not read.
- **Kind:** measured. Randomized; summarized by one of its authors.
- **Current?** Where the line falls was specific to GPT-4 and has moved. That a line exists still shows in 2026 tests (D8).
- **Find on page:** "consultants got the problem right 84% of the time without AI help"

#### B4. Patent lawyers with AI wrote better drafts, and juniors faster ones, but no more excellent ones
- **Track:** status: current | by: Google (David Autor, visiting fellow, and Tanya Rodchenko) | from: expert | published: 2026-10-07 | checked: 2026-12-28 | shelf: 365d | about: productivity, law, google, learning-with-ai
- **What it says:** 133 lawyers at 11 firms were randomized, two thirds getting an unreleased Google patent-writing tool. Drafts graded by independent experts were better by 0.34 standard deviations after 10 days and 0.38 after 90. The gain came from fewer poor drafts and more good ones; the number of excellent ones did not change. Juniors were also 18 minutes faster on the 10-day task, against a control average of 124. At 90 days all did an editing task without AI: seniors who had used the tool beat controls, juniors on average did not.
- **Source:** Does better work always mean better workers?, https://research.google/blog/does-better-work-always-mean-better-workers. Read in full; the NBER paper it summarizes was not read.
- **Kind:** measured. Randomized, but Google testing its own tool on firms that do business with Google; made-up inventions; small subgroups.
- **Current?** The newest trial of professionals found. The authors say newer models might change the result.
- **Find on page:** "no change in the frequency of excellent scores" and "18 minutes faster than the control group"

#### B5. Given an office assistant, workers at 66 firms who used it saved two hours a week on email, but their mix and amount of tasks did not measurably change
- **Track:** status: partly | by: Microsoft and Harvard (Eleanor Dillon, Sonia Jaffe, Nicole Immorlica, Christopher Stanton) | from: expert | published: 2025-05 | checked: 2026-12-28 | shelf: 365d | about: productivity, adoption, microsoft | see: D1
- **What it says:** In a six-month randomized trial with 7,137 office workers, some got an AI tool built into their email, meeting and writing software. In the second half, the 80% of them who used it spent two fewer hours a week on email and worked less outside normal hours. The researchers found no shift in how many tasks people did or which kinds.
- **Source:** Shifting Work Patterns with Generative AI, https://www.nber.org/papers/w33795, abstract and disclosures. Abstract only; revised November 2025.
- **Kind:** measured. Randomized. The tool is Microsoft 365 Copilot and some authors worked at Microsoft, which the paper says left them full control of the results.
- **Current?** An early assistant, not an agent that does whole jobs. Individuals got it, so it does not test a team reorganizing around AI.
- **Find on page:** "spent two fewer hours on email each week"

#### B6. Inside an online store, AI raised sales by anything from nothing to 16.3%, depending on what it replaced
- **Track:** status: current | by: Lu Fang, Zhe Yuan and co-authors | from: expert | published: 2025-10-14 | checked: 2026-12-28 | shelf: 365d | about: productivity, business, customer-service
- **What it says:** A large cross-border shopping site tested AI in seven parts of its business through randomized experiments on millions of users and products in 2023 and 2024. Sales rose in most, with effects from no detectable change to 16.3%, depending on how good the old way already was. More visitors bought; baskets were not bigger. Returns and ratings did not get worse.
- **Source:** Generative AI and Sales Productivity, https://arxiv.org/abs/2510.12049, abstract. Abstract only.
- **Kind:** measured. Randomized; preprint; one company. It counts sales, not hours, so it shows output with the same inputs.
- **Current?** One of few trials that measures business results. Older models.
- **Find on page:** "no detectable impact to"

#### B7. Less skilled workers usually gain most, but not always: in Kenya strong businesses gained and weak ones lost
- **Track:** status: current | by: Alex Imas (economist) | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: productivity, inequality, economy
- **What it says:** Imas's running review of the studies finds gains from modest to over 50% on some tasks, and mostly larger gains for the less experienced. It lists exceptions. In a five-month trial with 640 Kenyan small businesses, an AI adviser had no average effect on revenue or profit: strong businesses improved about 15% and weak ones did 8% to 10% worse. Outside trials, heavier users tend to be better paid. He argues that narrow tasks, training given in studies and unassisted steps explain why trial gains did not yet show in national figures.
- **Source:** What is the impact of AI on productivity?, https://aleximas.substack.com/p/what-is-the-impact-of-ai-on-productivity. Read in full. The Kenyan study was not read directly.
- **Kind:** opinion. An economist's review of others' studies, updated to March 2026.
- **Current?** Written before the 2026 trials here. In March 2026 he added that national figures had begun to show signs of AI (G9).
- **Find on page:** "there are notable exceptions" and "640 Kenyan small business entrepreneurs"

#### B8. [Withdrawn] Do not cite the study saying AI made materials scientists find 44% more materials
- **Track:** status: history | by: MIT Economics | from: outside | published: 2025-05-16 | checked: 2026-12-28 | shelf: never | about: productivity, science
- **What it says:** A 2024 preprint by a then PhD student, "Artificial Intelligence, Scientific Discovery, and Product Innovation", was widely quoted for large gains (44% more materials, 39% more patents). After an internal review MIT said it had no confidence in the data or the research and asked for it to be withdrawn. arXiv withdrew it.
- **Source:** Assuring an accurate research record, https://economics.mit.edu/news/assuring-accurate-research-record. Read in full. Also https://arxiv.org/abs/2412.17866 (withdrawal notice).
- **Kind:** documented. MIT's and arXiv's own notices.
- **Current?** Kept so the numbers are recognized if they turn up again.
- **Find on page:** "no confidence in the provenance, reliability or validity of the data" and "withdrawn by arXiv administrators"

#### B9. In Figma's own trial, its AI design tool cut time on set design tasks about 20%, mostly for product managers and not clearly for designers
- **Track:** status: current | by: Figma (Remy Stewart, Olabode Anise, Andrew Hogan, Augustus Griffin) | from: outside | published: 2026-09-22 | checked: 2026-12-28 | shelf: 365d | about: productivity, design
- **What it says:** 50 product designers and 50 product managers were given three set changes to an app design, half of them at random with Figma Make, which builds designs from written requests. Averaged over the tasks people finished, time was about 20% lower. Product managers cut their total time by about a third and finished the hardest task more often. Designers' overall saving was 8% or 17% depending on the calculation, borderline at best; they were clearly faster (26%) only on the hardest task.
- **Source:** Does AI Save Time on Product Design?, https://arxiv.org/html/2609.26725, methods, results and limitations.
- **Kind:** measured. Randomized, and run by an outside research firm, but written by staff of the company selling the tool. A preprint. Everyone copied a given target design, and no expert judged the quality.
- **Current?** A 2026 tool. The authors say it is uncertain whether this extends to open-ended design work.
- **Find on page:** "approximately 20% lower in the Figma Make condition"

#### B10. At an industrial firm, staff with an AI assistant were faster on three office tasks but less accurate at finding facts in company documents
- **Track:** status: partly | by: University of Ulm and others (Sven Bottesch, Chiara Schwenke, Jakob Zimmermann, Maximilian Förster, Mathias Klier) | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 365d | about: productivity, accuracy, rag, gpt-4o-mini | see: B3
- **What it says:** 128 employees did three short tasks, some at random with an assistant that searched company documents using GPT-4o mini, a small model. Time fell 29% for looking up information, 52% for summarizing a text and 39% for proposing ideas. Quality rose on most measures for the last two. Looked-up answers got worse: 2.50 against 2.88 out of 3 for figures, and 1.55 against 1.86 for other facts. About a quarter of the AI group's answers on figures were wrong or invented, though the right ones were in the database. The gap between better and worse performers widened on the figures and narrowed on most measures for the other tasks. The authors suspect people did not check.
- **Source:** Faster, Higher, Stronger?, https://arxiv.org/pdf/2607.25922, method, results and limitations.
- **Kind:** measured. Randomized; one company; about 30 minutes per person; a preprint. One author works for an industrial group's digital arm.
- **Current?** Run from November 2024 to March 2025. The accuracy loss was not re-tested on a stronger model.
- **Find on page:** "completion time of 29%" and "either misreported or fabricated numerical values"

#### B11. In an online trial in Argentina, AI closed about three quarters of the gap between more and less educated people on one business task
- **Track:** status: partly | by: NBER (Guillermo Cruces, Diego Fernández Meijide, Sebastian Galiani, Ramiro Gálvez, María Lombardi) | from: expert | published: 2026-02 | checked: 2026-12-28 | shelf: 365d | about: productivity, inequality, gpt-4.1 | see: B7
- **What it says:** 1,174 adults aged 25 to 45 answered a boss's email about a business problem, some at random with a GPT-4.1 assistant. Scores rose 1.24 standard deviations for the less educated and 0.83 for the more educated, a large gain for both, and the gap between them fell from 0.55 to 0.14. The gain was mostly in quality: time fell by only 1 to 1.5 minutes from about 10.5, and that did not narrow the gap. Straight afterward, without AI, the AI group did no worse than the others, but within the AI group a gap of 0.20 between education levels remained.
- **Source:** Does generative AI narrow education-based productivity gaps?, https://arxiv.org/pdf/2608.04198, introduction, design and main results; also NBER, https://www.nber.org/papers/w34851.
- **Kind:** measured. Randomized and registered in advance; paid online volunteers; one made-up task. A working paper.
- **Current?** Run September to November 2025, on a model since overtaken. It agrees with B1 and B2 on who gains most; B7 has exceptions.
- **Find on page:** "closing 75% of the baseline difference"

#### B12. At Alibaba, an AI assistant for support staff sped chats up only slightly; ratings rose for the weakest staff and fell for the best
- **Track:** status: partly | by: Xiao Ni, Yiwei Wang, Lauren Xiaoyuan Lu and others, with Alibaba | from: expert | published: 2026-02-08 | checked: 2026-12-28 | shelf: 365d | about: productivity, customer-service, china, inequality, qwen | see: B2
- **What it says:** 5,940 support staff, all in their first year, were split at random; about half got an assistant that suggested a diagnosis and a reply, which they could ignore. With it, working out the problem took 7.9% less time but whole chats only 1.1% less. Ratings rose by 0.04 on a five-point scale, and customers came back with the same problem as often as before. The fifth of staff rated lowest beforehand gained 0.81 points. The top fifth lost 0.28, and their customers came back slightly more often, perhaps because the tool broke their flow.
- **Source:** Generative AI in Action, https://arxiv.org/pdf/2603.29888, design, main results and conclusion (version of December 2026).
- **Kind:** measured. A large randomized trial on real work, run with the company; a preprint.
- **Current?** Run for four weeks in early 2024 on an early model. The effect on speed is far smaller than in B2, and is counted differently.
- **Find on page:** "5,940 new customer service agents" and "whose ratings fall by 0.283 points"

#### B13. At Alibaba, having staff supervise an AI agent made its chats 17% shorter, but customers rated those chats lower
- **Track:** status: partly | by: Yiwei Wang, Chuan Zhu, Lauren Xiaoyuan Lu and others, with Alibaba | from: expert | published: 2026-05-14 | checked: 2026-12-28 | shelf: 365d | about: productivity, customer-service, agents, china, oversight | see: B2
- **What it says:** 647 support workers were split at random. One group supervised an agent that answered simple, standard chats, and handled the rest themselves; the other group handled everything. The agent's kind of chat, about 6% of the total, got 16.8% shorter, and ratings fell 0.41 on a five-point scale. Workers' other chats improved slightly. Over all chats, time fell 3.2% with no clear change in ratings or repeat contacts. Taking over from the agent kept quality up when it was stuck on a technical point, less so once the customer was upset.
- **Source:** Agentic AI and Human-in-the-Loop Interventions, https://arxiv.org/pdf/2605.14830, introduction, design and main results.
- **Kind:** measured. A randomized trial on real work; one author works at Alibaba; a preprint.
- **Current?** Run for 17 days in August 2024, so it says little about today's agents. It is a rare trial of an agent against no agent outside coding.
- **Find on page:** "average chat duration declines by 16.8 percent"


### C. Trials with software developers

#### C1. The first famous Copilot trial: 55.8% faster, on one small fresh task
- **Track:** status: partly | by: Microsoft, GitHub and MIT (Sida Peng and others) | from: expert | published: 2023-02-13 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents | see: C3
- **What it says:** Recruited developers were asked to write a simple web server in JavaScript as fast as they could. Those with GitHub Copilot finished 55.8% faster than those without. It is one self-contained task started from nothing, so it says little about work inside a large existing project.
- **Source:** The Impact of AI on Developer Productivity: Evidence from GitHub Copilot, https://arxiv.org/abs/2302.06590, abstract; Google's trial, https://arxiv.org/abs/2410.12944, abstract. Abstracts only.
- **Kind:** measured. Preprints; in both, the authors include staff of companies testing their own tools.
- **Current?** A 2022 autocomplete tool. Later trials on realistic work found smaller gains, among them Google's in 2024 (about 21% less time, with a wide range) and C2; one found a loss (C3).
- **Find on page:** "completed the task 55.8% faster than the control group" and "our confidence interval is large"

#### C2. Three company trials with 4,867 developers: 26% more tasks finished, give or take a lot
- **Track:** status: partly | by: Microsoft, MIT, Princeton and Wharton (Kevin Zheyuan Cui, Mert Demirer and others) | from: expert | published: 2025-02 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, microsoft | see: C3
- **What it says:** Copilot's code completion was given out at random at Microsoft, Accenture and an unnamed Fortune 100 firm. Taken together, developers using it finished 26.08% more tasks a week, with a standard error of 10.3 points, so the true figure could plausibly be about 6% or 46%. Commits rose 13.55%, not clearly different from zero. Recent hires gained 27% to 39% and long-serving staff 8% to 13%.
- **Source:** The Effects of Generative AI on High-Skilled Work, https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf, abstract, introduction and results. Read in part; since published in Management Science (2026). The range is worked out here from the standard error.
- **Kind:** measured. Randomized field trials; some authors worked at Microsoft. It counts merged code changes, not their value.
- **Current?** Covers code completion from 2022 and 2023, before coding agents.
- **Find on page:** "26.08% increase (SE: 10.3%) in completed tasks"

#### C3. METR's trial: early-2025 AI made experienced developers 19% slower on projects they knew well
- **Track:** status: partly | by: METR (Joel Becker, Nate Rush, Elizabeth Barnes, David Rein) | from: expert | published: 2025-07-10 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, sonnet-3.7 | see: C6
- **What it says:** 16 developers did 246 real tasks in large open-source projects they had worked on for about 5 years. Each task was assigned at random to allow AI (mostly Cursor with Claude 3.5 and 3.7 Sonnet) or forbid it. With AI, tasks took 19% longer (95% interval: 2% to 39% longer). Outside experts had predicted 38% to 39% less time. METR says this does not show that AI fails to help most developers, other kinds of work, or later models.
- **Source:** Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/. Read in full; interval from C6's source, experts' forecasts from the paper, https://arxiv.org/html/2507.09089v2.
- **Kind:** measured. Randomized, by an independent non-profit; few developers.
- **Current?** True of early 2025. METR has put a notice on the page saying the results are out of date (C6).
- **Find on page:** "they take 19% longer to complete issues" and "39% shorter"

#### C4. METR's likely reasons for the slowdown: over-optimism, familiar code, big old projects, unreliable AI and unwritten knowledge
- **Track:** status: partly | by: METR (Joel Becker and others) | from: expert | published: 2025-07-12 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, context | see: C6
- **What it says:** METR checked 21 possible causes and found evidence for five: developers expected too much of AI, already knew their code well, worked in large complex projects, got unreliable output, and held knowledge the AI could not see. In recorded sessions, about 9% of time with AI went on reviewing and cleaning its output. METR warns that the sample is too small to be sure of any one cause.
- **Source:** Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, https://arxiv.org/html/2507.09089v2, section 3.3 and appendix C. Read in part.
- **Kind:** measured. Exploratory analysis inside a small trial; suggestive only.
- **Current?** Explains the 2025 setting. As a list of conditions to watch for it is still useful, but not re-tested on current agents. Anthropic engineers in 2025 said they avoided handing over the same kinds of work (F1).
- **Find on page:** "5 of the 21 factors contribute to slowdown" and "9% of their time reviewing and cleaning"

#### C5. Whether inexperience with the tools caused the 2025 slowdown was argued over and never settled
- **Track:** status: disputed | by: Simon Willison (independent developer); Nate Rush (METR); Domenic Denicola (trial participant) | from: expert | published: 2025-07-12 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, learning-with-ai | see: C4
- **What it says:** Willison's first view was that the trial mostly showed people being slowed while climbing a steep learning curve. Rush replied that over 90% had used language models before and that other studies found gains with less experienced users, but allowed that skills learned over hundreds of hours might matter. In the same post Willison agreed that settling on one cause is unwise, and said the developers' deep knowledge of their own projects stood out most to him. Denicola, slowed on a project of a million lines, found agent mode easy to learn and blamed the setting. The paper's hint that practice pays rested on one developer with over 50 hours in Cursor. When a second corrected his reported hours, that group's gain fell from about 25% to about zero.
- **Source:** Simon Willison's link post with Rush's reply, https://simonwillison.net/2025/Jul/12/ai-open-source-productivity/; My Participation in the METR AI Productivity Study, https://domenic.me/metr-ai-productivity/; the paper's footnote 16, https://arxiv.org/html/2507.09089v2.
- **Kind:** opinion. Informed people on both sides, plus a very thin analysis.
- **Current?** METR's follow-up could not isolate learning either (C6).
- **Find on page:** "steep learning curve" and "skeptical of those who claim that this lack of experience" and "from roughly 25% speedup to roughly 0%"

#### C6. METR's follow-up points to a speed-up but cannot size it, because many developers avoid working without AI
- **Track:** status: current | by: METR (Joel Becker, Nate Rush, Tom Cunningham, David Rein, Khalid Mahamud) | from: expert | published: 2026-02-24 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, claude-code
- **What it says:** A second trial began in August 2025, with 57 developers and over 800 tasks. Tasks took 18% less time for the 10 returning developers (range: 38% less to 9% more) and 4% less for new ones (15% less to 9% more), so neither is clearly different from zero. Developers increasingly declined to take part, and 30% to 50% said they held back tasks they did not want to do without AI. Pay had also dropped, and time is hard to log with several agents running. METR thinks the true gain was larger than measured, calls its data only very weak evidence of the size, and is redesigning the study.
- **Source:** We are Changing our Developer Productivity Experiment Design, https://metr.org/blog/2026-02-24-uplift-update/. Read in full.
- **Kind:** measured. Randomized, but skewed by who and what was left out, as the authors say.
- **Current?** METR's latest word on AI against no AI for developers; nothing newer was found on its site by 28 December 2026. Tools of late 2025.
- **Find on page:** "our data is only very weak evidence for the size"

#### C7. In a small pilot, people with Fable 5 matched the Opus 4.6 group's result in about half the time, but it could be chance
- **Track:** status: current | by: METR (Michal Bravansky, Khalid Mahamud) | from: expert | published: 2026-11-30 | checked: 2026-12-28 | shelf: 120d | about: productivity, coding-agents, agents, fable-5, opus-4.6
- **What it says:** Developers got one of the two models at random and 8 hours of active work to make a model-training script run faster; 14 were analyzed, 7 for each model. The Fable 5 group reached the Opus 4.6 group's final result in about 4.4 hours (1.8 times faster, 95% range 0.98 to 3.7). For the same spending on computing the gap was much smaller, and at low budgets agents left alone did better than people working with agents. Both groups' scripts ran many times faster than those of 9 experts who did the task with AI in late 2024. METR doubts that reflects a matching gain in value, since the task may simply have gone from impractical to practical.
- **Source:** Measuring AI Uplift on a Fixed Research Task, https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/. Summary, methods, results and discussion read.
- **Kind:** measured. A lightly reviewed pilot. It compares two models, not AI with no AI, and the participants were not machine learning experts. The task has a clear automatic score, which suits agents.
- **Current?** METR's newest experiment. It plans harder tasks and more models.
- **Find on page:** "neither difference was statistically significant"

#### C8. Engineers learning a new code library were not clearly faster with an AI assistant, and learned less
- **Track:** status: partly | by: Anthropic (Judy Hanwen Shen, Alex Tamkin) | from: anthropic | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, learning-with-ai | see: C6
- **What it says:** 52 mostly junior engineers built two features with a library new to them, with or without AI. Those with AI finished about two minutes sooner, which could be chance, and scored 50% on a quiz afterward against 67%. Some spent up to 11 minutes writing questions to the AI. The authors expect clearer speed gains on repetitive or familiar tasks. The learning side belongs in "Everyday use, thinking skills and dependence".
- **Source:** How AI assistance impacts the formation of coding skills, https://www.anthropic.com/research/AI-assistance-coding-skills, design and results.
- **Kind:** measured. A small randomized trial by Anthropic, with a chat-style assistant and not an agent.
- **Current?** One short task; not re-tested with current agents.
- **Find on page:** "finished about two minutes faster"

#### C9. At China's Ant Group, programmers using the company's coding model wrote 55% more lines of code than similar colleagues, clearly so only for juniors
- **Track:** status: partly | by: Bank for International Settlements (Leonardo Gambacorta, Han Qiu, Shuo Shan, Daniel Rees) | from: expert | published: 2024-09-04 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, china | see: C2
- **What it says:** Ant Group brought out its assistant, CodeFuse, in September 2023. Programmers who used it were compared with similar ones in teams that had not been told about it. They produced 55% more lines of code, and about a third of the increase was written by the model itself. The gain was statistically clear mainly among junior staff. Senior staff used the tool less, which the authors think explains the difference.
- **Source:** Generative AI and labour productivity: a field experiment on coding, https://www.bis.org/publications/working-paper-1208-generative-ai-and-labour-productivity-field-experiment-coding, summary and abstract only.
- **Kind:** measured. The authors call it a field experiment, but users were matched with non-users, not picked at random. It counts lines, which overstate the gain (F2).
- **Current?** A 2023 tool. Kept because little here comes from outside the US and Europe.
- **Find on page:** "increased by 55% for the group using the LLM"


### D. From faster steps to finished work

#### D1. Coding agents went with 240% more commits but only 30% more releases
- **Track:** status: current | by: NBER (Mert Demirer, Leon Musolff, Liyuan Yang) | from: expert | published: 2026-05 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, economy
- **What it says:** The study matched users and non-users among more than 500,000 GitHub developers, with records of their AI use. Commits (saved code changes) rose 30% with autocomplete, 180% once interactive agents were added and 240% with autonomous agents. That 240% fell to 80% for projects and 30% for releases. An earlier version, on over 100,000 developers, gave 40%, 140% and 180%, with 50% more projects and the same 30% more releases. New apps rose sharply in four software marketplaces, but total use of apps did not. The authors' explanation is the weakest link: the human steps limit the whole.
- **Source:** Writing Code vs. Shipping Code, https://www.nber.org/papers/w35275, abstract and disclosures. Abstract only; revised September 2026. Earlier figures from MIT Sloan, https://mitsloan.mit.edu/ideas-made-to-matter/ai-boosts-worker-productivity-does-translate-to-final-outputs.
- **Kind:** measured. Observational, not randomized; working paper. Two of the authors are paid consultants for Microsoft, which sells coding tools.
- **Current?** The largest study found that follows output past the individual step; use the September figures. A newer one, of 655 firms, also finds code rising more than finished work: `Coding agents and how software is made now.md`, D1. "Thus far" is the authors' own caution.
- **Find on page:** "240% cumulative effect falls to 80%" and "no increase in total usage" and "additional use of async agents boosted it by 180%"

#### D2. Social scientists given Claude Code at random started 14% more projects but did not clearly finish more papers in six months
- **Track:** status: current | by: Anthropic and MIT (Thomas Lyttelton, Maxim Massenkoff, Nathan Wilmers) | from: anthropic | published: 2026-12-07 | checked: 2026-12-28 | shelf: 365d | about: productivity, science, coding-agents, claude-code
- **What it says:** Of 960 researchers not yet using coding agents, 400 were offered two free months of a Claude Max plan. Six months later they had started 14% more data projects. Papers posted or submitted were up 3.5%, with a range from 6.4% fewer to 14.5% more, so no clear change. Paper quality, graded by Claude, was the same. The result is the effect of being offered the tool: at six months 46% of the offered group used agents regularly, and so did 27% of the control group. That makes any real effect of using agents harder to see.
- **Source:** Can coding agents accelerate social science?, https://www.anthropic.com/research/social-science-rct, read in full; working paper, https://www.anthropic.com/research/working-papers/2026-03/coding-agents-in-the-social-sciences.pdf, results and methods sections.
- **Kind:** measured. Randomized and registered in advance; not peer reviewed. Anthropic gave the accounts and pays two of the authors, who still reported a null result. Output is self-reported.
- **Current?** Three weeks old. Six months may be too short for new projects to become papers, as the authors say.
- **Find on page:** "started 14% more empirical research projects" and "not distinguishable from zero (+3.5%"

#### D3. Those social scientists used the tool mainly for coding and checks, not for finding data or writing, which may be why papers did not rise
- **Track:** status: current | by: Anthropic and MIT (Thomas Lyttelton, Maxim Massenkoff, Nathan Wilmers) | from: anthropic | published: 2026-12-07 | checked: 2026-12-28 | shelf: 365d | about: productivity, science, coding-agents, delegation
- **What it says:** The offered group used AI more for cleaning data (34% against 25%), analysis, checks and revising, but not for finding data or for writing, which researchers named among their main obstacles. The authors offer this as one possible reason that finished papers did not rise. In a split not planned in advance, the 38% who had spent more time coding than writing did finish more papers when offered the tool (up 23.6%, range 4.7% to 45.8%); the rest did not. The authors conclude that the full gains probably need a changed way of working, not one faster step.
- **Source:** Can coding agents accelerate social science?, https://www.anthropic.com/research/social-science-rct, "More and better research?" and "Discussion"; working paper, https://www.anthropic.com/research/working-papers/2026-03/coding-agents-in-the-social-sciences.pdf, "Effects for researchers who increased time coding".
- **Kind:** measured, with the authors' interpretation. The split is exploratory, so treat it as a lead.
- **Current?** New in December 2026. It fits the pattern in D1.
- **Find on page:** "rather than automating individual coding tasks" and "raised papers out by 23.6%"

#### D4. People who chose to use agents finished 27% more papers; people handed them at random did not
- **Track:** status: current | by: Anthropic and MIT (Thomas Lyttelton, Maxim Massenkoff, Nathan Wilmers) | from: anthropic | published: 2026-12-07 | checked: 2026-12-28 | shelf: 365d | about: productivity, science, adoption, coding-agents
- **What it says:** In the same study, 248 researchers already using agents had 27% more finished papers than the control group, and better graded ones, even after allowing for their earlier output. The randomly chosen group showed neither. Early users were a different kind of person, and also used AI across many more kinds of task. So a gap between users and non-users, the basis of many productivity claims, is not the effect of handing someone the tool.
- **Source:** Coding agents in the social sciences (working paper), https://www.anthropic.com/research/working-papers/2026-03/coding-agents-in-the-social-sciences.pdf, "Productivity"; https://www.anthropic.com/research/social-science-rct.
- **Kind:** measured. The early-user comparison is not randomized; the last sentence is our reading of the two together.
- **Current?** New in December 2026. Keep it in mind for D1, D6, D10 and F3, which compare users with non-users.
- **Find on page:** "increases in finished papers of 27%" and "early adopters selected positively"

#### D5. In open-source projects, AI coding tools gave a burst of speed that faded, while warnings and complexity stayed up
- **Track:** status: partly | by: Carnegie Mellon (Hao He, Shyam Agarwal, Bogdan Vasilescu and others) | from: expert | published: 2025-11-06 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents | see: F3
- **What it says:** Projects that adopted the Cursor editor were compared with similar ones that did not. Speed rose a lot, but only for a while; code complexity and automatic warnings rose and stayed high, and helped cause the later slowdown. A second study found agents gave large early gains only where no AI tool had been visible before. Warnings rose about 18% and complexity about 39% either way.
- **Source:** Speed at the Cost of Quality, https://arxiv.org/abs/2511.04427; AI IDEs or Autonomous Agents?, https://arxiv.org/abs/2601.13597. Abstracts only.
- **Kind:** measured. Preprints; observational; open-source projects only.
- **Current?** Tools of 2024 and 2025. D1 finds much larger gains in activity from agents with other data. Anthropic found no quality drop in its own agents' code (F3), and Microsoft saw no clear fade in four months with 2026 agents (D10).
- **Find on page:** "large, but transient increase in project-level development velocity" and "rising by roughly 18% and 39%"

#### D6. Company records show more tasks finished with heavy AI use, and far more bugs, incidents and review time
- **Track:** status: partly | by: Faros AI | from: outside | published: 2026-04-12 | checked: 2026-12-28 | shelf: 120d | about: productivity, coding-agents, business | see: Coding agents and how software is made now D2
- **What it says:** Comparing each company's lowest and highest periods of AI use (22,000 developers), tasks finished per developer rose 34% and merged code changes 16%. Bugs per developer rose 54%, incidents per merged change more than tripled, the typical time a change spent in review rose more than fivefold, and 31% more changes went in with no review. Its 2025 report on 10,000 developers found team gains but no link between AI use and results at company level.
- **Source:** The AI Engineering Report 2026: Ten Takeaways, https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways, read in full; The AI Productivity Paradox, https://www.faros.ai/blog/ai-software-engineering, summary.
- **Kind:** measured. A company that sells engineering measurement. Before-and-after correlations, so other changes over the same time could be the cause.
- **Current?** Data to early 2026, about teams moving from low to high use. Faros's September report, on teams already using AI heavily, has incidents per change up only 14.5%, though incidents per month still rose 125.4%: `Coding agents and how software is made now.md`, D2.
- **Find on page:** "incidents-to-PR ratio is up 242.7%" and "no significant correlation between AI adoption"

#### D7. Google's DORA survey ties AI use to faster software delivery and also to less stable delivery
- **Track:** status: current | by: Google Cloud (DORA; Jessica Baolin, Nathen Harvey) | from: outside | published: 2026-03-10 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, business
- **What it says:** In DORA's 2025 survey, 90% of technology workers used AI at work and over 80% believed it made them more productive. More AI use went with more software delivered and with less stable delivery. The report gives these as comparisons between similar people on a statistical scale, so they show a direction and not a percentage speed-up. Written comments from Google's own engineers (1,110 answers) suggest one reason: time saved writing is often spent again on checking. Its main conclusion is that AI amplifies what an organization already is, good or bad.
- **Source:** Balancing AI tensions, https://dora.dev/insights/balancing-ai-tensions; DORA Research: 2025, https://dora.dev/research/2025/dora-report, overview; the full report, https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf, read in part.
- **Kind:** measured. A survey of nearly 5,000 people, so self-reports and correlations; Google sells AI coding tools.
- **Current?** Answers are from June and July 2025. Faros disputes the idea that strong foundations protect a team (D6). DORA's publications page listed no 2026 survey on 28 December 2026, only a guide to working out returns (D12).
- **Find on page:** "software delivery throughput and software delivery instability" and "magnifying an organization" and "between June 13 and July 21, 2025"

#### D8. The best models met 65% of the standard on Epoch AI's own work tasks, so every result still needed a person
- **Track:** status: partly | by: Epoch AI (Kelly Hong, Greg Burnham, Lynette Bye) | from: expert | published: 2026-10-26 | checked: 2026-12-28 | shelf: 120d | about: productivity, benchmarks, fable-5.1, gpt-6-astra | see: B3
- **What it says:** Epoch graded models on tasks its staff do, by the standard applied to staff. Claude Fable 5.1 and GPT-6 Astra led with 65% on average, better on coding and data analysis than on judgment. Each result would have been rejected or sent back, which may explain why gains lag behind benchmark scores: someone must check and fix. Epoch expects tasks to be handed over one at a time as models pass the bar. Making a basic chart already had been.
- **Source:** We tried to automate Epoch, https://epochai.substack.com/p/can-ai-automate-epoch. Summary post read in full; the longer report was not.
- **Kind:** measured. One small organization's own tasks. It scores quality, not time.
- **Current?** Newer models have come out since (such as Opus 5.6 and GPT-6.3 Astra) and were not in it.
- **Find on page:** "Every one of those tasks would be rejected or revised"

#### D9. Narayanan and Kapoor argue that writing code was never the bottleneck, so better models will not remove it
- **Track:** status: disputed | by: Princeton (Arvind Narayanan, Sayash Kapoor) | from: expert | published: 2026-06-11 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, jobs, forecasts | see: F4
- **What it says:** They describe work as a sandwich: decide, execute, deliver. AI shrinks the middle. Deciding what to build, and checking and answering for the result, stay with people, and both need deep understanding of the system. An older review found developers spend 9% to 61% of their time coding, depending on the study. They hold that better models alone will not thin the outer layers, and point to the release figures in D1.
- **Source:** Why AI hasn't replaced software engineers, and won't, https://www.normaltech.ai/p/why-ai-hasnt-replaced-software-engineers. Main argument read. It quotes an earlier version of D1, with fewer developers.
- **Kind:** opinion. Researchers known for doubting AI hype; an argument from published studies.
- **Current?** A forecast, so open. METR found no convincing bottleneck to faster progress inside Anthropic (F4), a different setting.
- **Find on page:** "Can the sandwich be further compressed?"

#### D10. At Microsoft, early users of command-line coding agents merged about 24% more code changes than forecast, with no clear fade in four months
- **Track:** status: current | by: Microsoft (Emerson Murphy-Hill, Jenna Butler, Alexandra Savelieva) | from: expert | published: 2026-07-01 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, claude-code, microsoft, adoption
- **What it says:** The study follows engineers who used Claude Code or GitHub's Copilot CLI in the week of 5 January 2026 and were already merging code regularly. To late April they merged 24.0% more changes a day than a forecast built from engineers who used neither (95% range 14.5% to 33.7%). The lift was 29% in February and 20% in March and April, a drop that could be chance. Engineers there already had Copilot in their code editors, so this is a gain on top of that. Comparing each person's weeks with and without a tool gave 24.9% for Copilot CLI and 11.4% for Claude Code. For that difference the authors suggest different kinds of task, or a better fit with Microsoft's ways of working.
- **Source:** Adoption and Impact of Command-Line AI Coding Agents, https://arxiv.org/html/2607.01418, background, outcomes study, threats to validity and discussion.
- **Kind:** measured. Not randomized: people chose to use the tools (D4). A preprint by staff of a company that owns one of the two. The authors say merged changes are not value, and that costs in quality may be missed.
- **Current?** Models of early 2026. A study of 655 firms, also not randomized, found 26% more merged changes a year after agents arrived, longer reviews and no clear rise in finished work: `Coding agents and how software is made now.md`, D1.
- **Find on page:** "+24.0% lift in PRs/engineer/day"

#### D11. About four in ten US desk workers say they were recently handed "workslop", AI work that looks finished but is not; the cost figures are their own guesses
- **Track:** status: current | by: BetterUp Labs and Stanford Social Media Lab (Alex Liebscher, Kate Niederhoffer, Jeffrey Hancock and others) | from: outside | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: productivity, business, writing
- **What it says:** In a September 2025 survey, 40% said they had received such work in the past month, and put the time to deal with each case at 1 hour 51 minutes on average. BetterUp turned this into $186 a month per employee and over $9 million a year for a firm of 10,000. A later paper by the same team (962 people) found 38% had received some, at a cost to them of about 3.4 hours a month, and 53% admitted sending some. Sending it went with high trust in AI, being encouraged to use it, little say over how, and feeling unsafe to speak up at work.
- **Source:** The hidden cost of AI "workslop", https://www.betterup.com/blog/hidden-costs-workslop, read in full; Workslop: Examining the prevalence, antecedents and consequences, https://sciety.org/articles/activity/10.31234/osf.io/5f78h_v1, abstract only, dated February 2026. The Harvard Business Review article was offline.
- **Kind:** reported. Surveys by a company that sells coaching and its Stanford partners. No time was measured, and there is no comparison with poor work made without AI. BetterUp gives the first survey's size as 1,004 on one page and 1,150 on another.
- **Current?** No independent repeat was found.
- **Find on page:** "1 hour and 51 minutes dealing with each instance" and "around 3.4 hours per month on average"

#### D12. Google's DORA team tells companies to expect a dip in productivity before AI coding tools pay off
- **Track:** status: current | by: Google Cloud (DORA), as reported by InfoQ (Matt Saunders) | from: outside | published: 2026-05-11 | checked: 2026-12-28 | shelf: 365d | about: productivity, business, google, coding-agents
- **What it says:** DORA's 2026 report is a way to work out the return on AI coding tools, not a new survey. It expects a temporary dip while people learn, check AI-written code and adapt testing and approval. Its worked example, a 500-person engineering organization, gives a 39% return in the first year and payback in about eight months. Those inputs are illustrative, and the report itself calls such results high-uncertainty estimates.
- **Source:** New DORA Report Claims Strong Engineering Foundations Drive AI Return on Investment, https://www.infoq.com/news/2026/05/dora-roi-ai-assisted-dev-report/. Second-hand: the report sits behind a form and was not read.
- **Kind:** opinion. A model with assumed numbers, from a company that sells AI coding tools.
- **Current?** The latest DORA report listed on its publications page on 28 December 2026.
- **Find on page:** "39% ROI and a payback period"

#### D13. In early 2026 only 20% of surveyed social scientists used coding agents every week, and they were not a typical group
- **Track:** status: current | by: Anthropic and MIT (Thomas Lyttelton, Maxim Massenkoff, Nathan Wilmers) | from: anthropic | published: 2026-05-27 | checked: 2026-12-28 | shelf: 365d | about: adoption, coding-agents, science, inequality, claude-code
- **What it says:** 1,260 researchers who work with numbers answered in February and March 2026. While 81% had tried AI for research, only 20% used a command-line agent such as Claude Code more than once a week: 39% of economists but 4% of education researchers. The rate for people with typically male names was over twice that for typically female names, and a gap remained within the same field and career stage. Early-career researchers and those at top universities used agents more. Users reported about 75% more working papers posted than others in the same field and career stage, but there was no evidence that they submitted more to journals.
- **Source:** Coding agents in the social sciences, https://www.anthropic.com/research/coding-agents-social-sciences. Read in full except the appendix.
- **Kind:** measured, by self-report. Not a representative sample: people were recruited with an offer of Claude access, and the authors expect they use AI more than those who did not reply. Anthropic was studying tools that include its own.
- **Current?** A snapshot of early 2026 that leaves out agents used only through desktop apps. The output gap is not an effect of the tool. The trial that grew out of this survey (D2, D4) is the better evidence on that.
- **Find on page:** "only 20% have adopted coding agents" and "no evidence that coding agent users are submitting more new papers"

### E. Why people misjudge the gain

#### E1. Developers slowed by 19% still believed AI had made them 20% faster
- **Track:** status: current | by: METR (Joel Becker, Nate Rush and others) | from: expert | published: 2025-07-10 | checked: 2026-12-28 | shelf: 365d | about: productivity
- **What it says:** Before METR's 2025 trial, developers expected AI to cut their time by 24%. After doing the work they thought it had cut it by 20%. It had raised it by 19%, a gap of about 40 points. Doing the work did not correct the belief.
- **Source:** Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/. Read in full.
- **Kind:** measured. 16 developers.
- **Current?** The slowdown is out of date (C6), but the warning about self-estimates is not: METR still used it in May 2026 (E2) and Anthropic in June (F2).
- **Find on page:** "they still believed AI had sped them up by 20%"

#### E2. Technical workers say AI makes them 3 times faster but their work only 1.4 to 2 times more valuable
- **Track:** status: current | by: METR (Joel Becker) | from: expert | published: 2026-05-11 | checked: 2026-12-28 | shelf: 120d | about: productivity, public-opinion
- **What it says:** METR surveyed 349 engineers, researchers, students and managers from February to April 2026. The middle answer for speed was 3 times, and for value 1.4 to 2 times depending on the wording. METR's own staff, who know the evidence on overestimates, gave the lowest answers. Seven people claimed a tenfold gain or more in value on at least two questions; in the two cases where public work could be checked, METR was confident they overstated it.
- **Source:** Measuring the Self-Reported Impact of Early-2026 AI on Technical Worker Productivity, https://metr.org/blog/2026-05-11-ai-usage-survey/, summary, methods and main results.
- **Kind:** measured. A survey of beliefs. Not a representative sample; about 2% of those emailed replied.
- **Current?** Beliefs as of spring 2026, before later models. METR notes that surveys tend to give higher gains than experiments.
- **Find on page:** "median 1.4–2x change in the value"

#### E3. Time saved, worked out from coding-agent logs, is only a rough ceiling: METR got 1.5 to 13 times and believes less
- **Track:** status: current | by: METR (Amy Deng) | from: expert | published: 2026-02-17 | checked: 2026-12-28 | shelf: 365d | about: productivity, claude-code, judges
- **What it says:** A model estimated how long the work in 5,305 Claude Code sessions from 7 METR staff would have taken without AI. Compared with the time spent, the ratio ran from 1.5 to 13 across people. Deng believes the real gain is much lower. People do cheap extra work (about 47% of the estimated time for one person checked), pick tasks that suit AI, and the judging model usually guessed longer than people did. The highest figure came from the person running the most agents at once.
- **Source:** Analyzing coding agent transcripts to upper bound productivity gains from AI agents, https://metr.org/notes/2026-02-17-exploratory-transcript-analysis-for-estimating-time-savings-from-coding-agents/. Main text read.
- **Kind:** measured. A lightly reviewed note on seven colleagues; the judge was checked against 34 human estimates.
- **Current?** The warning applies to any log-based figure, including Anthropic's (G3).
- **Find on page:** "time savings factor is a soft upper bound"

#### E4. Claude's guesses of how long software tasks take are a little worse than developers' own, and squeezed toward the middle
- **Track:** status: partly | by: Anthropic (Alex Tamkin, Peter McCrory) | from: anthropic | published: 2025-11-25 | checked: 2026-12-28 | shelf: 365d | about: productivity, judges, sonnet-4.5 | see: E3
- **What it says:** On 1,000 real software tickets with recorded times, Sonnet 4.5's estimates matched the actual order of times with a correlation of 0.44, against 0.50 for the developers, who knew the project. It guessed too long for short tasks and too short for long ones. This tests guesses of how long work takes a person. The guesses of time saved with AI, on which Anthropic's economic figures rest, were not checked against real timings.
- **Source:** Estimating AI productivity gains from Claude conversations, https://www.anthropic.com/research/estimating-productivity-gains, "Validation" and "Limitations". Read in full.
- **Kind:** measured. Anthropic testing its own model in one field.
- **Current?** Newer models may guess better. METR's later judge did better (0.83 on a related measure), but on only 34 examples (E3).
- **Find on page:** "Claude Sonnet 4.5 achieved"

#### E5. Company executives also see bigger gains from AI than their own figures show
- **Track:** status: current | by: NBER, with the Atlanta and Richmond Feds (Salomé Baslandze, John Graham and others) | from: expert | published: 2026-03 | checked: 2026-12-28 | shelf: 365d | about: productivity, business, economy
- **What it says:** Nearly 750 executives were surveyed. Gains in output per worker were positive and largest in finance and skilled services, but the gains they perceived were larger than those worked out from their own answers on revenue and staff. The authors think the money has probably not arrived yet. That is their interpretation, not a test.
- **Source:** Artificial Intelligence, Productivity, and the Workforce, https://www.nber.org/papers/w34984, abstract. Abstract only; later published in Journal of Finance: Insights and Perspectives. The method is as described in B7's and G5's sources.
- **Kind:** measured. Survey answers on both sides of the comparison.
- **Current?** Early-2026 data. The same gap as among developers (E1), at the level of the firm.
- **Find on page:** "perceived productivity gains are larger than measured"

#### E6. The typical US worker using AI says a suited task takes half the time; 29% say it takes as long or longer
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-16 | checked: 2026-12-28 | shelf: 365d | about: productivity, public-opinion, adoption
- **What it says:** In August 2026 people were asked to think of a task AI suits, counting the time to check and fix. Among US adults who use AI at work, 26% said it takes a quarter of the time or less; among Anthropic staff 59% did, and only 5% of staff said as long or longer. The page does not separate how far this reflects different tools, different work or different expectations.
- **Source:** The AI expectations gap, https://www.anthropic.com/research/ai-expectations-gap, "Time savings" and footnotes. Those parts read.
- **Kind:** reported. A survey by Anthropic of 10,980 US adults (an online panel, weighted) and 1,334 of its own staff. Beliefs, not timings, about a task picked to suit AI.
- **Current?** Four months old.
- **Find on page:** "29% say the task takes just as long"

#### E7. The "46.7% of time saved" figure for Claude Code comes from leaders at four customers, in a study Anthropic paid for
- **Track:** status: current | by: IDC, sponsored by Anthropic | from: outside | published: 2026-12-03 | checked: 2026-12-28 | shelf: 365d | about: productivity, claude-code, business
- **What it says:** The research firm IDC talked to engineering leaders at four US organizations using Claude Code. They reported 46.7% average time saved, turned into 18.7 hours per developer per 40-hour week and $49.6 million a year per organization. The page describes no comparison group. Treat it as marketing: hours people say were freed are not extra output.
- **Source:** Understanding the business value of Claude Code, https://claude.com/resources/articles/understanding-the-business-value-of-claude-code. Article read in full; the IDC report is behind a form.
- **Kind:** reported. The seller paid for the study and it covers the seller's customers.
- **Current?** Published this month; interviews from the first half of 2026.
- **Find on page:** "average time saving of 46.7%"


### F. Inside the AI labs

#### F1. Anthropic staff in 2025 said AI mostly let them do more, not finish sooner, and a quarter of it was extra work
- **Track:** status: partly | by: Anthropic (Saffron Huang and others) | from: anthropic | published: 2025-12-02 | checked: 2026-12-28 | shelf: 365d | about: productivity, claude-code, delegation, sonnet-4, opus-4 | see: F2
- **What it says:** In August 2025, 132 engineers and researchers reported a 50% average productivity gain, up from 20% a year earlier. By type of task they reported slightly less time and much more output. Some spent far longer on tasks done with Claude. They said 27% of the work done with Claude would not have been done otherwise. More than half could fully hand over only 0% to 20% of their work.
- **Source:** How AI is transforming work at Anthropic, https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic. Read in full.
- **Kind:** reported. A company surveying its own staff about its own product, not anonymously; the authors urge caution.
- **Current?** The 50% is far below later claims (F2, F5). The split between time and extra output was not measured again in the pages read.
- **Find on page:** "27% of their Claude-assisted work" and "achieve +50% productivity gains"

#### F2. Anthropic says its engineers merged 8 times as much code a day in spring 2026 as in 2024, and that this overstates the gain
- **Track:** status: current | by: Anthropic (The Anthropic Institute) | from: anthropic | published: 2026-06-04 | checked: 2026-12-28 | shelf: 120d | about: productivity, coding-agents, claude-code, recursive-improvement
- **What it says:** Code merged per engineer per day was flat from 2021 to 2024, then rose to 8 times the 2024 level in the second quarter of 2026. Anthropic says this is "almost certainly an overstatement" of the real gain, since lines measure amount and not quality. In a March 2026 poll of 130 research staff, the middle answer was about 4 times as much output with Mythos Preview as with no AI. Anthropic expected the truth to be somewhat lower.
- **Source:** When AI builds itself, https://www.anthropic.com/institute/recursive-self-improvement, section on code written by Claude, and footnotes.
- **Kind:** measured (code) and reported (poll). A company describing gains from its own models.
- **Current?** The latest code multiple found. The October report gives commits instead: 5 times the level of six months before (F3).
- **Find on page:** "almost certainly an overstatement of the true"

#### F3. At Anthropic, engineers' code output rose sharply after they took up agents, with no sign of worse code on the measures used
- **Track:** status: current | by: Anthropic (Nathan Wilmers, Maxim Massenkoff, Peter McCrory and others) | from: anthropic | published: 2026-10-16 | checked: 2026-12-28 | shelf: 365d | about: productivity, coding-agents, claude-code, agents
- **What it says:** 192 engineers who took up coding agents were compared month by month with 74 who had not. Code added tripled in the month after. Agent-written and hand-written code by the same person was removed or undone equally often. Sales staff closed deals with more clients. But people chose when to start, and those moving to fully autonomous agents were already speeding up, so part of the rise may have come anyway.
- **Source:** How employment is changing at Anthropic, https://www.anthropic.com/research/employment-at-anthropic, productivity section; "tripled" from The AI expectations gap, https://www.anthropic.com/research/ai-expectations-gap.
- **Kind:** measured. Observational; a company studying its own staff and product. Amount of code is not value.
- **Current?** Newest internal measurement found. It cuts against D5 and D6 on quality, in one unusually expert company.
- **Find on page:** "tool adoption is not random" and "tripled in the month after adopting"

#### F4. METR judged Anthropic was improving its models about twice as fast as before, mostly because of AI
- **Track:** status: current | by: METR (Tom Cunningham, Nate Rush, Parker Whitfill, Hjalmar Wijk) | from: expert | published: 2026-11-05 | checked: 2026-12-28 | shelf: 120d | about: productivity, recursive-improvement, anthropic-company
- **What it says:** After access to Anthropic's staff and data from August to October 2026, METR estimated progress on well-specified tasks at about 2 times the March 2024 to October 2025 rate; 1.3 or 3 would not surprise it. It guessed about 80% of the current speed-up is due to AI. The main measure it could publish, Anthropic's index of benchmark scores, rose 1.9 times as fast (95% range 1.5 to 2.8). This is the pace of model progress, not how much faster a person works.
- **Source:** Independent Assessment of AI R&D Acceleration at Anthropic in October 2026, https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/, summary, findings and limits.
- **Kind:** opinion. An outside evaluator's judgment on partly measured evidence. Anthropic blacked out most of what METR found most informative, and tests may flatter progress on neat tasks.
- **Current?** Newest outside assessment of one lab. More in "AI improving AI and pacing the frontier".
- **Find on page:** "around twice the rate they did between" and "perhaps ≈80%"

#### F5. Anthropic staff polls averaged about 12 times faster in October 2026; METR calls that very loose evidence
- **Track:** status: current | by: METR, reporting Anthropic's internal polls | from: expert | published: 2026-11-05 | checked: 2026-12-28 | shelf: 120d | about: productivity, recursive-improvement, anthropic-company
- **What it says:** Staff voted in Slack on how much the newest model sped them up; for the most capable internal model the average was about 12 times, rising steadily over time. METR expects the voters were not typical and gave it little thought. Longer interviews with researchers gave a wide range centered on 2, but for the pace of work in their area, not for personal speed.
- **Source:** Independent Assessment of AI R&D Acceleration at Anthropic in October 2026, https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/, "Interviews and surveys" and appendix.
- **Kind:** reported. Informal polls of a company's own staff.
- **Current?** October 2026. Never compare the 12 directly with the 2: they measure different things.
- **Find on page:** "average self-reported uplift was ≈12x"

#### F6. Outsiders converting the evidence into a personal speed-up at Anthropic get anything from 1.55 to about 10 times
- **Track:** status: disputed | by: Redwood Research (Ryan Greenblatt); METR (Thomas Kwa; Ajeya Cotra), each speaking for themselves | from: expert | published: 2026-11-06 | checked: 2026-12-28 | shelf: 120d | about: productivity, recursive-improvement, coding-agents, forecasts | see: F5
- **What it says:** In April 2026 Greenblatt guessed about 1.55 times and called the 4 times poll (F2) very unlikely if read literally. In July Kwa showed that 8 times more code, if coding is half the job, means about 2.3 to 2.9 times more output: less if AI code is wordier or less useful, more if AI also helps with the other half. In November Cotra argued that a doubled pace of progress (F4) needs researchers sped up perhaps 10 times, because labor is only one input and easy ideas run out.
- **Source:** https://blog.redwoodresearch.org/p/if-mythos-actually-made-anthropic; https://metr.org/notes/2026-07-08-anthropic-researcher-uplift; https://www.planned-obsolescence.org/p/ai-is-dramatically-accelerating-ai. Main arguments read.
- **Kind:** opinion. Rough calculations from different evidence and dates. All three say they are uncertain, and Kwa notes that colleagues disagree.
- **Current?** Models improved between April and November, so the figures are not strictly rivals. No direct measurement exists.
- **Find on page:** "serial labor acceleration is ~1.55x" and "others at METR disagree" and "necessary labor uplift is ~10x"

#### F7. At OpenAI, agents finished an estimated 46% of two-to-four-hour research tasks alone by October 2026, up from 23% in March
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-11-18 | checked: 2026-12-28 | shelf: 120d | about: productivity, openai, coding-agents, recursive-improvement, gpt-6-astra
- **What it says:** Success varied widely by type of work: 79% for watching over training runs and 25% for writing the code that runs models. In a survey of 101 research staff, the middle answer was that a month's work would take three months with only a chatbot and code completion instead of agents. Asked what they would trade to keep the best agents for three months, the middle answer was 40% of their team's headcount. OpenAI says humans remain central, and that weak areas could hold back the total gain.
- **Source:** Research acceleration: The jagged frontier, https://openai.com/index/research-acceleration-jagged-frontier/. Read in full, with the update of 23 December 2026. The page shows 18 November 2026; its code carries an earlier date.
- **Kind:** measured by automated estimate (success) and reported (survey). A company studying its own staff and product, with an informal sample.
- **Current?** The December update refreshed other charts, not these. Researchers may also have changed which tasks they hand over.
- **Find on page:** "estimated success rose from 23% to 46%"

#### F8. In January 2026 Anthropic reported 67% more pull requests merged per engineer per day as Claude Code spread inside the company
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2026-01-29 | checked: 2026-12-28 | shelf: never | about: productivity, coding-agents, claude-code, anthropic-company
- **What it says:** A pull request is a finished change offered for merging into shared code. The same post says 70% to 90% of code across Anthropic's teams was being written with Claude Code's help. It calls pull requests an incomplete measure of speed, but a close stand-in for what teams care about.
- **Source:** Measure Claude Code's impact with contribution metrics, https://claude.com/resources/articles/contribution-metrics. Read in full.
- **Kind:** reported. Anthropic on its own use of its own product, in a post launching a feature. It gives no dates, starting level or method, and does not separate the tool from other changes.
- **Current?** A record of the claim made then. Do not line it up with later figures: those count code or commits, not pull requests (F2, F3).
- **Find on page:** "67% increase in PRs merged per engineer per day"

### G. Firms and whole economies

#### G1. Nearly 9,000 executives say AI added 0.2% a year to productivity over three years, and expect 0.6%
- **Track:** status: current | by: NBER, with several central banks (Ivan Yotzov, Nicholas Bloom, Steven Davis and others) | from: expert | published: 2026-02 | checked: 2026-12-28 | shelf: 120d | about: productivity, economy, adoption, business
- **What it says:** Senior executives in seven countries were surveyed in summer 2026. 78% of their firms use AI, but executives themselves used it only 2.1 hours a week on average. They judged that it raised growth in output per worker by 0.2% a year over the last three years and expected 0.6% a year over the next three.
- **Source:** Firm Data on AI, https://www.nber.org/papers/w34836, abstract. Abstract only; first issued February 2026, revised October 2026.
- **Kind:** measured. A survey of executives' own estimates, not of output.
- **Current?** The October 2026 revision, which replaces earlier numbers still quoted elsewhere.
- **Find on page:** "raised annual labor productivity growth by 0.2%"

#### G2. US workers' reported time savings came to 1.4% of all work hours in late 2024, because few hours used AI
- **Track:** status: partly | by: NBER (Alexander Bick, Adam Blandin, David Deming) | from: expert | published: 2024-09 | checked: 2026-12-28 | shelf: 365d | about: productivity, adoption, economy | see: G10
- **What it says:** In nationally representative surveys, 23% of workers had used generative AI for work in the past week, but only 1% to 5% of all work hours were helped by it. The time people said they saved came to 1.4% of all hours. A large gain on some tasks is a small gain overall when few hours are involved. By Anthropic's calculation, the same researchers' August 2026 survey implies AI had raised US output per hour by about 1.5% in total.
- **Source:** The Rapid Adoption of Generative AI, https://www.nber.org/papers/w32966, abstract (revised February 2025); the 2026 figure from Anthropic's report, https://www.anthropic.com/research/economic-index-december-2026-report, footnote 8. The 2026 survey itself was not read.
- **Kind:** measured. Self-reports, so open to the error in E1. The two figures are different measures: hours saved, and output.
- **Current?** The 2024 level is out of date, and G10 has the 2026 one; the arithmetic is not.
- **Find on page:** "time savings equivalent to 1.4 percent of total work hours" and "raised labor productivity by 1.47% overall"

#### G3. Counting failed tasks cut Anthropic's projection from 1.8 to about 1.0 to 1.2 points of extra US growth a year
- **Track:** status: current | by: Anthropic (Economic Index, January 2026) | from: anthropic | published: 2026-01-15 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy, forecasts, sonnet-4.5
- **What it says:** In November 2025 Anthropic had Claude estimate the time saved in 100,000 chats (about 80%), and projected 1.8 points a year of extra productivity growth for ten years if AI were widely adopted. In January it allowed for how often Claude succeeds: 1.2 points on chat use and 1.0 on business use. If the tasks AI does not speed up hold back the rest, it falls to 0.8 and 0.6. For contrast, Daron Acemoglu's 2024 estimate by a similar method was at most 0.66% in total over ten years, on a stricter measure, and he expected less than 0.53%.
- **Source:** Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report, chapter 4; the first estimate, https://www.anthropic.com/research/estimating-productivity-gains; Acemoglu, https://www.nber.org/papers/w32487, abstract.
- **Kind:** measured by a model's guesses fed into an economic model. Anthropic on its own product. An exercise, not a forecast, in its own words.
- **Current?** Its latest projection of this kind. It assumes AI no better than in late 2025, and time spent checking outside the chat is not counted. For what has happened so far, see G5.
- **Find on page:** "falls from 1.8 to 1.2 percentage points" and "speeds up individual tasks by about 80%" and "no more than a 0.66% increase in total factor productivity"

#### G4. Two METR economists say estimates like Anthropic's probably run high, because people bring AI the tasks it does best
- **Track:** status: current | by: METR (Tom Cunningham, Parker Whitfill) | from: expert | published: 2026-05-08 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy
- **What it says:** Anthropic's first estimate multiplied the share of work where Claude is used (about 11%) by an 80% time saving, which comes to roughly 17% more output. The critics say the 80% was measured on the requests people chose to send. "Translate this paragraph" may go 5 times faster without all of a translator's work doing so. If people pick tasks that way, a huge speed-up on observed requests can go with a tiny gain in value.
- **Source:** Task Substitution and Uplift, https://metr.org/blog/2026-05-08-task-substitution-and-uplift/, "Comparing with Existing Productivity Measurements". Read in full.
- **Kind:** opinion. An argument about method. Anthropic's authors had raised a related limit themselves.
- **Current?** No reply or direct test was found. It applies equally to G3's later version.
- **Find on page:** "we think the estimate is likely an overestimate"

#### G5. Anthropic's cautious estimate: AI has added 0.3 to 1 point a year to US productivity growth since 2025
- **Track:** status: current | by: Anthropic (Economic Index, December 2026) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: productivity, economy
- **What it says:** Since 2025, growth in output per hour sped up 6 points a year more in the quarter of industries most exposed to AI than in the rest. Read naively across industries, the pattern would mean AI added 4.4 points a year, which the authors call too large to be AI alone. Workers' reported time savings imply about 0.4. Exposed industries such as technology and finance were already growing faster long before ChatGPT. Weighing these, they settle on 0.3 to 1. They say they chose to look from 2025 partly after seeing the data, and that earlier start dates show a smaller change.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "Labor productivity" and footnotes 8 and 9. Section read.
- **Kind:** measured from public statistics, plus judgment. An AI company's estimate, though well below its own projection (G3).
- **Current?** The newest estimate found, two weeks old. Its industry data stop at June 2026.
- **Find on page:** "cautious estimate of 0.3–1 percentage points"

#### G6. Across countries, AI-exposed industries have grown faster where AI is used more, a Dallas Fed economist finds
- **Track:** status: disputed | by: Federal Reserve Bank of Dallas (Scott Davis) | from: expert | published: 2026-07-07 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy, adoption | see: G7
- **What it says:** In the US, information, finance and professional services grew 3.7% a year in output per hour since early 2024, against 1.7% elsewhere. In the EU as a whole he finds no link between an industry's exposure to AI and its growth. But the more a country uses AI, the stronger the link: weak in Spain and Germany, strong in the US. That is harder to explain by something particular to American industry. He says plainly it is correlation, not cause.
- **Source:** International comparisons show AI effect on productivity, https://www.dallasfed.org/research/economics/2026/0707. Read in full. Also Mind the Gap (Bick and others), https://www.nber.org/papers/w34995, abstract, which finds the link similar in size in Europe and the US.
- **Kind:** measured. Correlations across a few countries, with Claude use standing in for all AI use.
- **Current?** Published July 2026. The two studies differ on Europe; they use different measures of AI (what it could do against how much it is used).
- **Find on page:** "there is no correlation between a sector" and "similar in magnitude in Europe and the US"

#### G7. Fed staff in July 2026 saw no clear national effect yet: exposed industries grew faster, but they always had
- **Track:** status: disputed | by: US Federal Reserve Board staff | from: expert | published: 2026-07-17 | checked: 2026-12-28 | shelf: 120d | about: productivity, economy, adoption | see: G6
- **What it says:** The gap in productivity growth between industries with high, medium and low exposure to AI has been fairly steady over time, so gains in experiments do not yet add up in the totals. Reasons offered: experiments measure tasks and not firms, other steps hold things back, use is shallow, effects lag, and the gains are hard to measure.
- **Source:** The AI Buildout and the Economy, https://www.federalreserve.gov/econres/notes/feds-notes/the-ai-buildout-and-the-economy-publicly-available-data-to-assess-ais-impact-20260717.html, "Productivity and Labor Impacts". Section read.
- **Kind:** measured. Descriptive charts with no test of cause; staff views, not the Board's.
- **Current?** Written before the strong third quarter (G8). G5 splits industries more finely and does see a change since 2025.
- **Find on page:** "micro-level productivity gains not adding up in aggregate"

#### G8. US output per hour jumped in the third quarter of 2026, but a stricter, adjusted measure was flat over the year
- **Track:** status: current | by: Federal Reserve Bank of San Francisco (John Fernald's series) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: productivity, economy
- **What it says:** Output per hour in US business grew at a 5.27% yearly rate in the third quarter, after 1.11% and 1.98% in the first two. Over four quarters, total factor productivity grew 1.53%. After adjusting for how hard people and machines were being worked, it grew 0.05%: down in the first two quarters of 2026, then up at a 2.61% rate in the third. So most of the year's rise in total factor productivity looks like busier use of what was there, not better technology, though that is less true of the third quarter alone. The series says nothing about AI either way, and Anthropic's economists say its weakness over two years comes largely from industries with little link to AI.
- **Source:** Total Factor Productivity, https://www.frbsf.org/research-and-insights/data-and-indicators/total-factor-productivity-tfp/, updated 11 December 2026. Read in full. The last point is from G5's source.
- **Kind:** measured. An estimate from official data; single quarters jump around and are revised.
- **Current?** The position on 11 December 2026. Look again after each quarter.
- **Find on page:** "Utilization-adjusted Total Factor Productivity grew at rate of 0.05%"

#### G9. In early 2026 one leading economist said AI was visible in US productivity, and a former doubter agreed it may be
- **Track:** status: disputed | by: Erik Brynjolfsson (Stanford) and Jason Furman (Harvard), as summarized by Alex Imas | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 120d | about: productivity, economy | see: G8
- **What it says:** In February Brynjolfsson pointed to revised data showing fewer jobs with strong output, put 2025 productivity growth at about 2.7% against a ten-year average of 1.4%, and said the later, rising part of the J-curve (A2) had begun. In March Furman, a former doubter, agreed that AI may be part of it.
- **Source:** Imas's review, https://aleximas.substack.com/p/what-is-the-impact-of-ai-on-productivity, updated March 2026. Second-hand: Brynjolfsson's Financial Times article and Furman's thread were not read.
- **Kind:** opinion. Well-known economists; Brynjolfsson has long predicted this pattern.
- **Current?** The adjusted series since then has not backed it up (G8). Neither view had been seen restated on the third-quarter data.
- **Find on page:** "Jason Furman now agrees with Erik Brynjolfsson"

#### G10. By workers' own reports, AI saved about 2.1% of all US work hours in the third quarter of 2026, up from 1.4% in late 2024
- **Track:** status: current | by: Post Labor Economics (Cordes Owen), relaying the survey by Alexander Bick, Adam Blandin and David Deming | from: outside | published: 2026-11-02 | checked: 2026-12-28 | shelf: 120d | about: productivity, economy, adoption
- **What it says:** The survey asks US workers aged 18 to 64 how many extra hours they would have needed without AI, and counts people who do not use it as zero. The share rose from 1.4% at the end of 2024 to 2.0% a year later and 2.2% in the second quarter of 2026, then was 2.1% in the third. So growth has been slow this year, though one quarter's small fall is not a trend. In the third quarter 40.5% used generative AI for their job.
- **Source:** Nvidia's $1 Becomes $18?, https://postlaboreconomics.com/posts/ai-payoff-check, "What the measured payoff looks like", quoting a series on the St. Louis Fed's data site (FRED, RPSGENAITSALL) updated 20 October 2026. Second-hand: the FRED page could not be read.
- **Kind:** reported. Workers' own estimates, open to the error in E1, from a nationally representative survey but relayed by a small site that says it drafts with AI.
- **Current?** The newest wave found; it carries G2 forward. Check FRED before quoting it.
- **Find on page:** "saved about 2.1% of all US work hours"

#### G11. AI is used in most US occupations, but for most tasks only a minority of the people who do them use it
- **Track:** status: current | by: Federal Reserve Bank of St. Louis (Alexander Bick, with Adam Blandin, David Deming and Tyler Schumacher) | from: expert | published: 2026-04-27 | checked: 2026-12-28 | shelf: 365d | about: adoption, jobs, productivity
- **What it says:** In four waves of a US survey from August 2025 to May 2026, more than 20% of workers used generative AI in four out of five detailed occupations, but more than 70% did in only one in six. By task, use rarely passed 50% and never 70%. Scores that predict which work is "exposed" to AI explain at most about half of the differences in use. Counts of tasks taken from Claude, ChatGPT and Copilot chats agree poorly with one another and with the survey, which the authors put down mainly to chats not showing the person's job.
- **Source:** What Work Does Generative AI Do?, https://fraser.stlouisfed.org/files/docs/publications/frbsl_wp/2026-017.pdf, abstract and introduction, version of 7 December 2026.
- **Kind:** measured. A nationally representative online survey, so self-reports; a working paper.
- **Current?** Revised this month. It measures who uses AI, not time saved. It is one reason that large gains on single tasks add up to little (G2, G7).
- **Find on page:** "Adoption is broad" and "correlations across datasets below 0.4"

## Not covered

- **Trials from the second half of 2026** were searched for on the web on 28 December 2026, after the rest of this file was written without web search. What turned up is in B9 to B13 and D10. Seen only in search results and not read: a trial with about 500 consultants in Nature Human Behaviour (October 2026), an INSEAD trial with 316 staff at a European technology firm, UK government evaluations of Copilot, and a registered trial of an AI adviser for small firms in Indonesia, due to finish in 2027. From outside the US and Europe there is still little: Kenya (B7), Argentina (B11) and China (B12, B13, C9).
- **No trial was found that compares the newest agents (Opus 5.5 or later, GPT-6 or later) with no AI.** The closest is the offer of Claude Code to social scientists from March 2026 (D2). No trial of Cowork, or of Codex outside coding, was found. Arena's large randomized trial of agents on people's own tasks (https://arxiv.org/html/2612.27331, December 2026) compares agents with each other, not with working unaided. Every speed figure here for late-2026 models is a self-report, a count of output or a comparison between models.
- **Read only as abstracts:** many of the papers here, including the 500,000-developer study (D1), as each Source line says.
- **Not read:** Brynjolfsson's article, official US Bureau of Labor Statistics releases, a July 2026 column by Fernald and colleagues arguing that harder use of staff and equipment explains the recent surge, DORA's 2026 report on returns (D12), most of its 2025 report (D7), and the Harvard Business Review article on workslop (D11).
- **Medicine:** trials of AI note-taking for doctors, and a large Swedish trial in which AI cut the number of breast scan readings, are not covered here. See "Medicine and health care".
- **Elsewhere:** the Danish study finding no effect of chatbots on pay or hours, and Acemoglu's estimate in full, are in "Jobs, wages and the economy". How long agents can work alone is in "Measuring agents and how long they can work". Choosing what to hand to Claude is in "Delegating and preparing tasks".
