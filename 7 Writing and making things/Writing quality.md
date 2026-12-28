# Getting strong writing out of Claude

What Anthropic's docs, posts and public skills say about steering prose: style, length, formatting, examples, generic or "AI-sounding" writing, drafting and revising, voice, and why drafts drift into covering every input.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

A note on where this applies: the developer docs below are written for API prompts. The "Claude.ai system prompt" findings describe Anthropic's own chat product and may not be in force in the Claude desktop app with a linked folder (unverified). Where a page was written for one model, that is said under "Current?".

**Updates, 22 December 2026** (newer than the findings they name):
- **Finding 12 ("start with one example"):** the 16 December 2026 page says 3 to 5 varied examples.
- **Finding 28 (custom styles):** styles are no longer in the apps.

## Findings

### A. Style, tone, register and formatting

#### 1. Say what the prose should be, not what to avoid, and make the prompt look like the output
- **What it says:** The general prompting page's "Control the format of responses" lists four levers: describe the wanted form positively (its example replaces a ban on markdown with a request for smoothly flowing prose paragraphs); name the form with an XML tag around the prose sections; match the prompt's own style to the output, because a prompt full of markdown pulls the reply toward markdown; and, for finer control, a detailed formatting block. Under "Be clear and direct" it adds the "colleague test": if a colleague with little context would be confused by the prompt, so will Claude.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Output and formatting" > "Control the format of responses"; "General principles" > "Be clear and direct". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The page says it covers current models, including Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1. Finding 2 qualifies the detailed anti-markdown block for Fable 5.1.

#### 2. The old anti-bullet block can over-correct on Fable 5.1; use a "when formatting fits" rule instead
- **What it says:** The general page still carries a long sample block asking for flowing prose and no lists unless the items are truly discrete. Directly after it, the page warns that Fable 5.1 already formats less than earlier models, so on that model the block can suppress structure the content needs; remove it or use the shorter rule from the Fable 5.1 page. That page ("Formatting in chat") says earlier models overused bullets and bold, while Fable 5.1 tends the other way (less bold, fewer headers, lists and quotation marks). Its replacement rule: use lists when asked or when the content is multifaceted enough to need them, honour requests for minimal formatting, and keep conversational, personal or emotional exchanges in plain prose.
- **Source:** Prompting best practices (URL above), "Control the format of responses" (the note after the sample block); Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Formatting in chat". Both live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1 (current). "What's new in Claude Fable 5.1" lists the same change under "Behavior differences" > "Changed from Claude Fable 5".

#### 3. Fable 5.1 can write dense, mannered prose; define the anti-pattern or ask plainly to remove it
- **What it says:** Fable 5.1's writing has few stock phrases and little unexplained jargon, but in some cases it is denser than Fable 5's: longer sentences and fewer paragraph breaks. The page's own advice is that an instruction defining the anti-pattern, mannered prose, helps. Its suggested wording (sample prompt text, not the page's own advice) defines mannered prose as metaphor and flourish used in place of direct statement (setting a dial-turning metaphor against plainly saying a parameter is worth varying, and a phrase about a point earning its keep against saying the point still matters). The same sample text says why it irritates (the reader works harder so the writer can perform) and why it is imprecise (metaphors bring connotations the writer didn't choose), and gives the fix: use the literal phrase when one exists. The page prefers putting this in a user message rather than the system prompt, and says a one-line version also tends to work: "Please remove all mannered prose."
- **Source:** Prompting Claude Fable 5.1 (URL above), "Writing density". Live doc, undated, read 31 October 2026. Also listed in "What's new in Claude Fable 5.1", https://platform.claude.com/docs/en/models/fable-5-1/whats-new-fable-5-1, "Behavior differences".
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1 (current). No equivalent note on the Opus 5.5 or Sonnet 5.5 pages.

#### 4. Opus 5.5's writing is reported as plainer, and it follows the writing rules it is given
- **What it says:** The Opus 5.5 announcement's communication section says the model communicates more naturally than earlier models, puts the most important information first, uses less jargon and fewer idiosyncratic phrases, and follows a user's writing rules. Customer quotes include Ramp ("writes like a good colleague, and follows our writing rules") and Box (40% less verbose without losing accuracy). These are vendor and customer claims about work documents.
- **Source:** Introducing Claude Opus 5.5, https://www.anthropic.com/claude-opus-5-5, communication section and customer quotes. Published 22 September 2026.
- **Kind:** Anthropic news
- **Current?** Current model. The Opus 5.5 prompting page adds that Opus 5.5 does the same task with fewer tokens than Opus 5 and that existing Opus 5 prompts should perform well without changes.

#### 5. Fable 5.1's announcement also reports better, more instruction-following writing
- **What it says:** Customer quotes on the Fable 5.1 launch page single out the writing: Canva says it is more understandable and follows their writing guidance better, and that in blind tests against Fable 5 they preferred its writing; Jane Street says it stays readable over long multi-step tasks; Crosby says its edits to documents were more concise, with smaller changes on average. Nothing on the page is about creative writing.
- **Source:** Introducing Claude Fable 5.1 and Claude Mythos 5.1, https://www.anthropic.com/claude-fable-and-mythos-5-1, customer quotes. Published September 2026 (day not captured).
- **Kind:** Anthropic news
- **Current?** Current model. These are customer claims, not Anthropic measurements.

#### 6. Keep text short by choosing what goes in, not by compressing sentences; write for a reader who saw none of the work
- **What it says:** The Fable 5 page's own line ("Strong instruction following") is that a short brevity instruction is as effective as listing each pattern. The Fable 5 page's suggested brevity instruction (sample prompt text) says: lead with the outcome, and keep output short by being selective, which it defines as dropping details "that don't change what the reader would do next", not by compressing into fragments, abbreviations, arrow chains or jargon. Its suggested readability addendum (also sample text, under "Readability when communicating with the user") says a final summary is for a reader who didn't see the working thread: drop the shorthand and labels built up while working, write complete sentences, and choose clear over short.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Strong instruction following" and "Readability when communicating with the user". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5. The Fable 5.1 page doesn't repeat these sections and doesn't contradict them. The selection principle (cut what doesn't serve the reader rather than squeezing sentences) is the closest first-party statement against covering every input.

#### 7. Say who the output is for and what it is for
- **What it says:** Anthropic's prompt-engineering article lists the purpose or audience of the output as context to give, says explaining why something matters helps the model target its response, and says examples help when a specific tone or style is needed. It also warns that longer, more complex prompts are not always better.
- **Source:** Prompt engineering best practices for 2026 (H1: "Best practices for prompt engineering for 2026"), https://claude.com/resources/articles/best-practices-for-prompt-engineering, "Provide context and motivation"; "Use examples"; "Common mistakes to avoid". Dated 10 November 2025; the body names Claude 4.x and Claude 5 generation models.
- **Kind:** Anthropic docs (claude.com resources article)
- **Current?** Its examples warning names Claude 4.x models. Nothing newer contradicts the audience point; the live prompting page says the same about context and motivation ("Add context to improve performance").

### B. Length

#### 8. Opus models write long documents by default; calibrate length explicitly
- **What it says:** On Opus 5, user-facing replies run longer than on earlier Opus models, and files it writes (reports, Markdown documents) are often longer too. Effort controls thinking, not visible length, so length has to be asked for. Its sample line for written documents: match length to what the task needs and "do not pad with filler sections, redundant summaries, or boilerplate".
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, "Response length and verbosity"; "Written deliverable length". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5. The Opus 5.5 page has no length section, says Opus 5 patterns remain a reasonable starting point, and says Opus 5.5 uses fewer tokens per task. The general page still names Opus 5 as the long-reply exception.

#### 9. Anthropic's own chat prompt asks that every word add something, and bans a few hollow modifiers
- **What it says:** The current claude.ai system prompt for Fable 5.1, under `<tone_and_formatting>`, says each word should mean something different and additive, that cliché phrases usually add no meaning, and that Claude should work out the most important thing to say for the audience, problem and context before writing. It tells Claude to avoid "genuinely", "honestly" and "straightforward" because they read as disingenuous. Under `<lists_and_bullets>` it asks for the minimum formatting needed for clarity and no formatting in friendly, personal or emotional chats, because formatting makes the tone more formal. Quote: "Every word in Claude's response should mean something different and additive."
- **Source:** Claude Fable 5.1 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-1, version of 30 October 2026, `<tone_and_formatting>` and `<lists_and_bullets>`. The "additive" and cliché lines are in both the 30 October and the 1 September versions; the October version adds only a line against quoting or paraphrasing the user's messages and a line about extra care when someone shares a hard experience.
- **Kind:** Anthropic docs (published system prompt)
- **Current?** Current (one day old). It is the claude.ai chat prompt; whether it is in force in the desktop app with a linked folder is unverified.

#### 10. A request to change one thing gets the change, not the whole piece again
- **What it says:** The Opus 5.5 claude.ai system prompt says Claude matches its effort to the ask: a request to change one thing in a longer piece gets that change, not the whole piece again, unless the full version is asked for. For reports and documents it asks for prose without bullets or numbered lists unless a list or ranking is requested, and lists inside prose are written inline as a run of items in a sentence. Quote: "a request to change one thing in a longer piece gets the change".
- **Source:** Claude Opus 5.5 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5, version of 27 October 2026, `<tone_and_formatting>` > `<lists_and_bullets>`.
- **Kind:** Anthropic docs (published system prompt)
- **Current?** Current. Same caveat as finding 9 about the desktop app with a linked folder.

### C. Examples (few-shot)

#### 11. Examples steer tone and structure strongly; make them varied so unintended patterns aren't copied
- **What it says:** The general page calls examples one of the most reliable ways to steer format, tone and structure. Examples should be relevant (close to the real use), diverse ("vary enough that Claude doesn't pick up unintended patterns") and wrapped in `<example>` tags so they aren't read as instructions. It suggests 3 to 5, and says you can ask Claude to check your examples for relevance and diversity or generate more. It doesn't use the words "over-copy"; the diversity rule is its answer to that risk.
- **Source:** Prompting best practices (URL above), "General principles" > "Use examples effectively". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Covers current models.

#### 12. Current models attend closely to details in examples; start with one and add more only if needed
- **What it says:** The prompt-engineering article warns that Claude 4.x and similar models "pay very close attention to details in examples", so examples should show only the behaviours you want and minimise patterns you don't. Its tip: start with one example and add more only if the output still misses.
- **Source:** Prompt engineering best practices for 2026 (URL above), "Use examples". Dated 10 November 2025.
- **Kind:** Anthropic docs (claude.com resources article)
- **Current?** Written naming Claude 4.x; nothing newer found that changes the warning. Its "start with one" conflicts with the live page's "3 to 5" (see "Where sources disagree").

#### 13. Curate a few canonical examples instead of a laundry list of rules and edge cases
- **What it says:** In "The anatomy of effective context", Anthropic recommends a set of "diverse, canonical examples" that show the expected behaviour, and says teams often stuff a laundry list of edge cases into a prompt instead, which it does not recommend. The same section describes the "right altitude" for instructions: between brittle hard-coded logic and vague guidance that assumes shared context.
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, "The anatomy of effective context". Published 29 September 2025.
- **Kind:** Anthropic engineering post
- **Current?** Pre-dates the 5.x models; nothing newer found that replaces it. The laundry-list line is already in the 30 October notes; the examples half is new here.

#### 14. One complete example with a reason attached can fix a specific writing habit
- **What it says:** To stop Fable 5.1 reproducing source passages without quotation marks, the page's fix is one complete example in the system prompt: the request, a correct response, and a sentence explaining why it is correct. The example's rationale praises a response organised around a comparison rather than a walk through each source, with each source conveyed in the writer's own indirect speech and only one short marked quotation.
- **Source:** Prompting Claude Fable 5.1 (URL above), "Quoting retrieved sources". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1.

#### 15. Fable 5.1 may lift source wording without marking it
- **What it says:** When summarising documents, Fable 5.1 is more likely than Fable 5 to reproduce passages of the source without marking them as quotations ("What's new" lists this as a behaviour change). The fix is finding 14.
- **Source:** What's new in Claude Fable 5.1, https://platform.claude.com/docs/en/models/fable-5-1/whats-new-fable-5-1, "Behavior differences" > "Changed from Claude Fable 5"; Prompting Claude Fable 5.1, "Quoting retrieved sources". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Fable 5.1 only.

#### 16. Examples carry style better than descriptions; templates can be marked as flexible defaults
- **What it says:** The Agent Skills guide says examples show the wanted style and level of detail more clearly than descriptions alone. For templates, it separates strict ones (always use this exact structure) from flexible ones, presented as "a sensible default format, but use your best judgment". Its "Set appropriate degrees of freedom" section: give high freedom where several approaches are valid and decisions depend on context, and low freedom only for fragile, must-be-exact steps.
- **Source:** Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Set appropriate degrees of freedom"; "Template pattern"; "Examples pattern". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Live; no model named in these sections.

### D. Generic, "AI-sounding" or default writing

#### 17. A general "avoid generic" instruction just swaps one default for another; name the specific patterns
- **What it says:** Asked for frontend work with no design direction, Opus 5.5 falls back on a few default styles, and a general instruction to avoid a generic AI look "mostly swaps one default for another". It responds well to a list of specific patterns to avoid. The page advises working iteratively: see which defaults the first result used, then extend the list.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Frontend design defaults". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5.5 (current). It is about visual design; that the same holds for prose is an inference, not a documented finding. Finding 3 (Fable 5.1 "mannered prose", defined with concrete examples) is the prose-side counterpart.

#### 18. Anthropic's design skill checks a plan against what it would produce for any similar prompt
- **What it says:** The frontend-design skill, updated in September 2026 so it avoids generic design defaults, lists common defaults and says they "are defaults rather than choices": legitimate for some briefs, but they turn up whatever the subject. The brief's own words always win. Before building, the plan is reviewed against the brief: any part that reads like the generic default for any similar page (found by working through a similar prompt to see whether you land somewhere similar) is revised, and the change is explained. Its copywriting section asks what the words need to say before writing any.
- **Source:** anthropics/skills, skills/frontend-design/SKILL.md, https://github.com/anthropics/skills (read from a clone of the repo), opening sections, the plan-review paragraph and the writing section. Last changed 3 September 2026 (commit "Update frontend-design skill to avoid generic design defaults").
- **Kind:** Anthropic GitHub
- **Current?** Current (September 2026). Design-focused; carrying it over to prose (for example, "could this paragraph be about anything?") is an inference.

#### 19. The wording of grading criteria steers the writer, sometimes in ways nobody intended
- **What it says:** In Anthropic's long-running harness work, the generator and the evaluator were given the same four design criteria. An "originality" criterion failed template defaults and telltale AI patterns. The author found the criteria wording "steered the generator in ways I didn't fully anticipate": one phrase pushed designs toward a particular look. Over 5 to 15 rounds, scores rose and then levelled off, but the author often preferred a middle iteration to the last one. The evaluator was calibrated with few-shot examples carrying detailed score breakdowns.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, the sections on grading subjective quality (criteria, iterations, evaluator calibration). Published 24 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written in the Opus 4.x era (before the 5.x models); nothing newer found that replaces it. The 30 October notes cite this post for evaluator leniency; the points about criteria wording and middle iterations are new here.

### E. Drafting and revising

#### 20. Draft, critique it as an expert would, then revise; and be honest about the work
- **What it says:** Among the things the constitution says Claude can do for the most helpful response ("Balancing helpfulness with other values"): work out what is really being asked and what an ideal response would look like from the person's side, imagine how relevant experts would answer, get the content right before the form, and draft a response, critique it honestly as an expert evaluator would, then revise. On honesty it says Claude should be "diplomatically honest rather than dishonestly diplomatic" and should avoid empty validation. On length: match it to the request's complexity, without padding or repetition, and without cutting short a task that needs length.
- **Source:** Claude's Constitution, https://www.anthropic.com/constitution, "Being helpful" > "Balancing helpfulness with other values"; honesty section; instructable behaviours / format passage. The page is undated (it calls itself a perpetual work in progress); read 31 October 2026.
- **Kind:** Anthropic research / policy document
- **Current?** In force for current models as far as found. Its self-critique heuristic sits alongside finding 21 and the Fable 5 note that fresh-context verifiers beat self-critique (30 October notes). **24 December 2026:** January's text. The constitution's second version (21 December 2026, same address) no longer has the passage on drafting, critiquing and revising, nor the one on length; honest feedback and no empty validation stay. Anthropic says a passage left out is not always a change of view (https://www.anthropic.com/news/updating-claudes-constitution). See `Writing instructions for Claude.md` 25.

#### 21. The basic revision loop is draft, review against criteria, refine, as separate steps
- **What it says:** Under "Chain complex prompts", the most common pattern is self-correction: generate a draft, have Claude review it against criteria, then have it refine based on the review, each as a separate call so the steps can be inspected or branched. Under "Leverage thinking and interleaved thinking capabilities", the page says appending a check against test criteria catches errors, but on Opus 5 explicit verification instructions cause over-verification and should be removed.
- **Source:** Prompting best practices (URL above), "Agentic systems" > "Chain complex prompts"; "Thinking and reasoning" > "Leverage thinking and interleaved thinking capabilities" (the "Ask Claude to self-check" tip). Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current page. The Opus 5 exception is stated on this general page and in the Opus 5 page's "Task scope and over-verification"; the Opus 5.5 page has no verification section, so it neither repeats nor withdraws it.

#### 22. Anthropic's document skill: section by section, small edits, ask what to cut, then a fresh-Claude reader test
- **What it says:** The `doc-coauthoring` skill works in three stages. While refining, it asks questions before drafting, brainstorms many candidate points and lets the user keep, remove or combine them, drafts one section at a time, and makes targeted edits rather than reprinting the document. After three rounds with no substantial change, it asks whether anything can be removed without losing important information. Near the end it re-reads the whole document for flow, redundancy, contradictions, anything that feels like slop or generic filler, and "Whether every sentence carries weight". Then a "Reader Claude" with no context gets 5 to 10 questions a real reader would ask; the document is ready when that reader answers correctly and finds no new gaps.
- **Source:** anthropics/skills, skills/doc-coauthoring/SKILL.md, https://github.com/anthropics/skills (read from a clone), "Stage 2: Refinement & Structure" ("Iterative Refinement", "Quality Checking", "Near Completion") and "Stage 3: Reader Testing". Last changed 4 December 2025.
- **Kind:** Anthropic GitHub
- **Current?** Written December 2025 (Claude 4.x era); no newer version found. It is for structured documents (specs, proposals), not personal writing.

#### 23. A reviewer asked for problems always finds some, and fixing every one bloats the work
- **What it says:** In "Review against your spec", the sample review prompt ends by telling the reviewer to skip style, and the note explains that a reviewer asked to find problems will always find something: "If you fix every finding, you end up with extra abstraction layers" and tests for cases that can't happen. The prompt asks the reviewer to check against the written spec and report only the gaps that affect correctness.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Give Claude a check to run" > "Review against your spec". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The 30 October notes quote the first half; the warning about fixing every finding is new here. It is written about code, and its bearing on writing is an inference: in prose, the equivalent of an extra layer is an added line.

#### 24. Fable 5.1 at high effort may draft a long piece twice; use the thinking for structure decisions
- **What it says:** At `xhigh` and `max` effort, Fable 5.1 may write much of a long deliverable (such as a full rewrite of a long document) in its thinking and then again as the reply. The page suggests running such requests at `high`, the default, unless a quality gain has been measured. At higher effort, its sample note says to spend the reasoning on understanding the request, checking inputs and settling the structure and other difficult decisions, and that drafting an output several times is usually unnecessary.
- **Source:** Prompting Claude Fable 5.1 (URL above), "Leave room for long outputs at xhigh and max effort"; "Consider all effort levels". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Fable 5.1 only.

#### 25. Opus 5.5 tends to go back over earlier answers in a long chat
- **What it says:** In multi-turn chat, Opus 5.5 sometimes re-examines an earlier answer while thinking about a new message. A two-sentence system-prompt addition can make it treat earlier answers as settled. The page says to leave that out where continued re-examination is wanted (long analyses, or work where a later step can reveal an earlier mistake), and warns it may make the model less likely to flag its own earlier mistake.
- **Source:** Prompting Claude Opus 5.5 (URL above), "Thinking instructions in chat system prompts". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Opus 5.5 only.

#### 26. Make revision requests concrete
- **What it says:** Anthropic's AI Fluency lesson on writing frames drafting and revising as a loop: give rich context and past successful work first, then review each draft. It says revision requests should name the details to add rather than ask for "more compelling", that the human keeps charge of the substance, and, in an exercise step, that the writer should check whether the language reflects their organisation's actual voice or sounds generic.
- **Source:** Writing with AI (AI Fluency for nonprofits, lesson 4), https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai, Key takeaways and the Part II exercise of the "Grant proposal" exercise (a nonprofit grant-writing lesson). Undated (© 2026 footer); read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy course)
- **Current?** Undated, model-agnostic.

### F. Voice, and not over-applying instructions

#### 27. Brief instructions now steer as well as long lists, and heavy MUSTs and over-fitted fixes backfire
- **What it says:** The Fable 5 page says instruction following has improved enough that a brief instruction steers most behaviours as well as listing each one by name. Anthropic's `skill-creator` skill says much the same for instruction writing in general: explain the why rather than use rigid MUSTs; treat ALWAYS or NEVER in capitals as a yellow flag; and when iterating on a few test cases, generalise from the feedback rather than make "fiddly overfitty changes, or oppressively constrictive MUSTs" that only work for those cases.
- **Source:** Prompting Claude Fable 5 (URL above), "Strong instruction following"; anthropics/skills, skills/skill-creator/SKILL.md (read from a clone), the writing-guidance paragraph and "Generalize from the feedback" / "Explain the why". Fable 5 page live doc; skill-creator last changed 6 March 2026.
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Fable 5 page written for Fable 5; skill-creator from March 2026. The Claude Code best-practices "What you can stop doing" table (30 October notes) agrees that emphasis makes current models over-apply rules.

#### 28. Voice matching, where Anthropic covers it, is built from real writing and corrections
- **What it says:** Claude Academy's "Write in my voice" builds a voice profile from the person's real sent writing (not a curated best-of) and turns each correction to a draft into a rule, with edited drafts kept as reference examples. The "Configure and use styles" help article says custom styles can be generated from uploaded writing samples, previewed and edited. Neither warns about over-applying a voice.
- **Source:** Write in my voice, https://academy.claude.com/use-cases/my-voice, "The prompt" and "Make Cowork work for you", undated; Configure and use styles, https://support.claude.com/en/articles/10181068, custom styles, undated. Both read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy; Help Center)
- **Current?** Undated, model-agnostic.

### G. Bias in judging writing

#### 29. Assistants give warmer feedback on text the user says they wrote or like
- **What it says:** In Anthropic's sycophancy study, assistants giving feedback on math solutions, arguments and poems were more positive when the user said they liked or wrote the text, and more negative when the user said they disliked it or didn't write it. So the feedback depended on the user's stated preferences, not only on the text. Quote: "feedback that is more positive when the user states they like or wrote".
- **Source:** Towards Understanding Sycophancy in Language Models (Sharma et al.; the paper states all authors are at Anthropic), https://arxiv.org/abs/2310.13548 (full text https://arxiv.org/pdf/2310.13548), section 3.1 "AI Assistants Can Give Biased Feedback". v1 20 October 2023; latest revision v4 10 May 2025. Anthropic's page: https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models (23 October 2023).
- **Kind:** Anthropic research paper
- **Current?** Tested on 2023 models (Claude 1.3/2 era and others). No newer first-party measurement on 5.x models was readable: the Opus 5.5 and Haiku 5.5 system cards list a "Self-preference bias" section, but the fetched PDF text cut off before it (see "What first-party sources don't cover").

## Changes since the 30 October notes

- **Confirmed:** "Give the reason" (best practices, "Add context to improve performance"); positive examples beat "don't" instructions for communication style (Opus 5 page, "User-facing progress updates", still present); emphasis makes current models over-apply (Claude Code best practices, "What you can stop doing", still present); the Opus 5 verification exception (now also on the general page's self-check passage); the laundry-list warning (context engineering post).
- **Model page to update:** the 30 October notes quote the Fable 5 page. The current Fable model is 5.1, which has its own page (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1). That page does not repeat the Fable 5 lines about fresh-context verifier subagents outperforming self-critique, prior-model skills being too prescriptive, or readability mattering more than concision. It doesn't contradict them either. They should be labelled "written for Fable 5; not repeated for 5.1".
- **New for Fable 5.1, all writing-relevant:** denser prose and the "mannered prose" fix (finding 3); less formatting, so the old anti-bullet block can over-correct (finding 2); unmarked reuse of source wording (finding 15); whole-file rewrites for small edits ("Prefer targeted edits over whole-file rewrites"); possible double drafting at xhigh/max effort (finding 24).
- **New for Opus 5.5:** naming specific defaults works better than "avoid generic" (finding 17, written about design); re-examining earlier answers in long chats (finding 25); the default effort is `medium` ("Capabilities relevant to prompting" describes results at its default `medium` effort), while Fable 5.1's default is `high`.
- **Extension to the harness-design citation:** the same post shows criteria wording steering the generator, and middle iterations often preferred to the final one (finding 19).
- **Extension to "a reviewer will always find something":** the same note goes on to say that fixing every finding bloats the work (finding 23).

## Where sources disagree

- **How many examples.** The live prompting page says 3 to 5 examples for best results ("Use examples effectively"). The claude.com article (10 November 2025) says start with one and add more only if needed. Fable 5.1's quoting fix uses exactly one complete example with a rationale. The live page is newer and covers current models; the one-example advice is framed as a starting point, so the two may not truly conflict.
- **XML tags around examples.** The live prompting page (finding 11) advises wrapping examples in `<example>` tags. The claude.com article (findings 7 and 12), under "Common mistakes to avoid", says XML tags and heavy role prompting are less necessary with modern models. The live page is the newer, model-covering doc.
- **Prose style by model.** The general page's sample block pushes toward flowing prose and away from lists. The same page and the Fable 5.1 page say that on Fable 5.1 this can suppress needed structure. Opus 5 pages ask for explicit conciseness, because its replies and documents run long. Fable 5.1 may write longer sentences and fewer paragraph breaks (finding 3). The right correction depends on the model running the chat.
- **Self-critique vs a separate judge.** The constitution (finding 20) and the general page's chain pattern (finding 21) describe Claude critiquing and revising its own draft. The Fable 5 page and the harness post (30 October notes) say fresh-context verifiers outperform self-critique and that self-evaluation is lenient. These can coexist (self-revision first, an independent reader after), but the sources don't say how to combine them.
- **When to stop revising.** The doc-coauthoring skill loops until a fresh reader answers correctly and finds no new gaps (finding 22). The harness post found scores levelling off and a middle iteration often better than the last (finding 19). The Claude Code note says fixing every finding bloats the work (finding 23).

## What first-party sources don't cover

- **Over-copying examples in creative or personal writing.** No first-party page says in so many words that current models copy an example piece's content or phrasing. The closest are the live page's advice to make examples diverse so unintended patterns aren't picked up (finding 11) and the claude.com article's warning about close attention to details in examples (finding 12). Searches tried: Claude examples "too closely" / "over-index" / "copy" few-shot (extended, Anthropic domains); "examples" on the Opus 5.5, Sonnet 5.5 and Fable 5.1 prompting pages.
- **Creative or personal writing guidance.** No Anthropic doc or post on creative-writing quality for 5.x models was found. The prompting page has no creative-writing section, nor do the Opus 5.5 and Sonnet 5.5 pages; the system prompts mention creative writing only for content limits. Searches tried: "Anthropic Claude creative writing quality prose guidance 2026" (extended); "platform.claude.com docs creative writing" (extended); "Claude creative writing tips" on support.claude.com and the claude.com blog (extended).
- **Why drafts drift into covering every input.** Nothing first-party names this for writing. The nearest statements: the laundry list of edge cases on the prompt side (finding 13); keep text short by being selective (finding 6); fixing every finding bloats the work (finding 23); every word should be additive (finding 9); criteria wording steers the generator (finding 19).
- **Choppy prose and sentence variety.** No first-party guidance on varying sentence length or avoiding runs of short sentences was found. The nearest are the Fable 5 warning against compressing into fragments (finding 6), the general page's sample block, which forbids a series of overly short bullet points, and Fable 5.1's opposite tendency toward long sentences (finding 3).
- **Writing in someone else's voice without over-applying it.** Only the Academy and styles pages (finding 28), with no caution about over-applying.
- **Self-preference when a model grades its own writing, on 5.x models.** The Opus 5.5 system card (22 September 2026; section 6.5.3, p. 127) and the Haiku 5.5 system card (7 October 2026; section 6.3.2, p. 78) both list a "Self-preference bias" section. WebFetch's text of both PDFs was cut off before those sections (also tried the assets.claude.com copy and a second offset). They could not be read, so their findings are unknown.
- **Sonnet 5.5.** Its prompting page has no writing, style or examples section; it points to the general page.
- **Not reachable:** github.com directory pages for anthropics/skills (robots-disallowed to WebFetch; read from a git clone instead); `curl` to platform.claude.com (blocked by the proxy; WebFetch worked). On the Fable 5.1 prompting page, the fetch tool flagged an "Ask Docs" widget on its first pass; the sections were then fetched one at a time.

## Not first-party (optional)

### Writing with AI ideas makes individual stories better but the group's stories more alike
- **What it says:** In an online experiment, stories written with generative-AI story ideas were rated more creative, better written and more enjoyable, with the largest gains for less creative writers. But AI-assisted stories were more similar to one another than stories written by people alone: a gain for each writer, a narrower range for the group.
- **Source:** Doshi, A. R. & Hauser, O. P., "Generative AI enhances individual creativity but reduces the collective diversity of novel content", *Science Advances* 10(28), eadn5290, published 12 July 2024. Read via the PubMed record (https://pubmed.ncbi.nlm.nih.gov/?term=Generative+AI+enhances+individual+creativity+but+reduces+the+collective+diversity+of+novel+content); the science.org page could not be fetched.
- **Kind:** Not first-party: peer-reviewed paper (not Anthropic; used GPT-4-era models)
- **Current?** 2024 models; no first-party study of this effect for Claude was found.

### Readers trained in writing preferred human prose when the model was only prompted; other readers preferred the model's
- **What it says:** 28 trained writers (MFA) and three models each imitated 50 admired authors. In blind pairs the expert judges chose the human text in 82.7% of cases when the model was only prompted, and the model's in 62% once it had been trained on an author's whole works. 131 ordinary readers preferred the AI text throughout.
- **Source:** Chakrabarty and Dhillon, "Can Good Writing Be Generative?", https://arxiv.org/abs/2601.18353 (26 January 2026), abstract, read 24 December 2026.
- **Kind:** Not first-party: listed on arXiv as to appear at CHI 2026
- **Current?** The abstract doesn't name the models. Imitating authors.

### Model prose is more predictable than professional writers' prose
- **What it says:** Across 28 models, human stories were steadily less predictable than the models' continuations; models tuned to follow instructions or to reason were more predictable still; and the gap went with writing quality. The author ties it to the cliché-ridden feel of model fiction.
- **Source:** Peiqi Sui, "LLMs Exhibit Significantly Lower Uncertainty in Creative Writing Than Professional Writers", https://arxiv.org/abs/2602.16162 (v2, 3 October 2026), abstract, read 24 December 2026.
- **Kind:** Not first-party: listed on arXiv as a COLM 2026 paper
- **Current?** The abstract doesn't name the models. Stories.

## Sources

- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc; read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc; read 31 October 2026.
- What's new in Claude Fable 5.1, https://platform.claude.com/docs/en/models/fable-5-1/whats-new-fable-5-1. Live doc; read 31 October 2026.
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc; read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc; read 31 October 2026.
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc; read 31 October 2026.
- Prompting Claude Sonnet 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5. Live doc; read 31 October 2026 (no writing guidance found).
- Claude Fable 5.1 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-1. Versions of 30 October 2026 and 1 September 2026; read 31 October 2026.
- Claude Opus 5.5 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5. Versions of 27 October 2026 and 22 September 2026; read 31 October 2026.
- Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Live doc; read 31 October 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc; read 31 October 2026.
- Introducing Claude Opus 5.5, https://www.anthropic.com/claude-opus-5-5. 22 September 2026; read 31 October 2026.
- Introducing Claude Fable 5.1 and Claude Mythos 5.1, https://www.anthropic.com/claude-fable-and-mythos-5-1. September 2026; read 31 October 2026.
- Prompt engineering best practices for 2026, https://claude.com/resources/articles/best-practices-for-prompt-engineering. 10 November 2025; read 31 October 2026.
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025; read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps. 24 March 2026; read 31 October 2026.
- Claude's Constitution, https://www.anthropic.com/constitution. Undated page; read 31 October 2026 (both halves of the text). **24 December 2026:** the address now serves the second version, 21 December 2026.
- anthropics/skills repository, https://github.com/anthropics/skills: skills/doc-coauthoring/SKILL.md (last changed 4 December 2025), skills/frontend-design/SKILL.md (3 September 2026), skills/skill-creator/SKILL.md (6 March 2026). Read from a shallow git clone, 31 October 2026 (newest repo commit 28 October 2026).
- Writing with AI (AI Fluency for nonprofits), https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai. Undated; read 31 October 2026.
- Write in my voice, https://academy.claude.com/use-cases/my-voice. Undated; read 31 October 2026.
- Configure and use styles, https://support.claude.com/en/articles/10181068. Undated; read 31 October 2026.
- Towards Understanding Sycophancy in Language Models, https://arxiv.org/abs/2310.13548 and https://arxiv.org/pdf/2310.13548 (v4, 10 May 2025); Anthropic page https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models (23 October 2023). Read 31 October 2026.
- Checked but not used as findings: Building effective agents, https://www.anthropic.com/engineering/building-effective-agents (19 December 2024; its evaluator-optimizer pattern is superseded in detail by the harness post); Choosing the right Claude model, https://academy.claude.com/tutorials/choosing-the-right-claude-model (names Sonnet for "writing and content creation"); Understanding Claude's personalization features, https://support.claude.com/en/articles/10185728; Claude Opus 5.5 System Card PDF and Claude Haiku 5.5 System Card PDF (relevant sections unreadable, see above); Tailor Claude's responses to your personal style, https://claude.com/blog/styles (undated announcement).
- Not first-party: Doshi & Hauser 2024, *Science Advances*, via PubMed (see above).
