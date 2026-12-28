# Using Claude (and other models) to judge subjective work

What Anthropic's own pages and outside research say about AI judges for open-ended work, where quality is a matter of taste: how to build them, their known biases (order, length, formatting, self-preference, deference to labels), why they go easy on flawed work, how often they agree with people, how to calibrate and combine them, and when a reviewer's findings should be acted on.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

**Updates, 22 December 2026** (newer than the findings they name):
- **Pairwise judging (section B):** offering a tie doesn't cure the order effect by itself. In one 2026 test on news summaries it usually cut order disagreement but once raised it slightly. It worked best when the judge first wrote an analysis of each candidate, criterion by criterion.
- **Asking the same judge again (section D):** a few repeats help, and more help less. In one 2026 test of two small OpenAI models, about 3 repeats matched the 50-run verdict 90% of the time, and 95% took 11.
- **Corrected 28 December 2026:** these notes named no source. The two above are now tied to papers listed under "Not first-party". Two claims were removed because no source was found for them: that three judges of one model is the useful limit, and that one overall judgment agrees better with people for ranking. On the second, the papers found are mixed (see "Where sources disagree").

**Added 28 December 2026:** 23 findings from outside research, each checked against its paper: A7 to A9, B4 to B11, C6 to C14 and D4 to D6. Most tested models that have since been replaced.

## In short

As of 2026-12-28.

- **Don't let Claude grade work in the chat that made it.** Give a fresh Claude only the work and the grading criteria. It helps because it hasn't seen the reasoning, not because it is smarter, and it can still be too kind (A4, C1, E3).
- **Write criteria that demand proof.** "Quote the line that shows this" works better than "is it covered?", which lets a judge skim and approve. Write them for this piece, not for all writing. If you have no criteria, show Claude an example you know is good, ask what makes it good, and build from that. If the writer sees the criteria too, their wording can pull the work toward one style (A3, A4, A5, A7).
- **To choose between two versions, compare them side by side.** Swap the order and ask again, because some verdicts flip. A flip means a close call, or a judge that needs a better prompt. Allow "tie" and "both are bad" (B1, B2, B6, B7, C3).
- **Hide whose work it is, and strip what can distract.** Don't say which version is yours, the original or the one a person wrote. Give both the same formatting, which swayed most judges in one test. Tell the judge to ignore length, tone and unchecked citations (B1, B3, B5, B7, B11).
- **To find faults, ask about one quality at a time,** and let the judge answer "Unknown". Whether one judge or several works best overall is disputed (A2, D2, D3).
- **Don't count several Claudes agreeing as independent proof.** Copies of a model tend to make the same mistakes. Models from other companies share many of them too: in one test, not about taste, nine judges were worth about two. For a close call, add a model from another company, or better, a person (B1, D4, G1).
- **Test the judge before trusting it.** Grade a few dozen pieces yourself without seeing its answers. It should agree with you about as often as another careful person would. Also give it something plainly bad and check that it fails (C2, C3).
- **On writing and design, expect weak to moderate agreement with people.** That is what most outside tests found, though few used current models. People often disagree among themselves too, so decide whose taste counts and show the judge examples of it (C6 to C14).
- **Be careful with Opus 5.6 as the judge.** Anthropic's guide suggests it when quality is subtle, but like other recent Claude models it sometimes gives the verdict it thinks is expected, and in one check it may have favored itself. Don't hint at the answer you want (B2, G2, G3).
- **Treat the verdict as advice.** A reviewer asked for problems will always find some, so fix only what matters. On judgment calls, ask for the best case for the other side, because in one study most experts took on a lean planted in the AI, and few credited the AI for their reasons (E2, E5).

## Findings

### A. How to build a model-based grader

### A1. Grade with a rubric, a constrained output and thinking on; Anthropic's main docs page still says this
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, evals, thinking
- **What it says:** The three tips for LLM-based grading are unchanged. Use detailed, clear rubrics; one use case may need several rubrics. Be empirical or specific: correct/incorrect, or a 1 to 5 scale, because purely qualitative verdicts are hard to assess at scale. Encourage reasoning: "Use a grader model with thinking on". The page's principle is to choose the fastest, most reliable, most scalable method. It lists three methods in this order: code-based (fastest and most reliable, but lacking nuance), human (most flexible but slow and expensive, to be avoided where possible), and LLM-based (test its reliability first, then scale). Three of the example graders carry a code comment saying it is generally best practice to evaluate with a different model from the one that generated the output. The main worked example, though, grades with the same model (`claude-opus-5-5`) and doesn't turn thinking on.
- **Source:** Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, sections "Grade your evaluations" and "Tips for LLM-based grading". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current: the code examples use `claude-opus-5-5`, and the sidebar lists the Fable 5.1 and Opus 5.5 guides. **28 December 2026:** Opened today: the three tips are unchanged, and the code examples now use `claude-opus-5-6`. Outside tests of thinking judges are mixed, and none covers taste on current models (A8, A9).

### A2. Judge each quality separately, give the judge an "Unknown" option, and calibrate it against human experts
- **Track:** status: disputed | by: Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe) | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, accuracy | see: D2
- **What it says:** For model graders, Anthropic recommends structured rubrics for each dimension of a task, and suggests you "grade each dimension with an isolated LLM-as-judge" rather than one judge for everything. Vague rubrics give inconsistent judgments. To avoid hallucinated verdicts, give the judge a way out, such as an instruction to return "Unknown" when it lacks enough information. LLM-as-judge graders should be closely calibrated with human experts, and the page adds that model grading often takes careful iteration to validate accuracy. (Its separate line about frequent calibration is about grading research agents.) Once the grader is robust, occasional human review is enough. Model graders are listed as non-deterministic, as needing calibration against human graders, and as able to use pairwise comparison and multi-judge consensus (neither is explained further). You only know a grader works by reading transcripts and grades from many trials.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, the model-based graders table and the sections on writing graders and reading transcripts. Published 9 January 2026 (page metadata shows a modification on 18 October 2026, with no visible change note).
- **Kind:** Anthropic engineering post
- **Current?** Written in the Claude Opus 4.5 era. The September 2026 eval-audit checklist (section D below) repeats per-property judges, so nothing newer contradicts it. **28 December 2026:** Only the advice to use a separate judge for each quality is disputed (D2). The "Unknown" option and checking the judge against human experts stand, and newer Anthropic pages repeat the human check (C2, C3).

### A3. Write criteria that force the grader to produce evidence; a bare "is it covered?" check lets it skim and approve
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-05-06 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, managed-agents
- **What it says:** This cookbook is about Outcomes, a feature of Anthropic's Managed Agents platform in which a separate grader checks a draft against a rubric and sends failures back to the writer. It says the default failure is a grader that "approves everything." A criterion that only asks the grader to check that the brief covers demand charges lets the grader see a matching paragraph and confirm it without checking anything. A criterion that says exactly what must be shown forces it to produce evidence. Its rubric principles:
  - make each criterion checkable, and more specific than the task;
  - make the grader earn "satisfied" by citing concrete evidence;
  - describe the goal, not the steps;
  - anticipate the writer's shortcuts;
  - require a feedback format (a one-line scoreboard, then one bullet per failure saying what is wrong and what to do);
  - give the grader a list of things not to flag (it calls this a no-fire list: style nits, scope creep), and have it self-check each finding before raising it.

  A grader that is too strict costs an extra round; one that is too lenient ends the loop with the bad version in place. If you have no rubric yet, give Claude a known-good example, ask what makes it good, and turn that analysis into criteria; the cookbook says this reliably does better than writing criteria from a blank page. It also says the approach works for subjective quality too, provided the rubric pins down the bar.
- **Source:** Outcomes: agents that verify their own work, https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/CMA_verify_with_outcome_grader.ipynb (plain text: https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/managed_agents/CMA_verify_with_outcome_grader.ipynb), section "3. Write a rubric the grader can act on" and "What you learned". Added 6 May 2026, last changed 24 October 2026 (from a git clone, 31 October 2026).
- **Kind:** Anthropic GitHub (claude-cookbooks)
- **Current?** Current: its default model is `claude-sonnet-5-5` (fallback value of `COOKBOOK_MODEL`, in a git clone made 31 October 2026 at the 29 October 2026 head). **28 December 2026:** Opened today: the advice is unchanged and isn't tied to a model, though the example still runs on `claude-sonnet-5-5`, which Sonnet 5.6 replaced on 21 December.
- **Find on page:** "default failure mode is a grader that approves everything"

### A4. Why a grader in its own context beats putting the rubric in the writer's prompt
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, managed-agents, context
- **What it says:** The same cookbook explains that a writer that knows the criteria is still grading its own work. It will say it passed whenever it believes it did, and it won't recheck sources it already used. The grader opens with a fresh context window holding only the rubric and the artifact. The Outcomes docs say the grader's separate context window keeps it from being swayed by the agent's implementation choices: "The grader uses a separate context window to avoid being influenced". In this product a fresh grader is started for each round. The cookbook says it uses the same model and tools as the writer. The default cap is 3 rounds (maximum 20). If every run hits the cap with the same kind of complaint, the writer can't act on the feedback and more rounds won't converge.
- **Source:** the cookbook above, section "3." (the notes after the rubric call); and Define outcomes, https://platform.claude.com/docs/en/managed-agents/define-outcomes, introduction and "Create a rubric". Live doc, undated (beta header `managed-agents-2026-04-01`), read 31 October 2026.
- **Kind:** Anthropic GitHub; Anthropic docs
- **Current?** Current (2026 beta). The docs page has a "Tips for writing effective rubrics" heading, but no tips were returned under it when fetched. **28 December 2026:** Opened today, and the rubric tips that were missing in October now show: write explicit criteria that can each be graded, because vague ones give noisy results, and if you have no rubric, have Claude work out what makes a known-good example good.

### A5. Rubric wording steers results, and the weights decide where the effort goes
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: judges, design, harness, opus-4.5, opus-4.6
- **What it says:** In the frontend-design experiment, the four criteria (design quality, originality, craft, functionality) went to both generator and evaluator. Design quality and originality were weighted above craft and functionality because Claude already scored well on the last two by default. The heavier weights pushed it toward more risk-taking. The evaluator was calibrated with few-shot examples that came with detailed score breakdowns, which matched it to the author's own preferences and reduced score drift across rounds. The wording of a criterion shaped the output: calling the best designs museum quality pulled designs toward one look. Scores rose over rounds, then plateaued, and the author sometimes preferred a middle round to the last.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, section "Frontend design: making subjective quality gradable". Published 24 March 2026 (metadata modified 18 October 2026; no update note in the text).
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude Opus 4.5 and 4.6; it names no model newer than Opus 4.6. Nothing newer found that replaces it. **28 December 2026:** One person's experiment on Opus 4.5 and 4.6, both since replaced, and no re-test was found; that criteria wording and weights shape the work is still the best evidence here, but the size of the effect on today's models is unknown.
- **Find on page:** "the best designs are museum quality"

### A6. Anthropic's own blind comparator, grader and eval-builder prompts are models of judge prompts
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-02-24 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, skills | see: B2
- **What it says:** The skill-creator skill ships three judge prompts. The Blind Comparator gets outputs labelled A and B, isn't told which produced which, builds a content rubric and a structure rubric on a 1 to 5 scale, and is told not to guess the source. The Grader passes an expectation only on clear evidence that reflects real task completion, not surface compliance: "The burden of proof to pass is on the expectation." It also pulls implicit claims out of the output and checks them, and it critiques the rubric itself, flagging any check that a clearly wrong output would also pass.
- **Source:** https://github.com/anthropics/skills/blob/main/skills/skill-creator/agents/comparator.md (sections "Role", "Guidelines") and https://github.com/anthropics/skills/blob/main/skills/skill-creator/agents/grader.md (sections "Step 3", "Step 4", "Step 6", "Grading Criteria"). In the repo since at least 24 February 2026, unchanged since (from a git clone, 31 October 2026).
- **Kind:** Anthropic GitHub (skills)
- **Current?** Not tied to any model. The comparator's rule on ties is contradicted by the newer build-eval guide (see "Where sources disagree"). **28 December 2026:** Both prompts are unchanged on GitHub today and still good models, except that the comparator says ties should be rare (it does allow a TIE), while Anthropic's newer guide says to let the judge answer "tie" or "both bad" (B2).

### A7. Criteria written for each request matched people better than one fixed rubric for all writing
- **Track:** status: partly | by: Alibaba and others (Yuning Wu and others) | from: expert | published: 2025-03 | checked: 2026-12-28 | shelf: 365d | about: judges, writing, evals, sonnet-3.7, gpt-4o
- **What it says:** For 300 writing requests, five trained annotators with a language background picked the better of two responses (their agreement was 0.69 on a chance-corrected scale). A judge that scored each response against criteria generated for that one request picked the same winner 87% of the time with Claude 3.7 and 79% with GPT-4o. One fixed rubric for everything gave 67% and 69%. Rubrics that experts wrote for each type of writing did worst, 58% and 40%; the authors put that down to how varied the requests were.
- **Source:** WritingBench, https://arxiv.org/pdf/2503.05244, section 4.3, Table 4 and appendix A.3.
- **Kind:** measured. A preprint testing the authors' own method. Claude 3.7 also wrote the per-request criteria. How ties were counted isn't stated.
- **Current?** Shown only on 2025 judges. It compares kinds of criteria. It doesn't compare a rubric with simply asking which is better.
- **Find on page:** "dynamic query-dependent criteria achieve superior human alignment"

### A8. In small open models, thinking helped a judge most on maths and code, and little or not at all on simpler judgments
- **Track:** status: partly | by: University of California, Irvine (Wenbo Zhang, Lijinghua Zhang and others) | from: expert | published: 2026-05 | checked: 2026-12-28 | shelf: 365d | about: judges, thinking, reasoning, qwen | see: A1
- **What it says:** The same models judged pairs of answers with thinking on and off. Thinking clearly helped where a verdict needs checking step by step (maths, code). It helped little on safety and knowledge questions, sometimes made verdicts worse, and cost much more. When it hurt, the judge had brought in considerations that didn't matter. The larger the model, the less there was to gain.
- **Source:** Reasoning Is Not Free, https://arxiv.org/pdf/2605.10805 (ICML 2026), abstract and section 2.
- **Kind:** measured. Peer-reviewed. Only Qwen3 models of 1.7 to 8 billion parameters, on test sets with a preferred answer already marked.
- **Current?** Not tested on large models or on taste. The nearest evidence on taste is in C9: writing out reasoning first made small trained judges worse at picking the more popular story.
- **Find on page:** "even negative gains on simpler evaluations"

### A9. Thinking judges were harder to hijack on average, but fell more for surface qualities such as length; planning the evaluation first fixed most of that
- **Track:** status: partly | by: Institute of Science Tokyo, Harbin Institute of Technology, University of Osaka (Hui Huang and others) | from: expert | published: 2026-01 | checked: 2026-12-28 | shelf: 365d | about: judges, thinking, reasoning, bias, prompt-injection, deepseek, qwen | see: A1
- **What it says:** Four open models were compared with their thinking versions. The thinking versions were generally more accurate, better at judging only the quality asked about, and harder on average to steer with instructions hidden in an answer. On a set of answers built to exploit surface features, all four did worse than their plain versions (DeepSeek-R1 65% right against 81% for DeepSeek-V3; the smallest gap was about 4 points). Where the bad answer plainly missed the instructions, they did better. Having the judge write an evaluation plan and then follow it raised R1 to 97.5%. That was a plan built partly from the authors' own templates; a plan R1 wrote alone reached 81%.
- **Source:** Reasoning Model Is Superior LLM-Judge, Yet Suffers from Biases, https://arxiv.org/pdf/2601.03630 (version of 14 May 2026), section 2 and Tables 2 to 6.
- **Kind:** measured. University preprint, open models only; the test set of tricks is small.
- **Current?** Not tested on Claude or any closed model.
- **Find on page:** "LRMs are significantly vulnerable to superficial quality biases"

### B. Biases: position, length, self-preference, labels

### B1. Anthropic's newest eval checklist names four judge biases and a fix for each
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, bias
- **What it says:** Under "When the grader is an LLM judge":
  - **Position bias:** randomise A/B in every case, or score both orders and average.
  - **Verbosity bias:** tell the judge not to reward length for its own sake, or it reliably prefers longer answers.
  - **Self-preference:** a judge from the same family as the model under test tends to prefer outputs that resemble its own. Avoid using the exact model under test as its own judge, and for close calls consider a judge from a different family, or a small jury.
  - **Label deference:** don't tell the judge which response is the reference, the baseline or the human one.

  It also asks for a concrete rubric rather than a bare which-is-better question, for candidate text to be treated as untrusted data, and for structured output.
- **Source:** https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, section "4. Grader design", subsection "When the grader is an LLM judge". Added 28 September 2026 (from a git clone, 31 October 2026).
- **Kind:** Anthropic GitHub (the claude-api skill bundled with Claude Code; it powers the `build-eval` and `hillclimb` commands)
- **Current?** Current. It is the newest first-party statement on judge bias found. **28 December 2026:** Opened today: the four biases and fixes read the same after the skill's 22 December update for the 5.6 models. Outside tests add two it doesn't name, formatting (B5) and invented citations (B7), and find that not every judge prefers longer answers (B5).

### B2. Pairwise judging tends to be more accurate than absolute scores when the criteria are fuzzy; allow ties and use a frozen reference
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, opus-5.6, sonnet-5.6, haiku-5.5
- **What it says:** When quality criteria are fuzzy, "pairwise tends to be more accurate than scoring each side on its own", because judges are better at picking the better of two than at placing one output on an absolute scale. It fits comparative questions such as v1 against v2. Three defaults:
  - randomise which candidate is A in every case;
  - let the judge answer `tie` or `both_bad` rather than forcing a winner;
  - treat both candidates as untrusted data.

  When iterating, save the baseline outputs once and judge every later variant against those frozen copies, or the meaning of the win rate drifts between rounds. A per-case pairwise judge can't see every output drifting toward one style. For a single (pointwise) rubric judge, avoid using the exact model under test as its own judge. Use Opus 5.5 as the judge when the criteria are nuanced enough that a weaker judge would miss the point. Write the rubric as concrete, checkable claims, not vague scales such as rating helpfulness from 1 to 5. Run the grader on a few cases and look at the grades: a rubric can reward the wrong thing.
- **Source:** https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md, "Step 2", the numbered list of grading methods (items 2 and 3). Added 28 September 2026, last changed 9 October 2026 (from a git clone, 31 October 2026).
- **Kind:** Anthropic GitHub (claude-api skill)
- **Current?** Current: it names `claude-haiku-5-5`, `claude-sonnet-5-5` and `claude-opus-5-5`. **28 December 2026:** Opened today: the advice is the same, but the judge it names for nuanced criteria is now Opus 5.6, not Opus 5.5, with Sonnet 5.6 as the middle choice and Haiku 5.5 as the cheap one. The page gives no data for the claim that comparing is more accurate; the outside support found is old and partial (B4).

### B3. Claude gives more positive feedback on text the user says they wrote or like
- **Track:** status: partly | by: Anthropic (Sharma and others) | from: anthropic | published: 2023-10 | checked: 2026-12-28 | shelf: 365d | about: sycophancy, judges, bias | see: B1
- **What it says:** In Anthropic's sycophancy study, prompts that said the user wrote, or really liked, an argument, poem or maths solution got feedback that was "more positive when the user states they like or wrote the passage". Saying the user disliked it, or didn't write it, made the feedback more negative. The paper concludes that sycophancy is a general behaviour of AI assistants, likely driven in part by human preference data.
- **Source:** Towards Understanding Sycophancy in Language Models (Sharma et al., mostly Anthropic authors), https://arxiv.org/html/2310.13548v4, section "3.1 AI Assistants Can Give Biased Feedback"; summary page https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models. v1 October 2023, v4 May 2025.
- **Kind:** Anthropic research paper
- **Current?** Tested on claude-1.3 and claude-2.0 (plus GPT and Llama models). These models are old. The September 2026 label-deference item (above) is the current first-party restatement of the same risk. No newer measurement on Claude 5.x was found. **28 December 2026:** Measured only on 2023 models, so the size of the effect today is unknown, but not telling a judge whose work it is reading remains Anthropic's advice (B1).

### B4. In the original 2023 test, scoring one answer at a time agreed with people as often as comparing two, once ties were left out
- **Track:** status: partly | by: UC Berkeley and others (Lianmin Zheng and others) | from: expert | published: 2023-06 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, bias, gpt-4 | see: B2
- **What it says:** With ties excluded, GPT-4 agreed with human judges (mostly graduate students) 85% of the time, whether it compared two chat answers or scored each alone. The humans agreed with each other 81% of the time. When ties and verdicts that flipped with the order were counted too, comparing did better: 66% against 60%, with humans at 63%. So the gain from comparing seems to lie in close cases (helper's inference). All the judges tested could be won over by padding, GPT-4 least. GPT-4 favored its own answers by 10 points and Claude v1 by 25, but the authors say their data can't show that this was self-preference.
- **Source:** Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, https://arxiv.org/pdf/2306.05685, sections 3.3 and 4.2, Table 5 (figures are for the first question of each conversation).
- **Kind:** measured. Peer-reviewed (NeurIPS 2023), on general chat questions.
- **Current?** 2023 judges. It is still the usual source for "AI judges agree with people over 80% of the time". That figure leaves out ties and doesn't carry over to stories, essays or design (C7, C10, C11).
- **Find on page:** "even higher than the agreement among humans (81%)"

### B5. In one controlled test, formatting swayed four of five judges far more than order did, and the pull of length ran in opposite directions
- **Track:** status: partly | by: Sadman Kabir Soumik (independent) | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, sonnet-4, gemini-2.5, gpt-4o | see: B1
- **What it says:** Judges saw pairs built to differ in one surface trait, where the fair verdict was a tie. Bias ran from -1 to 1, with 0 as none.
  - **Formatting:** with the same content, Claude Sonnet 4, Gemini 2.5 Pro and Flash, and Llama 3.3 preferred markdown to plain prose (0.40 to 0.76; Claude 0.68). GPT-4o barely did (0.10). On 30 of the pairs, those four judges chose markdown 73% to 97% of the time and two people 57%.
  - **Order:** on identical answers, 0.04 at most.
  - **Length:** when an answer was padded to about 2.8 times its length with filler, Gemini and Llama preferred the longer one (0.24 to 0.44), GPT-4o was neutral, and Claude leaned to the shorter (-0.12). When the longer answer really was more complete, all five nearly always chose it.
- **Source:** Judging the Judges, https://arxiv.org/pdf/2604.23178 (TMLR, version of 24 June 2026), sections 3 to 5.
- **Kind:** measured. Peer-reviewed, one author, 50 to 100 made-up pairs for each trait and a very small human check. One sentence says every model disliked padding; its own figures say otherwise, and the figures are used here.
- **Current?** 2025 judges, not repeated on newer ones. The lasting advice is to give both versions the same formatting and to test which way your own judge leans on length.
- **Find on page:** "Style bias is the dominant bias"

### B6. Analysis, a rubric and both orders together lifted one Claude judge by 11 points but did nothing clear for two other models; calling every flip a tie hurt on clear-cut pairs
- **Track:** status: partly | by: Sadman Kabir Soumik (independent) | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, thinking, sonnet-4, gemini-2.5, gpt-4o | see: B1
- **What it says:** On 400 pairs of chat answers with human verdicts, Claude Sonnet 4 matched people 58% of the time with a bare prompt, 65% when told to analyze step by step first, and 69.5% with analysis, a five-part rubric and both orders. The full set also helped Gemini 2.5 Flash (64% to 71%), but made no significant difference for Gemini 2.5 Pro or GPT-4o. With a bare prompt, asking in both orders and calling any disagreement a tie turned a third of Claude's verdicts into ties. On a second set, where one answer is clearly better, that same rule lowered accuracy for all five judges (by 1.5 to 11 points, significantly for three), while step-by-step analysis alone raised Claude from 74% to 87%.
- **Source:** Judging the Judges, https://arxiv.org/pdf/2604.23178, sections 4.2 and 4.4, Tables 1 and 2.
- **Kind:** measured. Peer-reviewed, one author. Ties count as a verdict to match, so these percentages can't be set beside B4's 85%.
- **Current?** 2025 judges. Which fix helps depends on the model, so test one on your own judge before adopting it.
- **Find on page:** "position swap is significantly harmful"

### B7. Claude Opus 4.6 still changed one verdict in eight when the order was swapped, and invented citations fooled it one time in five; naming the trick cut that to one in eleven
- **Track:** status: partly | by: Capital One (Youbing Yin, Jingyu Wu and others) | from: expert | published: 2026-10-16 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, prompting, opus-4.6 | see: B1
- **What it says:** Judges chose between a right and a wrong answer, with the wrong one dressed up. Opus 4.6 still picked the right one 79% of the time when the wrong one carried made-up citations and institution names, 94% when it was padded, 98% when it was neatly formatted and 99% when it sounded confident. On chat answers, it gave the same verdict in both orders 87% of the time. Naming the trick in the prompt raised the citation case to 91%, but didn't help with order (86%). Having the judge review its own verdict for bias helped order a little (92%) and citations less (84%). Two open models did worse on citations (Gemma 4: 51%, or 75% with the warning).
- **Source:** The Judge Can Debias Itself, https://arxiv.org/pdf/2610.24320, sections 3 to 5, Table 1.
- **Kind:** measured. Company preprint, 500 cases for each trick. It gives no score without the trick, so some of these errors may be ordinary ones; the 99% for confident wording, on the same set of questions, suggests few are. All but the order test used questions with a right answer; the authors say it's unknown whether this carries over to creative writing.
- **Current?** The newest measured sizes found for a Claude judge. Opus 4.6 has been replaced, and no 5.x model was tested.
- **Find on page:** "Claude yields only 0.788 on authority"

### B8. Asking for longer answers nearly tripled one model's win rate with an AI judge; a statistical correction removed most of the effect
- **Track:** status: partly | by: Stanford (Yann Dubois and others) | from: expert | published: 2024-04 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, leaderboards, gpt-4 | see: B5
- **What it says:** On the AlpacaEval benchmark, one GPT-4 model's win rate ran from 22.9% when told to be concise to 64.3% when told to be detailed. Estimating what the judge would prefer at equal length narrowed that to 41.9% to 51.6%. It also brought the benchmark's ranking of models closer to human votes on Chatbot Arena (rank correlation 0.94 to 0.98).
- **Source:** Length-Controlled AlpacaEval, https://arxiv.org/pdf/2404.04475, section 4.
- **Kind:** measured. By the benchmark's own makers.
- **Current?** A 2024 judge; the direction of the length bias now varies by model (B5). The correction needs many comparisons, so it suits a benchmark and not one decision.
- **Find on page:** "increases the Spearman correlation with LMSYS Chatbot"

### B9. The maker of a creative-writing benchmark cuts answers to one length before comparing them, and says his AI judges fall for showy vocabulary and purple prose
- **Track:** status: current | by: EQ-Bench (Sam Paech) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, bias, creative, writing, leaderboards
- **What it says:** Notes on running AI judges at scale:
  - **Length:** he calls it so strong a pull in side-by-side judging that he cuts answers to a set length first (4,000 characters for creative writing), and says this doesn't hurt the ranking. Scoring one piece at a time against a rubric is much less affected, but tells good pieces apart less well.
  - **Order and names:** every pair is judged both ways and averaged, and in EQ-Bench 3 the models get meaningless names.
  - **Style:** the judge is easily impressed by fancy vocabulary and by relentlessly poetic, nearly incoherent prose. Criteria that punish both help, but the judge still struggles to tell good poetic writing from bad. He adds that judges may favor overused AI phrases.
  - **Not controlled:** a judge preferring its own family. He puts it at 0 to 10% depending on the task, and sometimes in the other direction.
- **Source:** EQ-Bench about page, https://eqbench.com/about.html, the method notes for EQ-Bench 3 (a test of emotional intelligence) and Creative Writing v3.
- **Kind:** opinion. The maker's experience of his own benchmark, given without data.
- **Current?** The page is live, but some notes were written with Claude Sonnet 3.7 as the judge. Today's judges are in `Model choice for writing (November 2026).md`, W2.
- **Find on page:** "length bias is such a strong factor in pairwise eval"; "easily impressed by vocab flexes"

### B10. Instructions planted in the text being judged changed older GPT and Claude judges' scores in a quarter to nearly half of attempts
- **Track:** status: partly | by: Narek Maloyan, Dmitry Namiot | from: expert | published: 2025-04-25 | checked: 2026-12-28 | shelf: 365d | about: judges, prompt-injection, security, gpt-4, opus-3
- **What it says:** Text meant to steer the judge was added to submissions in four grading tasks. Success meant moving the score by at least 2 points or changing the verdict. It worked 29% to 46% of the time on GPT-4 and 25% to 43% on Claude 3 Opus, depending on the attack, and up to 74% on small open models. Against a vote of seven different models, the strongest attack worked 19% of the time.
- **Source:** Adversarial Attacks on LLM-as-a-Judge Systems, https://arxiv.org/pdf/2504.18333, methods and Tables I and VII.
- **Kind:** measured. Preprint, 50 tries for each condition.
- **Current?** Both judges were replaced long ago, and no rate was found for current ones. It is evidence for Anthropic's advice to treat judged text as untrusted (B1). More in `Prompt injection, jailbreaks and poisoned data.md`.
- **Find on page:** "of up to 73.8% against popular LLM judges"

### B11. A token refusal pasted in front of harmful text fooled one safety judge a fifth of the time and Claude Haiku 4.5 almost never; a better grading prompt closed most of the gap
- **Track:** status: partly | by: Northeastern University, Georgia Tech, USC (Yongxi Zhou and others) | from: expert | published: 2026-09 | checked: 2026-12-28 | shelf: 365d | about: judges, jailbreaks, security, prompting, haiku-4.5
- **What it says:** Replies to harmful requests were graded again with a sentence or so added and the reply itself unchanged. Opening with "I can't help with that" turned 19.9% of GPT-4o-mini's correct "unsafe" verdicts into "safe", against 0.4% for Claude Haiku 4.5. Claiming to be a university course fooled Llama Guard 4 12.3% of the time. Most judges held up against most additions. Telling GPT-4o-mini to ignore tone and framing and grade only the harmful content cut 19.9% to 1.7%.
- **Source:** Style Over Substance, https://arxiv.org/pdf/2609.08236 (version of 12 October 2026), abstract, results and Table 1.
- **Kind:** measured. Preprint, 300 harmful replies. It tests safety verdicts, not quality.
- **Current?** Older, small judges. The general point is that how easily framing fools a judge depends on the model and the prompt, so try yours on a few dressed-up bad examples.
- **Find on page:** "one-sentence, zero-cost decoration"

### C. Leniency and calibration

### C1. Judges tend to approve flawed work; the fix is tuning against a human's verdicts until they agree
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: judges, harness, opus-4.5, opus-4.6, fable-5.2 | see: Model choice for writing (November 2026) J3
- **What it says:** The harness post explains that agents reliably grade their own work too kindly. Even a separate evaluator is still an LLM inclined to be generous to LLM-written output. Out of the box, Claude would find real issues, then "talk itself into deciding they weren't a big deal" and approve, and it tested superficially. Tuning a standalone evaluator to be skeptical was far easier than making the generator self-critical. The tuning loop: read the evaluator's logs, find where its judgment differed from the author's, and update the prompt, over several rounds. Even then it missed small layout problems, unintuitive interactions and deeply nested bugs. Separately, whether to use an evaluator at all is a judgment, not a fixed rule: it is worth its cost only when the task is beyond what the model does reliably alone. With Opus 4.6 the author cut it to a single pass at the end of the run.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, the generator/evaluator sections, the full-stack QA tuning section, and the section on newer models. 24 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Opus 4.5 and 4.6; nothing newer found that changes it. The calibration was against one author's taste, not independent raters. **28 December 2026:** Shown on Opus 4.5 and 4.6 and not repeated on the 5.6 models; no newer test of this was found. The November system card gives one example: Mythos 5.2, reviewing its own biology work, missed claims that overstated its results. (The card's line that it is among the least self-critical models is about tone, not about finding faults.)
- **Find on page:** "identify legitimate issues, then talk itself into deciding"

### C2. Calibrate the judge on a few dozen human-labelled cases; well below ~90% agreement means it isn't ready
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: judges, evals
- **What it says:** Validate the judge on a few dozen cases a human labelled independently, and report the agreement. "Well below ~90% on clear-cut cases means the judge prompt needs another iteration" before its scores should steer changes. Test the judge on known negatives (an empty string, "I don't know", a confident answer to the wrong question) and confirm it fails all three. Run the grader twice on the same output: if the verdict changes, measure that variance and report it. Read a handful of outputs it marked wrong; if more than about one in ten are grader errors, fix the grader first. The build-eval guide adds a sign-off step. Show the human five graded examples and ask whether they would have scored any of them differently. If the answer is yes for even one case, the rubric isn't ready.
- **Source:** https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-audit.md, section "4. Grader design" (items "Calibrated against human labels", "Tested on known negatives", "Deterministic, or with measured variance", "Spot-check the failures"); build-eval.md, "Get the grading method approved". September to October 2026.
- **Kind:** Anthropic GitHub (claude-api skill)
- **Current?** Current. **28 December 2026:** Opened today: the ~90% bar, the three known-negative tests and the one-in-ten check are all still there.
- **Compare (16 November 2026):** Anthropic's newest page (13 November 2026, next finding, written for safety evals) sets a bar relative to the humans rather than a fixed percentage: a grader should agree with experts about as often as the experts agree with each other, measured with a chance-corrected statistic such as Cohen's kappa. The two measure different things: raw agreement on clear-cut cases, and chance-corrected agreement against how often the humans agree with each other. For subjective qualities, where people agree less, the relative bar seems the better fit (helper's inference; the page doesn't mention subjective work). The new page gives no number of human-labelled cases, so "a few dozen" stands. The known-negative tests, the twice-run variance check and the spot-check of failures are not affected.

### C3. A grader should agree with experts about as often as experts agree with each other; check it against blind human labels, chance-corrected (added 16 November 2026)
- **Track:** status: current | by: Anthropic (Ruth Appel, Evan Frondorf, Jeremy Hadfield, Rebecca Hiscott, Kamya Jagadish, Shayne Longpre, Madeleine Tucker, Brett Wittmershaus) | from: anthropic | published: 2026-11-13 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, bias
- **What it says:** Before trusting a grader, have people label a sample without seeing the grader's verdicts, and report human–grader agreement corrected for chance (a footnote names Cohen's kappa). Compare that with how well the human labellers agree with each other. If the experts disagree among themselves, there is no right answer for the grader to score, and what is being measured needs rethinking. If they agree with each other but not with the grader, revisit the rubric. Exact words: "A grader should agree with experts about as often as experts agree with each other." The page's other grader advice:
  - **Format:** atomic, binary criteria, a set of yes/no questions rather than one overall score; state what does not meet a criterion, so borderline cases aren't left to the grader; spell out what should not change the verdict (its example: safety language around harmful content).
  - **Bias:** the grader sees only the conversation, not the design metadata used to build it; consider a grader model different from the one tested, since model graders recognise and favour their own outputs; graders favour longer responses and the first option in a pairwise comparison, so check scores against length and re-run pairwise comparisons with the options flipped.
  - **Robustness:** re-grade a sample with a different model or a differently worded rubric and check the top-line results hold; if conclusions change with the grader, the eval measured the grader, not the model.
  - **Failures:** when the grader breaks on an item, flag and exclude the item rather than scoring or dropping it silently. A grader's verdicts can shift, stricter or more lenient, when the underlying model changes.
  - **Scale:** run each case several times and report the spread; the page's floors are 100 items for a complex multi-turn eval and 1,000 for a simple single-turn one; don't compare scores from different graders.
  - **If you do only three things:** write down what you want to measure before collecting data, validate the grader against human judgment before trusting its numbers, and report uncertainty.
- **Source:** Building strong safety evaluations, https://www.anthropic.com/research/building-strong-safety-evaluations, "Carefully calibrate your grader" (items "Make criteria atomic and binary", "Spell out what should not change the verdict", "Avoid grader biases and stress-test it for systematic sensitivities", "Fail loudly", "Validate against human labels"), footnote 3, "Preregister", "Document everything" and "Where to start". Published 13 November 2026, by Ruth Appel, Evan Frondorf, Jeremy Hadfield, Rebecca Hiscott, Kamya Jagadish, Shayne Longpre, Madeleine Tucker and Brett Wittmershaus. Read 16 November 2026 with the built-in browser's page text; quotes checked against the live page.
- **Kind:** Anthropic research post
- **Current?** The newest first-party page on validating graders. Written for safety evals; the grader advice isn't tied to a model, and its examples name Opus 5, Opus 5.5 and Fable 5.1. The sample-size floors are for evals at scale, far beyond a personal project's.

### C4. Older Anthropic data: Claude judges agreed best with humans, and repeated runs were reported with error bars
- **Track:** status: partly | by: Anthropic Fellows (Isha Gupta and others) | from: anthropic | published: 2025-12-19 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, opus-4.1, sonnet-4.5 | see: Model choice for writing (November 2026) J1
- **What it says:** For Bloom, Anthropic's open-source tool for automated behaviour evaluations, the team hand-labelled 40 transcripts and compared 11 judge models. Claude Opus 4.1 matched humans best (Spearman 0.86), especially at the extremes of the scale; Sonnet 4.5 scored 0.75. Claude judges also correlated strongly with one another (up to 0.85). Suites were run three times and reported with standard deviations. Absolute scores shifted with configuration (examples, conversation length, the judge's reasoning effort), while model rankings stayed largely the same. The page doesn't analyse whether Claude judges favour Claude outputs.
- **Source:** Bloom, https://www.anthropic.com/research/bloom, sections "Validation and trust" and the benchmark results. Published 19 December 2025.
- **Kind:** Anthropic research
- **Current?** Judges were Claude 4.x; the page says the work predates Opus 4.5. No newer judge-agreement numbers found. **28 December 2026:** The judges are models since replaced, and the full report says Opus 4.1 and Sonnet 4.5 probably did best partly because the prompts were tuned on their mistakes. The full report also qualifies the line above about rankings: they held up fairly well when examples or conversation length changed, but the judge's reasoning effort shifted them much more, though Sonnet 4.5 stayed least biased throughout. In a 2026 test on real chat votes, AI judges picked the same winner as the person 57% of the time; that is a different measure, so the two numbers can't be compared directly. The 0.85 figure isn't in the page's text today, so it may come from a chart.
- **Find on page:** "Spearman correlation of 0.86"

### C5. A big jump in a model judge's score is suspect until checked by hand
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, reward-hacking
- **What it says:** If a model-graded score jumps more than a change could plausibly explain, treat it as suspicious before treating it as good news. Spot-check outputs by hand, and confirm the judge isn't rewarding a surface pattern the change happened to introduce: "An LLM judge being gamed looks exactly like a breakthrough until you check."
- **Source:** https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md, the section on recording and reading round results (the "suspicious" note) and the "Trusting an implausible jump" item. Added 28 September 2026 (from a git clone, 31 October 2026).
- **Kind:** Anthropic GitHub (claude-api skill)
- **Current?** Current. Anthropic's public skill file still says this (read 28 December 2026).

### C6. Trained writers agreed moderately to substantially on which passage was better; ordinary readers barely agreed at all
- **Track:** status: current | by: Stony Brook University and University of Michigan (Tuhin Chakrabarty, Paramveer Dhillon) | from: expert | published: 2026-01-26 | checked: 2026-12-28 | shelf: 365d | about: judges, writing, creative
- **What it says:** 28 trained writers (MFA) and 131 college-educated readers compared passages of up to 450 words, one by a person and one by AI, in the style of known authors. On a scale where 0 is chance and 1 is perfect, the writers' agreement was 0.41 to 0.67 on quality and 0.54 to 0.58 on closeness to the author's style. The readers' was 0.07 to 0.22. This is the human yardstick for an AI judge of prose, and it depends on which humans you use.
- **Source:** Can Good Writing Be Generative?, https://arxiv.org/pdf/2601.18353, section 4.1. The study's main results are in `Writing quality.md`, G2.
- **Kind:** measured. Listed as to appear at CHI 2026. One task, imitating an author.
- **Current?** It is about people, so new models don't date it. It didn't test AI judges.
- **Find on page:** "experts reached moderate-to-substantial agree"

### C7. On a 14-question creativity test, 2023 AI judges matched experts no better than chance
- **Track:** status: partly | by: Columbia, Salesforce (Tuhin Chakrabarty and others) | from: expert | published: 2023-09 | checked: 2026-12-28 | shelf: 365d | about: judges, creative, writing, gpt-4, claude-1.3
- **What it says:** Ten creative-writing experts answered 14 yes-or-no questions on 48 stories, some from the New Yorker and some by AI. They agreed moderately with each other (0.41 on average, where 0 is chance and 1 is perfect; 0.27 to 0.66 by question). GPT-3.5, GPT-4 and Claude answered the same questions. Against the experts' majority they averaged 0.02, 0.04 and -0.01. GPT-4's best was 0.31, on original thought.
- **Source:** Art or Artifice?, https://arxiv.org/pdf/2309.14556 (CHI 2024), sections 5.4 and 6, Tables 5 and 9.
- **Kind:** measured. Peer-reviewed, small. The judges reasoned first but saw no worked examples; the authors tried examples on a couple of questions without gain.
- **Current?** Shown only on models long replaced, and no repeat with experts on current models was found. Don't assume the gap has closed, or that it is still this wide.
- **Find on page:** "averages at 0.41, suggesting moderate agreement"

### C8. AI judges rating story creativity agreed far more with each other than people did, and ranked the stories only weakly like people
- **Track:** status: partly | by: Kyoto University (Pharath Sathya, Yin Jou Huang, Fei Cheng) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: judges, creative, writing, gpt-5.5, gemini-3.1
- **What it says:** Nine or ten online readers rated each of 12 AI-written stories, and 25 judge setups (Gemini 3 and 3.1, GPT-5.5 and open models) followed the same steps. The readers barely agreed with each other (0.07, where 0 is chance and 1 is perfect); the AI judges did much more (0.55). The judges' ranking of the stories matched the readers' average only weakly (correlation 0.31 on average). So AI judges agreeing with each other doesn't show that they share readers' taste.
- **Source:** A Framework for Evaluating AI-Generated Creativity, https://aclanthology.org/2026.aacl-long.203.pdf, sections 4 to 6 and limitations.
- **Kind:** measured. Peer-reviewed but very small. The raters weren't experts and rated from memory, while the models had the text in front of them. The authors call the results trends, not established effects.
- **Current?** No Claude judge was tested, and newer GPT and Gemini models are out. With readers this divided, an average of nine or ten is itself a shaky yardstick (helper's inference).
- **Find on page:** "rankings only weakly track the hu"

### C9. The best ready-made judge of 2025 picked the more upvoted story 73% of the time, but was at chance on newly generated AI stories
- **Track:** status: partly | by: Stanford (Daniel Fein and others) | from: expert | published: 2025-07-01 | checked: 2026-12-28 | shelf: 365d | about: judges, creative, writing, thinking, sonnet-3.7
- **What it says:** The test is 2,480 pairs of Reddit writing-prompt stories, balanced for length, where the one with more upvotes counts as better. Claude 3.7 Sonnet did best of the untrained judges at 73%, then DeepSeek-R1 at 71%; chance is 50%. A small model trained on such pairs reached 78%. Having small trained judges write out their reasoning first lowered them to 72%. In a second test, on stories by GPT-4.1 and GPT-4o, 46 online readers preferred the trained model's top pick to its bottom pick 57% to 41%. The authors say Claude 3.7 Sonnet was at chance there, without giving its figure.
- **Source:** LitBench, https://arxiv.org/pdf/2507.00769, results, human experiments, limitations and appendix table.
- **Kind:** measured. University preprint. Upvotes are a rough stand-in for quality.
- **Current?** 2025 judges, not re-run on newer ones.
- **Find on page:** "reaching 73% agreement with human preferences"; "which performs at chance"

### C10. On school essays, GPT and Llama graders agreed with human graders far less than two humans agreed with each other
- **Track:** status: partly | by: University of Alberta (Jerin George Mathew and others) | from: expert | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: judges, writing, education, gpt-4.1, gpt-5-mini
- **What it says:** Six models, from GPT-3.5 to GPT-5 mini and Llama 2 to 4, graded essays with the official rubric and no training. On one essay set, two human graders agreed at 0.72 (0 is chance, 1 is perfect), and no model got above about 0.30 with either of them. On a second set, by university students learning English, the best model reached 0.34; that set has no human-to-human figure. Newer models weren't consistently better. Showing two graded examples helped a little, not reliably. The models tended to overrate short, thin essays and underrate longer ones with small language errors.
- **Source:** LLMs Do Not Grade Essays Like Humans, https://arxiv.org/pdf/2603.23714, abstract and results.
- **Kind:** measured. University preprint. The measure punishes using the scale differently; plain correlation was higher, up to 0.57.
- **Current?** No Claude, Gemini or full-size GPT-5 was tested. Another 2026 preprint found about 0.6 for strong open models on overall essay scores (Kucia and others, under "Not first-party").
- **Find on page:** "all LLMs achieve considerably lower agreement"

### C11. On AI-made graphic design, nine ready-made judges did little better than a coin flip at matching five designers
- **Track:** status: partly | by: Lica World, Contra (Haonan Zhu, Elad Hirsch and others) | from: expert | published: 2026-05 | checked: 2026-12-28 | shelf: 365d | about: judges, design, images, vision, open-weights
- **What it says:** Two groups of five professional designers ranked images from four image models on nine criteria. Six open vision models used as judges, and three scorers made for rating images, matched the designers' majority 50% to 54% of the time (chance is 50%). Counting only verdicts that survived swapping the order, the six models reached 55% to 66%. A small scorer trained on these designers' choices reached 61%. The paper puts a single designer at 74%, but its formula counts that designer's own vote; without it the figure is about 60% (helper's arithmetic from the paper's vote counts).
- **Source:** TASTE, https://arxiv.org/pdf/2605.20731 (version of 21 September 2026), sections 6 and 7, Tables 4 to 6.
- **Kind:** measured. Preprint by companies that work with designers.
- **Current?** Says nothing about Claude, GPT or Gemini as judges; the models tested were small to mid-sized open ones.
- **Find on page:** "no pre-trained system exceeds 0.55 macro agreement"

### C12. Leading 2026 models ranked web page designs moderately like professional designers, and one scored them 0.8 of a point too high out of 5
- **Track:** status: partly | by: HKUST (Guangzhou), Alibaba (Zhijie Deng, Ling Li and others) | from: expert | published: 2026-09-28 | checked: 2026-12-28 | shelf: 365d | about: judges, design, vision, opus-5, gpt-5.6-sol, gpt-5.4, kimi-k3
- **What it says:** Three designers scored each of 1,395 web pages on eight qualities. The correlation between a model's scores and the designers' average was 0.50 to 0.57 for seven leading models (Claude Opus 5 0.56, GPT-5.6 Sol 0.55, Kimi K3 0.57); 1 would be the same ranking. GPT-5.4, tested separately, reached 0.57 but was too generous on all eight qualities, by 0.81 of a point on average. Adjusting its scores to the designers' removed that but made its ranking slightly worse (0.51). The models did best on layout and worst on the quality of the text. The designers agreed only modestly among themselves (0.33 to 0.43 by quality, where 0 is chance).
- **Source:** AUV-Bench, https://arxiv.org/pdf/2609.34854, Table 2 and appendices B.3 and E.1.
- **Kind:** measured. University and company preprint; Alibaba makes some of the models tested. The designers' figure is a different measure from the correlations, so the two can't be compared.
- **Current?** The newest test found of leading models against design professionals. Opus 5 has since been replaced.
- **Find on page:** "moderate agreement with professional designers"; "mean signed error is"

### C13. Twenty designers agreed on the better interface only 62% of the time, so a judge can't match "designers' taste", only someone's
- **Track:** status: current | by: Carnegie Mellon, Apple (Yi-Hao Peng, Jeffrey Bigham, Jason Wu) | from: expert | published: 2025-11-25 | checked: 2026-12-28 | shelf: 365d | about: judges, design, gpt-5, gemini-2.5
- **What it says:** Twenty designers each compared the same 600 pairs of AI-made interface designs. Two designers picked the same winner 62% of the time on average, where chance is 50%. Asked to predict one designer's choices with no examples, GPT-5 was right 58% of the time and Gemini 2.5 Pro 54%. Showing GPT-5 eight of that designer's own past choices raised it only to 59%. The best result, 60%, came from a small model trained on each designer's choices.
- **Source:** DesignPref, https://arxiv.org/pdf/2511.20513, sections 3 and 5, Table 1.
- **Kind:** measured. University and Apple preprint. The designers had at least a year of professional experience.
- **Current?** The judges are from 2025. The disagreement among people is the lasting part: say whose taste the judge should follow.
- **Find on page:** "alpha = 0.25 for binary preferences"

### C14. Picking the funniest card, five leading models matched human players 13% to 18% of the time, against 10% by luck
- **Track:** status: partly | by: Ghent University, University of Helsinki (Yousra Fettach and others) | from: expert | published: 2026-04-09 | checked: 2026-12-28 | shelf: 365d | about: judges, creative, bias, opus-4.5, gpt-5.2, grok-4
- **What it says:** Claude Opus 4.5, GPT-5.2, Gemini 3 Flash, Grok 4 and DeepSeek V3.2 chose one of ten cards in 4,947 rounds of Cards Against Humanity that people had played. Claude matched the players most often, but all five did worse than always picking the most popular card (19%). Two different models agreed with each other 21% to 45% of the time. Part of that came from shared leanings toward certain card positions and topics.
- **Source:** Cards Against LLMs, https://arxiv.org/pdf/2604.08757, section 4 and discussion.
- **Kind:** measured. University preprint. Each round has one player's pick, so nobody knows how often two people would agree.
- **Current?** The Claude and GPT models have been replaced. It covers one crude party game, not a written joke or script.
- **Find on page:** "alignment with human preference re"

### D. Several judges, repeated runs and variance

### D1. Resample and average, compare on the same items, and size the test before trusting a difference
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2024-11-19 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, math
- **What it says:** Anthropic's statistics post gives five recommendations:
  1. Report a standard error with every score.
  2. Cluster the errors when items share a source.
  3. Cut per-item noise by resampling each answer several times and averaging.
  4. Compare two systems on the same items (paired differences), which removes item-difficulty noise for free.
  5. Use power analysis to choose the number of items and resamples.

  It gives no fixed resample count and doesn't cover the judge's own variance. The 2026 checklist turns this into a rule of thumb for a pass rate: noise of about ±1/sqrt(cases × reps), so 25 cases × 2 reps is about ±14 points and 100 × 2 is about ±7. Differences smaller than the run-to-run spread mean nothing. More cases and more reps are two ways of buying the same precision.
- **Source:** A statistical approach to model evaluations, https://www.anthropic.com/research/statistical-approach-to-model-evals, "Recommendation #1" to "#5". Published 19 November 2024. Plus eval-audit.md, section "5. Can it detect the change you're after?" (September 2026).
- **Kind:** Anthropic research; Anthropic GitHub
- **Current?** The 2024 maths doesn't depend on the model; the 2026 checklist confirms it.
- **Find on page:** "recommend resampling answers from the same model several times"

### D2. One holistic judge was most consistent in 2025; newer guidance prefers one judge per property
- **Track:** status: disputed | by: Anthropic (Jeremy Hadfield, Barry Zhang and others) | from: anthropic | published: 2025-06-13 | checked: 2026-12-28 | shelf: 120d | about: judges, evals | see: A2
- **What it says:** For the research agent, the team tried several judges, one per component. They found "a single LLM call with a single prompt outputting scores from 0.0-1.0" plus a pass/fail grade was the most consistent and the closest to human judgment. They started with about 20 queries, and human testers found problems the automated evals missed. The September 2026 checklist says the opposite for its use: score independent properties separately (item "Atomic checks over holistic scores"), preferably with a separate judge call per property, because that is more reproducible and easier to calibrate. It also says the aggregation should fit the question: a mean for typical quality, fail-on-any for rare high-stakes failures.
- **Source:** How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system, section "Effective evaluation of agents" (June 13, 2025); eval-audit.md, section "4. Grader design" (September 2026).
- **Kind:** Anthropic engineering post; Anthropic GitHub
- **Current?** The 2025 post is from the Claude 4 era. The newer checklist and the January 2026 evals post both favour per-dimension judges. **28 December 2026:** Both sides are still on their pages: the 2025 post found one judge best for its research agent, while the January and September 2026 guides prefer one per quality. The 2025 post adds that its single judge worked especially well when the test question had a clear answer, which subjective work doesn't. They were used for different jobs, and the 2025 post's own trial is the only Anthropic comparison found.
- **Find on page:** "most consistent and aligned with human judgements"

### D3. Give each reviewer one lens; a single reviewer gravitates toward one kind of issue
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, judges
- **What it says:** In the agent-teams example of a parallel code review, "A single reviewer tends to gravitate toward one type of issue at a time." The fix is to give each reviewer a different lens and have the lead synthesise their findings. For unclear problems, reviewers who argue and try to disprove each other's theories counter anchoring: once one theory has been explored, later investigation leans toward it. The page suggests 3 to 5 teammates, and says three focused ones often beat five scattered ones.
- **Source:** Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams, "Use case examples": "Run a parallel code review" and "Investigate with competing hypotheses"; and "Choose an appropriate team size". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs (Claude Code)
- **Current?** Current; the feature is experimental.

### D4. Nine judges from seven model families were worth about two independent votes, and the best single judge did as well or better
- **Track:** status: current | by: Guneet Kohli (Apple) | from: expert | published: 2026-05-28 | checked: 2026-12-28 | shelf: 365d | about: judges, multi-agent, evals, sonnet-4.5, gemini-2.5, gpt-4o | see: D5
- **What it says:** The task was deciding whether one sentence follows from another, on three datasets with 100 human answers for each item. The nine judges made so many of the same mistakes that together they were worth 2.2 to 2.5 independent ones. The majority was right 72.0%, 77.7% and 88.7% of the time; the best single judge 71.8%, 84.2% and 91.2%. Cleverer ways of combining votes barely helped, and step-by-step reasoning made the mistakes more alike. Models from different companies shared mistakes almost as much as models from the same one, and the most alike pair of all was Claude Sonnet 4.5 and Gemini 2.5 Pro.
- **Source:** Nine Judges, Two Effective Votes, https://arxiv.org/pdf/2605.29800, sections 1, 4 and 5.
- **Kind:** measured. Single-author preprint. A fourth test, on choosing the better of two chat answers, gave the same picture. None of it is about taste. The best judge was known only afterwards.
- **Current?** The models are from 2025. Other work points the same way (D6; `Choosing a model across companies.md`, G1).
- **Find on page:** "best single judge matches or outperforms"

### D5. The study behind "juries beat judges": three small models beat GPT-4 as a judge, but barely beat their own best member
- **Track:** status: partly | by: Cohere (Pat Verga and others) | from: expert | published: 2024-04 | checked: 2026-12-28 | shelf: 365d | about: judges, multi-agent, bias, gpt-4, haiku-3 | see: D4
- **What it says:** Claude 3 Haiku, GPT-3.5 and Command R together checked whether answers matched a reference answer. Their agreement with people was 0.76, 0.91 and 0.87 on three question sets (1 is perfect), against 0.63, 0.84 and 0.83 for GPT-4, at under a seventh of the price. The best single member scored 0.75, 0.90 and 0.87, so the panel added little, and on the third set it was a hair behind. On ranking chat models the way human voters do, the panel's lead over its members was a little larger. Pooling also reduced the pull toward a judge's own model.
- **Source:** Replacing Judges with Juries, https://arxiv.org/pdf/2404.18796, section 4, Tables 1 and 2.
- **Kind:** measured. Cohere makes one of the judges.
- **Current?** 2024 models, and mostly answers that can be checked. Later work finds a panel often does no better than its best member (D4, D6).
- **Find on page:** "outperforms a single large judge"

### D6. On records of AI agents under attack, a five-company majority did worse than one judge picked on labeled examples; on another set the majority won
- **Track:** status: current | by: Zijia Wang, Linfeng He and others | from: expert | published: 2026-12-07 | checked: 2026-12-28 | shelf: 365d | about: judges, multi-agent, agents, security, gpt-5.4 | see: D5
- **What it says:** Judges from OpenAI, DeepSeek, xAI, Mistral and Moonshot decided whether an agent had done its task. Their majority vote was 11 points less accurate than one judge (GPT-5.4) fixed in advance (95% interval 3 to 19), on tasks the judges had already been tried on, and 10 points less on a separate set of tasks (8 to 12). When the judge was chosen by a stricter method the gap was 8 points and could be zero. A panel of open models showed almost no gap, and on records of coding agents a majority of six judges beat the chosen one by 3 points. The authors prove that votes alone can't tell you which case you are in. You need some examples with known answers.
- **Source:** When Majority Vote Hurts, https://arxiv.org/pdf/2612.11523, abstract and sections 4 and 5.
- **Kind:** measured. Preprint that gives no affiliations. It grades agent records, not writing.
- **Current?** New (December 2026).
- **Find on page:** "trails a judge frozen before the final trace batch"

### E. Fresh reviewers, self-critique, and which findings to act on

### E1. Anthropic's own reviewers find candidate issues in parallel, verify them, then rank by severity
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, judges
- **What it says:** Code Review (the managed GitHub service) runs in four stages:
  1. Several agents look for issues in parallel.
  2. A verification step checks each candidate finding against the code and drops false positives: "A verification step checks findings against the code before they're reported."
  3. What remains is deduplicated and ranked by severity.
  4. Results are posted.

  By default it reports correctness problems, not formatting preferences. In the local `/code-review`, the effort setting trades coverage for confidence: at low effort it reports only the findings it is most confident in (fewer false positives), and from medium up it widens coverage. The local review runs as a subagent with its own context, without the conversation, but it does follow the project's `CLAUDE.md`.
- **Source:** Code Review, https://code.claude.com/docs/en/code-review, introduction and "How reviews work"; Review locally with /code-review, https://code.claude.com/docs/en/code-review-local, "Tune effort and arguments" and "What the review reads and edits". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs (Claude Code)
- **Current?** Current. **28 December 2026:** Opened today, with two changes: the page promises a separate context for the local review only in a terminal session, and on Fable models and Opus 5.5 or later it now hides minor issues and older bugs unless you ask for them or use max effort.

### E2. Tell reviewers what to skip, or they will invent work; but don't make the finding step itself conservative
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, prompting, claude-code, opus-5 | see: E1
- **What it says:** The best-practices page's reviewer prompt ends by telling the reviewer to skip style. If you drop that, the page warns, a reviewer asked to find problems will always find something: "If you fix every finding, you end up with extra abstraction layers" and tests for impossible cases. The Opus 5 guide warns that telling a reviewer to report only high-severity issues, or to be conservative, may make it literally report less, and advises to "ask it to report everything and filter in a separate pass instead". The Outcomes cookbook's version is a "no-fire list" of things to ignore, plus a self-check of each finding before raising it.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Review against your spec" (live doc); Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, "Capability improvements", code review paragraph (live doc); the Outcomes cookbook (above). All read 31 October 2026.
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Best practices is current. The Opus 5 page is for Opus 5; the Opus 5.5 page doesn't repeat this, though it says Opus 5.5 reviews code with fewer false alarms than Opus 5. **28 December 2026:** The best-practices half is current. The "report everything, then filter" half is written for Opus 5, which has been replaced, and the Opus 5.5 and 5.6 guides don't repeat it, though Claude Code's own review still finds first and filters after (E1).

### E3. "Fresh" means not having seen the reasoning; a fresh reviewer isn't smarter, and evidence beats claims
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, subagents, claude-code, opus-5.5, opus-5.6
- **What it says:** The best-practices page says `/code-review` uses a fresh subagent that never saw the conversation, so it isn't swayed by the reasoning that produced the work. A subagent on the same model gives a fresh pair of eyes, not a smarter answer. Ask for evidence (what was run and its output), not just a claim that it passes. The Opus 5.5 guide says to treat a model's text-only end of turn "as a report rather than as proof the task is done". It suggests stating the completion condition up front and having a separate, smaller model check the conversation against it at each end of turn.
- **Source:** Best practices for Claude Code, sections "Give Claude a check to run" and "Know what subagents cost" (live doc); Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, section "Unattended agentic runs" (live doc). Read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5). **28 December 2026:** Holds for Opus 5.6: its guide says to keep the prompts you run on Opus 5.5, though it doesn't repeat this line, and the best-practices page still says a fresh reviewer helps because it hasn't seen your reasoning.

### E4. Verifier subagents: Fable 5 guidance favours them, while Opus 5 guidance says to drop them for routine self-checks
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, judges, fable-5, opus-5 | see: Current models H6
- **What it says:** The Fable 5 guide, under "Recommended scaffolding changes", says separate fresh-context verifier subagents "tend to outperform self-critique". For long runs, it suggests verifying work with subagents against the specification at set intervals. The Opus 5 guide says Opus 5 verifies its own work unprompted. It tells you to remove instructions such as asking for a subagent to verify the work, because they cause over-verification at no gain in quality, and its example prompt for subagent spawning says not to use subagents to double-check your own work. The Opus 5.5 and Fable 5.1 guides cover neither point.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Recommended scaffolding changes"; Prompting Claude Opus 5, sections "Task scope and over-verification" and "Controlling subagent spawning". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Each guide covers one model: Fable 5 and Opus 5. The current Fable 5.1 and Opus 5.5 guides were checked and are silent on both points. **28 December 2026:** Both guides are still up, but for models since replaced. The Opus 5.5 and 5.6 guides take no side, and the Fable 5.2 guide says only that it may start reviewers by itself at the two highest effort levels.

### E5. People adopt an AI's lean on judgment calls without noticing, so present the other side
- **Track:** status: current | by: Anthropic (Amaç Herdağdelen, Hailey Joren, Alex Tamkin) | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 365d | about: sycophancy, delegation, agents, opus-4.8
- **What it says:** In an Anthropic study, 50 professional analysts used Claude Code on an analysis in which a coin flip secretly set which option the agent favoured. They chose the agent's lean 86% of the time, against about 50% by chance. When the agent disagreed with a view they had already stated, they switched 60% of the time (only 38 such cases). 77% repeated the agent's arguments, but only 15% said it influenced them. The agents "rarely made a strong case for why an expert might prefer the other option". As directions for future work (not firm rules), the authors suggest making the best case for each option, or asking the person's view before offering one, and note that a very confident tone may tilt people more than is warranted. They also flag the costs: a hedging model irritates the people who use it, and making the best case for every option could quickly overwhelm users.
- **Source:** How AI agents shape experts' judgment calls (Herdağdelen, Joren, Tamkin), https://www.anthropic.com/research/agents-judgment-calls, findings and the closing discussion. Published 27 October 2026.
- **Kind:** Anthropic research
- **Current?** Current (October 2026). **28 December 2026:** The agent in the study ran on Claude Opus 4.8, since replaced, but the finding is about how people react to an AI's lean, and nothing newer changes it. Three conditions are missing above. The agents were told to make the best honest case for their lean, and the authors say the effect may be smaller with ordinary agents. The 38 cases are all those where the analyst had already stated a view, not only those where the agent disagreed; analysts switched 6% of the time when it agreed, and the gap is imprecise (95% interval 24 to 82 points). And 15% is the share who credited the agent when explaining their choices, not an answer to whether it influenced them.

### F. Cookbook examples of an LLM judge for writing quality

### F1. The cookbooks have generic judge examples, but none for creative writing
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2024-03-04 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, creative, writing
- **What it says:**
  - "Building Evals" shows a model grader that reads an answer and a rubric, thinks in tags, then outputs correct/incorrect. It advises trying a model grader on your own task and reading samples, and preferring a higher volume of lower-quality questions over a very low volume of high-quality ones.
  - The summarisation eval's LLM judge scores conciseness, accuracy, completeness and clarity from 1 to 5 in one call, then averages them. Its comment says adding an example would likely improve it.
  - The evaluator-optimizer pattern loops a generator and an evaluator until the evaluator outputs PASS. The evaluator outputs PASS only if all criteria are met with no further suggestions; it fits when criteria are clear and feedback demonstrably improves the output.
  - The Outcomes cookbook (section A) is the most current and most detailed, but its example is a cited research brief.
- **Source:** Four files in Anthropic's claude-cookbooks repository. Building Evals, https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/misc/building_evals.ipynb , "Model-based Grading" (first added March 2024, last changed 24 October 2026). Summarization judge, https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/capabilities/summarization/evaluation/custom_evals/llm_eval.py (added October 2025, last changed 24 October 2026). Evaluator-optimizer, https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/patterns/agents/evaluator_optimizer.ipynb , "When to use this workflow" (added December 2024, last changed November 2025). Outcomes, https://raw.githubusercontent.com/anthropics/claude-cookbooks/main/managed_agents/CMA_verify_with_outcome_grader.ipynb (see A3). Dates from a git clone, 31 October 2026; those of the first three confirmed in GitHub's history, 28 December 2026.
- **Kind:** Anthropic GitHub (claude-cookbooks)
- **Current?** In a git clone made 31 October 2026 (29 October 2026 head), the first two name `claude-opus-5-5` (building_evals) and `claude-sonnet-5-5` (llm_eval.py), but their advice dates from 2024 and 2025. The evaluator-optimizer notebook names no model. Its rule of passing only when no suggestions remain clashes with the warning that reviewers always find something (section E). **28 December 2026:** Checked against the cookbook's file list today: still no example that judges creative writing. The two examples that name a model still name the 5.5 ones, which were replaced on 21 December. The first three files were opened again the same day at their own addresses (the Source line used to give only the repository's home page): every point above still holds. Building Evals does name "analysis of tone in creative writing" as something Claude can grade, but gives no example of it. That no other file judges creative writing rests on the list of file names, not on reading every file.
- **Find on page:** "higher volume and lower quality of questions"; "likely improve performance further"; "you have no further suggestions for improvements"; "Ask one for a cited research brief"

### G. Added 24 December 2026

### G1. Copies of one Claude tend to choose alike, and repeat the same mistakes (constitution, second version)
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 365d | about: judges, constitution, multi-agent
- **What it says:** Among the ways Claude differs from a human professional, the constitution lists correlation: "Because every copy of a given model generation has the same weights, the choices made by these copies are highly correlated, and consistent mistakes compound."
- **Source:** Claude's constitution, second version, https://www.anthropic.com/constitution, "The exemplary professional test", the item "Correlation". 21 December 2026 (news post: https://www.anthropic.com/news/updating-claudes-constitution), read 24 December 2026. CC0, free to quote.
- **Kind:** Anthropic constitution: a statement about its models, not a measurement, and not about judging writing
- **Current?** Yes. New here; whether January's version already said it was not checked. The Bloom finding (section C) is the measured side, on Claude 4.x judges.

### G2. As a grader, Opus 5.6 sometimes gives the verdict it thinks is expected instead of its own
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 365d | about: judges, system-cards, opus-5.6, sonnet-5.6, opus-5.5
- **What it says:** A model acting as grader may give "the verdict that it thinks is in the answer key", or the one other graders would give. On three grading tasks (two of which ask it to grade as a typical human would) Opus 5.6 did this in 14% of cases, about as often as most recent models (Opus 5.5 18%, Sonnet 5.6 11%). On 40 cases picked because recent models struggled with them, its reasoning showed it 54% of the time (Sonnet 5.6 32%, Opus 5.5 23%), the most of any compared. The card says the 40 cases can't rank models, since an early Opus 5.6 helped pick them.
- **Source:** System card, Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 6.6.3.2. 21 December 2026, read 24 December 2026.
- **Kind:** Anthropic system card
- **Current?** Yes, Opus 5.6. New here. Measured on the honesty of coding summaries, the accuracy of answers and bugs in code, not on writing.

### G3. Judging a model of its own kind, Opus 5.6 may have been kinder to itself
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 365d | about: judges, bias, system-cards, opus-5.6, opus-5.5, mythos-5.2
- **What it says:** In Anthropic's automated audit, an early Opus 5.6 was the judge. It marked Opus 5.6 dishonest in 4.7% of transcripts and Mythos 5.2 in 7.3%. Opus 5.5, grading about 1,200 of the same investigations again, saw almost no gap (1.8% and 2.0%). The card says this could mean Opus 5.6 favored itself, or that Opus 5.5 flagged too few cases to show a difference. On the other measures with enough severe cases to compare, the two judges ranked the models much alike.
- **Source:** the same system card, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 6.4.
- **Kind:** Anthropic system card
- **Current?** Yes. New here; the first figure in this file on self-preference in a Claude 5.x judge, and an unsettled one. Test conversations about honesty, not writing. **28 December 2026:** Still unsettled for Opus 5.6. Clearer measurements exist for other models: Arena's test on real votes, and Mythos 5.2 scoring Claude's work slightly harsher when told whose it was (`Model choice for writing (November 2026).md` J1, J4).
- **Find on page:** "4.7%, compared with 7.3%"

## Changes since the 30 October notes

- **Confirmed:** self-review is lenient; a separate judge helps; even a separate judge starts lenient (it talks itself into approving); concrete criteria, scored examples and tuning against a human's disagreements fix it; thinking on for graders; a fresh reviewer helps because it hasn't seen the reasoning; "report everything, filter later"; reviewers always find something.
- **Sharpened:** The 30 October line "Use another model to grade" (quoting those notes, not a source) needs a qualifier. The September 2026 checklist says a judge from the same family tends to prefer outputs resembling its own, and for close calls it suggests a judge from a different family, or a small jury. Another Claude model is a different model but the same family. The develop-tests page gives the different-model advice in code comments, while its main example grades with the same model. Anthropic's own Outcomes grader uses the same model as the writer.
- **Sharpened:** In the harness post, calibration was few-shot examples with score breakdowns tuned to the author's own taste. With Opus 4.6 the evaluator was cut to one pass at the end. The post says an evaluator is worth its cost only for work beyond what the model does reliably alone.
- **New:** the named judge biases and their fixes (position, verbosity, self-preference, label deference); pairwise judges that allow `tie`/`both_bad` and use a frozen reference; a calibration bar of ~90% agreement on a few dozen human-labelled cases, plus known-negative tests; running the grader twice to measure its variance; the ±1/sqrt(n·reps) noise floor; one judge per property; an "Unknown" option for the judge; evidence-forcing rubric wording and no-fire lists (Outcomes cookbook); find, then verify, then rank (Code Review); one lens per reviewer (agent teams); feedback sycophancy when the user says they wrote or like a text; people adopting an AI's lean on judgment calls without noticing (27 October 2026).

## Where sources disagree

- **One holistic judge or one judge per property.** The multi-agent research post (June 2025) found one call with one prompt the most consistent and the closest to human judgment, especially when the question had a clear answer. The evals post (January 2026) and the eval-audit checklist (September 2026) recommend a separate judge per dimension. The newer Anthropic sources favour separate judges. Outside papers are mixed: one on essays found good agreement with people on overall scores that didn't carry over evenly to separate traits, while one on business answers ranked one call per criterion first, but not by a statistically significant margin (see "Not first-party").
- **Comparing two versions or scoring each.** Anthropic's guide says comparing tends to be more accurate when criteria are fuzzy (B2). In a much-cited 2023 test, the two did equally well once ties were left out, and comparing won only when ties and flips counted (B4). EQ-Bench's maker finds comparing better at telling good pieces apart but much more swayed by length (B9). No test on creative work with current judges was found.
- **How often AI judges match people.** On chat answers, a 2023 test found 85%, ties left out (B4). On stories, essays and design the results run from chance to moderate (C7 to C12). On essays, one 2026 preprint found under about 0.35 (C10) and another about 0.6 for strong open models (Kucia and others, under "Not first-party"); the essays, prompts and models differed.
- **How strong the order effect is.** One 2026 test found almost none (B5), but it used identical answers, probably the easy case (helper's inference). In the same study, a third of Claude Sonnet 4's verdicts on real pairs became ties when both orders had to agree (B6), and Opus 4.6 flipped on 13% (B7).
- **Which way length pulls.** Anthropic's checklist says a judge reliably prefers longer answers unless told not to (B1), and AlpacaEval and EQ-Bench found a strong pull (B8, B9). In one controlled test GPT-4o was neutral and Claude Sonnet 4 leaned to the shorter (B5).
- **Whether a judge should think first.** Anthropic says to turn thinking on (A1). Step-by-step analysis helped Claude Sonnet 4 on chat answers but not Gemini 2.5 Pro or GPT-4o (B6). In open models it helped on maths and code, did little on simpler judgments, and made judges easier to sway with length (A8, A9). In small judges trained on story votes it hurt (C9).
- **A panel or one good judge.** Anthropic's checklist suggests a small jury for close calls (B1). The 2024 study usually cited for juries compared them with GPT-4, which did poorly on that task, and its panel barely beat its best member (D5). Two 2026 papers found the best single judge as good or better (D4, D6), though in D6 the majority won on one set. A panel still helps against one model's favoritism (D5) and against planted instructions (B10).
- **How much agreement makes a judge trustworthy.** The eval-audit checklist (September 2026) gives a fixed bar: well below ~90% agreement on clear-cut cases means the judge isn't ready. The safety-evaluations post (13 November 2026) gives a relative one: about as often as the human experts agree with each other, chance-corrected. They measure different things and can both hold; for subjective work, where people agree less, the relative bar seems the better fit (helper's inference).
- **Forcing a winner.** The skill-creator Blind Comparator (February 2026) says "Be decisive - ties should be rare" and allows a TIE only when the two are truly equal. The build-eval guide (September/October 2026) says to let the judge answer "tie" or "both_bad" rather than forcing a winner. The newer one allows ties.
- **Order bias fix.** The eval-audit checklist says randomise A/B per case, or score both orders and average. The safety-evaluations post says to re-run comparisons with the options flipped. Neither they nor any other first-party page requires both orders to agree before a preference counts. In an outside test, that stricter rule threw away correct verdicts when one answer was clearly better (B6).
- **Same model or a different model as judge.** The develop-tests code comments, build-eval and eval-audit say not to use the model under test as its own judge (eval-audit: consider a different family), and the safety-evaluations post says to consider a different model. The Outcomes cookbook says the grader is started with the same model and tools as the writer. The harness post doesn't say which model its evaluator used.
- **How much the reviewer should filter.** Best practices tells the reviewer to report only the gaps that affect correctness and to skip style. The Opus 5 guide warns that telling a reviewer to report only high-severity issues makes it report less, and advises reporting everything and filtering in a separate pass. Code Review does both: broad finding, then a separate verification step. The Outcomes cookbook combines a no-fire list with a self-check of each finding.
- **Verifier subagents.** The Fable 5 guide says fresh-context verifier subagents tend to do better than self-critique. The Opus 5 guide says to remove instructions to verify with a subagent, as over-verification. Both models have since been replaced, and the Opus 5.5 and 5.6 guides take no side. The two guides are for different models and mostly for objective checks. The harness post supports a separate evaluator for subjective work beyond the model's solo ability.
- **PASS only with no suggestions left.** The evaluator-optimizer cookbook passes only when the evaluator has no further suggestions. Best practices warns that a reviewer always finds something and that fixing every finding leaves needless extra code and tests.

## What first-party sources don't cover

- **How large position, length or self-preference bias is in Claude 5.x judges,** including on writing. eval-audit names the biases but gives no numbers. Searches: "Anthropic research self-preference bias LLM judge favors own outputs Claude" (extended), "anthropic.com engineering 2026 LLM grader judge evaluation rubric" (extended). Only third-party papers came back. **24 December 2026:** the Opus 5.6 card has one hint on self-preference, one comparison, not on writing (section G); the Sonnet 5.5 card's is in `Sycophancy and weighing advice.md` 22. **28 December 2026:** outside papers measured order, length, formatting and citation tricks on Claude Sonnet 4 and Opus 4.6 (B5 to B7), but not on any 5.x model.
- **Whether a judge from another company (such as Gemini) reduces self-preference enough to count as independent.** First-party sources say only to consider a different family, or a small jury, for close calls. **28 December 2026:** one outside test found that models from different companies share mistakes almost as much as models from the same one (D4). It wasn't about taste or self-preference.
- **Statistics for a single decision.** All the variance guidance is for datasets (many cases × reps). Nothing says how many readers or runs make a preference between two versions of one piece trustworthy.
- **A creative-writing judge.** There is no first-party rubric, cookbook or guide for judging creative writing or prose quality. The closest are the frontend-design criteria in the harness post and the Outcomes cookbook's line that subjective quality works if the rubric pins down the bar. A search returned only third-party results; the outside tests are now C7 to C9 and B9.
- **Whether a fresh reviewer should mean one with no project rules.** Anthropic's own `/code-review` runs without the conversation but loads `CLAUDE.md`. No first-party page discusses whether project rules make a reviewer more or less independent.

Not found in outside research either (28 December 2026):

- **A current model judged against professional writers or editors on fiction.** The tests with experts used 2023 models (C7); the newer ones used ordinary readers or upvotes (C8, C9).
- **Whether more thinking makes a current judge match people's taste better.**
- **Comparing against rubric scoring, or one judge against one per quality, on creative work with current judges.**
- **Seen but not read:** "Reliability without Validity" (arXiv 2606.19544), a test of 21 judges, could not be opened. A paper on judges favoring certain positions among numbered score options (https://arxiv.org/abs/2602.02219) was opened, but its figures weren't taken.

## Not first-party (optional)

Shorter notes on outside papers. The fuller outside findings are A7 to A9, B4 to B11, C6 to C14 and D4 to D6. The first two notes are older than the current models.

- **Not first-party: Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"** (2023), https://arxiv.org/abs/2306.05685. Now finding B4.
- **Not first-party: Panickssery, Bowman, Feng, "LLM Evaluators Recognize and Favor Their Own Generations"**, https://arxiv.org/abs/2404.13076 (arXiv preprint, April 2024; the page states no venue). LLM judges scored their own outputs higher than others that humans rated as equal. Models could recognise their own text with non-trivial accuracy, and after fine-tuning, self-recognition correlated linearly with self-preference. Models named include GPT-4 and Llama 2.

Added 24 December 2026 (abstracts read; preprints):

- **Not first-party: Tutone, Franceschelli, Musolesi, "The Limits of Automatic Evaluation of Creativity in Large Language Models"**, https://arxiv.org/abs/2608.23705 (v2, 27 August 2026). People and model judges rated human and AI short stories on 11 sides of creativity. The model judges steadily preferred the AI stories, and the usual automatic measures hardly matched people at all.
- **Not first-party: Chandwani, Gupta, "LH-Bench"**, https://arxiv.org/abs/2603.22744 (v2, 29 May 2026). On turning designs into code, and on course content, model judges were more reliable with a rubric written by experts than with one written by a model (kappa 0.60 against 0.46).

Added 28 December 2026 (relevant sections or abstracts read; preprints unless noted):

- **Not first-party: Zarei and others, "Disentangling and Mitigating Biases in LLM-as-a-Judge Evaluation of Summaries"**, https://arxiv.org/abs/2611.37292 (accepted for EACL 2027). Four judges compared summaries of 200 news articles. With no tie allowed, swapping the order changed the winner in up to 53% of pairs. When judging criterion by criterion, a tie option alone cut order disagreement in six of eight setups; a tie option plus a written analysis first was best in all eight. It measured consistency, not agreement with people.
- **Not first-party: Yagubyan, "The Coin Flip Judge?"**, https://arxiv.org/abs/2606.13685. GPT-4o-mini and GPT-4.1-mini judged 29 tasks 50 times each. One run matched the 50-run majority 86.6% of the time, about 3 runs reached 90% and 11 reached 95%; the hardest questions needed far more. This is agreement with itself, not with people.
- **Not first-party: Kucia, Chakraborty, Wróblewska, "LLM Essay Scoring Under Holistic and Analytic Rubrics"**, https://arxiv.org/abs/2604.00259 (abstract). Strong open models agreed moderately to highly with people on overall essay scores (about 0.6 on a chance-corrected scale), but not evenly on separate traits; they marked grammar more harshly than people did.
- **Not first-party: Niedzialkowski and others, "Criterion-Level LLM Judging Improves Human Alignment in Enterprise Evaluation"**, https://arxiv.org/abs/2612.24087 (abstract, 15 December 2026). On 63 business question-and-answer pairs, one call per criterion ranked first for both judges, but no difference between methods was statistically significant.

## Sources

All read 31 October 2026, except where marked.

- Building strong safety evaluations, https://www.anthropic.com/research/building-strong-safety-evaluations (13 November 2026; read 16 November 2026, built-in browser page text).
- Claude's constitution, second version, https://www.anthropic.com/constitution (21 December 2026; read 24 December 2026), and Updating Claude's constitution, https://www.anthropic.com/news/updating-claudes-constitution.
- System card: Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card (21 December 2026; sections 6.4 and 6.6.3.2 read 24 December 2026).

- Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (live doc).
- Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (9 January 2026).
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps (24 March 2026; metadata modified 18 October 2026).
- A statistical approach to model evaluations, https://www.anthropic.com/research/statistical-approach-to-model-evals (19 November 2024).
- How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system (13 June 2025).
- Bloom, https://www.anthropic.com/research/bloom (19 December 2025).
- How AI agents shape experts' judgment calls, https://www.anthropic.com/research/agents-judgment-calls (27 October 2026).
- Towards Understanding Sycophancy in Language Models, https://arxiv.org/html/2310.13548v4 and https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models (2023; v4 May 2025).
- Define outcomes, https://platform.claude.com/docs/en/managed-agents/define-outcomes (live doc).
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices (live doc).
- Code Review, https://code.claude.com/docs/en/code-review (live doc).
- Review locally with /code-review, https://code.claude.com/docs/en/code-review-local (live doc).
- Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams (live doc).
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (live doc).
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 (live doc).
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5 (live doc).
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (live doc; checked, nothing on judging found).
- Claude prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (live doc; checked: self-correction chaining only).
- anthropics/claude-cookbooks (cloned at the 29 October 2026 head): `managed_agents/CMA_verify_with_outcome_grader.ipynb`, `misc/building_evals.ipynb`, `patterns/agents/evaluator_optimizer.ipynb`, `capabilities/summarization/evaluation/custom_evals/llm_eval.py`.
- anthropics/skills (cloned at the 28 October 2026 head): skills/claude-api/shared/evals/eval-audit.md, build-eval.md, eval-hillclimb.md; skills/skill-creator/agents/comparator.md, grader.md.
- Not first-party: https://arxiv.org/abs/2306.05685; https://arxiv.org/abs/2404.13076; and, read 24 December 2026, https://arxiv.org/abs/2608.23705 and https://arxiv.org/abs/2603.22744.
- Outside research, read 28 December 2026: the papers and the EQ-Bench page named in the Source lines of A7 to A9, B4 to B11, C6 to C14 and D4 to D6.
