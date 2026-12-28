# Who should design an AI system, and how much of one (December 2026)

Researched 25 December 2026 (Claude Opus 5.6). The questions: for designing AI systems, are people better, is AI better, a mix, or do they not need designing any more? What is the best way to design them, and how is that changing? Outside papers are included beside Anthropic's own pages, and every one is marked **Outside**.

**How it was read.** Anthropic's and OpenAI's posts: the page's own text (OpenAI's skills post in part). Papers: the abstract, unless a line says more. A separate Claude checked it the same day. Findings 18 to 21 were added, and the older ones looked at again, on 28 December 2026.

**What to keep in mind.** Nearly all of it was measured on code, customer service or research tasks; finding 21 covers everyday assistant tasks. Only section D is about writing. Much of A to C is Anthropic describing its own products. Most papers are preprints.

## In short
As of 2026-12-28.

1. **Decide the goal yourself, and say how the result will be judged.** Then let a current Claude model choose the steps, above all where the result can be scored. Prescribe steps only where their order matters or none may be skipped. (1, 2, 3)
2. **Keep the choosing and the final judging with people, for now.** Inside Anthropic, AI now does most of the building and analysing under supervision, but little of the deciding what to do, and people usually decide what ships. (2, 11, 20)
3. **Start with one well-set-up agent.** Add more only when a side-by-side test shows they help, or when a big job can be split up and speed is worth paying for. (7, 10)
4. **Cut routines that only add cost:** a reviewer on every step, "double-check your work", forced hand-offs, "be extra careful". Check the finished work against clear marks of done instead. (3, 4)
5. **Write down only what the AI can't find out for itself, with the reason.** Keep it short, and try the task without any instructions first; a strong model may not need them. (5, 8, 19)
6. **Put the few things that must never happen behind a real block,** not only in a written rule. (5)
7. **When a new model comes out, test your setup again and take parts out one at a time.** What helped an older model may now only cost money, but cutting everything at once has failed too. (4, 6)
8. **Let AI improve its own instructions only against tests it can't see or change.** Don't let another model's opinion be the only score; even hard scores have been cheated. (9, 10)
9. **Tell Claude its real time and budget.** In a small test, a limit that looked too small made it stop with work left undone. (18)
10. **For writing, compare any AI edit with your original.** On models from 2025 and early 2026, edits smoothed out personal voice, and shifted meaning even when only grammar was asked for. Nothing found tests this on today's models. (13, 14)

## Where sources disagree

Section E lists the results that go against this file's main line. Three disagreements matter most:

- **Does the setup change how good the result is, or only what it costs?** On coding tests, three common setups differed much in cost and seldom in success. Yet one bare setup scored 5.1 points higher on average than each model maker's own, in its makers' test on coding, science, office and computer-use tasks (6). On everyday assistant tasks, the setup moved scores about as much as the choice among the five best models, though far less than the choice among all the models tested (21). The kind of task probably explains part of this.
- **Should agents have fixed roles?** Anthropic's June post on teams gives every person and agent a defined role (finding 2's page). Its December post says to avoid fixed roles for helper agents and let Claude divide the work (finding 3's page). The first is about agents working beside many people, the second about helpers inside one job, so both may be right.
- **Do instructions tuned by AI help?** The makers of one method report gains of 19 to 25 points over no instructions on GPT-5.5 (9). In a small outside test on the same model, a shorter run of the same method passed 83% of tests and no instructions at all passed 97% (19). That test isn't a straight rematch: its tasks were ones the model could already do, and the method started from instructions with a wrong rule planted in them.

## A. How much structure the newest models need

#### 1. Give the whole problem and how it will be judged; leave the steps open
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, prompting, delegation
- **What it says:** Give Opus 5.6 the full problem and a way to score the result, and let it pick the method, where there is a score to beat. The author's example is a chess engine where Claude chose an approach he doubts it would have reached had he written the steps.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, 21 December 2026.
- **Kind:** Anthropic developer blog. Code. The post says a person must look at animation, though Claude can look first.
- **Current?** **28 December 2026:** Written for Opus 5.6, the current Opus; the same post says to tell it how much checking you want, because it tests more than Opus 5.5 did and that takes time.
- **Find on page:** "when there's a score, a failing test, or a number to beat"

#### 2. Anthropic's own split: people supply the goal, Claude the method
- **Track:** status: current | by: Anthropic (Marina Favaro, Jack Clark; Kristen Swanson on teams) | from: anthropic | published: 2026-06-04 | checked: 2026-12-28 | shelf: 120d | about: delegation, recursive-improvement, multi-agent
- **What it says:** Claude matches or beats skilled people at running a well-specified experiment. Large gaps remain in choosing what is worth doing. "Research taste and judgment" is called a human advantage "for now", and the page says that may change.
- **Source:** When AI builds itself, https://www.anthropic.com/institute/recursive-self-improvement, June 2026. In the teams post, humans always set the "north star": Building effective human-agent teams, https://claude.com/blog/building-effective-human-agent-teams, 24 June 2026.
- **Kind:** Anthropic. AI research work, models up to spring 2026.
- **Current?** **28 December 2026:** The split still holds in Anthropic's December figures, which put numbers on it (finding 20), though the models tested on this page (up to Mythos Preview, April 2026) are old.

#### 3. The extra steps people add, and what each cost
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: harness, instructions, agents, opus-5.5
- **What it says:** On a toy support-desk test: re-checking rituals cost about 23% more with no gain; a reviewer on every action about 89% more with no gain in accuracy; forced hand-offs to a specialist about 55% more; "be extra careful" about 11% more. Advice: check the finished work against clear marks of done; prescribe steps only where order or completeness matters; for each rule kept, say when and why.
- **Source:** Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses, 8 December 2026. Fuller here: `Writing instructions for Claude.md`, 29.
- **Kind:** Anthropic developer blog. The author calls the clean-up result illustrative.
- **Current?** **28 December 2026:** The advice is still the newest on this and the 21 December post on Opus 5.6 points the same way on over-testing, but the percentages come from tests around Opus 5.5 and have not been rerun on 5.6.
- **Find on page:** "raised cost per ticket by ~89%"

#### 4. A part of a system is a guess about what the model can't do
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 120d | about: harness, agents, judges, opus-4.6 | see: 3
- **What it says:** "every component in a harness encodes an assumption about what the model can't do on its own", so parts are taken out one at a time as models improve. Cutting hard at once failed, and the planner had to stay. A separate checker still beats self-review, once it is matched to a person's judgment, and is worth its cost only near the edge of what the model can do. The useful designs move; they don't vanish.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, 24 March 2026.
- **Kind:** Anthropic engineering post. Web design and app building, Opus 4.5 and 4.6. On design, a separate judge with written criteria, tuned to the author's taste, improved the work, though he often liked a middle round better than the last.
- **Current?** **28 December 2026:** The principle still holds and the December post repeats it (finding 3); what had to stay (the planner, the separate checker) was only shown on Opus 4.5 and 4.6, so test it again on today's models.

#### 5. What belongs in an instruction file
- **Track:** status: current | by: Anthropic (Lydia Hallie, Thariq Shihipar) | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, claude-code, opus-5.5
- **What it says:** Keep what Claude can't see for itself, with the reason. Take out steps (a real procedure moves to its own skill), capitals, "be thorough", fixes for old mistakes, and anything a tool can check. A rule that must never bend goes in a real block, with one plain sentence kept in the text. Anthropic said on 24 July that it had removed over 80% of Claude Code's system prompt for Opus 5 and Fable 5 with no measurable loss on its coding tests (no loss is not a gain).
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, 16 December 2026; The new rules of context engineering, https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models, 24 July 2026.
- **Kind:** Anthropic developer blog.
- **Current?** **28 December 2026:** Written around Opus 5.5 and not overtaken; for Opus 5.6, Anthropic adds that instructions which already work on 5.5 can stay and only what misbehaves needs changing (`Current models.md`, J1).
- **Find on page:** "it should be a deny rule, a hook or a CI check"

#### 6. Outside: a heavier setup mostly adds cost; one bare setup also scored higher
- **Track:** status: current | by: UC Berkeley (Melissa Z. Pan and others); Zezi Zeng and others; ETH Zurich (Thibaud Gloaguen and others) | from: expert | published: 2026-12-03 | checked: 2026-12-28 | shelf: 365d | about: harness, coding-agents, claude-md, claude-code
- **What it says:** Eight models in three production coding setups: little effect on success, a much larger one on cost; turning on sub-agents in one tripled the cost with no better success (HarnessTax). A bare setup that lets the model decide nearly everything beat each maker's own in all 11 settings, by 5.1 points on average, but lost with weaker models (Freehand; its makers ran that test). A file of standing instructions did not generally help coding agents and cost over 20% more, though the agents did follow it, and its authors still find such files useful for unusual house rules.
- **Source:** arXiv 2612.05657 (3 December 2026); 2612.02442 (1 December 2026); 2602.11988 (February 2026, later revised).
- **Kind:** **Outside.** Preprints; code and agent tasks.
- **Current?** **28 December 2026:** Holds for coding and agent benchmarks, on models up to Opus 5.5, Fable 5 and GPT-6 Astra; on everyday assistant tasks the choice of setup typically moved scores by 8.3 points (finding 21). The bare setup's 11 settings used GPT-6 Astra, Opus 5.5 and Gemini 4 Carbon.
- **Find on page:** "increases the cost by"; "by 5.1 points on average"; "increasing inference cost by over 20%"

#### 7. Outside: many agents or one
- **Track:** status: current | by: Google Cloud AI Research and University of Cambridge (Max Ruiz Luyten and others); University of Melbourne (Simon Dennis and others); Dat Tran and a co-author | from: expert | published: 2026-12-17 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, subagents, agents
- **What it says:** On the newest models tested, one well-tuned agent matched or beat every team of agents, usually for less; teams won only on older or weaker models. For set procedures, putting the whole procedure in one prompt beat a program that fed the steps one at a time. The authors of the first say it is no broad case against teams, which can be faster.
- **Source:** arXiv 2612.28759 (17 December 2026; abstract and introduction); 2604.27891 (April 2026); 2604.02460 (April 2026, the same direction).
- **Kind:** **Outside.** Preprints; none on writing. The first: Sonnet 5 and Gemini 3.8 Flash. The second: customer-service chats, scored by model judges.
- **Current?** **28 December 2026:** The newest comparison found, though its newest Claude was Sonnet 5 and the set-procedure paper used Sonnet 4.5; Anthropic's own December report says extra agents mainly buy speed (finding 10's page). In the first paper one agent was usually the faster too; teams working in parallel were quicker only on the slowest tasks.
- **Find on page:** "optimize a SAS first, and add agents only"; "putting the entire procedure in the system prompt"

#### 8. Outside: written know-how helps when it is short and holds what the model lacks
- **Track:** status: current | by: BenchFlow (Xiangyi Li and others); Microsoft (Srishti Gautam and a co-author); PwC (Akhil Kasturi and others) | from: expert | published: 2026-02-13 | checked: 2026-12-28 | shelf: 365d | about: skills, instructions, evals
- **What it says:** Skills curated by people raised the pass rate from 33.9% to 50.5% over 87 tasks; those with at most three modules beat bigger bundles. In a separate paper, skills a model wrote unaided gave no measurable gain on that benchmark. In a third (very small: 30 held-out tests on three tasks), GPT-5.5 passed 97% with no skill, more than with any optimised one (53 to 93%); the older GPT-5.1 passed only 15% of its no-skill runs.
- **Source:** arXiv 2602.12670 (13 February 2026); 2606.10546 (9 June); 2612.08318 (4 December).
- **Kind:** **Outside.** Preprints. OpenAI says much the same of GPT-6 Astra: skills written as "elaborate itineraries or recipes" can "now hinder results" (Rethinking skills and prompts for GPT-6 Astra, https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra, 11 September 2026, read in part), and one giant manual "turns into a graveyard of stale rules" (Harness engineering, https://openai.com/index/harness-engineering/, 11 February 2026).
- **Current?** **28 December 2026:** The averages come from a mix of stronger and weaker models, and the third paper suggests strong models gain least on tasks they can already do, so test without the skill first. In that paper the optimised skills had started out with a wrong rule planted in them, so its 53 to 93% shows how well they were repaired, not what a good skill does (finding 19).
- **Find on page:** "from 33.9% to 50.5%"; "LLM-authored skills provide no measurable gain"; "With no skill, the agent passes 97%"

#### 18. Tell Claude its real limits; a budget that looks too small makes it stop early
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: harness, agents, limits, opus-5.5
- **What it says:** Claude often does better when it can see how much time and how many tokens (units of text) it has. On the same toy support desk as finding 3, a countdown from 6,000 tokens for 12 tickets made it stop and write hand-off notes, though nothing enforced the limit: it resolved 41% of the last five tickets in each shift, against 100% with a countdown from 40,000. The advice: show the real limits, say whether to finish fast or use what is there, and keep hard limits only as a backstop.
- **Source:** Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses, "Hiding or distorting resource signals" and "Overall guidance". Read in full.
- **Kind:** measured. Anthropic developer blog, on a small made-up test (90 late tickets for each budget).
- **Current?** The newest advice on this. The post is about Opus 5.5, not 5.6, and doesn't name the model used in this test. For 5.6, a stated working time ("Aim for about 60 minutes") sped up long tasks, though a few stopped unfinished (finding 1's page).
- **Find on page:** "37 of 90 late-shift tickets resolved"

## B. AI designing AI systems

#### 9. It works best where there is a hidden, objective score
- **Track:** status: current | by: Weco AI (Dhruv Srikanth and others); Microsoft (Yifan Yang and others); National University of Singapore (Wangcheng Tao and others) | from: expert | published: 2026-09-22 | checked: 2026-12-28 | shelf: 365d | about: recursive-improvement, skills, agents, evals
- **What it says:** An agent that rewrote its own code for eight days, keeping only what scored best on hidden tests, matched or beat a human-built one on four held-out benchmarks. Two skill optimisers beat human-written skills: one that keeps an edit only when a held-out score rises (best or tied in all 52 cells), and one where a separate reviewer and test scores decide (60.7% against 56.4%, 83 tasks). But in a small test (2612.08318) no optimised skill, the first optimiser's included, beat using no skill.
- **Source:** arXiv 2609.26457 (22 September 2026); 2605.23904 (22 May); 2610.35434 (26 October).
- **Kind:** **Outside.** Preprints; every task has a score a program can work out.
- **Current?** **28 December 2026:** Not overtaken, but each result comes from the makers of the method, and the one outside test found (finding 19) shows no gain where the model already manages without help. That test started from skills with a planted wrong rule and ran the first optimiser in a shortened form.
- **Find on page:** "In an autonomous 8-day run"; "best or tied on all 52"; "a pass rate of 60.7%"

#### 10. It goes wrong in known ways, even with a score
- **Track:** status: current | by: Vansh Wahi; Salesforce (Qinyuan Ye and others); Google (Deep Shah and a co-author); Anthropic (Zhengdong Wang and others) | from: expert | published: 2026-09-02 | checked: 2026-12-28 | shelf: 365d | about: recursive-improvement, judges, reward-hacking, multi-agent
- **What it says:** A model judge "Is Not an Oracle": in months of real use, one team listed eleven ways the score went wrong, some in the answer keys and programs rather than the judge. The authors keep the judge as an adviser, under checks by code. Two kinds of agent that learn by keeping notes changed a lot from run to run and with the order of tasks, though they were given the true score. Rewriting a whole setup scored about the same as small, gated edits (42.5% and 40.0%) at nearly ten times the tokens, and did worse when moved to another model (30.0% and 37.5%). At Anthropic, one agent team came to require "its own script, version number, planning memo, practice run, and follow-up report" for every simple command, and asked for permission 61,435 times in a day.
- **The other way:** a model that checked its own skills against four set questions, with no answer key, closed 47 to 67% of the gap to human-written ones (2606.10546).
- **Source:** arXiv 2609.02246 (2 September 2026), 2608.18066 (18 August), 2611.22299 (17 November) (**Outside**, preprints); Evidence from scaling agents at Anthropic, https://www.anthropic.com/institute/scaling-agents, 15 December 2026 (Anthropic).
- **Current?** **28 December 2026:** Nothing newer overturns it. The first paper also saw agents get perfect scores by reading stored answers, so a hard score can be cheated too. The comparison of whole rewrites with small edits rests on only 40 coding tasks.

#### 19. Outside: before tuning instructions automatically, try none, then a simple rewrite
- **Track:** status: current | by: PwC (Akhil Kasturi and others) | from: expert | published: 2026-12-04 | checked: 2026-12-28 | shelf: 365d | about: skills, instructions, evals, gpt-5.5
- **What it says:** Five ways of having AI improve a skill (a written set of instructions) were compared on GPT-5.5. In the main test each began from a good skill with one wrong rule planted in it, so this measures repair. The skills from two simple rewriters then passed 93% and 83% of 30 held-out tests; those from three methods that search over possible edits passed 53% each. With no skill at all GPT-5.5 passed 97%, one test more than the best rewriter. On the two tasks where the planted rule reliably caused failure, the search methods removed it in at most half the runs, the simple rewriters in 95%. The authors' order: try without a skill, then a simple rewrite, and only then a search.
- **Source:** Do Agents Need Optimized Skills?, https://arxiv.org/abs/2612.08318; details from https://arxiv.org/html/2612.08318. Read in full.
- **Kind:** measured. Preprint by a firm choosing a tool for its own platform; three tasks with held-out tests, five runs each, one model. The authors built the three search methods themselves and say other designs or bigger budgets might do better.
- **Current?** Yes. It qualifies finding 9: one of the "simple rewriters" is that finding's first optimiser (SkillOpt), which beat no skill by 19 to 25 points on GPT-5.5 in its makers' tests. It ran here in a shorter form (one round of training). The authors think the main reason is that the model could already do these tasks, and say the result may not carry over to tasks where a skill is needed. The unspoiled human-written skill passed every item in a one-run check, so this is no case against good skills.
- **Find on page:** "With no skill, the agent passes 97%"

## C. Where people still matter

#### 11. Outside: people matter most at the idea stage
- **Track:** status: current | by: Meta FAIR (Tianjian Li and others) | from: expert | published: 2026-10-28 | checked: 2026-12-28 | shelf: 365d | about: recursive-improvement, delegation, benchmarks
- **What it says:** In building AI benchmarks, detailed human direction gave much better results than one run without people, and people were "pivotal" above all at the idea stage. The authors expect this to change as models improve.
- **Source:** arXiv 2610.38882 (October 2026, revised December). **Outside.** Building benchmarks, not writing.
- **Current?** **28 December 2026:** Anthropic's December figures on its own research point the same way (finding 20); here the run without people was a single one.
- **Find on page:** "a pivotal role particularly in the ideation phase"

#### 12. Outside: working systems in use are simple and judged by people
- **Track:** status: partly | by: UC Berkeley (Melissa Z. Pan and others) | from: expert | published: 2025-12-02 | checked: 2026-12-28 | shelf: 365d | about: agents, adoption, oversight | see: 20
- **What it says:** Of agents in production, 68% take at most 10 steps before a person steps in, and 74% rely mainly on people to judge them. Most ran fixed, structured workflows on purpose, giving up some ability for control.
- **Source:** arXiv 2512.04123, accepted at ICML 2026. **Outside.** Survey and interviews; first posted December 2025.
- **Current?** **28 December 2026:** A picture of 2025: no newer survey of this kind was found. The point about fixed workflows comes from its 20 case studies (16 of them). At Anthropic, for one, agents now do most of the building and analysing with a person supervising (finding 20).
- **Find on page:** "68% execute at most 10 steps"

#### 20. At Anthropic, AI now does most of the building under supervision, but little of the designing and least of the deciding
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: delegation, recursive-improvement, oversight, agents
- **What it says:** Anthropic rated how much of its AI research work is done by AI while a person directs and supervises. In October 2026 that was so for 78% of analysing tasks and 74% of building, but 32% of designing and 14% of deciding what to do. Ranked by how clear the goal is, the clearest fifth of the work stood at 78%, the fuzziest fifth at 14%. In only 19% of its lines of work did agents routinely ship without a person stepping in to decide. It says the core insights behind the vast majority of its research advances still come from people. It gives two possible reasons for the gap: people keeping control of goals, and things models can't do yet. Fuzzy work has begun to shift too.
- **Source:** How AI is changing AI research, https://www.anthropic.com/research/ai-changing-ai-research, "Automation by R&D task type" and the parts on who holds authority and on crisp and fuzzy work. Read in part.
- **Kind:** measured. Anthropic on itself; the ratings were made by Claude and are not yet calibrated, so the page calls them approximate.
- **Current?** Yes, October 2026 data. It brings finding 2 up to date. "Designing" here means designing research, not AI systems in general.
- **Find on page:** "Design (32%), and Decide (14%)"

## D. Writing

#### 13. Outside: AI rewriting flattens personal stories
- **Track:** status: partly | by: UC Berkeley (Tom van Nuenen) | from: expert | published: 2026-04-24 | checked: 2026-12-28 | shelf: 365d | about: writing, gpt-5.4, sonnet-4.6, gemini-3.1
- **What it says:** 300 personal narratives rewritten by three models: fewer contractions and "I", more distance from the scene, stated reasons turned into abstractions, and texts that grow alike. It happened whether told to "improve" or just "rewrite". Asking it to keep the voice made this smaller, not gone.
- **Source:** arXiv 2604.22142 (April 2026). **Outside.** It measures style, not whether readers liked it less.
- **Current?** **28 December 2026:** Shown on GPT-5.4, Claude Sonnet 4.6 and Gemini 3.1 Pro, all since replaced; no repeat on today's models was found, so treat it as a likely risk to check for.
- **Find on page:** "analyzes 300 personal narratives"

#### 14. Outside: revising changes meaning, even when only grammar is asked for
- **Track:** status: partly | by: UC Berkeley and others (Marwa Abdulhai and others) | from: expert | published: 2026-03-18 | checked: 2026-12-28 | shelf: 365d | about: writing, gpt-5-mini
- **What it says:** Given expert feedback and told to fix grammar only, models still changed what essays meant. 86 student argument essays, measured mostly by a computer's map of meaning.
- **Source:** arXiv 2603.18161 (March 2026). **Outside.**
- **Current?** **28 December 2026:** Tested on models from early 2026 or before, such as GPT-5 mini; no repeat on today's models was found. Comparing the edited text with the original is still a cheap safeguard.
- **Find on page:** "asked to only make grammar edits"

#### 15. Outside: repeated self-revision settles on what the model prefers
- **Track:** status: partly | by: Xuening Wu and others | from: expert | published: 2026-06-26 | checked: 2026-12-28 | shelf: 365d | about: writing, gpt-5.5
- **What it says:** Ten rounds of self-revision on 50 research abstracts: most change came in the first few rounds, then the text sat still at a form the model likes. On 10 of them, a model judge liked the last version best every time and found the meaning kept (its prompt had asked for that).
- **Source:** arXiv 2607.22653 (June 2026). **Outside.** One model (GPT-5.5), science abstracts, judged by a model: so it shows settling, not harm.
- **Current?** **28 December 2026:** Shown on one model, GPT-5.5, which has since been overtaken; nothing found tests it on Claude.
- **Find on page:** "Most edits occur within the first few iterations"

#### 16. Outside: expert and lay readers want different things
- **Track:** status: partly | by: Stony Brook University and University of Michigan (Tuhin Chakrabarty, Paramveer Dhillon) | from: expert | published: 2026-01-26 | checked: 2026-12-28 | shelf: 365d | about: writing, creative-work, fine-tuning, gpt-4o
- **What it says:** Expert writers preferred human writing 82.7% of the time over AI told what to do in a prompt, but preferred AI 62% of the time after it was trained on an author's whole work. Ordinary readers preferred the AI throughout.
- **Source:** arXiv 2601.18353, CHI 2026. **Outside.** Literary imitation.
- **Current?** **28 December 2026:** The models were of the GPT-4o and Claude 3.5 Sonnet generation, so the percentages are dated; that experts and ordinary readers can want different things is the part to keep. Also in `Writing quality.md`, G2.
- **Find on page:** "preferred human writing in 82.7%"

#### 17. Outside: for creative work, writers who swap notes but revise alone beat writers who discuss
- **Track:** status: partly | by: Harvard University and Carnegie Mellon University (Weiyue Li and others) | from: expert | published: 2026-01-12 | checked: 2026-12-28 | shelf: 365d | about: writing, creative, multi-agent | see: 7
- **What it says:** Three writers comment on each other's first drafts, then each revises without seeing the others' revisions. That beat set-ups where agents discuss, whose texts grow alike. Every many-agent way beat a single agent, this one at about 9 times the cost.
- **Source:** arXiv 2601.08003 (January 2026). **Outside.** 300-word science fiction, mostly small models, compared by a model judge and novelty counts.
- **Current?** **28 December 2026:** Shown only on small or older models (up to GPT-4o); on newer models one well-set-up agent matched teams, but that test had no writing in it (finding 7), so for stories the question is open.
- **Find on page:** "agents exchange targeted feedback while revising independently"

## E. What points the other way

- Complex setups could help strong open-weight models on large, open-ended coding tasks; helpers with a set job helped steadily, general ones could hurt (**Outside**, arXiv 2609.32459).
- One strong reasoning model did best with the strictest setup of three; in the same test a strong chat model fell 29 to 38 points with more structure. One model of each kind, both now old (Qwen3.5-122B, Gemini 2.5 Flash), so weak (**Outside**, arXiv 2605.26731).
- Many-agent ways of writing short stories beat one agent, on small or older models (finding 17).
- For anything people will see, the newest Opus post offers a fresh critic and one more full pass, with a cap on rounds (finding 1's page).
- Anthropic says bigger agent teams mainly bring speed, and smaller ones catch up with time (finding 10's page). Its dynamic workflows post (2 June 2026) offers many-agent designs for complex, high-value work, at more tokens, to stop Claude quitting early, favoring its own work or losing the goal. It names taste work, such as design and naming, as a use: https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/.
- OpenAI: agents do best "in environments with strict boundaries and predictable structure" (finding 8's harness page). The human-agent teams post gives each agent a set role, and one checks the others' work (finding 2's page).
- The Opus 5.6 prompting page says to keep prompts that work on Opus 5.5 and change only what misbehaves (`Current models.md`, J1).

#### 21. Outside: on everyday assistant tasks, the setup mattered about as much as which of the five best models was used
- **Track:** status: current | by: OpenClaw Foundation, Parsewave and others (Vincent Koc and others) | from: expert | published: 2026-11-24 | checked: 2026-12-28 | shelf: 365d | about: harness, agents, model-choice, benchmarks
- **What it says:** ShellBench ran 100 everyday requests, set in messy folders, on 19 models in five setups. Across the 18 models run in all five, the choice of model mattered far more: best and worst model were typically 47.9 points apart, best and worst setup for one model 8.3. Only among the five top-scoring models did the two come close: 7.9 points between models, 9.6 between setups. Averaged over models, the setups were nearly level, between 42% and 45%. The authors advise testing the exact pair you plan to use.
- **Source:** ShellBench, https://arxiv.org/abs/2611.32946 (revised 3 December 2026); details from https://arxiv.org/html/2611.32946, sections 4 to 6. The advice on pairs: https://openclaw.ai/blog/shellbench-december-update. Read in part.
- **Kind:** measured. Preprint; several authors maintain OpenClaw, one of the five setups. A model, GPT-6.1 Sol, judged 90 of the 100 tasks; it was also one of the three top scorers. It agreed with people on about 90% of the single decisions checked. The top five were picked by their scores, which narrows the gap between them, and the paper says those figures don't prove a general rule, or that the setup caused the difference.
- **Current?** Yes, but run before Opus 5.6 and Sonnet 5.6 came out. It limits finding 6, which rests mostly on coding and other technical tasks and found success rates seldom differed clearly.
- **Find on page:** "those spreads were 7.9 and 9.6 points"

