# Prompting: how to ask Claude for things, and where Anthropic's advice lives

This file covers how to write good prompts, both as an everyday user of the Claude apps and when building a prompt that an app sends to Claude. It also maps the main places Anthropic publishes prompting advice (not every Academy lesson that touches on prompting): the platform docs (the general pages and one page per model), Claude Academy courses and tutorials, the help center and the Claude blog. It matters for any project run with Claude (a history paper, a physics project, a class, a personal or coding project) because what Claude gives back depends mostly on what the person puts in: the context, what done looks like, and how the two of them go back and forth. It builds on three earlier files in this set (31 October 2026): `Writing instructions for Claude.md` (rules files, CLAUDE.md, system prompts), `Current models.md` (model-by-model behavior, effort, thinking) and `Writing quality.md` (getting strong writing). Where those files already cover a point, this file points to them and adds only what is new.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

**Updates, 22 December 2026** (newer than the findings they name):
- **D3:** the effort menu now has an Extra level.

## Contents

- Findings
  - A. The map: where Anthropic's prompting advice lives now (A1 to A6)
  - B. The core techniques, and what is new or easy to miss (B1 to B8)
  - C. Prefill: gone, and what replaced it (C1)
  - D. Thinking and effort, as they bear on prompting (D1 to D3)
  - E. The new Fable 5.2 page, and other model-page items not in the earlier files (E1 to E7)
  - F. Everyday habits for chat and Cowork (F1 to F12)
  - G. "Description" in Anthropic's AI Fluency courses: how to describe a task (G1 to G4)
  - H. Prompts that an app sends: testing and fixing them (H1 to H5)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. The map: where Anthropic's prompting advice lives now

#### A1. The platform docs' prompting section is now just two general pages plus one page per model
- **What it says:** The "Prompt engineering" section of the platform docs now has an Overview page, a "Prompting best practices" page, and model pages: Fable 5.2, Fable 5.1, Fable 5, Opus 5.5, Opus 5, Opus 4.8, Sonnet 5.5, Sonnet 5 and Haiku 5.5. The old one-technique pages are gone. I tried the old addresses for prompt chaining (`chain-prompts`), templates and variables (`prompt-templates-and-variables`) and prefill (`prefill-claudes-response`). The first two now serve the best-practices page and the third serves the Overview. The best-practices page now holds every technique (clarity, context, examples, XML tags, roles, long context, formatting, tool use, thinking, agents) in one place. The Overview calls it the "living reference" and says to start there.
- **Source:** Prompt engineering overview, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview, left navigation and "How to prompt engineer". The old addresses: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts, …/prompt-templates-and-variables, …/prefill-claudes-response. Live docs, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The navigation already lists Fable 5.2, released today.
- **Bears on:** When someone (or an old Claude note) cites an old XML-tags page or chain-of-thought page, the place to look now is the matching section of Prompting best practices. Older web posts that link to the single-technique pages are out of date (helper's inference).

#### A2. The best-practices page says: read your model's page first, then the general techniques
- **What it says:** The page opens by naming the models it covers, from Fable 5.2 and Mythos 5.2 down to Haiku 4.5. It is in three parts: model-specific guidance first, techniques for all current models second, migration last. Its table gives each model's page and what differs. In its words: "Read the one for your model first, then the techniques that follow." A technique the page ties to one model should be treated as measured on that model and re-checked before using it on another. New since 31 October: Fable 5.2 and Mythos 5.2 are now first in the table. Their row lists differences from earlier models: effort, finishing long tasks, approvals, code ownership, progress updates, subagents, "caution that builds up", instructions written for earlier models, final reports and refusals.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, intro, "Model-specific guidance" and "General principles". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes (updated for Fable 5.2). The earlier finding that this is the main reference is in `Writing instructions for Claude.md`, finding 1.
- **Bears on:** Any project should know which model it runs on, and read that model's page. Advice from one model's page is a hypothesis for another model, not a rule (helper's inference).

#### A3. The full map of model pages, and what each one is about
- **What it says:** From the best-practices table (each row says what differs, usually from that model's predecessor, but the baseline varies: Fable 5.2's row compares with "earlier models", Fable 5's with Opus 4.8, Opus 5's with prior Opus models, and the Opus 4.8 row names no baseline):
  - **Fable 5.2 / Mythos 5.2:** effort, finishing long tasks, approvals, code ownership, progress updates, subagents, caution that builds up, old instructions, final reports, refusals. (See section E.)
  - **Fable 5.1 / Mythos 5.1:** effort levels, finishing long tasks, progress updates, passing thinking blocks back, tool-call batching, search at low effort, formatting, writing density.
  - **Fable 5:** effort, instruction following, progress claims on long runs, memory systems, the `reasoning_extraction` refusal.
  - **Opus 5.5:** effort, prompts written for thinking off, progress updates, refusals, visual inputs.
  - **Opus 5:** response length, progress updates, length of written deliverables, task scope and over-verification, subagents, self-correction.
  - **Sonnet 5.5:** effort, initiative and scope, running without up-front thinking, JSON on reasoning tasks, progress updates, tool use in chat, mid-turn user messages, coding verification, tool calls, visual inputs, refusals.
  - **Sonnet 5:** response length, effort and thinking depth, tool triggering, literal instruction following, design defaults.
  - **Opus 4.8:** the same list as Sonnet 5, plus subagent control.
  - **Haiku 5.5:** effort, search, JSON with your own tools, early stopping in long agent prompts, coding verification, mid-turn user messages, keeping chatbots to their system prompt, refusals.
- **Source:** Prompting best practices, "Model-specific guidance" table. Live doc, read 9 November 2026. I read the Fable 5.2, Fable 5.1 (headings only), Opus 5.5 and Haiku 5.5 pages in full or in part; the rest are described from the table.
- **Kind:** Anthropic docs
- **Current?** Yes. `Current models.md` covers Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1 in depth (31 October).
- **Bears on:** A quick index of where to look when a model behaves oddly in a project.

#### A4. The Overview: have success criteria, a way to test, and a first draft before you tune a prompt
- **What it says:** Before prompt engineering, the Overview expects three things: a clear definition of success for the use case, a way to test against it, and a first-draft prompt. If you have no draft, it points to the Cookbook "metaprompt" notebook. It says not every problem is a prompt problem: latency and cost, for example, can sometimes be improved more easily by picking a different model. For hands-on learning it links two tutorials (a GitHub course and a Google Sheets version) and says the GitHub one was written for Claude 3 models, so where the two differ, follow Prompting best practices.
- **Source:** Prompt engineering overview, "Before prompt engineering", "When to prompt engineer", "Prompt engineering tutorial". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** The page is current; the tutorials and metaprompt it links are Claude 3 era (see `Writing instructions for Claude.md`, finding 24, on the metaprompt).
- **Bears on:** Even for a school project, it helps to write down what a good answer looks like before asking, so there is something to judge the reply against (helper's inference).

#### A5. The Console's prompt tools: the refreshed Workbench has no saved prompts, versions or evals, and the old one was scheduled to be retired on 17 August 2026
- **What it says:** The help article on the Workbench (the Claude Console's playground) describes a refreshed Workbench built on the public Messages API. You type a user message and an optional system prompt, run it, compare models and settings, add tools or structured outputs, see the raw request, and export it as code. Your drafts stay in your browser, not on Anthropic's servers. It says plainly: "Saved prompts, prompt versions, evals, and prompt sharing aren't part of the refreshed Workbench." The legacy Workbench, where you could save prompts and run evals, is not available to accounts that started using Workbench on or after 16 June 2026, and the July 2026 article says it was scheduled to be retired for all users on 17 August 2026. The article does not mention a prompt generator or prompt improver at all; it describes only editing, rerunning and comparing (helper's reading: improving a prompt there is manual).
- **Source:** How do I use the Workbench?, https://support.claude.com/en/articles/8606378-how-do-i-use-the-workbench, refreshed Workbench section, FAQ and "Workbench (legacy)". Updated 16 July 2026, read 9 November 2026.
- **Kind:** Support article
- **Current?** Yes (July 2026). It replaces the 2024 blog posts about the prompt generator, improver and Evaluate tab.
- **Bears on:** This answers an open question in `Writing instructions for Claude.md` (finding 24 and its gaps) and `Testing changes (evals).md` ("The Console evaluation tool and prompt improver docs now redirect"). Unless a newer page says otherwise, the 2024 Console tools are best treated as gone (helper's inference). To get help writing a prompt, the current first-party routes are asking Claude itself (F6) or writing and testing by hand (H3, H4).

#### A6. Where prompting is taught on Claude Academy
- **What it says:** The Academy lessons and tutorials on prompting that I found and read:
  - Claude 101: "Your first conversation with Claude" (a three-part prompt) and "Getting better results" (troubleshooting table, iteration).
  - AI Fluency: Framework and foundations: "A closer look at Description" and "Effective prompting techniques" (six techniques plus asking Claude to improve your prompt), and "The Description-Discernment loop".
  - AI Fluency for builders ("Description & building great things") and AI Fluency for creative work ("Description and Discernment").
  - Building with the Claude API: "Prompt engineering", "Being clear and direct", "Being specific", "Structure with XML tags", "Providing examples" (the same lessons appear in the Bedrock and Google Cloud courses).
  - Introduction to Claude Cowork: "Hand Claude Cowork your first task". Introduction to Claude Tag: "Write a request Claude can work with".
  - AI capabilities and limitations: "Steerability" (why instructions land literally but miss the intent; F12).
  - Tutorials: "Write a prompt your app can ship", "Getting good at Claude: A research-backed curriculum", "Getting started with Claude", "Prompting strategies for financial analysis", "How to select the right effort setting in Claude", and the use case "Explore what Claude can do for you".
- **Source:** Claude Academy search and course pages (https://academy.claude.com/courses/claude-101, https://academy.claude.com/courses/ai-fluency-framework-foundations, https://academy.claude.com/courses/building-with-the-claude-api, and the tutorial list). Read 9 November 2026.
- **Kind:** Academy course lessons and tutorials
- **Current?** Mostly undated. The Claude 101 video is dated December 2025 on its page. The Cowork and Tag lessons and several tutorials are 2026.
- **Bears on:** A reading list. The findings below take the general lessons from each.

### B. The core techniques, and what is new or easy to miss

`Writing instructions for Claude.md` (findings 2 to 9) already covers: be clear and direct and the colleague test; give the reason behind a rule; say what to do, not what not to do; match the prompt's style to the output; examples (3 to 5 in tags); XML tags; one-sentence roles; long material first and the question last. `Writing quality.md` covers formatting and writing style. This section adds only what those files leave out.

#### B1. If you want more than the bare minimum, ask for it, and add modifiers that ask for quality
- **What it says:** Claude does what was asked. If you want more than the task strictly needs, say so rather than hoping it infers it. The page's example: a bare request to create an analytics dashboard versus the same request plus asking for as many relevant features and interactions as possible and going beyond the basics (sample text). The migration section repeats this: describe exactly what you want to see, add modifiers that ask for quality and detail, and ask outright for things like animations or interactive parts.
- **Source:** Prompting best practices, "Be clear and direct" (example: creating an analytics dashboard) and "Migration considerations", items 1 to 3. Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes, all current models. Claude Code's page says the same in other words: Claude tends to build the smallest thing that satisfies the request, and telling it to *be ambitious* still helps (see `Writing instructions for Claude.md`, finding 20).
- **Bears on:** For a project deliverable (a poster, an app screen, a study guide), say how full and polished you want it. A short request gets a short, safe answer (helper's inference).

#### B2. Asking Claude to suggest gets suggestions; telling it to change gets changes
- **What it says:** Current models follow wording closely. If you ask whether Claude can suggest some changes, it will sometimes only suggest them, even when you meant for it to make them. To get action, say it as an instruction (the page's samples: change this function to improve its performance; make these edits). The page gives two optional system-prompt blocks (sample text): one makes Claude act by default and infer the most useful action, the other makes it hold back and only research or recommend until told to act.
- **Source:** Prompting best practices, "Tool usage" (example: explicit instructions, and the two sample blocks). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes.
- **Bears on:** In a folder-based project, asking what Claude would change in an essay and telling it to revise the essay ask for different things. Pick the verb that matches what you want (helper's inference).

#### B3. Long documents: wrap each one in tags with its source, and ask Claude to pull quotes first
- **What it says:** For inputs over about 20,000 tokens, the page's sample puts several documents inside `<documents>`, each in a `<document index="n">` with `<source>` and `<document_content>`, then the request below. A second sample has Claude first copy the relevant quotes into `<quotes>` tags and then work only from them. The page says quoting first helps Claude focus on the relevant parts and ignore the rest.
- **Source:** Prompting best practices, "Long context prompting" (example multidocument structure; example quote extraction). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The placement point (long material first, question last) is already in `Writing instructions for Claude.md`, finding 9, and `Long chats and context.md`, finding 24.
- **Bears on:** Research projects (a history paper with many sources): label each source and ask for the quotes before the analysis, so claims can be traced back (helper's inference).

#### B4. Research tasks: say what a good answer is, ask for cross-checking, and ask for competing hypotheses
- **What it says:** For research, the page gives three steps: define what a successful answer looks like; ask Claude to check information across several sources; and for complex research, use a structured approach. Its sample text asks Claude to develop several competing hypotheses, track its confidence in progress notes, critique its own approach regularly, and keep a hypothesis tree or research-notes file.
- **Source:** Prompting best practices, "Research and information gathering". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes.
- **Bears on:** Any research project with Claude. A notes file that holds hypotheses and confidence makes the work easier to check and to pick up in a later chat (helper's inference).

#### B5. Prompt chaining is now mostly for when you want to see and check the in-between steps
- **What it says:** With adaptive thinking and subagents, Claude handles most multistep reasoning inside one request. Splitting a task into a chain of separate calls is still useful when you want to inspect what comes out in the middle, or force a fixed pipeline. The most common chain is self-correction: draft, then review against criteria, then refine, each as its own call so you can log or branch at any point.
- **Source:** Prompting best practices, "Chain complex prompts". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. This replaces the old stand-alone chaining page (A1). The draft-review-refine loop for writing is in `Writing quality.md`, finding 21.
- **Bears on:** For a long piece, doing the review as its own step (ideally in a fresh chat or by a fresh reader) lets you see and judge the review before any changes are made (helper's inference).

#### B6. Formatting quirks with ready-made fixes: LaTeX, preambles, and document creation
- **What it says:** Current models write maths in LaTeX by default. If you want plain text, the page gives sample text asking for no LaTeX or MathJax and plain symbols (`/`, `*`, `^`). To skip openers like "Here is…", it suggests a direct line in the system prompt asking Claude to respond without preamble (sample text). For slides, animations and visual documents, it says current models usually get it right first time, and its sample asks for thoughtful design, visual hierarchy and animations where they fit.
- **Source:** Prompting best practices, "LaTeX output", "Document creation", and "Migrating away from prefilled responses" (eliminating preambles). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes.
- **Bears on:** Physics and maths projects: decide whether you want LaTeX (good in documents that render it) or plain text (good for pasting into a plain-text field) and say so (helper's inference).

#### B7. Telling Claude which model it is
- **What it says:** If an app needs Claude to name itself or pick a model string, the page gives two sample lines: one saying the assistant is Claude, made by Anthropic, and naming the current model; one telling it which model to default to and the exact model string.
- **Source:** Prompting best practices, "Model self-knowledge". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes (the samples name Opus 5.5).
- **Bears on:** Only matters when building an app or a script that calls Claude, such as a class project that uses the API.

#### B8. When thinking is off, the word *think* is a sensitive word for Opus 4.5
- **What it says:** A note on the page says that with extended thinking off, Opus 4.5 is especially sensitive to the word *think* and its variants, and suggests words like *consider*, *evaluate* or *reason through* instead.
- **Source:** Prompting best practices, note at the end of "Leverage thinking and interleaved thinking capabilities". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Named only for Opus 4.5, an older model. Current Opus and Fable models always think (D1), so it rarely applies now.
- **Bears on:** Little, unless a project uses an older model with thinking off.

### C. Prefill: gone, and what replaced it

#### C1. Prefilling Claude's reply is not supported from the Claude 4.6 models on; each old use has a replacement
- **What it says:** Prefill meant starting Claude's reply for it (for example, with an opening brace for JSON). From the Claude 4.6 models and Claude Mythos Preview on, a prefilled last assistant turn returns a 400 error. Older models still accept it, and assistant messages earlier in a conversation are fine. The page lists each old use and its replacement:
  - **Forcing a format (JSON, YAML, a label):** use structured outputs, or ask the model to match the structure (newer models do this reliably, especially with retries). For classification, use a tool with an enum of allowed labels.
  - **Skipping a preamble:** a direct system-prompt instruction to answer without preamble, or output inside XML tags, structured outputs or a tool call. Strip any leftover preamble in code.
  - **Steering around bad refusals:** clear prompting in the user message is enough now.
  - **Continuing a cut-off reply:** put the last bit of the interrupted text in the user message and ask Claude to continue from there (sample text), or just retry.
  - **Refreshing context in long chats:** put the reminders in the user turn, or supply context through tools or compaction.
- **Source:** Prompting best practices, "Migrating away from prefilled responses" and its five sections; "Migration considerations", item 5. Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The page's list of current models still includes Claude Haiku 4.5, which is older than the 4.6 models, so by the page's own rule (earlier models still support prefill) Haiku 4.5 is the exception. The newer models (the Claude 5 generation, Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.1 and 5.2) all come after Claude 4.6, so prefill should fail on them (helper's inference from the page's rule). The November 2025 Claude blog still lists prefill as a technique (see "Where sources disagree").
- **Bears on:** Chat users can't prefill anyway. For anyone writing code against the API, older tutorials that use prefill need changing.

### D. Thinking and effort, as they bear on prompting

`Current models.md` (section B) covers effort levels, defaults, and how wording nudges thinking. Two points from there matter most for everyday prompting: words like *think hard* or *be thorough* only nudge within the effort level, and prompts that ask Claude to write out its reasoning (for example in `<thinking>` tags) may be refused on Opus 5.5, Fable and Sonnet 5.5. This section adds what is new.

#### D1. On Fable 5.2, prompt lines asking for less thinking don't work; lower the effort instead
- **What it says:** Fable 5.2 and Mythos 5.2 think before almost every reply at `high` effort and above, even a greeting. On Fable 5.1, a line asking it to answer directly without deliberating usually worked. On Fable 5.2, in Anthropic's testing, it did not stop thinking at `medium` or above. The fix is to lower the effort level. The page also says: "Effort barely changes how long the model's replies are." Length and tone are set by the prompt, not by effort. The best-practices page repeats the advice to lower effort rather than prompt for less thinking on Fable 5.2.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Calibrate effort" and "Review instructions written for earlier models" (instructions to think less); Prompting best practices, "Leverage thinking and interleaved thinking capabilities". Live docs, read 9 November 2026. (16 November 2026: that section is now headed "Review prompts and harnesses designed for earlier models".)
- **Kind:** Anthropic docs
- **Current?** New today (Fable 5.2 was released 9 November 2026). `Current models.md`, finding B5, already says think-less wording is unreliable on Sonnet 5.5 and Haiku 5.5. Fable 5.2 now joins them.
- **Bears on:** If replies are slow on simple questions, change the effort setting, not the wording. If replies are too long or too short, change the wording (helper's inference).

#### D2. For Fable 5.2, Anthropic suggests starting at high on the API and mixing levels in one piece of work
- **What it says:** On the API, start at `high` (the default) and test `medium` and `xhigh`. `low` suits quick back-and-forth, well-specified tasks and high-volume work such as fast subagents; `medium` suits chat, interactive coding and everyday knowledge work; `high` suits hard coding, research and long unattended runs; `xhigh` is for the hardest long work where a gain has been measured; `max` is for measuring the model's ceiling or the rare task where time and tokens don't matter, and best suits open-ended problems such as scientific discovery and mathematics. Most of the gain is already there at `high`. You can mix levels: plan and iterate at `medium`, then raise effort for the long, unattended part. Lower effort makes early stopping more likely. In the Claude apps, the launch post says Medium is the default.
- **Source:** Prompting Claude Fable 5.2, "Calibrate effort"; Introducing Claude Fable 5.2 and Claude Mythos 5.2, https://www.anthropic.com/claude-fable-and-mythos-5-2 (9 November 2026), which says Medium is "the default in Claude apps and Claude Code". Read 9 November 2026.
- **Kind:** Anthropic docs; Anthropic news
- **Current?** New today.
- **Bears on:** In a project, it can make sense to talk through a plan at the default effort, then raise effort for the long drafting or research step (helper's inference).

#### D3. Academy: effort is a behavioral signal; lowering it on a strong model often beats switching to a cheaper model
- **What it says:** Raising effort makes Claude think longer, use more tools and check more of its work before answering; lowering it gives a quicker, more direct pass. In the tutorial's words: "You can think of effort as a behavioral signal for Claude." Effort uses your usage limit, so match it to the task. To save usage, try lowering effort on the newer model before switching to a smaller one: a frontier model at medium often beats an older model at max, and cost per finished task matters more than cost per token. Pick a starting level by the task's shape: low for clear, easy-to-check tasks; the default for bounded pattern-finding; higher for open-ended or high-stakes, hard-to-check tasks. Signs of too little effort: missed instructions, long work wrapped up early. Signs of too much: wordier replies with no better quality, scope creeping past the ask, or talking itself out of a correct answer. Just right: done in one or a few turns.
- **Source:** How to select the right effort setting in Claude, https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat, sections 1 to 5. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated; its menu picture shows Low, Medium, High and Max with High as default, which may not match every current model (Fable 5.2's default in the apps is Medium, D2). The page names model families (Opus, Sonnet) but no model version.
- **Bears on:** Effort is part of the prompt in practice: the same words get different work at different effort levels (helper's inference).

### E. The new Fable 5.2 page, and other model-page items not in the earlier files

#### E1. Fable 5.2: when you approve a step, say exactly what you're approving, not just *continue*
- **What it says:** When you tell the model to keep going, say clearly what you want instead of sending a bare *continue*. The page's example is a reply that names the action (yes, run the migration on the staging database) instead of *go* or a thumbs-up. Approval rules in a system prompt should name the exact actions they cover, because the model applies them as written. In one test, a rule that listed sending messages to people outside the conversation as needing approval made the model hold back about half of its routine requests to colleagues.
- **Source:** Prompting Claude Fable 5.2, "Approvals" (under "Finish the whole task"). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New today; written for Fable 5.2.
- **Bears on:** A good everyday habit on any model: when Claude asks whether to go ahead, answer with what you're saying yes to. Rules that say to ask before doing something should name that thing precisely (helper's inference for models other than Fable 5.2).

#### E2. Fable 5.2: cautious rules pile up in notes and memory, and the model follows them closely
- **What it says:** Cautious instructions build up wherever context carries over: memory, notes, instruction files and messages between agents. Fable 5.2 follows them closely, so it may ask for approvals it doesn't need or hold back routine work. Anthropic's fixes, each with a test: remove notes you no longer need (one old "never retry" note among a dozen cut retries from nearly always to about four in ten); name the steps that need no approval (a general "act more freely" line changed nothing, but naming retries raised them from almost none to about half); check what reviewer agents attach; and write the exception into the rule itself rather than in a separate line (that raised taking an approved step from about one in ten to about nine in ten). The page says a few early testers saw this behavior, mostly where several agents work together, and it ends by saying to keep your own confirmation step for risky or irreversible actions.
- **Source:** Prompting Claude Fable 5.2, "Keep caution from piling up". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New today. The page says earlier models follow such instructions too, but in one setup only Fable 5.2 held back.
- **Bears on:** Any long-running project with rule files, memory or notes. Every never-rule should carry its scope and reason, and its exceptions should sit inside the rule. Old cautions whose reason has passed should be retired (helper's inference, extending the page beyond agent harnesses).
- **Re-checked 16 November 2026 (built-in browser page text):** "Keep caution from piling up" no longer gives test figures: the never-retry ("about four in ten"), act-more-freely and exception-in-the-rule ("about one in ten to about nine in ten") numbers above are not on the page. It keeps four steps (remove notes you no longer need; name the steps that need no approval; check your validation steps; be explicit about exceptions, since an instruction with "never" is treated as absolute) and says Anthropic saw the pile-up in early testing, mostly when several agents worked together. The figures above are what the page said on 9 November 2026; for the current page see `Current models.md` H5.

#### E3. Fable 5.2: review instructions written for earlier models, including style rules and the treat-that-answer-as-done lines
- **What it says:** When moving to Fable 5.2, the page lists instructions to reconsider:
  - standing instructions to delegate to subagents;
  - a token budget that the harness writes into the prompt text (on coding tasks at `high` and `xhigh` effort, removing a large one cut cost with equivalent performance; this is about prompt text, not the API's beta task-budgets feature, which the testing didn't cover);
  - code that edits earlier turns;
  - the two treat-that-answer-as-done sentences from the Opus 5.5 page (on Fable 5.2 they cut thinking on follow-ups but made the model far less likely to point out mistakes in earlier answers);
  - lines asking it to think less (D1);
  - style rules: Fable 5.2 follows style rules closely, so a hard limit such as one instruction per sentence in 20 words or fewer can make its prose choppy;
  - cautions that have built up (E2): delete those whose reason no longer holds, and rewrite absolute rules to state their scope and reason. If a system is stuck, consider restarting with trimmed memory and notes, keeping a copy of the originals.
- **Source:** Prompting Claude Fable 5.2, "Review instructions written for earlier models" and "Where to start". Live doc, read 9 November 2026. (16 November 2026: that section is now headed "Review prompts and harnesses designed for earlier models".)
- **Kind:** Anthropic docs
- **Current?** New today.
- **Bears on:** Any project whose rules were written for Opus 5.5 or Fable 5.1 and might now run on Fable 5.2. Hard numeric style rules (sentence-length caps) are a specific risk to writing quality (helper's inference).
- **Re-checked 16 November 2026 (built-in browser page text):** the section is now headed "Review prompts and harnesses designed for earlier models". Its bullet on rules, notes and memories now reads "delete cautions whose reason no longer holds, and rewrite absolute rules with their scope and reason", and says to consider restarting a stuck system with its memory and notes trimmed; it no longer mentions keeping a copy of the originals.

#### E4. Fable 5.2: a ready-made instruction for final reports a low-context reader can follow
- **What it says:** After long work, the person reading Claude's final report usually hasn't seen the tool calls or files behind it. The page's sample system-prompt text (headed *Communicating clearly*) asks Claude to write for an intelligent but low-context reader: self-contained messages, key points in the first few sentences, no undefined references early on, plain words in full sentences, no made-up terms or abbreviations, mostly in the style of ASD-STE100 Simplified Technical English (short sentences, one idea each, active voice, the same word for the same thing), prose where ideas connect and bullets only for separate items. In testing it made reports less dense, and on some tasks shortened sentences.
- **Source:** Prompting Claude Fable 5.2, "Make reports easy to follow". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs (sample prompt text, not the page's own prose)
- **Current?** New today; measured on Fable 5.2.
- **Bears on:** A model instruction for any project where Claude reports back to a tired or busy reader. `Writing quality.md`, finding 6, covers the older form of this advice (write for a reader who saw none of the work).

#### E5. Fable 5.2: saying whose work it is changes how much Claude restructures
- **What it says:** Fable 5.2 responds closely to what the prompt says about who owns the code. When the prompt was silent or said the code was someone else's, it added to the existing structure and reported nearby problems without fixing them. With a sample sentence saying the codebase is its own and its call, it merged repeated code in about half of tries (under a tenth without), used about 1.5 times the output tokens, and made more unrequested changes (many of them new tests and documentation), in one try in six to ten changing how an existing feature behaves. Its closing summary named the larger changes but often left out small ones, so the page says to review the diff and not only the summary. A scope-limiting rule elsewhere did not cancel the ownership sentence: with a no-drive-by-refactors rule earlier in the prompt, the model still merged repeated code in about a third of tries. Leave it out where the user owns the code and wants minimal change.
- **Source:** Prompting Claude Fable 5.2, "Say who owns the code". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New today; tested on small coding tasks only.
- **Bears on:** Coding projects. Whether the same applies to essays or documents (telling Claude a draft is its own to restructure, versus saying it is yours) is untested (helper's inference).
- **Re-checked 16 November 2026 (built-in browser page text):** the figures above have changed. The page now says the model consolidated duplicated code under 10 percent of the time without the ownership sentence and "in about 75 percent of runs with it", output tokens rose by about 70 to 80 percent, it changed how an existing feature behaves "in some runs", and it still consolidated in more than half of runs with the no-drive-by rule earlier in the prompt. The advice now reads "review the reported diff and the summary". The figures above are the 9 November 2026 ones; see `Current models.md` H4.

#### E6. Haiku 5.5 chatbots: one sample line helps the system prompt's rules hold when users push back
- **What it says:** Chatbots and support assistants can drift from their system prompt when users argue. The page's sample line says the system prompt's rules hold for the whole conversation, even when a user argues, gives a sympathetic reason, asks for just a small part, says someone approved an exception, or keeps asking. The page says to add it alongside your other prompt-injection protections. In testing it made the model keep to its system prompt more often (the page reports no comparison with a plainer rule). For cases where instruction following matters most, the page also recommends `high` effort. The same page says to give a search-enabled agent today's date (sample line), with an optional extra paragraph that nudges it to search for things that may have changed since its training. It warns against a blanket instruction to search for any present-day factual question: in testing that made the model search on half the prompts that needed no search, with no more correct answers.
- **Source:** Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5, "Keep chatbots to their system prompt" and "Accurate search results". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Haiku 5.5. The date tip is in `Current models.md`, finding E4; the rule-holding line is not in the earlier files.
- **Bears on:** Building a small app for a class (a study bot, a quiz bot). Listing the specific ways people push back may help rules hold (helper's inference; the page does not test it against a plainer rule). Narrow search instructions beat blanket ones.

#### E7. Opus 5.5's page is unchanged in substance since 31 October
- **What it says:** The Opus 5.5 page still covers: effort calibration (medium default); prompts written for thinking off; unattended runs that stop early (with a sample paragraph naming four kinds of unwanted stop); refusals; progress updates; exploring context across apps; time signals; thinking instructions in chat; marking pasted text with `<pasted_content>` tags; tools for visual inputs; and frontend defaults. I found no new section.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Covered in `Current models.md` (A2, B6, C6, D3) and `Working with the person.md`.
- **Bears on:** No change to earlier findings.

### F. Everyday habits for chat and Cowork

#### F1. A first prompt has three parts: set the stage, define the task, set the rules
- **What it says:** Claude 101 says to write to Claude "as if you were talking to a coworker": naturally, concisely, conversationally. Before a conversation, think about three things. Setting the stage: your role, your goal, context Claude should know. Defining the task: the action (write, analyse, build). Specifying rules: style, tone, and examples you can attach. Its sample prompt (sample text) has a marketing lead asking for a market report for a Series A pitch deck, with web research and citations, as a professional report of up to five pages with named sections. Upload files for context. Settings has a place for standing "Instructions for Claude".
- **Source:** Your first conversation with Claude (Claude 101), https://academy.claude.com/courses/claude-101/your-first-conversation-with-claude, "Writing effective prompts", "Putting it together", "Adding context". Video published December 2025 (per the page); read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** The text is current enough. The video's model advice (Sonnet as recommended default) is older than today's advice to start with Opus 5.5 (see "Where sources disagree").
- **Bears on:** A simple checklist before any first message in a new project chat.

#### F2. Give context the way you'd brief a person: who you are, why you're asking, how you'll use the answer
- **What it says:** The AI Fluency lesson's first technique is to be specific about what you want, why you want it, and (which it calls the most surprising part) who you are. Its worked sample (sample text) turns a vague climate-change question into a request for three impacts on tropical farming with recent examples, from someone with an ecology degree preparing for a job interview at a research lab. Common mistakes it lists: assuming Claude can read your mind, packing several unrelated tasks into one prompt or chat, being vague about what success looks like, and not giving feedback on earlier replies. The use case "Explore what Claude can do for you" adds: share your actual documents, not just your title, and say what takes up your time.
- **Source:** Effective prompting techniques (AI Fluency: Framework and foundations), https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques, first technique and the recap of patterns and mistakes; Explore what Claude can do for you, https://academy.claude.com/use-cases/explore-what-claude-can-do-for-you, "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy use case
- **Current?** Undated. The lesson itself says techniques change as models improve, while the principles stay.
- **Bears on:** For a school project, telling Claude your level, the class, the teacher's requirements and the deadline is the who-you-are-and-why part (helper's inference).

#### F3. Say what done looks like, and state the outcome rather than the steps
- **What it says:** The help article on prompting in Claude Code lists seven habits. The most general ones: say what you want and why and let Claude work out where ("Tell it what you want and why, and let it figure out where"); say what "done" looks like up front (its examples: tests pass, matches the style of the other handlers, no new dependencies), because stated acceptance criteria are more efficient than several rounds of revision; give errors word for word; and keep one task per conversation. The Claude Tag lesson says the same for any delegated job: shift from step-by-step thinking to outcome thinking, state the goal and why, what a good result looks like and where it will go, add only the steps you care about, say what to prioritise, and build in a way to check the work (a rubric, linked sources, or keeping what Claude verified apart from what it inferred).
- **Source:** Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts, part 2 (updated 15 April 2026); Write a request Claude can work with (Introduction to Claude Tag), https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with, steps 1 and 2. Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** The help article is dated April 2026; the Tag lesson is undated, 2026 by content (helper's inference). Claude Code's best-practices page agrees: name the file, the symptom and what fixed looks like (see `Working with the person.md` and `Writing instructions for Claude.md`, finding 20).
- **Bears on:** The single habit that most often saves a round of corrections, in any project: one sentence on what a finished, good result is (helper's inference).

#### F4. Cowork prompts: name the deliverable, the inputs and the nuance only you know
- **What it says:** A good Cowork prompt does three things: names the deliverable (format and length, such as a one-page brief); names the inputs (which folder, channels, dates, apps); and names the specifics or nuance Claude can't see (the lesson's sample: base, best and worst cases that account for three new locations opened last year). The lesson admits this is more up-front work than chatting, but more of the back-and-forth happens before Claude starts. When Claude goes off track mid-task (wrong source, format or tone), interrupt and steer rather than waiting and regenerating. Review the result as you would a draft from someone you trust but don't fully know yet: does it meet the real objective, are the facts right, does anything look made up? If it's mostly right, ask for changes; if it's wrong in a load-bearing way, the prompt was missing a load-bearing piece of context. In its words: "You're delegating the work, not the judgment."
- **Source:** Hand Claude Cowork your first task (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, "Delegate your first task", "Steer mid-task", "Review the finished deliverable". Undated; 2026 by content (helper's inference), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; 2026 by content (helper's inference). The clarifying-questions part of this lesson is in `Working with the person.md`.
- **Bears on:** Folder-based projects: point Claude at the exact files and folders, and give the one or two facts it can't find in them.

#### F5. Ask Claude to ask you questions first, or to interview you when you don't know what you want yet
- **What it says:** The "Getting started with Claude" tutorial says that if anything in your request is unclear, you can ask Claude to ask you questions before it starts, and that "Your first prompt doesn't have to be perfect": if the answer isn't right, say so and Claude adjusts. The use case "Explore what Claude can do for you" has a sample follow-up (sample text) asking Claude to interview you about a problem when you're not sure how to frame it. The same page suggests using Claude as a thinking partner when stuck, for example asking it to help you think a decision through or to say what you are not considering (sample text). For bigger or ambiguous jobs, the Tag lesson suggests asking for an outline of the plan first, or, for exploratory work, saying so and letting Claude propose a few directions before choosing.
- **Source:** Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude, "Your first prompt"; Explore what Claude can do for you, "Follow up prompts" and "Tricks, tips, and troubleshooting"; Write a request Claude can work with, step 2. Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy use case; Academy course lesson
- **Current?** Undated; 2026 by content (helper's inference). The interview-me-until-you-can-write-the-spec pattern, question limits and question order are in `Working with the person.md`.
- **Bears on:** At the start of a new project, letting Claude ask questions first is a cheap way to surface what it doesn't know.

#### F6. Ask Claude to help write the prompt itself
- **What it says:** The AI Fluency lesson calls this its secret weapon: "Perhaps the most powerful technique is asking Claude to help improve your prompt." Describe your goal or situation and ask Claude to write or sharpen the prompt (its sample text asks Claude to help craft an effective prompt for a stated goal). It adds that models vary most on this, so try more than one. "Getting started with Claude" gives a sample that combines this with F5: ask Claude to question you about what you're trying to do, then write you a better prompt. The best-practices page adds that you can ask Claude to check your examples for relevance and variety, or generate more from a starting set.
- **Source:** Effective prompting techniques (AI Fluency), "secret weapon" passage; Getting started with Claude, "Asking Claude about Claude"; Prompting best practices, "Use examples effectively" (tip). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; Anthropic docs
- **Current?** Current. With the Console prompt generator gone (A5), this is the main first-party route to help with a prompt.
- **Bears on:** Writing a prompt for a helper Claude, a recurring task or a class app: have Claude draft it from your goal, then test it (helper's inference).

#### F7. For big or high-stakes tasks, ask for the plan first and go step by step
- **What it says:** The financial-analysis tutorial's general lessons:
  - **State your end goal upfront**, so Claude can suggest an approach.
  - **Ask for a plan before the work** (its sample asks Claude to list the data, calculations and assumptions it will use and then wait for review). Reviewing the plan catches problems before time is spent.
  - **Go step by step with checkpoints:** have Claude show the first results before the next step, so errors are caught early rather than buried in a black-box answer.
  - **Build up in stages:** first get the data and see what's available, then calculate, then compare.
  - **Ask what Claude can access** before relying on a source.
  - **Request only what you need:** a narrow request gives a cleaner result than asking for everything.
  - **Replace vague words with criteria:** words like good or strong mean different things to different people, so give thresholds.
  - **Keep big jobs in small batches**, use the same terms throughout, save prompts that worked as templates, and ask for sources when accuracy matters.
- **Source:** Prompting strategies for financial analysis, https://academy.claude.com/tutorials/prompting-strategies-for-financial-analysis, "Core Prompting Principles", "Structuring Complex Analyses", "Common Issues and Solutions", "Tips for Efficient Prompting". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated, no model named. The examples are financial; only the general lessons are taken here.
- **Bears on:** Research or data projects (a physics lab analysis, a history source review): plan first, check the first step, then continue (helper's inference). Claude Code's equivalent is Plan Mode (help article in F3, tip 3).

#### F8. Iterate: treat the first reply as a draft, give specific feedback, and correct only what is wrong
- **What it says:** Claude 101's section on the iteration mindset: your first prompt rarely gives a perfect result, so treat it as the start of a conversation. "Treat first drafts as starting points." Give specific feedback (its contrast: asking to make it shorter is fine, but asking to cut the first two paragraphs and make the conclusion more action-oriented is better). The first-conversation lesson lists ways to follow up: ask for more detail or another angle, say what you liked and didn't, or redirect it by saying you were asking about something else. You can also edit and resend your own message with the pencil icon instead of adding a new one. The Claude Code help article adds: you don't need to rephrase the whole request; say what is wrong and Claude keeps everything else and adjusts only that point (that this carries over to chat is the helper's inference). The AI Fluency lesson adds asking for variations (three versions), a different format, or how confident Claude is.
- **Source:** Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results, "Common challenges" table and "The iteration mindset"; Your first conversation with Claude, "Iterating on Claude's responses"; Give Claude context (support), "Correct it like a colleague"; Effective prompting techniques (AI Fluency), troubleshooting passage. Read 9 November 2026.
- **Kind:** Academy course lessons; support article
- **Current?** Current. `Working with the person.md` already covers the Claude 101 iteration points briefly; the pencil-edit tip, the correct-only-what-is-wrong wording and the variations/confidence tips are new here.
- **Bears on:** Feedback on drafts in any project: point to the exact part and say what to change, rather than asking to make it better.

#### F9. When to start over in a new chat
- **What it says:** Claude 101: if a conversation has gone off track, sometimes it's faster to open a new chat with a clearer prompt than to redirect. The AI Fluency lesson agrees: a fresh conversation sometimes beats correcting one that has gone astray. Claude Code's best practices give a rule of thumb: after two failed corrections, clear the session and write one better prompt that folds in what you learned, because a third correction mostly adds to a conversation already holding two failed attempts.
- **Source:** Getting better results (Claude 101), "The iteration mindset"; Effective prompting techniques (AI Fluency); Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Steer the session". Read 9 November 2026.
- **Kind:** Academy course lessons; Anthropic docs
- **Current?** Current. Already in `Long chats and context.md`, findings 13 and 19; listed here so the prompting map is complete.
- **Bears on:** No change to earlier findings.

#### F10. Set the terms of the collaboration, not just the task
- **What it says:** Only about 30% of conversations in Anthropic's AI Fluency Index say how Claude should interact. The report suggests adding lines such as asking Claude to push back on wrong assumptions, to walk through its reasoning before the answer, or to say what it's uncertain about (sample text). The AI Fluency "Description" lesson calls this "performance description": decide what kind of thinking partner you need (narrowing to an answer or exploring options; challenging you or following your lead; detailed or concise; explaining or just answering).
- **Source:** Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index, "Developing your own AI fluency" (published 23 February 2026); A closer look at Description (AI Fluency), https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Read 9 November 2026.
- **Kind:** Research (Academy tutorial); Academy course lesson
- **Current?** 2026 report, one week of January 2026 data, correlational. `Working with the person.md` already reports the 30% figure.
- **Bears on:** A one-line note on how to work with you at the top of a project's instructions (helper's inference). Note one tension: asking Claude to write out its reasoning may be refused on some current models (`Current models.md`, B7); asking it to explain its answer briefly is fine.

#### F11. What getting good at Claude looks like: iterate in chat, state the goal clearly in Cowork and Claude Code
- **What it says:** Anthropic extended its AI Fluency Index to Claude Code and Cowork (over 50,000 conversations, 11 behaviors). Each product has a signature move, the habit that most lifts the others. "In Chat, the signature move is iterating." In Claude Code and Cowork, it is clarifying the goal before Claude starts. People who state the goal clearly also specify format more often and break tasks down better. "Description" skills (examples, tone, interaction style) grow with practice on their own. Checking Claude's work ("Discernment") does not grow with experience and has to be taught. The tutorial's suggested routine: learn the signature move, then move along the "Description spectrum" from shaping one reply (iterate, add context, upload a file) to shaping every reply (a Project, a CLAUDE.md, a scheduled workflow), with a check that questions the output at every step. Sample checks: is the response actually usable; read the thinking; ask Claude what it assumed; ask what would make the output wrong.
- **Source:** Getting good at Claude: A research-backed curriculum, https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum, all sections. Undated (after February 2026, since it extends the Index), read 9 November 2026.
- **Kind:** Academy tutorial (research summary)
- **Current?** Undated; 2026 by content, since it extends the February 2026 Index (helper's inference). Not in the earlier files.
- **Bears on:** For agentic work in a folder, the first message (the goal) matters most. For chat, the follow-ups matter most. In both, build in a habit of questioning the output (helper's inference).

#### F12. When an instruction is followed to the letter but misses the point, restate the goal, not the instruction
- **What it says:** Claude follows instructions by continuing a pattern, so there is always a gap between the words typed and the intent behind them. The lesson's example: asked for a punchy summary under 100 words, Claude met both limits but cut the one qualified finding the person needed. Control is tightest for short, concrete, checkable instructions (a table, a word limit, a schema) and loosest for long chains of reasoning and abstract asks (be insightful). Its advice: state the goal alongside the steps or format; break long chains with checkpoints that show an intermediate result before Claude goes on; when an instruction lands literally but uselessly, restate the goal rather than repeating the instruction louder; and keep concrete, checkable instructions near the task. In its words: "Short and checkable beats long and ambiguous."
- **Source:** Steerability (AI capabilities and limitations), https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability, video transcript, key takeaways and "The Goal Rewrite" exercise. Undated, read 9 November 2026 (re-opened after the checker pointed to it).
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level, no model named.
- **Bears on:** Feedback loops in any project: if Claude obeyed a request (shorter, more formal) but the result is worse, the request probably named a format when the real problem was the goal. Saying the goal fixes it more often than a stronger version of the same instruction (helper's inference).

### G. "Description" in Anthropic's AI Fluency courses: how to describe a task

Another research file covers the whole AI Fluency framework. This section covers only how it says to describe tasks.

#### G1. Describe three things: the product, the process and the performance
- **What it says:** Description is more than writing clever prompts. It covers explaining tasks, asking questions, giving context, and steering a conversation that's going wrong. It has three parts:
  - **Product description:** what you want made: context, the exact output, format, audience and style. Don't make Claude guess what you are thinking.
  - **Process description:** how Claude should go about it: which data to draw on, which issues in what order, a method or workflow. You can give general guidance (like a manual), steps (like a cookbook), or a demonstration (examples). The lesson says how the work is done can matter as much as the end goal.
  - **Performance description:** how Claude should behave while you work together (F10).
  The lesson's main point: "AI tools are not databases or vending machines." It suggests an exercise: ask Claude for badly written prompts to fix, then swap roles and watch what Claude adds.
- **Source:** A closer look at Description (AI Fluency: Framework and foundations), https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description, video transcript, key takeaways, "Bad Prompt Makeover" exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level, not tied to a model.
- **Bears on:** A three-question check before a big request: what do I want, how should it be done, and how should Claude work with me?

#### G2. The six foundational techniques, and when to use steps or examples
- **What it says:** The AI Fluency prompting lesson's six techniques: give context; show examples; specify constraints (format, length, language); break complex tasks into steps; ask Claude to think first; and define Claude's role, style or tone. It adds nuance to each. Try without examples first, and add them when a style is easier to show than explain; examples should cover the full range of cases. Steps matter less for simple tasks and for reasoning models, and more when there are many ways to do the task well or when it needs your expert knowledge. Asking the AI to think first is for assistants that don't already do so (it notes modern reasoning models think before acting by default); if you want thinking to improve the answer, it has to come before the answer, not after. Roles can be general ("an experienced science teacher speaking to a bright 10-year-old", sample text) or a named figure.
- **Source:** Effective prompting techniques (AI Fluency), video transcript and key takeaways. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. Some details are older than current docs: on current models thinking is built in and controlled by effort (D1, D3), and think-carefully lines in chat may be unnecessary on Opus 5.5 (`Current models.md`, B6). See "Where sources disagree".
- **Bears on:** The when-to-use-steps rule matches the degrees-of-freedom idea in `Writing instructions for Claude.md`, finding 17.

#### G3. Builders: most failures start before the prompt, in the chain from need to instruction
- **What it says:** The builders' course maps a Description Chain: what a real user says, then a measurable product requirement, then a technical spec, then the AI instruction (specific, with constraints, edge cases and a test to pass). The lesson's line: "AI cannot hear what the user did not say." When something works but the product doesn't, it's a Description failure, usually upstream of the prompt. Trace it back: wrong understanding of the user, a badly scoped requirement, a lossy spec, or a poor prompt. Tests are the most precise description, because they either pass or fail. Exercise advice: every adjective should be a decision you can defend (if you write fast, say how fast).
- **Source:** Description & building great things (AI Fluency for builders), https://academy.claude.com/courses/ai-fluency-for-builders/description-building-great-things, transcript, key takeaways, exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level.
- **Bears on:** Coding and app projects. When the output misses, check whether the request itself said the right thing before rewording it (helper's inference).

#### G4. Creative work: put your standards into words, or good-enough output wins by default
- **What it says:** The creative-work course says "AI cannot serve a practice you have not described", and you can't judge output against standards you haven't made explicit. Describe what you make (specifics, not the category), what makes it yours, and what qualities your best work has. Its examples of specific qualities include an essay that earns its ending. Then turn those descriptions into standards a peer could apply, and test them on one of your older pieces to see if they can tell adequate from excellent.
- **Source:** Description and Discernment (AI Fluency for creative work), https://academy.claude.com/courses/ai-fluency-for-creative-work/description-and-discernment, transcript and exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level.
- **Bears on:** Writing projects of any kind: a short list of specific qualities the piece should have gives both Claude and you something concrete to aim at and judge against (helper's inference).

### H. Prompts that an app sends: testing and fixing them

#### H1. A prompt your app can ship answers a new colleague's questions about context, format and constraints
- **What it says:** When an app sends Claude's reply straight to a user, nobody checks it first. The tutorial's example is a dentist's reminder text. A one-line prompt produced Markdown that shows up as raw asterisks on a phone, advice that should come from the dentist, a private treatment name on a locked screen, and blanks like [phone number] that nobody fills in. Each fault traces to something the prompt left out. The fix: picture a colleague who has never seen the app ("If they'd be confused, Claude will be too"), list what they'd ask, and answer each question in one of three parts: context (what the reply is for, where it goes, who reads it), output format (length, Markdown or not), and constraints (what to stick to or leave out). State context as facts, write format and constraints as instructions, and give the reason for any instruction whose purpose Claude couldn't guess. Before rewording a prompt, give Claude the facts it's missing.
- **Source:** Write a prompt your app can ship, https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship, all sections. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated; no model named; the replies shown are said to be real recordings.
- **Bears on:** Any prompt that runs without a person reading the reply first: a class app, a script, or a helper prompt whose output goes straight into a file (helper's inference).

#### H2. Test a prompt with several inputs and read the raw output
- **What it says:** The same tutorial's routine for fixing a prompt: answer the colleague's questions; send the new prompt with several inputs from your app; read each reply as raw text so you see every character the app would send; look for the faults you set out to fix; if one remains, find the question the prompt still leaves open. It warns that a prompt that works for one input can fail for another, and that reading a few replies can't tell you how well it works across all inputs: for that you need an eval with a number to decide from.
- **Source:** Write a prompt your app can ship, "Where to go next" and the explorer description. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated.
- **Bears on:** Testing any reusable prompt on more than one case before trusting it. `Testing changes (evals).md` covers evals in depth.

#### H3. The API course: the first line matters most; use instructions, not questions; lead with an action verb
- **What it says:** The "Being clear and direct" lesson says the first line of a prompt is the most important part. Be clear (simple language, say exactly what you want, lead with the task) and direct: "Use instructions, not questions", and start with an action verb such as Write, Create or Generate. Its example rewrites a rambling question about geothermal energy into a request to identify three countries with generation stats (sample text). In its meal-plan example, rewriting only the opening line raised the eval score from 2.32 to 3.92 out of 10.
- **Source:** Being clear and direct (Building with the Claude API), https://academy.claude.com/courses/building-with-the-claude-api/being-clear-and-direct. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; the scores come from the course's own example eval, not a general study.
- **Bears on:** Opening a prompt with the task itself rather than background chatter (helper's inference).

#### H4. The API course: always give output guidelines; add process steps for complex problems; explain why an example is good
- **What it says:**
  - **Being specific:** two kinds of guidance. Output guidelines (length, structure, elements to include, tone) belong in almost every prompt. Process steps (brainstorm options, pick one, outline, and so on) help with troubleshooting, decisions and critical thinking, where you want several angles considered. In the meal-plan example, adding six output guidelines raised the score from 3.92 to 7.86.
  - **XML tags:** use your own descriptive names (`<sales_records>` beats `<data>`), most useful with lots of data or mixed content.
  - **Examples:** use them for edge cases (the lesson's case is sarcasm), complex formats and tone. Take the highest-scoring outputs from your evals as examples, and "Explain why your example outputs are considered ideal."
  - **The process:** set a goal, write a simple first prompt, evaluate, apply one technique, re-evaluate, and change one thing at a time. A low first score (2.3 out of 10 in the example) is normal.
- **Source:** Being specific, https://academy.claude.com/courses/building-with-the-claude-api/being-specific; Structure with XML tags, …/structure-with-xml-tags; Providing examples, …/providing-examples; Prompt engineering, …/prompt-engineering (all in Building with the Claude API). Undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Undated. On current models with built-in thinking, the docs prefer general guidance over hand-written steps for reasoning (`Writing instructions for Claude.md`, finding 17); see "Where sources disagree".
- **Bears on:** A clear habit for any reusable prompt: list the qualities of a good output, and when you include an example, add one line on why it is good (helper's inference).

#### H5. The basic ideas match the general docs and help-center advice
- **What it says:** The help center's short article on unhelpful answers gives four tips: keep the request simple and clear ("Claude works best when you give it clear and specific instructions"), give as much context as possible as if to someone with no background, break complex requests into steps, and give feedback or ask for a rewrite.
- **Source:** My prompt isn't giving me a helpful answer, https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer. Updated 16 March 2026, read 9 November 2026.
- **Kind:** Support article
- **Current?** 2026.
- **Bears on:** Confirms the core advice is the same across docs, Academy and help center: clear task, full context, smaller steps when needed, feedback.

## Changes since the 31 October research

- **New model: Claude Fable 5.2 and Mythos 5.2 (released 9 November 2026).** They have a new prompting page (section E, D1, D2) and now top the best-practices table. The launch post says Fable 5.2 is a step above Opus 5.5 on almost all the capabilities Anthropic evaluated, but for most coding and knowledge tasks still recommends starting with Opus 5.5, which it calls its strongest daily driver; it says Fable and Mythos are best for the most ambitious, open-ended technical work. The Models overview describes Fable 5.2 as for demanding reasoning and long-horizon agentic work, or for when evals on Opus 5.5 at higher effort still fall short. No page I read calls Fable 5.2 the most capable model. The launch post uses "most capable" only for Mythos 5.2, for cybersecurity engineering, so I could not confirm the brief's note.
- **Fable 5.2 changes some Fable 5.1 and Opus 5.5 advice:**
  - A line asking it to answer directly without deliberating no longer reduces thinking at medium and above (D1).
  - The Opus 5.5 treat-that-answer-as-done lines make Fable 5.2 far less likely to flag its own earlier mistakes (E3).
  - Hard style rules can make its prose choppy (E3).
  - Effort default in the Claude apps and Claude Code is Medium (D2). For Fable 5.1, `Current models.md` B3 reported Medium in Cowork and claude.ai and High in Claude Code.
- **Console prompt tools:** the open question in `Writing instructions for Claude.md` (finding 24) and `Testing changes (evals).md` is answered. The legacy Workbench, with saved prompts and evals, was scheduled to be retired for all users on 17 August 2026 (per a July 2026 article). The refreshed Workbench has no saved prompts, versions or evals, and no prompt generator or improver is described (A5).
- **More old technique pages now redirect:** prompt chaining, templates and variables, and prefill (A1), not just the generator and Console tools pages noted on 31 October.
- **Not in earlier files (may not be new on the pages):** Haiku 5.5's "Keep chatbots to their system prompt" line (E6); the Academy "Getting good at Claude" curriculum (F11); the app-prompt tutorial (H1, H2); the API course's prompt lessons (H3, H4).
- **Unchanged:** the Opus 5.5 prompting page (E7); the general principles on the best-practices page (same wording as quoted on 31 October for clarity, context, examples, XML, roles and long context).

## Where sources disagree

- **Prefill.** The docs say prefill returns an error from the Claude 4.6 models on and list replacements (C1). The claude.com blog "Best practices for prompt engineering for 2026" (dated 10 November 2025) still teaches prefilling as a technique, and the current Overview page still links to that post for general prompting craft. The docs are newer and match current models.
- **Breaking tasks into steps.** The AI Fluency lesson (G2) and the API course (H4) recommend process steps for complex problems. The best-practices page says a general instruction to think thoroughly often beats a hand-written step plan, because Claude's reasoning often goes beyond what a person would write (`Writing instructions for Claude.md`, finding 17). They can be read together: the AI Fluency lesson itself says steps matter less with reasoning models and more when the task needs your own expertise or a specific method. I found no page that measures this on Fable 5.2 or Opus 5.5 (helper's inference from the pages read).
- **Asking Claude to think first.** The AI Fluency lesson gives a sample line asking Claude to think carefully before answering (G2), though it limits this itself: reasoning models already think before acting by default, and the line is for assistants that don't. The Opus 5.5 page suggests removing such lines in chat, since effort controls thinking (`Current models.md`, B6). On Fable 5.2 thinking happens at high effort regardless (D1). Prompts that ask Claude to write its reasoning in the reply may be refused on several current models.
- **Roles and personas.** The AI Fluency lesson encourages roles and even named personas (G2). The docs say a one-sentence role helps. The November 2025 blog says heavy-handed role prompting is often unnecessary (already in `Writing instructions for Claude.md`, "Where sources disagree").
- **How many examples.** Docs: 3 to 5. Blog: start with one. AI Fluency: try with none first. API course: one-shot or multi-shot depending on edge cases. (The docs-versus-blog split is already in `Writing instructions for Claude.md`.)
- **Which model to start with.** The Claude 101 video (December 2025) calls Sonnet the recommended default for everyday use. The current Models overview and the Fable 5.2 launch post say to start with Opus 5.5. The newer pages win on currency.
- **Fable 5.2 versus Opus 5.5.** The launch post calls Fable 5.2 a step above Opus 5.5 on almost everything measured, and on one coding benchmark reports Fable 5.2 matching Opus 5.5's best score for about half (at High effort) or under a tenth (at Low effort) of the cost per task. Yet it recommends starting most coding and knowledge tasks with Opus 5.5, and keeping Fable and Mythos for the most ambitious, open-ended technical work. The Models overview adds: use Fable 5.2 when evals on Opus 5.5 at higher effort still fall short. The pages give no reason for the Opus-first advice; it is not a cost argument, since the launch post's figures favor Fable 5.2 per task on that benchmark.
- **Default effort shown in the Academy effort tutorial** (High) versus the Fable 5.2 launch post (Medium in Claude apps). The tutorial names model families but no model version, and is undated.

## What first-party sources don't cover

- **Prompting advice written for school or academic projects** (a history paper, a lab report, studying for a class). The Academy has AI Fluency courses for students and educators, but the prompting detail I found is generic or business-focused. Searches tried (Academy): "prompting", "Description product process performance students prompt", "give Claude feedback on a draft, revise, specific feedback, start a new conversation".
- **Measured effects of everyday chat habits.** The only numbers are correlations from the AI Fluency Index and the API course's own example evals. Nothing measures, for example, how much saying what done looks like improves chat results. Searches: Academy "prompting"; web "claude.com prompting tips how to write better prompts Claude" (extended); "claude.com blog 2026 prompting Claude tips" (extended).
- **A current, first-party prompt generator or improver.** The 2024 Console tools are no longer described (A5). The only first-party route found is asking Claude to write or improve the prompt (F6) and the Claude 3-era metaprompt notebook. Searches: "Claude Console prompt improver generate prompt Workbench" (standard).
- **How to give feedback on long drafts specifically** (beyond being specific and correcting only what is wrong). Nothing found on, say, giving feedback in batches versus one point at a time.
- **Whether Fable 5.2's prompting findings hold in the Claude apps** (chat, Cowork) rather than the API and agent harnesses where they were tested. The page is written for API builders.
- **A Fable 5.2 consumer system prompt.** The System prompts index lists a Fable 5.2 entry; I did not read it (system prompts are covered in `Writing instructions for Claude.md`).
- **Dates for most Academy lessons and tutorials.** Most pages show no date.

## Sources

- Prompt engineering overview, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview. Live doc, undated, read 9 November 2026.
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (and its `.md` version). Live doc, undated (lists Fable 5.2), read 9 November 2026.
- Old technique page addresses, read 9 November 2026: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables (both served Prompting best practices); https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prefill-claudes-response (served the Overview); https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-tools (served Prompting best practices).
- Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (and `.md`). Live doc, read 9 November 2026.
- What's new in Claude Fable 5.2, https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2. Live doc, read 9 November 2026.
- Introducing Claude Fable 5.2 and Claude Mythos 5.2, https://www.anthropic.com/claude-fable-and-mythos-5-2. 9 November 2026, read 9 November 2026.
- Models overview, https://platform.claude.com/docs/en/about-claude/models/overview. Live doc, read 9 November 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (headings and the Fable 5.2 mention only). Live doc, read 9 November 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (and `.md`). Live doc, read 9 November 2026.
- Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5. Live doc, read 9 November 2026.
- System prompts index, https://platform.claude.com/docs/en/release-notes/system-prompts (list of models only). Live doc, read 9 November 2026.
- Define success criteria and build evaluations (served at https://platform.claude.com/docs/en/test-and-evaluate/eval-tool). Live doc, read 9 November 2026.
- How do I use the Workbench?, https://support.claude.com/en/articles/8606378-how-do-i-use-the-workbench. Updated 16 July 2026, read 9 November 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts. Updated 15 April 2026, read 9 November 2026.
- My prompt isn't giving me a helpful answer, https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer. Updated 16 March 2026, read 9 November 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 9 November 2026.
- Best practices for prompt engineering for 2026, https://claude.com/blog/best-practices-for-prompt-engineering. 10 November 2025, read 9 November 2026.
- Your first conversation with Claude (Claude 101), https://academy.claude.com/courses/claude-101/your-first-conversation-with-claude. Video December 2025, read 9 November 2026.
- Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated, read 9 November 2026.
- Claude 101 course page, https://academy.claude.com/courses/claude-101. Read 9 November 2026.
- AI Fluency: Framework and foundations, course page, https://academy.claude.com/courses/ai-fluency-framework-foundations. Read 9 November 2026.
- A closer look at Description, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Undated, read 9 November 2026.
- Effective prompting techniques, https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques. Undated, read 9 November 2026.
- The Description-Discernment loop, https://academy.claude.com/courses/ai-fluency-framework-foundations/the-description-discernment-loop. Undated, read 9 November 2026 (used for background; its steps repeat G1).
- Description & building great things (AI Fluency for builders), https://academy.claude.com/courses/ai-fluency-for-builders/description-building-great-things. Undated, read 9 November 2026.
- Description and Discernment (AI Fluency for creative work), https://academy.claude.com/courses/ai-fluency-for-creative-work/description-and-discernment. Undated, read 9 November 2026.
- Building with the Claude API, course page, https://academy.claude.com/courses/building-with-the-claude-api, and lessons: Prompt engineering (…/prompt-engineering), Being clear and direct (…/being-clear-and-direct), Being specific (…/being-specific), Structure with XML tags (…/structure-with-xml-tags), Providing examples (…/providing-examples). Undated, read 9 November 2026.
- Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Write a request Claude can work with (Introduction to Claude Tag), https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Write a prompt your app can ship, https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship. Undated, read 9 November 2026.
- Getting good at Claude: A research-backed curriculum, https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Prompting strategies for financial analysis, https://academy.claude.com/tutorials/prompting-strategies-for-financial-analysis. Undated, read 9 November 2026.
- How to select the right effort setting in Claude, https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat. Undated, read 9 November 2026.
- Explore what Claude can do for you (use case), https://academy.claude.com/use-cases/explore-what-claude-can-do-for-you. Undated, read 9 November 2026.
- Steerability (AI capabilities and limitations), https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability. Undated, read 9 November 2026.
- Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index. Published 23 February 2026, read 9 November 2026.
- The 4 Ds of AI Fluency — Behavioral Indicators, https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators. Undated, read 9 November 2026 (an interactive catalog; its page text had no detail to cite).
