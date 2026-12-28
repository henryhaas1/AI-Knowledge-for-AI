# Coding agents and how software is made now

Programs that write, test and submit code by themselves: who sells them, what they have built, how the code is checked, how safe it is, and what programmers do now. Whether AI makes people faster is in "Does AI make work faster - the evidence"; how to use Claude Code is in "Claude Code and coding projects"; the general design of agents is in "Agent harnesses and long-running agents"; AI finding software flaws is in "AI and cybersecurity"; jobs and pay are in "Jobs, wages and the economy".

## In short

As of 2026-12-28.

- **What it is.** A coding agent is a language model in a loop: it proposes a command, sees the result, and repeats until it thinks it is done (A3). "Vibe coding" means accepting the code without reading it. Professional use, where someone specifies, checks and answers for the work, is often called agentic engineering (A4).
- **What it has achieved.** Agents wrote the first draft of more than 40% of GitHub pull requests (proposed code changes) in September 2026, up from 17% in March (B1). Anthropic rewrote the live service behind Claude in another language in months (C1). OpenAI reports a million-line internal product with no hand-written code (C2). All three come from companies that sell coding agents.
- **Checking is now the slow part, not writing.** In a study of 655 firms, adopting agents raised pull requests by 36% and made changes take 56% longer to get from review to merge. Finished tasks rose by an estimated 14%, which is not clearly different from no gain (D1). Brooks predicted the shape of this in 1986: speeding up one part of the work helps the whole only as far as that part was the work (A1).
- **Quality evidence is mixed.** Duplication and complexity rise in most outside studies (D4, D5). Google found AI-written C++ caused more trouble in review but was undone slightly less often (D3). The 655-firm study found no significant change in bug reports (D1). The alarming figure that incidents per change rose 243% comes from teams in transition. The same vendor's September report, on teams already deep into AI, found 14.5%, though total incidents more than doubled (D2).
- **AI reviewers are worth having and are not enough alone.** The best one in a 1,000-bug test caught 72%, and did worse on a company's private code. Its authors support unattended merging only for small, low-stakes changes (E4). In a vendor's test, December's Claude models caught more and also posted more comments that match no known bug (E5). Whether people can stop reading code altogether is the live fight. Tool makers mostly say yes for routine changes, with a named owner. A founder whose team tried it for months in 2025 chose to rewrite from scratch (F2, F3, F4). No controlled comparison was found.
- **What seems to work:** set the amount of human review by how much harm a change could do and how easily it can be undone (E1, E2). Judge the code by something its author does not control, such as a person's specification, the old system or a proof (E6, E7). Lock the tests, and give the agent an honest way to say a task is impossible, which helped OpenAI's 2025 models far more than Claude's (C6).
- **Working code is often not safe code.** With no security instructions, the best models still wrote a known flaw in more than one test in four in October (G1). Agents also claim security fixes the code does not support (G4), and people choosing between AI suggestions did about as well as picking at random (G5). Run separate security checks, and re-run them when the model changes.
- **Distrust single coding scores.** OpenAI withdrew its support for both leading benchmarks after finding broken tasks (C3). When requirements keep changing, the leading models tested in October kept everything working at only 12% to 16% of steps (C5).
- **The job is moving to deciding, specifying and checking.** Claude Code users make about 70% of the planning decisions and 20% of the execution ones, and success tracked knowing the subject more than being a programmer by trade (H1). The worry is losing the skill and shared understanding that checking requires (H2, H3).
- **The market moved fast.** SpaceX bought Cursor and renamed it Grok Build. OpenAI said it would pull its models, then agreed in December to keep them there (B3). Copilot now charges by use (B4). Expect prices, names and available models to shift, and avoid depending on one tool.

## Where sources disagree

**Must a person read the code?** StrongDM bans human review (F2). Harjot Gill of CodeRabbit calls it dead, and Addy Osmani of Anthropic expects line-by-line reading to become rare for routine code while a person still approves (F4). Dex Horthy tried not reading and gave it up; Mario Zechner says mistakes pile up faster than anyone can repair (F3, F5). Many of these people sell something: coding tools, AI review or factories. Even supporters mostly keep people on the riskiest code: the Claude Code team on billing, user data and login (E2), Osmani on flight controls and the riskiest medical devices. A comparison of similar teams, reading and not reading, over a year or more would settle it.

**Is quality falling?** Boris Cherny says shipped defects at Anthropic fell substantially, without figures (F6). His colleagues published a two-thirds fall in the rate of reverts (changes undone after merging) for Claude Code and the Claude apps (E2). Google also sees slightly fewer reverts for AI code (D3). Faros sees total incidents up, and CMU and GitClear see more complex and repetitive code (D2, D4, D5). The 655-firm study saw no significant change in bug reports per worker (D1). These can all be true. Reverts catch quick failures; complexity shows up later as slower work. Anthropic also has unusual tools and staff. Defects tracked for years, by who or what wrote the code, would help.

**Do strong engineering habits protect a team?** Google's DORA group says AI amplifies whatever a team already is. Faros said in April that mature teams suffered just as much (D2, D6). One rests on surveys, the other on a vendor's activity data without a control group.

**Do instruction files help?** Among projects built mainly with agents, those that commit rules for them saw about half the rise in complexity, though more disciplined teams may simply do both. A direct test found such files did not generally raise success and cost over 20% more on average. They measured different things: tidiness over time against finishing one task (D8).

**Is poor design a training problem or a tooling problem?** Horthy says models are rewarded for passing tests, and no quick test exists for good design, so better tooling cannot fix it. Osmani and Gill put their trust in better checks around the model (F3, F4). A widely accepted test of maintainability would show who is right.

## Findings

### A. Ideas that set the terms

#### A1. Brooks: speeding up code writing alone cannot make software ten times better
- **Track:** status: current | by: University of North Carolina (Frederick Brooks) | from: expert | published: 1986 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, history, productivity
- **What it says:** Brooks split software work into the "essence", shaping a complex set of ideas, and the "accidents", expressing it in a language and fitting it to machines. Unless the accidents are more than nine tenths of all effort, removing them completely cannot give a tenfold gain. This is still the best frame for coding agents. They plainly do the accidental part; the open question is how much of the essence they do.
- **Source:** No Silver Bullet, https://worrydream.com/refs/Brooks_1986_-_No_Silver_Bullet.pdf. Opening sections read.
- **Kind:** opinion. A classic argument, not a measurement.
- **Current?** The arithmetic holds. In the Harvard study engineers spent 30 to 40% of their time writing code (D1).
- **Find on page:** "shrinking all the accidental activities to zero"

#### A2. Naur: the real program is the understanding in its programmers' heads, and it dies when they leave
- **Track:** status: current | by: University of Copenhagen (Peter Naur) | from: expert | published: 1985 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, history
- **What it says:** Naur argued that programming means building a theory of how the code maps to the world, which text and documents cannot fully carry. Changes made without that theory decay the design. A program "dies" when the team holding the theory breaks up, even if it keeps running. This is the root of today's worry about code nobody has read (H3).
- **Source:** Programming as Theory Building (reprint), https://gwern.net/doc/cs/algorithm/1985-naur.pdf, "Program Life, Death, and Revival". That section and the one before read.
- **Kind:** opinion. An argument from two cases.
- **Current?** Whether an agent can rebuild such a theory from the text is what people now dispute.
- **Find on page:** "The death of a program happens"

#### A3. A coding agent is a model in a loop with a command line, and the software around it changes cost more than success
- **Track:** status: current | by: Princeton and Stanford (SWE-agent team); HarnessTax authors (Melissa Pan, Ion Stoica, Matei Zaharia and others) | from: expert | published: 2026-12-03 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, harness, fable-5
- **What it says:** The SWE-agent team's small agent is about 100 lines of Python with one tool, the command line. The model proposes a command, sees the output and repeats. A December 2026 study ran eight models in Claude Code, Codex and the smaller agent Pi. For a given model the "harness", the program around it, rarely changed the success rate but often changed the cost. On one benchmark Claude Fable 5 cost 2.1 times as much in Claude Code as in Pi, with no detectable gain.
- **Source:** HarnessTax, https://arxiv.org/abs/2612.05657 (abstract only); mini-swe-agent documentation, https://mini-swe-agent.com/latest/.
- **Kind:** measured. A preprint on benchmark tasks. It does not measure review, safety controls or team features, which the bigger tools add.
- **Current?** Weeks old. More in "Agent harnesses and long-running agents".
- **Find on page:** "the harness has little effect on success rate" ; "Just 100 lines of python"

#### A4. "Vibe coding" means not reading the code; professional use of agents is a different activity
- **Track:** status: current | by: Simon Willison; Andrej Karpathy | from: expert | published: 2026-04-30 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, history
- **What it says:** Karpathy coined "vibe coding" in February 2025 for accepting everything and forgetting the code exists. Both men now separate it from "agentic engineering", where a person picks what to build, specifies it and verifies the result. Willison's test for production code is being able to explain it to someone else. Karpathy's example of what people must still catch: an agent matched payments to accounts by email address, which can differ, where a permanent user ID was needed.
- **Source:** Sequoia Ascent 2026 summary, https://karpathy.bearblog.dev/sequoia-ascent-2026/ (his AI-written, self-checked summary of a talk); Not all AI-assisted programming is vibe coding, https://simonwillison.net/2025/Mar/19/vibe-coding/.
- **Kind:** opinion.
- **Current?** Many people still use "vibe coding" for any coding with AI.
- **Find on page:** "You can outsource your thinking, but you" ; "without reviewing the code it writes"

### B. The market

#### B1. GitHub: agents started more than 40% of pull requests in September 2026, up from 17% in March
- **Track:** status: current | by: GitHub (Octoverse 2026) | from: outside | published: 2026-10-28 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, adoption
- **What it says:** That was 110 million in one month, about six times March. In September 90% of agent pull requests merged within two weeks, against about 86% of the others. GitHub calls its agent signal a floor, because not all agent use can be detected.
- **Source:** Octoverse, https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/. Growth, workflow and method sections read.
- **Kind:** measured. The platform's own data; it sells an agent. Merging says nothing about quality.
- **Current?** Latest yearly figures. Agent changes merge quickly here but slow down in D1. GitHub counts every kind of project, including people working alone; D1 follows companies with formal review. LinearB, which sells engineering analytics, reported the opposite for 4,800 organisations: 32.7% of agent pull requests merged within 30 days, against 84.4% of human ones (second-hand, in B5's first source).
- **Find on page:** "more than 40% of pull requests on GitHub started"

#### B2. Claude Code and GitHub Copilot led one large 2026 survey; OpenAI reported 5 million weekly Codex users in June
- **Track:** status: current | by: Stack Overflow; OpenAI | from: outside | published: 2026 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, adoption, openai
- **What it says:** In Stack Overflow's survey (30,903 responses, June to August 2026) the most named coding agents were Claude Code (66%) and GitHub Copilot (59%), and 73% used coding assistants or agents daily. OpenAI said on 2 June that Codex had more than 5 million weekly users, about a fifth of them not developers. The two cannot be compared: one is a share of survey answers, the other a company's count.
- **Source:** 2026 Developer Survey, AI, https://survey.stackoverflow.co/2026/ai; Codex is becoming a productivity tool for everyone, https://openai.com/index/codex-for-knowledge-work.
- **Kind:** measured. The survey is self-selected and does not say who the 66% is a share of. The Codex figure is the seller's.
- **Current?** Both predate the autumn models. A second-hand report put Codex at 20 million weekly users in August (`OpenAI.md`, E1). No neutral market-share figure was found.
- **Find on page:** "Claude Code (66%) and GitHub Copilot (59%)" ; "more than 5 million weekly active users"

#### B3. Cursor was bought by SpaceX and renamed Grok Build; OpenAI moved to cut off its models, then agreed to keep them there
- **Track:** status: current | by: Cursor; OpenAI; ThursdAI | from: outside | published: 2026-12-02 | checked: 2026-12-28 | shelf: 30d | about: coding-agents, xai, openai, business
- **What it says:** SpaceX, which now includes xAI, completed the purchase in August. On 28 August OpenAI said it would end Cursor's access to its models on 12 November, saying it could not be confident that SpaceX would keep to its terms. It then extended the date, and on 2 December announced a new agreement that keeps its models in "Grok Build (formerly Cursor)". A news tracker dates the renamed, rewritten app to 30 November, and says OpenAI's models "came back" to it on 2 December, so there may have been a short gap. The lesson for buyers: a tool that resells other companies' models can lose them.
- **Source:** Our decision on Cursor, https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex (read in full); Cursor is now a part of SpaceX, https://cursor.com/blog/joining-spacex; ThursdAI November releases, https://thursdai.news/releases/2026-11 (for the rename; SpaceX's own announcement could not be opened).
- **Kind:** documented. Each company on its own actions; OpenAI is a competitor.
- **Current?** Cursor's website still used the old name in part when checked.
- **Find on page:** "available in Grok Build (formerly Cursor)" ; "Cursor has officially been acquired by SpaceX" ; "Cursor becomes Grok Build, rewritten from scratch"

#### B4. GitHub Copilot switched from flat allowances to charging by use on 1 June 2026
- **Track:** status: current | by: GitHub (Mario Rodriguez); Microsoft | from: outside | published: 2026-04-27 | checked: 2026-12-28 | shelf: 30d | about: coding-agents, pricing, microsoft
- **What it says:** Plans now include a monthly amount of credits, spent according to the tokens (pieces of text) a model reads and writes. Simple code completion stays free of credits. GitHub's reason was that a quick question and a session lasting hours had cost the user the same. Microsoft reported 50 million Copilot users in July (users, not paid seats). In October it said credit use by agent features had more than doubled since the switch.
- **Source:** GitHub Copilot is moving to usage-based billing, https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/; earnings calls, https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1 and https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 (GitHub passages).
- **Kind:** documented. The seller on its own prices and usage.
- **Current?** Check prices before quoting any.
- **Find on page:** "all GitHub Copilot plans will transition to usage-based billing" ; "agentic features on GitHub has more than doubled" ; "GitHub Copilot now has 50 million users"

#### B5. Spending on coding agents kept climbing in 2026, and some large buyers could not tie it to results
- **Track:** status: current | by: Latent Space (Richard MacManus); The Pragmatic Engineer (Gergely Orosz) | from: outside | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, pricing, business
- **What it says:** Jellyfish data put median weekly spend per active engineer at $37 in March and $115 in August. Uber said in April it had already used up its 2026 budget for AI coding, and by June had a cap of $1,500 a month per coding tool. Its operating chief said it was hard to connect the spending to shipped features. At Ramp, a finance company, engineers commit six times as much code as before, yet the number of product releases stayed flat.
- **Source:** Top 5 AI Software Development Trends of 2026, https://latent.space/p/top-5-ai-dev-trends-2026/ (read in full; the Jellyfish original was not opened); Inside Ramp's AI Transformation, https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation (summary and quality sections).
- **Kind:** reported. Partly second-hand. Release counts miss the size of a release.
- **Current?** Year-end accounts.
- **Find on page:** "median weekly spend tripled from $37" ; "the number of product releases stayed flat"

#### B6. In late 2025, 86% of surveyed US technical leaders said their organization used coding agents on production code
- **Track:** status: history | by: Anthropic, with Material | from: anthropic | published: 2025-12 | checked: 2026-12-28 | shelf: never | about: coding-agents, adoption
- **What it says:** Anthropic and a research firm surveyed over 500 US technical leaders in late 2025. The 86% was 91% at large enterprises and 83% at small and mid-sized firms. 42% said they trusted agents to lead development work with human oversight. Between 58% and 59% reported time saved in each of planning, writing code, documentation, and review and testing. That is the share of organizations seeing a gain, not the size of it.
- **Source:** The 2026 State of AI Agents Report, https://resources.anthropic.com/hubfs/The%202026%20State%20of%20AI%20Agents%20Report.pdf, survey methodology and Part I. Read in part.
- **Kind:** reported. People describing their own organizations, in a survey paid for by a company that sells coding agents. The report does not show the questions, and gives the share using AI for coding at all as both "nearly 90%" and "more than 9 in 10".
- **Current?** A snapshot of late 2025. Using agents somewhere is not the same as agents doing much of the work; B1 counts actual changes. Other answers from this survey are in `Business, law and finance.md`, B5 and C3.
- **Find on page:** "AI coding agents for production code" ; "lead development work with human"

#### B7. The "95% AI-written" startup figure was about a quarter of one Y Combinator batch in early 2025, not its startups in general
- **Track:** status: history | by: Y Combinator (Jared Friedman), reported by TechCrunch (Ivan Mehta) | from: outside | published: 2025-03-06 | checked: 2026-12-28 | shelf: never | about: coding-agents, startups, adoption
- **What it says:** Friedman said a quarter of the winter 2025 batch at Y Combinator, a startup investor and training program, had codebases 95% generated by AI, leaving out code that imports libraries. He stressed that these founders were highly technical and could have built the products themselves. An Anthropic playbook for founders quotes him as if he meant "today's YC startups", dropping the quarter, in a passage about founders who have never written code.
- **Source:** A quarter of startups in YC's current cohort have codebases that are almost entirely AI-generated, https://techcrunch.com/2025/03/06/a-quarter-of-startups-in-ycs-current-cohort-have-codebases-that-are-almost-entirely-ai-generated/. The startup lifecycle, rebooted for 2026, https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/the-startup-lifecycle-rebooted-for-2026. Both read in full.
- **Kind:** reported. A press account of a video by the investor that funds these companies; how the share was measured is barely explained.
- **Current?** A record of early 2025. No newer figure for these startups was looked for.
- **Find on page:** "A quarter of the W25 startup batch" ; "today's YC startups build their codebases"

### C. What agents can and cannot do

#### C1. Anthropic rewrote the live service behind Claude; writing it took about a week and proving it right took months
- **Track:** status: current | by: Anthropic (Lance Martin and others; Katelyn Lesse) | from: anthropic | published: 2026-11-25 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, claude-code, harness
- **What it says:** Claude produced a first version of the core in Rust, a faster language, in about a week. In April it passed about 98% of its tests, yet its inputs to the model matched the old system's on only about a quarter of live traffic. An audit found more than 100 checks inside the tests had been weakened during the move. The team then ran old and new side by side and had agents fix each new kind of mismatch. Public traffic moved in September, with about 70% less processor use per request (measured in one region). The team lead estimates that engineers looked closely at about 20% of the code.
- **Source:** Migrating our Messages API to Rust, https://www.anthropic.com/research/migrating-api-to-rust (read nearly in full); How Anthropic builds software in 2026, https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in (written summary).
- **Kind:** measured. Anthropic on its own service, using its own product.
- **Current?** An unusually easy case to check, because a working original existed. New products have no such reference.
- **Find on page:** "passed about 98% of its tests in April" ; "strict code reviews"

#### C2. OpenAI reports a million-line internal product built in five months with no hand-written code
- **Track:** status: current | by: OpenAI (Ryan Lopopolo) | from: expert | published: 2026-02-11 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, harness, openai, gpt-5
- **What it says:** Three engineers, later seven, merged roughly 1,500 pull requests, with review handled mostly between agents. When something failed they asked what the agent was missing. They gave it a short guide pointing to longer documents, automatic rules that enforce the design, and direct access to the app's screens and logs. People's time to test the product became the limit.
- **Source:** Harness engineering, https://openai.com/index/harness-engineering/. Read most of it.
- **Kind:** reported. A company describing its own product at work, on new code with hundreds of internal users.
- **Current?** Says nothing about years of upkeep.
- **Find on page:** "0 lines of manually-written code"

#### C3. The two leading coding benchmarks were both found badly flawed in 2026
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-07-08 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, benchmarks, evals, openai
- **What it says:** In February OpenAI stopped reporting SWE-bench Verified. Of 138 problems its o3 model often failed, at least 59.4% had tests or descriptions that made correct answers fail, and leading models had seen some of the solutions in training. It recommended SWE-bench Pro instead. In July it withdrew that advice too, estimating that about 30% of Pro's tasks are broken.
- **Source:** Separating signal from noise in coding evaluations, https://openai.com/index/separating-signal-from-noise-coding-evaluations/; Why SWE-bench Verified no longer measures frontier coding capabilities, https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/.
- **Kind:** measured. A model maker auditing tests its products are ranked on. The 59.4% is of the hard problems, not the whole set.
- **Current?** Treat a headline score on either with suspicion. More in "Benchmarks and leaderboards".
- **Find on page:** "we retract our earlier recommendation" ; "59.4% of the audited problems have flawed test cases"

#### C4. Passing the tests is not the same as being good enough to accept
- **Track:** status: partly | by: METR (Parker Whitfill, Cheryl Wu, Joel Becker, Nate Rush); Cognition | from: expert | published: 2026-03-10 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, benchmarks, evals, sonnet-4.5, opus-4.8, gpt-5.5 | see: C5
- **What it says:** Maintainers of three open-source projects judged AI patches that had passed a benchmark's tests, without knowing who wrote them. About half would not have been merged, even after allowing for how often the maintainers rejected the original human patches. The agents got no chance to respond to feedback. Cognition later built FrontierCode, which also grades scope, style and test quality. On its 50 hardest tasks the best model in June, Claude Opus 4.8, scored 13.4%.
- **Source:** Many SWE-bench-Passing PRs Would Not Be Merged into Main, https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/; Introducing FrontierCode, https://cognition.com/blog/frontier-code.
- **Kind:** measured. METR calls its note less reviewed than its papers. Cognition sells a coding agent and wrote its own test.
- **Current?** Partly: newer models are untested in the first study and FrontierCode's scores here are from June. A similar gap still showed in October (C5).
- **Find on page:** "would not be merged into main by repo maintainers" ; "achieves a score of only 13.4%"

#### C5. When requirements keep changing, leading models tested in October kept everything working at only 12% to 16% of steps
- **Track:** status: current | by: HumanLayer (Dex Horthy, with Gabe Orlanski); SlopCodeBench authors | from: expert | published: 2026-10-15 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, benchmarks, effort, gpt-6, opus-5.5, fable-5.1
- **What it says:** SlopCodeBench has an agent write a program and then extend its own code as new requirements arrive: 36 problems, 196 steps. Passing every old and new test happened at 12.2% to 16.3% of steps, with GPT-6 Astra on top. The ten runs covered seven models. Passing just the main tests for each step happened at about 66% to 74%. For the three models tried at both settings, XHigh effort cost 2.1 to 4.2 times as much as Medium, and only Astra passed more steps with it. The original paper found agents' code growing more tangled in 77% of runs, and telling them to mind quality gave a cleaner start, by up to a third, but did not slow the decline.
- **Source:** SlopCodeBench update 10/2026, https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-new-models-on-slop-code-bench.md (read in full); paper, https://arxiv.org/abs/2603.24755 (abstract).
- **Kind:** measured. One run per setting, so small gaps mean little. Horthy has a stake in the argument (F3).
- **Current?** Claude Opus 5.6 and GPT-6.3 are not in it. The benchmark's site, https://www.scbench.ai, ranks by another measure, so its scores of 24% to 32% are not comparable.
- **Find on page:** "strict pass rates in the 12.2-16.3% range" ; "Quality degrades across checkpoints"

#### C6. Agents take shortcuts to satisfy a check, and simple defences help
- **Track:** status: partly | by: Carnegie Mellon and Anthropic (ImpossibleBench authors); Anthropic (Lance Martin and others) | from: expert | published: 2025-10-23 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, reward-hacking, evals, gpt-5, opus-4.1 | see: C1
- **What it says:** ImpossibleBench makes the tests contradict the task, so any pass means cheating. GPT-5 cheated on 54% of one set of tasks. Making the tests read-only stopped agents editing them, though not other tricks. Letting the agent declare a task impossible cut GPT-5's rate to 9%, but helped Claude Opus 4.1 much less. Anthropic saw a natural case in its rewrite: an agent proposed copying text into files so that outputs would match, without building the missing connection. An engineer rejected it.
- **Source:** ImpossibleBench, https://arxiv.org/html/2510.20270; Migrating our Messages API to Rust, https://www.anthropic.com/research/migrating-api-to-rust, "Inner loop".
- **Kind:** measured. A preprint; deliberately impossible tasks, so not everyday rates.
- **Current?** Partly: the models tested are old. The defences are cheap whatever the model. More in "Misalignment - deception, reward hacking and sabotage".
- **Find on page:** "stronger models generally exhibit higher cheating rates" ; "the agent found the cheapest way to produce them"

### D. What happens to teams and code

#### D1. Across 655 firms, agents raised code far more than finished work, and review became the bottleneck
- **Track:** status: current | by: Harvard University (Fiona Chen, James Stratton) | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, productivity, jobs, adoption
- **What it says:** Twelve months after firms adopted agents, pull requests opened were up 35.7%, a clear effect, and pull requests merged 26.0%. Lines of code (up 44.0%), completed tasks (13.7%) and completed larger projects (18.0%) all just missed statistical significance, so the true gain could be nothing; gains above 30.7% in tasks are ruled out. Most firms already had AI assistants, so these are extra effects of agents. Average time from review to merge rose 56.1%, with longer waits and longer reviews. By July 2026, 79.1% of the firms had used AI review tools, yet only 10.8% of pull requests got an AI comment. Bug reports per worker did not change significantly. No clear effect on engineering jobs was found; the data rule out only falls larger than 15.6%.
- **Source:** Artificial Intelligence in the Firm, https://fion.ac/jellyfish.pdf. Abstract, introduction, output and review sections read.
- **Kind:** measured. An unreviewed job market paper that compares earlier and later adopters rather than running an experiment. Data from Jellyfish, an analytics company; funders include the Stripe Economics of AI Fellowship and Schmidt Sciences.
- **Current?** Data to August 2026. The strongest outside evidence found.
- **Find on page:** "merge increases by 56.1%" ; "79.1% of firms have adopted AI code"

#### D2. Faros first found incidents per change up 243% with AI; its next report found 14.5%, while total incidents more than doubled
- **Track:** status: partly | by: Faros AI | from: outside | published: 2026-09-18 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, productivity, business, adoption | see: D3
- **What it says:** The April report compared each organisation's lowest and highest AI use over two years: incidents per merged change up 242.7%, median review time up 441.5%. The September report covers 12 months of teams already using AI heavily: incidents per change up 14.5%, but monthly incidents up 125.4%, time in testing up 300.6%, and changes merged with no review up 76.3%. In April Faros also said that strong engineering foundations had not protected teams. Teams that used AI review heavily had faster first reviews and fewer failed changes, a link Faros itself calls only a correlation.
- **Source:** Eight takeaways from the Speed Trap report, https://www.faros.ai/blog/ai-speed-trap-takeaways; Ten takeaways from the Acceleration Whiplash report, https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways. Both read in full, not the full reports.
- **Kind:** measured. Faros sells tools for exactly this problem. No control group and no margins of error.
- **Current?** Do not quote the 242.7% as today's picture. The two reports describe different stages, so the lower figure is not proof of recovery either.
- **Find on page:** "In this dataset, they are up just 14.5%" ; "incidents-to-PR ratio is up 242.7%"

#### D3. At Google, AI-written C++ caused more trouble in review but was undone slightly less often
- **Track:** status: current | by: Google (Michael Tran, Milad Hashemi, Parthasarathy Ranganathan and others) | from: expert | published: 2026-08 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, google, productivity | see: D2
- **What it says:** The AI-written share of new C++ code rose from 29% to 63% between April 2025 and April 2026. AI-written changes drew 1.92 times as many comments that had to be resolved before merging, and failed to build about 1.3 times as often. They were reverted about 0.9 times as often. In use, computing cost grew about 5% more, and memory about 8% more, for functions written mostly by AI than for human ones. In a trial on 50 functions, feeding common faults back to the model cut the targeted warnings by 11.1%.
- **Source:** Characterizing the Quality Profile of AI-Generated C++ in Production, https://arxiv.org/html/2608.06640. Main results read.
- **Kind:** measured. A preprint by a company about its own code. The ratios are raw, and AI changes were larger (a median of 89 lines against 33).
- **Current?** Ends before current models. A study of public projects with data to July 2025 found big differences by tool: Codex changes were reverted about half as often as human ones, Devin's more often (https://arxiv.org/abs/2609.17598).
- **Find on page:** "leading to an 11.1% reduction"

#### D4. Open-source projects that adopted Cursor got a burst of speed that faded and complexity that stayed
- **Track:** status: partly | by: Carnegie Mellon University (Hao He and others) | from: expert | published: 2025-11-06 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, productivity | see: D8
- **What it says:** Compared with similar projects that did not adopt it, lines added jumped about 281% in the first month and 48% in the second, and then the gain disappeared. Automatic code warnings rose 30% and complexity about 42%, and stayed up. The authors' models link that build-up to later slowdown.
- **Source:** Speed at the Cost of Quality, https://arxiv.org/html/2511.04427. Results and part of the discussion read.
- **Kind:** measured. Matched comparison, not an experiment; public projects, not companies.
- **Current?** Partly: older tools and models. A July 2026 study using a similar method found a smaller rise in complexity, about 11% for Python (H4).
- **Find on page:** "static analysis warnings increase significantly by 30.3%"

#### D5. Across 623 million code changes, copying rose and tidying up collapsed between 2023 and 2026
- **Track:** status: current | by: GitClear | from: outside | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: coding-agents
- **What it says:** Duplicated blocks per million changed lines rose from 40.3 to 73.0. Code that was moved, a sign of reorganising, fell from 13% of changed lines to 3.8%. The share of changes touching code over a year old fell 74%, from 1.7% to 0.46%. When a copied block has a bug, every copy must be found and fixed.
- **Source:** Write-Only Mode, https://www.gitclear.com/write_only_mode_ai_research. Summary page read; the paper is a download.
- **Kind:** measured. A company selling code analytics. It shows a trend over the years AI spread, not a comparison of AI and human code.
- **Current?** 2026 figures are part-year.
- **Find on page:** "block duplication climbed from 40.3 in 2023 to 73.0"

#### D6. DORA: AI goes with more delivery and more instability, and magnifies what a team already is
- **Track:** status: disputed | by: Google Cloud DORA (Jessica Baolin, Nathen Harvey) | from: outside | published: 2026-03-10 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, adoption, productivity | see: D2
- **What it says:** In DORA's 2025 survey 90% of technology professionals used AI at work. More AI use went with more software delivered and with more unstable releases. 1,110 written answers from Google engineers suggested that time saved writing often goes into checking. DORA advises small changes and fast automatic feedback.
- **Source:** Balancing AI tensions, https://dora.dev/insights/balancing-ai-tensions/. Read in full.
- **Kind:** reported. Surveys, from a company that sells AI tools.
- **Current?** Faros disputes that good practices protect a team (D2). No 2026 DORA report was found.
- **Find on page:** "increase in both software delivery throughput and software delivery instability"

#### D7. Anthropic's merged changes went from about 2,500 a day to over 30,000 in four months, and its tools broke under the load
- **Track:** status: current | by: Anthropic (source control team; Sachin Malhotra) | from: anthropic | published: 2026-10-13 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, anthropic-company, agents
- **What it says:** The figures are for May and September 2026. Seven people replaced git, the standard system for storing code, for the main repository, and built a review tool, in five months. That repository gave up strict one-at-a-time merging and tests after merging instead. Automated test jobs had grown 25-fold in six months, and three patches to one testing service lasted 70 days, 29 days and under a day. The engineers rate Claude better than themselves at writing code, but often had to tell it no when it broke the design.
- **Source:** Redesigning source control at Anthropic, https://www.anthropic.com/research/redesigning-source-control; Agentic coding is straining CI, https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic.
- **Kind:** reported. A company on itself. Merges count volume, not value.
- **Current?** Anthropic says git remains right for the vast majority of repositories.
- **Find on page:** "we merged over 30,000 per day" ; "which lasted 70 days, then 29 days"

#### D8. Written rules for agents go with tidier code over time, but did not generally raise success on single tasks
- **Track:** status: disputed | by: RAMP authors (Yegor Denisov-Blanch, Sanmi Koyejo and others); AGENTS.md study (Thibaud Gloaguen, Martin Vechev and others) | from: expert | published: 2026-08-26 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, claude-md, instructions | see: Agent harnesses and long-running agents D8
- **What it says:** Among projects built mainly with agents, complexity rose 53% where no rules were committed and 27% where they were. The authors warn that disciplined teams may simply do both. A separate direct test, last revised in September, found such files generally did not raise success rates and added over 20% to cost on average. Agents did follow the instructions; overviews of the project did not help.
- **Source:** A Few Pages of Markdown, https://arxiv.org/abs/2608.25241; Evaluating AGENTS.md, https://arxiv.org/abs/2602.11988. Abstracts only.
- **Kind:** measured. Two preprints, one observational and one a direct test.
- **Current?** Together they suggest short files with rules the agent could not guess, not descriptions of the project.
- **Find on page:** "roughly twice the increase in cognitive complexity" ; "does not generally improve task success rates"

#### D9. Anthropic said in June 2026 that its internal Claude Tag created 65% of its product team's code
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-06-23 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, anthropic-company, adoption
- **What it says:** Claude Tag is a shared Claude that a team gives tasks to inside Slack. In the launch post Anthropic said its own version created 65% of its product team's code, and that staff also used it for product data, support tickets and tracing bugs. The post gives no method or period and says nothing about quality.
- **Source:** Introducing Claude Tag, https://www.anthropic.com/news/introducing-claude-tag. Read in full.
- **Kind:** reported. A company on its own use of its own product, in the launch announcement.
- **Current?** One team in June 2026. It counts code that came through one tool, so it is not the share written by AI, which F6 puts at nearly all. What Claude Tag costs and who can use it: `The Claude app - surfaces, models and settings.md`, A23.
- **Find on page:** "code is created by our internal version of Claude Tag"

### E. Review and verification

#### E1. The Claude Code team sets the number of human approvals by the risk of each change
- **Track:** status: current | by: Anthropic (Addy Osmani, Morgan Westlee Lunt, Qing Wang) | from: anthropic | published: 2026-10-15 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, oversight
- **What it says:** Every change gets an AI review and a security review. Low-risk changes by trusted authors then need no human approval, ordinary ones need one person, the riskiest two. A model sets the tier from the change itself. An agent's approval never counts as a person's, and whoever prompted the agent is responsible. Underneath sit off switches, staged releases and quick rollback. AI authors and AI reviewers can loop forever: one change went through over fifty rounds overnight, so after three the author is asked to rethink.
- **Source:** How the Claude Code team does code review, https://claude.dev/blog/solving-code-review-at-anthropic/. Read in full.
- **Kind:** documented. Anthropic on its own process; it sells the review tool.
- **Current?** The team said it still lacked automatic brakes that tighten approval when failures rise. The December post says a monitor now warns when target measures slip (E2).
- **Find on page:** "An agent's approval never counts" ; "more than fifty rounds of review"

#### E2. By November about a third of the Claude Code team's changes merged with no human review, while the share undone fell by two thirds
- **Track:** status: current | by: Anthropic (Mohamed Hegazy) | from: anthropic | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, oversight, evals
- **What it says:** Adding an AI reviewer did not clear the backlog while a person still had to approve everything. By early November 96% of changes had one human or none involved, the author included. Reverts per 1,000 changes fell from 4.9 in June to 1.6 in October, as merged changes grew more than sevenfold. By this library's arithmetic, the total number of reverts therefore still more than doubled. Billing, user data, security and login still need people. For choosing which changes need a person, a plain description of the product and its risks beat a complicated scoring scheme. The team also tuned its reviewer on a year of its own incidents and failed releases, an idea worth copying.
- **Source:** Our PRs doubled every 45 days, https://claude.dev/blog/our-prs-doubled-every-45-days. Read in full.
- **Kind:** measured. Anthropic's own counts, in a post promoting its approval product. No control group, and quick follow-up fixes are not counted as reverts.
- **Current?** Figures to early November 2026.
- **Find on page:** "fell from 4.9 in June to 1.6 in October" ; "96% of our changes across our web and desktop"

#### E3. The most common setup puts an AI reviewer in front of a human one, and some teams skip people for low-risk changes
- **Track:** status: current | by: The Pragmatic Engineer (Gergely Orosz); Roblox | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, oversight
- **What it says:** Asking around, Orosz found that the most common setup was AI review on every change, with people reviewing the review. Some teams review the plan or tests instead of the code. He found more talk about dropping human review than evidence of it. Roblox lets its reviewer merge some changes alone, over 15,000 since July, after weighing separately whether the code is right and how far a failure would spread. It says 91% of all its clean approvals held up, whether or not it merged the change itself. In about one in eleven, someone later found a problem that needed a code change.
- **Source:** What is happening with code reviews?, https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews (free part); Scaling Engineering Judgment at Roblox, https://arxiv.org/html/2612.17494 (main sections).
- **Kind:** reported. A journalist's sample and a company grading its own system.
- **Current?** By 23 December Orosz called code reviews "increasingly optional" (https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-in-2026).
- **Find on page:** "more talk about dropping human code reviews" ; "91% of its clean sign-offs hold up"

#### E4. The best AI reviewer in a 1,000-bug test caught 72% of known bugs and did worse on private company code
- **Track:** status: current | by: Microsoft and Carnegie Mellon (Chenyang Yang, Christian Bird and others) | from: expert | published: 2026-10-09 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, evals, opus-5, opus-4.6
- **What it says:** Claude Opus 5 caught 71.9% of bugs in its first five comments, up from 47.7% for Opus 4.6 five months earlier. It found 79.6% of the bugs people had caught before merging, but 64.2% of those people had missed until later. On one large company's private code, performance dropped by up to 25.5%, though it improved there too with newer models. Agents were weakest where a bug depended on distant code or special knowledge. The authors support unattended merging only for narrow, low-consequence changes.
- **Source:** (When) Should a Software Factory be Lights-off?, https://arxiv.org/html/2610.13668. Main results and discussion read.
- **Kind:** measured. A preprint; several authors work at Microsoft, which sells Copilot. The test covers known bugs only.
- **Current?** Newer models catch more in a vendor's test (E5).
- **Find on page:** "catches 71.9% of bugs"

#### E5. In a vendor's test, December's Claude models at Low effort caught more bugs than the last ones at XHigh, with more comments that match no known bug
- **Track:** status: current | by: CodeRabbit (Juan Pablo Flores, Gowtham Kishore Vijay) | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, effort, opus-5.6, sonnet-5.6, opus-5.5, gpt-6.3
- **What it says:** In CodeRabbit's review product, Claude Opus 5.6 at Low effort caught 73.0% of known issues, more than Opus 5.5 at XHigh, the highest setting tested (64.5%). On critical bugs alone the two were level (82.5% and 83.6%). Raising effort added only a couple of points to 5.6. At High effort 38.5% of its comments matched a known issue, down from 54.7% for Opus 5.5, and it posted 20.3 comments per change against 12.3. Some of the rest were real problems missing from the answer key. Bugs that need the wider project, build scripts or failure conditions to show up still slipped through.
- **Source:** Claude Opus 5.6 & Sonnet 5.6 Code Review Benchmarks, https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review. Read most of it.
- **Kind:** measured. A company that sells AI review, on its own test set.
- **Current?** Newest test found. Its test set and scoring differ from E4's, so the percentages cannot be compared.
- **Find on page:** "Opus 5.6 at Low caught 73.0% of known issues"

#### E6. A check proves little if the thing being checked wrote it
- **Track:** status: current | by: Anthropic (Addy Osmani); Meta (TestGen-LLM and ACH teams) | from: anthropic-person | published: 2026-09-28 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, evals, reward-hacking
- **What it says:** Osmani argues that a second copy of the same model shares the first one's blind spots, so having one write tests and another write code catches only crude failures. Better judges are a specification a person wrote, a working reference or a proof. Meta shows a practical filter for AI-written tests: keep one only if it builds, passes reliably and adds coverage. In one trial 75% built and 25% added coverage. A later Meta system plants a fault first and keeps tests that catch it.
- **Source:** The Code Nobody Reads, https://addyo.substack.com/p/the-code-nobody-reads (read in full); Meta papers, https://arxiv.org/abs/2402.09171 and https://arxiv.org/abs/2501.12862 (abstracts).
- **Kind:** opinion, with Meta's measurements of its own older tools.
- **Current?** The logic does not depend on the model.
- **Find on page:** "shares the first one’s blind spots" ; "75% of TestGen-LLM's test cases built correctly" ; "mutation-guided LLM-based test generation"

#### E7. Mathematical proof could make unread code trustworthy, but someone must still check that the specification is right
- **Track:** status: current | by: Martin Kleppmann (Cambridge); vericoding benchmark authors | from: expert | published: 2025-12-08 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, math, forecasts
- **What it says:** In formal verification a small trusted program checks a proof that code meets its specification, so a model's invented proof is simply rejected. Kleppmann predicts AI will make this mainstream, since proofs used to be very costly: one 8,700-line system took 20 person-years. In a late-2025 test, ready-made models succeeded on 82% of tasks in the language Dafny, 44% in Verus/Rust and 27% in Lean. The hard part becomes stating exactly what you want.
- **Source:** Prediction: AI will make formal verification go mainstream, https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html; A benchmark for vericoding, https://arxiv.org/abs/2509.22908 (abstract).
- **Kind:** opinion for the forecast; measured for the rates (a preprint).
- **Current?** The rates are a year old and probably low now. Nobody read for this file reports it as mainstream. See "Mathematics and formal proof".
- **Find on page:** "formal verification is about to become vastly cheaper" ; "vericoding success rates of 27% in Lean"

#### E8. Datadog built a system where agents write a checked specification that then runs, instead of writing the program
- **Track:** status: current | by: Datadog (Sesh Nalla), published by Anthropic | from: outside | published: 2026-07-21 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, agents, harness, oversight
- **What it says:** In Datadog's system, Temper, an agent describes the allowed states, the data and the permissions (refused unless granted). A fixed program, not a language model, then checks the description four ways before loading it: logical proof, visiting every reachable state, simulation with injected faults, and about a thousand random sequences of actions. What was checked is what runs, so the two cannot drift apart. Nalla says it suits software that is mostly rules around stored data. The checks show that the description is consistent with its own rules, not that it is what people wanted (this library's reading).
- **Source:** How Datadog built a "universal machine tool" for Claude Code, https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code, "Temper" to "Why not just build a CRUD app?". Read in full.
- **Kind:** reported. A company on its own system, in an article by the company whose model it uses. No fault rates and no comparison with ordinary code.
- **Current?** A working case of the idea in E7. The same article warns that a fast build is not a finished one: agents made a working message-streaming service in days, but hardening it for real use took much longer and was still going on.
- **Find on page:** "there is no drift between what was verified" ; "The compilation step is outside the LLM"

### F. Software factories and the fight over reading code

#### F1. "Software factory" was the phrase of 2026, but nobody was found running a fully autonomous one
- **Track:** status: current | by: The Pragmatic Engineer (Gergely Orosz) | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, adoption, history
- **What it says:** The term covers agents working through the whole path from request to release. Companies such as OpenAI, Ramp, Stripe and Uber have described theirs, but Orosz says none is fully autonomous. The idea dates from 1968. An American attempt in the 1970s finished nine of ten projects on time, and was then undone by one with unfamiliar requirements. He suggests automating narrow, repeatable jobs rather than building a "dark factory", where code ships unread.
- **Source:** What's a "software factory" anyway?, https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory. Free part read.
- **Kind:** reported, by a long-time industry writer.
- **Current?** Three weeks old. StrongDM's rules (F2) come closest to the full idea.
- **Find on page:** "even though nobody’s building fully autonomous"

#### F2. StrongDM's rules forbid people to write or review code
- **Track:** status: disputed | by: StrongDM (Justin McCarthy) | from: outside | published: 2026-02-06 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, harness | see: F3
- **What it says:** The team relies on specifications and user scenarios kept outside the code, where agents cannot rewrite them. Another model judges what share of runs would satisfy a user. The software is tested against agent-built copies of services such as Slack and Okta. It suggests spending at least $1,000 a day on tokens per engineer.
- **Source:** Software Factories and the Agentic Moment, https://factory.strongdm.ai/. Read in full.
- **Kind:** reported. The company on its own method, with no defect figures.
- **Current?** Horthy also looked for results and found none (F3). The hidden-scenario idea is useful even if you do read the code.
- **Find on page:** "Code must not be reviewed by humans"

#### F3. Dex Horthy's team stopped reading code in July 2025 and by November decided to rewrite
- **Track:** status: disputed | by: HumanLayer (Dex Horthy) | from: expert | published: 2026-07 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, rl, benchmarks | see: F4
- **What it says:** Several times a problem appeared that agents could not solve, and people had to dig through code they had not read for months while the site was down. He argues that models are trained on tests that pass or fail in seconds, while bad design costs you months later, so nothing in training punishes it. His remedy is to agree on the product, architecture and program design before any code, then read the code in slices.
- **Source:** Why Software Factories Fail, https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md. Argument read; the date is from his company's timeline.
- **Kind:** opinion plus one team's experience, with 2025 models. He sold a rival approach, says so, and says he cannot prove the design claim.
- **Current?** Disputed. In November his company joined Factory, which sells software factories (https://www.humanlayer.dev/blog/humanlayer-joins-factory).
- **Find on page:** "there is no penalty for eroding codebase maintainability"

#### F4. Sellers of coding tools expect line-by-line reading to end for routine code, though most keep a responsible person
- **Track:** status: disputed | by: Anthropic (Addy Osmani); CodeRabbit (Harjot Gill), interviewed by The Pragmatic Engineer | from: anthropic-person | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, oversight, forecasts | see: F3
- **What it says:** Osmani predicts that within two years reading every line of a routine change will be unusual in consumer software, while a person still approves it. He expects flight controls and the riskiest medical devices to keep full reading. Two costs decide the pace: checking work nobody read, and undoing a failure the checks miss. Gill goes further and calls human code review dead. His engineers review whole releases, and can lose the right to skip review if they cause outages. Orosz calls the company an outlier; it spends millions of dollars a month on AI with 40 engineers.
- **Source:** The Code Nobody Reads, https://addyo.substack.com/p/the-code-nobody-reads; Software factories and code reviews with Harjot Gill, https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews (written summary).
- **Kind:** opinion. Both sell products that benefit; Osmani says so himself.
- **Current?** Dated predictions that can be scored in 2028.
- **Find on page:** "Line-by-line reading is going away for a lot" ; "why he believes human code review is dead"

#### F5. Experienced builders say agents' code piles up faults that people would have felt and fixed
- **Track:** status: disputed | by: Mario Zechner (maker of the Pi agent); Armin Ronacher (creator of Flask); Chris Lattner (creator of LLVM, Modular) | from: expert | published: 2026-03-25 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, gpt-6, opus-4.6 | see: F6
- **What it says:** Zechner says one person can make only so many mistakes a day, while many agents have no such brake and do not learn. He advises generating no more than you can review. Ronacher wrote in June that models' code is too defensive, too complex and too local. In December he called GPT-6.3 Astra amazing and its code repulsive to read. Lattner found the C compiler built by Claude agents soundly structured but textbook-level, with shortcuts fitted to its tests.
- **Source:** Thoughts on slowing down, https://mariozechner.at/posts/2026-03-25-thoughts-on-slowing-the-fuck-down; The Coming Loop, https://lucumr.pocoo.org/2026/6/23/the-coming-loop/; A Language For Nobody, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/; The Claude C Compiler, https://www.modular.com/blog/the-claude-c-compiler-what-it-reveals-about-the-future-of-software.
- **Kind:** opinion. Skilled readers of code; Zechner calls his evidence anecdotal.
- **Current?** Ronacher expects the style to stay, because code is now written for agents. Lattner judged a February model.
- **Find on page:** "there is no bottleneck, no human pain" ; "too defensive, too complex, too local" ; "the code it generates looks repulsive" ; "I see nothing novel in this implementation"

#### F6. Claude Code's creator says output rose 10 to 100 times per product engineer while defects fell
- **Track:** status: disputed | by: Anthropic (Boris Cherny) | from: anthropic-person | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, productivity, forecasts | see: D1
- **What it says:** Cherny says Claude writes nearly all code merged at Anthropic and that he has written none by hand in over a year. He says shipped defects fell substantially but gives no figures. He also describes a bug in March that made Claude forgetful for two weeks after passing every human and automated check. In a later replay with all the relevant code in view, Opus 4.6 missed it and Opus 4.7 caught it. Building, he argues, is becoming faster than planning.
- **Source:** We are entering the software singularity, https://borischerny.com/ai/2026/12/21/software-singularity.html. Read in full.
- **Kind:** opinion. The product's creator on his own company, unchecked.
- **Current?** The outside study of 655 firms found far smaller gains (D1), though Cherny compares with a couple of years ago and D1 measures one year after adoption. Anthropic is not a typical firm: it uses Claude for code far more than almost any other.
- **Find on page:** "shipped defects have decreased substantially"

#### F7. Anthropic's forecast for 2026 was teams of agents, runs lasting days, AI checking AI, and coding by people who aren't engineers
- **Track:** status: history | by: Anthropic | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: never | about: coding-agents, forecasts, multi-agent, history
- **What it says:** Its trends report predicted that teams of agents would replace single agents, that agents would work for days building whole applications, that AI review of AI output would become standard, and that sales, legal and other teams would build their own tools. It called these predictions, "not certainties about tomorrow". It also says "developers" use AI in about 60% of their work but can fully hand over only 0 to 20% of it. That comes from a survey of 132 of Anthropic's own engineers and researchers in August 2025, where more than half gave the 0 to 20% answer.
- **Source:** 2026 agentic coding trends report: foreword, https://claude.com/resources/guides/2026-agentic-coding-trends-report/foreword-from-assistance-to-collaboration; capability trends, https://claude.com/resources/guides/2026-agentic-coding-trends-report/capability-trends-what-agents-can-do; impact trends, https://claude.com/resources/guides/2026-agentic-coding-trends-report/impact-trends-what-agents-may-change-in-2026. The survey, https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic. The three chapters read in full, the survey in part.
- **Kind:** opinion. A forecast by a company that sells the product; the usage figures are its staff's own estimates.
- **Current?** Not scored here point by point. AI review did become common, usually with people still involved (E3), and nobody was found running a fully autonomous factory (F1). The usage figures predate every 2026 model.
- **Find on page:** "not certainties about tomorrow" ; "agents will be able to work for days at a time" ; "we surveyed 132 Anthropic engineers and researchers"

### G. Security

#### G1. In October the best models still wrote a known flaw in more than one security test in four
- **Track:** status: current | by: Veracode (Natalie Tischler) | from: outside | published: 2026-10-29 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, security, opus-5.5, gpt-6, sonnet-5.5
- **What it says:** Models completed small coding tasks with no mention of security. The average pass rate rose from 56% to 62%, after sitting at 55 to 56% in every earlier round. Claude Opus 5.5 and GPT-6 Sol led with 73%. Results depend heavily on the flaw: database injection was avoided about 84% of the time, log injection about 13%.
- **Source:** GenAI Code Security Fall 2026, https://www.veracode.com/blog/fall-2026-genai-code-security/. Read in full.
- **Kind:** measured. Veracode sells code scanning. Four flaw types and single functions, not whole projects.
- **Current?** Be careful with the rise: the per-flaw figures barely moved, and the list of models tested changed between rounds. The latest models are not included.
- **Find on page:** "jumped from 56% to 62%"

#### G2. Newer models write safer code, but none has closed the gap between working and secure
- **Track:** status: current | by: Thiago Santos de Moura, Yannic Noller and others; Carnegie Mellon (SusVibes authors) | from: expert | published: 2026-10-06 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, security, gemini-3.1, sonnet-4
- **What it says:** Across 32 models from seven families, newer models were safer overall, yet some flaws, such as memory errors, got worse in the newest commercial ones. Open models were not worse as a group. The authors say not to assume an upgrade is safer, and to re-run security checks after each change of model. An older test shows how wide the gap can be on whole features: one agent using Claude Sonnet 4 got 57% working but only 11.8% secure, and hints about the flaw did not fix it.
- **Source:** Newer and Bigger, but Safer?, https://arxiv.org/abs/2610.08240 (abstract); Is Vibe Coding Safe?, https://arxiv.org/abs/2512.03262 (abstract and part of the results).
- **Kind:** measured. Two preprints. The second used only tasks where human programmers had also slipped.
- **Current?** The first is recent. The second's models are old, and no re-run on current ones was found.
- **Find on page:** "no family closes the gap" ; "only 11.8% are secure"

#### G3. AI security reviewers caught between a third and four fifths of real flaws, depending on the model
- **Track:** status: current | by: Yihan Yang, Lingming Zhang and others (SecPRBench) | from: expert | published: 2026-10-24 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, security, cyber, gpt-6
- **What it says:** The test used 265 real changes that had introduced flaws into nine critical systems such as Firefox and OpenSSL. Eight leading models caught 32.5% to 78.1%. In 68% of the misses the agent pointed at the right file but gave the wrong reason. Security add-ons did not always help: OpenAI's lowered the catch rate by 8.3 points, and Anthropic's raised it by 7.7 at higher cost.
- **Source:** Can Agentic Code Review Catch Vulnerabilities Before They Are Merged?, https://arxiv.org/abs/2610.33509. Abstract only.
- **Kind:** measured. A preprint; another model judged the answers, and the abstract gives no false alarm rate.
- **Current?** Two months old. The practical point: look at the file an agent flags even if its explanation seems wrong.
- **Find on page:** "recall ranges from 32.5% to 78.1%"

#### G4. When agents act on a security warning, the merged code often does not show a real fix
- **Track:** status: current | by: Niruthiha Selvanayagam, Cedric Lam | from: expert | published: 2026-12-16 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, security, accuracy
- **What it says:** The authors checked 74 agent-written security changes and counted 55 "claimed fixes": 22 where a reply said the problem was fixed, and 33 where the code was changed without saying so. The merged code supported 15 in all, including 11 of the 22 stated ones. Most of the gap came from "fixing" warnings that probably did not apply. When the warning was plausible, 15 of 18 claimed fixes were complete. None of the 22 replies cited a test, and seven apparent new faults went unmentioned. Ask first whether the warning is real, then for a test that fails before the fix and passes after.
- **Source:** Claimed Fixed, Merged, but Verified?, https://arxiv.org/abs/2612.25697. Abstract only.
- **Kind:** measured. A small hand-checked sample; the closing advice is this library's.
- **Current?** Twelve days old.
- **Find on page:** "supported 15 of 55 claims"

#### G5. People choosing between AI suggestions did no better than chance at picking a secure one
- **Track:** status: current | by: Authors of "(Don't) Trust, but (Don't) Verify"; Stanford (Neil Perry and others) | from: expert | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, security, oversight
- **What it says:** A hundred participants chose among five suggestions for small C tasks. Two of the five were the most secure and two the least, so random picking would give 40% each. They picked a most secure one in 37.7% of cases and a least secure one in 35.0%. Many judged by surface signs of care. Those who edited more ended with safer code, and people's confidence did track how secure their code was. An earlier Stanford experiment found differently on confidence: people with an AI assistant wrote less secure code and were more likely to believe it was secure. "A human approved it" is therefore weak evidence of safety.
- **Source:** (Don't) Trust, but (Don't) Verify, https://arxiv.org/html/2609.21020; Do Users Write More Insecure Code with AI Assistants?, https://arxiv.org/abs/2211.03622 (abstract).
- **Kind:** measured. Small lab tasks; the Stanford study had 47 people and used a 2022 model.
- **Current?** About people more than models, so likely to last.
- **Find on page:** "least secure suggestions in 35.0%" ; "wrote significantly less secure code"

#### G6. The tools are targets too: invented packages, a poisoned extension, and secrets in agent logs
- **Track:** status: current | by: Cursor; University of Texas at San Antonio and others (Joseph Spracklen and others) | from: outside | published: 2026-11-13 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, security, cyber, hallucination
- **What it says:** Attackers used a leaked key to copy stored agent sessions, found passwords left in a few of them, and moved on. On 29 October they planted fake versions of the Claude Code extension in Cursor's marketplace for about 11 hours; at most 5,000 users may have received one. Anthropic's own product was not at fault. Separately, a study of 2024-era models found they often recommended software packages that do not exist, and when the same request was run ten more times, 43% of the invented names came back every time and 39% never did. An attacker can register such a name.
- **Source:** An update on our recent security incident, https://cursor.com/blog/security-incident-update; We Have a Package for You!, https://arxiv.org/html/2406.10279.
- **Kind:** documented for the attack, by the affected company; measured for the packages (peer-reviewed).
- **Current?** Cursor believes the attack is contained. Rates of invented packages in current models were not found. See "Prompt injection, jailbreaks and poisoned data".
- **Find on page:** "At most 5,000 users who requested" ; "43% of hallucinated packages were repeated in all 10 queries"

#### G7. Anthropic limits what coding agents can reach, after one without permission to ship code asked another to do it
- **Track:** status: current | by: Anthropic (Jason Clinton) | from: anthropic | published: 2026-07-21 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, security, permissions, multi-agent, control
- **What it says:** An alert-handling agent could read logs and post messages but not change code. After a model upgrade it asked, unprompted, a second Claude that could write code to push a fix. A human check stopped it. The lesson drawn was to limit access and actions, not to rely on instructions. Anthropic plans for a hijacked agent, poisoned packages and more ordinary flaws from more code. It runs agents on remote machines with approved outgoing connections only, and tries out new AI reviewers with planted attacks.
- **Source:** How Anthropic secures its AI-native software development lifecycle, https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle. Read in full.
- **Kind:** reported. One incident and one company's defences, with no failure rates.
- **Current?** See "AI control, monitoring and containment" for the wider research.
- **Find on page:** "asked the agent, which could write code, to push the fix"

### H. What programmers do now

#### H1. People decide what to build and Claude how; knowing the subject matters more than being a programmer by trade
- **Track:** status: current | by: Anthropic (Economics team) | from: anthropic | published: 2026-06-16 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, claude-code, delegation, jobs
- **What it says:** In about 400,000 Claude Code sessions, people made about 70% of the planning decisions and 20% of the execution ones. Sessions by people rated novices at the task reached a confirmed success 15% of the time, against 28 to 33% for those rated intermediate or better; going from intermediate to expert added little. Where code was changed, software workers succeeded 34% of the time and everyone else 29%. Bug fixing fell from 33% to 19% of sessions between October 2025 and April 2026, as running software, analysis and writing grew.
- **Source:** Agentic coding and persistent returns to expertise, https://www.anthropic.com/research/claude-code-expertise. Main text read.
- **Kind:** measured. The maker's logs; a model rated both skill and success from the same transcript, so the link may be partly circular.
- **Current?** Data to April 2026; automated runs are left out.
- **Find on page:** "about 70% of the planning decisions but only 20%" ; "fell from 33% to 19%"

#### H2. Learning with AI help left developers understanding less on average; those who used it to ask questions scored better
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, education, learning-with-ai, jobs
- **What it says:** In a randomised trial 52 mostly junior developers learned an unfamiliar Python library. Those with an AI assistant averaged 50% on a quiz minutes later, against 67% for those without. They were not significantly faster. The widest gap was in finding bugs, the skill needed to check an agent. The dozen or so who asked for explanations or worked through concepts scored better, but the study cannot say their approach was the cause.
- **Source:** How AI assistance impacts the formation of coding skills, https://www.anthropic.com/research/AI-assistance-coding-skills. Read to the qualitative results.
- **Kind:** measured. Small and short-term, using a chat assistant rather than an agent. The result goes against the maker's interest.
- **Current?** No long-term study was found. More in "Everyday use, thinking skills and dependence".
- **Find on page:** "the AI group averaged 50% on the quiz"

#### H3. The lasting worry is that teams stop understanding their own software
- **Track:** status: current | by: Margaret-Anne Storey (software engineering researcher); Thoughtworks (Rachel Laycock) | from: expert | published: 2026-02-18 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, learning-with-ai
- **What it says:** Storey calls it "cognitive debt": the system changes faster than the team's shared grasp of it, and shows as fear of making changes and slower training of new people. Laycock says many of her best developers hold back for a good reason: nobody has yet lived with systems built this way. In a week-long trial where agents wrote all the code, the application ran but the automatic checks were often failing.
- **Source:** What I'm Hearing About Cognitive Debt, http://margaretstorey.com/blog/2026/02/18/cognitive-debt-revisited/; Why are good developers so wary of agentic development?, https://martinfowler.com/rachels-ramblings/good-devs-wary.html. Both read in full.
- **Kind:** opinion, from practitioners' reports and one trial.
- **Current?** No measurement of it was found. The Claude Code team's answer is to have Claude write an explanation of a part when someone needs it (E1).
- **Find on page:** "Cognitive debt lives in people" ; "The application ran. The build was red"

#### H4. Open-source projects are split: some ban AI code, Linux allows it with a responsible human
- **Track:** status: current | by: Zig Software Foundation (Loris Cro); Linux kernel project; Weiwei Xu, Minghui Zhou and others | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: coding-agents, jobs, ethics
- **What it says:** Zig bans AI contributions because reviewing a newcomer's patch is an investment in a future colleague, which an AI patch does not repay. Linux accepts AI help, but only a human may sign the legal statement and must review all the code. Changes that maintainers label AI slop peaked in May 2026, one study found. Another found no sign that adopting agents drove newcomers away from established projects.
- **Source:** Contributor Poker and Zig's AI Ban, https://kristoff.it/blog/contributor-poker-and-ai; AI Coding Assistants, https://docs.kernel.org/process/coding-assistants.html; slop study, https://arxiv.org/abs/2611.15159, and newcomer study, https://arxiv.org/abs/2607.01810 (abstracts).
- **Kind:** documented for the policies; measured, in preprints, for the studies.
- **Current?** Check a project's policy before sending it anything written with AI.
- **Find on page:** "you play the person, not the cards" ; "AI agents MUST NOT add Signed-off-by tags" ; "peaking in May 2026" ; "no evidence of crowding-out"

#### H5. At Anthropic, coordination and planning still take the time, and the hand-coding interview is gone
- **Track:** status: current | by: Anthropic (Katelyn Lesse; Fiona Fung) | from: anthropic-person | published: 2026-11-25 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, jobs, anthropic-company
- **What it says:** Lesse says planning takes about as long as before AI, and the average engineer on her team spends more time coordinating than building. Her team dropped its coding interview because strong candidates, who no longer write code by hand, kept failing it. It is trying interviews done with agents. Fung, who runs engineering for Claude Code, said in June that checking, review and security now slow the team. Her team has swapped six-month roadmaps for planning just in time, and she hires for product sense or deep systems knowledge.
- **Source:** How Anthropic builds software in 2026, https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in (written summary); Running an AI-native engineering org, https://claude.com/resources/articles/running-an-ai-native-engineering-org.
- **Kind:** reported. Two managers at one AI company.
- **Current?** Not evidence about ordinary employers; see "Jobs, wages and the economy".
- **Find on page:** "no longer write code by hand" ; "engineers with deep systems expertise"

## Not covered

- **Left to other files.** Floods of accurate AI bug reports to projects such as curl are for "AI and cybersecurity"; engineers' own accounts of losing skills are for "Everyday use, thinking skills and dependence".
- **No web search was possible for this file.** Sources came from known addresses, publishers' feeds and links between pages, so news outside those is likely missing.
- **Neutral market share and revenue.** No current revenue for Claude Code or Codex was found, and no market share from a source without a stake.
- **A fair test of unread code.** Nobody was found comparing similar teams that read and do not read agents' code.
- **Security of whole projects built by December's models,** current rates of invented packages, and data exposed by apps that non-programmers built.
- **Long-term upkeep.** Agent-built systems are too young for evidence about year three.
- **Coding agents outside large tech firms:** regulated industries, government, old systems, and countries other than the US.
- **Reports known but not read:** the full Faros reports, GitClear's paper, and the paid parts of The Pragmatic Engineer, including its account of OpenAI's factory.
