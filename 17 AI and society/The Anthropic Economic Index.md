# The Anthropic Economic Index

What Anthropic has published about how Claude is used across jobs and places: the seven reports since February 2025, the monthly data that began in December 2026, the country briefs, the user surveys and the interviews with companies. It covers how the numbers are made, what they found and where they mislead. Other people's work on jobs is in `Jobs, wages and the economy.md`, and tests of whether AI speeds up work are in `Does AI make work faster - the evidence.md`.

## In short

As of 2026-12-28.

- **What it is.** Claude reads a sample of real Claude conversations, matches each to a US list of job tasks, and publishes only the totals (A1). It is one of the most detailed public records of what people do with one AI product, and outside economists use it (H1, H5).
- **What it is not.** It shows Claude's users, not AI use in general, and the task done, not the person's job (A2). Sales workers bring Claude far more computing tasks than sales tasks (G3). Google's and OpenAI's own studies look very different (H3).
- **The data started over in December 2026.** New figures come monthly, about 45 days late, and must not be compared with older reports (A5). The share of occupations with Claude seen on a quarter of their tasks went from "49%" to 10.5% because the method changed, not because use fell (B4).
- **One well-known finding does not hold up in the new data.** The 2025 reports described a jump in people handing whole tasks to Claude (C1). Relabeled by one model throughout, January and August 2025 look almost the same, with a smaller rise and fall in between. Automation in chat has stayed between 46% and 52% since April 2024, while the amount Claude decides for itself has grown (C2). This is the library's own reading of the public data; Anthropic does not discuss it in the pages read.
- **How much is handed over depends on the product.** Automation is about 51% in chat, 81% in Claude Code and 93% on the API (C3).
- **Use is widening.** Coding fell from 36% to 24% of chat between June 2025 and October 2026, as office work grew, though 24% is about where coding stood in spring 2024 (B2). Claude Code is used more for documents and analysis (B6). Between countries, income still explains most of the difference in use (D1).
- **Jobs: little shows in the totals, more underneath.** Anthropic finds no rise in unemployment or loss of pay in exposed US jobs, but its method cannot see new graduates (F2). At 58 customer companies, two thirds told of reduced hiring and very few of layoffs, while nine had cut outside contractors (F5).
- **Growth: a possible effect, not a proven one.** Anthropic's estimate is that AI has added 0.3 to 1 point a year to US productivity growth since 2025 (E3). Its own appendix shows the signal weakening under other fair tests (E4).
- **Trust broad groups over single tasks.** Claude does the labeling, the only hand checks of the job labels we found are from February 2025, and exact tasks were much shakier than job groups (A4). Success and time saved are also Claude's own estimates (A3, E1).
- **What to do.** Quote the monthly series for trends, and name the product, month and method. Use older reports only as history. Read a one-month move as noise until it lasts, and check the list of breaks first (A6). To look up a job or place, use the connector and ask which release it is reading (A7). For your own use, the most useful hint is that sessions go better for people who know the subject and for people who have used Claude longer (C5, D6), though Claude judged the success and neither study proves cause.

## Editions at a glance

| Edition | Data from | What it added |
|---|---|---|
| 1. Launch, 10 Feb 2025 | Dec 2024 to Jan 2025 | The method; automation against augmentation (A1, B1) |
| 2. Claude 3.7 Sonnet, 27 Mar 2025 | 11 days after that launch | Extended thinking; a list of request topics built from the chats ([report](https://www.anthropic.com/research/anthropic-economic-index-insights-from-claude-sonnet-3-7)) |
| Software development study, 28 Apr 2025 | 6 to 13 Apr 2025 | First look at Claude Code: 79% automation, against 49% for coding chats ([report](https://www.anthropic.com/research/impact-software-development)) |
| 3. Uneven adoption, 15 Sep 2025 | Aug 2025 | Countries, US states and business use through the API (C1, C3, D4) |
| 4. Economic primitives, 15 Jan 2026 | Nov 2025 | Difficulty, skill, purpose, autonomy, success (A3, E1, E2) |
| Labor market impacts, 5 Mar 2026 | Aug and Nov 2025 | Observed exposure, set against US job data (F1, F2) |
| 5. Learning curves, 24 Mar 2026 | 5 to 12 Feb 2026 | Model choice and experience (B8, D6) |
| 6. Cadences, 26 Jun 2026 | Apr to Jun 2026 | Hourly sampling, output types, the first survey (B5, C4, G6) |
| 7. Undercurrents and the first monthly data, 15 Dec 2026 | Apr 2024 to Oct 2026 | US productivity, jobs and enrollment; the rebuilt series (A5, E3, E4, F2 to F4, G2 to G5) |

Country briefs: India (Feb 2026), Australia (Mar 2026), Canada (Jul 2026), all in D5. Company interviews: *Working with AI* (Nov 2026), F5 and F6.

## Where sources disagree

- **Did people start handing over more in 2025?** Anthropic's September 2025 report said yes, sharply, and its January 2026 report called that overstated (C1). The rebuilt series shows a rise of about 6 points in whole-task handover by May 2025 that was gone by August, the month where the old reports put the peak (C2). Likely causes are one-week samples and a labeling model that changed between reports. A note from Anthropic comparing old and new labels on the same chats would settle it.
- **How automated is AI at work?** Anthropic says about half of Claude chats. Google says under 10% of Gemini chats in non-routine thinking work (H3). Professionals in interviews describe their AI use as more collaborative than Claude's logs look (C6). The definitions and users differ. Settling it would take one shared definition run on several companies' data, which is what Yale's Budget Lab asks for (H1).
- **Does usage data predict harm to workers?** The Stanford team finds a link for the young, where use is automation, but does not claim cause (H5). Yale's tracker sees no link in the whole market. They look at different groups. Rerunning Stanford's test on the new monthly series would show how much rests on the old labels.
- **How much is AI adding to growth?** Anthropic says 0.3 to 1 point a year so far (E3) and projected 1.0 to 1.2 with full adoption (E2). These answer different questions: one is what has happened, the other what could. Much lower outside estimates are in `Does AI make work faster - the evidence.md`, section G. Several more years of industry data would tell.
- **Sort chats by job or by activity?** Anthropic and Google sort by job task, Microsoft by general activity (H4). The test would be which one better predicts what happens to jobs, and no such test was found.

## Findings

### A. What the Index is and how it is made

#### A1. The Index sorts real Claude conversations into a US government list of job tasks, with Claude doing the reading
- **Track:** status: current | by: Anthropic (Kunal Handa, Alex Tamkin and others) | from: anthropic | published: 2025-02-11 | checked: 2026-12-28 | shelf: 365d | about: jobs, economy, privacy
- **What it says:** A model reads a sample of conversations and assigns each to a task in O*NET, the US Labor Department's list of roughly 20,000 job tasks. Tasks are then grouped into occupations. People see only totals. In the first paper a task counted only if it appeared in at least 15 conversations from 5 accounts. Each conversation is also labeled by how the person worked. **Automation** means handing the task over (directive) or just passing back errors and results (feedback loop). **Augmentation** means working on it together (task iteration), learning, or checking one's own work (validation).
- **Source:** Which Economic Tasks are Performed with AI?, https://arxiv.org/html/2503.04761v1, sections 3 and 4.1 and appendix B. Read in part.
- **Kind:** documented. Anthropic describing its own method on its own product; a preprint.
- **Current?** The basic design still holds. The sampling, the task list and the classifier were rebuilt in 2026 (A5).
- **Find on page:** "lens of tasks and occupations"

#### A2. A chat filed under an occupation says what was done, not who did it, and nobody sees what happened to the answer
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-02-10 | checked: 2026-12-28 | shelf: 365d | about: jobs, adoption, accuracy
- **What it says:** A nutrition question may come from a dietitian or from someone planning dinner. The Index cannot see whether an answer was used as it came or rewritten, so some "automation" may really be collaboration. The task list is American and mostly fixed, so new kinds of work do not show up. And it covers Claude only, a product known for coding, so its mix is not the mix of AI use in general. The dataset's own notes still say that occupations "describe what the person was doing, not who was doing it".
- **Source:** Introducing the Anthropic Economic Index, https://www.anthropic.com/research/the-anthropic-economic-index, "Caveats"; the first paper, https://arxiv.org/html/2503.04761v1, section 3.1, for the nutrition example; dataset documentation, https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/main/v1.0/README.md, "About the Data".
- **Kind:** documented. Anthropic on the limits of its own data.
- **Current?** Restated in the December 2026 documentation. Later editions added a work, coursework or personal label and data from the API (the route by which other software calls Claude).
- **Find on page:** "representative sample of AI use in general"; "describe what the person was doing"

#### A3. Since 2026 the Index also scores difficulty, skill, purpose, autonomy and success, all judged by Claude
- **Track:** status: current | by: Anthropic (Ruth Appel, Maxim Massenkoff, Peter McCrory and others) | from: anthropic | published: 2026-01-15 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, economy
- **What it says:** The January 2026 report added five "economic primitives": how complex a task is (including time with and without AI), the schooling needed to follow the prompt and the reply, whether the use is work, coursework or personal, how much Claude decides for itself, and whether the task succeeded. The June report added what kind of output came out. Autonomy is not the same as automation: "translate this" hands the task over but leaves Claude little to decide. The authors checked the scores on small samples and call them directionally accurate, not exact.
- **Source:** Anthropic Economic Index report: Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report, chapter 2. Read in part.
- **Kind:** documented. The maker's model grading the maker's model.
- **Current?** Success is not among the metrics listed for the monthly dataset; the other four are.
- **Find on page:** "directionally accurate"

#### A4. Hand checks were small and are now old; broad job groups are far more reliable than single tasks
- **Track:** status: partly | by: Anthropic (Kunal Handa, Alex Tamkin and others) | from: anthropic | published: 2025-02-11 | checked: 2026-12-28 | shelf: 365d | about: accuracy, judges, evals
- **What it says:** People checked 150 labels in the first paper. The broadest category was acceptable 95.3% of the time and the exact task 86%. The automation or augmentation type was right 90.7% of the time on another 150. The chats checked were ones users had sent in as feedback, which the authors say differ from normal use. The paper also labeled the data two ways and compared results. Job groups matched closely (correlation never below 0.95), but single tasks matched poorly (as low as 0.47). A 2026 appendix gives a live example of the problem: a question about a programming library was filed under sales, because Claude was asked to recommend a product.
- **Source:** Which Economic Tasks are Performed with AI?, https://arxiv.org/html/2503.04761v1, appendices C and G; appendix to the June 2026 report, https://cdn.sanity.io/files/4zrzovbb/website/8eb31e1d187ff18146d248bbef8b2754971f0f5a.pdf. Read in part.
- **Kind:** measured. Anthropic checking itself, on a small and unrepresentative sample.
- **Current?** The classifier has changed several times. No human check of the current one was found, so do not carry these rates over.
- **Find on page:** "95.3% of conversations are judged"; "mapped to a sales occupation"

#### A5. In December 2026 the Index became a monthly dataset and started over; its numbers cannot be compared with older reports
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: economy, adoption, sonnet-4.6
- **What it says:** New data now arrive about 45 days after each month ends. Each release holds the full history, so only the newest is needed. Chat and Cowork (Claude's workspace for longer tasks) go back to April 2024 with country detail. Claude Code and the API start in April 2026 and are worldwide only. Every month is now sampled hour by hour and labeled by one model, Sonnet 4.6, using a newer task list. Older reports sampled about one week (only the June 2026 report had already changed that) and used whichever Sonnet was newest. Anthropic says to treat this as a fresh baseline and compare months only inside it.
- **Source:** Anthropic Economic Index data release: December 2026, https://www.anthropic.com/research/economic-index-data-release-december-2026; dataset documentation, https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/main/v1.0/README.md. Both read in full.
- **Kind:** documented. Anthropic on its own data.
- **Current?** The first release, release-2026-10, runs to 31 October 2026. By the stated schedule, November's data are due in mid-January 2027.
- **Find on page:** "treated as a fresh baseline rather than"; "published about 45 days after the month"

#### A6. Even inside the new series there are traps: shares are not growth, quiet hours count extra, and April, August, September and October 2026 have breaks
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: adoption, api, cowork, claude-code
- **What it says:** Values are shares of a sample. They say nothing about how much Claude is used in total. A fixed number of chats is taken every hour, so nights and weekends weigh more than their real traffic. Chat sampling changed in April 2026. Some of Anthropic's own background calls left the API data in August. Some long sessions were added in September. Chat and Cowork have been sampled together since October. API data now leave out Claude Code, which the March 2026 report counted as API traffic. Small places and rare tasks are noisy.
- **Source:** Dataset documentation, https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/main/v1.0/README.md, "Known Issues and Limitations"; for the older API definition, Anthropic Economic Index report: Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report, footnote 2. Both read in full.
- **Kind:** documented. Anthropic's own list of limits.
- **Current?** Applies to version v1.0. Check the changelog in each new release.
- **Find on page:** "do not measure total usage or its growth"; "This includes data from Claude Code"

#### A7. Anyone can query the Index in plain language through a connector in claude.ai, or download it free
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-07-22 | checked: 2026-12-28 | shelf: 120d | about: connectors, claude-app
- **What it says:** Turn on "Anthropic Economic Index" in the connectors directory, ask about a job, a US state or a trend, and ask Claude to show the data behind the answer. Anthropic says it works with any Claude model. The files are on Hugging Face and on the Index website under an open licence.
- **Source:** Ask Claude about the Anthropic Economic Index, https://www.anthropic.com/news/anthropic-economic-index-connector. Read in full.
- **Kind:** documented. A product announcement; not tried for this file.
- **Current?** It was announced before the December rebuild. The pages read do not say whether it now serves the new series, so ask it which release it is using.
- **Find on page:** "Anthropic Economic Index connector for Claude"

### B. What people use Claude for

#### B1. The first edition: over a third of use was coding, and 36% of occupations used Claude for at least a quarter of their tasks
- **Track:** status: history | by: Anthropic (Kunal Handa, Alex Tamkin and others) | from: anthropic | published: 2025-02-10 | checked: 2026-12-28 | shelf: never | about: jobs, adoption, coding-agents, sonnet-3.5
- **What it says:** In Free and Pro chats from December 2024 and January 2025, computer and mathematical tasks were 37.2% of use. Arts and media, mostly writing and editing, were 10.3%. Farming, fishing and forestry were 0.1%. Use peaked in mid-to-high wage jobs and was low at both ends of the pay scale. About 4% of occupations used Claude for three quarters of their tasks. Augmentation led automation 57% to 43%.
- **Source:** Introducing the Anthropic Economic Index, https://www.anthropic.com/research/the-anthropic-economic-index, "Results". Read in full.
- **Kind:** measured. Anthropic on its own consumer traffic.
- **Current?** The founding snapshot, still widely quoted. The rebuilt series gives much lower coverage (B4).
- **Find on page:** "only approximately 4% of jobs used AI"

#### B2. Coding has shrunk to about a quarter of Claude chat since early 2025, while office work has doubled its share
- **Track:** status: current | by: Anthropic (dataset) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: adoption, jobs, coding-agents, cowork
- **What it says:** In the rebuilt series, computer and mathematical tasks fell from 36% of chat and Cowork in June 2025 to 24% in October 2026. That undoes an earlier rise: they were 21 to 24% in spring 2024 and peaked at 37% in March 2025. Office and administrative tasks rose from 4.5% to 10.3% over the same 16 months. On the API, the same office group rose from 11.3% in April 2026 to 15.3% in October, which fits the December report's remark that clerical work is growing there. In October, 47% of chat and Cowork was for work, 37% personal and 16% coursework. Personal use had reached 44% in August. Anthropic's explanation for the coding drop is that the work moved to Claude Code.
- **Source:** Anthropic Economic Index dataset, release-2026-10, https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_ai&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27soc_occupation%27%20AND%20%22hierarchy_level%22%3D1%20AND%20%22metric_id%22%3D%27pct%27%20AND%20%22node_name%22%3D%27Computer%20and%20Mathematical%27&length=100 and https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_ai&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27soc_occupation%27%20AND%20%22hierarchy_level%22%3D1%20AND%20%22metric_id%22%3D%27pct%27%20AND%20%22node_name%22%3D%27Office%20and%20Administrative%20Support%27&length=100 and https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=1p_api&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27soc_occupation%27%20AND%20%22hierarchy_level%22%3D1%20AND%20%22metric_id%22%3D%27pct%27%20AND%20%22node_name%22%3D%27Office%20and%20Administrative%20Support%27&length=100; Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report. The first three are data queries, not articles.
- **Kind:** measured. The library read these numbers straight from Anthropic's public dataset; Anthropic mentions the decline in programming tasks but does not give these figures in the pages read. Labels are Claude's. Cowork joined the sample in April 2026.
- **Current?** Newest month available. Coursework swings with the school year, and sampling changed in April and October 2026 (A6), so read the direction and not the decimals.
- **Find on page:** "Computer and Mathematical"; "coding tasks migrating from Claude.ai"

#### B3. Use is spreading out: the top 1% of tasks fell from 32% to 26% of chats in two years
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: adoption, jobs
- **What it says:** Between October 2024 and October 2026 the most common tenth of tasks went from 79% to 68% of conversations. Since October 2025 more than 200 tasks have gone from almost nothing to a steady share, such as editing photos, keeping client databases and checking documents against data. Use is still very concentrated: a tenth of the tasks make up two thirds of it.
- **Source:** Anthropic Economic Index data release: December 2026, https://www.anthropic.com/research/economic-index-data-release-december-2026. Read in full.
- **Kind:** measured. Anthropic's labels on its own traffic. Cowork joined the sample in April 2026, which may add some variety.
- **Current?** The newest data.
- **Find on page:** "share accounted for by the most common 10%"

#### B4. How many jobs has AI "reached"? 36%, 49%, 30% or 10.5%, depending on the method
- **Track:** status: partly | by: Anthropic; Google (Zanna Iscenko and others) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: adoption, jobs, google
- **What it says:** The usual yardstick is the share of occupations with AI seen on at least a quarter of their tasks. Anthropic gave 36% in February 2025 and 49% in January 2026, pooling all its reports. Google found about 30% for Gemini. Anthropic's rebuilt series gives 10.5% by October 2026, up from 4.6% in April 2024, or 7.7% counting that month alone. The fall from 49% is a change of method, not a retreat. Anthropic does not say which change caused it. "Seen" means the task turned up in the data, not that AI does the job.
- **Source:** Data release, https://www.anthropic.com/research/economic-index-data-release-december-2026; Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report; Google's AI & Economy ATLAS v1.0, https://arxiv.org/html/2608.00038, section on task saturation. ATLAS read in part.
- **Kind:** measured. Two companies on their own products. Lining up the four numbers is this library's doing.
- **Current?** Use 10.5% for the trend within the new series. Don't quote any of the four without its method.
- **Find on page:** "from 4.6% in April 2024 to 10.5%"; "49% of jobs have seen AI usage"; "Around 30% of occupations had at least a quarter"

#### B5. Two thirds of Claude's outputs are answers or written documents; code is about a sixth
- **Track:** status: current | by: Anthropic (Maxim Massenkoff, Eva Lyubich, Szymon Sacher and others) | from: anthropic | published: 2026-06-26 | checked: 2026-12-28 | shelf: 365d | about: adoption, writing, tokens
- **What it says:** From 10 April to 10 June 2026, 93% of chat and Cowork conversations produced something concrete. The largest kinds were explanations (17%), documents and reports (15%) and guidance (11%). Work chats most often made documents; personal chats made explanations and recommendations. Personal use rose from about 35% on weekdays to just under 50% at weekends. Among work chats, those matched to the best-paid third of occupations used about twice the tokens (units of text) of those matched to the lowest-paid third, and people took about 1.5 times as many turns in them. The authors say that, if people stay this involved, it looks more like helping workers than replacing them.
- **Source:** Anthropic Economic Index report: Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, chapters 1 and 2. Read in full.
- **Kind:** measured. Claude's labels on Anthropic's own traffic; the wage link is a noisy correlation.
- **Current?** Spring 2026. The monthly data now carry output types.
- **Find on page:** "93% of Claude conversations as producing an artifact"; "just under 50% on weekends"

#### B6. Claude Code is becoming less purely a coding tool: software work fell from 56% to 45% of sessions in five months
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, adoption
- **What it says:** From May to October 2026 the share of sessions fixing, building or configuring software fell 11 points, and documents, reports and analysis rose from 19% to 23%. In the dataset, bug fixing alone fell from 30% to 18%, with about half of that drop in October alone. An earlier study of about 400,000 sessions, using different categories, saw the same direction: fixing broken code fell from 33% to 19% between October 2025 and April 2026.
- **Source:** Data release, https://www.anthropic.com/research/economic-index-data-release-december-2026; Agentic coding and persistent returns to expertise, https://www.anthropic.com/research/claude-code-expertise; dataset, https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_code&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27artifact_code_fix_or_debug_pct%27&length=100.
- **Kind:** measured. Anthropic's labels on its own product. These are shares, so total coding may still be growing.
- **Current?** The newest data. The bug-fixing split was read from the dataset by this library.
- **Find on page:** "fell from 56% in May 2026 to 45%"; "fell from 33% to 19%"

#### B7. New models open new uses fast: animation and video more than doubled their share within weeks of Opus 5.5
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: opus-5.5, creative-work, video
- **What it says:** Opus 5.5 came out on 22 September 2026. In Claude Code, sessions whose main output was a video or animation went from 0.4% in August to 0.8% in September and 1.8% in October. Games went from 0.3% to 0.9%. Chat and Cowork moved the same way, though a sampling change that month muddies it. Anthropic says businesses that buy one-off animations from contractors may soon find AI cheaper, while big games and films need much other work.
- **Source:** Anthropic Economic Index report: Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "Glimpses"; dataset, https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_code&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27artifact_video_or_animation_pct%27&length=100. The report shows this only as a chart; the numbers are from the dataset.
- **Kind:** measured. A before-and-after pattern, still a tiny share of use.
- **Current?** One month of full data after the release. Watch whether it lasts.
- **Find on page:** "many more users began making animations or games"; "artifact_video_or_animation_pct"

#### B8. People use the strongest model more for better-paid work, and developers on the API do so about twice as sharply
- **Track:** status: partly | by: Anthropic (Maxim Massenkoff, Eva Lyubich, Peter McCrory and others) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: model-choice, pricing, api, opus-4.6
- **What it says:** In February 2026, 55% of paid users' coding tasks on Claude.ai ran on Opus, then Claude's strongest class, against 45% of education tasks. For each extra $10 of hourly wage attached to a task, Opus's share rose 1.5 points on Claude.ai and 2.8 points on the API.
- **Source:** Anthropic Economic Index report: Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report, "Model selection". Read in full.
- **Kind:** measured. A correlation on Anthropic's own traffic.
- **Current?** The habit probably holds; the models and prices have changed since. For picking a model now see `Current models.md`.
- **Find on page:** "increasing 2.8 percentage points for every $10"

### C. Handing work over, or doing it together

#### C1. [History] The reports told of a surge in handing whole tasks to Claude in 2025, then a partial reversal
- **Track:** status: history | by: Anthropic (Ruth Appel, Peter McCrory, Alex Tamkin and others) | from: anthropic | published: 2025-09-15 | checked: 2026-12-28 | shelf: never | about: delegation, adoption, sonnet-4 | see: C2
- **What it says:** "Directive" chats, where people hand over the whole task, were reported to rise from 27% in early 2025 to 39% in August, and automation passed augmentation for the first time, about 49% to 47%. By November, directive use was 32% and augmentation led again, 52% to 45%. The January 2026 report said the August spike had overstated the speed of the shift, but that the trend was still toward automation.
- **Source:** Uneven geographic and enterprise AI adoption, https://www.anthropic.com/research/anthropic-economic-index-september-2025-report, chapter 1; Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report, chapter 1. Both chapters read.
- **Kind:** measured. One-week samples, each labeled by a different version of Claude.
- **Current?** Much quoted, but the rebuilt data do not show an August spike (C2).
- **Find on page:** "jumped from 27% in V1"; "August spike overstated how quickly"

#### C2. Relabeled the same way throughout, the reported August 2025 surge in whole-task handover disappears, and automation in chat has stayed between 46% and 52% since April 2024
- **Track:** status: current | by: Anthropic (dataset) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: delegation, adoption, judges, sonnet-4.6 | see: C1
- **What it says:** In the rebuilt monthly series, directive chats were 30.6% in January 2025, 31.4% in August and 29.0% in November. There is no jump to 39% in August, though there was a smaller rise in between, to 36.2% in May. Automation as a whole shows a similar bump, from 46% in January 2025 to 51% in June and back to 48% in November. It was 46.6% in April 2024 and 50.8% in October 2026. Directive use has since climbed from about 28% in early 2026 to 36%, but it was 39% back in April 2024. What did rise is how much Claude decides for itself, from 2.4 to 3.0 on a 5-point scale. So people do not hand over whole tasks in chat more often than two and a half years ago, but they leave Claude more to decide.
- **Source:** Anthropic Economic Index dataset, release-2026-10, https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_ai&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27collaboration_directive_pct%27&length=100 and https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_ai&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27collaboration_bucket_automation_pct%27&length=100 and https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_ai&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27ai_autonomy_mean%27&length=100. Data queries, not articles.
- **Kind:** measured. The library read these numbers straight from Anthropic's public dataset; Anthropic does not make this comparison in the pages read. All months are labeled by one model.
- **Current?** Newest data. The old reports used one-week samples and changing classifiers, which could each explain the difference. Part of the last rise in autonomy came in October 2026, when sampling changed. Chat only: Claude Code and the API are far more automated (C3).
- **Find on page:** "collaboration_directive_pct"; "collaboration_bucket_automation_pct"; "ai_autonomy_mean"

#### C3. Software that calls Claude hands over nearly everything: 93% automation on the API and 81% in Claude Code, against 51% in chat
- **Track:** status: current | by: Anthropic (dataset); Anthropic (Ruth Appel, Peter McCrory, Alex Tamkin and others) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: api, claude-code, delegation, business
- **What it says:** Those are October 2026 figures. They are nearly flat since April on the API and up 3 points in Claude Code. In August 2025 Anthropic reported 77% for the API, and for 97% of tasks automation was the main pattern there. An API record is one request and one reply, so it tends to look automated even inside a longer exchange.
- **Source:** Dataset, release-2026-10, https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=1p_api&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27collaboration_bucket_automation_pct%27&length=100 and https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_code&where=%22geo_id%22%3D%27GLOBAL%27%20AND%20%22category_name%22%3D%27overall%27%20AND%20%22metric_id%22%3D%27collaboration_bucket_automation_pct%27&length=100; Uneven geographic and enterprise AI adoption, https://www.anthropic.com/research/anthropic-economic-index-september-2025-report, chapter 3.
- **Kind:** measured. Anthropic's labels on its own traffic. The 2026 figures were read from the dataset by this library.
- **Current?** Newest data. The 77% and 93% use different methods, so don't read them as a rise.
- **Find on page:** "77% of API transcripts show automation patterns"; "collaboration_bucket_automation_pct"

#### C4. The product probably shapes delegation more than the model does: most kinds of output get more autonomy in Claude Code than in chat
- **Track:** status: current | by: Anthropic (Maxim Massenkoff, Eva Lyubich, Szymon Sacher and others) | from: anthropic | published: 2026-06-26 | checked: 2026-12-28 | shelf: 365d | about: claude-code, cowork, agents, delegation
- **What it says:** Claude decided more in Claude Code for 26 of 31 kinds of output, by 0.37 points on average on a 5-point scale. Two thirds of that came from the same work being handed over more fully. The typical blog post took 13 rounds of back-and-forth in chat or Cowork and one prompt in Claude Code. Comparing only sessions that ran on Sonnet, a gap of 0.26 remained.
- **Source:** Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, "How much autonomy does Claude have". Read in full.
- **Kind:** measured. Claude's ratings; people who choose Claude Code may simply differ from chat users.
- **Current?** Spring 2026.
- **Find on page:** "the average difference in autonomy is 0.37"

#### C5. In Claude Code people decide what to do and Claude decides how; knowing the subject helps more than being a programmer
- **Track:** status: current | by: Anthropic (Zoe Hitzig, Maxim Massenkoff and others) | from: anthropic | published: 2026-06-16 | checked: 2026-12-28 | shelf: 365d | about: claude-code, coding-agents, ai-fluency, delegation
- **What it says:** In about 400,000 interactive sessions from October 2025 to April 2026, people made about 70% of the planning decisions and 20% of the execution decisions. Sessions where the user looked like a novice at the task ended in proven success, such as passing tests, 15% of the time, against 28 to 33% for everyone more skilled. By job the gap was small: about 30% for software people and 26% for others. Most of the gain comes from no longer being a novice.
- **Source:** Agentic coding and persistent returns to expertise, https://www.anthropic.com/research/claude-code-expertise. Read in full except the appendix.
- **Kind:** measured. Claude guessed skill, job and success from transcripts. A correlation.
- **Current?** Not repeated on later models in the pages read.
- **Find on page:** "people make about 70% of the planning decisions"; "reach verified success in about 30%"

#### C6. People describe their AI use as more collaborative than their chat logs look
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-12-04 | checked: 2026-12-28 | shelf: 365d | about: delegation, accuracy, adoption
- **What it says:** In interviews, professionals called their use 65% augmentation and 35% automation. Claude's logs showed 47% and 49%. Anthropic's possible reasons: people edit the output afterwards, they use other tools, the two groups differ, or people misreport. Neither number is the true split.
- **Source:** Introducing Anthropic Interviewer, https://www.anthropic.com/research/anthropic-interviewer, "Augmentation versus automation".
- **Kind:** measured. Interviewees and logs are different people.
- **Current?** One comparison from late 2025; the log figures come from the old pipeline.
- **Find on page:** "65% of participants described AI’s primary role as augmentative"

### D. Where Claude is used, and by whom

#### D1. Richer countries use Claude more, and income now explains 85% of the difference between countries
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: adoption, inequality, geopolitics
- **What it says:** The Anthropic AI Usage Index (AUI) is a country's share of Claude use divided by its share of the world's working-age people, so 1 means use in line with population. Use rises about 0.7% for each 1% of extra income, steady since late 2024. Income explained 66% of the variation in October 2024 and 85% two years later. In October 2026 Singapore (5.9) and Australia (5.6) led; the US was at 3.3 and India at 0.27. By volume the US had 17% of use and India 6%. Anthropic says gaps between countries narrowed slightly.
- **Source:** Data release, https://www.anthropic.com/research/economic-index-data-release-december-2026. Country values read from the dataset it announces, described at https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/main/v1.0/README.md.
- **Kind:** measured. One company's product, consumer plans only, and not sold in every country. It says nothing about other AI tools.
- **Current?** Newest data. Some small rich countries swing a lot: within the rebuilt series Israel led at 8.5 in August 2025 and is at 3.4 in October 2026.
- **Find on page:** "85% in October 2026"; "usage_per_capita_index"

#### D2. Inside the US, Canada and Australia, the kinds of jobs people do seem to predict Claude use better than income
- **Track:** status: current | by: Anthropic (Peter McCrory); Anthropic (Ruth Appel, Maxim Massenkoff, Peter McCrory and others) | from: anthropic | published: 2026-07-14 | checked: 2026-12-28 | shelf: 365d | about: adoption, economy, jobs
- **What it says:** Across US states, the share of workers in computer and mathematical jobs alone accounted for nearly two thirds of the variation in use. In Canada, provinces with more professional, scientific and technical firms use Claude more, and income hardly matters. Australia looks similar: mining-heavy Western Australia is rich but uses Claude little. With only eight states and territories, the authors call that suggestive, not conclusive.
- **Source:** How Canada uses Claude, https://www.anthropic.com/research/how-canada-uses-claude; How Australia uses Claude, https://www.anthropic.com/research/how-australia-uses-claude; Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report, chapter 1.
- **Kind:** measured. Correlations on a few dozen states or a handful of provinces.
- **Current?** Data from November 2025 and February 2026, on the old pipeline. Not revisited in December.
- **Find on page:** "provincial usage per capita is mostly uncorrelated with income"; "nearly two-thirds of the cross-state variation"

#### D3. The forecast that US states would even out in 2 to 5 years now looks too fast
- **Track:** status: partly | by: Anthropic (dataset); Anthropic (Ruth Appel, Maxim Massenkoff, Peter McCrory and others) | from: anthropic | published: 2026-01-15 | checked: 2026-12-28 | shelf: 120d | about: adoption, inequality, forecasts
- **What it says:** In January 2026, from three months of data, Anthropic guessed that use per person would be equal across US states in 2 to 5 years. In March it changed that to 5 to 9 years. In the rebuilt series the Gini coefficient, where 0 means perfectly equal, went from about 0.29 in August 2025 to 0.27 in February 2026 and 0.26 in October. That is real but slow, and at that pace it would take about ten years.
- **Source:** Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report; Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report; state values from the dataset, https://datasets-server.huggingface.co/filter?dataset=Anthropic%2FEconomicIndex&config=v1.0&split=claude_ai&where=%22geo_level%22%3D%27subregion%27%20AND%20%22date_start%22%3D%272026-10-01%27%20AND%20%22metric_id%22%3D%27usage_per_capita_index%27&length=100. The Gini figures were worked out for this library from the state values.
- **Kind:** measured. The first forecast was a short extrapolation that its authors hedged. The ten-year figure is this library's straight-line sum, not a forecast.
- **Current?** Partly: states are still converging, but more slowly than first said.
- **Find on page:** "based on just three months of data"; "roughly equal usage per capita in 5–9 years"; "usage_per_capita_index"

#### D4. Lower-income countries lean on coding and hand over whole tasks more often
- **Track:** status: partly | by: Anthropic (Ruth Appel, Peter McCrory, Alex Tamkin and others) | from: anthropic | published: 2025-09-15 | checked: 2026-12-28 | shelf: 365d | about: adoption, delegation, inequality
- **What it says:** In August 2025 coding was over half of use in India and about a third worldwide. Where use per person was low, people delegated more, even after allowing for the mix of tasks. The authors found this surprising and only guess at causes, such as early adopters being technical. In the June 2026 survey, people in poorer countries also said AI could do more of their work.
- **Source:** Uneven geographic and enterprise AI adoption, https://www.anthropic.com/research/anthropic-economic-index-september-2025-report, chapter 2; Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, chapter 3; country automation shares from the dataset described at https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/main/v1.0/README.md.
- **Kind:** measured. A correlation across countries on Anthropic's own traffic.
- **Current?** January 2026 found the same direction. In the rebuilt series India's automation share is 53% against 52% in the US in October 2026, so for that pair the gap has almost closed (it was 55% against 46% in August 2025).
- **Find on page:** "notably different preferences for autonomous delegation"

#### D5. The country briefs: India huge but thin, Canada and Australia small but heavy users
- **Track:** status: history | by: Anthropic (Ruth Appel; Peter McCrory) | from: anthropic | published: 2026-07-14 | checked: 2026-12-28 | shelf: never | about: adoption, geopolitics
- **What it says:** **India** (November 2025 data): second in total use at 5.8%, but 101st of 116 countries per person. 45.2% of its tasks were software work, the highest share anywhere. **Australia** (February 2026): 1.6% of use and an index of 4.1, with less coding and more management, office and personal use. **Canada** (February 2026): 2.6% of use and an index of 4.4. Document translation was its most distinctive use next to other English-speaking countries, and was highest where government jobs are common, plausibly because Canada has two official languages.
- **Source:** India Country Brief, https://www.anthropic.com/research/india-brief-economic-index (16 February 2026); How Australia uses Claude, https://www.anthropic.com/research/how-australia-uses-claude (31 March 2026); How Canada uses Claude, https://www.anthropic.com/research/how-canada-uses-claude (14 July 2026). All read in full.
- **Kind:** measured. Anthropic's consumer traffic, about one week each; the reason given for Canada's translation is the authors' guess.
- **Current?** Snapshots on the old pipeline. For current country figures use the monthly data (D1).
- **Find on page:** "ranks 101st out of 116 countries"; "Anthropic AI Usage Index (AUI) is 4.1"; "Anthropic AI Usage Index (AUI) is 4.4"

#### D6. People who signed up six months ago or more have chats that Claude rates successful slightly more often, even on the same task
- **Track:** status: current | by: Anthropic (Maxim Massenkoff, Eva Lyubich, Peter McCrory and others) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, learning-with-ai, adoption, inequality
- **What it says:** In one week of February 2026, longer-term users' chats were judged successful about 5 points more often, 3 points comparing within the same narrow task, and 4 points with all controls. They went back and forth more, delegated less, and used Claude more for work. This may be learning by doing. It may also be that early users were more skilled, or that people who struggled had already left. The report's opening calls it a "10% higher success rate", which is a relative figure and not 10 points.
- **Source:** Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report, "Learning curves" and "Experience effects". Read in full.
- **Kind:** measured. A correlation, with success judged by Claude.
- **Current?** Not repeated in later editions read.
- **Find on page:** "about 5 percentage points more likely to have a successful conversation"; "a 4-percentage-point higher success rate"

### E. Does it work, and does it raise output?

#### E1. Claude rated its own work successful in 67% of chats and 49% of API calls, and worse on longer jobs
- **Track:** status: history | by: Anthropic (Ruth Appel, Maxim Massenkoff, Peter McCrory and others) | from: anthropic | published: 2026-01-15 | checked: 2026-12-28 | shelf: never | about: accuracy, time-horizons, agents, sonnet-4.5
- **What it says:** API success fell from about 60% on jobs a person would finish in under an hour to about 45% on jobs of five hours or more, crossing half at about 3.5 hours. In chat the halfway point was put at 19 hours, but only by stretching a straight line. The testing group METR gave 2 hours for Sonnet 4.5 on its software engineering tests. The authors warn against comparing them: users choose jobs they expect to work, and can steer along the way.
- **Source:** Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report, chapters 2 and 4. Read in part.
- **Kind:** measured. Graded by the maker's own model, not checked against real results.
- **Current?** November 2025, mostly Sonnet 4.5. Don't quote the 19 hours as a capability. See `Measuring agents and how long they can work.md`.
- **Find on page:** "higher task success rates (67% vs. 49%)"; "50% success rate at about 19 hours"

#### E2. Anthropic's projection of 1.8 points of extra US growth a year drops to 1.0 to 1.2 once failures count, and rests on a chosen cut-off
- **Track:** status: current | by: Anthropic (Ruth Appel, Maxim Massenkoff, Peter McCrory and others) | from: anthropic | published: 2026-01-15 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy, forecasts
- **What it says:** This is what would happen over ten years if everyone adopted late-2025 AI, using Claude's own guesses of time saved. Counting failed tasks gives 1.2 points from chat data and 1.0 from the API. If the tasks AI can't do hold up the rest, it falls to 0.6 to 0.8. The result also depends on ignoring rare tasks. Without that cut-off it would be about 5 points, and the authors say they chose the cut-off because it reproduced their earlier 1.8.
- **Source:** Economic primitives, https://www.anthropic.com/research/anthropic-economic-index-january-2026-report, "Revisiting the aggregate productivity implications" and footnote 6. Read in part.
- **Kind:** measured. A model-based projection by the company selling the AI, not observed growth.
- **Current?** For what has been seen so far see E3. How good Claude's time guesses are, and other estimates, are in `Does AI make work faster - the evidence.md`, E4 and G1 to G9.
- **Find on page:** "falls from 1.8 to 1.2 percentage points per year"; "would be roughly 5%"

#### E3. US industries that use Claude more have sped up since 2025; Anthropic credits AI with a cautious 0.3 to 1 point a year
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy
- **What it says:** Output per hour in more AI-exposed industries is over 20% above its level before ChatGPT, against 3% elsewhere, through mid-2026. These industries were already growing faster, so AI cannot explain all of it. Since 2025 their lead has grown by 13 points where the earlier trend implied 5. Taken at face value the pattern would mean AI adds 4.4 points a year, which the authors reject as implausible. They settle on 0.3 to 1. The low end rests on worker surveys (about 0.4) and an OECD estimate (0.2). The top end counts only how far the most exposed quarter of industries has run ahead of its own past trend. They call the range "plausible but far from certain".
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "Labor productivity"; appendix, https://www.anthropic.com/document/economic-index-december-2026-appendix, A.3. Both read in full.
- **Kind:** measured. A comparison of 63 industries by the company selling the AI, using its own exposure measure. The final range is a judgement.
- **Current?** Thirteen days old at this check. No outside review was found yet.
- **Find on page:** "produce over 20% more per hour than they did"; "plausible but far from certain"

#### E4. That productivity signal weakens under other fair tests, as Anthropic's own appendix shows
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: productivity, economy
- **What it says:** The authors picked 2025 as the starting point partly by looking at the data, though the result still holds after a correction for that. Starting at ChatGPT's release instead, the effect is mostly negative through 2025 and turns positive, but imprecise, only in 2026. Across all industries it stops being statistically significant once remote work or the share of graduates is allowed for. The most exposed quarter of industries does keep a clear speed-up (6.3 points a year more than the rest) whichever of these factors is allowed for. A stricter national measure, which adjusts for how hard people and machines are worked, has grown little since late 2023. The authors trace most of that adjustment to the industries least exposed to AI, so they say it does not clearly undercut the finding.
- **Source:** Appendix to Undercurrents, https://www.anthropic.com/document/economic-index-december-2026-appendix, A.2 to A.4. Read in full.
- **Kind:** measured. The authors' own checks. They still think AI a likelier cause than remote work, because studies of single firms and workers show gains from AI more clearly.
- **Current?** They say another year of the same trend would make them more confident.
- **Find on page:** "Productivity effects in the top panel become"; "highly significant"

### F. Jobs, hiring and pay

#### F1. "Observed exposure" shows Claude used for far fewer tasks than AI could help with in theory: 33% against 94% in computer jobs
- **Track:** status: partly | by: Anthropic (Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-03-05 | checked: 2026-12-28 | shelf: 365d | about: jobs, economy, adoption
- **What it says:** A task counts as covered if a language model could in theory double its speed and Claude's traffic shows enough work use of it. Handing the task over counts fully, working together counts half. Computer programmers scored highest at 75%, and 30% of workers scored zero. The authors list the judgement calls and say job rankings barely move when they change them. Two warnings from others: averages like this may overstate job losses when a job's tasks depend on each other, and the "in theory" ratings date from early 2023.
- **Source:** Labor market impacts of AI: A new measure and early evidence, https://www.anthropic.com/research/labor-market-impacts; dataset note, https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/main/labor_market_impacts/README.md; O-Ring Automation (Joshua Gans and Avi Goldfarb), https://www.nber.org/papers/w34639, abstract only.
- **Kind:** measured. One company's traffic from August and November 2025, plus outside ratings.
- **Current?** The scores were revised on 15 December 2026: average exposure rose somewhat, and rankings stayed close. The figures here are the March version; the December report uses the new ones.
- **Find on page:** "Claude currently covers just 33%"; "Employment-weighted average observed exposure rises somewhat"; "will overstate displacement when tasks are complements"

#### F2. Through late 2026 Anthropic sees no rise in unemployment and no loss of pay in AI-exposed jobs, but its method cannot see new graduates
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: jobs, economy
- **What it says:** The gap in unemployment between more and less exposed US workers has been steady since the end of the pandemic, and pay has moved almost in step since 2012. First-time job seekers fall outside the method. Graduates aged 22 to 24 are about 2% of the labor force, so even a sharp drop for them would not show. In March, Anthropic had found that people aged 22 to 25 were starting jobs in exposed occupations 14% less often than in 2022, a result "just barely" statistically significant. December did not update that number, but its introduction says junior employment has fallen disproportionately in exposed occupations.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "Unemployment and pay"; Labor market impacts of AI, https://www.anthropic.com/research/labor-market-impacts. Both read in full.
- **Kind:** measured. Anthropic's analysis of a public US survey.
- **Current?** Other studies of the same question are in `Jobs, wages and the economy.md`, C1 to C7 and D1 to D11.
- **Find on page:** "remained steady since the end of the pandemic"; "just barely statistically significant"

#### F3. Behind the calm totals, exposed industries are shedding jobs and paying workers a smaller share, though they were losing ground on both before ChatGPT
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: jobs, economy, inequality
- **What it says:** Payrolls in AI-exposed US industries have fallen since about 2023 while others grew. But they were already growing more slowly before the pandemic, and although the gap has widened faster since, the difference from that old trend is not statistically significant. The most exposed quarter of industries accounts for about 90% of the drop in labor's share of output since early 2022. The authors call that striking, but not necessarily caused by AI.
- **Source:** Appendix to Undercurrents, https://www.anthropic.com/document/economic-index-december-2026-appendix, appendix B. Read in full.
- **Kind:** measured. Anthropic's analysis of US statistics; some quarterly figures are estimated from yearly ones.
- **Current?** Through mid to late 2026. More on the labor share in `Jobs, wages and the economy.md`, E1.
- **Find on page:** "accounts for around 90% of"; "have shed jobs since around 2023"

#### F4. Students are turning away from computing: computing enrollment at four-year US colleges is down almost 20% from 2024
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: jobs, education
- **What it says:** The fall follows a 54% rise from 2017 to 2024. Health and engineering majors grew. Across majors, 10 points more AI exposure went with about 3% weaker enrollment between spring 2025 and spring 2026. The authors note other causes, such as the end of the pandemic tech boom and an aging population's need for health workers.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "What might be ahead for jobs". Read in full.
- **Kind:** measured. National enrollment counts matched to Anthropic's exposure measure; a correlation.
- **Current?** 2026 figures are preliminary.
- **Find on page:** "dropped by just under 20% from its 2024 peak"

#### F5. In 58 companies, AI mostly meant hiring less, not layoffs, and some cut outside contractors
- **Track:** status: current | by: Anthropic (Nathan Wilmers, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-11-23 | checked: 2026-12-28 | shelf: 365d | about: jobs, business
- **What it says:** People at two thirds of the companies said AI had reduced hiring. Ten companies had hired more because of it. Only two had seen automation remove a position and cost someone their job, while five had pushed out staff who would not use AI. Nine had cut outside developers, customer service, legal or back-office contractors, many of them already offshore. The authors think self-contained work that is easy to hand off is most at risk.
- **Source:** Working with AI, https://www.anthropic.com/research/working-with-ai, "Top-down automation". Read in full.
- **Kind:** reported. 66 interviews with US enterprise customers of Anthropic, not chosen to be representative.
- **Current?** Five weeks old at this check.
- **Find on page:** "reported reduced hiring due to AI"; "nine companies described cutting contracted software developers"

#### F6. In those companies the AI uses rated most valuable tended to change how work was organized, and the bottlenecks were mostly internal
- **Track:** status: current | by: Anthropic (Nathan Wilmers, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-11-23 | checked: 2026-12-28 | shelf: 365d | about: business, productivity, adoption
- **What it says:** Many of the simplest uses, which slotted into the old way of working, were rated fairly low in value by the people describing them. Higher-value ones tended to need new processes or roles, and more of them raised output than cut costs. What got in the way was people unable to review all the AI output, teams that could not keep up once coding sped up, uneven uptake, and lacking the context and infrastructure to support software written by AI. Regulation and customer doubts were rarely mentioned.
- **Source:** Working with AI, https://www.anthropic.com/research/working-with-ai, "How are businesses adapting to AI?". Read in full.
- **Kind:** reported. Interviewees' own sense of value, sorted by Claude; nothing was tested.
- **Current?** Wider evidence is in `Business, law and finance.md`.
- **Find on page:** "Higher-value deployments tend to require changes to processes"; "customer skepticism and regulation were rarely cited"

### G. What Claude users say: the surveys

#### G1. The monthly Index survey is large but describes Claude's own users, not workers in general
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: jobs, adoption, public-opinion
- **What it says:** Since April 2026 a new random sample of Free, Pro and Max users is invited each month to an interview run by Claude. April to October gave about 34,000 people: 16% from the US, 11% from India and 6% from Brazil. Nothing is weighted by country, and people using Claude through an employer are missing. In the first wave about 30% worked in computing, against 4% of US workers, and only 12% of those linked to usage data were women.
- **Source:** Appendix to Undercurrents, https://www.anthropic.com/document/economic-index-december-2026-appendix, appendix C; Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, chapter 3. Read in full.
- **Kind:** documented. Anthropic on its own survey.
- **Current?** Every survey result below carries this limit.
- **Find on page:** "Respondents are not representative"; "only 12% of our linked respondent sample"

#### G2. Users say AI could now do 44% of their work alone, up from 36% in April, and most report big productivity gains
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: productivity, jobs
- **What it says:** About 650 employed people answered in both April and October 2026. In April they expected 51% within a year, so October is on that path. The share saying AI raises their productivity "a lot" or "enormously" rose from 73% to 84% in more exposed jobs and from 61% to 67% in others. The sample is too small to show that the first group gained more.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "Evidence from survey respondents". Read in full.
- **Kind:** measured. Self-reports from users of the product. People often overrate their own speed-up (`Does AI make work faster - the evidence.md`, E1).
- **Current?** The newest wave published.
- **Find on page:** "AI could do about 44% of their work tasks autonomously"; "rose from 73% to 84% for those in more"

#### G3. Outside computing, law and teaching, people bring Claude more computing tasks than tasks from their own field
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: adoption, jobs, delegation
- **What it says:** For sales workers, 34% of work chats were computing tasks and 6% were sales tasks. For legal and education workers, about 30% matched their own field. The authors conclude that the gains do not come only from speeding up the core of a job: people also use Claude for work that software can speed up, even far outside their field. Personal plans only, so job-specific use at work may be missed, and building a sales bot counts as computing.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, Figure 4. Read in full.
- **Kind:** measured. About 17,650 survey respondents linked to their Claude use in October and November 2026.
- **Current?** The newest data. It is also a direct warning about A2: the task in a chat often is not the person's job.
- **Find on page:** "34% of sales workers’ work conversations pertain to computing"

#### G4. Fear of losing one's own job stayed near 10% from April to October 2026, a little higher in exposed jobs
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: jobs, public-opinion
- **What it says:** It is 11% in more exposed jobs and 7% in others, and 34% against 25% report slower hiring around them. Neither gap clearly grew. The question does not mention AI. In the US alone the figure moved between 8% and 12%. An earlier study of open-ended answers from 81,000 users (December 2025) found one in five worried about being displaced, with more worry in exposed jobs and among people early in their careers.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, "What might be ahead for jobs"; What 81,000 people told us about AI economics, https://www.anthropic.com/research/81k-economics. Both read in full.
- **Kind:** measured. Self-reports from Claude users; in the 81,000 study, Claude inferred jobs and worries from free text.
- **Current?** National surveys, which show more worry, are in `Jobs, wages and the economy.md`.
- **Find on page:** "11% say they are likely to lose a job"; "perceived job threat increased by 1.3 percentage points"

#### G5. Half of employees expect AI to help their pay, against more than three quarters of business owners
- **Track:** status: current | by: Anthropic (Russell Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory) | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: inequality, jobs, public-opinion
- **What it says:** Employees report big productivity gains almost as often as owners with staff (70% against 78%), but only 49% expect AI to be good for their pay. For the self-employed it is 69%, and for owners 78%. In the 81,000-person study, 60% of early-career workers who named a winner said they themselves benefited, against 80% of senior ones.
- **Source:** Undercurrents, https://www.anthropic.com/research/economic-index-december-2026-report, Figure 8; What 81,000 people told us about AI economics, https://www.anthropic.com/research/81k-economics. Both read in full.
- **Kind:** measured. Self-reports, unweighted.
- **Current?** New respondents from April to October 2026.
- **Find on page:** "only 49% of employees expect AI to be good"; "only 60% of early-career workers indicated"

#### G6. The people who delegate most to Claude are the most hopeful about their work, but this does not show delegation is good for them
- **Track:** status: current | by: Anthropic (Maxim Massenkoff, Eva Lyubich, Szymon Sacher and others) | from: anthropic | published: 2026-06-26 | checked: 2026-12-28 | shelf: 365d | about: delegation, jobs, learning-with-ai
- **What it says:** Among about 9,700 people linked to their usage, those with more automated sessions were more likely to expect gains in all six things asked about, including pay, job security, meaning and freedom at work. They said they learn with AI about as often as everyone else (68% overall). The authors cannot rule out that enthusiasts simply delegate more, though the link holds after allowing for how long people have used Claude. They also say self-reports cannot rule out skills wearing away.
- **Source:** Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, "AI and jobs". Read in full.
- **Kind:** measured. A correlation between opinions and use, in a sample that is not representative.
- **Current?** First wave only. Tests of whether skills actually fade are in `Everyday use, thinking skills and dependence.md`, C3 to C14.
- **Find on page:** "heavier delegators report learning at the same rate"

### H. What outsiders do with it, and say about it

#### H1. Yale's Budget Lab: Claude data do not show how workers in general use AI, and every big lab should publish the same
- **Track:** status: current | by: Yale Budget Lab and Brookings (Martha Gimbel, Molly Kinder, Joshua Kendall, Maddie Lee) | from: expert | published: 2025-10-01 | checked: 2026-12-28 | shelf: 365d | about: adoption, jobs, accuracy
- **What it says:** They found Claude use dominated by coders, with writers and artists also over-represented, and only a loose link between what Claude is used for and what AI could do in theory. They praise Anthropic for leading on openness, but say measuring AI's effect needs comparable data on individual, company and API use from all the leading labs.
- **Source:** Evaluating the Impact of AI on the Labor Market: Current State of Affairs, https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs. Read in part.
- **Kind:** opinion. Independent policy researchers, resting on their own comparison of the data.
- **Current?** Coding's share has since fallen (B2), but the data still cover one company. Google and OpenAI have published studies of their own, not a matching series (H3).
- **Find on page:** "heavily dominated by one occupational group"; "Anthropic has led the way in transparently sharing"

#### H2. How you treat tasks that never appear in the data can swing a headline from 70% of jobs to 3%
- **Track:** status: current | by: Yale Budget Lab and Brookings (Martha Gimbel, Molly Kinder, Joshua Kendall, Maddie Lee) | from: expert | published: 2025-10-01 | checked: 2026-12-28 | shelf: 365d | about: jobs, accuracy
- **What it says:** Many job tasks never show up in Claude's data. Ignoring them, about 70% of US employment was in occupations where more than half of AI use was automation. Counting them as zero use, it was 3%. The authors describe the picture as stable over time, but the level depends on a choice there is no agreed way to make.
- **Source:** Evaluating the Impact of AI on the Labor Market, https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs, "Anthropic's Usage Measure". Read in part.
- **Kind:** measured. An outside analysis of the August 2025 data.
- **Current?** The data are superseded; the choice still faces anyone who turns the Index into a claim about jobs.
- **Find on page:** "these proportions drop to 3% and 0%"

#### H3. Google's and OpenAI's own studies look very different: mostly non-work use and little handing over
- **Track:** status: partly | by: Google (Zanna Iscenko and others); OpenAI with Duke and Harvard (Aaron Chatterji, David Deming and others) | from: expert | published: 2026-07 | checked: 2026-12-28 | shelf: 365d | about: google, openai, adoption, delegation
- **What it says:** Google sorted 15 million Gemini and AI Mode interactions. Over 86% of conversational use was outside work, and in non-routine thinking work under 10% of chats tried to automate a task from start to finish. OpenAI found over 70% of consumer ChatGPT messages were not for work by July 2025, with programming a small share. Claude chat was 47% work in October 2026.
- **Source:** Google's AI & Economy ATLAS v1.0, https://arxiv.org/html/2608.00038; How People Use ChatGPT, https://www.nber.org/papers/w34255. The first read in part, the second abstract only.
- **Kind:** measured. Each company on its own product, with its own definitions. Google left out paid API use, where more automation would be expected.
- **Current?** Not like for like. Together they show that usage figures describe one product's users. More on ChatGPT in `Everyday use, thinking skills and dependence.md`, A1.
- **Find on page:** "represent less than 10%"; "Over 86% of interactions with conversational AI happen outside of work"; "from 53% to more than 70% of all usage"

#### H4. Microsoft researchers say sorting chats by job hides skills that cut across jobs
- **Track:** status: current | by: Microsoft Research (Kiran Tomlinson, Sonia Jaffe, Will Wang, Scott Counts, Siddharth Suri) | from: expert | published: 2025-07 | checked: 2026-12-28 | shelf: 365d | about: microsoft, jobs, evals
- **What it says:** Their study of 200,000 Bing Copilot chats from January to September 2024 sorts by general work activity, and separates what the person wants from what the AI does. The two did not overlap at all in 40% of chats: often the person is trying to get something done, and the AI's part is to explain or teach. They say tying chats to one occupation's tasks, as Anthropic and Google do, misses abilities that apply across jobs.
- **Source:** Working with AI: Measuring the Applicability of Generative AI to Occupations, https://arxiv.org/html/2507.07935v7, version 7 (October 2026). Read in part.
- **Kind:** opinion. Authors of a competing measure, on their own company's product. The 40% is measured.
- **Current?** Anthropic's monthly data now also publish general work activities, which partly answers this. No test of which approach better predicts job outcomes was found.
- **Find on page:** "limiting identification of cross-occupation AI capabilities"; "disjoint in 40% of conversations"

#### H5. The best-known outside use: young workers lost ground where Claude use hands work over, not where it assists
- **Track:** status: current | by: Stanford Digital Economy Lab (Erik Brynjolfsson, Bharat Chandar, Ruyu Chen) | from: expert | published: 2026-08 | checked: 2026-12-28 | shelf: 120d | about: jobs, economy, delegation
- **What it says:** Using US payroll records to June 2026 and the Index's labels, they compared jobs by how much Claude use is automation or augmentation. For ages 22 to 25, only automation went with falling employment: about 10 points lower for each standard deviation (a typical step between jobs) of automation. For workers over 40, augmentation went with small gains (about 2 points). The authors call this their most direct evidence on how AI affects jobs. Both results held with later releases of the Index, though in a simpler comparison of job groups the pattern for augmentation was mixed. The authors say this is description, not proof of cause.
- **Source:** Canaries in the Coal Mine?, August 2026 revision, https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf, section 2.5. Read in part.
- **Kind:** measured. A working paper with one payroll firm's data; the labels come from Claude.
- **Current?** Yale's tracker (1 December 2026) finds no link between usage measures and jobs across the whole market. Both can be true, since young workers are a small group. It used the older labels, mainly those from early 2025, and the rebuilt data do not confirm how the old labels moved over time (C2); no rerun on the new series was found. The wider debate is in `Jobs, wages and the economy.md`, C3, D1 and D2.
- **Find on page:** "automation coefficient is negative and statistically significant"; "The complementarity gradient is mixed"

## Not covered

- **Outside criticism since October 2025 is thin here.** Web search was not available for this file, so sources came from known addresses, reference lists and newsletters. No outside review of the December 2026 report was found; it is 13 days old.
- **No independent check of the labels.** No one outside Anthropic was found to have compared Claude's labels with human ones.
- **Why coverage fell from 49% to 10.5%.** Anthropic lists several changes but does not say what each one did.
- **The dataset was only sampled.** Worldwide totals, broad job groups, output types and use per person by place were read. Single tasks, request topics and most country detail were not.
- **Business plans.** Team and Enterprise use of the Claude app is not in the monthly data, so work done on company accounts is mostly unseen except through the API.
- **Left to other files.** How scientists use Claude is in `AI as a scientist - physics, materials and the lab.md`. Anthropic's robot-exposure scores, economic scenarios, staff surveys and policy ideas are in `Jobs, wages and the economy.md` and `Does AI make work faster - the evidence.md`.
