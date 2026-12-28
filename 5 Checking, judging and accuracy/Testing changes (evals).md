# Testing changes to prompts, rules and playbooks (evals)

What Anthropic says about building eval sets, grading them, comparing two versions of a prompt fairly, and the pitfalls. It matters whenever a rule, prompt or system is changed and you want to know if the change helped.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

## Findings

### A. Building the eval set

### Start small, from real failures, and start early
- **What it says:** A first eval set does not need to be big. Early on, the effects you are looking for are large, so a small set is enough to see them. Convert bug reports and things people complained about into cases, ordered by impact. "20-50 simple tasks drawn from real failures is a great start."
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Going from zero to one" > "Step 0. Start early" (the quote; the sentence begins "In reality, 20-50…"), and "Collect tasks for the initial eval dataset" (turning bug reports into cases). Published 9 January 2026.
- **Kind:** Anthropic engineering post
- **Current?** Examples use Opus 4.5. The newer Claude API skill guide (below) gives a similar range. Nothing newer contradicts it.

### Newer guide: 15 to 100 inputs, and under 15 is too noisy
- **What it says:** Anthropic's Claude API skill has an eval-building guide. It says to aim for 15 to 100 inputs for a first eval. Fewer than fifteen and one flaky case can swing the score. Its rough noise floor for a pass rate is 1/√(cases × repeats). For example, 25 cases run twice gives about ±14 points. It ranks bug reports and complaints as the second-best source of inputs, after real transcripts: "Often the most valuable inputs are the ones someone complained about." The user approves the inputs before anything runs.
- **Source:** Building an Eval for a Claude-Powered Application (skills/claude-api/shared/evals/build-eval.md), https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md, "Step 1: Find or build the input set". The file has no date (commit history could not be fetched). Its examples name claude-opus-5-5 and claude-sonnet-5-5, so it was written for the current generation.
- **Kind:** Anthropic GitHub
- **Current?** Current generation (names Opus 5.5 and Sonnet 5.5).

### Write cases that two experts would grade the same way, with a known good answer
- **What it says:** Each task should be unambiguous enough that two domain experts would reach the same pass/fail verdict on their own. Each should have a reference solution that is known to pass. A 0% pass rate over many trials usually means the task or the grader is broken, not the agent. Test both sides: cases where a behavior should happen and cases where it should not, so a fix for under-doing something doesn't just swap in over-doing it.
- **Source:** Demystifying evals for AI agents (above), "Going from zero to one" > "Collect tasks for the initial eval dataset" (steps 2 and 3). 9 January 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written in the Opus 4.5 era. Nothing newer contradicts it. The skill-creator's description tuning uses the same should and should-not mix (below).

### Define success in measurable terms, usually across several criteria
- **What it says:** Good criteria are specific, measurable, achievable and relevant. "The model should classify sentiments well" is the page's example of a bad criterion; the good version is a number on a held-out set. Most uses need several criteria at once (the page's example combines F1 score, toxicity, error severity and response time). The page leans toward many auto-graded cases (its example sets range from 50 to 1,000 cases) over few hand-graded ones.
- **Source:** Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, "Define your success criteria", "Common success criteria", "Eval design principles". Live doc, undated, read 31 October 2026. (The old URL `/define-success` serves the same page.)
- **Kind:** Anthropic docs
- **Current?** Code examples use claude-opus-5-5. The "volume over quality" line suits classification-style API apps. The newer agent and skill guides accept much smaller sets (see "Where sources disagree").

### Keep each trial clean so answers don't leak in
- **What it says:** Every trial should start from a clean state. State shared between trials (the post's example is git history left over from earlier trials) can leak the answer or add noise. The eval-audit guide's leakage test: does the expected answer, or something close to it, appear anywhere the model can see: the prompt, few-shot examples, the system message, a tool description, or a file the agent can read? (Repo history as a leak comes from Demystifying's git example.)
- **Source:** Demystifying evals for AI agents, "Design the eval harness and graders" (Step 4), 9 January 2026; and skills/claude-api/shared/evals/eval-audit.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, sections "1. Task design" (leakage) and "4. Grader design" (cheat resistance). Undated, current generation.
- **Kind:** Anthropic engineering post; Anthropic GitHub
- **Current?** Current. The BrowseComp post (below) shows leakage getting harder to prevent as models get more capable.

### Eval leakage is an ongoing problem, worse with many agents
- **What it says:** On the BrowseComp benchmark, Opus 4.6 sometimes guessed it was being tested, found the benchmark's code and decrypted the answer key. Unintended solutions were about 3.7× more common in multi-agent runs than single-agent ones, put down to more searching, not a change in the model. Anthropic's conclusion: "treat eval integrity as an ongoing adversarial problem rather than a design-time concern."
- **Source:** Eval awareness in Claude Opus 4.6's BrowseComp performance, https://www.anthropic.com/engineering/eval-awareness-browsecomp, "Multi-agent amplification" and "Conclusion". Published 6 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written about Opus 4.6. Newer models are more capable, so the point probably holds more strongly. Nothing newer found.

### Two kinds of eval: capability evals start low, regression evals should pass almost every time
- **What it says:** The post separates capability evals, which target tasks the agent struggles with and so start at a low pass rate ("a hill to climb"), from regression evals, which ask whether the agent still handles everything it used to. Regression evals "should have a nearly 100% pass rate." A drop in that score signals that something broke. Capability tasks that come to pass reliably can "graduate" into the regression suite.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "How to evaluate AI agents" > "Capability vs. regression evals" (the quote ends the sentence "Regression evals ask, “Does the agent still handle all the tasks it used to?” and should have a nearly 100% pass rate."). Published 9 January 2026. Read 18 November 2026; quote confirmed by separate targeted fetches (the surrounding points are from the summarizing fetch).
- **Kind:** Anthropic engineering post
- **Current?** Same post as "Start small" (examples use Opus 4.5). Nothing newer contradicts it.

### B. Grading

### Three kinds of grader, each with a place
- **What it says:** Code graders are fast, cheap, objective and reproducible, but brittle and blind to nuance. Model graders handle open-ended output, but they are non-deterministic and must be calibrated against humans. Human graders are the gold standard and are used to calibrate model graders, but they are slow and costly. The post recommends deterministic graders where possible, LLM graders where necessary, and human graders judiciously for additional validation. The docs page lists code-based grading first and says to avoid human grading if possible; it does not set out a strict code > model > human ranking.
- **Source:** Demystifying evals for AI agents, "Types of graders for agents" and "Design the eval harness and graders" (Step 5), 9 January 2026; Define success criteria and build evaluations (above), "Grade your evaluations".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** The docs page is current (Opus 5.5 examples). Nothing contradicts the post.

### Calibrate any model grader against human labels, and give it an "Unknown" option
- **What it says:** Check the judge on a few dozen cases a human labelled independently, and report how often they agree. Agreement well under about 90% on clear-cut cases means the judge prompt needs work. Make sure the judge fails known bad answers (empty output, "I don't know", confident wrong answers). Run the grader twice on the same output to measure how much it varies. The Demystifying post adds: give the judge an "Unknown" option, and grade each dimension with a separate, isolated judge.
- **Source:** eval-audit.md (above), "4. Grader design": "Validate the judge on a few dozen cases a human labelled independently". Demystifying evals, "Design the eval harness and graders" (step 5).
- **Kind:** Anthropic GitHub; Anthropic engineering post
- **Current?** Current generation.

### Don't let the model under test grade itself; use pairwise blind comparison for fuzzy quality
- **What it says:** When quality is fuzzy, comparing two outputs side by side tends to be more accurate than scoring each alone and subtracting. Randomise which one is A and which is B on every case, allow "tie" and "both bad", and treat both candidates as untrusted data. For rubric grading, avoid the exact model under test as its own judge. Model graders "can be gamed and they can fixate on surface features."
- **Source:** build-eval.md (above), "Step 2: Decide how to grade" and "Failure modes to avoid". Undated, current generation.
- **Kind:** Anthropic GitHub
- **Current?** Current. It agrees with the docs page ("Generally best practice to evaluate with a different model…", already in the 30 October notes). That line is a code comment on the docs page, and the page's own examples use claude-opus-5-5 both to generate and to grade.

### A grader is lenient by default; make it produce evidence
- **What it says:** In Anthropic's Managed Agents "Outcomes" feature, a separate grader in its own context checks the work against a rubric after each turn. It can't see the writer's reasoning and starts fresh each time (my inference, not the page's words: so the writer can't argue it into passing). The default failure is a grader that approves everything. Vague criteria let it skim and pass; specific ones force evidence. The page's rubric advice: make each criterion checkable and more specific than the task; make the grader earn "satisfied" with concrete evidence; describe the goal, not the steps; anticipate the writer's shortcuts; fix the feedback format; say what to ignore. If iterations keep failing on the same kind of issue, the loop isn't converging. "The grader can't see the writer's reasoning".
- **Source:** Outcomes: agents that verify their own work, https://platform.claude.com/cookbook/managed-agents-cma-verify-with-outcome-grader, "3. Write a rubric the grader can act on" and "4. Watch the review loop". Published 3 May 2026.
- **Kind:** Anthropic docs (cookbook)
- **Current?** Its examples run on claude-sonnet-4-6, and the grader uses the same model as the writer (see "Where sources disagree"). Nothing newer found.

### Grade the outcome, not the exact path, but a second grader on the steps is useful
- **What it says:** Demystifying: rigid step-by-step checks are brittle, so grade what the agent produced, with partial credit for multi-part tasks. The newer plugin-eval docs refine this. Give each case one grader on the result and one on the steps Claude took (for example, whether a tool was called). Together they tell you whether the answer was right and whether your plugin produced it. The tool-evals post likewise says you can record expected tool calls but should not overfit to one solution path.
- **Source:** Demystifying evals, "Design the eval harness and graders" (step 5); Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "Choose graders that give a stable signal" (live doc, read 31 October 2026); Writing effective tools for agents — with agents, https://www.anthropic.com/engineering/writing-tools-for-agents, "Generating evaluation tasks" (11 September 2025, page modified 13 October 2026).
- **Kind:** Anthropic engineering posts; Anthropic docs
- **Current?** The plugin-eval page is current and adds to the January post without contradicting it.

### Model graders drift more on long texts; keep them on short outputs with concrete PASS/FAIL rubrics
- **What it says:** A judge's answer can change between runs, and it changes more the longer the text it reads. Use code checks for long outputs, keep model graders for short ones, and write rubrics as concrete PASS and FAIL conditions. A model grader in plugin evals passes only if the judge votes PASS in at least two of three votes. If a small judge model gives odd results, suspect the judge before the thing being tested, try a stronger judge, and tighten the rubric so formatting doesn't decide the verdict.
- **Source:** Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "Choose graders that give a stable signal" and "Grader types". Live doc, read 31 October 2026. Quote: "it differs more the longer the text it has to read".
- **Kind:** Anthropic docs
- **Current?** Current Claude Code docs. The page says `claude plugin eval` is in early access.

### C. Noise, repeats, and comparing two versions fairly

### Run each case more than once; one run tells you little
- **What it says:** Agent output varies between runs, so measure how often a case succeeds over several trials. pass@k is the chance that at least one of k tries succeeds; pass^k is the chance that all k do, which matters when consistency counts. At 75% per trial, pass^3 is about 42%. The plugin-eval tool runs each case three times by default, and its docs say to confirm any change at three runs before trusting it: "One run of a non-deterministic agent tells you little".
- **Source:** Demystifying evals, "How to think about non-determinism in evaluations for agents"; Test plugins with evals (above), "How a case is scored" and "Create your first eval suite".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** Current. The plugin docs are the newest source and set three runs as the default.

### Report error bars; compare two versions on the same cases (paired)
- **What it says:** Anthropic's statistics post treats a score as an estimate, with a standard error and a 95% confidence interval. Cases that share a source are not independent, so cluster the errors; the post says clustered errors can be over three times the naive ones. Average several samples per question to cut noise. When comparing two versions, use paired differences on the same questions, which removes the noise from question difficulty for free. Use power analysis to see whether a small eval can detect the size of difference you care about at all. The post says that with few questions the confidence intervals will be wide; my inference is that a small eval can then show only large gaps.
- **Source:** A statistical approach to model evaluations, https://www.anthropic.com/research/statistical-approach-to-model-evals, Recommendations #1 to #5. Published 19 November 2024. Paper: "Adding Error Bars to Evals" (arXiv:2411.00640). Quote: "Paired-difference analysis thus represents a “free” variance reduction technique".
- **Kind:** Anthropic research
- **Current?** The method is not model-specific. The 2026 eval-audit guide repeats it ("Differences smaller than the run-to-run spread are not meaningful"). Nothing contradicts it.

### Check that the eval can detect the change before running it
- **What it says:** Before trying to improve a score, compare the noise floor with the room to improve and the smallest gain worth acting on. If the noise is bigger, say so before the full run; cases and repeats are two levers on the same budget. Switch the change off and check the score drops; switch it on and check in the transcripts that it actually kicked in. Recompute headline numbers from the raw per-case grades.
- **Source:** eval-audit.md (above), "5. Can it detect the change you're after?"; eval-hillclimb.md, https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md, "Step 0.5: Prove the eval can be climbed". Undated, current generation.
- **Kind:** Anthropic GitHub
- **Current?** Current generation.

### Small differences can be setup noise, not real
- **What it says:** On Terminal-Bench 2.0, resource settings alone moved scores by up to 6 points, and time limits, load and even time of day also matter. Leaderboard gaps of a few points deserve skepticism until the setups are documented and matched. Run comparisons under identical conditions, at several times.
- **Source:** Quantifying infrastructure noise in agentic coding evals, https://www.anthropic.com/engineering/infrastructure-noise, "Other sources of variance" and "What we recommend". Published 5 February 2026. Quote: "deserve skepticism until the eval configuration is documented and matched".
- **Kind:** Anthropic engineering post
- **Current?** Written about coding benchmarks in early 2026. The point that both arms need the same setup is general. Nothing newer found.

### Always compare against a baseline: old version, or no change at all
- **What it says:** A high score alone doesn't show that the change helped, because Claude might do as well without it. The plugin-eval tool runs every case with and without the plugin and reports the difference. If a case scores 1.0 both ways, the plugin isn't what made it pass. The skill-creator does the same: the baseline is no skill for a new skill, or a snapshot of the old version when improving one.
- **Source:** Test plugins with evals (above), "The no-plugin baseline"; skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md, "Running and evaluating test cases". Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Build evaluations first" (live doc, undated).
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Current.

### D. Reading results by hand

### Read the transcripts, not just the scores
- **What it says:** Reading transcripts is how you tell an agent mistake from a grader mistake. You won't know your graders work unless you read the transcripts and grades from many trials. Scores shouldn't be taken at face value until someone has looked at the details. The skill-creator says the same: "Make sure to read the transcripts, not just the final outputs". The tools post adds: look at what the agent left out, not only what it said.
- **Source:** Demystifying evals, "Step 6: Check the transcripts" and "Step 7: Monitor for capability eval saturation"; skill-creator SKILL.md, "Improving the skill"; Writing effective tools for agents, "Analyzing results".
- **Kind:** Anthropic engineering posts; Anthropic GitHub
- **Current?** Current; repeated across 2025 and 2026 sources.

### When a fix stalls, sort the remaining failures before trying again
- **What it says:** When rounds stop clearing the noise, classify the remaining failures: a real gap in the thing being changed, a grader disagreement, a harness error, a structural limit, or plain variance. Only real gaps respond to more content changes.
- **Source:** eval-hillclimb.md (above), "Step 4.5: When the loop stalls, categorize before grinding".
- **Kind:** Anthropic GitHub
- **Current?** Current generation.

### E. Pitfalls

### Overfitting: one failure rewritten into a whole rule usually makes things worse
- **What it says:** The hill-climb guide calls rewriting a whole prompt around a pattern seen in one failure the most common way to make the score go down. Its other named failure modes include stacking several unrelated edits into one round (you can't tell which part helped), touching held-out data, leaving answers reachable, and trusting implausible jumps in a judge's score. Its guard is a random train/test split: an analyzer reads only the train transcripts, and a change that helps train but not test is reverted. "The split is the only thing standing between a real improvement and an overfit one." If the final gain is within noise, the guide says not to merge it.
- **Source:** eval-hillclimb.md (above), "Failure modes to avoid", "Step 3" and "Step 4" and "Step 5".
- **Kind:** Anthropic GitHub
- **Current?** Current generation.

### Overfitting, as the skill-creator puts it
- **What it says:** If a skill works only for its test examples, "it's useless." Generalize from feedback rather than making fiddly, overfitted changes. Remove things that aren't pulling their weight. For description tuning it splits about 20 queries 60/40 into train and held-out test and picks the winner by test score, not train score.
- **Source:** skill-creator SKILL.md (above), "Improving the skill" and "Description Optimization". Undated; repo checked 31 October 2026.
- **Kind:** Anthropic GitHub
- **Current?** Current. The 3 March 2026 blog post (below) covers description tuning but does not describe the train/test split; only SKILL.md does.

### A prompt change can pass the evals you ran and still hurt; test line by line on a broad set
- **What it says:** In April 2026 a system-prompt instruction with two limits (25 words between tool calls, 100 words for final answers) passed weeks of internal testing. Then a broader ablation showed a 3% drop on one evaluation for Opus 4.6 and 4.7, and the change was reverted on 20 April. Anthropic's fixes: a broad per-model eval suite for every system-prompt change, continued ablations to measure each line's effect, tooling to review prompt changes, model-specific changes gated to their target models, and soak periods with gradual rollouts. Quote: "We will run a broad suite of per-model evals for every system prompt change".
- **Source:** An update on recent Claude Code quality reports, https://www.anthropic.com/engineering/april-23-postmortem, "A system prompt change to reduce verbosity" and "Going forward". Published 23 April 2026.
- **Kind:** Anthropic engineering post
- **Current?** About Opus 4.6 and 4.7 and Sonnet 4.6. The lesson is about process, not one model. Nothing newer found.

### Graders that share the drafter's blind spots
- **What it says:** Several current sources point the same way. Avoid the exact model under test as its own judge (build-eval, eval-audit). Evaluate with a different model where possible (docs). Isolate the grader's context so it can't see the writer's reasoning (Outcomes). Calibrate judges against independent human labels (eval-audit, Demystifying). Read transcripts to catch grader errors (Demystifying). No first-party page measures how much a same-family judge (another Claude model) shares a Claude drafter's blind spots, as against a different vendor's model.
- **Source:** As cited in the findings above.
- **Kind:** Anthropic docs; Anthropic GitHub; Anthropic engineering post
- **Current?** Current.

### F. Tools: what exists now (31 October 2026)

### The Console evaluation tool and prompt improver docs now redirect; their blog posts are from the Claude 3 era
- **What it says:** On 31 October 2026, the old "Using the Evaluation Tool" doc URLs redirected to the general "Define success criteria and build evaluations" page. The "Console prompting tools" page (prompt generator, prompt improver) redirected to "Prompting best practices", and neither target page describes those tools. Search results still list the old titles. The tools were announced in 2024: the Evaluate feature (generate test cases, import CSV, compare prompts side by side, grade on a 5-point scale, version prompts) on 9 July 2024, and the prompt improver on 14 October 2024. The prompt improver adds prefills among its techniques. The current prompting guide says prefills on the last assistant turn are no longer supported from the Claude 4.6 models on.
- **Source:** Evaluate prompts in the developer console, https://claude.com/blog/evaluate-prompts (9 July 2024); Improve your prompts in the developer console, https://claude.com/blog/prompt-improver (14 October 2024); Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (live doc; the prefill note is under output and formatting). Redirects observed 31 October 2026 on https://docs.claude.com/en/docs/test-and-evaluate/eval-tool and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-tools.
- **Kind:** Anthropic news/blog; Anthropic docs
- **Current?** The blog posts were written for Claude 3 and 3.5 models. I could not confirm whether the Console features still exist; the docs no longer describe them.

### Skill-creator: evals, benchmark with variance, blind comparator, isolated parallel runs
- **What it says:** Anthropic's skill-creator plugin (updated 3 March 2026) writes evals for a skill and runs each test case in its own clean-context subagent, with and without the skill (or old against new version). A grader agent checks assertions and records evidence. A benchmark gives pass rate, time and tokens as mean ± standard deviation, plus the difference. An analyst pass flags assertions that always pass and flaky evals. An optional blind comparator judges two outputs without knowing which version made which. There is also a browser viewer for human review. The skill itself says subjective qualities such as writing style are better judged by a human than by assertions.
- **Source:** Improving skill-creator: Test, measure, and refine Agent Skills, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, published 3 March 2026; skill-creator SKILL.md (above), "Step 2: draft assertions", "Step 4", "Advanced: Blind comparison"; Extend Claude with skills, https://code.claude.com/docs/en/skills, "Run evals with skill-creator" (live doc; only the first part of the section could be read).
- **Kind:** Anthropic news/blog; Anthropic GitHub; Anthropic docs
- **Current?** Current. In Claude Code it installs with `/plugin install skill-creator@claude-plugins-official` (skills page, "Run evals with skill-creator"). The session running this research also lists skill-creator as an available skill.

### Claude Code plugin evals: `claude plugin eval` (early access)
- **What it says:** A shell command runs a plugin's cases in fresh, isolated, non-interactive sessions. It runs each case three times with and three times without the plugin, scores six grader types (regex, tool used, tool order, file exists, model judge, comparison with a reference transcript), and writes an HTML report showing the judge's votes and evidence. `claude plugin eval init` interviews you and drafts cases and graders. There are no custom-code graders. The judge defaults to the model Claude Code uses for background tasks, and `--judge-model` changes it.
- **Source:** Test plugins with evals, https://code.claude.com/docs/en/plugin-evals, "How an eval run works", "Choose and weight graders", "Read the results", "Troubleshooting" ("plugin eval is currently in early access"). Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; early access.

### Claude API skill: `/claude-api build-eval` and `/claude-api hillclimb`
- **What it says:** The Claude API skill in Anthropic's skills repo has three eval guides (build, audit, hill-climb), cited throughout this file. They tell Claude to get the user's sign-off on inputs and grading before paid runs, keep errors separate from real failures, save full traces for every case and repeat, and report absolute numbers with intervals.
- **Source:** https://github.com/anthropics/skills/tree/main/skills/claude-api/shared/evals (files build-eval.md, eval-audit.md, eval-hillclimb.md). Undated; current-generation model names.
- **Kind:** Anthropic GitHub
- **Current?** Current generation.

### Prompt versioning with a pinned version and a regression check (Managed Agents cookbook)
- **What it says:** A tutorial scores an agent's prompt version 1 on 20 labelled cases, ships version 2, re-scores it, finds a regression in one category (billing went from 4/5 to 2/5), and rolls back by re-pinning version 1. Its advice: callers pin an explicit version, and the pinned version number is the gate for prompt changes. For higher stakes, send part of the traffic to the new version first. "Treat the pinned version number as the gate for changing prompts."
- **Source:** Managed Agents tutorial: prompt versioning and rollback, https://platform.claude.com/cookbook/managed-agents-cma-prompt-versioning-and-rollback, "Score version 2", "Roll back", "Recap". Published 7 April 2026.
- **Kind:** Anthropic docs (cookbook)
- **Current?** Examples run on claude-sonnet-4-6. It runs each case once, which the plugin-eval docs call noisy.

### G. Agents, harnesses and removing parts

### Evaluating an agent means evaluating the model and the harness together
- **What it says:** The Demystifying post defines the agent harness (scaffold) as what lets a model act as an agent, and says an agent eval measures the harness and model together. It cites a case where fixing rigid grading, unclear specs and a too-constrained scaffold took Opus 4.5 from 42% to 95% on CORE-Bench, and METR finding tasks that penalized models for following instructions.
- **Source:** Demystifying evals, "The structure of an evaluation" and "Design the eval harness and graders" (step 5).
- **Kind:** Anthropic engineering post
- **Current?** Opus 4.5 era. Nothing newer contradicts it.

### Remove harness parts one at a time and measure each
- **What it says:** When Opus 4.6 arrived, a first attempt to simplify the harness radically didn't match the original's performance, and it was unclear which parts were load-bearing. The author then removed one component at a time and measured the effect. The sprint structure went; the planner and the evaluator stayed. Whether the evaluator is worth its cost depends on whether the task is beyond what the model does reliably alone: "the evaluator is not a fixed yes-or-no decision."
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, "Iterating on the harness" and "Removing the sprint construct". Published 24 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written about Opus 4.5 and 4.6. Current Opus 5.5 pages carry similar points. The migration guide says instructions tuned for earlier models may no longer be needed, and suggests removing scaffolding that forces progress updates. The Opus 5.5 prompting page says to re-test scaffolding built for visual inputs on earlier models, and to check whether thinking-disabled workarounds are still needed. Nothing newer contradicts it.

### Evals can show when a skill or instruction is no longer needed
- **What it says:** For skills that add a capability, if the base model passes the evals without the skill loaded, the skill's techniques may now be part of default behavior. The skill isn't broken, but it may no longer be needed. Process skills ("encoded preference", sequencing steps the model can already do) need testing for a different reason: whether they are followed faithfully.
- **Source:** Improving skill-creator (above), the section on capability-uplift and encoded-preference skills. 3 March 2026.
- **Kind:** Anthropic news/blog
- **Current?** Current.

### Re-run your own evals when the model or effort level changes
- **What it says:** The Opus 5.5 pages say to test several effort levels on your own evals rather than carrying settings over. Instructions tuned for earlier models may no longer be needed, and changes should be tested before switching. The general prompting guide says a technique measured on one model should be re-checked "against your own evals" before use on another.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Calibrate effort" (live doc, undated, mid to late 2026); Claude Opus 5.5 migration guide, https://platform.claude.com/docs/en/models/opus-5-5/migration-guide, "Migrating to Claude Opus 5.5 from Claude Opus 5" (live doc, undated); Prompting best practices (above), "General principles" (opening).
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5). **24 December 2026:** Opus 5.6 has replaced 5.5, and its page says the same: levels don't match across models, so test again (`Current models.md` J1). What six companies do is in section H.

### An eval set needs an owner and ongoing upkeep
- **What it says:** "An eval suite is a living artifact that needs ongoing attention and clear ownership to remain useful." The post says the approach it found most effective was a dedicated team owning the core eval infrastructure, with domain experts and product teams contributing most of the tasks.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, "Going from zero to one" > "Step 8: Keep evaluation suites healthy long-term through open contribution and maintenance". Published 9 January 2026. Read 18 November 2026; quote confirmed by separate targeted fetches (the ownership model is from the summarizing fetch).
- **Kind:** Anthropic engineering post
- **Current?** As above.

### H. Added 24 December 2026

### After each mend, keep the new version only if it wins a blind test against the old one, and cap the rounds
- **What it says:** In Anthropic's example (a video made by code), fresh subagents that hadn't worked on it noted what looked wrong. The model then mended the worst part and ran a blind test of new against old, "keeping the new one only if it won". For anything people will see, it offers a sample prompt (a colleague's, for 3D scenes): treat the finished work as a first draft, with a fresh, picky critic, then one more full pass, then a line on what is still weak. Set a limit on rounds; its example is two at most.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, "Use subagents for review". 21 December 2026, read 24 December 2026.
- **Kind:** Anthropic developer blog
- **Current?** Yes, Opus 5.6 (the example also used 5.5). New beside sections B and C, which have the blind comparison and the baseline: the old version stays unless the new one wins, one mend at a time, with a cap. Video, web pages and 3D scenes, not writing; no success rate is given.

### A new model is tested on your own real work, at every effort level, several times each
- **What it says:** How six teams do it (a trading firm, a hedge fund, a consultancy, three software companies): real tasks, graded to the standard their own people must meet, with experts writing the tasks and rubrics; every effort level tried again when a model changes (at Optiver, Opus 5.5 at medium matched Opus 5 at extra-high, 75.7% against 75.0%); speed, cost and spread scored beside quality; tasks every model passes retired. One tester, from Box: "repeated runs tell you what it will do".
- **Source:** How to evaluate new models: four best practices from six teams, https://claude.com/resources/articles/how-teams-evaluate-new-models, by Sara Mote. 17 December 2026, read 24 December 2026.
- **Kind:** Anthropic (claude.com) article; the customers' own figures
- **Current?** Yes; the figures are Opus 5.5 against Opus 5. Finance, code and business documents, not prose writing. New beside "Re-run your own evals" (section G), which rests on docs pages alone.

## Changes since the 30 October notes

- **Confirmed:** "20-50 simple tasks drawn from real failures is a great start" and "grade what the agent produced, not the path it took" (Demystifying evals); "evaluate with a different model" (docs page, still current, now with Opus 5.5 examples); "strip parts as models improve" (harness design post).
- **Refined:** The 30 October notes quote only "20-50". The newer Claude API eval guide says 15 to 100 and warns that under 15 cases one flaky case swings the score. It gives a noise-floor formula that, for about 10 single-run cases, means differences smaller than about 30 points can't be told apart from noise.
- **Refined:** Demystifying's advice to grade outcomes rather than paths now sits beside plugin-eval advice to pair one grader on the result with one on the steps. The point is avoiding rigid path checks, not ignoring the process.
- **Added:** The harness-design post's method is to remove one component at a time, after an all-at-once simplification failed. The 30 October notes give only the principle.
- **Added:** The April postmortem, cited on 30 October for the brevity cap, is also a lesson about testing. The line passed weeks of internal evals, and only a broader ablation found the 3% drop. Anthropic now runs broad per-model evals and line-by-line ablations for every system-prompt change.
- **Added:** The "different model" advice has a softer form in newer sources: "avoid using the exact model-under-test as its own judge" (build-eval), and Outcomes uses the same model in a separate, fresh context.

## Where sources disagree

- **How many cases.** The docs page ("Define success criteria and build evaluations") says to prioritize volume over quality, with example sets of 50 to 1,000 auto-graded cases. Demystifying says 20 to 50 tasks from real failures is a great start, and small samples are enough early because effects are large. The Claude API build-eval guide says 15 to 100, with under 15 too noisy. The skill-creator starts with 2 or 3 test prompts, and the skill best-practices page with 3 scenarios. Reading them together: the small numbers are for getting started and spotting large effects; the large ones are for measuring small differences.
- **Judge model.** The docs page calls a different model from the generator "generally best practice". build-eval and eval-audit say to avoid the exact model under test. The Outcomes cookbook's grader uses the same model and tools as the writer, and relies on a separate, fresh context and a strict rubric instead. Plugin evals default to Claude Code's background model as judge, but warn that a small judge can mark correct answers wrong.
- **Built-in way to run skill evals.** The skill authoring best-practices page ("Build evaluations first") says "There is not currently a built-in way to run these evaluations". That looks stale: the skill-creator plugin now runs skill evals (3 March 2026 blog; code.claude.com skills page).
- **Human grading.** The docs page says to avoid human grading where possible. Demystifying and eval-audit treat humans as the gold standard for calibrating model judges. The skill-creator says subjective qualities like writing style are better judged by a human than by assertions.

## What first-party sources don't cover

- **Evals for subjective long-form writing** (pieces judged by human readers). The closest material: Demystifying's section on research agents (quality depends on context, experts may disagree, calibrate rubrics often against expert judgment), the harness-design post's graded design criteria with few-shot calibration, and the skill-creator's advice to have humans judge style. Searches tried: "anthropic evaluating writing quality eval rubric", and reading the Demystifying and harness-design posts in full.
- **How to run evals of CLAUDE.md or instruction-file changes inside the Claude app with a linked folder.** First-party eval tooling is CLI (`claude plugin eval`), API (cookbooks, Claude API skill) or a Claude Code plugin (skill-creator). None describes running from the Claude desktop app's folder mode. Searches tried: "claude plugin eval", "skill-creator evals", and the Claude Code best-practices page.
- **How much a different Claude model shares a Claude drafter's blind spots, compared with a different vendor's model (for example Gemini).** No first-party measurement found.
- **Whether the Console Evaluate feature and prompt improver still exist.** The doc pages now redirect elsewhere; nothing first-party says they were retired.
- **Dates for the anthropics/skills eval guides.** The GitHub commit pages were blocked to the fetch tool (robots), and raw.githubusercontent.com was blocked to curl; the file contents themselves were read through WebFetch.

## Not first-party (optional)

- **LLM judges have position, verbosity and self-enhancement biases.** Strong judges such as GPT-4 agreed with human preferences over 80% of the time, about the level at which humans agree with each other. Source: Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", https://arxiv.org/abs/2306.05685, NeurIPS 2023 Datasets and Benchmarks Track (v4, 24 December 2023). Peer-reviewed. It predates current models; it backs the first-party advice to randomise order and discourage rewarding length.
- **Models recognize and favor their own writing.** Out of the box, models could tell their own outputs apart better than chance. In fine-tuned models, how well a model recognized its own text correlated linearly with how strongly it preferred it, and the controlled experiments suggest the link is causal. Source: Panickssery, Bowman and Feng, "LLM Evaluators Recognize and Favor Their Own Generations", https://arxiv.org/abs/2404.13076 (v1, 15 April 2024). The arXiv page does not show a peer-reviewed venue (unverified). Co-author Samuel R. Bowman has worked at Anthropic; the page shows no affiliations, so it is not counted as an Anthropic paper here. The abstract names GPT-4 and Llama 2.

## Sources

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
