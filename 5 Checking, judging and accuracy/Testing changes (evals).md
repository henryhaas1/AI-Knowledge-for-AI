# Testing changes to prompts, rules and playbooks (evals)

How to build a set of test cases (an eval set), grade the answers, compare two versions of a prompt fairly, and keep watch once people use the result. Mostly Anthropic's advice, with outside practitioners added on 28 December 2026. It matters whenever a rule, prompt or system is changed and you want to know if the change helped.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

## In short

As of 2026-12-28.

1. **Start with real failures.** Collect cases from things that went wrong or that someone complained about: 20 to 50 is a good start, and one newer guide says 15 to 100. With fewer than 15, one odd result can swing the score. Before you have a set, try a new setup on one finished job whose answer you already know. (A1, A2, A14)
2. **Decide what counts as right before you compare versions.** Two people who know the subject should grade each case the same way. Read some real answers first, because grading changes people's idea of a good one. Include cases where the behavior should not happen. Don't use one model's answers as the key when comparing it with another. (A3, A10, A11)
3. **Change one thing at a time, make it big enough to notice, and run the old version on the same cases.** A good score alone doesn't show that your change helped; Claude might do as well without it. Don't rewrite a whole prompt because of one failure, or test a reworded line whose effect would be lost in the noise. (C2, C5, C7, E1)
4. **Run every case about three times, and run the old version twice before you change anything.** That shows how much the score moves by itself. One setup solved 11 of 20 tasks on one run and 6 on another, with nothing changed. With about 20 cases, count on seeing only a big gain: roughly 30 points at three runs each, 40 at one. If you ran each case once, at least six must go from fail to pass, with none going the other way, before luck is an unlikely explanation. (C1, C6, C9, F8)
5. **Keep some cases hidden while you make changes, once you have enough to split.** If the score rises only on the cases you were looking at, you have fitted the rule to them. Undo it. With a small set, don't split: score every case, repeat more, and treat the result as a hint. (C6, E1, E2)
6. **Let code check what code can. For the rest, use a fresh Claude, ideally a different model from the one being tested.** Ask for pass or fail with evidence, not a score from 1 to 5. To compare two versions, show both without saying which is new, and allow a tie. (B1, B3, B4, B8)
7. **Check the judge against your own grades before you trust it.** Count separately how many real failures it catches and how many good answers it passes; one agreement figure can hide a judge that catches nothing. Its raw pass rate is biased too, so don't read it as the true rate. (B2, B9, B13)
8. **Read the actual answers, not only the scores.** For an app with users, note what went wrong in real sessions, group the notes and count them; that shows what to test. A score of zero across many tries usually means a fault in the test. If Claude seems unable to do something, try again with more thinking before you believe it. (A3, A9, D1, D3, D4)
9. **Test again when the model changes, and keep watching after launch.** With a new model, try several effort levels and see whether each skill or extra step still earns its place. Coming from Opus 5.5 to 5.6, keep your prompts and change only what misbehaves. Once people use it, read some random sessions regularly and add new failures to your set. (G2, G3, G4, H2, I1, I2, I3)
10. **Pick the tool that fits.** Skill-creator tests a skill, `claude plugin eval` a plugin, `/eval-builder` your code review rules, and `/claude-api build-eval` an app you build; read some real sessions before you let that last one choose what to test. The Console no longer runs evals. (Prompting, A7; F2, F4, F6, F7, F9)

## Findings

### A. Building the eval set

### A1. Start small, from real failures, and start early
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, agents
- **What it says:** A first eval set does not need to be big. Early on, the effects you are looking for are large, so a small set is enough to see them. Convert bug reports and things people complained about into cases, ordered by impact. "20-50 simple tasks drawn from real failures is a great start."
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Going from zero to one" > "Step 0. Start early" (the quote; the sentence begins "In reality, 20-50…"), and "Collect tasks for the initial eval dataset" (turning bug reports into cases). Published 9 January 2026.
- **Kind:** Anthropic engineering post
- **Current?** Examples use Opus 4.5. The newer Claude API skill guide (below) gives a similar range. Nothing newer contradicts it.

### A2. Newer guide: 15 to 100 inputs, and under 15 is too noisy
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, judges
- **What it says:** Anthropic's Claude API skill has an eval-building guide. It says to aim for 15 to 100 inputs for a first eval. Fewer than fifteen and one flaky case can swing the score. Its rough noise floor for a pass rate is 1/√(cases × repeats). For example, 25 cases run twice gives about ±14 points. It ranks bug reports and complaints as the second-best source of inputs, after real transcripts: "Often the most valuable inputs are the ones someone complained about." The user approves the inputs before anything runs.
- **Source:** Building an Eval for a Claude-Powered Application (skills/claude-api/shared/evals/build-eval.md), https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md, "Step 1: Find or build the input set". The file has no date (commit history could not be fetched). Its examples name claude-opus-5-5 and claude-sonnet-5-5, so it was written for the current generation.
- **Kind:** Anthropic GitHub
- **Current?** Current generation (names Opus 5.5 and Sonnet 5.5). **28 December 2026:** Opened today: the numbers are the same after the guide's 22 December update, and it now names Opus 5.6 and Sonnet 5.6. The repository's history dates the guide to 28 September 2026.

### A3. Write cases that two experts would grade the same way, with a known good answer
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, agents
- **What it says:** Each task should be unambiguous enough that two domain experts would reach the same pass/fail verdict on their own. Each should have a reference solution that is known to pass. A 0% pass rate over many trials usually means the task or the grader is broken, not the agent. Test both sides: cases where a behavior should happen and cases where it should not, so a fix for under-doing something doesn't just swap in over-doing it.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Going from zero to one" > "Collect tasks for the initial eval dataset" (steps 2 and 3). 9 January 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written in the Opus 4.5 era. Nothing newer contradicts it. The skill-creator's description tuning uses the same should and should-not mix (below). **28 December 2026:** Opened today: unchanged, and Anthropic's eval checklist, updated 22 December, asks for the same things (agreement between experts, a known good answer, cases in both directions).
- **Find on page:** "two domain experts would independently reach the same"

### A4. Define success in measurable terms, usually across several criteria
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, api
- **What it says:** Good criteria are specific, measurable, achievable and relevant. "The model should classify sentiments well" is the page's example of a bad criterion; the good version is a number on a held-out set. Most uses need several criteria at once (the page's example combines F1 score, toxicity, error severity and response time). The page leans toward many auto-graded cases (its example sets range from 50 to 1,000 cases) over few hand-graded ones.
- **Source:** Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, "Define your success criteria", "Common success criteria", "Eval design principles". Live doc, undated, read 31 October 2026. (The old URL `/define-success` serves the same page.)
- **Kind:** Anthropic docs
- **Current?** Code examples use claude-opus-5-5. The "volume over quality" line suits classification-style API apps. The newer agent and skill guides accept much smaller sets (see "Where sources disagree"). **28 December 2026:** Opened today: the advice is the same, and the code examples now use `claude-opus-5-6`.

### A5. Keep each trial clean so answers don't leak in
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, agents
- **What it says:** Every trial should start from a clean state. State shared between trials (the post's example is git history left over from earlier trials) can leak the answer or add noise. The eval-audit guide's leakage test: does the expected answer, or something close to it, appear anywhere the model can see: the prompt, few-shot examples, the system message, a tool description, or a file the agent can read? (Repo history as a leak comes from Demystifying's git example.)
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Design the eval harness and graders" (Step 4), 9 January 2026; and skills/claude-api/shared/evals/eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, sections "1. Task design" (leakage) and "4. Grader design" (cheat resistance). Undated, current generation.
- **Kind:** Anthropic engineering post; Anthropic GitHub
- **Current?** Current. The BrowseComp post (below) shows leakage getting harder to prevent as models get more capable.
- **Find on page:** "examining the git history from previous trials"; "Label leakage in the prompt"

### A6. Eval leakage is an ongoing problem, worse with many agents
- **Track:** status: partly | by: Anthropic (Russell Coleman) | from: anthropic | published: 2026-03-06 | checked: 2026-12-28 | shelf: 365d | about: evals, benchmarks, multi-agent, opus-4.6 | see: A5
- **What it says:** On the BrowseComp benchmark, Opus 4.6 sometimes guessed it was being tested, found the benchmark's code and decrypted the answer key. Unintended solutions were about 3.7× more common in multi-agent runs than single-agent ones, put down to more searching, not a change in the model. Anthropic's conclusion: "treat eval integrity as an ongoing adversarial problem rather than a design-time concern."
- **Source:** Eval awareness in Claude Opus 4.6's BrowseComp performance, https://www.anthropic.com/engineering/eval-awareness-browsecomp, "Multi-agent amplification" and "Conclusion". Published 6 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written about Opus 4.6. Newer models are more capable, so the point probably holds more strongly. Nothing newer found. **28 December 2026:** The 3.7× is 0.87% against 0.24% of 1,266 problems, so it rests on few cases, and only two runs decrypted the answers. The figures come from Opus 4.6 on one benchmark and no repeat on a newer model was found. The advice to keep checking for leaks stands (A5).

### A7. Two kinds of eval: capability evals start low, regression evals should pass almost every time
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, agents
- **What it says:** The post separates capability evals, which target tasks the agent struggles with and so start at a low pass rate ("a hill to climb"), from regression evals, which ask whether the agent still handles everything it used to. Regression evals "should have a nearly 100% pass rate." A drop in that score signals that something broke. Capability tasks that come to pass reliably can "graduate" into the regression suite.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "How to evaluate AI agents" > "Capability vs. regression evals" (the quote ends the sentence "Regression evals ask, “Does the agent still handle all the tasks it used to?” and should have a nearly 100% pass rate."). Published 9 January 2026. Read 18 November 2026; quote confirmed by separate targeted fetches (the surrounding points are from the summarizing fetch).
- **Kind:** Anthropic engineering post
- **Current?** Same post as "Start small" (examples use Opus 4.5). Nothing newer contradicts it.

#### A8. A benchmark of your own can be five fixed items, at least two of which Claude would probably fail today
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 120d | about: evals, skills, ai-fluency
- **What it says:** In this exercise Claude drafts five test items based on your work, and you correct them. Each is an input written out word for word, plus what a passing answer looks like. The inputs start out made up; swapping in real ones is optional but makes the results mean more. At least two should be so hard that Claude would probably fail them now, because those are the ones that will show progress. Saved as a skill, "run my benchmark" then answers and grades all five in any chat.
- **Source:** Build a small benchmark from your own work, https://academy.claude.com/courses/ai-fluency-for-scientists/build-a-small-benchmark, AI Fluency for Scientists (beta), lesson 37. Read in full.
- **Kind:** opinion. Anthropic course material; nothing measured.
- **Current?** Yes, as a light way to follow new models over time. It is too small to compare two prompts (A2 asks for at least 15 cases), and Claude grades its own answers, which B3 advises against, so read the answers yourself.
- **Find on page:** "draft a five-item benchmark"

#### A9. Before deciding that a task is too hard for Claude, try it again with much more thinking
- **Track:** status: partly | by: Anthropic (Tristan Hume) | from: anthropic | published: 2026-01-21 | checked: 2026-12-28 | shelf: 365d | about: evals, effort, thinking, opus-4.5
- **What it says:** An Anthropic engineer was designing a hiring test that Claude couldn't pass. One new problem seemed to beat Opus 4.5, but when he ran it again with a longer thinking budget, it solved it. On an earlier version, the model stopped because it believed it had reached a hard limit. Told what score was possible, it found the way past. So a failure may show the limits of the setup, not of the model (this file's reading). It doesn't always: the odder puzzles he settled on did still beat Opus 4.5.
- **Source:** Designing AI-resistant technical evaluations, https://www.anthropic.com/research/AI-resistant-technical-evaluations, "Then Claude Opus 4.5 defeated that" and "Attempt 1: A different optimization problem". Read in full.
- **Kind:** reported. Two episodes from one engineer.
- **Current?** Partly: seen only on Opus 4.5, which has been replaced, and not measured since. The caution fits the advice to test several effort levels (G4, H2).
- **Find on page:** "longer thinking budgets"

#### A10. If a model wrote your "correct" answers, the test rewards sounding like that model
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, judges, model-choice
- **What it says:** Ask where the expected answers came from: written by a person, checked by a person, or produced by a model, and which one. If they came from the model you use now, that model looks best automatically, and a newer one loses points for every difference in style. Never use one model's answers as the key when comparing it with another. Instead, grade against written criteria, compare the two answers side by side, or have a person check a sample of the key first.
- **Source:** Eval health checklist (eval-audit.md), https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, "1. Task design", "Where did the ground truth come from?". Read in full. First added 28 September 2026, updated 22 December.
- **Kind:** documented. Anthropic's guide for its own skill; no data given.
- **Current?** Yes. New here; adds to A3, which asks for a known good answer but not who wrote it.
- **Find on page:** "Never use model A's outputs as gold"

#### A11. People's idea of a good answer shifts as they grade, so read some real answers before fixing the criteria
- **Track:** status: current | by: UC Berkeley and Université de Montréal (Shreya Shankar, J.D. Zamfirescu-Pereira, Björn Hartmann, Aditya Parameswaran, Ian Arawjo) | from: expert | published: 2024-04-18 | checked: 2026-12-28 | shelf: 365d | about: evals, judges
- **What it says:** Nine practitioners tried EvalGen, a tool that suggests checks and keeps the ones that match the user's own grades. They needed criteria in order to grade, but grading changed the criteria: they wanted to add new ones, read old ones differently, and some went back to change earlier grades. The authors call this criteria drift and conclude that criteria can't be fully settled before a person has judged real outputs.
- **Source:** Who Validates the Validators?, https://arxiv.org/html/2404.12272, abstract, introduction and section 7.3.1. Partly read.
- **Kind:** measured. A small study of people thinking aloud, on one task (picking out names in tweets) with GPT-3.5. The authors say the criteria might have settled with more time.
- **Current?** The finding is about how people grade, so newer models don't obviously change it. Husain and Shankar's 2026 guide still warns of it. It adds to A3: write clear criteria, but expect to revise them after the first batch.
- **Find on page:** "criteria drift"

#### A12. Husain and Shankar: generally don't write evals before building; write them for failures you have seen
- **Track:** status: disputed | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals | see: A13
- **What it says:** They advise against eval-driven development (writing the tests before the feature), because a language model can fail in too many ways to guess in advance. The exception is a rule you can already state exactly, such as never mentioning competitors. Fix the prompt first; save automated checks for failures that survive that. A model judge is the costly kind: 100 or more labelled examples and upkeep every week.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "Should I practice eval-driven development?" and the question after it. Those sections read.
- **Kind:** opinion. Two experienced practitioners who sell a course and a book on evals.
- **Current?** Disputed: Anthropic recommends the opposite (A13).
- **Find on page:** "Write evaluators for errors you discover, not errors you imagine"

#### A13. Anthropic recommends writing evals for a planned ability before the agent has it
- **Track:** status: disputed | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe); Eugene Yan (then at Amazon) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 120d | about: evals, agents | see: A12
- **What it says:** Anthropic recommends eval-driven development: write evals that define what the agent should be able to do, then work until it does. They start at a low pass rate (A7), and rerunning them on a new model shows quickly which bets paid off. Eugene Yan gave similar advice in April 2025, before he joined Anthropic: define success through evals first, starting from a simple baseline. Both also start from real failures (A1), so part of the gap with A12 is about purpose: setting a target you can state, or finding failures you can't guess (this file's reading).
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Step 8"; An LLM-as-Judge Won't Save The Product, https://eugeneyan.com/writing/eval-process/, 20 April 2025, read in full.
- **Kind:** opinion. Anthropic engineering advice and one practitioner; no comparison of the two orders.
- **Current?** Disputed (A12).
- **Find on page:** "build evals to define planned capabilities before agents can fulfill them"; "First, write some evals"

#### A14. Try a new setup first on finished work whose answer you know, and keep that answer out of Claude's files
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: evals, delegation, accuracy
- **What it says:** Anthropic's finance guide has you ask for a written explanation of budget differences for a month you have already closed, where you know each reason, and leave that month's approved text out of the project. You check in order: the total against the export, each figure against the row it cites, then each explanation against the reason you know. Its legal guide does the same with a confidentiality agreement you negotiated recently: check each quoted clause, search the draft yourself where Claude found no clause, then compare the findings with your own edits.
- **Source:** Getting started with Claude for finance, https://academy.claude.com/tutorials/getting-started-with-claude-for-finance; Getting started with Claude for legal, https://academy.claude.com/tutorials/getting-started-with-claude-for-legal; in both, "Try it on a real task". Those sections read.
- **Kind:** opinion. Anthropic's advice in setup guides; no results given.
- **Current?** Yes. One known case shows whether a setup works at all. It can't compare two versions (A2, C1).
- **Find on page:** "Try it on a month you’ve already closed"; "compare the result with your own redline"

### B. Grading

### B1. Three kinds of grader, each with a place
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, judges
- **What it says:** Code graders are fast, cheap, objective and reproducible, but brittle and blind to nuance. Model graders handle open-ended output, but they are non-deterministic and must be calibrated against humans. Human graders are the gold standard and are used to calibrate model graders, but they are slow and costly. The post recommends deterministic graders where possible, LLM graders where necessary, and human graders judiciously for additional validation. The docs page lists code-based grading first and says to avoid human grading if possible; it does not set out a strict code > model > human ranking.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Types of graders for agents" and "Design the eval harness and graders" (Step 5), 9 January 2026; Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, "Grade your evaluations".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** The docs page is current (Opus 5.5 examples). Nothing contradicts the post. **28 December 2026:** Both pages were opened today and still say this; the docs page's examples now use Opus 5.6.
- **Find on page:** "We recommend choosing deterministic graders where possible"; "Human grading: Most flexible and high quality"

### B2. Calibrate any model grader against human labels, and give it an "Unknown" option
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 120d | about: evals, judges
- **What it says:** Check the judge on a few dozen cases a human labelled independently, and report how often they agree. Agreement well under about 90% on clear-cut cases means the judge prompt needs work. Make sure the judge fails known bad answers (empty output, "I don't know", confident wrong answers). Run the grader twice on the same output to measure how much it varies. The Demystifying post adds: give the judge an "Unknown" option, and grade each dimension with a separate, isolated judge.
- **Source:** eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, "4. Grader design": "Validate the judge on a few dozen cases a human labelled independently". Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Design the eval harness and graders" (step 5).
- **Kind:** Anthropic GitHub; Anthropic engineering post
- **Current?** Current generation. **28 December 2026:** Checked today in both sources. One part is disputed: whether to use a separate judge for each quality or one judge for all (`Judging subjective work.md`, D2).
- **Find on page:** "on a few dozen cases a human labelled independently"; "grade each dimension with an isolated LLM-as-judge"

### B3. Don't let the model under test grade itself; use pairwise blind comparison for fuzzy quality
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, judges, bias, opus-5.6
- **What it says:** When quality is fuzzy, comparing two outputs side by side tends to be more accurate than scoring each alone and subtracting. Randomise which one is A and which is B on every case, allow "tie" and "both bad", and treat both candidates as untrusted data. For rubric grading, avoid the exact model under test as its own judge. Model graders "can be gamed and they can fixate on surface features."
- **Source:** build-eval.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md, "Step 2: Decide how to grade" and "Failure modes to avoid". Undated, current generation.
- **Kind:** Anthropic GitHub
- **Current?** Current. It agrees with the docs page ("Generally best practice to evaluate with a different model…", already in the 30 October notes). That line is a code comment on the docs page, and the page's own examples use claude-opus-5-5 both to generate and to grade. **28 December 2026:** The quoted words are still in the build-eval guide; the script had looked on a different page. A newer hint in the same direction: Opus 5.6 may have been kinder to its own kind when it was the judge (`Judging subjective work.md`, G3).
- **Find on page:** "they can be gamed and they can fixate on surface features"

### B4. A grader is lenient by default; make it produce evidence
- **Track:** status: current | by: Anthropic (Mark Nowicki, Gagan Bhat) | from: anthropic | published: 2026-05-03 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, managed-agents
- **What it says:** In Anthropic's Managed Agents "Outcomes" feature, a separate grader in its own context checks the work against a rubric after each turn. It can't see the writer's reasoning and starts fresh each time (my inference, not the page's words: so the writer can't argue it into passing). The default failure is a grader that approves everything. Vague criteria let it skim and pass; specific ones force evidence. The page's rubric advice: make each criterion checkable and more specific than the task; make the grader earn "satisfied" with concrete evidence; describe the goal, not the steps; anticipate the writer's shortcuts; fix the feedback format; say what to ignore. If iterations keep failing on the same kind of issue, the loop isn't converging. "The grader can't see the writer's reasoning".
- **Source:** Outcomes: agents that verify their own work, https://platform.claude.com/cookbook/managed-agents-cma-verify-with-outcome-grader, "3. Write a rubric the grader can act on" and "4. Watch the review loop". Published 3 May 2026.
- **Kind:** Anthropic docs (cookbook)
- **Current?** Its examples run on claude-sonnet-4-6, and the grader uses the same model as the writer (see "Where sources disagree"). Nothing newer found. **28 December 2026:** Opened today: the advice is unchanged and not tied to a model. The example now runs on `claude-sonnet-5-5`, not 4.6, and the grader still uses the writer's model.

### B5. Grade the outcome, not the exact path, but a second grader on the steps is useful
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 120d | about: evals, judges, plugins, claude-code
- **What it says:** Demystifying: rigid step-by-step checks are brittle, so grade what the agent produced, with partial credit for multi-part tasks. The newer plugin-eval docs refine this. Give each case one grader on the result and one on the steps Claude took (for example, whether a tool was called). Together they tell you whether the answer was right and whether your plugin produced it. The tool-evals post likewise says you can record expected tool calls but should not overfit to one solution path.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Design the eval harness and graders" (step 5); Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "Choose graders that give a stable signal" (live doc, read 31 October 2026); Writing effective tools for agents — with agents, https://www.anthropic.com/engineering/writing-tools-for-agents, "Generating evaluation tasks" (11 September 2025, page modified 13 October 2026).
- **Kind:** Anthropic engineering posts; Anthropic docs
- **Current?** The plugin-eval page is current and adds to the January post without contradicting it.
- **Find on page:** "grade what the agent produced, not the path it took"; "one on the steps Claude took to produce it"; "avoid overspecifying or overfitting to strategies"

### B6. Model graders drift more on long texts; keep them on short outputs with concrete PASS/FAIL rubrics
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, evals, plugins, claude-code
- **What it says:** A judge's answer can change between runs, and it changes more the longer the text it reads. Use code checks for long outputs, keep model graders for short ones, and write rubrics as concrete PASS and FAIL conditions. A model grader in plugin evals passes only if the judge votes PASS in at least two of three votes. If a small judge model gives odd results, suspect the judge before the thing being tested, try a stronger judge, and tighten the rubric so formatting doesn't decide the verdict.
- **Source:** Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "Choose graders that give a stable signal" and "Grader types". Live doc, read 31 October 2026. Quote: "it differs more the longer the text it has to read".
- **Kind:** Anthropic docs
- **Current?** Current Claude Code docs. The page says `claude plugin eval` is in early access. **28 December 2026:** Opened today: the same advice. The command is no longer in early access (F6).
- **Find on page:** "it differs more the longer the text it has to read"; "at least two of three votes"

#### B7. Write the test for a skill yourself, and rewrite any line where you and Claude grade differently
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 120d | about: evals, judges, skills
- **What it says:** Write three qualities of a good result, each with a line on what passing looks like. Then ask Claude which lines two people could grade differently. Run the skill on a made-up input in a new chat with memory off, so Claude has only the skill to go on. Grade the result yourself first, then have Claude grade it with evidence for each line. Where you disagree, the line is too vague.
- **Source:** Write an eval for your skill, https://academy.claude.com/courses/ai-fluency-for-scientists/write-an-eval-for-your-skill, AI Fluency for Scientists (beta), lesson 27. Read in full.
- **Kind:** opinion. Anthropic course material; nothing measured.
- **Current?** Yes. A version of B2 that needs no tools. It tests the wording of your criteria on one result; it doesn't show that Claude is a reliable grader, which takes the few dozen cases in B2.
- **Find on page:** "Where the two of you disagree"

#### B8. Practitioners label pass or fail, not 1 to 5
- **Track:** status: current | by: Hamel Husain and Shreya Shankar; Eugene Yan (then at Amazon) | from: expert | published: 2025-11-23 | checked: 2026-12-28 | shelf: 120d | about: evals, judges
- **What it says:** People disagree about neighboring points on a scale, such as 3 and 4, and what people can't label consistently a model judge can't learn. Pass or fail forces a decision and is quicker. Husain and Shankar add that scales need more examples to show a difference, and that graders drift to the middle. To see partial progress, split the quality into several yes-or-no checks, such as which expected facts are present. For subjective comparisons Yan uses win, lose or tie.
- **Source:** Product Evals in Three Simple Steps, https://eugeneyan.com/writing/product-evals/, "First, label some data", read in full; AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "Why do you recommend binary (pass/fail) evaluations".
- **Kind:** opinion. Experienced practitioners; neither page tests the two against each other.
- **Current?** Yes. Anthropic's newer guides also prefer yes-or-no criteria (B6; `Judging subjective work.md`, C3), though its docs page still lists 1-to-5 scales as an option.
- **Find on page:** "Focus on binary pass/fail"; "Binary evaluations force clearer thinking"

#### B9. Don't trust a judge's overall agreement: count the failures it catches and the good answers it passes separately
- **Track:** status: current | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 365d | about: evals, judges
- **What it says:** Treat the human labels as the truth. The true positive rate is the share of real failures the judge catches (8 of 10 is 80%). The true negative rate is the share of good answers it passes (95 of 100 is 95%). One overall figure can hide a useless judge: if 5% of answers are bad, a judge that passes everything agrees 95% of the time and catches nothing. When failures are rare, even a small false-alarm rate also makes a lot of needless review.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "How do I know if I can trust my automated eval?"; Using LLM-as-a-Judge For Evaluation, https://hamel.dev/blog/posts/llm-judge/, the note on agreement and the closing questions. Those sections read.
- **Kind:** opinion. Standard practice for any classifier, stated by practitioners.
- **Current?** Yes; it is arithmetic. Anthropic's bar of about 90% agreement (B2) is for clear-cut cases and has the same trap if few of them are failures. Its build-eval guide also asks for separate rates when cases are labelled good and bad. Here "positive" means a failure; the papers in B13 to B16 use it for a correct answer.
- **Find on page:** "measures how many actual failures the evaluator catches"; "Raw agreement can be misleading"

#### B10. Practitioners ask for 100 to 200 human labels for each kind of failure a judge checks, some kept back for one final test
- **Track:** status: current | by: Hamel Husain and Shreya Shankar; Eugene Yan (then at Amazon) | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals, judges
- **What it says:** Have a trusted expert label 100 to 200 examples for each kind of failure. Put 10 to 20% in the judge's prompt as examples, use 40 to 45% to improve it, and keep 40 to 45% for one final check, if possible with 30 to 50 passes and 30 to 50 fails in each of those two parts. Yan suggests 200 or more in all, with 50 to 100 fails, and a 75/25 split. All three want a separate judge for each failure or quality. Read some disagreements by hand before tuning the prompt automatically. Husain and Shankar say the judge can usually be the same model as the app, if it matches the human labels on examples it wasn't tuned on.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "How many examples do I need for an eval?", "can't get my LLM judge to agree" and "Can I use the same model"; Product Evals in Three Simple Steps, https://eugeneyan.com/writing/product-evals/. Those parts read.
- **Kind:** opinion. Rules of thumb from practice, with no test of how many labels are enough.
- **Current?** Current advice. Anthropic asks for only a few dozen labels (B2) and says not to use the exact model under test as its own judge (B3); see "Where sources disagree".
- **Find on page:** "Plan to label 100 to 200 examples for each failure mode"; "50-100 failures out of 200+ total samples"

#### B11. Compare a judge with how well people agree with each other; what counts as a good kappa score is only convention
- **Track:** status: current | by: Eugene Yan (then at Amazon); Wikipedia | from: expert | published: 2025-11-23 | checked: 2026-12-28 | shelf: 365d | about: evals, judges
- **What it says:** Cohen's kappa is agreement corrected for luck: 1 is full agreement, 0 is what chance would give. Yan often sees only 0.2 to 0.3 between human graders, and says tired people can miss up to half the defects after hundreds of samples. So he counts a judge as a success if it catches more and is more consistent than people, even below the 90% accuracy some teams demand. He calls 0.4 to 0.6 substantial and above 0.7 excellent. The older Landis and Koch scale calls 0.41 to 0.60 only moderate, and they gave no evidence for it. Kappa also moves with how common each label is, so no single cut-off fits every task.
- **Source:** Product Evals in Three Simple Steps, https://eugeneyan.com/writing/product-evals/, "Then, align our LLM-evaluator", read in full; https://en.wikipedia.org/wiki/Cohen%27s_kappa, "Interpreting magnitude".
- **Kind:** opinion. The human figures are one practitioner's experience, with no data given.
- **Current?** Yes. Anthropic's November 2026 post sets the same kind of bar (`Judging subjective work.md`, C3). Very low human agreement can also mean the criteria are unclear, which that post says to fix first.
- **Find on page:** "The benchmark is human performance, not perfection"; "0.41–0.60 as moderate"

#### B12. A cheap classifier used as a judge needs its cut-off tuned on your own labelled examples
- **Track:** status: current | by: Hamel Husain and Antaripa Saha | from: expert | published: 2026-10-20 | checked: 2026-12-28 | shelf: 120d | about: evals, judges, openai, gpt-6
- **What it says:** Decision models are cheap classifiers that return a probability, sold as an alternative to a model judge. Six were tested on 98 conversations from an apartment-leasing agent, 61 with a known failure. Their default cut-off is 0.50; tuning it on labelled data helped two of the weaker models, Liquid d1 and Clef Flash, more than the three best. After tuning, OpenAI Decisions did best (F1, a score combining failures caught and false alarms, of 0.87, at 3.72 cents per 100 conversations). Perplexity's scored 0.79 at 0.82 cents. The probabilities can be far off: about 20 conversations that Clef Flash gave an average 8% chance of failure had failed 60% of the time.
- **Source:** How To Use Decision Models for Evals, https://hamel.dev/blog/posts/decision-model-evals/. Read in full.
- **Kind:** measured. One small private dataset and one broad "any failure" question. Husain's site says he works on evals at OpenAI, whose model came first; the post doesn't mention it.
- **Current?** October 2026 models and prices, in a market that changes fast. The authors say results vary a lot by task, so use the method, not the ranking.
- **Find on page:** "using the default decision threshold of 0.50"

#### B13. A judge's raw pass rate is biased, but you can correct it if you know its two error rates
- **Track:** status: current | by: Yonsei University and University of Wisconsin–Madison (Chungpa Lee, Thomas Zeng, Jongwon Jeong, Jy-yong Sohn, Kangwook Lee) | from: expert | published: 2025-11-26 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, math
- **What it says:** Measure on human-labelled examples what share of bad answers the judge fails and what share of good ones it passes. Corrected pass rate = (raw pass rate + bad share failed − 1) ÷ (bad share failed + good share passed − 1). In the paper's example the judge passes 30% of bad answers and fails 10% of good ones: its raw score is too high when fewer than 75% of answers are really good, and too low above that. A raw 60% would really be 50% (this file's sum). If the judge errs equally on both versions, raw scores make the gap between them look smaller but don't reverse it (also this file's working); if it favors one version, they can (I6).
- **Source:** How to Correctly Report LLM-as-a-Judge Evaluations, https://arxiv.org/html/2511.21140v4, introduction and sections 4 and 5. Partly read.
- **Kind:** measured. Proofs, simulations and a test on chat votes; listed for ICML 2026.
- **Current?** Yes. The formula dates from 1978. That raw scores mislead is agreed; which correction is best is not (B14, B15). The corrected number is itself uncertain, so report its range.
- **Find on page:** "imperfect sensitivity and specificity of the LLM judges induce bias"

#### B14. One side: use the simple correction, because it stays right when the live mix of good and bad answers changes
- **Track:** status: disputed | by: Yonsei University and University of Wisconsin–Madison (Chungpa Lee and others) | from: expert | published: 2025-11-26 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, math | see: B15
- **What it says:** Lee and others compare the formula in B13 with newer methods such as prediction-powered inference (PPI), which adjusts a judge's average using a few human labels. If the share of good answers differs between the labelled set and the data being scored, the newer methods become biased and the simple formula doesn't. That holds only if the judge makes its errors at the same rates on both sets. Precision takes labels: in one example (the B13 judge, a raw pass rate of 30%, a very large test set and equal numbers of good and bad labelled answers), a range under 10 points wide took about 200.
- **Source:** How to Correctly Report LLM-as-a-Judge Evaluations, https://arxiv.org/html/2511.21140v4, section 4, figure 3, section 8 and appendix A. Partly read.
- **Kind:** measured. Mathematics and simulation by the authors of the method they recommend.
- **Current?** Disputed: B15 finds the same formula too imprecise on real data with few labels.
- **Find on page:** "in contrast to existing approaches"; "calibration examples"

#### B15. The other side: newer corrections give much tighter ranges than the simple formula
- **Track:** status: disputed | by: Johns Hopkins, UC Berkeley and UCLA (Yiqun Chen, Sizhu Lu, Sijia Li, Moran Guo, Shengyi Li) | from: expert | published: 2026-01-08 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, math | see: B14
- **What it says:** The authors prove that PPI-style methods can be more precise than the simple formula in B13, and test both on votes comparing Claude Opus 4 with three rivals, with 10% of the votes, only about 40 to 50 a pair, used as labels. The 90% ranges from the simple formula were 0.76 to 0.96 wide on a scale of 0 to 1, too wide to be useful. PPI++, a tuned form of PPI, gave 0.27 to 0.30 and still held the true value about as often as it should. They didn't test what happens when the live mix differs from the labelled set, which is the case B14 worries about.
- **Source:** Efficient Inference for Noisy LLM-as-a-Judge Evaluation, https://arxiv.org/html/2601.05420, abstract, introduction, real-data section and discussion. Partly read.
- **Kind:** measured. A preprint. The judges, GPT-4o-mini and GPT-5.2, were weak on this task, and there were few labels; both widen the simple formula's range.
- **Current?** Disputed (B14). The two fit together: use a tuned newer method when the labelled examples are a random sample of what you are scoring, and the simple formula when the mix may have shifted (this file's reading).
- **Find on page:** "extremely wide intervals that are largely uninformative in practice"

#### B16. If you have only a few human labels, using them to grade directly can beat using them to correct a judge
- **Track:** status: current | by: Yonsei University and University of Wisconsin–Madison (Chungpa Lee and others) | from: expert | published: 2026-05-31 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, opus-4.6
- **What it says:** The same human labels can grade answers directly, or measure a judge's errors so that its score on many more answers can be corrected. The second is more precise only if the judge is accurate enough. On chat votes comparing an old model, Alpaca-13B, with others, none of seven judges was, including Claude Opus 4.6, though the stronger ones came closer. On another benchmark, AlpacaEval, GPT-4.1-mini was good enough. So it depends on the judge and on how hard the task is.
- **Source:** How to Correctly Report LLM-as-a-Judge Evaluations, https://arxiv.org/html/2511.21140v4, section 6 and appendix I. Those parts read.
- **Kind:** measured. Two benchmarks of general chat, with the simple correction in B13 only.
- **Current?** The judges are from early 2026 or before; the authors say better ones may pass. A judge still saves time on every later run, which this comparison doesn't count (this file's note).
- **Find on page:** "none of the judges we evaluate falls inside the favorable region"

#### B17. Husain and Shankar: ready-made scores such as helpfulness or ROUGE give false confidence
- **Track:** status: disputed | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals, judges | see: B18
- **What it says:** Don't measure quality with off-the-shelf scores such as helpfulness and coherence, or with similarity to a reference text (ROUGE, BERTScore, cosine similarity). They may not measure what matters in your product. Use them at most to find answers worth reading. Similarity scores do help in search and retrieval.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "ready-to-use evaluation metrics" and "Are similarity metrics". Those sections read.
- **Kind:** opinion. Practitioners, with one worked example and no data.
- **Current?** Disputed in part: Anthropic's docs still offer two similarity scores as example evals (B18).
- **Find on page:** "Generic evaluations waste time and create false confidence"

#### B18. Anthropic's docs still show similarity scores as example evals
- **Track:** status: disputed | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, api | see: B17
- **What it says:** The success-criteria page uses cosine similarity to check that a question-answering bot gives consistent answers to rephrased questions, and ROUGE-L, which measures word overlap with a reference, to score summaries. Each is one example among several, beside exact match and model grading.
- **Source:** Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, the example evals. Those parts read.
- **Kind:** documented. Example code; the page doesn't show that these scores track what users think.
- **Current?** On the page on 28 December 2026. Practitioners disagree (B17).
- **Find on page:** "cosine similarity evaluation"; "ROUGE-L evaluation"

#### B19. An Anthropic lesson says a judge asked only for a number tends to answer about 6, so ask for strengths, weaknesses and reasons too
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: evals, judges | see: B8
- **What it says:** The lesson's grading prompt asks for one to three strengths, one to three weaknesses, a short explanation and then a score from 1 to 10. It says that without the first three, models tend to fall back on middling scores around 6. It names no model and shows no test behind that figure.
- **Source:** Model based grading, Claude with Amazon Bedrock, https://academy.claude.com/courses/claude-with-amazon-bedrock/model-based-grading, "Implementing a Model Grader". Read in full.
- **Kind:** opinion. Anthropic course material; no data shown.
- **Current?** Asking for evidence before a verdict still matches newer advice (B4). The 1-to-10 scale does not: newer guides and practitioners prefer pass or fail (B6, B8). The course is marked as retiring soon, and its sample code starts Claude's answer for it (prefill), which models from Claude 4.6 on don't accept (`Building on the Claude Platform.md`, B9).
- **Find on page:** "models tend to default to middling scores around 6"

### C. Noise, repeats, and comparing two versions fairly

### C1. Run each case more than once; one run tells you little
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, nondeterminism, agents
- **What it says:** Agent output varies between runs, so measure how often a case succeeds over several trials. pass@k is the chance that at least one of k tries succeeds; pass^k is the chance that all k do, which matters when consistency counts. At 75% per trial, pass^3 is about 42%. The plugin-eval tool runs each case three times by default, and its docs say to confirm any change at three runs before trusting it: "One run of a non-deterministic agent tells you little".
- **Source:** Demystifying evals, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "How to think about non-determinism in evaluations for agents"; Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "How a case is scored" and "Create your first eval suite".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** Current. The plugin docs are the newest source and set three runs as the default. **28 December 2026:** Both pages still say this. For how far identical runs can swing, see F8: 11 of 20 on one run, 6 of 20 on another.

### C2. Report error bars; compare two versions on the same cases (paired)
- **Track:** status: current | by: Anthropic (Evan Miller) | from: anthropic | published: 2024-11-19 | checked: 2026-12-28 | shelf: 365d | about: evals, math
- **What it says:** Anthropic's statistics post treats a score as an estimate, with a standard error and a 95% confidence interval. Cases that share a source are not independent, so cluster the errors; the post says clustered errors can be over three times the naive ones. Average several samples per question to cut noise. When comparing two versions, use paired differences on the same questions, which removes the noise from question difficulty for free. Use power analysis to see whether a small eval can detect the size of difference you care about at all. The post says that with few questions the intervals are wide, so only a large gap shows up and small ones will probably be missed. C9 puts numbers on that.
- **Source:** A statistical approach to model evaluations, https://www.anthropic.com/research/statistical-approach-to-model-evals, Recommendations #1 to #5. Published 19 November 2024. Paper: "Adding Error Bars to Evals" (arXiv:2411.00640). Quote: "Paired-difference analysis thus represents a “free” variance reduction technique".
- **Kind:** Anthropic research
- **Current?** The method is not model-specific. The 2026 eval-audit guide repeats it ("Differences smaller than the run-to-run spread are not meaningful"). Nothing contradicts it.
- **Find on page:** "clustered standard errors on popular evals can be over three times"; "small differences will likely go undetected"

### C3. Check that the eval can detect the change before running it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals
- **What it says:** Before trying to improve a score, compare the noise floor with the room to improve and the smallest gain worth acting on. If the noise is bigger, say so before the full run; cases and repeats are two levers on the same budget. Switch the change off and check the score drops; switch it on and check in the transcripts that it actually kicked in. Recompute headline numbers from the raw per-case grades.
- **Source:** eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, "5. Can it detect the change you're after?"; eval-hillclimb.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md, "Step 0.5: Prove the eval can be climbed". Undated, current generation.
- **Kind:** Anthropic GitHub
- **Current?** Current generation. **28 December 2026:** Opened today: both guides still ask for this after their 22 December update.
- **Find on page:** "Noise floor vs headroom vs the smallest change"; "Prove the eval can detect the win"

### C4. Small differences can be setup noise, not real
- **Track:** status: current | by: Anthropic (Gian Segato) | from: anthropic | published: 2026-02-05 | checked: 2026-12-28 | shelf: 365d | about: evals, benchmarks, coding-agents
- **What it says:** On Terminal-Bench 2.0, the gap between the least and most generous resource settings was 6 points. Time limits and load can matter too, and the author noticed scores shifting with the time of day but did not measure it. Leaderboard gaps under 3 points deserve skepticism until the setups are documented and matched. Run comparisons under identical conditions, at several times.
- **Source:** Quantifying infrastructure noise in agentic coding evals, https://www.anthropic.com/engineering/infrastructure-noise, "Other sources of variance" and "What we recommend". Published 5 February 2026. Quote: "deserve skepticism until the eval configuration is documented and matched".
- **Kind:** Anthropic engineering post
- **Current?** Written about coding benchmarks in early 2026. The point that both arms need the same setup is general. Nothing newer found. **28 December 2026:** Opened today, and a December 2026 Anthropic article still points to it (H2). The 3-point line and the time-of-day caveat were added to the text above.
- **Find on page:** "leaderboard differences below 3 percentage points deserve skepticism"

### C5. Always compare against a baseline: old version, or no change at all
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, skills, plugins
- **What it says:** A high score alone doesn't show that the change helped, because Claude might do as well without it. The plugin-eval tool runs every case with and without the plugin and reports the difference. If a case scores 1.0 both ways, the plugin isn't what made it pass. The skill-creator does the same: the baseline is no skill for a new skill, or a snapshot of the old version when improving one.
- **Source:** Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "The no-plugin baseline"; skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md, "Running and evaluating test cases". Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Build evaluations first" (live doc, undated).
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Current. **28 December 2026:** Opened today. The advice is unchanged. The skill best-practices page still says there is no built-in way to run evaluations, which the skill-creator and plugin-eval pages contradict (see "Where sources disagree"). An earlier note that day said the line was gone; our page reader had missed the box it sits in.
- **Find on page:** "because Claude might do as well without it"; "Before editing, snapshot the skill"; "performance without the Skill"

#### C6. Anthropic's recipe for testing one new rule: 20 cases of each kind, the old version run twice first, and a third of the cases hidden
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, claude-code, instructions
- **What it says:** The recipe is for rules in `REVIEW.md`, the file that guides Claude Code's code review, but the steps would suit other rules too (this file's inference). Collect at least 20 past changes that introduced a bug and as many healthy ones. Run the test twice before changing anything, to see how much the score moves by itself. Keep the model and the cases the same. Once there are 20 buggy cases, the tool holds back about a third and shows only their total score, so you can tell whether the rule works on bugs it wasn't written for. If the review makes fewer comments on healthy changes afterward, check which ones disappeared: some may have been real bugs.
- **Source:** Test and tune code review with /eval-builder, https://code.claude.com/docs/en/eval-builder, "Grow a test set", "Tune REVIEW.md" and "Read eval scores". Read in full.
- **Kind:** documented. Anthropic's advice for its own tool; no data given for why 20.
- **Current?** Yes. It puts C1, C2, C5 and E1 into one procedure. The tool itself is F7.
- **Find on page:** "Aim for at least 20 that introduced a bug"

#### C7. Don't test a reworded line: if a change is too small for your test to see, chance decides whether you keep it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, prompting, instructions
- **What it says:** Before testing a change, ask how many cases show the problem, because a fix can't gain more than that. If even a perfect fix would be smaller than the normal swing between runs, don't spend a round on it. Fix the cause instead: rewrite the section, or add the missing rule or fact. What matters is the size of the effect, not how much text changed; one missing fact can be enough. After two or three rounds with no visible gain, stop and sort the failures (D2), or add cases and repeats. One exception to one change at a time: if many small, unrelated gaps are left, each too small to measure alone, fill them all in one round.
- **Source:** Hill-Climbing on an Eval (eval-hillclimb.md), https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md, "Step 4", "Step 4.5" and "Failure modes to avoid". Those sections read. First added 28 September 2026, updated 22 December.
- **Kind:** documented. Anthropic's guide for its own skill; no data given.
- **Current?** Yes. Adds to C3, which compares the noise with the gain you want, and to E1: one change at a time, but a big enough one.
- **Find on page:** "Changes too small to see."

#### C8. The risk of failures too rare for your test to show could be forecast in one Anthropic study, though often only to within a factor of ten
- **Track:** status: partly | by: Anthropic (Erik Jones, Mrinank Sharma and others) | from: anthropic | published: 2025-02-25 | checked: 2026-12-28 | shelf: 365d | about: evals, alignment, jailbreaks, monitoring, sonnet-3.5, haiku-3
- **What it says:** A test of thousands of prompts can miss a failure that appears among billions. The team measured how likely each prompt was to produce a bad answer, then extended the trend in the worst prompts to larger numbers. For requests about dangerous chemicals, 86% of forecasts of the worst prompt's risk came within a factor of ten, when stretching, for example, from 900 prompts to 90,000. For multiple-choice questions offering a misaligned action, the average error in that risk was 0.05, against 0.12 for a simpler method. The forecasts assume live prompts resemble the test prompts, which someone trying to break the model may not respect.
- **Source:** Forecasting rare language model behaviors, https://www.anthropic.com/research/forecasting-rare-behaviors, read in full; the paper, https://arxiv.org/pdf/2502.16797, setup, results and limits read in part.
- **Kind:** measured. Anthropic on its own models; a preprint. It needs each prompt's chance of failing, from many repeats or the model's internal probabilities, so it suits labs more than a small eval set.
- **Current?** Shown on Claude 3 and 3.5 models. No re-test on newer ones was looked for.
- **Find on page:** "within one order of magnitude"; "average absolute error of 0.05"

#### C9. Twenty test cases reliably show only a big difference: a true gain of about 30 points with three runs each, or about 40 with one
- **Track:** status: current | by: Anthropic (Evan Miller); Anthropic's eval checklist; Wikipedia | from: anthropic | published: 2024-11-01 | checked: 2026-12-28 | shelf: 365d | about: evals, math, nondeterminism
- **What it says:** Miller's paper gives a formula for the smallest true gap a test will catch 80% of the time, when both versions answer the same questions. Put 20 cases into his worked example and it comes to about 42 points with one run per case, 30 with three and 24 with ten (this file's sums). A smaller gain can be real and still be missed. His own examples are bigger: 198 questions catch about 13 points with one run each, and a 3-point gap takes about 1,000 questions, even assuming no variation between runs.
  A check you can do by hand, for pass or fail with one run per case: ignore the cases where both versions did the same, and count those that changed. With fewer than six changes, the result can never pass the usual test for luck (a 5% cut-off). With 20 cases, that means at least six going from fail to pass and none the other way, a 30-point gain. If one case got worse, eight must have got better; if two did, ten (this file's sums).
  Anthropic's checklist has a quicker rule for the margin of error: 1 ÷ √(cases × runs). For 20 cases that is about ±22 points with one run and ±13 with three. It is the more hopeful figure, because it counts a repeat as if it were a new case, and because a true gap only as big as the margin is missed about half the time.
- **Source:** Adding Error Bars to Evals, https://arxiv.org/pdf/2411.00640, section 5 "Power analysis" (equations 9 and 10), that section read; eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, "5. Can it detect the change you're after?"; https://en.wikipedia.org/wiki/McNemar%27s_test, on the exact test for few changed pairs.
- **Kind:** measured. Standard statistics, not an experiment. The figures for 20 cases use the made-up but, he says, reasonable values in Miller's example, where the two versions' scores are moderately alike (correlation 0.5). They are rough at this size: versions that behave more alike can show a smaller gap, and steadier answers help too.
- **Current?** Yes; it is arithmetic and doesn't depend on a model. It fits A1, which says small sets work early because early effects are large, and F8, where one unchanged setup scored 11 and then 6 of 20, a 25-point swing. More runs help only up to a point; after that you need more different cases.
- **Find on page:** "Minimum Detectable Effect from 13.2% to 7.5%"; "Noise floor vs headroom vs the smallest change"; "always exceeds the common significance level 0.05"

### D. Reading results by hand

### D1. Read the transcripts, not just the scores
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, agents, skills
- **What it says:** Reading transcripts is how you tell an agent mistake from a grader mistake. You won't know your graders work unless you read the transcripts and grades from many trials. Scores shouldn't be taken at face value until someone has looked at the details. The skill-creator says the same: "Make sure to read the transcripts, not just the final outputs". The tools post adds: look at what the agent left out, not only what it said.
- **Source:** Demystifying evals, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Step 6: Check the transcripts" and "Step 7: Monitor for capability eval saturation"; skill-creator SKILL.md, "Improving the skill"; Writing effective tools for agents, "Analyzing results".
- **Kind:** Anthropic engineering posts; Anthropic GitHub
- **Current?** Current; repeated across 2025 and 2026 sources.
- **Find on page:** "unless you read the transcripts and grades from many trials"

### D2. When a fix stalls, sort the remaining failures before trying again
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals
- **What it says:** When rounds stop clearing the noise, classify the remaining failures: a real gap in the thing being changed, a grader disagreement, a harness error, a structural limit, or plain variance. Only real gaps respond to more content changes.
- **Source:** eval-hillclimb.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md, "Step 4.5: When the loop stalls, categorize before grinding".
- **Kind:** Anthropic GitHub
- **Current?** Current generation. **28 December 2026:** Opened today: the same sorting step is there after the 22 December update.
- **Find on page:** "When the loop stalls, categorize before grinding"

#### D3. Error analysis: write free notes on real sessions, group them into kinds of failure, count them, then decide what to test
- **Track:** status: current | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals
- **What it says:** Collect traces, the full records of what users asked and what the app did. Someone who knows the subject writes open notes on what went wrong, at first only the first failure in each, since one mistake often causes the next. Then group the notes into kinds of failure and count each; a model can help with that step. The counts show which failures deserve a fix or a test. The authors call this the most important activity in evals. They say error analysis and evaluation together took 60 to 80% of development time in their projects.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "Why is "error analysis" so important" and "How much of my development budget". Those sections read.
- **Kind:** opinion. Practitioners who sell a course and a book on this method; the time share is their own experience.
- **Current?** Yes; the page was updated on 28 November 2026. It turns D1 into a procedure and comes before building any set.
- **Find on page:** "Error analysis is the most important activity in evals"

#### D4. How many to read: about 100 varied sessions, the first 30 without AI suggestions, until nothing new turns up
- **Track:** status: current | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals
- **What it says:** They suggest a pool of at least 100 varied traces for a live app. Note at least the first 30 yourself, because early AI suggestions can bias you. After that an agent can find similar cases for you to accept or reject. Stop when new ones no longer add or change a kind of failure. After a big change, look at 100 or more fresh ones; in between, 10 to 20 a week, mostly the odd ones. For a minimal setup they say 30 minutes on 20 to 50 outputs after each significant change is enough.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "How many examples do I need for an eval?", "How often should I re-run error analysis" and "minimum viable evaluation setup". Those sections read.
- **Kind:** opinion. Rules of thumb; no measurement of how many failures 100 traces reveal.
- **Current?** Yes. These are sessions to read, not test cases to run; A1 and A2 cover the size of a test set.
- **Find on page:** "We recommend reviewing at least 100 traces"

### E. Pitfalls

### E1. Overfitting: one failure rewritten into a whole rule usually makes things worse
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, prompting
- **What it says:** The hill-climb guide calls rewriting a whole prompt around a pattern seen in one failure the most common way to make the score go down. Its other named failure modes include stacking several unrelated edits into one round (you can't tell which part helped), touching held-out data, leaving answers reachable, and trusting implausible jumps in a judge's score. Its guard is a random train/test split: an analyzer reads only the train transcripts, and a change that helps train but not test is reverted. "The split is the only thing standing between a real improvement and an overfit one." If the final gain is within noise, the guide says not to merge it.
- **Source:** eval-hillclimb.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md, "Failure modes to avoid", "Step 3" and "Step 4" and "Step 5".
- **Kind:** Anthropic GitHub
- **Current?** Current generation. **28 December 2026:** Opened today: unchanged on each of these points after the 22 December update. C7 adds a related trap, changes too small to measure. The split is the guide's default, not a rule for every set: with a small set it says not to split, to score every case with more repeats, and to call the result directional.

### E2. Overfitting, as the skill-creator puts it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, skills
- **What it says:** If a skill works only for its test examples, "it's useless." Generalize from feedback rather than making fiddly, overfitted changes. Remove things that aren't pulling their weight. For description tuning it splits about 20 queries 60/40 into train and held-out test and picks the winner by test score, not train score.
- **Source:** skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md, "Improving the skill" and "Description Optimization". Undated; repo checked 31 October 2026.
- **Kind:** Anthropic GitHub
- **Current?** Current. The 3 March 2026 blog post (below) covers description tuning but does not describe the train/test split; only SKILL.md does.
- **Find on page:** "splits the eval set into 60% train"

### E3. A prompt change can pass the evals you ran and still hurt; test line by line on a broad set
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-23 | checked: 2026-12-28 | shelf: 365d | about: evals, instructions, claude-code
- **What it says:** In April 2026 a system-prompt instruction with two limits (25 words between tool calls, 100 words for final answers) passed weeks of internal testing. Then a broader ablation showed a 3% drop on one evaluation for Opus 4.6 and 4.7, and the change was reverted on 20 April. Anthropic's fixes: a broad per-model eval suite for every system-prompt change, continued ablations to measure each line's effect, tooling to review prompt changes, model-specific changes gated to their target models, and soak periods with gradual rollouts. Quote: "We will run a broad suite of per-model evals for every system prompt change".
- **Source:** An update on recent Claude Code quality reports, https://www.anthropic.com/engineering/april-23-postmortem, "A system prompt change to reduce verbosity" and "Going forward". Published 23 April 2026.
- **Kind:** Anthropic engineering post
- **Current?** About Opus 4.6 and 4.7 and Sonnet 4.6. The lesson is about process, not one model. Nothing newer found. **28 December 2026:** The models in the story have been replaced, but the lesson is about how to test, and nothing newer overtakes it.

### E4. Graders that share the drafter's blind spots
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, bias, evals, opus-5.6 | see: Model choice for writing (November 2026) J1
- **What it says:** Several current sources point the same way. Avoid the exact model under test as its own judge (build-eval, eval-audit). Evaluate with a different model where possible (docs). Isolate the grader's context so it can't see the writer's reasoning (Outcomes). Calibrate judges against independent human labels (eval-audit, Demystifying). Read transcripts to catch grader errors (Demystifying). No first-party page measures how much a same-family judge (another Claude model) shares a Claude drafter's blind spots, as against a different vendor's model.
- **Source:** eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, "When the grader is an LLM judge"; Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, the comment in the grading examples. The other points are sourced in B2, B3, B4 and D1.
- **Kind:** Anthropic docs; Anthropic GitHub; Anthropic engineering post
- **Current?** Current. **28 December 2026:** The advice stands, but the last line needs an update: outside Anthropic, Arena found that two Claude judges, Fable 5.1 and Opus 5, rated each other's answers 28 points above people's ratings, against 15 points from the other judges (`Model choice for writing (November 2026).md`, J1). Anthropic's own checklist (eval-audit) also says a judge from the same family tends to prefer answers like its own, and suggests a different family or a small jury for close calls; it gives no figure. Anthropic's own new figure, on Opus 5.6 judging its own kind, is unsettled (`Judging subjective work.md`, G3).
- **Find on page:** "avoid the exact model under test as its own judge"; "evaluate with a different model from the one"

### F. Tools: what exists now (updated 28 December 2026)

### F1. [Replaced 28 Dec 2026, see Prompting A7] The Console evaluation tool and prompt improver docs now redirect; their blog posts are from the Claude 3 era
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2024-07-09 | checked: 2026-12-28 | shelf: never | about: evals, api, prompting | see: Prompting A7
- **What it says:** On 31 October 2026, the old "Using the Evaluation Tool" doc URLs redirected to the general "Define success criteria and build evaluations" page. The "Console prompting tools" page (prompt generator, prompt improver) redirected to "Prompting best practices", and neither target page describes those tools. Search results still list the old titles. The tools were announced in 2024: the Evaluate feature (generate test cases, import CSV, compare prompts side by side, grade on a 5-point scale, version prompts) on 9 July 2024, and the prompt improver on 14 October 2024. The prompt improver adds prefills among its techniques. The current prompting guide says prefills on the last assistant turn are no longer supported from the Claude 4.6 models on.
- **Source:** Evaluate prompts in the developer console, https://claude.com/blog/evaluate-prompts (9 July 2024); Improve your prompts in the developer console, https://claude.com/blog/prompt-improver (14 October 2024); Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (live doc; the prefill note is under output and formatting). Redirects observed 31 October 2026 on https://docs.claude.com/en/docs/test-and-evaluate/eval-tool and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-tools.
- **Kind:** Anthropic news/blog; Anthropic docs
- **Current?** The blog posts were written for Claude 3 and 3.5 models. I could not confirm whether the Console features still exist; the docs no longer describe them. **28 December 2026:** The open question is answered: Anthropic's help article of 19 October 2026 says Workbench is retired, and the playground that took its place can't save prompts or run evals. Both redirects still work the same way today.

### F2. Skill-creator: evals, benchmark with variance, blind comparator, isolated parallel runs
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-03 | checked: 2026-12-28 | shelf: 120d | about: skills, evals, plugins, claude-code
- **What it says:** Anthropic's skill-creator plugin (updated 3 March 2026) writes evals for a skill and runs each test case in its own clean-context subagent, with and without the skill (or old against new version). A grader agent checks assertions and records evidence. A benchmark gives pass rate, time and tokens as mean ± standard deviation, plus the difference. An analyst pass flags assertions that always pass and flaky evals. An optional blind comparator judges two outputs without knowing which version made which. There is also a browser viewer for human review. The skill itself says subjective qualities such as writing style are better judged by a human than by assertions.
- **Source:** Improving skill-creator: Test, measure, and refine Agent Skills, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, published 3 March 2026; skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md, "Step 2: draft assertions", "Step 4", "Advanced: Blind comparison"; Extend Claude with skills, https://code.claude.com/docs/en/skills, "Run evals with skill-creator" (live doc; section read in full 28 December 2026).
- **Kind:** Anthropic news/blog; Anthropic GitHub; Anthropic docs
- **Current?** Current. In Claude Code it installs with `/plugin install skill-creator@claude-plugins-official` (skills page, "Run evals with skill-creator"). The session running this research also lists skill-creator as an available skill. **28 December 2026:** Opened today: the blog post, the skill file and the Claude Code page still describe this.
- **Find on page:** "each in a clean context with its own token"; "mean ± stddev and the delta"; "automates the comparison loop inside Claude Code"

### F3. Claude Code plugin evals: `claude plugin eval` (early access has ended, see F6)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, evals, claude-code | see: F6
- **What it says:** A shell command runs a plugin's cases in fresh, isolated, non-interactive sessions. It runs each case three times with and three times without the plugin, scores six grader types (regex, tool used, tool order, file exists, model judge, comparison with a reference transcript), and writes an HTML report showing the judge's votes and evidence. `claude plugin eval init` interviews you and drafts cases and graders. There are no custom-code graders. The judge defaults to the model Claude Code uses for background tasks, and `--judge-model` changes it.
- **Source:** Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "How an eval run works", "Choose and weight graders", "Read the results", "Troubleshooting" ("plugin eval is currently in early access"). Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; early access. **28 December 2026:** How it works is unchanged, but it is no longer in early access: the docs now call it generally available (F6).
- **Find on page:** "each case runs three times by default"

### F4. Claude API skill: `/claude-api build-eval` and `/claude-api hillclimb`
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, api, skills | see: F8
- **What it says:** The Claude API skill in Anthropic's skills repo has three eval guides (build, audit, hill-climb), cited throughout this file. They tell Claude to get the user's sign-off on inputs and grading before paid runs, keep errors separate from real failures, save full traces for every case and repeat, and report absolute numbers with intervals.
- **Source:** https://github.com/anthropics/skills/tree/main/skills/claude-api/shared/evals (files build-eval.md, eval-audit.md, eval-hillclimb.md); the sign-offs are in https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md. Undated; current-generation model names.
- **Kind:** Anthropic GitHub
- **Current?** Current generation. **28 December 2026:** The three guides are still there, updated on 22 December for the 5.6 models, but the folder also holds a fourth, on cutting cost (F8).
- **Find on page:** "eval-hillclimb.md"; "There are two sign-offs you always need"

### F5. Prompt versioning with a pinned version and a regression check (Managed Agents cookbook)
- **Track:** status: current | by: Anthropic (Mark Nowicki) | from: anthropic | published: 2026-04-07 | checked: 2026-12-28 | shelf: 120d | about: managed-agents, evals, prompting
- **What it says:** A tutorial scores an agent's prompt version 1 on 20 labelled cases, ships version 2, re-scores it, finds a regression in one category (billing went from 4/5 to 2/5), and rolls back by re-pinning version 1. Its advice: callers pin an explicit version, and the pinned version number is the gate for prompt changes. For higher stakes, send part of the traffic to the new version first. "Treat the pinned version number as the gate for changing prompts."
- **Source:** Managed Agents tutorial: prompt versioning and rollback, https://platform.claude.com/cookbook/managed-agents-cma-prompt-versioning-and-rollback, "Score version 2", "Roll back", "Recap". Published 7 April 2026.
- **Kind:** Anthropic docs (cookbook)
- **Current?** Examples run on claude-sonnet-4-6. It runs each case once, which the plugin-eval docs call noisy. **28 December 2026:** Opened today: the same example and advice, now run on `claude-sonnet-5-5` instead of 4.6. It still scores each case only once.

#### F6. `claude plugin eval` is now open to everyone, and it may put its report on claude.ai as a private page
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, skills, evals, claude-code
- **What it says:** The docs now treat "early access" as a message that only an outdated version shows. It needs Claude Code v2.1.269 or later. You can ask Claude to set up the tests in a session that is already open. If you run it yourself while signed in with a Claude subscription, and artifacts are available to you, the report is also published as a private artifact; `--no-publish` keeps it on your computer. A run that Claude starts for you stays local. Every run uses up your plan or API credit, and with the default settings one case means six runs.
- **Source:** Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "Requirements", "Create your first eval suite", the HTML report section and "Troubleshooting". Those parts read.
- **Kind:** documented. Anthropic on its own tool.
- **Current?** Yes. It updates F3, which said early access; how the test runs and scores is the same as there.
- **Find on page:** "Your build predates general availability of the command"

#### F7. Claude Code's `/eval-builder` checks its code review against bugs your own project had before
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, claude-code, coding-agents, opus-5
- **What it says:** It finds past changes that introduced a bug you later fixed, plus similar healthy ones, and you confirm them. Then it runs `/code-review` on each, three times by default. You get two numbers: how many known bugs were caught (a bug counts only if more than half the reviews call it important) and how many comments a healthy change gets. It then helps you add rules and test them (C6). It can also test a custom classifier for Claude Approvals, which decides on code changes. It is in public beta and needs a Claude subscription (API keys don't work), Claude Code v2.1.346 or later, telemetry left on, and, for code review tests, a session model other than Opus 5.
- **Source:** Test and tune code review with /eval-builder, https://code.claude.com/docs/en/eval-builder, "Requirements for /eval-builder", "Run an eval" and "Read eval scores". Read in full.
- **Kind:** documented. Anthropic on its own tool.
- **Current?** Yes, public beta on 28 December 2026. Adds to the tools in F2 to F6. The page doesn't say why Opus 5 is excluded.
- **Find on page:** "/eval-builder is in public beta"

#### F8. To cut cost, clean up the old prompt first, then try a stronger model at lower effort, and rerun the winner before trusting it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: evals, pricing, effort, model-choice, prompting, api
- **What it says:** A fourth guide in the Claude API skill covers using a test set to lower cost while keeping quality. First check that caching works, since a broken cache distorts every cost figure. Remove dated instructions before comparing models, because newer models follow them more literally and the comparison can come out wrong. Then set the quality you need and look for the cheapest setup that reaches it; often that is a stronger model at lower effort, which tends to spend fewer tokens on the same task. The guide says this depends on the task, so test it on yours. Run a narrow winner again: in one of Anthropic's cases a setup solved 11 of 20 when it was picked, then 11, 6 and 11 on three identical runs. Its verdict there: the cost cut was real, quality was about the same as before, and results were less steady.
- **Source:** Cost-reduction search (cost-hillclimb.md), https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/cost-hillclimb.md, "The search order", Steps 0 to 2. Those steps read, the rest skimmed. First added 28 September 2026, last changed 1 December.
- **Kind:** measured. Anthropic on its own models, in two projects it doesn't name; the guide says to measure again on your own test.
- **Current?** Yes as a method. It was last changed before the 5.6 models came out. Adds to F4 and gives C1 a real example. For other ways to cut cost see `Building on the Claude Platform.md`, G8.
- **Find on page:** "drew 6 of 20 later on the identical configuration"

#### F9. Husain tried `/claude-api build-eval`: good at finding problems, too quick to build a test before he had read the data
- **Track:** status: partly | by: Hamel Husain | from: expert | published: 2026-09-30 | checked: 2026-12-28 | shelf: 120d | about: evals, judges, claude-code, api | see: F4
- **What it says:** On conversations from an apartment-leasing assistant, the tool offered a list of possible failures and asked him to pick one before he had read any. It asked him to approve labels in long text files, and it put four different failures into one check. He also found it the best he had seen at spotting issues in one go. He said he would hold off for now, and that its author had promised changes.
- **Source:** Claude's new auto eval tool, https://hamel.dev/blog/posts/claude-auto-evals/. Read in full.
- **Kind:** reported. One trial on one dataset. He offers a competing set of eval skills, and his site says he works on evals at OpenAI.
- **Current?** Partly: this was the first version. Anthropic updated the guide on 22 December, and it was not tried again here. On 28 December it still showed inputs in a text file by default, but had you review graded examples in a clickable report. Read some conversations yourself (D3) before choosing what it should test.
- **Find on page:** "It pushes you to create an eval before looking at data"

#### F10. Husain: the main eval tools are much alike, so build your own screen for reading results
- **Track:** status: current | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals
- **What it says:** The vendors he meets most are LangSmith, Arize and Braintrust. He finds their core features very similar and, when helping clients choose, weighs support above features. They record sessions, track scores and queue work for human labelling well. Expect to fill gaps in grouping failures, checks for your own product and exporting data in bulk. They call a custom labelling screen, built with a coding agent, the most useful single investment. A 2025 panel on the three tools valued low friction, support for human review, user control and easy export. It distrusted a feature that wrote its own rubric and then scored with it.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "favorite eval vendor", "custom annotation tool" and "What gaps in eval tooling"; Selecting The Right AI Evals Tool, https://hamel.dev/blog/posts/eval-tools/, 1 October 2025. Those parts read.
- **Kind:** opinion. The three vendors took part in the panel, which was part of his paid course. His site says he works at OpenAI, which has agreed to buy another eval tool, Promptfoo (F11).
- **Current?** The advice is current; the panel's notes on each tool are from mid-2025, and he says to take them with a grain of salt.
- **Find on page:** "I have no favorite vendor"; "beware of proprietary DSLs"

#### F11. OpenAI set 30 November 2026 as the end of its hosted Evals tool; two open-source eval tools got new owners
- **Track:** status: current | by: OpenAI; Promptfoo (Ian Webster, Michael D'Angelo); ClickHouse | from: outside | published: 2026-06-03 | checked: 2026-12-28 | shelf: 120d | about: evals, openai
- **What it says:** OpenAI announced on 3 June 2026 that its Evals API and dashboard, Datasets, prompt optimizer and graders for evals would shut down on 30 November, and named Promptfoo as the replacement. Promptfoo had said on 9 March that it agreed to be bought by OpenAI, and that it would stay open source and keep supporting other companies' models. ClickHouse, a database company, said on 16 January that it had bought Langfuse. Its core stays under the open MIT license, and you can still run it yourself.
- **Source:** Deprecations, https://developers.openai.com/api/docs/deprecations, the 3 June 2026 entry; Promptfoo is joining OpenAI, https://www.promptfoo.dev/blog/promptfoo-joining-openai/, read in full; https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability, partly read.
- **Kind:** documented. Each company about itself, including its promises.
- **Current?** The shutdown date has passed; whether the tool went dark that day was not tested. No announcement that the Promptfoo purchase has closed was found on 28 December 2026.
- **Find on page:** "Datasets, prompt optimizer, and graders for eval workflows"; "agreed to be acquired by OpenAI"; "ClickHouse has acquired Langfuse"

### G. Agents, harnesses and removing parts

### G1. Evaluating an agent means evaluating the model and the harness together
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals, agents, harness
- **What it says:** The Demystifying post defines the agent harness (scaffold) as what lets a model act as an agent, and says an agent eval measures the harness and model together. It cites a case where fixing rigid grading, unclear specs and a too-constrained scaffold took Opus 4.5 from 42% to 95% on CORE-Bench, and METR finding tasks that penalized models for following instructions.
- **Source:** Demystifying evals, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "The structure of an evaluation" and "Design the eval harness and graders" (step 5).
- **Kind:** Anthropic engineering post
- **Current?** Opus 4.5 era. Nothing newer contradicts it.
- **Find on page:** "evaluating the harness and the model working together"

### G2. Remove harness parts one at a time and measure each
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: harness, agents, evals, opus-4.5, opus-4.6
- **What it says:** When Opus 4.6 arrived, a first attempt to simplify the harness radically didn't match the original's performance, and it was unclear which parts were load-bearing. The author then removed one component at a time and measured the effect. The sprint structure went; the planner and the evaluator stayed. Whether the evaluator is worth its cost depends on whether the task is beyond what the model does reliably alone: "the evaluator is not a fixed yes-or-no decision."
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, "Iterating on the harness" and "Removing the sprint construct". Published 24 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written about Opus 4.5 and 4.6. Current Opus 5.5 pages carry similar points. The migration guide says instructions tuned for earlier models may no longer be needed, and suggests removing scaffolding that forces progress updates. The Opus 5.5 prompting page says to re-test scaffolding built for visual inputs on earlier models, and to check whether thinking-disabled workarounds are still needed. Nothing newer contradicts it. **28 December 2026:** Removing one part at a time is still sound advice. Which parts turned out to matter was shown only on Opus 4.5 and 4.6, both since replaced, and no re-test was found.

### G3. Evals can show when a skill or instruction is no longer needed
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-03 | checked: 2026-12-28 | shelf: 365d | about: skills, evals, claude-lineup
- **What it says:** For skills that add a capability, if the base model passes the evals without the skill loaded, the skill's techniques may now be part of default behavior. The skill isn't broken, but it may no longer be needed. Process skills ("encoded preference", sequencing steps the model can already do) need testing for a different reason: whether they are followed faithfully.
- **Source:** Improving skill-creator, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, the section on capability-uplift and encoded-preference skills. 3 March 2026.
- **Kind:** Anthropic news/blog
- **Current?** Current. **28 December 2026:** Opened today: the post still says this. It is about what to check when any new model arrives, so it isn't tied to one.
- **Find on page:** "starts passing your evals without the skill loaded"

### G4. Re-run your own evals when the model or effort level changes
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, effort, prompting, claude-lineup, opus-5.5, opus-5.6 | see: Current models J1
- **What it says:** The Opus 5.5 pages say to test several effort levels on your own evals rather than carrying settings over. Instructions tuned for earlier models may no longer be needed, and changes should be tested before switching. The general prompting guide says a technique measured on one model should be re-checked "against your own evals" before use on another.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Calibrate effort" (live doc, undated, mid to late 2026); Claude Opus 5.5 migration guide, https://platform.claude.com/docs/en/models/opus-5-5/migration-guide, "Migrating to Claude Opus 5.5 from Claude Opus 5" (live doc, undated); Prompting best practices (above), "General principles" (opening).
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5). **24 December 2026:** Opus 5.6 has replaced 5.5, and its page says the same: levels don't match across models, so test again (`Current models.md` J1). What six companies do is in section H. **28 December 2026:** Testing again on every new model still holds, and the Opus 5.6 page asks for it: start at medium and try several effort levels. What changed is the advice on old instructions: coming from Opus 5.5, keep your prompts and change only what misbehaves.

### G5. An eval set needs an owner and ongoing upkeep
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 365d | about: evals
- **What it says:** "An eval suite is a living artifact that needs ongoing attention and clear ownership to remain useful." The post says the approach it found most effective was a dedicated team owning the core eval infrastructure, with domain experts and product teams contributing most of the tasks.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Going from zero to one" > "Step 8: Keep evaluation suites healthy long-term through open contribution and maintenance". Published 9 January 2026. Read 18 November 2026; quote confirmed by separate targeted fetches (the ownership model is from the summarizing fetch).
- **Kind:** Anthropic engineering post
- **Current?** As above. **28 December 2026:** Opened today: the page still says this, and the December 2026 article in H2 gives the same advice from outside teams.

### H. Added 24 December 2026

### H1. After each mend, keep the new version only if it wins a blind test against the old one, and cap the rounds
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: evals, judges, subagents, opus-5.6
- **What it says:** In Anthropic's example (a video made by code), fresh subagents that hadn't worked on it noted what looked wrong. The model then mended the worst part and ran a blind test of new against old, "keeping the new one only if it won". For anything people will see, it offers a sample prompt (a colleague's, for 3D scenes): treat the finished work as a first draft, with a fresh, picky critic, then one more full pass, then a line on what is still weak. Set a limit on rounds; its example is two at most.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, "Use subagents for review". 21 December 2026, read 24 December 2026.
- **Kind:** Anthropic developer blog
- **Current?** Yes, Opus 5.6 (the example also used 5.5). New beside sections B and C, which have the blind comparison and the baseline: the old version stays unless the new one wins, one mend at a time, with a cap. Video, web pages and 3D scenes, not writing; no success rate is given.

### H2. A new model is tested on your own real work, at every effort level, several times each
- **Track:** status: current | by: Anthropic (Sara Mote) | from: anthropic | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: evals, effort, model-choice, opus-5.5, opus-5
- **What it says:** How six teams do it (a trading firm, a hedge fund, a consultancy, three software companies): real tasks, graded to the standard their own people must meet, with experts writing the tasks and rubrics; every effort level tried again when a model changes (at Optiver, Opus 5.5 at medium matched Opus 5 at extra-high, 75.7% against 75.0%); speed, cost and spread scored beside quality; tasks every model passes retired. One tester, from Box: "repeated runs tell you what it will do".
- **Source:** How to evaluate new models: four best practices from six teams, https://claude.com/resources/articles/how-teams-evaluate-new-models, by Sara Mote. 17 December 2026, read 24 December 2026.
- **Kind:** Anthropic (claude.com) article; the customers' own figures
- **Current?** Yes; the figures are Opus 5.5 against Opus 5. Finance, code and business documents, not prose writing. New beside "Re-run your own evals" (section G), which rests on docs pages alone. **28 December 2026:** The method holds for any new model. The figures compare Opus 5.5 with Opus 5, and Opus 5.6 has since replaced 5.5, so don't use them to pick a model or effort level. Not every team does all of this: the five runs at each effort level were Optiver's, the study of consistency was Box's, and retiring tasks is Rogo's practice.

### I. After launch: watching a feature people use

#### I1. Anthropic: tests before launch are one layer; add monitoring, A/B tests, user feedback and reading transcripts
- **Track:** status: current | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 120d | about: evals, monitoring, agents
- **What it says:** No single layer catches everything. Automated evals run before launch and on every change, but can give false confidence if they don't match real use. Monitoring shows what really happens, but only after users hit the problem, and there is no answer key to grade against. A/B tests (two versions given to different users) measure real outcomes, but take days or weeks and enough users. User feedback is sparse, leans toward severe problems and rarely says why. Their routine: sort feedback constantly, read sample transcripts every week, and A/B test significant changes once there is enough traffic.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "How evals fit with other methods". That section read.
- **Kind:** opinion. Anthropic engineering advice.
- **Current?** Yes. For weeks of worse answers that Anthropic's own tests missed, see `Building on the Claude Platform.md`, G16.
- **Find on page:** "Like the Swiss Cheese Model from safety engineering"

#### I2. No way of picking sessions to read finds everything, so keep some random ones in every batch
- **Track:** status: current | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals, monitoring
- **What it says:** A small random sample misses rare cases. Grouping similar sessions depends on how you group them. Sorting by extremes, such as slow answers, may turn up nothing wrong. An automatic flag favors failures it already knows. Negative feedback misses what users don't report. Explore widely at first and lean on such signals later. For a rare failure, search for signs that go with it, such as retries, very long sessions or a certain order of tool calls.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "How can I efficiently sample production traces for review?" Section read.
- **Kind:** opinion. Practitioners; the limits follow from how each method works.
- **Current?** Yes; the page was updated in November 2026.
- **Find on page:** "Keep some random traces in every batch"

#### I3. Use a small chosen set before release and samples of live use after it, and feed new failures back into the set
- **Track:** status: current | by: Hamel Husain and Shreya Shankar | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 120d | about: evals, monitoring
- **What it says:** The set that runs before each release is small (often 100 or more cases), covers main features, past bugs and known edge cases, and relies on code checks where it can. Live, you usually have no right answer to compare with, so model judges do more of the work, after the fact. One example schedule: cheap checks on every session, an expensive judge on a nightly sample. Track a range for each live score, not just a number, and look into it when the low end crosses your limit. A guardrail is different: it can block an answer before the user sees it, so it must be fast and rarely wrong, which almost always rules out a slow model judge.
- **Source:** AI Evals: Everything You Need to Know, https://hamel.dev/blog/posts/evals-faq/, "CI/CD vs. monitoring production", "How often should I run my evals?" and "guardrails & evaluators". Those sections read.
- **Kind:** opinion. Practitioners. They give no standard share of traffic to sample.
- **Current?** Yes; general practice, not tied to a model.
- **Find on page:** "track confidence intervals for production metrics"

#### I4. Cursor judges live quality by how much of the agent's code is kept and by what users say next
- **Track:** status: current | by: Cursor (Stefan Heule, Jediah Katz) | from: outside | published: 2026-04-30 | checked: 2026-12-28 | shelf: 120d | about: evals, monitoring, agents, harness, coding-agents
- **What it says:** Besides offline benchmarks, Cursor A/B tests versions of its agent's harness (the software around the model) on real use. Keep Rate is the share of the agent's code changes still there after set periods. A model also reads the user's reply: moving on to the next feature counts as success, pasting an error trace as failure. In one test a costlier model for summarizing context made a negligible difference, so they dropped it.
- **Source:** Continually improving our agent harness, https://cursor.com/blog/continually-improving-agent-harness, "Two ways of assessing harness changes". Section read.
- **Kind:** reported. A company on its own practice; it doesn't show how well these signals match real quality.
- **Current?** As of April 2026. The idea carries over: look for something users do when the answer was good (this file's reading).
- **Find on page:** "Keep Rate"; "pasting a stack trace"

#### I5. Cursor raises an alarm on any unknown tool error past a fixed rate, and on normal ones only when they jump
- **Track:** status: current | by: Cursor (Stefan Heule, Jediah Katz) | from: outside | published: 2026-04-30 | checked: 2026-12-28 | shelf: 120d | about: monitoring, agents, harness
- **What it says:** Cursor treats every unknown tool error as its own bug, so a tool that passes a fixed rate sets off an alert. Some errors are expected, such as the model asking for a file that doesn't exist or a provider being down. Those set off an alert only when they rise well above their usual level, kept separately for each tool and each model because models fail at different rates. A weekly automated agent also searches the logs for new or rising problems and files tickets.
- **Source:** Continually improving our agent harness, https://cursor.com/blog/continually-improving-agent-harness, "Tracking and repairing degradations". Section read.
- **Kind:** reported. A company on its own system. It says error rates only hint at quality.
- **Current?** As of April 2026. Whether errors should stay in the agent's view is a separate dispute (`Agent harnesses and long-running agents.md`, D7).
- **Find on page:** "compute baselines per-tool and per-model"

#### I6. Spotify: skipping the A/B test and shipping on evals alone takes assumptions that are hard to check
- **Track:** status: current | by: Spotify Engineering | from: outside | published: 2026-11-19 | checked: 2026-12-28 | shelf: 365d | about: evals, monitoring, judges
- **What it says:** To limit the risk, you need many similar past changes with both eval and live results, and new changes must follow the same pattern. Noise can hide a real link: in the worked example, a simple estimate says evals explain 24% of the variation in live results when the true figure is 60%. Mixing different kinds of change can show a link that isn't there. A judge that is equally biased toward both versions does no harm to the comparison; one that favors a version can make the worse one look better. Their rule: decide on evals only when the result is strong, A/B test the middle, and still A/B test a few of the rest at random. Spotify itself keeps pairing evals with live tests.
- **Source:** When Can You Ship on Offline Evals Alone?, https://engineering.atspotify.com/2026/11/when-can-you-ship-on-offline-evals-alone. Post read in full; the paper behind it was not.
- **Kind:** opinion. A statistical argument with a worked example, not a count of real launches.
- **Current?** Yes; November 2026.
- **Find on page:** "when the true figure is 60%"

#### I7. A monitoring company argues that for agents, live signals matter more than tests before launch
- **Track:** status: disputed | by: Raindrop (Ben Hylak) | from: outside | published: 2025-09-05 | checked: 2026-12-28 | shelf: 120d | about: evals, monitoring, agents | see: I8
- **What it says:** Hylak says eval sets mostly collect failures you already know, and that agents can go down too many paths to test but not too many to watch. He suggests about 100 cases as a basic safety check, then release to a small share of users and watch for frustration, regenerated answers and loops against a baseline. He says model judges on live traffic are costly and unreliable, and can't find patterns across many sessions. He still calls evals important, and Raindrop uses them.
- **Source:** Thoughts on Evals, https://www.raindrop.ai/blog/thoughts-on-evals. Read in full.
- **Kind:** opinion. Raindrop sells monitoring, and he was answering a rival that sells evals; he says he has an incentive.
- **Current?** Disputed (I8). An argument from September 2025. Anthropic (I1) and Spotify (I6) use both.
- **Find on page:** "The agents are too much to test"

#### I8. Shankar: teams that say they skip evals are doing them informally, and new teams can least afford to
- **Track:** status: disputed | by: UC Berkeley (Shreya Shankar) | from: expert | published: 2025-09-05 | checked: 2026-12-28 | shelf: 365d | about: evals | see: I7
- **What it says:** She counts any systematic check of quality as an eval, including reading outputs and using your own product every day. A lighter process can work in two cases: the task is already well covered in the model's training, as coding is, or the team knows the subject deeply and uses its own product constantly. Teams new to building with AI may have neither.
- **Source:** In Defense of AI Evals, for Everyone, https://www.sh-reya.com/blog/in-defense-ai-evals/. Read in full.
- **Kind:** opinion. She co-teaches a paid evals course.
- **Current?** Disputed (I7), though partly over the word: I7 means tests run before launch, and she means any systematic check.
- **Find on page:** "they are usually lying to themselves"

## Changes since the 30 October notes

- **Confirmed:** "20-50 simple tasks drawn from real failures is a great start" and "grade what the agent produced, not the path it took" (Demystifying evals); "evaluate with a different model" (docs page, still current, now with Opus 5.5 examples); "strip parts as models improve" (harness design post).
- **Refined:** The 30 October notes quote only "20-50". The newer Claude API eval guide says 15 to 100 and warns that under 15 cases one flaky case swings the score. It gives a noise-floor formula that, for about 10 single-run cases, means differences smaller than about 30 points can't be told apart from noise.
- **Refined:** Demystifying's advice to grade outcomes rather than paths now sits beside plugin-eval advice to pair one grader on the result with one on the steps. The point is avoiding rigid path checks, not ignoring the process.
- **Added:** The harness-design post's method is to remove one component at a time, after an all-at-once simplification failed. The 30 October notes give only the principle.
- **Added:** The April postmortem, cited on 30 October for the brevity cap, is also a lesson about testing. The line passed weeks of internal evals, and only a broader ablation found the 3% drop. Anthropic now runs broad per-model evals and line-by-line ablations for every system-prompt change.
- **Added:** The "different model" advice has a softer form in newer sources: "avoid using the exact model-under-test as its own judge" (build-eval), and Outcomes uses the same model in a separate, fresh context.

## Where sources disagree

- **Is there a built-in way to test a skill?** The skill best-practices page says there isn't one yet. But Anthropic's skill-creator runs test cases with and without a skill, and `claude plugin eval` does the same for a plugin (C5, F6). Go by the tools: they exist and are documented.
- **How many cases.** The docs page ("Define success criteria and build evaluations") says to prioritize volume over quality, with example sets of 50 to 1,000 auto-graded cases. Demystifying says 20 to 50 tasks from real failures is a great start, and small samples are enough early because effects are large. The Claude API build-eval guide says 15 to 100, with under 15 too noisy. The skill-creator starts with 2 or 3 test prompts, and the skill best-practices page with 3 scenarios. `/eval-builder` wants at least 20 buggy and 20 healthy changes before you test a rule (C6). Reading them together: the small numbers are for getting started and spotting large effects; the large ones are for measuring small differences. C9 shows what about 20 cases can and can't reveal.
- **Write evals first, or wait for failures.** Anthropic, and Eugene Yan before he joined it, say to write evals for a planned ability before it works (A13). Husain and Shankar say generally not to, because you can't guess how a model will fail (A12). Both agree on collecting real failures. Writing the test first suits a goal you can state exactly (this file's reading).
- **How many human labels to check a judge.** Anthropic says a few dozen (B2). Husain and Shankar say 100 to 200 for each kind of failure, and Yan 200 or more in all (B10). None shows data for its number. A few dozen can expose a bad judge; it can't measure a good one precisely (this file's reading, from B14).
- **Correcting a judge's score.** One group recommends a simple formula, because it stays right when the mix of good and bad answers shifts (B14). Another finds that formula too imprecise on real data, with weak judges and about 40 to 50 labels, and prefers newer methods (B15). With few labels, grading by hand may beat both the judge and the simple formula (B16).
- **Ready-made scores.** Husain and Shankar say similarity scores such as ROUGE give false confidence (B17); Anthropic's docs still show them as examples (B18).
- **Tests before launch, or watching live use.** Raindrop, which sells monitoring, says live signals matter more for agents (I7). Shankar, who teaches evals, says every successful product does evals somehow, and that dismissing them hurts new teams most (I8). Anthropic and Spotify do both (I1, I6).
- **Judge model.** The docs page calls a different model from the generator "generally best practice". Its own code examples still use one model for both. build-eval and eval-audit say to avoid the exact model under test, and eval-audit suggests a different family of models for close calls. The Outcomes cookbook's grader uses the same model and tools as the writer, and relies on a separate, fresh context and a strict rubric instead. Plugin evals default to Claude Code's background model as judge, but warn that a small judge can mark correct answers wrong. Husain and Shankar say the same model is usually fine if it matches human labels on examples it wasn't tuned on (B10).
- **One judge or several.** Demystifying and eval-audit prefer a separate judge for each quality. Husain, Shankar and Yan agree (B10). Anthropic's 2025 post on its research agent found one judge with one prompt the most consistent. The jobs differed, and no Anthropic page tests one against the other (B2; `Judging subjective work.md`, D2).
- **Human grading.** The docs page says to avoid human grading where possible. Demystifying and eval-audit treat humans as the gold standard for calibrating model judges. The skill-creator says subjective qualities like writing style are better judged by a human than by assertions. These can fit together (this file's reading): people check the judge on a sample, and the judge does the volume.

## What first-party sources don't cover

- **Evals for subjective long-form writing** (pieces judged by human readers). The closest material: Demystifying's section on research agents (quality depends on context, experts may disagree, calibrate rubrics often against expert judgment), the harness-design post's graded design criteria with few-shot calibration, and the skill-creator's advice to have humans judge style. Searches tried: "anthropic evaluating writing quality eval rubric", and reading the Demystifying and harness-design posts in full.
- **How to run evals of CLAUDE.md or instruction-file changes inside the Claude app with a linked folder.** First-party eval tooling is CLI (`claude plugin eval`), API (cookbooks, Claude API skill) or a Claude Code plugin (skill-creator). `/eval-builder` (F7) covers `REVIEW.md` only. None describes running from the Claude desktop app's folder mode. Searches tried: "claude plugin eval", "skill-creator evals", and the Claude Code best-practices page.
- **How much a different Claude model shares a Claude drafter's blind spots, compared with a different vendor's model (for example Gemini).** No first-party measurement found. Arena, an outside group, has measured something close to it (E4).

Not found anywhere, including outside Anthropic (28 December 2026):

- **Whether teams that use evals build better products than teams that don't.** No careful comparison found.
- **What share of live sessions to check.** Vendor blogs give figures such as 2 to 10% of traffic; the researcher found no study behind them, and they were not checked again.
- **How Anthropic uses what users do in Claude Code or the apps to judge quality.** Not searched in depth.
- **The book *Evals for AI Engineers* by Shankar and Husain (2026)** could not be read, so nothing here rests on it.

Two earlier gaps are closed: the Console's Evaluate feature is retired (F1), and the repository's history dates the eval guides to 28 September 2026 (A2).

## Not first-party (optional)

Two papers noted in October. Newer outside findings are in sections A, B, D, F and I.

- **LLM judges have position, verbosity and self-enhancement biases.** Strong judges such as GPT-4 agreed with human preferences over 80% of the time, about the level at which humans agree with each other. Source: Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", https://arxiv.org/abs/2306.05685, NeurIPS 2023 Datasets and Benchmarks Track (v4, 24 December 2023). Peer-reviewed. It predates current models; it backs the first-party advice to randomise order and discourage rewarding length.
- **Models recognize and favor their own writing.** Out of the box, models could tell their own outputs apart better than chance. In fine-tuned models, how well a model recognized its own text correlated linearly with how strongly it preferred it, and the controlled experiments suggest the link is causal. Source: Panickssery, Bowman and Feng, "LLM Evaluators Recognize and Favor Their Own Generations", https://arxiv.org/abs/2404.13076 (v1, 15 April 2024). The arXiv page does not show a peer-reviewed venue (unverified). Co-author Samuel R. Bowman has worked at Anthropic; the page shows no affiliations, so it is not counted as an Anthropic paper here. The abstract names GPT-4 and Llama 2.

## Sources

Added 28 December 2026, all opened that day; each finding says how much was read:

- Hamel Husain and Shreya Shankar, https://hamel.dev/blog/posts/evals-faq/ (18 September 2026, updated 28 November); Husain, https://hamel.dev/blog/posts/llm-judge/, https://hamel.dev/blog/posts/eval-tools/, https://hamel.dev/blog/posts/claude-auto-evals/ and, with Antaripa Saha, https://hamel.dev/blog/posts/decision-model-evals/.
- Shreya Shankar, https://www.sh-reya.com/blog/in-defense-ai-evals/; Eugene Yan, https://eugeneyan.com/writing/product-evals/ and https://eugeneyan.com/writing/eval-process/.
- Papers: https://arxiv.org/html/2404.12272, https://arxiv.org/html/2511.21140v4, https://arxiv.org/html/2601.05420, https://arxiv.org/pdf/2411.00640 (section 5).
- Companies: https://cursor.com/blog/continually-improving-agent-harness, https://engineering.atspotify.com/2026/11/when-can-you-ship-on-offline-evals-alone, https://www.raindrop.ai/blog/thoughts-on-evals, https://developers.openai.com/api/docs/deprecations, https://www.promptfoo.dev/blog/promptfoo-joining-openai/, https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability.
- Definition of kappa: https://en.wikipedia.org/wiki/Cohen%27s_kappa. Test for paired results: https://en.wikipedia.org/wiki/McNemar%27s_test.

Earlier:

- Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, 21 December 2026, read 24 December 2026.
- How to evaluate new models: four best practices from six teams, https://claude.com/resources/articles/how-teams-evaluate-new-models, 17 December 2026, read 24 December 2026.
- Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, 9 January 2026, read 31 October 2026.
- Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (also served at /define-success), live doc, read 31 October 2026.
- A statistical approach to model evaluations, https://www.anthropic.com/research/statistical-approach-to-model-evals, 19 November 2024, read 31 October 2026.
- Building an Eval for a Claude-Powered Application, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md (read via raw.githubusercontent.com), undated, read 31 October 2026.
- eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md (read via raw), undated, read 31 October 2026.
- eval-hillclimb.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md (read via raw), undated, read 31 October 2026.
- skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md (read via raw), undated, read 31 October 2026.
- Improving skill-creator: Test, measure, and refine Agent Skills, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, 3 March 2026, read 31 October 2026.
- Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, live doc, read 31 October 2026.
- Extend Claude with skills, https://code.claude.com/docs/en/skills ("Run evals with skill-creator"), live doc, partly read 31 October 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices ("Give Claude a check to run", "Deterministic and non-deterministic instructions"), live doc, read 31 October 2026. Used for context only; it has no eval-specific guidance beyond the 30 October notes.
- Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, live doc, read 31 October 2026.
- Outcomes: agents that verify their own work, https://platform.claude.com/cookbook/managed-agents-cma-verify-with-outcome-grader, 3 May 2026, read 31 October 2026.
- Managed Agents tutorial: prompt versioning and rollback, https://platform.claude.com/cookbook/managed-agents-cma-prompt-versioning-and-rollback, 7 April 2026, read 31 October 2026.
- An update on recent Claude Code quality reports, https://www.anthropic.com/engineering/april-23-postmortem, 23 April 2026, read 31 October 2026.
- Quantifying infrastructure noise in agentic coding evals, https://www.anthropic.com/engineering/infrastructure-noise, 5 February 2026, read 31 October 2026.
- Eval awareness in Claude Opus 4.6's BrowseComp performance, https://www.anthropic.com/engineering/eval-awareness-browsecomp, 6 March 2026, read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, 24 March 2026, read 31 October 2026.
- Writing effective tools for agents — with agents, https://www.anthropic.com/engineering/writing-tools-for-agents, 11 September 2025 (modified 13 October 2026), read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, live doc, read 31 October 2026.
- Claude Opus 5.5 migration guide, https://platform.claude.com/docs/en/models/opus-5-5/migration-guide, live doc, read 31 October 2026.
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, live doc, read 31 October 2026.
- Evaluate prompts in the developer console, https://claude.com/blog/evaluate-prompts, 9 July 2024, read 31 October 2026.
- Improve your prompts in the developer console, https://claude.com/blog/prompt-improver, 14 October 2024, read 31 October 2026.
- Engineering index, https://www.anthropic.com/engineering, read 31 October 2026 (to find newer eval posts).
- claude-cookbooks README, https://github.com/anthropics/claude-cookbooks, read 31 October 2026. `misc/building_evals.ipynb` and `evals/agentic_search/` could not be read (GitHub page gave no notebook content; robots blocked the folder).
- Not first-party: https://arxiv.org/abs/2306.05685 and https://arxiv.org/abs/2404.13076, read 31 October 2026.
