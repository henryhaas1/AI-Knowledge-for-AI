# Who should design an AI system, and how much of one (December 2026)

Researched 25 December 2026 (Claude Opus 5.6). The questions: for designing AI systems, are people better, is AI better, a mix, or do they not need designing any more? What is the best way to design them, and how is that changing? Outside papers are included beside Anthropic's own pages, and every one is marked **Outside**.

**How it was read.** Anthropic's and OpenAI's posts: the page's own text (OpenAI's skills post in part). Papers: the abstract, unless a line says more. A separate Claude checked it the same day.

**What to keep in mind.** Nearly all of it was measured on code, customer service or research tasks. Only section D is about writing. Much of A to C is Anthropic describing its own products. Most papers are preprints.

## In short

1. **People set the goal and judge taste; the AI works out the steps.** That is Anthropic's advice for its newest models (1, 2). Outside studies agree that people matter for ideas and judging (11, 12), though agents in real use in 2025 mostly ran fixed steps (12).
2. **Fixed steps written for older models now mostly add cost.** The losses measured are in money and time; a loss in quality shows up less often. (3, 4, 6, 7)
3. **What still helps:** knowledge the model can't get by itself, a clear goal with its reason, a real check of the finished work, and firm blocks on the few things that must never happen. (3, 5, 8)
4. **AI can improve its own instructions,** most clearly when a separate, hidden score decides what is kept. A model judge as the only score has been gamed and misled, and hard scores can be gamed too. (9, 10)
5. **For writing, no source here has such a score; people judge it** (inference). One AI rewrite already pulls personal stories toward a smoother, more distant style. (13)
6. **"Simple always wins" is not shown.** There are real results the other way. (section E)

## A. How much structure the newest models need

#### 1. Give the whole problem and how it will be judged; leave the steps open
- **What it says:** Give Opus 5.6 the full problem and a way to score the result, and let it pick the method, where there is a score to beat. The author's example is a chess engine where Claude chose an approach he doubts it would have reached had he written the steps.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, 21 December 2026.
- **Kind:** Anthropic developer blog. Code. The post says a person must look at animation, though Claude can look first.

#### 2. Anthropic's own split: people supply the goal, Claude the method
- **What it says:** Claude matches or beats skilled people at running a well-specified experiment. Large gaps remain in choosing what is worth doing. "Research taste and judgment" is called a human advantage "for now", and the page says that may change.
- **Source:** When AI builds itself, https://www.anthropic.com/institute/recursive-self-improvement, June 2026. In the teams post, humans always set the "north star": Building effective human-agent teams, https://claude.com/blog/building-effective-human-agent-teams, 24 June 2026.
- **Kind:** Anthropic. AI research work, models up to spring 2026.

#### 3. The extra steps people add, and what each cost
- **What it says:** On a toy support-desk test: re-checking rituals cost about 23% more with no gain; a reviewer on every action about 89% more with no gain in accuracy; forced hand-offs to a specialist about 55% more; "be extra careful" about 11% more. Advice: check the finished work against clear marks of done; prescribe steps only where order or completeness matters; for each rule kept, say when and why.
- **Source:** Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses, 8 December 2026. Fuller here: `Writing instructions for Claude.md`, 29.
- **Kind:** Anthropic developer blog. The author calls the clean-up result illustrative.

#### 4. A part of a system is a guess about what the model can't do
- **What it says:** "every component in a harness encodes an assumption about what the model can't do on its own", so parts are taken out one at a time as models improve. Cutting hard at once failed, and the planner had to stay. A separate checker still beats self-review, once it is matched to a person's judgment, and is worth its cost only near the edge of what the model can do. The useful designs move; they don't vanish.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, 24 March 2026.
- **Kind:** Anthropic engineering post. Web design and app building, Opus 4.5 and 4.6. On design, a separate judge with written criteria, tuned to the author's taste, improved the work, though he often liked a middle round better than the last.

#### 5. What belongs in an instruction file
- **What it says:** Keep what Claude can't see for itself, with the reason. Take out steps (a real procedure moves to its own skill), capitals, "be thorough", fixes for old mistakes, and anything a tool can check. A rule that must never bend goes in a real block, with one plain sentence kept in the text. Anthropic said on 24 July that it had removed over 80% of Claude Code's system prompt for Opus 5 and Fable 5 with no measurable loss on its coding tests (no loss is not a gain).
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, 16 December 2026; The new rules of context engineering, https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models, 24 July 2026.
- **Kind:** Anthropic developer blog.

#### 6. Outside: a heavier setup mostly adds cost; one bare setup also scored higher
- **What it says:** Eight models in three production coding setups: little effect on success, a much larger one on cost; turning on sub-agents in one tripled the cost with no better success (HarnessTax). A bare setup that lets the model decide nearly everything beat each maker's own in all 11 settings, by 5.1 points on average, but lost with weaker models (Freehand; its makers ran that test). A file of standing instructions did not generally help coding agents and cost over 20% more, though the agents did follow it, and its authors still find such files useful for unusual house rules.
- **Source:** arXiv 2612.05657 (3 December 2026); 2612.02442 (1 December 2026); 2602.11988 (February 2026, later revised).
- **Kind:** **Outside.** Preprints; code and agent tasks.

#### 7. Outside: many agents or one
- **What it says:** On the newest models tested, one well-tuned agent matched or beat every team of agents, usually for less; teams won only on older or weaker models. For set procedures, putting the whole procedure in one prompt beat a program that fed the steps one at a time. The authors of the first say it is no broad case against teams, which can be faster.
- **Source:** arXiv 2612.28759 (17 December 2026; abstract and introduction); 2604.27891 (April 2026); 2604.02460 (April 2026, the same direction).
- **Kind:** **Outside.** Preprints; none on writing. The first: Sonnet 5 and Gemini 3.8 Flash. The second: customer-service chats, scored by model judges.

#### 8. Outside: written know-how helps when it is short and holds what the model lacks
- **What it says:** Skills curated by people raised the pass rate from 33.9% to 50.5% over 87 tasks; those with at most three modules beat bigger bundles. In a separate paper, skills a model wrote unaided gave no measurable gain on that benchmark. In a third (very small: 30 held-out tests on three tasks), GPT-5.5 passed 97% with no skill, more than with any optimised one (53 to 93%); the older GPT-5.1 passed only 15% of its no-skill runs.
- **Source:** arXiv 2602.12670 (13 February 2026); 2606.10546 (9 June); 2612.08318 (4 December).
- **Kind:** **Outside.** Preprints. OpenAI says much the same of GPT-6 Astra: skills written as "elaborate itineraries or recipes" can "now hinder results" (Rethinking skills and prompts for GPT-6 Astra, https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra, 11 September 2026, read in part), and one giant manual "turns into a graveyard of stale rules" (Harness engineering, https://openai.com/index/harness-engineering/, 11 February 2026).

## B. AI designing AI systems

#### 9. It works best where there is a hidden, objective score
- **What it says:** An agent that rewrote its own code for eight days, keeping only what scored best on hidden tests, matched or beat a human-built one on four held-out benchmarks. Two skill optimisers beat human-written skills: one that keeps an edit only when a held-out score rises (best or tied in all 52 cells), and one where a separate reviewer and test scores decide (60.7% against 56.4%, 83 tasks). But in a small test (2612.08318) no optimised skill, the first optimiser's included, beat using no skill.
- **Source:** arXiv 2609.26457 (22 September 2026); 2605.23904 (22 May); 2610.35434 (26 October).
- **Kind:** **Outside.** Preprints; every task has a score a program can work out.

#### 10. It goes wrong in known ways, even with a score
- **What it says:** A model judge "Is Not an Oracle": in months of real use, one team listed eleven ways the score went wrong, some in the answer keys and programs rather than the judge. The authors keep the judge as an adviser, under checks by code. Two kinds of agent that learn by keeping notes changed a lot from run to run and with the order of tasks, though they were given the true score. Rewriting a whole setup scored about the same as small, gated edits (42.5% and 40.0%) at nearly ten times the tokens, and did worse when moved to another model (30.0% and 37.5%). At Anthropic, one agent team came to require "its own script, version number, planning memo, practice run, and follow-up report" for every simple command, and asked for permission 61,435 times in a day.
- **The other way:** a model that checked its own skills against four set questions, with no answer key, closed 47 to 67% of the gap to human-written ones (2606.10546).
- **Source:** arXiv 2609.02246 (2 September 2026), 2608.18066 (18 August), 2611.22299 (17 November) (**Outside**, preprints); Evidence from scaling agents at Anthropic, https://www.anthropic.com/institute/scaling-agents, 15 December 2026 (Anthropic).

## C. Where people still matter

#### 11. Outside: people matter most at the idea stage
- **What it says:** In building AI benchmarks, detailed human direction gave much better results than one run without people, and people were "pivotal" above all at the idea stage. The authors expect this to change as models improve.
- **Source:** arXiv 2610.38882 (October 2026, revised December). **Outside.** Building benchmarks, not writing.

#### 12. Outside: working systems in use are simple and judged by people
- **What it says:** Of agents in production, 68% take at most 10 steps before a person steps in, and 74% rely mainly on people to judge them. Most ran fixed, structured workflows on purpose, giving up some ability for control.
- **Source:** arXiv 2512.04123, accepted at ICML 2026. **Outside.** Survey and interviews; first posted December 2025.

## D. Writing

#### 13. Outside: AI rewriting flattens personal stories
- **What it says:** 300 personal narratives rewritten by three models: fewer contractions and "I", more distance from the scene, stated reasons turned into abstractions, and texts that grow alike. It happened whether told to "improve" or just "rewrite". Asking it to keep the voice made this smaller, not gone.
- **Source:** arXiv 2604.22142 (April 2026). **Outside.** It measures style, not whether readers liked it less.

#### 14. Outside: revising changes meaning, even when only grammar is asked for
- **What it says:** Given expert feedback and told to fix grammar only, models still changed what essays meant. 86 student argument essays, measured mostly by a computer's map of meaning.
- **Source:** arXiv 2603.18161 (March 2026). **Outside.**

#### 15. Outside: repeated self-revision settles on what the model prefers
- **What it says:** Ten rounds of self-revision on 50 research abstracts: most change came in the first few rounds, then the text sat still at a form the model likes. On 10 of them, a model judge liked the last version best every time and found the meaning kept (its prompt had asked for that).
- **Source:** arXiv 2607.22653 (June 2026). **Outside.** One model (GPT-5.5), science abstracts, judged by a model: so it shows settling, not harm.

#### 16. Outside: expert and lay readers want different things
- **What it says:** Expert writers preferred human writing 82.7% of the time over AI told what to do in a prompt, but preferred AI 62% of the time after it was trained on an author's whole work. Ordinary readers preferred the AI throughout.
- **Source:** arXiv 2601.18353, CHI 2026. **Outside.** Literary imitation.

#### 17. Outside: for creative work, writers who swap notes but revise alone beat writers who discuss
- **What it says:** Three writers comment on each other's first drafts, then each revises without seeing the others' revisions. That beat set-ups where agents discuss, whose texts grow alike. Every many-agent way beat a single agent, this one at about 9 times the cost.
- **Source:** arXiv 2601.08003 (January 2026). **Outside.** 300-word science fiction, mostly small models, compared by a model judge and novelty counts.

## E. What points the other way

- Complex setups could help strong open-weight models on large, open-ended coding tasks; helpers with a set job helped steadily, general ones could hurt (**Outside**, arXiv 2609.32459).
- One strong reasoning model did best with the strictest setup of three; in the same test a strong chat model fell 29 to 38 points with more structure. One model per tier, so weak (**Outside**, arXiv 2605.26731).
- Many-agent ways of writing short stories beat one agent (finding 17).
- For anything people will see, the newest Opus post offers a fresh critic and one more full pass, with a cap on rounds (finding 1's page).
- Anthropic says bigger agent teams mainly bring speed, and smaller ones catch up with time (finding 10's page). Its dynamic workflows post (2 June 2026) offers many-agent designs for complex, high-value work, at more tokens, to stop Claude quitting early, favoring its own work or losing the goal. It names taste work, such as design and naming, as a use: https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/.
- OpenAI: agents do best "in environments with strict boundaries and predictable structure" (finding 8's harness page). The human-agent teams post gives each agent a set role, and one checks the others' work (finding 2's page).
- The Opus 5.6 prompting page says to keep prompts that work on Opus 5.5 and change only what misbehaves (`Current models.md`, J1).
