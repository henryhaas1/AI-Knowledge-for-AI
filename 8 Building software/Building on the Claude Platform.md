# Building on the Claude Platform (API)

A guided map of platform.claude.com for someone building their own app or tool with Claude: how to start, how to pick a model, what each building block (Messages API, tools, caching, batches, files, citations, context management, MCP, the Agent SDK, Managed Agents) is for, and how to test, guard, and pay for what you ship. It gives the main advice and pitfalls for each area, not API reference detail. It matters for any project where Claude runs inside something you build (a study app, a class web tool, a data-analysis script, a personal agent), because the platform's choices (which model, how much to build, what to cache, how to test) decide whether the thing works, how much it costs, and whether it keeps working when models change. It is research, not rules.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Notes on reading this file:
- Claude Fable 5.2 launched on 9 November 2026, the day this was researched. Several pages changed that day; anything about Fable 5.2 is first-day material.
- Most platform.claude.com pages are undated "live docs". Their code examples use `claude-opus-5-5`, which places them in the current generation.
- Thinking, effort, model-specific prompting, the memory tool, Managed Agents memory and evals are already covered in `Current models.md`, `Testing changes (evals).md` and `Files, memory and organization.md` (B4, B5). This file points to them instead of repeating them. Agent design (subagents, orchestration patterns) is another helper's topic.
- Academy items marked "lesson" were read in full through the Academy tool. Docs pages were read through a summarizing fetch unless the note says the raw text was read; exact quotes were re-checked word for word.

## Contents

- A. The map: what the platform is, and how much to build
- B. Choosing a model, pricing, and moving between models
- C. The Messages API itself
- D. Tools (your own, Anthropic's, and MCP)
- E. Context, caching, batches, files and citations
- F. The Agent SDK and Managed Agents (overview)
- G. Evaluate, guard and ship
- H. Courses, cookbook and release notes
- Added after the first check: A6, A7 (in A); C7 to C11 (in C); D13 to D15 (in D); F3 to F5 (in F); G10 to G12 (in G)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. The map: what the platform is, and how much to build

#### A1. There are four ways to run Claude in your own software, and they differ in who runs the agent loop
- **What it says:** The platform docs name two ways to build: the Messages API (direct prompting, for custom agent loops and fine control) and Claude Managed Agents (a pre-built agent harness that Anthropic hosts, for long-running and asynchronous work). The Agent SDK page adds two more and gives the clearest comparison. The Client SDK calls the API directly and you write the tool loop yourself (or let the SDK's tool runner, in beta, do it). The Agent SDK is a Python or TypeScript library that runs Claude Code's own agent loop, built-in tools, permissions, sessions and hooks inside a process you operate. The Claude Code CLI is for interactive work in a terminal. Managed Agents runs the loop for you in an Anthropic cloud sandbox or your own self-hosted sandbox.
- **Source:** Intro to Claude, https://platform.claude.com/docs/en/intro (raw text read); Agent SDK overview, https://code.claude.com/docs/en/agent-sdk/overview, "Compare the Agent SDK to other Claude tools" (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (the intro labels all four current models, including Fable 5.2, "New").
- **Bears on:** The first decision in any build. A one-off script or small app uses the Messages API; something that should act like Claude Code inside your program uses the Agent SDK; something that runs for hours on its own, on a schedule, uses Managed Agents (helper's inference from the table).

#### A2. The recommended path for a new developer is five steps, and step two is about keeping the API key safe
- **What it says:** Make a first API call with an SDK; secure your credentials (set an expiry on the key, keep it out of source control, client-side code and prompts, and check whether Workload Identity Federation can replace a static key); learn the Messages API (multi-turn, system prompts, stop reasons); choose a model; then browse the features overview. The Console has a browser playground, and the Claude Cookbook has notebooks.
- **Source:** Intro to Claude, "Recommended path for new developers" (the Console and Cookbook sentence is from its "Develop with Claude" section). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** A student project that puts an API key in a web page's JavaScript would break the second step: the key must stay on a server (helper's inference).

#### A3. Decide how much to build before building: one request, then a workflow, then an agent, moving up only when a test says so
- **What it says:** A single request (one call, one answer, possibly carrying looked-up help articles and a few good examples) is usually enough. Move to a workflow (your code runs fixed steps, for example "classify the ticket, then answer with the prompt for that kind") when you can write the steps down in advance and a single request keeps trading one fix for another. Move to an agent (Claude picks each next step and tool) only when the steps can't be listed ahead of time. Before choosing an agent, answer three questions: is the better result worth more cost and waiting, does Claude do this kind of task well, and can a wrong step be caught and undone? If any answer is no, stay simpler. Write down what a good result looks like first, and test the simplest option against it. The page's rule: move up "only when a test shows the simpler one falls short". The older "Workflows vs agents" lesson says the same: workflows are more accurate, easier to test and more predictable; agents complete tasks less reliably; "always focus on implementing workflows where possible".
- **Source:** One request, a workflow, or an agent, https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent (undated tutorial); Workflows vs agents, https://academy.claude.com/courses/building-with-the-claude-api/workflows-vs-agents (lesson, undated). Read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** The tutorial is new-style and model-neutral. The lesson is older but agrees.
- **Bears on:** Any app idea. Most school or personal tools should start as one well-built request plus an eval, not an agent (helper's inference).

#### A4. A prompt your app sends straight to users needs three parts: context, output format and constraints
- **What it says:** When an app sends Claude's reply to a user unchecked, the prompt must say where the reply goes and who reads it (context, stated as facts), what it looks like (format, for example no Markdown in a text message), and what it must leave out (constraints, with the reason where Claude couldn't guess it). The worked example: a one-line "write a reminder" prompt produced Markdown symbols in a text message, tips about the visit that should come from the dentist, a private treatment name on a lock screen, and unfilled blanks such as [phone number]. The test: picture a colleague who has never seen the app and answer every question they would ask. Read replies as raw text, with several inputs, because a prompt that works for one input can fail for another. "What you get back depends mostly on what you put in."
- **Source:** Write a prompt your app can ship, https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship (undated tutorial). Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Model-neutral; current style.
- **Bears on:** Any app that shows Claude's output without a human check. Give missing facts before rewording; check the raw output.

#### A5. The features overview is the platform's map, and the Models API tells your code what each model supports
- **What it says:** The features overview groups everything into platform features (tools, caching, batches, files, citations, effort, fast mode, structured outputs, thinking, task budgets, session budgets (a hard dollar limit on one session) and more), Messages API features (bash, code execution, context editing, memory tool, streaming, message threads, on-demand compaction, strict tool use, text editor) and Managed Agents features (agent configurations, cloud sandboxes, dreams, memory stores, multiagent orchestration, outcomes, permission policies, scheduled deployments, vaults, webhooks). The Models API returns each model's `max_input_tokens`, `max_tokens` and a `capabilities` object (for example whether thinking can be turned off, and whether web search and code execution are accepted), plus a `line` field (such as `opus`). The docs say to read `line` rather than guess it from the model ID.
- **Source:** Features overview, https://platform.claude.com/docs/en/build-with-claude/overview (raw text read); Models overview, https://platform.claude.com/docs/en/models/overview, "Using the Models API" (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The `line`, `disabled`, `server_tools` and `between_tools` fields were added 1 to 15 October 2026 (release notes).
- **Bears on:** Code that should keep working when models change can ask the Models API instead of hard-coding what each model can do (helper's inference).

#### A6. The use-case guides offer five worked builds, and the overview frames the build choice by how much you hand to Anthropic (added after first check)
- **What it says:** Guides: ticket routing, a customer support agent, content moderation, legal summarization, and a commerce agent built from an open-source blueprint that runs on the Messages API, the Agent SDK and Managed Agents. The overview contrasts three build paths by how much is offloaded: the Messages API (you run the agent loop and the tools), the Agent SDK (the loop and tools run in a process you operate), and Managed Agents (Anthropic hosts the loop, tools and runtime). The overview itself names no models; the individual guides' structure wasn't checked.
- **Source:** Use case guides overview, https://platform.claude.com/docs/en/about-claude/use-case-guides/overview (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Undated. The commerce guide probably relates to the September 2026 commerce-agent article on claude.com/resources (helper's inference; not re-opened).
- **Bears on:** A docs-side version of the A1 comparison. The individual guides are worked examples to copy the shape of, for a similar app (helper's inference).

#### A7. The glossary is short and partly behind the current docs (added after first check)
- **What it says:** Thirteen terms: context window, fine-tuning, HHH, latency, LLM, MCP, MCP connector, pretraining, RAG, RLHF, temperature, TTFT (time to first token), tokens. It has no entries for adaptive thinking, effort, compaction, harness or agent. It says the API doesn't currently offer fine-tuning and to ask your Anthropic contact if interested. Its tokens entry says Claude 4.7 and later use a newer tokenizer that makes about 30 percent more tokens for the same text than earlier models, on which a token is about 3.5 English characters.
- **Source:** Glossary, https://platform.claude.com/docs/en/about-claude/glossary (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Partly stale: its temperature entry has no note that current models reject the parameter (B9).
- **Bears on:** Fine for basic vocabulary; for current concepts, use the features overview (A5) instead (helper's inference).

### B. Choosing a model, pricing, and moving between models

#### B1. The current lineup (9 November 2026): Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5; Fable 5.1 is now legacy
- **What it says:** All four have a 1M-token context window, 128K max output, a June 2026 knowledge cutoff, text and image input, and tool use. Fable 5.2 ($8/$40 per million input/output tokens) is for demanding reasoning and long-horizon agentic work, default effort high, thinking always on. Opus 5.5 ($4/$20) is for long-running agentic coding and knowledge work, default effort medium, thinking always on. Sonnet 5.5 ($2/$10) is described as the best mix of speed and intelligence, default high. Haiku 5.5 (from $0.10/$0.50) is for high-volume, fast tasks such as classification, extraction and routing, default medium. Retirement commitments: not sooner than 9 November 2027 (Fable 5.2), 22 September 2027 (Opus 5.5), 28 September 2027 (Sonnet 5.5), 7 October 2027 (Haiku 5.5). Fable 5.1, Fable 5, Opus 5, Opus 4.5 to 4.8, Sonnet 5, Sonnet 4.6 and Haiku 4.5 are listed as legacy but still available; the deprecations page defines legacy as no longer receiving updates and possibly deprecated later. Two older snapshots already have retirement dates: `claude-haiku-4-5-20251001` not sooner than 15 October 2026 and `claude-opus-4-5-20251101` not sooner than 24 November 2026. The overview's advice: "start with Claude Opus 5.5 for most workloads", and use Fable 5.2 when evals on Opus 5.5 at higher effort still fall short. Every model ID is now a pinned snapshot, including dateless IDs.
- **Source:** Models overview, https://platform.claude.com/docs/en/models/overview, "Compare models" (raw text read); Model deprecations, https://platform.claude.com/docs/en/about-claude/model-deprecations (summarized fetch). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; updated for Fable 5.2 on launch day.
- **Bears on:** Which model ID to put in an app. A model ID won't silently change under you, but each one has a retirement date to plan around (helper's inference).

#### B2. The docs give two ways to pick a starting model: capability-first (Opus 5.5) or efficiency-first (Haiku 5.5)
- **What it says:** Efficiency-first: build on Haiku 5.5, test thoroughly, upgrade only for real capability gaps; best for prototypes, tight latency, cost-sensitive and high-volume simple tasks. Capability-first: build on Opus 5.5, tune the prompt, check against requirements, then save money by lowering effort or moving down a model; if evals at xhigh or max still fall short on demanding reasoning or long-horizon agentic work, move to Fable 5.2. The selection matrix: Fable 5.2 for the highest capability (hours-long agent sessions, multistep deep research, analysis carried to a finished document); Opus 5.5 for complex agentic coding and enterprise work, computer use and vision-heavy work; Sonnet 5.5 for everyday coding, data analysis and content creation; Haiku 5.5 for real-time, high-volume and subagent tasks. The page repeats that tuning effort is often a better lever than switching models, and that a good evaluation set is "the most important step".
- **Source:** Choosing the right model, https://platform.claude.com/docs/en/about-claude/models/choosing-a-model, "Establish key criteria", "Choose the best model to start with", "Model selection matrix" (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Fable 5.2). Earlier model-choice findings are in `Current models.md`, F1 to F3; this adds the two-strategy framing and Fable 5.2.
- **Bears on:** Prototype on whichever end fits the task, but decide with an eval, not instinct.

#### B3. Academy's rule: set an accuracy floor, then pick the cheapest model that clears it, measured per completed task
- **What it says:** Decide how accurate a model must be from what one wrong answer costs you (in the example, 5 hand checks a month out of 50 reports gives a 90 percent floor; if one mistake costs $1,000 the floor goes to 100 percent). Run every model on the same cases with the same prompt. Compute each call's cost from the `usage` block in the response, not from guessing at text length (tokenizers differ between models; newer ones produce about 30 percent more tokens for the same text). Divide the run cost by tasks completed, not by calls, because wrong answers are billed too. Among models that clear the floor, pick the lowest cost per completed task. In the example, Haiku 4.5 was cheapest per task but scored 84 percent, so it was out; Sonnet 5 won. Run the eval again whenever the prompt or cases change, time responses separately if users wait, and run the eval through the Batch API at half price (never mixing batch and standard prices in one comparison). Platform 101 gives the short version: start with 20 or 30 real examples, work up from Haiku, and "the right model is the cheapest one whose output you'd actually ship"; route different work to different models inside one app.
- **Source:** When to use what model, https://academy.claude.com/courses/introduction-to-evals/when-to-use-what-model (lesson; demo recorded August 2026 on Haiku 4.5, Sonnet 5, Opus 5); Choosing the right model, https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model (lesson). Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** The method is current; the model names and prices are from before the 5.5 models and Fable 5.2 (Platform 101 still calls Fable 5.1, Haiku 4.5 and Sonnet 5 "current").
- **Bears on:** Choosing a model for any app with a measurable output. The method carries over even though the example numbers are dated.

#### B4. Token prices: cache reads now cost different fractions on different models, Haiku 5.5 is priced by prompt length, and long context costs no extra
- **What it says:** Cache writes cost 1.25x the base input price (5-minute cache) or 2x (1-hour cache). Cache reads cost 0.1x on most models, but 0.05x on Opus 5.5 and Sonnet 5.5 and 0.025x on Fable 5.2, Mythos 5.2, Fable 5.1 and Mythos 5.1 (Fable 5.2 cache reads are $0.20 per million). The Batch API is 50 percent off and stacks with caching. Claude 4.6 and later models (except Haiku 5.5) bill the full 1M window at the standard rate: a 900K-token request costs the same per token as a 9K one. Haiku 5.5 costs $0.10/$0.50 for prompts up to 100,000 tokens and $0.50/$2.50 above that, judged per request and counting cached tokens. US-only inference (`inference_geo`) is 1.1x. Fast mode (up to 2.5x higher output tokens per second) is premium: Opus 5.5 $8/$40, Fable 5.2 $16/$80; not available with batches. Claude 4.7 and later use a tokenizer that makes about 30 percent more tokens for the same text. Sonnet 5's $2/$10 introductory price became permanent. New accounts get a small amount of free credit.
- **Source:** Pricing, https://platform.claude.com/docs/en/about-claude/pricing, "Model pricing", "Prompt caching", "Data residency pricing", "Fast mode pricing", "Batch processing", "Long context pricing", "Frequently asked questions" (raw text read); Fast mode, https://platform.claude.com/docs/en/build-with-claude/fast-mode (the 2.5x figure; summarized fetch); release notes 9 November 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (includes Fable 5.2 and the 7 October Sonnet 5.5 cache-read cut).
- **Bears on:** Cost estimates for a project. Caching matters even more on Opus 5.5 and Fable 5.2 than the old "10 percent" rule suggests (helper's inference).

#### B5. Tools and agent runtime have their own prices: search is per use, fetch is free, code execution is often free, and Managed Agents adds a runtime charge
- **What it says:** Web search: $10 per 1,000 searches plus the tokens of the results (failed searches aren't billed). Web fetch: no extra charge beyond tokens (an average web page is about 2,500 tokens, a research PDF about 125,000; `max_content_tokens` caps it). Code execution: free when the request also includes the 2026-02-09 or later web search or web fetch tool; otherwise billed by container time with a 5-minute minimum, 1,550 free hours per organization per month, then $0.05 per hour; files attached to a request are billed even if the tool isn't called. Any tool use adds a hidden tool system prompt (286 tokens on Opus 5.5, Sonnet 5.5 and Haiku 5.5) plus the tool definitions. The computer use toolset adds about 4,500 input tokens per request, and the browser use toolset about 6,600, before screenshots. Managed Agents: tokens at normal prices plus $0.08 per session-hour while running (idle time is free); no batch discount. The worked example: a one-hour Opus 5.5 session with 50,000 input and 15,000 output tokens costs $0.58, or $0.428 when 40,000 of the input tokens are cache reads.
- **Source:** Pricing, "Tool use pricing", "Specific tool pricing", "Claude Managed Agents pricing" (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Small projects with web research: fetching known pages is cheap; repeated searching is what adds up (helper's inference).

#### B6. Fable 5.2 (launched 9 November 2026) has four breaking changes and six behavior differences to check before switching
- **What it says:** Breaking changes from Fable 5.1: (1) the "prefix check" now applies on every account, so code that edits the system prompt, the tools or any earlier message and then sends back the now-invalid Fable 5.2 thinking block gets a 400 error when `prefix_mismatch_behavior` is left unset (with the `thinking-binding-controls-2026-08-01` beta header, `"drop_block"` drops the block instead, which the page calls a stopgap because it can raise output tokens); (2) only Fable 5.2 and Mythos 5.2 can read Fable 5.2 thinking blocks, so moving a conversation to any other model (even Opus 5.5) loses that reasoning; (3) the old `computer_20251124` computer use tool fails everywhere except Amazon Bedrock; use `computer_toolset_20260801`; (4) a Fable 5.2 executor with the advisor tool needs a Fable 5.2 or Mythos 5.2 advisor. Thinking can't be turned off and forced tool use (`tool_choice` any or tool) returns an error. Nothing changes if Claude Code, claude.ai, Managed Agents or the Agent SDK builds your requests, or if your code keeps `system` and `tools` fixed, only appends messages, and sends assistant turns back exactly as returned. Behavior differences: lines asking for less thinking don't stop it thinking at medium and above (lower the effort instead); turns can end before the work is done, more at low and medium effort; whether the prompt says who owns the code changes how much it fixes nearby problems; long tool runs can pass with little user-facing text; how much it delegates to subagents depends on your harness and tasks, and subagents can account for a large part of what a session costs; it follows style rules closely (a hard sentence-length cap can make prose choppy). Effort advice: start at high, because "most of the gain in capability is already present at `high`"; xhigh for the hardest long agentic work where a gain is measured; max mainly for measuring the ceiling. Fable 5.2 needs 30-day data retention. Fast mode is available. In organizations with customer-managed encryption keys, structured outputs (strict tool use and JSON outputs) aren't available on Fable 5.2 or Mythos 5.2.
- **Source:** What's new in Claude Fable 5.2, https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2, "Breaking changes", "Thinking and tool choice", "Feature support", "Behavior differences", "Pricing" (raw text read). Live doc, read 9 November 2026 (launch day).
- **Kind:** Anthropic docs
- **Current?** Newest model; first-day page.
- **Bears on:** Any app that stores and edits conversation history, or that falls back between models. Keep history append-only (see C2).

#### B7. The Fable 5.2 prompting page: retest everything tuned on older models, and change one thing at a time
- **What it says:** Its sections: calibrate effort (rerun an effort sweep rather than reusing Fable 5.1 or Opus 5.5 settings); finish the whole task (a provided system-prompt block for finishing work, while keeping your own confirmation step for risky actions; give specific approvals rather than a bare request to continue); say who owns the code; keep users informed during long turns (progress updates via `display: "updates"`); set expectations for subagents (if it over-delegates, rewrite the subagent tool's description to state cost and when delegation is worth it); keep caution from piling up (stale notes and "never" rules in memory can make it over-cautious, so remove outdated notes and name the steps that need no approval); review instructions written for earlier models; make reports easy to follow (key points first, plain language, short sentences); and safeguard refusals. Its "where to start": set effort high explicitly, review carried-over instructions, run your longest real tasks, then apply one fix at a time and measure its effect and token cost. Two noted surprises: Fable 5.2 used subagents to review its own work in an agentic coding product at higher effort levels (xhigh and max) where Fable 5.1 didn't on the same tasks, and in one setup it declined to retry where Fable 5.1 and Opus 5.5 retried.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (summarized fetch; section list). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Fable 5.2, first day. The counterpart pages for Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1 are summarized in `Current models.md`.
- **Bears on:** The "keep caution from piling up" section applies to any long-lived system with accumulated rules and memory: outdated "never" lines have a cost (helper's inference).

#### B8. Moving between models: each current model has its own migration guide, and the shared steps are "update the ID, check history edits and tool changes, re-run evals with an effort sweep"
- **What it says:** The general migration page is now just a list of four guides (Fable/Mythos 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5). The Fable 5.2 checklist: update the model ID; if your code builds the messages array, run the prefix-check test even if Fable 5.1 never errored; expect routers and fallbacks to drop Fable 5.2's thinking blocks; move computer use to the toolset; update the advisor; re-run evals starting at high effort. Release notes list similar breaking changes for the other launches: Opus 5.5 (thinking can't be disabled, forced tool use errors, new computer use toolset), Sonnet 5.5 (five breaking changes including the thinking-disable value, forced tool use and advisor compatibility), Haiku 5.5 (code written for Haiku 4.5 may break). Sonnet 4.5 retires on 30 November 2026; fast mode for Opus 4.8 is removed the same day.
- **Source:** Migration guides, https://platform.claude.com/docs/en/about-claude/models/migration-guide (raw text read); What's new in Claude Fable 5.2, "Migrate from Claude Fable 5.1"; Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview (entries 22 September, 28 September, 30 September, 7 October, 30 October 2026). Read 9 November 2026.
- **Kind:** Anthropic docs (incl. release notes)
- **Current?** Current.
- **Bears on:** Any app pinned to an older model. Plan a model upgrade as a small project with its own eval run, not a one-line change (helper's inference).

#### B9. API version 2026-10-21 removed `temperature`, `top_p` and `top_k`; prefill was already gone from Claude 4.6 on
- **What it says:** On the new API version (sent by upgraded SDKs, for example Python `anthropic` 2.0.0), `temperature`, `top_p` and `top_k` return a 400 error even at default values, and sampling runs at temperature 1.0. On older API versions they still work for older models, but Claude 4.7 and later models already reject non-default values. Other breaking changes: document blocks in assistant messages and citations on user text blocks return 400, and several SDK and admin field names changed. Older SDKs keep sending `2023-06-01` and keep the old behavior. Prefilling the start of Claude's reply returns a 400 error on Claude 4.6 and later models; the docs point to structured outputs or system-prompt instructions instead. The new SDKs are licensed Apache 2.0 instead of MIT.
- **Source:** Migrating to API version 2026-10-21, https://platform.claude.com/docs/en/api/migration-2026-10-21 (summarized fetch); Using the Messages API, https://platform.claude.com/docs/en/build-with-claude/working-with-messages, notes on sampling parameters and prefill (raw text read); release notes, 21 October 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Older tutorials that teach temperature or prefill are out of date for current models (see "Where sources disagree").
- **Bears on:** Copying code from an older tutorial or course: control style and consistency through the prompt, examples and structured outputs, not temperature or prefill.

### C. The Messages API itself

#### C1. "The Messages API is stateless": you send the whole conversation every time, unless you use the new message threads beta
- **What it says:** Each request carries the full history; earlier assistant turns can even be written by you ("synthetic" turns). Message threads (beta, added 2 November 2026) keep the conversation on the server so later requests send only new messages, which keeps time to first token low in long agent loops. Limits: a thread expires 5 minutes after its last request; it is append-only; `system`, `tools` and most settings are fixed; each response can be continued only once; there is no API to read threads back; not available for ZDR, batches, token counting or on-demand compaction. Keep your own copy of the conversation and replay it if you get `thread_not_found`.
- **Source:** Using the Messages API, "Multiple conversational turns" (raw text read); Message threads, https://platform.claude.com/docs/en/build-with-claude/message-threads (summarized fetch). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; threads are new and in beta.
- **Bears on:** Chat-style apps must store the conversation themselves. Threads are an optimization, not storage.

#### C2. Keep the start of a conversation fixed and only append: it protects the cache and, on Fable 5.2, avoids errors; mid-conversation system messages exist for late instructions
- **What it says:** A `role: "system"` message can be added after a user turn on current models, with the same authority as the top-level system prompt, without invalidating the cached prefix before it. Use the top-level `system` field for instructions that apply from the start. Turn-scoped system messages apply only until the next user message. Tools can also be added or removed mid-conversation in a system message instead of editing `tools`. Fable 5.2's prefix check (B6) and prompt caching (E5) both reward the same habit: never change, reorder or remove earlier content.
- **Source:** Using the Messages API, "System role in messages" (raw text read); Features overview, "Mid-conversation system messages" rows (raw text read); What's new in Claude Fable 5.2, "Breaking changes" (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (mid-conversation messages added through 2026).
- **Bears on:** App design: put stable instructions first and add changing context at the end (helper's inference, matching the caching advice).

#### C3. Every response has a stop reason, and each needs handling: refusals arrive as normal responses, `max_tokens` cuts output, and `pause_turn` means "send it back"
- **What it says:** A refusal returns HTTP 200 with `stop_reason: "refusal"` and a `stop_details` object naming the policy area (`cyber`, `bio`, `frontier_llm`, `reasoning_extraction` or `general_harms`). Refusals before any output are billed for some categories and always count against rate limits. Fallback: retry on another model with server-side fallback (beta), SDK middleware, or your own retry; there is no fallback for `reasoning_extraction`, so remove instructions that ask Claude to write out its reasoning. Server tools run their own loop and return `pause_turn` when they hit a cap; re-send the conversation unchanged. A `max_tokens` stop can leave JSON or text incomplete.
- **Source:** What's new in Claude Fable 5.2, "Refusals, fallback, and billing" (raw text read); How tool use works, https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works (summarized fetch); Structured outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs (summarized fetch); release notes 24 September 2026 (refusal billing). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The `reasoning_extraction` refusal is also covered in `Current models.md`, B7. Per-reason handling: see C7.
- **Bears on:** An app that only reads `content[0].text` will break on refusals, tool calls and pauses. Branch on `stop_reason` first (helper's inference).

#### C4. Effort and thinking: what's new is Fable 5.2's defaults and per-message effort that keeps the cache
- **What it says:** Fable 5.2 starts at high; per-message effort (beta) lets you change effort for later turns with an effort-only system message, which keeps the prompt cache, whereas changing the top-level effort between requests restarts it. Run an effort sweep on your own evals instead of carrying settings over; don't assume higher is better; max "often" buys only a small gain over xhigh.
- **Source:** Effort, https://platform.claude.com/docs/en/build-with-claude/effort, "Recommended effort levels for Claude Fable 5.2" and per-message effort section (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Everything else about effort and thinking is in `Current models.md`, B1 to B7.
- **Bears on:** Apps that mix quick replies and hard work in one conversation can lower effort for quick turns without losing the cache.

#### C5. Stream long or slow responses; on Claude 4.6 and later, recover from a broken stream by asking Claude to continue
- **What it says:** Streaming (server-sent events) lets you show text as it is written, and the SDKs require it for large `max_tokens` values to avoid HTTP timeouts; `get_final_message()` gives the same object as a normal call if you don't need the pieces. Handle unknown event types and errors (such as `overloaded_error`) that arrive inside the stream. If the stream breaks on Claude 4.6 or later, save what arrived and send a user message asking Claude to continue from where it stopped (the older trick of sending the partial reply as an assistant message is prefill and no longer works). Tool-use and thinking blocks can't be partly recovered.
- **Source:** Streaming Messages, https://platform.claude.com/docs/en/build-with-claude/streaming (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Any app with long outputs (reports, essays, code files).

#### C6. Vision: put images before the text, know that big images cost more tokens, and treat counts and coordinates as approximate
- **What it says:** Images before text work best. Token cost is about (width/28) times (height/28), so a 1000x1000 image is about 1,296 tokens. Claude 4.7 and later read high-resolution images (long edge up to 2,576 px, up to 4,784 tokens) automatically, which can triple token use, so downsample when detail isn't needed. Limits: 8000x8000 px; 10 MB base64 on the Claude API; 100 or 600 images per request depending on the model; use the Files API for many images. Claude won't identify people by name; counts, coordinates and small or rotated images are less reliable; it can analyze general medical images but isn't designed to interpret complex scans such as CTs or MRIs.
- **Source:** Vision, https://platform.claude.com/docs/en/build-with-claude/vision (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Photo-based apps (for example reading lab sheets or identifying objects in pictures): resize first, and check counts or measurements another way (helper's inference).

#### C7. The stop-reasons page: always check `stop_reason`, never put text after tool results, and don't resend an empty reply unchanged (added after first check)
- **What it says:** Handling per stop reason: `end_turn`, use the reply (if it's empty after tool results, don't add text after the `tool_result` blocks and don't resend the empty reply; as a last resort add a continuation request in a new user message); `max_tokens`, raise the limit or continue, and retry with a higher limit if the last block is a cut-off tool call; `stop_sequence`, one of your stop sequences fired (the summary said to read which one from the response; the checker couldn't confirm that wording); `tool_use`, run the tools and return only `tool_result` blocks with the same `tools` array (a response can mix pending server tool calls with your client calls); `pause_turn`, a server-tool loop hit its limit (default 10), so append the reply unchanged and resend, passing back any container ID; `refusal`, check `stop_details` and consider a fallback model (Haiku 5.5 has no server-side fallback, so use client-side fallback for it); `model_context_window_exceeded`, treat the output as cut off. Text placed after tool results teaches Claude to end its turn early, and with server tools causes a 400 error. Stop reasons are part of a successful response; HTTP errors are separate. When streaming, the stop reason arrives only in the `message_delta` event.
- **Source:** Stop reasons and fallback, https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Extends C3.
- **Bears on:** The core of any agent loop's code (helper's inference).

#### C8. Thinking: on current models it is adaptive, hidden by default, billed in full, and can't be turned off on Opus 5.5 or Fable (added after first check)
- **What it says:** Adaptive thinking (Claude decides when and how much) is accepted on Claude 5 models, Opus 4.6 and later and Sonnet 4.6; fixed-budget extended thinking returns 400 on Claude 5 models and Opus 4.7/4.8. Display: `omitted` (empty thinking text, faster first text) is the default on Claude 5 models; `summarized` returns a readable summary; `updates` (beta) gives progress notes between tool calls. You pay for all thinking tokens, not the summary you see, and thinking counts toward `max_tokens`; hiding thinking cuts latency, not cost. Thinking can be turned off on Sonnet 5, Haiku 5.5 (at high effort or below) and Opus 5 (not at xhigh or max); not on Opus 5.5, Fable/Mythos 5.x, or Sonnet 5.5, which has thinking on by default and rejects `disabled` with a 400 error. `between_tools` (Sonnet 5.5 only, at high effort or below) drops only the up-front thinking. In Managed Agents, thinking is always on. Pitfalls: pass thinking blocks back unchanged, keep `redacted_thinking` blocks too, and changing thinking settings or effort invalidates the cache. Academy's Platform 101 lesson adds when to use it: math, multi-step logic, debugging, regulatory analysis and trade-off comparisons; skip it for simple classification, extraction or boilerplate, where it only adds latency and cost.
- **Source:** Thinking, https://platform.claude.com/docs/en/build-with-claude/thinking (summarized fetch); What is thinking?, https://academy.claude.com/courses/claude-platform-101/what-is-thinking (lesson). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Docs current. The lesson is written for Opus 5 (it says high is the default effort, which is not true of Opus 5.5). Effort and steering are in `Current models.md`, B1 to B7.
- **Bears on:** Cost estimates: thinking tokens are output tokens even when hidden (helper's inference from the billing note).

#### C9. PDFs are read as text plus page images, which makes them powerful and token-heavy (added after first check)
- **What it says:** Each page is turned into an image and its text extracted, so charts, tables and diagrams are read too. Each page typically costs 1,500 to 3,000 text tokens plus image tokens; no extra PDF fee. Limits: 600 pages per request (100 when the request's context window is under 1M tokens), the request size limit, no encrypted PDFs; dense PDFs can fill the context before the page limit. Because PDF reading relies on vision, it has the same limitations as images (C6). Best practices: put the PDF before the question, use the Files API for large or reused PDFs, cache for repeated questions, batch high volume, split very large PDFs, and convert .docx/.xlsx first.
- **Source:** PDF support, https://platform.claude.com/docs/en/build-with-claude/pdf-support (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Apps that read textbooks, papers or handouts: a 100-page PDF can be 150,000 to 300,000 tokens before any images (helper's arithmetic from the page's range).

#### C10. Token counting is free and lets you check size and cost before sending, but recount per model (added after first check)
- **What it says:** A count-tokens endpoint returns the input tokens of a full request (messages, system prompt, tools, images, PDFs) before you send it, for free, with its own rate limits. Counts are estimates made without caching logic, and you aren't billed for tokens the system adds. Server tools (web search, web fetch, code execution, tool search; every server tool except the advisor), the MCP connector and file or URL sources aren't supported, and it isn't available in Managed Agents. Claude 4.7 and later, including Fable and Mythos 5, use a tokenizer that gives about 30 percent more tokens, so recount against the model you'll use rather than reusing old counts.
- **Source:** Token counting, https://platform.claude.com/docs/en/build-with-claude/token-counting (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Checking whether a document fits, or what a request will cost, before running it (helper's inference).

#### C11. Claude works well in many languages; say the language explicitly (added after first check)
- **What it says:** The docs report scores relative to English for 15 of the 42 languages in the Global-MMLU benchmark; most stay at or above about 96 percent of English even on the smallest current model, while lower-resource languages trail (Yoruba about 87 percent on Haiku 5.5). The table covers Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 at max effort; it is for comparing languages within a model, not ranking models, and differences under about 1 percentage point are noise. Tips: state the target language, ideally in the system prompt; name input and output languages; use native scripts; consider cultural context; ask for idiomatic, native-sounding language when fluency matters.
- **Source:** Multilingual support, https://platform.claude.com/docs/en/build-with-claude/multilingual-support (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (includes Fable 5.2).
- **Bears on:** Language-learning or translation tools (helper's inference).

### D. Tools (your own, Anthropic's, and MCP)

#### D1. Tools come in three kinds, and the docs give a clear test for when a tool is the right answer
- **What it says:** Claude never runs anything itself; it asks for a call. Client tools you define (name, description, JSON schema) run in your code, which returns a `tool_result`. Anthropic-schema client tools (memory, bash, text editor, computer, browser) also run in your code, but Claude calls them more reliably because it was trained on their schemas. Server tools (web search, web fetch, code execution, tool search, advisor) run on Anthropic's side and you just read results. Use tools for side effects (sending, writing, updating), fresh or outside data, guaranteed structure, and existing systems. Don't use them when Claude can answer from training (summaries, translation), when nothing needs running, or when a tool round trip would outweigh a trivial reply. The page's sign you need one: if you're using a regex to pull a decision out of model text, "that decision should have been a tool call".
- **Source:** Tool use with Claude, https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (raw text read); How tool use works, https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works (summarized; quote re-fetched word for word). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Whether an app feature should be a tool call or a plain prompt.

#### D2. Whether Claude calls a tool is steerable by the system prompt, and models differ when a required detail is missing
- **What it says:** With the default `tool_choice` of auto, Claude calls a tool when the request matches the tool's described purpose and the answer isn't already in context. The page gives three sample system-prompt lines (example phrasings from the page, not rules to copy): a light one, "Use the tools to investigate before responding."; a stronger one telling Claude to always call a tool first; and a conservative one leaving it to Claude's judgment. When a required parameter is missing, Opus is much more likely to ask for it. Sonnet might ask, especially when prompted to think before calling a tool, but might also infer a value (the page's example guesses New York for a weather request with no city). The page says this isn't guaranteed, especially for ambiguous prompts and less capable models.
- **Source:** Tool use with Claude, "When Claude uses tools" and the accordion on missing parameters (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current page; the missing-parameter note doesn't name model versions.
- **Bears on:** Tools with side effects: validate inputs in your code rather than trusting that Claude will ask (helper's inference).

#### D3. Tool definitions are prompts: three to four sentences each, fewer overlapping tools, and helpful error messages
- **What it says:** The description is the biggest factor in tool selection. Cover what the tool does, when to use it and when not to, what each parameter means, and what it doesn't return. Combine overlapping "thin" tools into one with a parameter (for example a `fields` list, or an `action` parameter instead of separate create/review/merge tools). Prefix names by service (`github_list_prs`) as the set grows. Add `input_examples` for tricky formats (they must validate against the schema; about 20 to 200 tokens). Return error messages that tell Claude how to fix the call (say the job number wasn't found and to check its format, rather than a bare error code). Return only the fields Claude needs, with stable IDs. In the Academy's example, rewriting six one-line tools into three well-described ones raised correct tool choice from 14 of 30 to 26 of 30 test questions on the same model (Sonnet 5, September 2026). To fix a failure, change only the part at fault (description for wrong tool, schema and examples for wrong format) and rerun the eval. "Your tool definitions are prompts, so write them like it."
- **Source:** Define tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (summarized fetch); Creating tools that Claude picks, https://academy.claude.com/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks (lesson; demo recorded September 2026 on Sonnet 5). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current advice; the measured numbers are on Sonnet 5.
- **Bears on:** Any custom tool, MCP server or skill description: the same writing rules apply to anything Claude chooses by reading a description (helper's inference).

#### D4. Forced tool use is gone on the newest models; use `strict: true` with automatic tool choice instead
- **What it says:** `tool_choice` of `any` or a named `tool` returns a 400 error on Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1. Models with thinking on by default, such as Opus 5 and Haiku 5.5, accept forced tool use, but a forced call skips thinking. For guaranteed schema-valid input, keep `tool_choice` auto and set `strict: true` on the tool, or use JSON outputs. Changing `tool_choice` also invalidates cached messages. With strict tools there are limits (up to 20 strict tools per request).
- **Source:** What's new in Claude Fable 5.2, "Thinking and tool choice" (raw text read); Define tools (summarized fetch); release notes 1 September, 22 September and 28 September 2026; Structured outputs (summarized fetch). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The tool-use pricing table also shows no "any, tool" figure for Opus 5.5 and Sonnet 5.5.
- **Bears on:** Older tutorials that force a tool call to get JSON need rewriting for current models.

#### D5. Structured outputs guarantee valid JSON, but not refusals, truncation, or some schema rules
- **What it says:** Two features: JSON outputs (`output_config.format` with a JSON schema) for the reply itself, and strict tool use for tool inputs; they can be combined. Use them when code parses Claude's output. Limits: constraints like `minimum` and `maxLength` aren't enforced (SDK helpers move them into descriptions); the first use of a schema adds compile latency (cached 24 hours); there are complexity limits; a refusal or a `max_tokens` stop can break the schema; enum values can differ in capitalization. Not compatible with citations (the Citations page says the two are incompatible and returns a 400). Don't add a "step-by-step reasoning" field, which can trigger a `reasoning_extraction` refusal; ask for a short explanation instead. (Earlier summaries also said it can't be combined with prefill and isn't available in Managed Agents; the checker didn't find these on the page, so treat them as unconfirmed.)
- **Source:** Structured outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs (summarized fetch); Citations, https://platform.claude.com/docs/en/build-with-claude/citations. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Apps that save Claude's answers into a database or spreadsheet.

#### D6. Web search finds sources and must show citations; web fetch reads known URLs; both have pitfalls in multi-turn use
- **What it says:** Claude decides when to search (current events, prices, changing facts, explicit requests) and answers stable questions directly; the system prompt can steer this. Versions: the 2026-02-09 version adds dynamic filtering (Claude runs code to keep only relevant results, cutting tokens; needs Claude 4.6 or later); a 2026-03-18 version can hide nested search blocks. Options: `max_uses`, either `allowed_domains` or `blocked_domains` (not both), `user_location`. Citations are always on, and must be shown to end users when output is displayed directly. Pitfalls: return search blocks unchanged (including encrypted content) in later turns; errors arrive inside an HTTP 200 response; on `pause_turn`, resend unchanged; admins can turn search off. Web fetch retrieves specific URLs; in Managed Agents it can only fetch URLs that already appeared in the session.
- **Source:** Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (summarized fetch); release notes 7 October and 20 October 2026. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Research apps: limit domains to trusted sites, and always show where an answer came from. Web fetch in detail: see D13.

#### D7. Code execution gives Claude a sandboxed Python and Bash computer with no internet, for math, data and files
- **What it says:** Container: Python 3.11, 5 GiB RAM, 5 GiB disk, 1 CPU, common libraries (pandas, numpy, scipy, scikit-learn, matplotlib, openpyxl, pypdf, python-docx, sympy), no internet and no package installs. Reuse a container by passing its ID back (files and, on newer versions, Python state persist); containers expire after 30 days. Upload inputs through the Files API; files Claude saves to `$OUTPUT_DIR` come back as file IDs to download. Use it for real calculation, data analysis, file parsing, charts and simulation; skip it for simple arithmetic. Not ZDR or HIPAA eligible. If you also give Claude your own bash tool, tell it which environment is which.
- **Source:** Code execution tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Science and data projects: lab data analysis or physics simulations can run in Claude's sandbox rather than trusting mental arithmetic (helper's inference).

#### D8. Computer use and browser use let Claude operate screens, with security precautions that are part of the design
- **What it says:** Computer use (`computer_toolset_20260801`, 17 member tools such as screenshot, click, type, zoom) runs in your environment; there is a Docker reference implementation. Precautions: a dedicated VM or container with minimal privileges, no sensitive data or logins in reach, allowlisted domains, human confirmation for consequential actions (purchases, agreeing to terms), and awareness that web pages and images can carry prompt injections. (An earlier summary also listed informing end users; the checker could not find that on the page, so treat it as unconfirmed.) It is slow, coordinates can be off, and spreadsheets and scrolling are unreliable. Each screenshot adds about 1,000 to 1,800 tokens. On older models the page says to prune old screenshots in batches (for example keep the last three and prune every 25 turns), not one per turn. On current models (Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5) it says to avoid pruning on the client, because removing an earlier screenshot invalidates every later thinking block; resize screenshots instead and use server-side tool result clearing (E4). For tasks inside web pages, the browser use tool fits better. Not available in Managed Agents.
- **Source:** Computer use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; the toolset's supported list includes Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 (required on Opus 5.5 and Fable 5.2).
- **Bears on:** Automating software that has no API; treat it as the last resort after an API or MCP server (helper's inference).

#### D9. With many tools, load definitions on demand; with many independent lookups, let Claude script the calls
- **What it says:** Tool search: for 10 or more tools, over about 10K tokens of definitions, falling selection accuracy, or several MCP servers, mark tools `defer_loading: true` and add a regex, BM25 or custom search tool; keep 3 to 5 common tools always loaded; never defer every tool or the search tool itself; deferral can cut definition overhead by over 85 percent. Programmatic tool calling: Claude writes a script in the code execution sandbox that calls your tools in a loop, so intermediate results never enter Claude's context. In the Academy example (40 timesheet lookups on Sonnet 5), a normal loop took 42 requests and 1,124,799 input tokens ($2.29); the scripted version took 3 requests and 28,486 tokens ($0.0667). It fits lookups that don't depend on each other and helps little when Claude must reason over each result before the next call. Setup: add code execution, mark tools with `allowed_callers`, send the container ID back, and describe each tool's output shape. As of October 2026 it didn't support `strict: true` tools.
- **Source:** Tool search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool (summarized fetch); Cut the cost of tool-heavy workflows, https://academy.claude.com/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows (lesson; demo recorded September 2026 on Sonnet 5). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current features; example numbers on Sonnet 5 at September 2026 prices.
- **Bears on:** Agents that look up many records, files or pages.

#### D10. The advisor tool lets a cheaper model consult a stronger one mid-task, mainly for long agent work
- **What it says:** Beta. The executor (for example Sonnet 5.5) calls an advisor (for example Opus 5.5) that reads the whole transcript and returns 400 to 700 tokens of guidance, billed at the advisor's rates. The advisor must be at least as capable as the executor; a Fable 5.2 executor accepts only a Fable 5.2 or Mythos 5.2 advisor. Fits long agent work where most turns are routine but planning matters; poor fit for single-turn Q&A. The page's suggested system prompt (sample text) tells the executor to consult before substantive work and again when it believes the task is complete. For Fable 5.2 and Mythos 5.2 advisors, the advice comes back encrypted, so code that reads the advice text needs changes.
- **Source:** Advisor tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool (summarized fetch); What's new in Claude Fable 5.2 (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. `Current models.md`, E3, describes the advisor strategy (it helped only when the executor consulted it) but gives no cost; the measured cost is in G8 below.
- **Bears on:** Whether a two-model design is worth it; tune one model first (see G8).

#### D11. The MCP connector lets the Messages API use remote MCP servers directly, tools only, with an allowlist
- **What it says:** Instead of running your own MCP client, list remote servers (https, Streamable HTTP or SSE) in the request; local STDIO servers can't be connected this way. Only MCP tools are supported (not resources or prompts). Authentication is an OAuth bearer token you obtain and refresh yourself. Restrict tools with `default_config.enabled: false` plus per-tool enables (allowlist), or disable specific tools (denylist); gate write and destructive tools. Beta; not ZDR eligible (HIPAA eligibility unconfirmed: the checker couldn't read that cell). Use the SDK's client-side MCP helpers for local servers, prompts, resources or more control, and MCP tunnels for servers inside a private network. With the newer beta header, MCP listing blocks come first in the response, so don't read `content[0]` blindly.
- **Source:** MCP connector, https://platform.claude.com/docs/en/agents-and-tools/mcp-connector (summarized fetch); Features overview, MCP rows (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta headers dated 2025-11-20 and 2026-09-15).
- **Bears on:** Connecting an app to an existing service that already has an MCP server, instead of writing every tool yourself.

#### D12. Academy's MCP courses: MCP moves tool-writing work to reusable servers; tools, resources and prompts are controlled by different parties; the advanced material is now partly deprecated
- **What it says:** MCP is a standard way for an MCP server (often written by the service provider) to expose tools, resources and prompts, so your app doesn't author every integration itself. MCP isn't a replacement for tool use: tool use is how Claude calls tools; MCP is who wrote them. The three primitives: tools are model-controlled (Claude decides to call them), resources are app-controlled (read-only data your app fetches, with static or templated URIs), and prompts are user-controlled (ready-made instructions a user picks). The course builds a server with the Python SDK and tests it with the MCP Inspector. The advanced course covers sampling (a server asks the client to call Claude, so the client pays; useful for public servers), notifications, roots, and the STDIO and StreamableHTTP transports (stateless HTTP scales behind load balancers). It now carries a notice that the 2026-07-28 revision of the MCP specification deprecates sampling, logging and roots and drops the initialize handshake and session IDs; the course still runs on version 1 of the Python SDK.
- **Source:** Introduction to Model Context Protocol, https://academy.claude.com/courses/introduction-to-model-context-protocol (course outline and objectives); Introducing MCP, https://academy.claude.com/courses/introduction-to-model-context-protocol/introducing-mcp (lesson); Model Context Protocol: Advanced topics, https://academy.claude.com/courses/model-context-protocol-advanced-topics (course outline); Sampling, https://academy.claude.com/courses/model-context-protocol-advanced-topics/sampling (lesson, with the deprecation notice). Read 9 November 2026.
- **Kind:** Academy courses and lessons
- **Current?** The intro course's ideas hold. The advanced course is explicitly pre-2026-07-28 spec.
- **Bears on:** Building your own MCP server: use the current spec and SDK, and treat the advanced course's transport and sampling lessons as background.

#### D13. Web fetch only fetches URLs already in the conversation, and pairs badly with untrusted input plus private data (added after first check)
- **What it says:** A server tool that reads the full text of web pages and PDFs (it doesn't run JavaScript; use browser use for that). By default Claude may fetch only URLs that already appeared in user messages, client-side tool results, or earlier web search or fetch results, not URLs it made up or that appear only in the system prompt. It won't fetch a URL that seems to contain a credential unless that URL appears in the system prompt or a user message. Versions from 2026-02-09 add dynamic filtering (Claude trims the content with code first; needs Claude 4.6 or later). Options: `max_uses`, allowed or blocked domains (not both), citations (off by default), `max_content_tokens`, `url_sources` (for example, setting client and server tool results to none so only user-given URLs count), and a cache toggle (cached pages can be stale). Security: fetch together with untrusted input and sensitive data creates a data-exfiltration risk; limit uses, domains or URL sources, or turn it off, and the page says some residual risk remains. Errors arrive inside HTTP 200 responses. No extra charge beyond tokens. In Managed Agents, web fetch is on by default in the agent toolset.
- **Source:** Web fetch tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool (summarized fetch; details added from the checker's reading of the raw page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (latest version dated 2026-03-18). Extends D6 and B5.
- **Bears on:** A research helper that should read only pages the user supplied needs `url_sources` restricted plus a domain allowlist; the default also lets it follow URLs from search results and tool results (helper's inference).

#### D14. Skills in the API: upload a SKILL.md folder once, attach it per request, and pin versions in production (added after first check)
- **What it says:** Skills are folders of instructions, scripts and resources; only their name and description load at first, and the full skill loads when Claude decides it's relevant. Anthropic's pre-built skills (pptx, xlsx, docx, pdf) make real Office files; the quickstart builds a five-slide deck and downloads the file through the Files API. Custom skills need a SKILL.md with name and description, under 30 MB, uploaded to a workspace (each version a full snapshot). Attach up to 20 per request in `container.skills`; skills run inside the code execution tool, so it must be enabled; there is no network or package install in the container. Pitfalls: changing the skill list or its order breaks the cache; using `latest` in production means anyone with workspace access can change what runs, so pin version IDs; deleting a skill deletes all versions; skills are scoped to the workspace, not your users; not covered by zero data retention. Platform 101's framing: tools are what Claude can do, and "Skills are about how you want it done" (a report template, a review checklist).
- **Source:** Agent Skills quickstart, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart (summarized fetch); Skills in the API (skills guide), https://platform.claude.com/docs/en/build-with-claude/skills-guide (summarized fetch); Skills, https://academy.claude.com/courses/claude-platform-101/skills (lesson). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current; the lesson says skills are generally available on the API (no beta header). Writing skills well is in `Skills.md`.
- **Bears on:** Packaging a repeatable procedure (a lab-report format, a grading checklist) so every request follows it without pasting the template into each prompt (helper's inference).

#### D15. Platform 101's division of labor: server tools need no loop (usually; see C7 for `pause_turn`), tools are for your systems, skills for your procedures, MCP for other people's services (added after first check)
- **What it says:** Server tools (web search, code execution, web fetch) are declared in `tools`, run by Anthropic, and come back in the same response with no agent loop; look for `server_tool_use` and result blocks. Client tools with Anthropic schemas (memory, bash) still run in your code. The MCP lesson's rule: custom tools connect your own systems and you maintain them; skills hold your processes; MCP connects third-party services whose providers maintain the server, so "MCP is for everyone else's stuff". Scope an MCP server down by disabling all tools and enabling only read tools, to keep it read-only. The built-in tools lesson also warns that something found on the web isn't automatically true, so double-check Claude's work.
- **Source:** Built-in tools, https://academy.claude.com/courses/claude-platform-101/built-in-tools (lesson); MCP, https://academy.claude.com/courses/claude-platform-101/mcp (lesson). Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Ideas current; code uses `claude-opus-5` and the 2025-11-20 MCP beta header.
- **Bears on:** Deciding, feature by feature, whether to write a tool, a skill, or connect an MCP server. Extends D1 and D11.

### E. Context, caching, batches, files and citations

#### E1. The context window holds everything, previous thinking now counts, and quality drops as it fills
- **What it says:** The window holds the system prompt, all messages (including tool results, images and documents), tool definitions and Claude's output including thinking. On current models (Opus 4.5 and later, Sonnet 4.6 and later, Haiku 5.5, Fable and Mythos 5.x) earlier thinking blocks are kept by default and count as input. Current models have 1M tokens by default (about 555K words on the newer tokenizer). "Context rot": accuracy and recall fall as tokens grow, so what's in context matters as much as how much fits. Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5 see a running token count; Opus 4.7 and later, Sonnet 5.5, Fable 5.2 and Haiku 5.5 (among others) don't, and task budgets fill that gap. Caching lowers price but not how much counts toward the window.
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows (summarized fetch); Models overview, footnote on context window (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. How this plays out in long chats is in `Long chats and context.md`.
- **Bears on:** A 1M window is not a reason to load everything (see E2).

#### E2. The four context patterns: load just in time, compact, cache, and remember, layered together
- **What it says:** Just-in-time context (a design choice: give Claude a lookup tool for the building-code section it needs rather than the whole code book); server-side compaction (summarize old turns automatically past a threshold); prompt caching (reuse stable parts at a fraction of the price); the memory tool (Claude reads and writes a memory folder through tool calls; you own the storage; the API tells Claude to check memory first). Each handles a different failure: cost, window size, or forgetting between sessions. Production apps usually layer all four; Managed Agents ship with caching and compaction on by default. "The goal is to fit the right things in."
- **Source:** Context management, https://academy.claude.com/courses/claude-platform-101/context-management (lesson). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** The patterns are current; the code uses an older compaction header (`compact-2026-01-12`) on Opus 5. The memory tool's details are in `Files, memory and organization.md`, B4.
- **Bears on:** Any long-running assistant: decide what lives in the prompt, what is fetched on demand, and what is saved between sessions.

#### E3. Compaction now comes in several kinds; test the summary on real conversations because it is lossy
- **What it says:** On-demand compaction (beta, `compact-2026-09-04`): you decide when, and send the returned compaction block in place of the old messages; the docs say to use it wherever available. Threshold compaction: the API compacts inside the request that crosses a token trigger. Background: the summary is made while work continues. Keep-recent-turns: older turns summarized, the last few kept word for word. You can supply your own summary prompt (on-demand) when the default drops what later turns need. Pitfalls: summaries can omit needed details, and the page says to test the default summary against real conversations; thinking blocks in reinserted turns need care; on-demand pauses the conversation unless run in the background.
- **Source:** Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction (summarized fetch); Features overview, compaction rows (raw text read); release notes 14 September 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Anthropic recommends server-side compaction over SDK compaction, and API version 2026-10-21 removed client-side compaction from the tool runner. What a summary should preserve is in `Current models.md`, G12, and `Files, memory and organization.md`, C6.
- **Bears on:** Long agent tasks: write a custom summary prompt that keeps decisions and user wording exactly (helper's inference, consistent with those findings).

#### E4. Context editing clears old tool results or thinking by rule; it costs cache writes, so clear in big chunks
- **What it says:** Beta. Tool-result clearing replaces the oldest tool results with placeholders (default trigger 100,000 input tokens, keep the last 3); thinking clearing sets how many recent turns keep their thinking. Your client keeps the full history. Claude gets a warning before clearing and can save to memory first. Each clear invalidates the cache, so use `clear_at_least` to make each clear worth the write. Anthropic recommends server-side compaction for most long conversations and context editing when you need fine control over what's removed.
- **Source:** Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta header dated 2025-06-27).
- **Bears on:** Agents that read many files or pages whose raw contents aren't needed later.

#### E5. Prompt caching: put stable content first, keep it byte-identical, and watch for silent misses
- **What it says:** The cached prefix runs tools, then system, then messages; a change at one level invalidates it and everything after. Automatic caching (one top-level `cache_control`) is the recommended start; explicit breakpoints (up to 4) give control. Minimum cacheable length is 512 tokens on current models (shorter prompts silently don't cache). The 5-minute cache refreshes free on each use; use the 1-hour cache when requests come 5 to 60 minutes apart. Invalidators: any tool definition change; system prompt changes; changes to `tool_choice`, images, thinking settings, effort or speed; editing earlier messages. Pitfalls: a timestamp or per-request detail before the breakpoint means you pay a write every time and never read; fanning out parallel requests before the first one has started writing; unstable JSON key order. If both cache counters in `usage` are 0, nothing cached. Cache diagnostics (now generally available) reports where the prefix changed. Pre-warm with `max_tokens: 0`. Cached reads don't count toward input rate limits.
- **Source:** Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching (summarized fetch); Rate limits, https://platform.claude.com/docs/en/api/rate-limits (summarized fetch); release notes 23 September 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Caching is usually the biggest cost lever (G8). Design prompts so the changing part (the user's question, today's date) comes last (helper's inference from the pitfalls).

#### E6. The Batch API halves the price for anything nobody is waiting on
- **What it says:** Up to 100,000 requests or 256 MB per batch; most finish within an hour, all within 24 hours or they expire; results kept 29 days; 50 percent off, stacking with caching (cache hits best-effort, typically 30 to 98 percent). Results come back in any order, matched by a unique `custom_id`. Validation errors appear only after the batch ends, so test request shapes on the normal API first. Not supported: streaming, fast mode, fallbacks. Failed or expired requests aren't billed. Uses: evaluations, moderation, bulk analysis or summaries, bulk generation.
- **Source:** Batch processing, https://platform.claude.com/docs/en/build-with-claude/batch-processing (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Running an eval, grading a class set of responses, or processing a folder of documents overnight.

#### E7. The Files API: upload once, refer by ID, and never trust a file ID that came from a user
- **What it says:** Generally available (no beta header needed). Documents (PDF, plain text) go in `document` blocks; images in `image` blocks; data files to code execution via `container_upload`; convert .docx and .xlsx to PDF or text first. 500 MB per file, 1 TB per organization; files can't be edited; optional expiry from 1 hour to 90 days. File operations are free; file content used in a request is billed as input. Only files made by skills or code execution can be downloaded. Files belong to the workspace, not to your app's users, so keep your own mapping of which user owns which file and never accept file IDs from users.
- **Source:** Files API, https://platform.claude.com/docs/en/build-with-claude/files (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (out of beta).
- **Bears on:** Multi-user apps: a user-supplied file ID could expose another user's file.

#### E8. Citations ground answers in your documents more reliably than asking for quotes, and the quoted text is free
- **What it says:** Turn citations on per document (all or none). Plain text and PDFs are split into sentences; custom content blocks are cited as you chunked them. The API returns valid pointers to exact passages, Anthropic's tests found more relevant quotes than prompting for them, and `cited_text` doesn't count as output tokens. Citations can't be combined with structured outputs; for structured fields with citations, ask for one `field: value` line per field and parse it. Put each retrieved chunk in its own document; cache large documents; check every field has a citation.
- **Source:** Citations, https://platform.claude.com/docs/en/build-with-claude/citations (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Research or study tools that answer from a set of sources: citations make claims checkable (see also `Accuracy, invention and sources.md`).

#### E9. Task budgets tell Claude how many tokens it has for a whole agent turn so it can pace itself
- **What it says:** Beta (`task-budgets-2026-03-13`). A soft, advisory budget across one agentic turn (thinking, tool calls, results, output), with a countdown Claude can see; `max_tokens` stays the hard cap per request. Minimum 20,000 tokens; too small causes early stops or refusals; changing it invalidates the cache. Supported on Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable/Mythos 5.x; not in Claude Code, Cowork or Managed Agents (which have dollar session budgets instead).
- **Source:** Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets (summarized fetch); Features overview, "Session budgets" row (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta.
- **Bears on:** Keeping an agent's cost predictable.

### F. The Agent SDK and Managed Agents (overview)

#### F1. The Agent SDK is Claude Code as a library, with its tools, hooks, subagents, permissions, sessions and skills
- **What it says:** "Build production AI agents with Claude Code as a library." It gives the same tools, agent loop and context management that power Claude Code, in Python and TypeScript, and loads skills, commands and memory from the project's `.claude/` folder and `~/.claude/` like Claude Code. Other languages can run the CLI as a subprocess with `-p` and JSON output. Third-party products may not offer claude.ai login or rate limits for their products without approval; use API keys. Branding: "Claude Agent" or "Powered by Claude" are allowed; "Claude Code" is not.
- **Source:** Agent SDK overview, https://code.claude.com/docs/en/agent-sdk/overview (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** A project that wants an agent working in a folder of files (like a Claude Code session) inside its own program.

#### F2. Managed Agents is Anthropic's hosted agent harness: agents, environments, sessions and events, with memory, outcomes and schedules
- **What it says:** An agent (model, system prompt, tools, MCP servers, skills; versioned, created once, referenced by ID) runs in an environment (Anthropic cloud sandbox or your own) as sessions that exchange events with your app. Built in: bash, file tools, web search and fetch, MCP, persistent files and history, streaming, steering or interrupting a running agent, and caching and compaction by default. Extras listed on the features page: memory stores and dreams, multiagent orchestration and dynamic workflows, outcomes (a rubric checked by a separate grader until met), permission policies (including a server-side `auto` policy), scheduled deployments, session budgets in dollars, vaults for user credentials, webhooks, and a Console agent builder. Beta (header `managed-agents-2026-04-01`, on by default for API accounts); not ZDR or HIPAA eligible; sessions and files persist until you delete them. Pricing is tokens plus $0.08 per running session-hour (B5).
- **Source:** Claude Managed Agents overview, https://platform.claude.com/docs/en/managed-agents/overview (summarized fetch); Features overview, "Managed Agents features" (raw text read); What is Claude Managed Agents?, https://academy.claude.com/tutorials/what-is-claude-managed-agents (tutorial page text only). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy tutorial
- **Current?** Current, beta. Memory stores and dreams are in `Files, memory and organization.md`, B5; agent design is another helper's topic.
- **Bears on:** Recurring or long autonomous jobs (for example a weekly research digest) without running your own server loop.

#### F3. Scheduled deployments run a Managed Agent on a cron schedule; each run is a new session with its own budget (added after first check)
- **What it says:** Set a cron expression (minute granularity) and an IANA time zone; each trigger starts a new session, and each deployment needs at least one initial event (a user message or a defined outcome). Wall-clock matching means daylight-saving changes can skip or double a run, so avoid 1 to 3 AM local time or use UTC; runs can be delayed by up to 15 percent of the interval between runs (minimum 5 seconds, maximum 9 minutes). Up to 1,000 per organization. Pausing stops scheduled runs (manual runs still work) and missed runs aren't backfilled; archiving is permanent; some errors auto-pause. A budget caps each run separately: a $20 cap means about $20 per run, and a run can go a little past its cap. The budget can be removed and set again later. Deployments can optionally take files, GitHub, memory stores and vaults. Test with a manual run first.
- **Source:** Scheduled deployments, https://platform.claude.com/docs/en/managed-agents/scheduled-deployments (summarized fetch; details added from the checker's reading of the raw page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta.
- **Bears on:** Recurring jobs such as a weekly digest: set a per-run budget, and attach a memory store if runs should build on each other, since each run is a separate session (helper's inference).

#### F4. Session budgets are hard dollar caps that pause (not kill) a Managed Agents session (added after first check)
- **What it says:** Set when the session is created, as whole US cents in a string ("125" is $1.25), priced at public list prices (tokens, web searches, runtime); models without a public list price can't be used with a budget, and a multiagent session shares one budget. When reached, the session stops calling the model and goes idle with `stop_reason: "budget_reached"`; history and sandbox are kept, and raising the cap (strictly above the consumed list cost) resumes it. The request already in flight completes and overshooting tool calls still run and count, so a 50-cent cap can stop at 53 cents. A budget can't be added to a session created without one, or re-added once removed. Task budgets (E9) are different: advisory, in tokens, managed by the model within one loop.
- **Source:** Session budgets, https://platform.claude.com/docs/en/managed-agents/budgets (summarized fetch; details added from the checker's reading of the raw page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta.
- **Bears on:** The simplest guard against an agent running up a bill (helper's inference).

#### F5. Platform 101's first managed agent: create an agent, an environment and a session, then open the event stream before sending the first message (added after first check)
- **What it says:** Four primitives in order: agent (model, system prompt, toolset; reusable), environment (cloud or self-hosted, networking), session (one run), events (everything in and out). The example uses Anthropic's bundled agent toolset and a cloud environment with limited networking (only listed hosts reachable; use unrestricted only when the agent must reach sites you can't list). "Open the event stream before sending your kickoff message", because the stream only delivers later events. Check the idle event's stop reason (`end_turn` versus `requires_action`) before treating work as done. Event history is stored on the server, so after a dropped connection you list past events and resume. Use managed agents when a loop would run too long, do too much, or need to survive interruptions; use your own loop for full control.
- **Source:** Building your first managed agent, https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent (lesson). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Ideas current; code uses `claude-opus-5`.
- **Bears on:** The practical shape of a Managed Agents app. Extends F2.

### G. Evaluate, guard and ship

#### G1. The docs' eval page is unchanged since 31 October; the newer, more practical material is in the Academy evals course
- **What it says:** "Define success criteria and build evaluations" still covers success criteria that are specific, measurable, achievable and relevant, task-specific and automated evals, "volume over quality", and code, human and LLM grading; it still uses `claude-opus-5-5` for both generating and grading despite its own comment recommending a different grader model. It doesn't mention Fable 5.2, cost per task, CI or drift.
- **Source:** Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Unchanged; see `Testing changes (evals).md` (sections A to C) for its content and the other first-party eval guides.
- **Bears on:** Pointer only.

#### G2. Academy's "Introduction to evals": fix the prompt before upgrading the model, and keep evaluating after launch
- **What it says:** Course objectives: set an accuracy floor from the cost of one wrong answer; pick the cheapest model that clears it by cost per completed task (B3); build a small case set from your own data with expected answers; grade exact fields with code and free text with an LLM judge and rubric; fix the prompt from its failed cases before upgrading the model. After launch: run a small "smoke" eval (10 of 50 cases covering every kind of input, on a cheap model, about a minute) on every pull request, with a threshold (88 percent in the example) and a branch rule that blocks the merge if it fails; run the full suite through the Batch API whenever the prompt or model changes; grade a 1 to 5 percent sample of live traffic nightly with an LLM judge, alert only when a night falls more than two standard deviations below the recent average, and turn each judged failure into a new case. In the example, a prompt simplification dropped two rules (return null when a report gives no top risk, and quote the line the risk comes from before answering); the smoke score fell to 80 percent, and the check stopped it.
- **Source:** Introduction to evals, https://academy.claude.com/courses/introduction-to-evals (course objectives); Evals in production: CI, batch, and drift, https://academy.claude.com/courses/introduction-to-evals/evals-in-production (lesson; demo recorded August 2026). Read 9 November 2026.
- **Kind:** Academy course and lesson
- **Current?** Method current; demo models pre-5.5. The lesson "Iterate the prompt before you upgrade the model" was not read in full (only its title and the course objective); it was read in full after the first check, see G11, and the minimum-viable-eval lesson, see G10.
- **Bears on:** Any app whose prompt gets edited: keep a few cases that run before every change goes live. The idea of turning every real failure into a test case matches `Testing changes (evals).md`, A.

#### G3. Reducing hallucinations: allow "I don't know", quote first, cite, and check across runs
- **What it says:** Basic: explicitly allow Claude to say it doesn't know; for documents over 20K tokens, have it extract word-for-word quotes before the task; require a quote or source for each claim and retract claims without one. Advanced: read the summarized thinking when an answer looks wrong; run the prompt several times and compare (best-of-N); feed outputs back for checking; restrict Claude to the provided documents. The page gives sample prompts for the basic strategies (sample text) and says these reduce but don't eliminate hallucinations.
- **Source:** Reduce hallucinations, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** No model-specific notes. Overlaps with `Accuracy, invention and sources.md`.
- **Bears on:** Fact-heavy apps; pair with citations (E8).

#### G4. Consistency: use structured outputs for format, examples for style, retrieval for facts, and chains for complex tasks
- **What it says:** Strategies: structured outputs for strict JSON; precise format specification; examples of the exact output; retrieval from a fixed knowledge base; splitting complex tasks into chained prompts; setting a role in the system prompt with common scenarios. The page still lists prefilling as a strategy, then notes it isn't supported on Claude 4.6 and later.
- **Source:** Increase output consistency, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Mostly current; the prefill item is stale for current models.
- **Bears on:** With temperature gone (B9), consistency comes from prompts, examples and schemas (helper's inference).

#### G5. Prompt injection: treat outside content as data, keep it in tool results, and screen with a small model
- **What it says:** For direct jailbreaks: pre-screen user input with Haiku 5.5 and structured outputs returning a yes/no "harmful" verdict (a refusal from the screen counts as harmful); filter known patterns; state boundaries in the system prompt; throttle repeat offenders. For indirect injection (instructions hidden in emails, pages or documents Claude reads): send untrusted content only in `tool_result` blocks, never in the system prompt or plain user text; label its source; say in the system prompt that tool, document and search content is data, not commands; JSON-encode third-party strings; put your own instructions after the tool result, not inside it; least privilege and sandboxing; optionally screen tool outputs with Haiku 5.5; red-team the agent with deliberate injections; monitor.
- **Source:** Mitigate jailbreaks and prompt injections, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Haiku 5.5). Fits with the pasted-text advice in `Current models.md`, D3.
- **Bears on:** Any app that reads web pages, emails or uploaded files.

#### G6. Prompt-leak protection can hurt performance; use it "only when absolutely necessary" and try monitoring first
- **What it says:** Strategies: keep key information in the system prompt, post-process outputs to catch leaks (regex, keywords, or an LLM), leave out details Claude doesn't need, audit regularly. Leak-proofing makes the task more complex and can degrade other parts of it, so try output screening first, and if you add protections, test that quality holds. (It also mentions prefill, unsupported on current models.)
- **Source:** Reduce prompt leak, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak (summarized; quote re-fetched word for word). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Mostly current; prefill line stale.
- **Bears on:** Don't spend prompt space defending a system prompt unless there's a real reason (helper's inference).

#### G7. Rate limits: tiers, a token bucket, and spend caps that block until next month
- **What it says:** Limits are requests, input tokens and output tokens per minute per model class, refilled continuously (so short bursts can hit limits). Tiers: Evaluation, Start, Build, Scale, Custom; organizations move up automatically. Start-tier limits: Opus 5.5, Sonnet 5.5 and Haiku 5.5 at 4,000 requests, 2,000,000 input and 400,000 output tokens per minute; Fable 5.2 at 4,000 requests, 500,000 input and 100,000 output tokens per minute. Monthly spend caps: Start $500, Build $1,000, Scale $200,000; hitting the cap returns 429 with no retry time until the 1st of next month. On a 429, wait for `retry-after`; ramp traffic gradually; cache (cached reads don't count toward the input limit); batch offline work; `max_tokens` doesn't count against output limits.
- **Source:** Rate limits, https://platform.claude.com/docs/en/api/rate-limits (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (includes Fable 5.2).
- **Bears on:** Small projects rarely hit request limits; the spend cap and the workspace spend limit are the useful safety net (helper's inference).

#### G8. Cost optimization: free wins first (cache, trim, batch, audit prompts), then trade-offs (upgrade the model, tune effort, re-run failures, output caps), then combine models
- **What it says:** The page splits free wins that don't lower quality from trade-offs. Free wins, in the page's order: cache repeated context (usually the largest lever; it cut a research benchmark's bill 4.8x to 7.2x, and agent loops read a median 84 percent of input from cache); trim input (defer unused tool definitions, keep data files out of the prompt, manage context); batch work that can wait (50 percent off, including cached tokens); audit prompts against the current model (one audit made Opus 5 cheaper and more accurate). Trade-offs, in the page's order: upgrade the model and compare on cost per solved task (Opus 5.5 at default matched Fable 5.1 on SWE-bench Pro for about a fifth of the cost per solved task); lower effort; re-run failures at higher effort (low-then-high cost about 40 percent less than everything at high, same pass rate); ask for shorter answers and show elapsed time; set output caps (`max_tokens` 64,000 for agentic work; only 7 of about 18,000 turns were longer). Last, combine models: the advisor strategy (about 2.1x cost for a 1.7-point gain on one coding benchmark) and the orchestrator strategy (Opus 5.5 with Sonnet 5.5 subagents cost about a third less than one Opus 5.5 session per part at default effort and scored about the same; delegation paid off on routine work with a long cost tail). The page's "Start here" table is organized by situation instead, for example: costs too high but quality fine, try lower effort on your current model; not on the latest model, upgrade. Fable 5.2 figures: on DeepResearch Bench II it cost 4.3x Sonnet 5.5 with no measurable score gain; at low effort on SWE-bench Pro it solved 94.6 percent for $0.39 per solved task, more than Fable 5.1 at default. Measurement advice: compare cost per completed task, price the expensive tail, sweep two or three effort levels in separate sessions (changing effort mid-session breaks the cache), and repeat the baseline to measure run-to-run noise. (An earlier summary also said to hold out a test split; the checker could not confirm it.)
- **Source:** Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence (summarized fetch; last ~4K characters not read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; now includes Fable 5.2 numbers. The "Combine models" part was summarized on 31 October in `Current models.md`, E3; the ordering and the other levers are new here.
- **Bears on:** Before reaching for a bigger model or a multi-agent design, try caching, trimming and effort.

#### G9. "What a task costs on Opus 5.5": per-token price doesn't decide per-task cost; turns, cache hits and output do
- **What it says:** Each turn resends the conversation, so a model or setup that needs more turns costs more at the same price: two models "can cost very different amounts on the same task". Illustrations at list price: a 40-turn task (about 2.8M input tokens) costs about $1.62 at 90 percent cache hits versus $11.20 with no caching, and about $0.99 at 96 percent; a 60K-token output costs as much as about 6M cache-read tokens; extra thinking at high effort (about 20K tokens) costs about $0.40; a compaction at 150K pays back in about 10 turns. An illustrative Claude Code session cost about 31 percent less on Opus 5.5 than on Opus 5. An internal 44-ticket test: moving from Opus 4.8 to Opus 5.5 at low effort cut cost about 18 percent, and a prompt audit cut about 9 percent more. Advice: medium effort for well-scoped work, high only when it stalls; give the model a way to check its work (tests, builds) to cut turns; use Sonnet or Haiku for lookups and keep core edits on Opus 5.5; switch to a bigger model only after repeated failures and switch back afterward; keep sessions warm, avoid mid-session MCP or model changes, clear between unrelated tasks, compact at natural breaks; measure the same task on both models. Caveats: most figures are illustrations at list price, not bills; the benchmark is one internal test; cache lifetime differs (one hour on subscriptions, five minutes by default on API keys).
- **Source:** What a task costs on Opus 5.5, by Addy Osmani, https://claude.dev/blog/what-a-task-costs-on-opus-5-5/ (25 September 2026; quote re-fetched word for word); a long-form version by the same author on https://claude.com/blog/what-a-task-costs-on-opus-5-5 (22 September 2026); the checker confirmed the figures match. It is one post in two places, not two sources. Read 9 November 2026.
- **Kind:** Anthropic engineering post (developer blog)
- **Current?** Written for Opus 5.5 and Fable 5.1; Fable 5.2's lower price ($8/$40) postdates it. Written mainly about Claude Code sessions, but the arithmetic applies to any API agent loop.
- **Bears on:** Estimating what an agent feature will really cost: measure turns and cache hit rate, not just token price.

#### G10. Build a minimum viable eval: cases from real data, answers written first, code where possible, a judge with a rubric and an "unknown" option (added after first check)
- **What it says:** An eval has realistic inputs, expected answers and a grader. Pick the quickest reliable grader per field: code for exact values (IDs, fixed categories, null), an LLM judge for free text where different wordings can both be right, people for specialized or judgment-heavy work. Design the cases to look like production: task-specific, automatically graded, volume over polish, and edge cases in about their real share; "a set of 20 to 50 simple ones is a great start". Write expected answers yourself before any model runs. Give the judge the input, the answer and a detailed rubric in separate XML tags, but not your expected answer, so it judges from the source; return a structured verdict (explanation, then correct, incorrect or unknown). First test the judge on cases code can also grade, then hand-grade a sample before trusting it on free text, and grade with a different model from the one that wrote the answers.
- **Source:** Build a minimum viable eval, https://academy.claude.com/courses/introduction-to-evals/build-a-minimum-viable-eval (lesson; demo recorded August 2026 on Haiku 4.5, Sonnet 5, Opus 5). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Method current; demo models pre-5.5. Overlaps with `Testing changes (evals).md`, A and B (the "Unknown" option and calibration are there); new here is the step-by-step build with a structured verdict schema.
- **Bears on:** The smallest eval worth building for any app.

#### G11. Iterate the prompt before upgrading the model: read failures by kind, fix what the prompt left out, rerun everything twice (added after first check)
- **What it says:** (Worked example with a fictional company, Meridian, recorded August 2026; the lesson says results will differ on newer models.) A low score doesn't say whether the model or the prompt is at fault, and a bigger model raises the price of every later request, so check the prompt first. Sort failures by input type and field: in the example, five of Haiku 4.5's eight failures were reports with no risk section, where it invented a risk, because the prompt allowed null but never said when. Fixes chosen from five standard ones (let it say it doesn't know; quote before answering; cite and retract; add a verification pass; restrict to the document): the team added when-to-return-null and quote-first lines, which lifted Haiku 4.5 from 84 to 100 percent in that sample run, making it the cheapest model that cleared the 90 percent floor. Code must then parse only the part after the quote. Check every column, not just the one you fixed, and run each setup two or more times, since one run can differ from the next. "Upgrade to a bigger model only once prompt changes stop moving the score."
- **Source:** Iterate the prompt before you upgrade the model, https://academy.claude.com/courses/introduction-to-evals/iterate-the-prompt-before-you-upgrade-the-model (lesson; demo recorded August 2026). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Method current; demo models pre-5.5. The five fixes match G3.
- **Bears on:** Before paying for Opus or Fable, see whether a missing instruction explains the failures.

#### G12. "Automating eval design and hillclimbing with Claude": let Claude build and climb evals, but guard against fooling yourself (added after first check)
- **What it says:** A good eval mirrors production, scores higher with stronger models and more effort, leaves headroom below 100 percent, and has low run-to-run noise. The Claude API skill's `build-eval` command gathers inputs in priority order (production transcripts, bug reports, hand-written, then synthetic), has you approve them, proposes a grader (code when outputs are constrained, a rubric judge otherwise; the judge should not be the model under test), warns when the baseline is already around 95 percent or more, and runs a baseline with confidence intervals. `hillclimb` splits cases into train and test, proposes one change per round, and keeps it only if both improve. Results reported: on the 30 search tickets of a 44-ticket support benchmark, decision accuracy with the same prompt was 88.9 percent for Sonnet 5 at low effort and 87.8 percent for Opus 5.5 at low effort (1.9 cents per ticket); after an improved prompt, Sonnet 5 at low effort reached 98.9 percent at about 1 cent per ticket, versus 74.4 percent at 4.6 cents for the Opus 4.8 baseline at high effort (on 14 held-out tickets, 90.5 versus 78.6 percent at about a fifth of the cost). The claude-api skill's own eval rose from 66.1 to 87.9 percent, partly by fixing flawed graders. Guardrails: watch for train gains with flat test scores; never paste failing transcripts into prompts or let the model see reference answers; a task that fails every run, however many repeats, is a common sign of an impossible or ambiguous task (or a grader problem); don't act on gains within noise; read sampled transcripts. The subtitle's aim: designing evals and climbing them "without fooling yourself".
- **Source:** Automating eval design and hillclimbing with Claude, by Lance Martin, https://claude.dev/blog/automating-eval-design-and-hillclimbing/ (28 September 2026; quote re-fetched word for word; benchmark details corrected from the checker's reading). Read 9 November 2026.
- **Kind:** Anthropic engineering post (developer blog)
- **Current?** September 2026; experiments on Opus 4.8, Opus 5.5 and Sonnet 5. The skill's eval guides are summarized in `Testing changes (evals).md`, F; the measured results and the train/test hillclimb rule are new here.
- **Bears on:** Improving a prompt or skill in rounds without overfitting to the test cases.

### H. Courses, cookbook and release notes

#### H1. Claude Platform 101 (beginner, 14 lessons) is the shortest tour of the whole platform, but parts of it predate the current models
- **What it says:** Lessons: what the platform is; first API call; choosing a model (B3); the agent loop (send with tools, run the requested tool, send the result back, stop on `end_turn`; you own the loop and the tools while Claude owns the reasoning, and Managed Agents can run the loop for you); tool use; thinking; built-in tools (web search, code execution, web fetch); skills; MCP; context management (E2); managed agents and building a first one; building with Claude Code (including reviewing the code an agent writes); a quiz. 13 of the lessons have videos.
- **Source:** Claude Platform 101, https://academy.claude.com/courses/claude-platform-101 (course page); lessons "Choosing the right model", "The agent loop explained", "Context management" (read in full). Read 9 November 2026.
- **Kind:** Academy course
- **Current?** Partly dated: its model lesson says videos were recorded on Opus 4.7 and Sonnet 4.6, still calls Fable 5.1, Sonnet 5 and Haiku 4.5 current, and doesn't mention Fable 5.2; the compaction code uses an older header.
- **Bears on:** A good first course; check model names and beta headers against the docs.

#### H2. Building with the Claude API (intermediate, 75 lessons) is the broadest course, but some lessons teach things current models reject
- **What it says:** Sections: accessing the API (keys, requests, multi-turn, system prompts, temperature, streaming, structured data); prompt evaluation (eval workflow, generating test datasets, model-based and code-based grading); prompt engineering (clear and direct, specific, XML tags, examples); tool use (schemas, message blocks, multi-turn with tools, multiple tools, fine-grained tool calling, text editor, web search); RAG (chunking, embeddings, BM25, multi-index pipelines); features (extended thinking, images, PDFs, citations, prompt caching, code execution and Files API); MCP (servers, clients, inspector, resources, prompts); Claude Code and computer use; agents and workflows (parallelization, chaining, routing, workflows vs agents); final assessment. The "Temperature" lesson teaches setting temperature from 0 to 1 by task type, which current models and the new API version reject (B9).
- **Source:** Building with the Claude API, https://academy.claude.com/courses/building-with-the-claude-api (course outline); lessons "Temperature" and "Workflows vs agents" (read in full). Read 9 November 2026.
- **Kind:** Academy course
- **Current?** Mixed. Only two lessons were read in full; others may also carry older patterns (for example "extended thinking" with budgets, now replaced by adaptive thinking on current models).
- **Bears on:** Use it for concepts (evals, RAG, MCP, workflows); take parameters from the current docs.

#### H3. Tool use with the Messages API (intermediate, 10 lessons) is built on measured before-and-after examples
- **What it says:** Lessons: creating tools Claude picks (D3); strict tool use; parallel tool calling; streaming tool calls (show the chosen tool as soon as its name arrives); code execution with the Files API; web search limited to chosen sites; computer use; cutting the cost of tool-heavy workflows (D9); quiz; next steps. Each lesson follows one fictional company and measures the change with an eval.
- **Source:** Tool use with the Messages API, https://academy.claude.com/courses/tool-use-with-the-messages-api (course page and two lessons read in full). Read 9 November 2026.
- **Kind:** Academy course
- **Current?** Demos recorded September 2026 on Sonnet 5; the lessons warn results may differ on newer models.
- **Bears on:** The best first-party course for making an app's tools reliable and cheap.

#### H4. The Claude Cookbook is organized by pattern, with newest entries in November 2026
- **What it says:** Filters: Agent Patterns, Evals, Claude Managed Agents, Observability, Cybersecurity, Tools, Multimodal, Skills, Responses, Thinking, RAG and Retrieval, Integrations, Fine-Tuning, Claude Agent SDK. Notable entries: Latency Optimization (November 2026), Dreaming with a dynamic workflow (November 2026), multi-agent teams under latency pressure and budgets (September 2026), Cost Optimization (August 2026), Outcomes: agents that verify their own work (May 2026), Managed Agents prompt versioning and rollback (April 2026), Context engineering: memory, compaction, and tool clearing (March 2026), programmatic tool calling and tool search (November 2025), contextual retrieval for RAG (September 2024), basic workflows, orchestrator-workers and evaluator-optimizer (December 2024). Entries range back to 2023. The GitHub README adds a `cost_optimization/` checklist measuring pass rate and cost per task.
- **Source:** Claude Cookbook, https://platform.claude.com/cookbook (summarized fetch); anthropics/claude-cookbooks, https://github.com/anthropics/claude-cookbooks (README, summarized fetch). Read 9 November 2026.
- **Kind:** Anthropic docs (cookbook); Anthropic GitHub
- **Current?** Each recipe has its own date; check it, because older recipes use older models and features (helper's inference).
- **Bears on:** Working code to start from for a given pattern.

#### H5. Release notes since September 2026: five model launches, many betas, and a new API version
- **What it says:** Models: Fable 5.1 and Mythos 5.1 (1 September), Opus 5.5 (22 September), Sonnet 5.5 (28 September), Haiku 5.5 (7 October), Fable 5.2 and Mythos 5.2 (9 November). API: compaction on demand beta (14 September), inline tools in mid-conversation system messages (22 September), cache diagnostics GA (23 September), refusal billing resumed for some categories (24 September), Models API capability fields (1 to 15 October), API version 2026-10-21 with breaking changes and Apache-licensed SDKs (21 October), request size limit raised from 32 MB to 128 MB (28 October), message threads beta (2 November). Platform: fast mode GA for Opus 5.5 (15 October), Claude on Google Cloud (Anthropic managed) (22 October), user profiles and organization webhooks (20 October), usage and cost analytics API (29 October), IP allowlisting (5 November), text watermarks on more models (3 November), monthly API credits included with Max, Ultra and Team plans (7 October). Managed Agents: `auto` permission policy (10 September), dynamic workflows beta (9 October), web domain controls (7 and 20 October). Deprecations: Sonnet 4.5 retires 30 November 2026; fast mode for Opus 4.8 ends the same day.
- **Source:** Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview (summarized fetch of entries from 1 September 2026 on). Read 9 November 2026.
- **Kind:** Anthropic docs (release notes)
- **Current?** Current to 9 November 2026.
- **Bears on:** Check release notes before relying on a tutorial; features move from beta to GA and parameters disappear within weeks.

## Changes since the 31 October research

- **New top model.** Claude Fable 5.2 and Mythos 5.2 launched 9 November 2026 at $8/$40 per million tokens (Fable 5.1 was $10/$50). Fable 5.1 is now listed as legacy. The models overview, intro and choosing-a-model pages now say to move to Fable 5.2 (not 5.1) when Opus 5.5 at higher effort falls short. `Current models.md` (F1, F2, and its Fable 5.1 sections) describes Fable 5.1 as the top model; that is now out of date (B1, B6).
- **One Fable 5.1 tip no longer works on Fable 5.2.** "Answer directly without deliberating"-style lines don't stop Fable 5.2 from thinking at medium and above; lower the effort instead (B6). `Current models.md`, B5, cites a similar line for Opus 5.5, which is unaffected.
- **New Fable 5.2 behaviors** to know: early stopping at low and medium effort, close following of style rules, self-review with subagents at xhigh and max effort, and stale "never" rules piling up caution (B6, B7).
- **API version 2026-10-21** (21 October) removed `temperature`, `top_p` and `top_k`; the earlier research doesn't mention it (B9).
- **Message threads beta** (2 November) and **cost and usage analytics API** (29 October) are new since the earlier research (C1, H5).
- **The cost-optimization page's full list of levers was read this time, and it now has Fable 5.2 figures** (G8). The 31 October reading covered mainly the "Combine models" section and skipped the last ~11 KB, so the lever list may be newly read rather than newly added.
- **Rate limits** now list Fable 5.2 with lower Start-tier token limits than Opus 5.5 (G7).

## Where sources disagree

- **Which model to start with.** The docs say most workloads start with Claude Opus 5.5 and offer efficiency-first (Haiku 5.5) as a second option (B2). Academy's Platform 101 and evals course say to run the eval from Haiku upward and stop at the cheapest model that passes (B3). The pricing page's own cost tips say Haiku for simple tasks, Sonnet for most production work and Opus for the most complex. All agree the final choice should come from an eval on your own data.
- **Temperature.** The Academy "Temperature" lesson (in Building with the Claude API and its cloud copies) teaches setting temperature between 0 and 1 by task (the same lesson title appears in the Bedrock and Google Cloud courses). The current docs say a non-default value returns a 400 error on Claude 4.7 and later models, and with API version 2026-10-21 any value does (B9, H2).
- **Prefill.** The "Increase output consistency" and "Reduce prompt leak" pages still list prefilling as a technique while noting it isn't supported from Claude 4.6 on; the Messages API page says it returns a 400 error (B9, G4, G6).
- **Which compaction to use.** The context windows page calls server-side compaction the primary strategy; the compaction page says to use on-demand compaction wherever available; Platform 101's code uses an older threshold-compaction header on Opus 5 (E1 to E3). These may be compatible, since both are server-side (helper's inference), but they point to different features.
- **Fable for deep research.** The selection matrix lists Fable 5.2 for multistep deep research, but the cost page reports that on DeepResearch Bench II Fable 5.2 cost 4.3x Sonnet 5.5 with no measurable score gain (B2, G8). The cost page's own advice: "On research tasks, measure the model you ship."
- **Grader model on the eval page.** Still says to grade with a different model while its examples use Opus 5.5 for both (G1; already noted in `Testing changes (evals).md`).

## What first-party sources don't cover

- **Fable 5.2 in Academy.** No Academy course or tutorial mentions Fable 5.2 yet (it launched today); Platform 101 still calls Fable 5.1, Sonnet 5 and Haiku 4.5 current. Searched with the Academy list tool (product api).
- **A docs-side rule for choosing between the Agent SDK and Managed Agents.** The only side-by-side table is on the Agent SDK page (code.claude.com); the Managed Agents overview compares itself only with the Messages API. (After the first check: the use-case guides overview gives a short three-way framing; see A6.) Searched the intro, Messages API, tool use overview and Managed Agents overview.
- **How tier upgrades work in numbers.** The rate limits page names the tiers and spend caps but gives no deposit thresholds for moving up (summarized fetch).
- **Budget advice for students or very small projects.** Beyond "new users receive a small amount of free credits" and spend limits, no first-party page addresses hobby or school-scale budgets.
- **The MCP tunnels page** was not read in full (the "Iterate the prompt before you upgrade the model" lesson was read after the first check, see G11); nor were most of the 75 lessons in Building with the Claude API.
- **The full release notes page** (over 100,000 characters) was read only from 1 September 2026 onward.
- **Cookbook folder contents on GitHub.** Many folders (for example `managed_agents`, `patterns/agents`, `fable_5_fallback_billing`) are listed without descriptions in the README.

## Sources

- Intro to Claude, https://platform.claude.com/docs/en/intro (live doc, read 9 November 2026)
- Models overview, https://platform.claude.com/docs/en/models/overview (live doc, read 9 November 2026)
- Choosing the right model, https://platform.claude.com/docs/en/about-claude/models/choosing-a-model (live doc, read 9 November 2026)
- Pricing, https://platform.claude.com/docs/en/about-claude/pricing (live doc, read 9 November 2026)
- Migration guides, https://platform.claude.com/docs/en/about-claude/models/migration-guide (live doc, read 9 November 2026)
- Model deprecations, https://platform.claude.com/docs/en/about-claude/model-deprecations (live doc, read 9 November 2026, after the checker's review)
- Fast mode, https://platform.claude.com/docs/en/build-with-claude/fast-mode (live doc, read 9 November 2026, after the checker's review)
- Glossary, https://platform.claude.com/docs/en/about-claude/glossary (live doc, read 9 November 2026, added after first check)
- Use case guides overview, https://platform.claude.com/docs/en/about-claude/use-case-guides/overview (live doc, read 9 November 2026, added after first check)
- Stop reasons and fallback, https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons (live doc, read 9 November 2026, added after first check)
- Thinking, https://platform.claude.com/docs/en/build-with-claude/thinking (live doc, read 9 November 2026, added after first check)
- PDF support, https://platform.claude.com/docs/en/build-with-claude/pdf-support (live doc, read 9 November 2026, added after first check)
- Token counting, https://platform.claude.com/docs/en/build-with-claude/token-counting (live doc, read 9 November 2026, added after first check)
- Multilingual support, https://platform.claude.com/docs/en/build-with-claude/multilingual-support (live doc, read 9 November 2026, added after first check)
- Web fetch tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool (live doc, read 9 November 2026, added after first check)
- Agent Skills quickstart, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart (live doc, read 9 November 2026, added after first check)
- Skills in the API (skills guide), https://platform.claude.com/docs/en/build-with-claude/skills-guide (live doc, read 9 November 2026, added after first check)
- Scheduled deployments, https://platform.claude.com/docs/en/managed-agents/scheduled-deployments (live doc, read 9 November 2026, added after first check)
- Session budgets, https://platform.claude.com/docs/en/managed-agents/budgets (live doc, read 9 November 2026, added after first check)
- Automating eval design and hillclimbing with Claude, https://claude.dev/blog/automating-eval-design-and-hillclimbing/ (Lance Martin, 28 September 2026, read 9 November 2026, added after first check)
- Build a minimum viable eval (lesson), https://academy.claude.com/courses/introduction-to-evals/build-a-minimum-viable-eval (August 2026 demo, read 9 November 2026, added after first check)
- Iterate the prompt before you upgrade the model (lesson), https://academy.claude.com/courses/introduction-to-evals/iterate-the-prompt-before-you-upgrade-the-model (August 2026 demo, read 9 November 2026, added after first check)
- What is thinking? (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/what-is-thinking (read 9 November 2026, added after first check)
- Built-in tools (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/built-in-tools (read 9 November 2026, added after first check)
- Skills (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/skills (read 9 November 2026, added after first check)
- MCP (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/mcp (read 9 November 2026, added after first check)
- Building your first managed agent (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent (read 9 November 2026, added after first check)
- What's new in Claude Fable 5.2, https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2 (live doc, launch day, read 9 November 2026)
- Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (live doc, read 9 November 2026)
- Effort, https://platform.claude.com/docs/en/build-with-claude/effort (live doc, read 9 November 2026)
- Migrating to API version 2026-10-21, https://platform.claude.com/docs/en/api/migration-2026-10-21 (live doc, read 9 November 2026)
- Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview (entries 1 September to 9 November 2026, read 9 November 2026)
- Docs index, https://platform.claude.com/llms.txt (read 9 November 2026)
- Features overview, https://platform.claude.com/docs/en/build-with-claude/overview (live doc, read 9 November 2026)
- Using the Messages API, https://platform.claude.com/docs/en/build-with-claude/working-with-messages (live doc, read 9 November 2026)
- Message threads, https://platform.claude.com/docs/en/build-with-claude/message-threads (live doc, read 9 November 2026)
- Streaming Messages, https://platform.claude.com/docs/en/build-with-claude/streaming (live doc, read 9 November 2026)
- Vision, https://platform.claude.com/docs/en/build-with-claude/vision (live doc, read 9 November 2026)
- Tool use with Claude (overview), https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (live doc, read 9 November 2026)
- How tool use works, https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works (live doc, read 9 November 2026)
- Define tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (live doc, read 9 November 2026)
- Structured outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs (live doc, read 9 November 2026)
- Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (live doc, read 9 November 2026)
- Code execution tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool (live doc, read 9 November 2026)
- Computer use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool (live doc, read 9 November 2026)
- Tool search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool (live doc, read 9 November 2026)
- Advisor tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool (live doc, read 9 November 2026)
- MCP connector, https://platform.claude.com/docs/en/agents-and-tools/mcp-connector (live doc, read 9 November 2026)
- Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows (live doc, read 9 November 2026)
- Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction (live doc, read 9 November 2026)
- Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing (live doc, read 9 November 2026)
- Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching (live doc, read 9 November 2026)
- Batch processing, https://platform.claude.com/docs/en/build-with-claude/batch-processing (live doc, read 9 November 2026)
- Files API, https://platform.claude.com/docs/en/build-with-claude/files (live doc, read 9 November 2026)
- Citations, https://platform.claude.com/docs/en/build-with-claude/citations (live doc, read 9 November 2026)
- Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets (live doc, read 9 November 2026)
- Claude Managed Agents overview, https://platform.claude.com/docs/en/managed-agents/overview (live doc, read 9 November 2026)
- Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (live doc, read 9 November 2026)
- Reduce hallucinations, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations (live doc, read 9 November 2026)
- Increase output consistency, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency (live doc, read 9 November 2026)
- Mitigate jailbreaks and prompt injections, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks (live doc, read 9 November 2026)
- Reduce prompt leak, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak (live doc, read 9 November 2026)
- Rate limits, https://platform.claude.com/docs/en/api/rate-limits (live doc, read 9 November 2026)
- Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence (live doc, read 9 November 2026; last ~4K characters not read)
- Claude Cookbook, https://platform.claude.com/cookbook (read 9 November 2026)
- Agent SDK overview, https://code.claude.com/docs/en/agent-sdk/overview (live doc, read 9 November 2026)
- What a task costs on Opus 5.5 (claude.dev), https://claude.dev/blog/what-a-task-costs-on-opus-5-5/ (25 September 2026, read 9 November 2026)
- What a task costs on Opus 5.5 (claude.com), https://claude.com/blog/what-a-task-costs-on-opus-5-5 (22 September 2026, read 9 November 2026)
- claude.dev home page, https://claude.dev (read 9 November 2026; used only to find the article)
- Claude resources, https://claude.com/resources (read 9 November 2026; no Platform-specific guides or courses listed, only articles and webinars)
- anthropics/claude-cookbooks README, https://github.com/anthropics/claude-cookbooks (read 9 November 2026)
- Claude Platform 101, https://academy.claude.com/courses/claude-platform-101 (course page, read 9 November 2026)
- Choosing the right model (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model (read 9 November 2026)
- The agent loop explained (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/the-agent-loop-explained (read 9 November 2026)
- Context management (Platform 101 lesson), https://academy.claude.com/courses/claude-platform-101/context-management (read 9 November 2026)
- Building with the Claude API, https://academy.claude.com/courses/building-with-the-claude-api (course outline, read 9 November 2026)
- Temperature (lesson), https://academy.claude.com/courses/building-with-the-claude-api/temperature (read 9 November 2026)
- Workflows vs agents (lesson), https://academy.claude.com/courses/building-with-the-claude-api/workflows-vs-agents (read 9 November 2026)
- Tool use with the Messages API, https://academy.claude.com/courses/tool-use-with-the-messages-api (course page, read 9 November 2026)
- Creating tools that Claude picks (lesson), https://academy.claude.com/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks (September 2026 demo, read 9 November 2026)
- Cut the cost of tool-heavy workflows (lesson), https://academy.claude.com/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows (September 2026 demo, read 9 November 2026)
- Introduction to evals, https://academy.claude.com/courses/introduction-to-evals (course page, read 9 November 2026)
- When to use what model (lesson), https://academy.claude.com/courses/introduction-to-evals/when-to-use-what-model (August 2026 demo, read 9 November 2026)
- Evals in production: CI, batch, and drift (lesson), https://academy.claude.com/courses/introduction-to-evals/evals-in-production (August 2026 demo, read 9 November 2026)
- Introduction to Model Context Protocol, https://academy.claude.com/courses/introduction-to-model-context-protocol (course page, read 9 November 2026)
- Introducing MCP (lesson), https://academy.claude.com/courses/introduction-to-model-context-protocol/introducing-mcp (read 9 November 2026)
- Model Context Protocol: Advanced topics, https://academy.claude.com/courses/model-context-protocol-advanced-topics (course page, read 9 November 2026)
- Sampling (lesson), https://academy.claude.com/courses/model-context-protocol-advanced-topics/sampling (read 9 November 2026)
- One request, a workflow, or an agent (tutorial), https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent (undated, read 9 November 2026)
- Write a prompt your app can ship (tutorial), https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship (undated, read 9 November 2026)
- What is Claude Managed Agents? (tutorial), https://academy.claude.com/tutorials/what-is-claude-managed-agents (undated, page text only, read 9 November 2026)
