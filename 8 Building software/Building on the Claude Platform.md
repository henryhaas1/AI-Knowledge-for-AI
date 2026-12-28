# Building on the Claude Platform (API)

A guided map of platform.claude.com for someone building their own app or tool with Claude: how to start, how to pick a model, what each building block (Messages API, tools, caching, batches, files, citations, context management, MCP, the Agent SDK, Managed Agents) is for, and how to test, guard, and pay for what you ship. It gives the main advice and pitfalls for each area, not API reference detail. It matters for any project where Claude runs inside something you build (a study app, a class web tool, a data-analysis script, a personal agent), because the platform's choices (which model, how much to build, what to cache, how to test) decide whether the thing works, how much it costs, and whether it keeps working when models change. It is research, not rules.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Notes on reading this file:
- Claude Fable 5.2 launched on 9 November 2026, the day this was researched. Several pages changed that day; anything about Fable 5.2 is first-day material.
- Most platform.claude.com pages are undated "live docs". Their code examples use `claude-opus-5-5`, which places them in the current generation.
- Thinking, effort, model-specific prompting, the memory tool, Managed Agents memory and evals are already covered in `Current models.md`, `Testing changes (evals).md` and `Files, memory and organization.md` (B4, B5). This file points to them instead of repeating them. Agent design (subagents, orchestration patterns) is another helper's topic.
- Academy items marked "lesson" were read in full through the Academy tool. Docs pages were read through a summarizing fetch unless the note says the raw text was read; exact quotes were re-checked word for word.

## In short

As of 2026-12-28.

1. **Build the smallest thing that works.** Write down what a good result looks like, then try one well-made request. Move up to fixed steps, and only then to an agent that chooses its own steps, when a test shows the simpler version falls short. (A3, A1)
2. **Start with Opus 5.6 if you're not sure which model to use.** Haiku 5.5 suits simple jobs done thousands of times, Sonnet 5.6 small and clearly defined ones, and Fable 5.2 the few that Opus can't manage. If you want better or cheaper answers, change the effort level before you change the model. (B10, A8)
3. **Let a small test of your own decide.** Decide how often the answer must be right, run 20 to 50 real examples, and pick the cheapest setup that passes. When it fails, fix the prompt first, then raise the effort, then pay for a bigger model. (B3, G10, G11)
4. **Expect to pay from the first request, and turn on caching before any other way to save.** New accounts get no free credits and the smallest purchase is $5, though Max, Ultra and Team plans come with monthly API credits you can claim. Caching makes the repeated part of a conversation much cheaper, if that part stays exactly the same. The usual five minutes count from when the last request started, so consider the one-hour version when people often pause for longer than that but come back within the hour. (B11, G8, E5, E12)
5. **Keep keys out of anything people can open.** Never put one in a web page, a phone app or shared code. On a server, use sign-in tokens that expire, and delete the old key once you switch. (A2, I4, I6)
6. **Only add to a conversation; don't rewrite its earlier parts.** On the newest models, changing them can cause an error, or pass with no error and leave Claude working from reasoning that no longer fits. Changing models can quietly lose that reasoning. The exception is a secret that has to come out. (C2, C12, C13, C27)
7. **Check why Claude stopped before you use the answer.** A refusal arrives looking like a success, a long answer can be cut off, and a reply that should fit a set format can now, rarely, fail to. The same goes for streamed replies and batches. Take a refused turn out of the conversation, or the next requests to that model get refused too. You can have a refused request retried on another model, but some refusals still come through. (C3, C20, C24, C25, C33, C34, D16, E17)
8. **Plan for requests that fail.** Anthropic's SDKs retry most temporary errors twice, but not one that arrives partway through a streamed reply, so catch that yourself. Stream long replies, and raise traffic gradually, because a sudden jump can be turned away even under your limits. (C21, C22, C23)
9. **Treat web pages, emails and files as information, not orders, and put the limits in your code.** Anything that spends money, sends or deletes should need a person's approval that your own program checks, because Claude can be fooled by planted text. When Claude uses a browser, your program can't tell a purchase from any other click, so also limit at the network which sites it can reach. (G5, D21, D27, D39, D40, A13)
10. **Before moving an app to Opus 5.6 or Sonnet 5.6, go through what breaks.** Both now refuse edits to earlier messages by default. Opus 5.6 also needs 30-day data retention unless your organization is exempt, and Sonnet 5.6 no longer lets you turn thinking off. Then run your tests again at several effort levels. (B12, B8)

## Contents

- A. The map: what the platform is, and how much to build
- B. Choosing a model, pricing, and moving between models
- C. The Messages API itself
- D. Tools (your own, Anthropic's, and MCP)
- E. Context, caching, batches, files and citations
- F. The Agent SDK and Managed Agents (overview)
- G. Evaluate, guard and ship
- H. Courses, cookbook and release notes
- I. Clouds, sign-in, data rules and billing
- Added on 28 December 2026: A8 to A13, B10 to B12, C12 to C34, D16 to D43, E10 to E18, F6 to F26, G13 to G16, H6 to H8 and all of I
- Added after the first check: A6, A7 (in A); C7 to C11 (in C); D13 to D15 (in D); F3 to F5 (in F); G10 to G12 (in G)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. The map: what the platform is, and how much to build

#### A1. There are four ways to run Claude in your own software, and they differ in who runs the agent loop
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agent-sdk, managed-agents, harness
- **What it says:** The platform docs name two ways to build: the Messages API (direct prompting, for custom agent loops and fine control) and Claude Managed Agents (a pre-built agent harness that Anthropic hosts, for long-running and asynchronous work). The Agent SDK page adds two more and gives the clearest comparison. The Client SDK calls the API directly and you write the tool loop yourself (or let the SDK's tool runner, in beta, do it). The Agent SDK is a Python or TypeScript library that runs Claude Code's own agent loop, built-in tools, permissions, sessions and hooks inside a process you operate. The Claude Code CLI is for interactive work in a terminal. Managed Agents runs the loop for you in an Anthropic cloud sandbox or your own self-hosted sandbox.
- **Source:** Intro to Claude, https://platform.claude.com/docs/en/intro (raw text read); Agent SDK overview, https://code.claude.com/docs/en/agent-sdk/overview, "Compare the Agent SDK to other Claude tools" (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (the intro labels all four current models, including Fable 5.2, "New"). **28 December 2026:** All four are still offered; Managed Agents can now also be hosted entirely by you, or run by AWS on Bedrock (F11).
- **Find on page:** "let the client SDK’s beta tool runner drive it"; "Run your own agent loop on the Messages API"
- **Bears on:** The first decision in any build. A one-off script or small app uses the Messages API; something that should act like Claude Code inside your program uses the Agent SDK; something that runs for hours on its own, on a schedule, uses Managed Agents (helper's inference from the table).

#### A2. The recommended path for a new developer is five steps, and step two is about keeping the API key safe
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, security, learning-with-ai | see: I4
- **What it says:** Make a first API call with an SDK; secure your credentials (set an expiry on the key, keep it out of source control, client-side code and prompts, and check whether Workload Identity Federation can replace a static key); learn the Messages API (multi-turn, system prompts, stop reasons); choose a model; then browse the features overview. The Console has a browser playground, and the Claude Cookbook has notebooks.
- **Source:** Intro to Claude, "Recommended path for new developers" (the Console and Cookbook sentence is from its "Develop with Claude" section). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The start page has been rewritten and no longer shows these five steps; it now says to use an API key only where a command-line sign-in or short-lived tokens won't work (I4). Keeping keys out of code still holds.
- **Bears on:** A student project that puts an API key in a web page's JavaScript would break the second step: the key must stay on a server (helper's inference).

#### A3. Decide how much to build before building: one request, then a workflow, then an agent, moving up only when a test says so
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: agents, harness, api, evals
- **What it says:** A single request (one call, one answer, possibly carrying looked-up help articles and a few good examples) is usually enough. Move to a workflow (your code runs fixed steps, for example "classify the ticket, then answer with the prompt for that kind") when you can write the steps down in advance and a single request keeps trading one fix for another. Move to an agent (Claude picks each next step and tool) only when the steps can't be listed ahead of time. Before choosing an agent, answer three questions: is the better result worth more cost and waiting, does Claude do this kind of task well, and can a wrong step be caught and undone? If any answer is no, stay simpler. Write down what a good result looks like first, and test the simplest option against it. The page's rule: move up "only when a test shows the simpler one falls short". The older "Workflows vs agents" lesson says the same: workflows are more accurate, easier to test and more predictable; agents complete tasks less reliably; "always focus on implementing workflows where possible".
- **Source:** One request, a workflow, or an agent, https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent (undated tutorial); Workflows vs agents, https://academy.claude.com/courses/building-with-the-claude-api/workflows-vs-agents (lesson, undated). Read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** The tutorial is new-style and model-neutral. The lesson is older but agrees. **28 December 2026:** The tutorial still gives the same three options, the same three questions and the same rule for moving up; the older lesson's course is retiring (H7).
- **Bears on:** Any app idea. Most school or personal tools should start as one well-built request plus an eval, not an agent (helper's inference).

#### A4. A prompt your app sends straight to users needs three parts: context, output format and constraints
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, api
- **What it says:** When an app sends Claude's reply to a user unchecked, the prompt must say where the reply goes and who reads it (context, stated as facts), what it looks like (format, for example no Markdown in a text message), and what it must leave out (constraints, with the reason where Claude couldn't guess it). The worked example: a one-line "write a reminder" prompt produced Markdown symbols in a text message, tips about the visit that should come from the dentist, a private treatment name on a lock screen, and unfilled blanks such as [phone number]. The test: picture a colleague who has never seen the app and answer every question they would ask. Read replies as raw text, with several inputs, because a prompt that works for one input can fail for another. "What you get back depends mostly on what you put in."
- **Source:** Write a prompt your app can ship, https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship (undated tutorial). Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Model-neutral; current style.
- **Bears on:** Any app that shows Claude's output without a human check. Give missing facts before rewording; check the raw output.

#### A5. The features overview is the platform's map, and the Models API tells your code what each model supports
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api
- **What it says:** The features overview groups everything into platform features (tools, caching, batches, files, citations, effort, fast mode, structured outputs, thinking, task budgets, session budgets (a hard dollar limit on one session) and more), Messages API features (bash, code execution, context editing, memory tool, streaming, message threads, on-demand compaction, strict tool use, text editor) and Managed Agents features (agent configurations, cloud sandboxes, dreams, memory stores, multiagent orchestration, outcomes, permission policies, scheduled deployments, vaults, webhooks). The Models API returns each model's `max_input_tokens`, `max_tokens` and a `capabilities` object (for example whether thinking can be turned off, and whether web search and code execution are accepted), plus a `line` field (such as `opus`). The docs say to read `line` rather than guess it from the model ID.
- **Source:** Features overview, https://platform.claude.com/docs/en/build-with-claude/overview (raw text read); Models overview, https://platform.claude.com/docs/en/models/overview, "Using the Models API" (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The `line`, `disabled`, `server_tools` and `between_tools` fields were added 1 to 15 October 2026 (release notes). **28 December 2026:** The overview is still the map and has gained entries such as thinking titles; the Models API now also reports whether a model supports async tools.
- **Find on page:** "Read line instead of inferring it from the model’s id"
- **Bears on:** Code that should keep working when models change can ask the Models API instead of hard-coding what each model can do (helper's inference).

#### A6. The use-case guides offer five worked builds, and the overview frames the build choice by how much you hand to Anthropic (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, customer-service
- **What it says:** Guides: ticket routing, a customer support agent, content moderation, legal summarization, and a commerce agent built from an open-source blueprint that runs on the Messages API, the Agent SDK and Managed Agents. The overview contrasts three build paths by how much is offloaded: the Messages API (you run the agent loop and the tools), the Agent SDK (the loop and tools run in a process you operate), and Managed Agents (Anthropic hosts the loop, tools and runtime). The overview itself names no models; the individual guides' structure wasn't checked.
- **Source:** Use case guides overview, https://platform.claude.com/docs/en/about-claude/use-case-guides/overview (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Undated. The commerce guide probably relates to the September 2026 commerce-agent article on claude.com/resources (helper's inference; not re-opened). **28 December 2026:** The five guides are the same; they have now been read, and what they advise is in A8 to A13.
- **Find on page:** "from an open-source blueprint that runs on the Messages API"
- **Bears on:** A docs-side version of the A1 comparison. The individual guides are worked examples to copy the shape of, for a similar app (helper's inference).

#### A7. The glossary is short and partly behind the current docs (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, fine-tuning, tokens
- **What it says:** Thirteen terms: context window, fine-tuning, HHH, latency, LLM, MCP, MCP connector, pretraining, RAG, RLHF, temperature, TTFT (time to first token), tokens. It has no entries for adaptive thinking, effort, compaction, harness or agent. It says the API doesn't currently offer fine-tuning and to ask your Anthropic contact if interested. Its tokens entry says Claude 4.7 and later use a newer tokenizer that makes about 30 percent more tokens for the same text than earlier models, on which a token is about 3.5 English characters.
- **Source:** Glossary, https://platform.claude.com/docs/en/about-claude/glossary (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Partly stale: its temperature entry has no note that current models reject the parameter (B9). **28 December 2026:** Still the same thirteen terms and still no note about temperature; another Anthropic page describes fine-tuning, which the glossary says is not offered (A12).
- **Find on page:** "The Claude API does not currently offer fine-tuning"; "approximately 30 percent more tokens for the same text"
- **Bears on:** Fine for basic vocabulary; for current concepts, use the features overview (A5) instead (helper's inference).

#### A8. Three use-case guides now name a model: Opus 5.6 for support and legal work, Haiku 5.5 at low effort for sorting tickets
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: opus-5.6, haiku-5.5, model-choice, api, customer-service, law
- **What it says:** For a customer support agent and for legal summaries the guides say to start with Claude Opus 5.6. In support, lower the effort level first if replies are slow, and try Haiku 5.5 only if they still are; in legal work, Haiku 5.5 is suggested when volume makes cost a concern. For routing tickets the guide picks Haiku 5.5 at low effort, with a larger Sonnet model for deep subject knowledge or very many categories. Past about 20 categories it suggests two steps: first pick the branch, then the category inside it. None of the pages shows a test comparing the models.
- **Source:** Customer support agent, https://platform.claude.com/docs/en/about-claude/use-case-guides/customer-support-chat, "Choose the right Claude model"; Legal summarization, https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization, "Select the right Claude model"; Ticket routing, https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing. Prose read, code skimmed.
- **Kind:** documented. Anthropic advising which of its own models to buy.
- **Current?** Current. Fills in what A6 left unchecked, and applies the lineup in B10.
- **Find on page:** "For a balance of all three, start with Claude Opus 5.6"; "Legal summaries must be accurate, so start with Claude Opus 5.6"; "at low effort it handles simple, high-volume requests"

#### A9. A classifier should ask for a short summary or explanation, not the model's reasoning, because some Claude models may refuse
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, prompting, reasoning, thinking, customer-service
- **What it says:** The ticket routing prompt asks for a one-sentence summary plus the intent label, and the guide warns that some Claude models might decline a prompt that asks them to write out their reasoning. To see how Claude reached a label, it says to turn on summarized adaptive thinking and read the thinking blocks, which may be absent on an easy ticket. Its code treats a refusal as a wrong answer in evals and notes that some refusals are billed. Anthropic's own classification cookbook recipe still asks for step-by-step reasoning in scratchpad tags on Haiku 5.5.
- **Source:** Ticket routing, https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing, "Build a strong prompt" and "Build an evaluation function"; Classification with Claude (cookbook), https://platform.claude.com/cookbook/capabilities-classification-guide, the RAG with chain-of-thought step. Relevant sections read.
- **Kind:** documented. Anthropic. The guide does not say which models refuse or how often.
- **Current?** Current advice in the guide. It goes against the older habit of asking for reasoning in tags. The refusal category involved is in C3.
- **Find on page:** "Some Claude models might decline a prompt that asks them to write their reasoning" ; "First you will think step-by-step about the problem in scratchpad tags"

#### A10. Retrieval of similar examples lifted a ticket classifier from 74% to 94%, but on only 68 synthetic test tickets
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 365d | about: haiku-5.5, evals, rag, prompting, customer-service
- **What it says:** Anthropic's cookbook classifies insurance tickets into 10 categories with Haiku 5.5. A plain prompt scored 74% on 68 test tickets, adding the 5 most similar of 68 labeled examples scored 94%, and adding step-by-step reasoning scored 97% (random guessing is about 10%). The data was generated by Claude 3 Opus. The ticket routing guide summarizes the same recipe as 71% to 93%, which does not match the recipe's current figures.
- **Source:** Classification with Claude, https://platform.claude.com/cookbook/capabilities-classification-guide, results sections; Ticket routing, https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing, "Use vector databases and similarity search retrieval". Relevant sections read.
- **Kind:** measured. Anthropic testing its own model; one run, 68 synthetic cases, where one ticket is about 1.5 points.
- **Current?** The recipe is kept up to date (it names Haiku 5.5). The guide's 71% and 93% look left over from an earlier run (my inference).
- **Find on page:** "RAG boosted our accuracy from ~70% to 94%" ; "from 71 percent accuracy to 93 percent accuracy"

#### A11. In moderation, writing a definition for each category changes the verdicts, not just the wording of them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, prompting, evals, instructions
- **What it says:** The content moderation guide first lists bare category names, then pairs each with a definition. Once the definition of Specialized Advice spelled out which financial advice is banned, the comment 'It is a great time to invest in gold!', which had passed, was flagged. The guide also suggests asking for a 0 to 3 risk level instead of yes or no, so high risk can be blocked automatically and medium risk sent to a person.
- **Source:** Content moderation, https://platform.claude.com/docs/en/about-claude/use-case-guides/content-moderation, "Define topics and provide examples" and "Evaluate your prompt". Prose and Python examples read.
- **Kind:** documented. Anthropic's illustrative example, one comment, not a measured test.
- **Current?** The technique does not depend on a model. The page's code still calls Haiku 4.5 while its text recommends Haiku 5.5.
- **Find on page:** "which previously passed the moderate_message assessment, now triggers a violation"

#### A12. Plan without fine-tuning: the glossary says the Claude API doesn't offer it, though the legal guide describes doing it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fine-tuning, api, law
- **What it says:** Fine-tuning means retraining a model's weights on your own examples. The legal summarization guide lists it as an advanced step (collect bad summaries, correct them, retrain) without saying where it can be done. The glossary says the Claude API does not currently offer it and to ask an Anthropic contact if interested. So plan on better prompts, looked-up examples and evals unless Anthropic has confirmed access for you.
- **Source:** Legal summarization, https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization, "Fine-tune Claude to learn from your dataset"; Glossary, https://platform.claude.com/docs/en/about-claude/glossary, "Fine-tuning". Both sections read.
- **Kind:** documented. Two Anthropic docs pages that do not fit together; the glossary is the one that speaks about availability.
- **Current?** Both pages said this on 28 December 2026. Goes with A7.
- **Find on page:** "Fine-tuning involves retraining the model on your curated dataset" ; "The Claude API does not currently offer fine-tuning"

#### A13. In Anthropic's commerce blueprint, approval typed in chat approves nothing, and no tool can place an order or move money
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agents, harness, security, prompt-injection, business
- **What it says:** The open-source blueprint enforces safety in code around the model. The shopping agent states prices, products and terms only from tool results, can add to the cart only product IDs a tool returned in that session, and leaves checkout to a confirmation in your app. Every change the merchant agent proposes (price, listing, stock, campaign) is staged, checked against limits both when staged and when applied, and applied only after a person approves outside the conversation. It comes for the Messages API, Agent SDK and Managed Agents; the Managed Agents version runs on the Claude API only.
- **Source:** Commerce agent, https://platform.claude.com/docs/en/about-claude/use-case-guides/commerce-agents. Read in full.
- **Kind:** documented. Anthropic describing its own reference code; the code was not inspected.
- **Current?** Current. Fills in the commerce guide that A6 had not checked. The same idea, enforced in code for late tool results, is in D21.
- **Find on page:** "No method on that interface places an order or moves money" ; "An approval typed in chat approves nothing"

### B. Choosing a model, pricing, and moving between models

#### B1. [Replaced 21 Dec 2026, see B10] The current lineup (9 November 2026): Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5; Fable 5.1 is now legacy
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-lineup, pricing, limits, opus-5.5, sonnet-5.5, haiku-5.5, fable-5.2 | see: B10
- **What it says:** All four have a 1M-token context window, 128K max output, a June 2026 knowledge cutoff, text and image input, and tool use. Fable 5.2 ($8/$40 per million input/output tokens) is for demanding reasoning and long-horizon agentic work, default effort high, thinking always on. Opus 5.5 ($4/$20) is for long-running agentic coding and knowledge work, default effort medium, thinking always on. Sonnet 5.5 ($2/$10) is described as the best mix of speed and intelligence, default high. Haiku 5.5 (from $0.10/$0.50) is for high-volume, fast tasks such as classification, extraction and routing, default medium. Retirement commitments: not sooner than 9 November 2027 (Fable 5.2), 22 September 2027 (Opus 5.5), 28 September 2027 (Sonnet 5.5), 7 October 2027 (Haiku 5.5). Fable 5.1, Fable 5, Opus 5, Opus 4.5 to 4.8, Sonnet 5, Sonnet 4.6 and Haiku 4.5 are listed as legacy but still available; the deprecations page defines legacy as no longer receiving updates and possibly deprecated later. Two older snapshots already have retirement dates: `claude-haiku-4-5-20251001` not sooner than 15 October 2026 and `claude-opus-4-5-20251101` not sooner than 24 November 2026. The overview's advice: "start with Claude Opus 5.5 for most workloads", and use Fable 5.2 when evals on Opus 5.5 at higher effort still fall short. Every model ID is now a pinned snapshot, including dateless IDs.
- **Source:** Models overview, https://platform.claude.com/docs/en/models/overview, "Compare models" (raw text read); Model deprecations, https://platform.claude.com/docs/en/about-claude/model-deprecations (summarized fetch). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; updated for Fable 5.2 on launch day. **28 December 2026:** Opus 5.6 and Sonnet 5.6 took over on 21 December 2026; the Fable 5.2 and Haiku 5.5 details still hold.
- **Bears on:** Which model ID to put in an app. A model ID won't silently change under you, but each one has a retirement date to plan around (helper's inference).

#### B2. The docs give two ways to pick a starting model: capability-first (Opus 5.5) or efficiency-first (Haiku 5.5)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: model-choice, claude-lineup, opus-5.5, haiku-5.5, fable-5.2 | see: B10
- **What it says:** Efficiency-first: build on Haiku 5.5, test thoroughly, upgrade only for real capability gaps; best for prototypes, tight latency, cost-sensitive and high-volume simple tasks. Capability-first: build on Opus 5.5, tune the prompt, check against requirements, then save money by lowering effort or moving down a model; if evals at xhigh or max still fall short on demanding reasoning or long-horizon agentic work, move to Fable 5.2. The selection matrix: Fable 5.2 for the highest capability (hours-long agent sessions, multistep deep research, analysis carried to a finished document); Opus 5.5 for complex agentic coding and enterprise work, computer use and vision-heavy work; Sonnet 5.5 for everyday coding, data analysis and content creation; Haiku 5.5 for real-time, high-volume and subagent tasks. The page repeats that tuning effort is often a better lever than switching models, and that a good evaluation set is "the most important step".
- **Source:** Choosing the right model, https://platform.claude.com/docs/en/about-claude/models/choosing-a-model, "Establish key criteria", "Choose the best model to start with", "Model selection matrix" (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Fable 5.2). Earlier model-choice findings are in `Current models.md`, F1 to F3; this adds the two-strategy framing and Fable 5.2. **28 December 2026:** The page still offers the same two ways to start, but with Opus 5.6 in place of Opus 5.5 and Sonnet 5.6 in place of Sonnet 5.5.
- **Bears on:** Prototype on whichever end fits the task, but decide with an eval, not instinct.

#### B3. Academy's rule: set an accuracy floor, then pick the cheapest model that clears it, measured per completed task
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: model-choice, evals, pricing | see: B10
- **What it says:** Decide how accurate a model must be from what one wrong answer costs you (in the example, 5 hand checks a month out of 50 reports gives a 90 percent floor; if one mistake costs $1,000 the floor goes to 100 percent). Run every model on the same cases with the same prompt. Compute each call's cost from the `usage` block in the response, not from guessing at text length (tokenizers differ between models; newer ones produce about 30 percent more tokens for the same text). Divide the run cost by tasks completed, not by calls, because wrong answers are billed too. Among models that clear the floor, pick the lowest cost per completed task. In the example, Haiku 4.5 was cheapest per task but scored 84 percent, so it was out; Sonnet 5 won. Run the eval again whenever the prompt or cases change, time responses separately if users wait, and run the eval through the Batch API at half price (never mixing batch and standard prices in one comparison). Platform 101 gives the short version: start with 20 or 30 real examples, work up from Haiku, and "the right model is the cheapest one whose output you'd actually ship"; route different work to different models inside one app.
- **Source:** When to use what model, https://academy.claude.com/courses/introduction-to-evals/when-to-use-what-model (lesson; demo recorded August 2026 on Haiku 4.5, Sonnet 5, Opus 5); Choosing the right model, https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model (lesson). Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** The method is current; the model names and prices are from before the 5.5 models and Fable 5.2 (Platform 101 still calls Fable 5.1, Haiku 4.5 and Sonnet 5 "current"). **28 December 2026:** The accuracy-floor method still stands, but the Platform 101 lesson has been rewritten: it now says to start with Opus when unsure and change effort before the model, and the quoted sentence is gone.
- **Bears on:** Choosing a model for any app with a measurable output. The method carries over even though the example numbers are dated.

#### B4. Token prices: cache reads now cost different fractions on different models, Haiku 5.5 is priced by prompt length, and long context costs no extra
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: pricing, caching, api | see: B11
- **What it says:** Cache writes cost 1.25x the base input price (5-minute cache) or 2x (1-hour cache). Cache reads cost 0.1x on most models, but 0.05x on Opus 5.5 and Sonnet 5.5 and 0.025x on Fable 5.2, Mythos 5.2, Fable 5.1 and Mythos 5.1 (Fable 5.2 cache reads are $0.20 per million). The Batch API is 50 percent off and stacks with caching. Claude 4.6 and later models (except Haiku 5.5) bill the full 1M window at the standard rate: a 900K-token request costs the same per token as a 9K one. Haiku 5.5 costs $0.10/$0.50 for prompts up to 100,000 tokens and $0.50/$2.50 above that, judged per request and counting cached tokens. US-only inference (`inference_geo`) is 1.1x. Fast mode (up to 2.5x higher output tokens per second) is premium: Opus 5.5 $8/$40, Fable 5.2 $16/$80; not available with batches. Claude 4.7 and later use a tokenizer that makes about 30 percent more tokens for the same text. Sonnet 5's $2/$10 introductory price became permanent. New accounts get a small amount of free credit.
- **Source:** Pricing, https://platform.claude.com/docs/en/about-claude/pricing, "Model pricing", "Prompt caching", "Data residency pricing", "Fast mode pricing", "Batch processing", "Long context pricing", "Frequently asked questions" (raw text read); Fast mode, https://platform.claude.com/docs/en/build-with-claude/fast-mode (the 2.5x figure; summarized fetch); release notes 9 November 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (includes Fable 5.2 and the 7 October Sonnet 5.5 cache-read cut). **28 December 2026:** The prices listed still hold and Opus 5.6 and Sonnet 5.6 cost the same as the 5.5 models, but new accounts no longer get free credits: the page now says they include none and the smallest purchase is $5 (Pricing, https://platform.claude.com/docs/en/about-claude/pricing, "Are there free tiers or trials?"; B11).
- **Find on page:** "new accounts don’t include free credits"; "Cache read (hit) | 0.025x to 0.1x base input price"; "for prompts up to 100,000 tokens"; "A 900k-token request is billed at the same per-token rate"
- **Bears on:** Cost estimates for a project. Caching matters even more on Opus 5.5 and Fable 5.2 than the old "10 percent" rule suggests (helper's inference).

#### B5. Tools and agent runtime have their own prices: search is per use, fetch is free, code execution is often free, and Managed Agents adds a runtime charge
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: pricing, search, managed-agents, api
- **What it says:** Web search: $10 per 1,000 searches plus the tokens of the results (failed searches aren't billed). Web fetch: no extra charge beyond tokens (an average web page is about 2,500 tokens, a research PDF about 125,000; `max_content_tokens` caps it). Code execution: free when the request also includes the 2026-02-09 or later web search or web fetch tool; otherwise billed by container time with a 5-minute minimum, 1,550 free hours per organization per month, then $0.05 per hour; files attached to a request are billed even if the tool isn't called. Any tool use adds a hidden tool system prompt (286 tokens on Opus 5.5, Sonnet 5.5 and Haiku 5.5) plus the tool definitions. The computer use toolset adds about 4,500 input tokens per request, and the browser use toolset about 6,600, before screenshots. Managed Agents: tokens at normal prices plus $0.08 per session-hour while running (idle time is free); no batch discount. The worked example: a one-hour Opus 5.5 session with 50,000 input and 15,000 output tokens costs $0.58, or $0.428 when 40,000 of the input tokens are cache reads.
- **Source:** Pricing, "Tool use pricing", "Specific tool pricing", "Claude Managed Agents pricing" (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The prices are unchanged; on Opus 5.6 and Sonnet 5.6 the hidden tool prompt is 285 tokens.
- **Bears on:** Small projects with web research: fetching known pages is cheap; repeated searching is what adds up (helper's inference).

#### B6. Fable 5.2 (launched 9 November 2026) has four breaking changes and six behavior differences to check before switching
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fable-5.2, api, thinking | see: C12
- **What it says:** Breaking changes from Fable 5.1: (1) the "prefix check" now applies on every account, so code that edits the system prompt, the tools or any earlier message and then sends back the now-invalid Fable 5.2 thinking block gets a 400 error when `prefix_mismatch_behavior` is left unset (with the `thinking-binding-controls-2026-08-01` beta header, `"drop_block"` drops the block instead, which the page calls a stopgap because it can raise output tokens); (2) only Fable 5.2 and Mythos 5.2 can read Fable 5.2 thinking blocks, so moving a conversation to any other model (even Opus 5.5) loses that reasoning; (3) the old `computer_20251124` computer use tool fails everywhere except Amazon Bedrock; use `computer_toolset_20260801`; (4) a Fable 5.2 executor with the advisor tool needs a Fable 5.2 or Mythos 5.2 advisor. Thinking can't be turned off and forced tool use (`tool_choice` any or tool) returns an error. Nothing changes if Claude Code, claude.ai, Managed Agents or the Agent SDK builds your requests, or if your code keeps `system` and `tools` fixed, only appends messages, and sends assistant turns back exactly as returned. Behavior differences: lines asking for less thinking don't stop it thinking at medium and above (lower the effort instead); turns can end before the work is done, more at low and medium effort; whether the prompt says who owns the code changes how much it fixes nearby problems; long tool runs can pass with little user-facing text; how much it delegates to subagents depends on your harness and tasks, and subagents can account for a large part of what a session costs; it follows style rules closely (a hard sentence-length cap can make prose choppy). Effort advice: start at high, because "most of the gain in capability is already present at `high`"; xhigh for the hardest long agentic work where a gain is measured; max mainly for measuring the ceiling. Fable 5.2 needs 30-day data retention. Fast mode is available. In organizations with customer-managed encryption keys, structured outputs (strict tool use and JSON outputs) aren't available on Fable 5.2 or Mythos 5.2.
- **Source:** What's new in Claude Fable 5.2, https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2, "Breaking changes", "Thinking and tool choice", "Feature support", "Behavior differences", "Pricing" (raw text read). Live doc, read 9 November 2026 (launch day).
- **Kind:** Anthropic docs
- **Current?** Newest model; first-day page. **28 December 2026:** The breaking changes still stand except one: Opus 5.6 can now read Fable 5.2's thinking, which only Fable 5.2 and Mythos 5.2 could before.
- **Bears on:** Any app that stores and edits conversation history, or that falls back between models. Keep history append-only (see C2).

#### B7. The Fable 5.2 prompting page: retest everything tuned on older models, and change one thing at a time
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fable-5.2, prompting, effort
- **What it says:** Its sections: calibrate effort (rerun an effort sweep rather than reusing Fable 5.1 or Opus 5.5 settings); finish the whole task (a provided system-prompt block for finishing work, while keeping your own confirmation step for risky actions; give specific approvals rather than a bare request to continue); say who owns the code; keep users informed during long turns (progress updates via `display: "updates"`); set expectations for subagents (if it over-delegates, rewrite the subagent tool's description to state cost and when delegation is worth it); keep caution from piling up (stale notes and "never" rules in memory can make it over-cautious, so remove outdated notes and name the steps that need no approval); review instructions written for earlier models; make reports easy to follow (key points first, plain language, short sentences); and safeguard refusals. Its "where to start": set effort high explicitly, review carried-over instructions, run your longest real tasks, then apply one fix at a time and measure its effect and token cost. Two noted surprises: Fable 5.2 used subagents to review its own work in an agentic coding product at higher effort levels (xhigh and max) where Fable 5.1 didn't on the same tasks, and in one setup it declined to retry where Fable 5.1 and Opus 5.5 retried.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (summarized fetch; section list). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Fable 5.2, first day. The counterpart pages for Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1 are summarized in `Current models.md`. **28 December 2026:** The page still has the same sections and still says to start at high and rerun your effort tests.
- **Find on page:** "Set effort to high explicitly, then run your evals"
- **Bears on:** The "keep caution from piling up" section applies to any long-lived system with accumulated rules and memory: outdated "never" lines have a cost (helper's inference).

#### B8. Moving between models: each current model has its own migration guide, and the shared steps are "update the ID, check history edits and tool changes, re-run evals with an effort sweep"
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, claude-lineup, model-choice | see: B12
- **What it says:** The general migration page is now just a list of four guides (Fable/Mythos 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5). The Fable 5.2 checklist: update the model ID; if your code builds the messages array, run the prefix-check test even if Fable 5.1 never errored; expect routers and fallbacks to drop Fable 5.2's thinking blocks; move computer use to the toolset; update the advisor; re-run evals starting at high effort. Release notes list similar breaking changes for the other launches: Opus 5.5 (thinking can't be disabled, forced tool use errors, new computer use toolset), Sonnet 5.5 (five breaking changes including the thinking-disable value, forced tool use and advisor compatibility), Haiku 5.5 (code written for Haiku 4.5 may break). Sonnet 4.5 retires on 30 November 2026; fast mode for Opus 4.8 is removed the same day.
- **Source:** Migration guides, https://platform.claude.com/docs/en/about-claude/models/migration-guide (raw text read); What's new in Claude Fable 5.2, "Migrate from Claude Fable 5.1"; Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview (entries 22 September, 28 September, 30 September, 7 October, 30 October 2026). Read 9 November 2026.
- **Kind:** Anthropic docs (incl. release notes)
- **Current?** Current. **28 December 2026:** The shared steps still hold, but the four guides listed are now Fable and Mythos 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5 (https://platform.claude.com/docs/en/about-claude/models/migration-guide). The Opus 5.5 and Sonnet 5.5 guides are no longer on the list. What breaks on the 5.6 models is in B12; the two 30 November retirements have happened.
- **Find on page:** "Claude Opus 5.6 migration guide"; "Claude Sonnet 5.6 migration guide"
- **Bears on:** Any app pinned to an older model. Plan a model upgrade as a small project with its own eval run, not a one-line change (helper's inference).

#### B9. API version 2026-10-21 removed `temperature`, `top_p` and `top_k`; prefill was already gone from Claude 4.6 on
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, prompting
- **What it says:** On the new API version (sent by upgraded SDKs, for example Python `anthropic` 2.0.0), `temperature`, `top_p` and `top_k` return a 400 error even at default values, and sampling runs at temperature 1.0. On older API versions they still work for older models, but Claude 4.7 and later models already reject non-default values. Other breaking changes: document blocks in assistant messages and citations on user text blocks return 400, and several SDK and admin field names changed. Older SDKs keep sending `2023-06-01` and keep the old behavior. Prefilling the start of Claude's reply returns a 400 error on Claude 4.6 and later models; the docs point to structured outputs or system-prompt instructions instead. The new SDKs are licensed Apache 2.0 instead of MIT.
- **Source:** Migrating to API version 2026-10-21, https://platform.claude.com/docs/en/api/migration-2026-10-21 (summarized fetch); Using the Messages API, https://platform.claude.com/docs/en/build-with-claude/working-with-messages, notes on sampling parameters and prefill (raw text read); release notes, 21 October 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Older tutorials that teach temperature or prefill are out of date for current models (see "Where sources disagree").
- **Find on page:** "returns a 400 error, even at the parameter’s default value"
- **Bears on:** Copying code from an older tutorial or course: control style and consistency through the prompt, examples and structured outputs, not temperature or prefill.

#### B10. The lineup since 21 December 2026: start with Opus 5.6, use Sonnet 5.6 for well-scoped work, Haiku 5.5 for volume, Fable 5.2 when Opus falls short
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-lineup, model-choice, pricing, limits, opus-5.6, sonnet-5.6, haiku-5.5, fable-5.2
- **What it says:** Prices per million input and output tokens: Fable 5.2 $8/$40, Opus 5.6 $4/$20, Sonnet 5.6 $2/$10, Haiku 5.5 from $0.10/$0.50. All four take up to 1M tokens and write up to 128K. The default effort on the API is high for Fable 5.2 and medium for the other three. The 5.6 models know the world up to October 2026; Fable 5.2 and Haiku 5.5 up to June 2026. The overview says to start with Opus 5.6 for most workloads and to try Fable 5.2 when Opus 5.6 at higher effort still falls short in your own tests. Neither 5.6 model will be retired before 21 December 2027. Sonnet 4.5 was retired on 30 November 2026, and Opus 4.5 goes on 22 January 2027.
- **Source:** Models overview, https://platform.claude.com/docs/en/about-claude/models/overview, "Compare models"; Choosing the right model, https://platform.claude.com/docs/en/about-claude/models/choosing-a-model; Model deprecations, https://platform.claude.com/docs/en/about-claude/model-deprecations. The comparison tables and advice read.
- **Kind:** documented. Anthropic on its own models and prices.
- **Current?** Current on 28 December 2026. Replaces the 9 November lineup in B1 and the model names in B2. The Academy's Platform 101 lesson now agrees: start with Opus when unsure, and change the effort before the model.
- **Find on page:** "start with Claude Opus 5.6 for most workloads"; "Not sooner than December 21, 2027"

#### B11. New API accounts no longer get free credits: the smallest purchase is $5, unless your Max, Ultra or Team plan already includes some
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: pricing, api, business
- **What it says:** Anthropic's pricing page says the Claude API has no free tier or trial and that new accounts don't come with free credits. You either buy credits in the Console, at least $5 at a time, or claim the monthly API credits that come with a Claude Max, Ultra or Team plan.
- **Source:** Pricing, https://platform.claude.com/docs/en/about-claude/pricing, "Are there free tiers or trials?". That section read.
- **Kind:** documented. Anthropic on its own prices.
- **Current?** Current. It corrects B4, which said new users get a small amount of free credits.
- **Find on page:** "new accounts don’t include free credits"; "The minimum purchase is $5 USD"

#### B12. Moving an app to Opus 5.6 or Sonnet 5.6 can break it: check edits to earlier messages and JSON handling on both, data retention on Opus, and thinking on Sonnet
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, sonnet-5.6, opus-5.5, api, thinking, context, privacy
- **What it says:** On Opus 5.6 only, requests fail unless the organization allows 30-day data retention or qualifies for zero retention. The rest applies to both models unless it says otherwise. Changing the system prompt, the tools or an earlier message, then sending Claude's old thinking back, now returns an error by default. Replies meant to fit a schema can stop with a new failure reason (D16), nonstandard schema words such as `nullable` are rejected, and some MCP server names are too. Without any error, a given effort level means a different amount of thinking, thinking summaries arrive only after the thinking ends, and Claude no longer gets a warning before old tool results are cleared. On Sonnet 5.6, thinking can't be turned off (the `between_tools` setting that did it on Sonnet 5.5 now returns an error), and the default effort dropped from high to medium. Opus 5.5 already had thinking always on.
- **Source:** What's new in Claude Opus 5.6, https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6; Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview, 21 December 2026 entries; What's new in Claude Sonnet 5.6, https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6. All read.
- **Kind:** documented. Anthropic on its own models.
- **Current?** Current. Adds the 5.6 step to B8, and changes C8 (Sonnet can no longer skip thinking) and E4 (the warning). How Opus 5.6 behaves is in `Current models.md`, section J.
- **Find on page:** "30-day data retention is required, except for eligible organizations"; "Editing earlier turns returns an error by default"; "thinking is always on and the default effort is medium"

### C. The Messages API itself

#### C1. "The Messages API is stateless": you send the whole conversation every time, unless you use the new message threads beta
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, context, caching
- **What it says:** Each request carries the full history; earlier assistant turns can even be written by you ("synthetic" turns). Message threads (beta, added 2 November 2026) keep the conversation on the server so later requests send only new messages, which keeps time to first token low in long agent loops. Limits: a thread expires 5 minutes after its last request; it is append-only; `system`, `tools` and most settings are fixed; each response can be continued only once; there is no API to read threads back; not available for ZDR, batches, token counting or on-demand compaction. Keep your own copy of the conversation and replay it if you get `thread_not_found`.
- **Source:** Using the Messages API, "Multiple conversational turns" (raw text read); Message threads, https://platform.claude.com/docs/en/build-with-claude/message-threads (summarized fetch). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; threads are new and in beta. **28 December 2026:** Still in beta; the docs now call the 5-minute expiry best effort, so a thread may end sooner.
- **Find on page:** "A thread is append-only, and each response id can be continued once"; "Expect a thread to expire 5 minutes after"
- **Bears on:** Chat-style apps must store the conversation themselves. Threads are an optimization, not storage.

#### C2. Keep the start of a conversation fixed and only append: it protects the cache and, on Fable 5.2, avoids errors; mid-conversation system messages exist for late instructions
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, caching, context, instructions
- **What it says:** A `role: "system"` message can be added after a user turn on current models, with the same authority as the top-level system prompt, without invalidating the cached prefix before it. Use the top-level `system` field for instructions that apply from the start. Turn-scoped system messages apply only until the next user message. Tools can also be added or removed mid-conversation in a system message instead of editing `tools`. Fable 5.2's prefix check (B6) and prompt caching (E5) both reward the same habit: never change, reorder or remove earlier content.
- **Source:** Using the Messages API, "System role in messages" (raw text read); Features overview, "Mid-conversation system messages" rows (raw text read); What's new in Claude Fable 5.2, "Breaking changes" (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (mid-conversation messages added through 2026). **28 December 2026:** Opus 5.6 and Sonnet 5.6 now enforce this too, with an error by default; the one good reason to cut earlier text is a secret or an injected instruction (C13).
- **Bears on:** App design: put stable instructions first and add changing context at the end (helper's inference, matching the caching advice).

#### C3. Every response has a stop reason, and each needs handling: refusals arrive as normal responses, `max_tokens` cuts output, and `pause_turn` means "send it back"
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api
- **What it says:** A refusal returns HTTP 200 with `stop_reason: "refusal"` and a `stop_details` object naming the policy area (`cyber`, `bio`, `frontier_llm`, `reasoning_extraction` or `general_harms`). Refusals before any output are billed for some categories and always count against rate limits. Fallback: retry on another model with server-side fallback (beta), SDK middleware, or your own retry; there is no fallback for `reasoning_extraction`, so remove instructions that ask Claude to write out its reasoning. Server tools run their own loop and return `pause_turn` when they hit a cap; re-send the conversation unchanged. A `max_tokens` stop can leave JSON or text incomplete.
- **Source:** What's new in Claude Fable 5.2, "Refusals, fallback, and billing" (raw text read); How tool use works, https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works (summarized fetch); Structured outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs (summarized fetch); release notes 24 September 2026 (refusal billing). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The `reasoning_extraction` refusal is also covered in `Current models.md`, B7. Per-reason handling: see C7. **28 December 2026:** Two stop reasons have been added since, `schema_enforcement_failed` (D16) and a server timeout in beta, and one refusal category, `cryptanalysis` (C19). The SDK's own fallback does retry a `reasoning_extraction` refusal, though changing the prompt is still the fix (C25); which refusals are billed is in C26.
- **Find on page:** "re-send the conversation (including the paused response)"; "A refusal or the token limit can end a response early"
- **Bears on:** An app that only reads `content[0].text` will break on refusals, tool calls and pauses. Branch on `stop_reason` first (helper's inference).

#### C4. Effort and thinking: what's new is Fable 5.2's defaults and per-message effort that keeps the cache
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: effort, thinking, api, fable-5.2
- **What it says:** Fable 5.2 starts at high; per-message effort (beta) lets you change effort for later turns with an effort-only system message, which keeps the prompt cache, whereas changing the top-level effort between requests restarts it. Run an effort sweep on your own evals instead of carrying settings over; don't assume higher is better; max "often" buys only a small gain over xhigh.
- **Source:** Effort, https://platform.claude.com/docs/en/build-with-claude/effort, "Recommended effort levels for Claude Fable 5.2" and per-message effort section (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Everything else about effort and thinking is in `Current models.md`, B1 to B7. **28 December 2026:** Opus 5.6 and Sonnet 5.6 start at medium, so moving to Fable 5.2 raises the effort unless you set it.
- **Find on page:** "The API default is high. Adaptive thinking is always on"; "often for only a small gain"
- **Bears on:** Apps that mix quick replies and hard work in one conversation can lower effort for quick turns without losing the cache.

#### C5. Stream long or slow responses; on Claude 4.6 and later, recover from a broken stream by asking Claude to continue
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api
- **What it says:** Streaming (server-sent events) lets you show text as it is written, and the SDKs require it for large `max_tokens` values to avoid HTTP timeouts; `get_final_message()` gives the same object as a normal call if you don't need the pieces. Handle unknown event types and errors (such as `overloaded_error`) that arrive inside the stream. If the stream breaks on Claude 4.6 or later, save what arrived and send a user message asking Claude to continue from where it stopped (the older trick of sending the partial reply as an assistant message is prefill and no longer works). Tool-use and thinking blocks can't be partly recovered.
- **Source:** Streaming Messages, https://platform.claude.com/docs/en/build-with-claude/streaming (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Asking Claude to continue still works; Resumable Messages (C17) is now a cleaner way, and a broken stream that had to fit a schema should be thrown away.
- **Find on page:** "add a user message that instructs the model to continue"
- **Bears on:** Any app with long outputs (reports, essays, code files).

#### C6. Vision: put images before the text, know that big images cost more tokens, and treat counts and coordinates as approximate
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, images, api
- **What it says:** Images before text work best. Token cost is about (width/28) times (height/28), so a 1000x1000 image is about 1,296 tokens. Claude 4.7 and later read high-resolution images (long edge up to 2,576 px, up to 4,784 tokens) automatically, which can triple token use, so downsample when detail isn't needed. Limits: 8000x8000 px; 10 MB base64 on the Claude API; 100 or 600 images per request depending on the model; use the Files API for many images. Claude won't identify people by name; counts, coordinates and small or rotated images are less reliable; it can analyze general medical images but isn't designed to interpret complex scans such as CTs or MRIs.
- **Source:** Vision, https://platform.claude.com/docs/en/build-with-claude/vision (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The limits and advice are still on the page; for computer use the order is reversed, instruction first (D25).
- **Find on page:** "1000x1000 px (1 megapixel) | Not resized | 1,296"; "roughly three times more visual tokens than the same image"
- **Bears on:** Photo-based apps (for example reading lab sheets or identifying objects in pictures): resize first, and check counts or measurements another way (helper's inference).

#### C7. The stop-reasons page: always check `stop_reason`, never put text after tool results, and don't resend an empty reply unchanged (added after first check)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents | see: C15
- **What it says:** Handling per stop reason: `end_turn`, use the reply (if it's empty after tool results, don't add text after the `tool_result` blocks and don't resend the empty reply; as a last resort add a continuation request in a new user message); `max_tokens`, raise the limit or continue, and retry with a higher limit if the last block is a cut-off tool call; `stop_sequence`, one of your stop sequences fired (the summary said to read which one from the response; the checker couldn't confirm that wording); `tool_use`, run the tools and return only `tool_result` blocks with the same `tools` array (a response can mix pending server tool calls with your client calls); `pause_turn`, a server-tool loop hit its limit (default 10), so append the reply unchanged and resend, passing back any container ID; `refusal`, check `stop_details` and consider a fallback model (Haiku 5.5 has no server-side fallback, so use client-side fallback for it); `model_context_window_exceeded`, treat the output as cut off. Text placed after tool results teaches Claude to end its turn early, and with server tools causes a 400 error. Stop reasons are part of a successful response; HTTP errors are separate. When streaming, the stop reason arrives only in the `message_delta` event.
- **Source:** Stop reasons and fallback, https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Extends C3. **28 December 2026:** The page still gives this rule and does say to read which stop sequence fired; another page makes an exception to the no-text rule for Sonnet 5.5 and Haiku 5.5. When one reply calls both your tool and one of Anthropic's, Anthropic's has not run yet, and the only sign is that its result block is missing; it runs once you send your results back (Server tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools).
- **Find on page:** "Adding text blocks immediately after tool results"; "The default limit is 10 iterations for each request"
- **Bears on:** The core of any agent loop's code (helper's inference).

#### C8. Thinking: on current models it is adaptive, hidden by default, billed in full, and can't be turned off on Opus 5.5 or Fable (added after first check)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: thinking, effort, api | see: B12
- **What it says:** Adaptive thinking (Claude decides when and how much) is accepted on Claude 5 models, Opus 4.6 and later and Sonnet 4.6; fixed-budget extended thinking returns 400 on Claude 5 models and Opus 4.7/4.8. Display: `omitted` (empty thinking text, faster first text) is the default on Claude 5 models; `summarized` returns a readable summary; `updates` (beta) gives progress notes between tool calls. You pay for all thinking tokens, not the summary you see, and thinking counts toward `max_tokens`; hiding thinking cuts latency, not cost. Thinking can be turned off on Sonnet 5, Haiku 5.5 (at high effort or below) and Opus 5 (not at xhigh or max); not on Opus 5.5, Fable/Mythos 5.x, or Sonnet 5.5, which has thinking on by default and rejects `disabled` with a 400 error. `between_tools` (Sonnet 5.5 only, at high effort or below) drops only the up-front thinking. In Managed Agents, thinking is always on. Pitfalls: pass thinking blocks back unchanged, keep `redacted_thinking` blocks too, and changing thinking settings or effort invalidates the cache. Academy's Platform 101 lesson adds when to use it: math, multi-step logic, debugging, regulatory analysis and trade-off comparisons; skip it for simple classification, extraction or boilerplate, where it only adds latency and cost.
- **Source:** Thinking, https://platform.claude.com/docs/en/build-with-claude/thinking (summarized fetch); Thinking configuration, https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration (model table read 28 December 2026); What is thinking?, https://academy.claude.com/courses/claude-platform-101/what-is-thinking (lesson). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Docs current. The lesson is written for Opus 5 (it says high is the default effort, which is not true of Opus 5.5). Effort and steering are in `Current models.md`, B1 to B7. **28 December 2026:** Still right for the models it names, but Opus 5.6 and Sonnet 5.6 can't turn thinking off either, and Sonnet 5.6 has no `between_tools` setting. The overview page no longer lists models; the list moved to the table in Thinking configuration (https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration), which confirms each model named here.
- **Find on page:** "which turns off up-front thinking at high or lower"; "A few models let you turn off thinking, but lower effort"; "Skip it for simple classification, extraction, or boilerplate"
- **Bears on:** Cost estimates: thinking tokens are output tokens even when hidden (helper's inference from the billing note).

#### C9. PDFs are read as text plus page images, which makes them powerful and token-heavy (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, vision, tokens
- **What it says:** Each page is turned into an image and its text extracted, so charts, tables and diagrams are read too. Each page typically costs 1,500 to 3,000 text tokens plus image tokens; no extra PDF fee. Limits: 600 pages per request (100 when the request's context window is under 1M tokens), the request size limit, no encrypted PDFs; dense PDFs can fill the context before the page limit. Because PDF reading relies on vision, it has the same limitations as images (C6). Best practices: put the PDF before the question, use the Files API for large or reused PDFs, cache for repeated questions, batch high volume, split very large PDFs, and convert .docx/.xlsx first.
- **Source:** PDF support, https://platform.claude.com/docs/en/build-with-claude/pdf-support (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this; it puts the image part at no more than 1,568 tokens a page.
- **Find on page:** "Each page typically uses 1,500–3,000 tokens depending on content density"
- **Bears on:** Apps that read textbooks, papers or handouts: a 100-page PDF can be 150,000 to 300,000 tokens before any images (helper's arithmetic from the page's range).

#### C10. Token counting is free and lets you check size and cost before sending, but recount per model (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: tokens, api, pricing
- **What it says:** A count-tokens endpoint returns the input tokens of a full request (messages, system prompt, tools, images, PDFs) before you send it, for free, with its own rate limits. Counts are estimates made without caching logic, and you aren't billed for tokens the system adds. Server tools (web search, web fetch, code execution, tool search; every server tool except the advisor), the MCP connector and file or URL sources aren't supported, and it isn't available in Managed Agents. Claude 4.7 and later, including Fable and Mythos 5, use a tokenizer that gives about 30 percent more tokens, so recount against the model you'll use rather than reusing old counts.
- **Source:** Token counting, https://platform.claude.com/docs/en/build-with-claude/token-counting (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this.
- **Find on page:** "Token counting is free to use but subject to requests per minute"
- **Bears on:** Checking whether a document fits, or what a request will cost, before running it (helper's inference).

#### C11. Claude works well in many languages; say the language explicitly (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, prompting
- **What it says:** The docs report scores relative to English for 15 of the 42 languages in the Global-MMLU benchmark; most stay at or above about 96 percent of English even on the smallest current model, while lower-resource languages trail (Yoruba about 87 percent on Haiku 5.5). The table covers Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 at max effort; it is for comparing languages within a model, not ranking models, and differences under about 1 percentage point are noise. Tips: state the target language, ideally in the system prompt; name input and output languages; use native scripts; consider cultural context; ask for idiomatic, native-sounding language when fluency matters.
- **Source:** Multilingual support, https://platform.claude.com/docs/en/build-with-claude/multilingual-support (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (includes Fable 5.2). **28 December 2026:** The page still says this, and its table now shows Opus 5.6 and Sonnet 5.6 in place of the 5.5 models.
- **Find on page:** "Yoruba | 98.5% | 97.2% | 95.0% | 87.0%"
- **Bears on:** Language-learning or translation tools (helper's inference).

#### C12. Changing model or account mid-conversation often drops Claude's earlier reasoning, with no error to tell you
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, context, model-choice, fable-5.2, opus-5.6, sonnet-5.6
- **What it says:** Each reply carries encrypted thinking blocks that only some models can read. Fable 5.2's can be read by Fable 5.2, Mythos 5.2 and, since 21 December, Opus 5.6. Sonnet 5.6's can be read by Sonnet 5.6 and Opus 5.6; Opus 5.6's only by itself. Moving up from the 5.5 models keeps the reasoning: Opus 5.6 also reads Opus 5.5's, Sonnet 5.5's and Haiku 5.5's, and so does Sonnet 5.6. A block the new model can't use is dropped and not billed, and Claude answers without that reasoning. Blocks from the newest models (Fable 5.2, both 5.6 models, Sonnet 5.5 and Haiku 5.5, but not Opus 5.5) also work only in the account that made them or one linked to it. Keep sending the whole history unchanged, because switching back brings the reasoning back.
- **Source:** Preserved thinking, https://platform.claude.com/docs/en/build-with-claude/preserved-thinking.md, "Switch models and back" and "Accounts and cloud platforms". Read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current. Overtakes the point in B6 that only Fable 5.2 and Mythos 5.2 can read Fable 5.2's thinking.
- **Find on page:** "A switch loses reasoning permanently only if your code removes it."; "work only in the account that produced them or a linked one"

#### C13. If you cut a secret or injected text out of a conversation history, also remove every thinking block after it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, privacy, security, prompt-injection
- **What it says:** The preserved thinking page gives two rules for handling history. First, send a file the user would not expect Claude to trust only inside a `tool_result` block. Second, when you remove secrets, personal data or injected text from stored history, also remove every thinking block after the first place it appeared. Claude then works without that reasoning. The edit would otherwise break the check that ties each block to everything before it.
- **Source:** Preserved thinking, https://platform.claude.com/docs/en/build-with-claude/preserved-thinking, "Secrets and untrusted text", "What a thinking block is tied to". Read in full.
- **Kind:** documented. Anthropic on its own API. The link to the prefix check in the last sentence is this reader's inference from the same page.
- **Current?** Current. An exception to the rule in C2 never to touch earlier messages.
- **Find on page:** "also remove every thinking block after the first place they appear"

#### C14. A turn-scoped system message lets you nudge an agent every step without the reminders piling up or breaking the cache
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, context, caching, prompting, harness
- **What it says:** Add `clear_at: "next_user_message"` to a `role: "system"` message (beta). Claude receives its text only until a later user message appears, and a message holding only tool results counts as one. After that it stays in the array but costs no input tokens. In a tool loop you append a fresh copy after each batch of results and leave the old copies where they are. You must resend cleared messages exactly: dropping or rebuilding one (say, with a new timestamp) makes later thinking blocks fail the prefix check. Such messages can hold text only, with no tool changes, effort setting or `cache_control`.
- **Source:** Mid-conversation system messages and tool changes, https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages, "Turn-scoped system messages". That section and the rest of the prose read.
- **Kind:** documented. Anthropic on its own API. Beta.
- **Current?** Current, beta. Expands the one-line mention of turn-scoped messages in C2.
- **Find on page:** "Resend cleared messages verbatim"; "so the reminder never piles up"

#### C15. On Sonnet 5.5 and Haiku 5.5, relay what a user types mid-task as text after the tool results, not as a system message
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, harness, prompt-injection, sonnet-5.5, haiku-5.5, opus-5.6
- **What it says:** When a user types a follow-up while tools are still running, the docs' usual advice is to pass it on in a system message after the tool results. Sonnet 5.5 and Haiku 5.5 are trained to resist injection through tool results and might treat that message as untrusted and ignore it. For them, append the user's words as a `text` block after the last `tool_result` in the same user message, and send app notices in a separate system message afterwards. Opus 5.6 keeps the usual system message, but might ignore text relayed in it unless the message opens with a line saying what the text is, such as that the user sent it while Claude was working. On all models, tool output and web content should not go in system messages, because Claude treats those as operator instructions.
- **Source:** Mid-conversation system messages and tool changes, https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages, "Placement after tool results", "Limitations".
- **Kind:** documented. Anthropic on its own models; no rates given for how often a message is ignored.
- **Current?** Current. A stated exception, for these two models, to C7's rule never to put text after tool results. The rule still stands elsewhere, and scripted tool calls reject such text outright (D24).
- **Find on page:** "They might treat a system message right after a tool result as untrusted text"; "open with a line that introduces the text"

#### C16. You can now define a new tool, or add an MCP server, in the middle of a conversation without losing the cache
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, mcp, caching, context, agents
- **What it says:** With the `inline-tools-2026-09-15` beta header, a `tool_addition` block inside a system message can carry a tool's full definition, not just the name of one declared at the start. Appending it leaves `tools` and earlier messages untouched, so the prompt cache still hits. Sending a different definition under the same name replaces the schema from that point. An MCP connector server can be added the same way with a second beta header. Computer use and browser use tools can't be defined this way, and the docs say tools you already know about should still be declared up front, deferred if not yet wanted.
- **Source:** Mid-conversation system messages and tool changes, https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages, "Define tools in a message (beta)", "Add an MCP server mid-conversation (beta)".
- **Kind:** documented. Anthropic on its own API. Beta, and not on Amazon Bedrock for the newer header.
- **Current?** Current, beta. Goes beyond C2 and D9, which cover only tools known in advance.
- **Find on page:** "Define by value only what is unknown at the first request or changes later."; "Declare what you know up front."

#### C17. A long reply can now be continued across several requests, but earlier output is billed again as input and the token for it lasts 24 hours
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, limits, agents, context, pricing
- **What it says:** With Resumable Messages (beta since 22 December 2026), a reply that stops at its length limit, at the server's time limit or at a pause can return a token. Send back the finished blocks with the token and Claude carries on the same turn. Each request is billed, and the earlier output Claude sees again is charged as input, never a second time as output. It works on Opus 4.8 and on Claude 5 and later models. The length, time and use limits apply to each request, so set your own cap for the whole turn. A short reply may come with no token.
- **Source:** Resumable Messages, https://platform.claude.com/docs/en/build-with-claude/resumption, read in full; Resumable Messages pricing, https://platform.claude.com/docs/en/build-with-claude/resumption-pricing, read in full; Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview, 22 December 2026.
- **Kind:** documented. Anthropic on its own API, beta.
- **Current?** Current. The advice in C5 and C7 to ask Claude to continue is for when there is no token.
- **Find on page:** "let one assistant turn span several requests"; "the earlier output that the model sees is billed as input"

#### C18. Progress updates are billed at full length whether or not you show them, and get rarer at higher effort
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, effort, pricing, agents
- **What it says:** Progress updates are the short notes Claude writes between tool calls; each arrives as its own thinking block, empty by default, so an app that shows only text looks silent. Setting `thinking.display` to `"updates"` (beta header `thinking-display-updates-2026-08-18`) fills them in and keeps reasoning hidden. The shown text is a summary, and they cost output tokens at full length either way. Claude writes fewer at higher effort and in long chains of calls, and may skip one or write a short text block instead. They are Messages API only, and the listed models do not include Haiku 5.5.
- **Source:** Progress updates, https://platform.claude.com/docs/en/build-with-claude/thinking/progress-updates, "What progress updates do", "Ask for more updates", "Considerations", "Availability". Read in full.
- **Kind:** documented. Anthropic on its own API. Beta.
- **Current?** Current, beta. B7 names the setting; this adds what it costs and its limits.
- **Find on page:** "Claude writes fewer at higher"; "Progress updates are billed as output tokens at their full length"

#### C19. Opus 5.6 and Sonnet 5.6 can refuse ordinary-looking research in math and theoretical computer science
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, math, science, misuse, opus-5.6, sonnet-5.6
- **What it says:** Their safeguards can decline research that might indirectly help break deployed cryptography, including some benign work that seems unrelated. The docs say research in cryptography, number theory, complexity theory and quantum algorithms is often refused; fields such as algebraic geometry and combinatorics sometimes; math coursework, applied math and routine cryptography engineering should work as usual. These refusals carry the `cryptanalysis` category, and can be retried on Opus 5.5 or Sonnet 5.5, which refuse less of this. The Cyber Verification Program does not lift them.
- **Source:** Refusal categories, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories, "Math research refusals", "Cryptography research". Those sections and the category tables read.
- **Kind:** documented. Anthropic on its own safeguards; "often" and "sometimes" come with no measured rates.
- **Current?** Current. Adds a refusal category, `cryptanalysis`, that C3 does not list.
- **Find on page:** "Often refused:"; "number theory, complexity theory, and quantum algorithms"

#### C20. A refusal is an HTTP 200, so error dashboards and retry handlers miss it; count refusals and cover every model call
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, monitoring, agents, harness
- **What it says:** Because a declined request returns success, error rates don't include it and automatic retries don't catch it. The docs advise logging each refusal and each reply served by a fallback model and alerting on the gap between the two counts. Every request path needs its own fallback: retry handlers, background workers, subagents and model calls inside your tools. Set the fallback on the request itself, since a shared flag can drift and leave a path uncovered with no error. A refusal can also arrive partway through a stream, after text is on screen, and the partial output should be discarded. In Managed Agents it ends the turn and the session goes idle.
- **Source:** Refusals and fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback, "What refusals and fallback do", "Managed Agents", "Best practices". Read in full.
- **Kind:** documented. Anthropic on its own API. The advice is the maker's recommendation.
- **Current?** Current. Adds to C3 and C7, which cover noticing and retrying a single refusal.
- **Find on page:** "Error rates don’t include them"; "then alert on the gap between the two counts"

#### C21. Anthropic's SDKs retry a failed request twice by default, but never an error that arrives inside a stream
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, limits
- **What it says:** An SDK is Anthropic's ready-made code library for a programming language. By default it retries connection errors, timeouts and the error codes 408, 409, 429 and 500 or above, up to three attempts in all. Two response headers override this: `x-should-retry` decides whether to retry, and `retry-after` sets the wait. Otherwise the wait backs off from 0.5 to 8 seconds. `max_retries` changes the count, and 0 turns retries off. Once a stream has started, an error inside it, such as `overloaded_error`, is not retried, so your own code has to catch it and check the error's type, not its status. A 429 for reaching the monthly spend cap fails on every retry until access resumes; on the Messages API its error code is `enforced_spend_limit_reached`. Without an SDK, follow the same two headers and set your own retry limit.
- **Source:** Claude API errors, https://platform.claude.com/docs/en/api/errors, "HTTP errors", "Retries", "Error codes", "SDK error types"; Handle errors, https://platform.claude.com/docs/en/api/handle-errors, "Handle an error in a stream". Those sections read.
- **Kind:** documented. Anthropic on its own API and SDKs. The Go SDK retries some create calls in fewer cases.
- **Current?** Current. Adds the retry side to C5 (broken streams) and G7 (rate limits). None of this catches a refusal (C20).
- **Find on page:** "retries a failed request up to two times"; "doesn’t retry an error in a stream"

#### C22. In the Python and TypeScript SDKs a non-streaming call times out after 10 minutes and is then retried, so stream anything long
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, limits
- **What it says:** A request that isn't streamed times out after 10 minutes by default and is then retried twice, so one stuck call can take about half an hour to show an error (this reader's arithmetic, not a documented figure). A stream that has started fails after 5 minutes with no data. Both SDKs refuse to send a non-streaming request they expect to run past about 10 minutes; in TypeScript that means a `max_tokens` above 21,333. Setting your own timeout turns that check off. Streaming avoids the check, and a helper (`get_final_message()` in Python, `finalMessage()` in TypeScript) still hands back one complete message.
- **Source:** Python SDK, https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python, "Timeouts", "Long requests"; TypeScript SDK, https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript, "Timeouts", "Long requests". Those sections read.
- **Kind:** documented. Anthropic on its own SDKs. The other languages' limits were not checked.
- **Current?** Current. Puts numbers on the advice to stream in C5.
- **Find on page:** "non-streaming requests time out after 10 minutes"; "greater than 21,333, the estimate is over 10 minutes"

#### C23. A sudden jump in traffic can bring 429 errors while you are still under your rate limits
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, limits
- **What it says:** A ramp limit caps how fast your organization's token use on one model can grow: its highest recent use per minute, plus a step. Going past it returns a 429 whose error code on the Messages API is `ramp_limit_exceeded`. Wait for `retry-after`, hold steady, then raise traffic by at most one step a minute. Tokens read from the cache don't count, and batches are exempt. Each model has its own ramp limit, so move heavy traffic between models gradually. A 529 is different: the API itself is overloaded, or can't compile your JSON schema just then, and the advice for the schema case is to retry later. Fallback after a refusal (C24) doesn't help here: a rate limit, overload or server error on the first model comes back as an ordinary error.
- **Source:** Rate limits, https://platform.claude.com/docs/en/api/rate-limits, "Ramp limits"; Claude API errors, https://platform.claude.com/docs/en/api/errors, "HTTP errors"; Server-side fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback, "What server-side fallback does". Those sections read.
- **Kind:** documented. Anthropic on its own API. The page gives no figure for the step, which varies by model; the error message usually states it.
- **Current?** Current. G7 covers the ordinary rate limits and spend caps.
- **Find on page:** "usage on a model can grow"; "The API is temporarily overloaded"; "comes back as usual, with no fallback"

#### C24. For retrying a refusal on another model, use the API's own fallback where it exists, the SDK's elsewhere, and your own code only for custom logic
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, model-choice, harness, opus-5.6, sonnet-5.6, haiku-5.5
- **What it says:** Server-side fallback (beta) retries inside one request, on the Claude API and the Anthropic-managed Google Cloud version only. `fallbacks="default"` lets Anthropic pick the model by refusal category, or you name up to three from a permitted list. For about an hour, later turns can go straight to the model that answered. Client-side fallback (beta) is an SDK add-on that sends a second request. It also works on Amazon Bedrock and Microsoft Foundry, can name any model, and keeps a conversation on the new model if you pass it a state object. The permitted models are older ones: Opus 5.6 can hand over to Opus 5.5, 5 or 4.8, and Sonnet 5.6 to Sonnet 5.5 or 5. Haiku 5.5 has no server-side fallback. No permitted model can read the first model's thinking, so it answers without it. Neither kind works in Managed Agents.
- **Source:** Server-side fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback; Client-side fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/client-side-fallback; Client-side fallback reference, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/client-side-fallback/reference; Fallback models, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models. Prose read in full.
- **Kind:** documented. Anthropic on its own API and SDKs. Its overview page warns that the model that answers might be less capable.
- **Current?** Current, both in beta. Extends C3, C7 and C20. Read with C25, which says what fallback misses.
- **Find on page:** "because it needs one request instead of two"; "List up to three models"; "No permitted fallback model can read the thinking"; "can name any model"

#### C25. Fallback leaves some refusals standing, and the API's kind and the SDK's kind differ on which, so still check the stop reason
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, sonnet-5.6, opus-5.6, monitoring
- **What it says:** On Opus 5.6 and Sonnet 5.6, server-side fallback never retries a `general_harms` or `reasoning_extraction` refusal, even if you name models. For Sonnet 5.6 the default setting retries only `cyber`, `frontier_llm`, `bio` and `cryptanalysis`. The refusal also stands if the fallback model is rate limited or overloaded, if a stream is cut off during a tool call, if a compaction summary was declined, and in some requests with a schema. The SDK's client-side kind doesn't look at the category, so it even retries `reasoning_extraction`, where the fix is to change the prompt. While streaming it can still return a refusal to you, for example one partway through that came with no credit token (C26).
- **Source:** Server-side fallback responses, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/responses, "When no fallback runs"; Client-side fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/client-side-fallback, "Considerations"; Client-side fallback reference, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/client-side-fallback/reference, "Streaming"; Fallback models, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models, "Look up the list". Prose read in full.
- **Kind:** documented. Anthropic on its own API. It publishes the default routing in full only for the two Sonnet models.
- **Current?** Current. Corrects C3, which says there is no fallback for `reasoning_extraction`: the SDK's kind does retry it, but shouldn't be relied on for it.
- **Find on page:** "The fallback model is rate limited or overloaded"; "doesn’t check the category"; "no token, partway through"

#### C26. A retry on another model is a second charge; fallback credit spares you paying again to cache what the first model had already cached
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: api, pricing, caching, haiku-5.5
- **What it says:** A refusal partway through a reply is billed for the input and the output so far. One before any output is billed in `bio`, `frontier_llm` and `reasoning_extraction`, and free in `cyber`, `cryptanalysis`, `general_harms` or with no category. No field in the reply says which applies, and every refusal counts against rate limits. The retry is charged at the second model's prices and has to write the conversation into that model's cache. Fallback credit (beta) bills the tokens the refused request had read from its cache at the cheaper read price. In the docs' example, 100,000 such tokens at a $5 input price cost $0.05 instead of $0.625. Both built-in kinds of fallback apply it for you. In your own retry, send the beta header on both requests, and send the refusal's token within 5 minutes with the same prompt, tools and thinking blocks. A token that fails returns a 400 error unless you choose `best_effort`.
- **Source:** Refusals and fallback pricing, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/pricing; Fallback credit, https://platform.claude.com/docs/en/build-with-claude/fallback-credit; Fallback credit pricing, https://platform.claude.com/docs/en/build-with-claude/fallback-credit/pricing; Refusal responses, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/responses, "When a refusal arrives". Prose read in full.
- **Kind:** documented. Anthropic on its own billing. It says the billed categories can change.
- **Current?** Current. Spells out "billed for some categories" in C3. Haiku 5.5 has no fallback credit.
- **Find on page:** "billed as if the conversation had been on that model"; "Refusals and fallback have no charge of their own"; "counts against rate limits in both cases"

#### C27. Claude's earlier thinking is only valid if everything before it is unchanged, and on some models a broken match gives no error
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, context, caching, opus-5.6, sonnet-5.6, fable-5.2, opus-5.5, sonnet-5.5, haiku-5.5
- **What it says:** When you send thinking blocks back, the API checks that the system prompt, tools and messages before each one are the same as when Claude wrote it. One reworded tool description, a new date in the system prompt, or an edited, moved or deleted message fails the check. So does leaving out a thinking block from the middle, though you may drop the oldest, the newest or all of them. Changing `model`, `effort`, `max_tokens`, `tool_choice`, JSON key order or cache markers is fine for this check, though some of those still miss the cache (E5). By default Fable 5.2, Mythos 5.1 and 5.2, Opus 5.6 and Sonnet 5.6 return a 400 error. Fable 5.1, Opus 5.5, Sonnet 5.5 and Haiku 5.5 might instead accept the request, and Claude then works from reasoning about text that has changed. With a beta header, `prefix_mismatch_behavior` makes the result always `error` or `drop_block`, and the reply's `input_transformations` list shows blocks that failed without an error. Batch items that leave the setting out get no error.
- **Source:** Prefix checks on thinking blocks, https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks. Prose read in full.
- **Kind:** documented. Anthropic on its own API. The check doesn't run on every cloud platform.
- **Current?** Current. Adds the mechanics to B12, C2 and C13. Claude Code and Managed Agents handle this for you.
- **Find on page:** "changed after Claude produced a block"; "might or might not result in a 400 error"

#### C28. Calling Claude through OpenAI's SDK also hides its thinking, moves every system message to the top and rejects file attachments
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, openai
- **What it says:** These gaps come on top of the ones in `Choosing a model across companies.md`, F3 (no caching, `strict` on tools and `reasoning_effort` ignored). Only OpenAI's older Chat Completions format works, not its Responses API. Claude's thinking is not returned. System and developer messages from anywhere in the conversation are joined into one system prompt at the start. Audio and file parts return a 400 error, and so does a `response_format` other than strict `json_schema`, an `n` other than 1, and, on Claude 4.7 and later, a `temperature` below 1. The reply's refusal field and its token-detail fields are always empty, so cache and reasoning token counts can't be read there. Most other unsupported fields are ignored without an error.
- **Source:** OpenAI SDK compatibility, https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk, "Important OpenAI compatibility limitations", "Thinking support", "Request fields", "Response fields". Read in full.
- **Kind:** documented. Anthropic on its own compatibility layer, which it offers for testing Claude.
- **Current?** Current: on the live page today.
- **Find on page:** "System/developer messages are hoisted"; "Audio and file inputs are not supported"

#### C29. A one-time reminder after several silent tool steps roughly halved long silences in Claude's coding work, with no measurable change in cost
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, harness, prompting, opus-5.5, sonnet-5.5 | see: C18
- **What it says:** The sample program asks for progress updates (C18), counts tool steps that showed the user nothing, and after several of them adds a temporary system message (C14) asking Claude to say in a few words what it is doing. It stops after two or three reminders. In Anthropic's testing on Opus 5.5 this roughly halved the share of coding tasks with a long silent stretch. The page warns that Sonnet 5.5 can take frequent text after tool results for a prompt injection.
- **Source:** Reminding a quiet agent to send progress updates, https://platform.claude.com/docs/en/build-with-claude/thinking/examples/reminding-a-quiet-agent-to-send-progress-updates. Prose read in full.
- **Kind:** measured. Anthropic's own test; it gives no number of tasks and doesn't say how long counts as long.
- **Current?** The method is current. The result was shown only on Opus 5.5, which Opus 5.6 has since followed; the page's code already uses 5.6.
- **Find on page:** "roughly halved the share of coding tasks"; "stop after two or three"

#### C30. Releasing a new system prompt or tool list also changes conversations already running, so keep each one on the version it last used
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, caching, harness
- **What it says:** On models that check earlier thinking (C27), a saved conversation carries reasoning tied to the old system prompt and tools. Keep sending it exactly what its last successful request used, and give the new version to new conversations. The exception is safety: if the release removes a tool or tightens a rule, apply that to running conversations too, by adding a `tool_removal` block or a system message at the end. A system message doesn't guarantee Claude obeys, so enforce limits in the code that runs your tools.
- **Source:** Change tools or instructions without failing the prefix check, https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/change-tools-or-instructions, "Save, resume, or fork a conversation" and "Change instructions". Prose read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current. A practical result of C27.
- **Find on page:** "is a change in conversations already running"

#### C31. On Opus 5.6 and Sonnet 5.6 a thinking summary comes only after the thinking ends; a new beta shows short status titles meanwhile
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, opus-5.6, sonnet-5.6
- **What it says:** On these two models an app that asks for summaries sees no summary text while Claude thinks. The stream carries empty `thinking_delta` events meanwhile; count them as progress so your app doesn't give up. Since 21 December 2026 a beta setting (`thinking.display` set to `titles`, on streamed requests) sends one-line notes on what Claude is working on. You get titles or summaries, not both, and pay for the full thinking either way. A block may have no titles, and they can stop before the thinking does, so show your own indicator too. Managed Agents doesn't have the setting, and organizations set up for health data (HIPAA) get a 400 error.
- **Source:** API usage primer for Claude, https://platform.claude.com/docs/en/claude_api_primer, "Thinking delta"; Thinking titles, https://platform.claude.com/docs/en/build-with-claude/thinking/titles; launch date from Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview, 21 December 2026.
- **Kind:** documented. Anthropic on its own API; titles are in beta.
- **Current?** Current. Expands the one line in B12. Titles work on Claude 4 and later models.
- **Find on page:** "summaries don’t stream while Claude thinks"; "Titles can stop before the reasoning ends"

#### C32. For speed on simple tasks, lower the effort before turning thinking off: with no thinking, Claude can skip a tool call or write one out as plain text
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, thinking, effort, haiku-5.5, sonnet-5.5
- **What it says:** Anthropic says turning thinking off lowers quality on tasks with several steps, while low effort still lets Claude think about the rare hard request. It suggests turning it off only when you have measured that a short task is still too slow at low effort, or for older code built without thinking until you can retest it. Change the setting between turns, not in the middle of a tool loop; a change also makes cached messages miss. Code that turns thinking off fails on models that always think, while low effort works on both.
- **Source:** Turn off thinking, https://platform.claude.com/docs/en/build-with-claude/thinking/turn-off, "When to turn off thinking" and "Considerations". Prose read in full.
- **Kind:** documented. Anthropic's advice on its own models; no test figures given.
- **Current?** Current. Of the newest models only Haiku 5.5 can turn it off, and only at high effort or lower; Opus 5.6 and Sonnet 5.6 can't (C8, B12).
- **Find on page:** "Claude can skip a tool call that it needs"; "lower effort is the better first step"

#### C33. After a refusal, take the declined turn out of the history or the next requests get refused too, and don't run a streamed tool call until you have the stop reason
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, harness
- **What it says:** A safety classifier can stop a reply partway. The stream closes normally with no error event, and only the stop reason at the end shows the refusal. While the declined turn stays in the conversation, later requests to the same model keep being refused, so remove it, or carry on with another model (C24). A refusal can come after a tool call has already streamed, so wait for the stop reason before running any tool that changes something. You pay for the input and the output so far. The category and explanation can be empty, so have your own message ready.
- **Source:** Streaming refusals, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals, "What streaming refusals do", "What to do" and "Considerations". Prose read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current. Adds to C20 and C25.
- **Find on page:** "later requests to the same model keep getting refusals"; "Wait for the stop reason before you run a tool"

#### C34. A streamed reply can break after a success status, or end early with no error at all, so check the stop reason when the stream ends
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: api
- **What it says:** The API returns status 200 as soon as a stream starts, so a later break doesn't show there. When it ends, `end_turn` means finished, `max_tokens` means cut off (even though the closing `message_stop` event arrived), `refusal` means discard the text and clear it from the screen, and no stop reason at all means the stream ended early. To resume a broken text reply, Anthropic's example drops the last word, which may be half written, asks Claude to continue, and replaces what is on screen with the joined text. The resumed text sometimes repeats a phrase, so test it.
- **Source:** Stream Claude's replies into your app, https://academy.claude.com/tutorials/stream-a-reply-as-it-arrives, "See what a stream is made of" to "See the full script". Read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current; the resuming method is for text only, on Claude 4.6 and later. Adds the checks to C5, and C17 is the newer way to resume.
- **Find on page:** "remove the last word of the saved text"; "the stream ended early"

### D. Tools (your own, Anthropic's, and MCP)

#### D1. Tools come in three kinds, and the docs give a clear test for when a tool is the right answer
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents
- **What it says:** Claude never runs anything itself; it asks for a call. Client tools you define (name, description, JSON schema) run in your code, which returns a `tool_result`. Anthropic-schema client tools (memory, bash, text editor, computer, browser) also run in your code, but Claude calls them more reliably because it was trained on their schemas. Server tools (web search, web fetch, code execution, tool search, advisor) run on Anthropic's side and you just read results. Use tools for side effects (sending, writing, updating), fresh or outside data, guaranteed structure, and existing systems. Don't use them when Claude can answer from training (summaries, translation), when nothing needs running, or when a tool round trip would outweigh a trivial reply. The page's sign you need one: if you're using a regex to pull a decision out of model text, "that decision should have been a tool call".
- **Source:** Tool use with Claude, https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (raw text read); How tool use works, https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works (summarized; quote re-fetched word for word). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this; slow tools can now also be answered later (D20).
- **Bears on:** Whether an app feature should be a tool call or a plain prompt.

#### D2. Whether Claude calls a tool is steerable by the system prompt, and models differ when a required detail is missing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, prompting
- **What it says:** With the default `tool_choice` of auto, Claude calls a tool when the request matches the tool's described purpose and the answer isn't already in context. The page gives three sample system-prompt lines (example phrasings from the page, not rules to copy): a light one, "Use the tools to investigate before responding."; a stronger one telling Claude to always call a tool first; and a conservative one leaving it to Claude's judgment. When a required parameter is missing, Opus is much more likely to ask for it. Sonnet might ask, especially when prompted to think before calling a tool, but might also infer a value (the page's example guesses New York for a weather request with no city). The page says this isn't guaranteed, especially for ambiguous prompts and less capable models.
- **Source:** Tool use with Claude, "When Claude uses tools" and the accordion on missing parameters (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current page; the missing-parameter note doesn't name model versions.
- **Bears on:** Tools with side effects: validate inputs in your code rather than trusting that Claude will ask (helper's inference).

#### D3. Tool definitions are prompts: three to four sentences each, fewer overlapping tools, and helpful error messages
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, prompting, agents, mcp
- **What it says:** The description is the biggest factor in tool selection. Cover what the tool does, when to use it and when not to, what each parameter means, and what it doesn't return. Combine overlapping "thin" tools into one with a parameter (for example a `fields` list, or an `action` parameter instead of separate create/review/merge tools). Prefix names by service (`github_list_prs`) as the set grows. Add `input_examples` for tricky formats (they must validate against the schema; about 20 to 200 tokens). Return error messages that tell Claude how to fix the call (say the job number wasn't found and to check its format, rather than a bare error code). Return only the fields Claude needs, with stable IDs. In the Academy's example, rewriting six one-line tools into three well-described ones raised correct tool choice from 14 of 30 to 26 of 30 test questions on the same model (Sonnet 5, September 2026). To fix a failure, change only the part at fault (description for wrong tool, schema and examples for wrong format) and rerun the eval. "Your tool definitions are prompts, so write them like it."
- **Source:** Define tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (summarized fetch); Creating tools that Claude picks, https://academy.claude.com/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks (lesson; demo recorded September 2026 on Sonnet 5). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current advice; the measured numbers are on Sonnet 5. **28 December 2026:** Both pages still give this advice and the same test result; the closing quote is no longer on the lesson page.
- **Bears on:** Any custom tool, MCP server or skill description: the same writing rules apply to anything Claude chooses by reading a description (helper's inference).

#### D4. Forced tool use is gone on the newest models; use `strict: true` with automatic tool choice instead
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, accuracy | see: D16
- **What it says:** `tool_choice` of `any` or a named `tool` returns a 400 error on Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1. Models with thinking on by default, such as Opus 5 and Haiku 5.5, accept forced tool use, but a forced call skips thinking. For guaranteed schema-valid input, keep `tool_choice` auto and set `strict: true` on the tool, or use JSON outputs. Changing `tool_choice` also invalidates cached messages. With strict tools there are limits (up to 20 strict tools per request).
- **Source:** What's new in Claude Fable 5.2, "Thinking and tool choice" (raw text read); Define tools (summarized fetch); release notes 1 September, 22 September and 28 September 2026; Structured outputs (summarized fetch). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The tool-use pricing table also shows no "any, tool" figure for Opus 5.5 and Sonnet 5.5. **28 December 2026:** Forced tool use also fails on Opus 5.6 and Sonnet 5.6, but `strict: true` is no longer a full guarantee there, and their limit is 256 strict tools, not 20.
- **Bears on:** Older tutorials that force a tool call to get JSON need rewriting for current models.

#### D5. Structured outputs guarantee valid JSON, but not refusals, truncation, or some schema rules
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, accuracy | see: D16
- **What it says:** Two features: JSON outputs (`output_config.format` with a JSON schema) for the reply itself, and strict tool use for tool inputs; they can be combined. Use them when code parses Claude's output. Limits: constraints like `minimum` and `maxLength` aren't enforced (SDK helpers move them into descriptions); the first use of a schema adds compile latency (cached 24 hours); there are complexity limits; a refusal or a `max_tokens` stop can break the schema; enum values can differ in capitalization. Not compatible with citations (the Citations page says the two are incompatible and returns a 400). Don't add a "step-by-step reasoning" field, which can trigger a `reasoning_extraction` refusal; ask for a short explanation instead. (Earlier summaries also said it can't be combined with prefill and isn't available in Managed Agents; the checker didn't find these on the page, so treat them as unconfirmed.)
- **Source:** Structured outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs (summarized fetch); Citations, https://platform.claude.com/docs/en/build-with-claude/citations; Structured outputs on Claude 5.5 and earlier, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models, "Enum value capitalization" (read 28 December 2026); Structured outputs schema rules, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules (read 28 December 2026). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page now says that in rare cases a response might not match the schema, and models after 5.5 have a stop reason for it. Different capitalization in enum values is now described only for Claude 5.5 and earlier, which includes Fable 5.2 and Haiku 5.5: compare those values ignoring case (https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models). For later models such as Opus 5.6, the schema rules say enum values match exactly. They also say number limits such as `minimum` return a 400 error when sent directly, while `maxLength` is accepted but not enforced (https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules).
- **Find on page:** "Compare enum values case-insensitively"; "which the output matches exactly"; "JSON outputs are incompatible with these features"; "A refusal or the token limit can end a response early"
- **Bears on:** Apps that save Claude's answers into a database or spreadsheet.

#### D6. Web search finds sources and must show citations; web fetch reads known URLs; both have pitfalls in multi-turn use
- **Track:** status: disputed | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, search, citations | see: D19
- **What it says:** Claude decides when to search (current events, prices, changing facts, explicit requests) and answers stable questions directly; the system prompt can steer this. Versions: the 2026-02-09 version adds dynamic filtering (Claude runs code to keep only relevant results, cutting tokens; needs Claude 4.6 or later); a 2026-03-18 version can hide nested search blocks. Options: `max_uses`, either `allowed_domains` or `blocked_domains` (not both), `user_location`. Citations are always on, and must be shown to end users when output is displayed directly. Pitfalls: return search blocks unchanged (including encrypted content) in later turns; errors arrive inside an HTTP 200 response; on `pause_turn`, resend unchanged; admins can turn search off. Web fetch retrieves specific URLs; in Managed Agents it can only fetch URLs that already appeared in the session.
- **Source:** Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (summarized fetch); release notes 7 October and 20 October 2026. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The documentation still says citations are always on, but an Academy lesson says filtered searches, the default on newer versions, return none.
- **Find on page:** "adds dynamic filtering"; "Citations are always enabled for web search"
- **Bears on:** Research apps: limit domains to trusted sites, and always show where an answer came from. Web fetch in detail: see D13.

#### D7. Code execution gives Claude a sandboxed Python and Bash computer with no internet, for math, data and files
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, data
- **What it says:** Container: Python 3.11, 5 GiB RAM, 5 GiB disk, 1 CPU, common libraries (pandas, numpy, scipy, scikit-learn, matplotlib, openpyxl, pypdf, python-docx, sympy), no internet and no package installs. Reuse a container by passing its ID back (files and, on newer versions, Python state persist); containers expire after 30 days. Upload inputs through the Files API; files Claude saves to `$OUTPUT_DIR` come back as file IDs to download. Use it for real calculation, data analysis, file parsing, charts and simulation; skip it for simple arithmetic. Not ZDR or HIPAA eligible. If you also give Claude your own bash tool, tell it which environment is which.
- **Source:** Code execution tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this; each Python step also has a time limit of about 90 seconds.
- **Find on page:** "The container has no internet access"; "The container has 5 GiB of RAM"
- **Bears on:** Science and data projects: lab data analysis or physics simulations can run in Claude's sandbox rather than trusting mental arithmetic (helper's inference).

#### D8. Computer use and browser use let Claude operate screens, with security precautions that are part of the design
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: computer-use, browsers, security, prompt-injection
- **What it says:** Computer use (`computer_toolset_20260801`, 17 member tools such as screenshot, click, type, zoom) runs in your environment; there is a Docker reference implementation. Precautions: a dedicated VM or container with minimal privileges, no sensitive data or logins in reach, allowlisted domains, human confirmation for consequential actions (purchases, agreeing to terms), and awareness that web pages and images can carry prompt injections. (An earlier summary also listed informing end users; the checker could not find that on the page, so treat it as unconfirmed.) It is slow, coordinates can be off, and spreadsheets and scrolling are unreliable. Each screenshot adds about 1,000 to 1,800 tokens. On older models the page says to prune old screenshots in batches (for example keep the last three and prune every 25 turns), not one per turn. On current models (Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5) it says to avoid pruning on the client, because removing an earlier screenshot invalidates every later thinking block; resize screenshots instead and use server-side tool result clearing (E4). For tasks inside web pages, the browser use tool fits better. Not available in Managed Agents.
- **Source:** Computer use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; the toolset's supported list includes Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 (required on Opus 5.5 and Fable 5.2). **28 December 2026:** The page does say to tell end users about the risks and get their consent, which was left unconfirmed here; Opus 5.6 and Sonnet 5.6 also need the new toolset.
- **Find on page:** "Each screenshot adds roughly 1,000–1,800 input tokens"; "Avoid pruning (removing older screenshots), which invalidates later thinking"
- **Bears on:** Automating software that has no API; treat it as the last resort after an API or MCP server (helper's inference).

#### D9. With many tools, load definitions on demand; with many independent lookups, let Claude script the calls
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, mcp, context, tokens, pricing
- **What it says:** Tool search: for 10 or more tools, over about 10K tokens of definitions, falling selection accuracy, or several MCP servers, mark tools `defer_loading: true` and add a regex, BM25 or custom search tool; keep 3 to 5 common tools always loaded; never defer every tool or the search tool itself; deferral can cut definition overhead by over 85 percent. Programmatic tool calling: Claude writes a script in the code execution sandbox that calls your tools in a loop, so intermediate results never enter Claude's context. In the Academy example (40 timesheet lookups on Sonnet 5), a normal loop took 42 requests and 1,124,799 input tokens ($2.29); the scripted version took 3 requests and 28,486 tokens ($0.0667). It fits lookups that don't depend on each other and helps little when Claude must reason over each result before the next call. Setup: add code execution, mark tools with `allowed_callers`, send the container ID back, and describe each tool's output shape. As of October 2026 it didn't support `strict: true` tools.
- **Source:** Tool search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool (summarized fetch); Cut the cost of tool-heavy workflows, https://academy.claude.com/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows (lesson; demo recorded September 2026 on Sonnet 5). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current features; example numbers on Sonnet 5 at September 2026 prices. **28 December 2026:** The rules of thumb and the example are still on both pages; accuracy figures are in D22, and cases where scripting costs more are in D24.
- **Find on page:** "Tool search typically reduces this by over 85 percent"; "42 requests and 1,124,799 input tokens"
- **Bears on:** Agents that look up many records, files or pages.

#### D10. The advisor tool lets a cheaper model consult a stronger one mid-task, mainly for long agent work
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, model-choice
- **What it says:** Beta. The executor (for example Sonnet 5.5) calls an advisor (for example Opus 5.5) that reads the whole transcript and returns 400 to 700 tokens of guidance, billed at the advisor's rates. The advisor must be at least as capable as the executor; a Fable 5.2 executor accepts only a Fable 5.2 or Mythos 5.2 advisor. Fits long agent work where most turns are routine but planning matters; poor fit for single-turn Q&A. The page's suggested system prompt (sample text) tells the executor to consult before substantive work and again when it believes the task is complete. For Fable 5.2 and Mythos 5.2 advisors, the advice comes back encrypted, so code that reads the advice text needs changes.
- **Source:** Advisor tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool (summarized fetch); What's new in Claude Fable 5.2 (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. `Current models.md`, E3, describes the advisor strategy (it helped only when the executor consulted it) but gives no cost; the measured cost is in G8 below. **28 December 2026:** The basics hold, but encrypted advice is now the rule: only Opus 4.8, 4.7 and 4.6, Sonnet 5 and Sonnet 4.6 return advice your code can read.
- **Find on page:** "Advisor output is typically 400 to 700 text tokens"
- **Bears on:** Whether a two-model design is worth it; tune one model first (see G8).

#### D11. The MCP connector lets the Messages API use remote MCP servers directly, tools only, with an allowlist
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, api, connectors
- **What it says:** Instead of running your own MCP client, list remote servers (https, Streamable HTTP or SSE) in the request; local STDIO servers can't be connected this way. Only MCP tools are supported (not resources or prompts). Authentication is an OAuth bearer token you obtain and refresh yourself. Restrict tools with `default_config.enabled: false` plus per-tool enables (allowlist), or disable specific tools (denylist); gate write and destructive tools. Beta; not ZDR eligible (HIPAA eligibility unconfirmed: the checker couldn't read that cell). Use the SDK's client-side MCP helpers for local servers, prompts, resources or more control, and MCP tunnels for servers inside a private network. With the newer beta header, MCP listing blocks come first in the response, so don't read `content[0]` blindly.
- **Source:** MCP connector, https://platform.claude.com/docs/en/agents-and-tools/mcp-connector (summarized fetch); Features overview, MCP rows (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta headers dated 2025-11-20 and 2026-09-15). **28 December 2026:** Still tools only; images from tools can now come through in beta, and Opus 5.6 rejects some server names (B12).
- **Find on page:** "only tool calls are currently supported"; "Local STDIO servers cannot be connected directly"
- **Bears on:** Connecting an app to an existing service that already has an MCP server, instead of writing every tool yourself.

#### D12. Academy's MCP courses: MCP moves tool-writing work to reusable servers; tools, resources and prompts are controlled by different parties; the advanced material is now partly deprecated
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, learning-with-ai | see: H7
- **What it says:** MCP is a standard way for an MCP server (often written by the service provider) to expose tools, resources and prompts, so your app doesn't author every integration itself. MCP isn't a replacement for tool use: tool use is how Claude calls tools; MCP is who wrote them. The three primitives: tools are model-controlled (Claude decides to call them), resources are app-controlled (read-only data your app fetches, with static or templated URIs), and prompts are user-controlled (ready-made instructions a user picks). The course builds a server with the Python SDK and tests it with the MCP Inspector. The advanced course covers sampling (a server asks the client to call Claude, so the client pays; useful for public servers), notifications, roots, and the STDIO and StreamableHTTP transports (stateless HTTP scales behind load balancers). It now carries a notice that the 2026-07-28 revision of the MCP specification deprecates sampling, logging and roots and drops the initialize handshake and session IDs; the course still runs on version 1 of the Python SDK.
- **Source:** Introduction to Model Context Protocol, https://academy.claude.com/courses/introduction-to-model-context-protocol (course outline and objectives); Introducing MCP, https://academy.claude.com/courses/introduction-to-model-context-protocol/introducing-mcp (lesson); Model Context Protocol: Advanced topics, https://academy.claude.com/courses/model-context-protocol-advanced-topics (course outline); Sampling, https://academy.claude.com/courses/model-context-protocol-advanced-topics/sampling (lesson, with the deprecation notice). Read 9 November 2026.
- **Kind:** Academy courses and lessons
- **Current?** The intro course's ideas hold. The advanced course is explicitly pre-2026-07-28 spec. **28 December 2026:** The explanation of tools, resources and prompts still holds, but both courses are retiring in favor of Build an MCP server.
- **Find on page:** "tools (model-controlled), resources (app-controlled), and prompts (user-controlled)"
- **Bears on:** Building your own MCP server: use the current spec and SDK, and treat the advanced course's transport and sampling lessons as background.

#### D13. Web fetch only fetches URLs already in the conversation, and pairs badly with untrusted input plus private data (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, search, security, prompt-injection
- **What it says:** A server tool that reads the full text of web pages and PDFs (it doesn't run JavaScript; use browser use for that). By default Claude may fetch only URLs that already appeared in user messages, client-side tool results, or earlier web search or fetch results, not URLs it made up or that appear only in the system prompt. It won't fetch a URL that seems to contain a credential unless that URL appears in the system prompt or a user message. Versions from 2026-02-09 add dynamic filtering (Claude trims the content with code first; needs Claude 4.6 or later). Options: `max_uses`, allowed or blocked domains (not both), citations (off by default), `max_content_tokens`, `url_sources` (for example, setting client and server tool results to none so only user-given URLs count), and a cache toggle (cached pages can be stale). Security: fetch together with untrusted input and sensitive data creates a data-exfiltration risk; limit uses, domains or URL sources, or turn it off, and the page says some residual risk remains. Errors arrive inside HTTP 200 responses. No extra charge beyond tokens. In Managed Agents, web fetch is on by default in the agent toolset.
- **Source:** Web fetch tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool (summarized fetch; details added from the checker's reading of the raw page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (latest version dated 2026-03-18). Extends D6 and B5. **28 December 2026:** Both the rule on which addresses can be fetched and the warning about private data leaking out are still on the page: it says to use the tool only in trusted environments or with non-sensitive data, and that some risk remains (see also G5). In the allowed or blocked domain list give the domain only: an entry with a path never matches a web fetch address (Server tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools).
- **Find on page:** "can only fetch URLs that have previously appeared in the conversation"; "Web fetch usage has no additional charges beyond standard token costs"
- **Bears on:** A research helper that should read only pages the user supplied needs `url_sources` restricted plus a domain allowlist; the default also lets it follow URLs from search results and tool results (helper's inference).

#### D14. Skills in the API: upload a SKILL.md folder once, attach it per request, and pin versions in production (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, api
- **What it says:** Skills are folders of instructions, scripts and resources; only their name and description load at first, and the full skill loads when Claude decides it's relevant. Anthropic's pre-built skills (pptx, xlsx, docx, pdf) make real Office files; the quickstart builds a five-slide deck and downloads the file through the Files API. Custom skills need a SKILL.md with name and description, under 30 MB, uploaded to a workspace (each version a full snapshot). Attach up to 20 per request in `container.skills`; skills run inside the code execution tool, so it must be enabled; there is no network or package install in the container. Pitfalls: changing the skill list or its order breaks the cache; using `latest` in production means anyone with workspace access can change what runs, so pin version IDs; deleting a skill deletes all versions; skills are scoped to the workspace, not your users; not covered by zero data retention. Platform 101's framing: tools are what Claude can do, and "Skills are about how you want it done" (a report template, a review checklist).
- **Source:** Agent Skills quickstart, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart (summarized fetch); Skills in the API (skills guide), https://platform.claude.com/docs/en/build-with-claude/skills-guide (summarized fetch); Skills, https://academy.claude.com/courses/claude-platform-101/skills (lesson). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current; the lesson says skills are generally available on the API (no beta header). Writing skills well is in `Skills.md`. **28 December 2026:** The guide still says this, including up to 20 skills per request and pinning a version.
- **Bears on:** Packaging a repeatable procedure (a lab-report format, a grading checklist) so every request follows it without pasting the template into each prompt (helper's inference).

#### D15. Platform 101's division of labor: server tools need no loop (usually; see C7 for `pause_turn`), tools are for your systems, skills for your procedures, MCP for other people's services (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: api, skills, mcp
- **What it says:** Server tools (web search, code execution, web fetch) are declared in `tools`, run by Anthropic, and come back in the same response with no agent loop; look for `server_tool_use` and result blocks. Client tools with Anthropic schemas (memory, bash) still run in your code. The MCP lesson's rule: custom tools connect your own systems and you maintain them; skills hold your processes; MCP connects third-party services whose providers maintain the server, so "MCP is for everyone else's stuff". Scope an MCP server down by disabling all tools and enabling only read tools, to keep it read-only. The built-in tools lesson also warns that something found on the web isn't automatically true, so double-check Claude's work.
- **Source:** Built-in tools, https://academy.claude.com/courses/claude-platform-101/built-in-tools (lesson); MCP, https://academy.claude.com/courses/claude-platform-101/mcp (lesson). Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Ideas current; code uses `claude-opus-5` and the 2025-11-20 MCP beta header.
- **Bears on:** Deciding, feature by feature, whether to write a tool, a skill, or connect an MCP server. Extends D1 and D11.

#### D16. A reply that must fit a schema can, in rare cases, fail to fit it, so check the stop reason before using the data
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, limits, accuracy, opus-5.6, sonnet-5.6
- **What it says:** Structured outputs and strict tools are meant to guarantee the shape of Claude's reply. The docs now say a response might, in rare cases, not match. On models after Claude 5.5 it can stop with `schema_enforcement_failed`: throw the reply away, run none of its tool calls, and send the request again. A strict tool call that doesn't fit can also be left out, so you get fewer calls than expected. Read JSON only when the stop reason is `end_turn`, and run a strict tool only when it is `tool_use`. Make each field required and allow null where the answer may be missing, or Claude might make one up. These newer models take 256 strict tools per request; 5.5 and earlier take 20.
- **Source:** Troubleshooting structured outputs, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting, read in full; Strict tool use, https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use, "When a call doesn't match"; Structured outputs schema rules, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules.
- **Kind:** documented. Anthropic on its own API; no failure rate is given.
- **Current?** Current. Corrects D4 and D5, which call schema-valid output guaranteed, and adds a stop reason to C3 and C7. Opus 5.6 and Sonnet 5.6 also reject forced tool use, like the models in D4.
- **Find on page:** "In rare cases, a response might not match your schema"; "The only explicit limit is 256 tools"

#### D17. In an Anthropic demo, strict tool use with a schema generated from the validator cut rejected tool calls from 79 of 100 to none
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: api, accuracy, haiku-4.5 | see: D16
- **What it says:** The same 100 plain-language requests went to Claude Haiku 4.5 twice: with a handwritten schema and strict off, the backend validator rejected 79; with `strict: true` and the schema generated from the validator (a Pydantic class), it rejected none. Two things changed at once, so the demo doesn't show how much each did. Strict fixes shape, not missing facts: 28 requests never mentioned a license, and all 28 came back null because the schema allowed null. The lesson's advice is to write the rules once, in the validator, and generate the schema from it.
- **Source:** Strict tool use: Stop rejecting your own calls, https://academy.claude.com/courses/tool-use-with-the-messages-api/strict-tool-use, "Compare the runs with strict off and on". Lesson text read in full.
- **Kind:** measured. One vendor demo on a fictional firm's tool, recorded September 2026.
- **Current?** In part. The method holds. The numbers are from Haiku 4.5, and on the newest models a rare mismatch is still possible (D16).
- **Find on page:** "it rejects 79 of 100 requests"

#### D18. Run Claude's parallel tool calls together and return all the results in one user message
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: api, agents, sonnet-5
- **What it says:** Claude by default can ask for several independent tools in one response, and the loop must answer every `tool_use` block. In the lesson's demo of three lookups, running them one at a time took 19.9 seconds and in parallel 10.8. Sending each result in its own message makes the history read as if Claude had asked one at a time, which the lesson calls a common reason for fewer parallel calls. A failed call should go back as a `tool_result` with `is_error: true` saying what to try next, so the other results aren't lost. Calls that change data or must go in order may be better run one after another.
- **Source:** Parallel tool calling: Cut the latency, https://academy.claude.com/courses/tool-use-with-the-messages-api/parallel-tool-calling. Lesson text read in full.
- **Kind:** documented. Anthropic lesson; the timing is one demo on Sonnet 5, September 2026.
- **Current?** Current. The rest of this section does not cover parallel calls.
- **Find on page:** "takes 19.9 seconds, while parallel tool calls"

#### D19. Two Anthropic pages disagree on whether web search still gives citations when it filters its results, so look at a real reply
- **Track:** status: disputed | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 30d | about: api, search, citations | see: D6
- **What it says:** Newer versions of the web search tool have Claude run code to filter results before reading them, and this is on by default. An Academy lesson says the filtering doesn't currently return citations, so an app that shows answers to people should turn it off with `"allowed_callers": ["direct"]`, which can use more tokens. The tool's own documentation says citations are always enabled and mentions no gap. Both were read on the same day.
- **Source:** Web search: Answers from the sites you trust, https://academy.claude.com/courses/tool-use-with-the-messages-api/web-search, "Show which page backs each claim"; Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool, "Citations". Lesson read in full, documentation searched.
- **Kind:** documented. Two Anthropic pages that don't agree; not tested here.
- **Current?** Disputed: D6 follows the documentation page. Until they agree, check that real replies carry their sources.
- **Find on page:** "doesn't currently return citations" / "Citations are always enabled for web search"

#### D20. Claude can now keep working while a slow tool runs, but your app has to track, time and close every open call
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-09 | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, agents, harness, caching
- **What it says:** Since 9 December 2026 an app can answer a slow call (a test run, a build) at once with a "running" result and send the real one later. Claude carries on with other work, and calls a `wait` tool you declare when nothing is left to do. It is meant for tools that take minutes. The API runs nothing, times nothing out and doesn't list open calls. If a job is cancelled, write a failed result for it, or a resumed conversation may wait forever. It doesn't work in batches or with the SDK's tool runner, and a wait longer than the cache's life means paying to write the cache again, unless you send a small keep-alive request. It works on Opus 4.8 and newer models.
- **Source:** Async tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools; Async tools with other features, https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools-with-other-features; Manage async tool calls, https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-async-tool-calls; Keep agents working while they wait for tools, https://claude.com/resources/articles/async-tools. Prose read.
- **Kind:** documented. Anthropic on its own feature; no measured gain in speed or cost.
- **Current?** Current. Adds a second way of working to D1. Generally available on the Messages API, in beta on Managed Agents.
- **Find on page:** "your application answers the slow call right away"; "The API never requires a call to end"; "waiting for one tool no longer holds up the rest"

#### D21. With async tools, Claude can mistake text from elsewhere for a pending result, so approvals for risky steps must be enforced in your own code
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, prompt-injection, security
- **What it says:** While a call is running, text in another tool's output, or relayed in a user message, can look like that call's result, and Claude sometimes treats it as real; the docs say the API cannot prevent this. Claude may also call a risky tool before the approval it is waiting on has arrived. So the function behind a refund or deploy should refuse until your own records show approval, and should take payee, address or URL from those records rather than from Claude's call. Also keep third-party text inside `tool_result` blocks, label its origin, escape angle brackets, and don't count a user message holding only late results as the user's approval. The page gives no rate for how often the mistake happens.
- **Source:** Handle async tool output safely, https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-async-tool-output-safely. Read in full.
- **Kind:** documented. Anthropic describing a weakness of its own models and API, without numbers.
- **Current?** Current. A special case of G5 (treat outside content as data).
- **Find on page:** "Claude sometimes treats it as the real result"

#### D22. In Anthropic's tests, loading tools through tool search raised accuracy as well as saving context
- **Track:** status: partly | by: Anthropic (Bin Wu and others) | from: anthropic | published: 2025-11-24 | checked: 2026-12-28 | shelf: 365d | about: context, mcp, agents, opus-4, opus-4.5
- **What it says:** On MCP evaluations with large tool libraries, turning on tool search moved Opus 4 from 49% to 74% and Opus 4.5 from 79.5% to 88.1%. In the worked setup, context used before any work fell from about 77K tokens to 8.7K. A five-server example (58 tools) costs about 55K tokens before the conversation starts. The price is an extra search step, so it pays less with fewer than 10 tools or when every tool is used each session.
- **Source:** Introducing advanced tool use on the Claude Developer Platform, https://www.anthropic.com/research/advanced-tool-use, "Tool Search Tool". Read in full.
- **Kind:** measured. Anthropic's internal testing of its own feature; test sets and sample sizes not given.
- **Current?** The feature is current (D9 has the setup but no accuracy figures). The gains were shown only on Opus 4 and 4.5.
- **Find on page:** "Opus 4 improved from 49% to 74%"

#### D23. Example calls in a tool definition took complex parameter accuracy from 72% to 90% in Anthropic's test
- **Track:** status: partly | by: Anthropic (Bin Wu and others) | from: anthropic | published: 2025-11-24 | checked: 2026-12-28 | shelf: 365d | about: api, prompting, agents
- **What it says:** A JSON schema says what is valid but not the conventions: date format, ID style, when to fill optional or nested fields. Sample calls in `input_examples` show those, and in internal testing raised accuracy on complex parameter handling from 72% to 90%. The article advises one to five realistic examples per tool, varying from minimal to full, only where the schema leaves real doubt.
- **Source:** Introducing advanced tool use on the Claude Developer Platform, https://www.anthropic.com/research/advanced-tool-use, "Tool Use Examples". Read in full.
- **Kind:** measured. Anthropic internal test; model, task count and variance not given.
- **Current?** Puts a number behind the advice in D3. Not tested again on current models.
- **Find on page:** "from 72% to 90% on complex parameter handling"

#### D24. Letting Claude call tools from a script saves most when there are many separate lookups, and can cost more when calls come one or two at a time
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, pricing, tokens, mcp, security
- **What it says:** Anthropic's own results: on a project-management test with 75 tools, billed input fell about 38% with no change in accuracy; on customer-service tasks that make a call or two per turn, scores were the same and cost rose about 8%. In real use, the page says, requests with 10 to 49 tool definitions typically save 20% to 40%. In 2025 tests on complex research, tokens fell from 43,588 to 27,297. There are traps. The setting that names who may call a tool guides Claude but doesn't block direct calls, so it is no security barrier. A call that takes over about 4 minutes times out. Tools from the MCP connector can't be used this way, and the feature isn't eligible for zero data retention.
- **Source:** Programmatic tool calling, https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling, read in full apart from code samples; Introducing advanced tool use on the Claude Developer Platform, https://www.anthropic.com/research/advanced-tool-use (24 November 2025), "Programmatic Tool Calling".
- **Kind:** measured. Anthropic testing its own feature; sample sizes and uncertainty not given.
- **Current?** Current. The example in D9, where input tokens fell about 97%, is a best case, 40 lookups that did not depend on each other.
- **Find on page:** "reduced billed input tokens by roughly 38 percent"; "cost roughly 8 percent more"; "times out after about 4 minutes"; "from 43,588 to 27,297 tokens"

#### D25. For computer use, shrink screenshots yourself and put the instruction before the picture
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: computer-use, vision, api, prompting
- **What it says:** The current computer use tool rejects a screenshot larger than the model's image limit instead of shrinking it. Shrink it in your code, remember the scale, and convert Claude's click positions back. Anthropic's May 2026 guide says to start at 1280x720. The docs page suggests 1024x768 or 1280x720 for desktop tasks and 1280x800 or 1366x768 for web apps. Put the text instruction first and the screenshot after it, because Claude then knows what to look for; that is the reverse of the general advice for pictures (C6).
- **Source:** Computer use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool (image sizing and prompt order); Best practices for computer and browser use with Claude, https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude, "Getting started" and "Content ordering" (13 May 2026). Guide read in full, docs page searched.
- **Kind:** documented. Anthropic advice, no figures given.
- **Current?** Current. The guide's warning that images are silently shrunk applies to the older tool. Extends D8.
- **Find on page:** "the API doesn’t downscale images for you"; "place the instruction text before the screenshot image"

#### D26. Browser use is a 27-tool client toolset that reads page structure as well as pixels, and costs about 6,600 input tokens just to declare
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, browsers, computer-use, tokens
- **What it says:** One `browser_toolset_20260801` entry gives Claude 27 tools by default (31 with the optional ones), including accessibility-tree reads, element references and screenshots; your app runs every call in its own browser. The docs advise it when a task stays in webpages and means acting on them or the pages need JavaScript, computer use for a whole desktop, and web fetch or search for just reading. Element references survive layout shifts, and reading the tree often costs fewer tokens than a screenshot; canvas, video and cross-origin frames still need coordinates. The default declaration adds about 6,600 input tokens per request before any page content. It is ZDR eligible, not HIPAA eligible, and the page says it is not available in Claude Managed Agents.
- **Source:** Browser use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool, introduction, "Targets and coordinates", "Pricing". Main prose read; code samples skipped.
- **Kind:** documented. Anthropic docs.
- **Current?** Current. Gives the detail on browser use that D8 lacks.
- **Find on page:** "adds about 6,600 input tokens to a request"

#### D27. Anthropic scans what its own computer and browser tools return for hidden instructions, but not what a homemade tool returns
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: computer-use, browsers, prompt-injection, security, api
- **What it says:** The docs say Claude sometimes follows instructions written on a page even against yours. With Anthropic's own computer use and browser use tools, classifiers scan each result and, on a suspected attack, steer Claude to check whether the instruction really came from you. The May guide says screenshot and click tools you define yourself don't get this. It doesn't replace a separate machine, limited accounts and a person's confirmation before anything that can't be undone. Running code on a page and uploading files are off by default in the browser tool, because they widen what a hostile page can do.
- **Source:** Browser use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool, "Security considerations"; Computer use tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool; Best practices for computer and browser use with Claude, https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude, "Improving safety". Those sections read.
- **Kind:** documented. Anthropic on its own defense; no catch rate given.
- **Current?** Current. Adds to D8 and G5.
- **Find on page:** "classifiers automatically scan what the browser returns"; "don't currently run on your requests"

#### D28. Choose MCP tools, resources or prompts by who decides to use them, and by which apps will connect
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, claude-code, claude-app
- **What it says:** Make a tool for any action and for data Claude looks up mid-task (even read-only data that changes, such as room availability), a resource for data a person already knows they want to attach, and a prompt for a message sent often. Claude Code and the Claude app support all three, and in Claude Code Claude can also list and read resources itself, so nothing it shouldn't read belongs in one. An app using the API's MCP connector gets tools only, so data it needs must be offered as a tool.
- **Source:** Choose between MCP tools, resources, and prompts, https://academy.claude.com/courses/build-an-mcp-server/choose-a-tool-a-resource-or-a-prompt. Read in full.
- **Kind:** documented. Anthropic course.
- **Current?** Current. Makes the three kinds in D12 a practical choice; the tools-only limit is D11.
- **Find on page:** "Claude can find and read resources itself"

#### D29. An API key on an MCP server only keeps outsiders out; use OAuth when a tool must know who the user is
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, security, claude-app
- **What it says:** Claude accepts three options for a remote server: none (only if every tool is safe for anyone on the internet), an API key, or OAuth. On Team and Enterprise plans an Owner enters one API key that all members share, so it can't identify a person, and passing the name as a tool input lets staff act as each other. The server itself must check the secret on every request, and with OAuth must also check what that person may do, since many identity providers let anyone sign up. It must not pass the user's token on to another API. The recommended way for an identity provider to recognize apps is Client ID Metadata Documents; Dynamic Client Registration still works but is deprecated in the MCP specification.
- **Source:** Choose a sign-in option for your MCP server, https://academy.claude.com/courses/build-an-mcp-server/choose-how-people-sign-in. Read in full.
- **Kind:** documented. Anthropic course.
- **Current?** Current. D11 covers only the side that connects to a server.
- **Find on page:** "don't rely on an API key to identify a person"

#### D30. MCP no longer has sessions, so tools that build on each other should pass an explicit ID
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, security
- **What it says:** The tool that creates a record (an event, a cart) returns a handle, and every later tool takes it as input; Claude carries it in the conversation. Without one the server has to guess, for example by taking the most recent record, and can change the wrong one. A hosted server should keep records in a database shared by all copies, state any expiry in the tool description, and check who may use each handle. With no user accounts, anyone holding a handle can use it, so make it hard to guess and time-limited. A tool that lists a person's records lets a new conversation find them again.
- **Source:** Pass data from one MCP tool to another, https://academy.claude.com/courses/build-an-mcp-server/keep-state-without-a-session. Read in full.
- **Kind:** documented. Anthropic course, following the MCP specification.
- **Current?** Current. The practical result of the removal of session IDs noted in D12.
- **Find on page:** "the current version has no MCP sessions"

#### D31. Progress updates keep a long MCP tool alive in Claude Code, but the Claude app cuts it off at four minutes anyway
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 30d | about: mcp, limits, claude-code, claude-app
- **What it says:** Claude Code ends an MCP tool call that sends neither progress nor a result for five minutes over HTTP, or 30 minutes over stdio; each progress notification resets the clock. The Claude app on web and desktop instead limits the total time of a remote tool call to four minutes. For the app, return before four minutes, say what is left, and have the next call skip finished work. A tool that sends progress while waiting on something else needs its own maximum wait.
- **Source:** Keep long-running MCP tools from timing out, https://academy.claude.com/courses/build-an-mcp-server/report-progress-from-a-long-running-tool. Read in full.
- **Kind:** documented. Anthropic course on its own products; defaults can change.
- **Current?** Current. Defaults like these can change.
- **Find on page:** "for a remote MCP server, the limit is four minutes"

#### D32. The SDK's tool runner runs the tool loop and passes errors back to Claude, but write your own loop when a person must approve a call
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, harness, permissions
- **What it says:** The tool runner (beta, in every Anthropic SDK except Rust) runs the tools Claude asks for, keeps the history, and turns a crash in a tool into an `is_error` result carrying the error's message. It repeats until a reply has no tool call, so set `max_iterations` to cap it. The docs say to write the loop yourself when you need human approval, custom logging or conditional execution. It can't use async tools (D20). Where message threads are available it uses one by default, which blocks edits to the system prompt or tools during the run and makes a client-side fallback retry (C24) fail; you can create the runner without a thread. For logging alone there is also middleware: your own code wrapped around every attempt, automatic retries included. Register it after the fallback add-on if it should see fallback retries too.
- **Source:** Tool runner (SDK), https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner; SDK middleware, https://platform.claude.com/docs/en/cli-sdks-libraries/middleware; Client-side fallback reference, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/client-side-fallback/reference, "Message threads". Prose read in full.
- **Kind:** documented. Anthropic on its own SDKs. The advice on registering a logger is this reader's inference from the middleware page's ordering rules.
- **Current?** Current; the runner is in beta. Extends D18 and D20. Approvals enforced in your own code: D21.
- **Find on page:** "need human-in-the-loop approval"; "Middleware runs on each attempt"

#### D33. A "think" tool raised Claude 3.7 Sonnet's score on a hard policy test mainly when it came with worked examples; Anthropic now recommends built-in thinking in most cases
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-03-20 | checked: 2026-12-28 | shelf: 365d | about: thinking, agents, api, prompting, sonnet-3.7 | see: C8
- **What it says:** The tool only logs a thought, giving Claude a place to stop and reason between tool calls. On a simulated airline customer-service test, the share of tasks passed in one try was 0.33 with nothing (0.37 in the post's text), 0.40 with the bare tool, 0.41 with extended thinking, and 0.57 to 0.58 with the tool plus a prompt giving examples of how to reason about the policy. On an easier retail test the bare tool scored 0.81 against 0.78. Anthropic found no gain for single or parallel tool calls or for simple instructions. A note dated 15 December 2025 recommends extended thinking instead in most cases.
- **Source:** The "think" tool: Enabling Claude to stop and think in complex tool use situations, https://www.anthropic.com/research/claude-think-tool, "Extended thinking update", "Performance on τ-Bench" and "When not to use the 'think' tool". Read in full.
- **Kind:** measured. Anthropic testing its own model on the public tau-bench test; no error ranges on these scores.
- **Current?** The tool is mostly overtaken by thinking that is built in and works between tool calls (C8). That worked examples of the reasoning helped most was shown on Claude 3.7 Sonnet and has not been retested here. Extended thinking was not run with the same examples, so the test doesn't show the tool beats thinking.
- **Find on page:** "we recommend using that feature instead of a dedicated think tool"; "0.570 on the pass^1 metric"

#### D34. Letting Claude filter web search results with code raised accuracy in Anthropic's test, but made Opus 4.6 cost more
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-02-17 | checked: 2026-12-28 | shelf: 365d | about: api, search, context, pricing, opus-4.6, sonnet-4.6 | see: D19
- **What it says:** With "dynamic filtering", Claude writes code that trims web results before they enter its context. With no other tools on, accuracy on BrowseComp (finding one hard-to-find fact) went from 33.3% to 46.6% on Sonnet 4.6 and from 45.3% to 61.6% on Opus 4.6. On DeepsearchQA (finding many answers) the F1 score, which balances right answers against missed ones, went from 52.6% to 59.4% and from 69.8% to 77.3%. Input tokens fell 24% on average, but once tokens are weighted by price the total fell for Sonnet 4.6 and rose for Opus 4.6. Anthropic advises testing cost on your own searches.
- **Source:** Increase web search accuracy and efficiency with dynamic filtering, https://claude.com/resources/articles/improved-web-search-with-dynamic-filtering, "Evaluating Claude's ability to search the web". Read in full.
- **Kind:** measured. Anthropic testing its own tool on its own models, on two benchmarks; no error ranges.
- **Current?** Filtering is still the default on newer versions of the tool, but these figures are only for the 4.6 models, since overtaken. Whether filtered searches return citations is disputed (D19), and filtering loses zero data retention (D37).
- **Find on page:** "from 45.3% to 61.6%"; "but increased for Opus 4.6"

#### D35. An allowlist in your bash tool's code only catches obvious mistakes; the real limit on Claude's commands is an isolated container or machine
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, security, harness
- **What it says:** With the bash tool Claude only asks for a command; your code runs it. The docs prefer a list of allowed commands to a list of banned ones, but say their own sample check misses an operator glued to a word, such as `cat data.txt|grep x`. So run the whole session in a container or virtual machine. Also set a timeout that kills the shell and everything it started, cut long output yourself (the API rejects an oversized request), remove secrets from output, and log every command. Programs that wait for typing, such as vim or a password prompt, don't work.
- **Source:** Bash tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/bash-tool, "Implement the bash tool", "Security" and "Limitations". Those sections read, code samples skimmed.
- **Kind:** documented. Anthropic on its own tool.
- **Current?** Current; the tool version is `bash_20250124`.
- **Find on page:** "tripwire for obvious mistakes, not an enforcement boundary"

#### D36. You can stream a long tool input as Claude writes it, but then nobody has checked that the JSON is complete or valid
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, harness
- **What it says:** Normally the API holds each part of a tool call until Claude has finished it and it has been validated, so a long document or code file shows nothing until then. Setting `eager_input_streaming: true` on your own tool sends the pieces at once. Your code must then cope with invalid JSON, including input cut off at `max_tokens`; if you can't use it, return the raw text to Claude in a `tool_result` marked `is_error`. Tools with `strict` on may still arrive in large pieces or all at the end, and can be cut short, so run one only when the stop reason is `tool_use`.
- **Source:** Fine-grained tool streaming, https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming. Prose read in full.
- **Kind:** documented. Anthropic on its own API; no timing figures given.
- **Current?** Current: the live page said this on 28 December 2026. The strict-tool warning goes with D16.
- **Find on page:** "the accumulated string might not be valid JSON"

#### D37. The newer web search and web fetch tools fall outside zero data retention unless you turn their result filtering off
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, search, privacy
- **What it says:** The basic versions (`web_search_20250305` and `web_fetch_20250910`) qualify for zero data retention, the arrangement where Anthropic doesn't keep a company's prompts and replies. Versions from 20260209 on filter results by running code, and by default don't qualify. To use one anyway, set `"allowed_callers": ["direct"]` on the tool, which turns the filtering off.
- **Source:** Server tools, https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools, the section on Zero Data Retention.
- **Kind:** documented. Anthropic on its own data rules.
- **Current?** Current. For companies with such an arrangement (I9). The same setting is the suggested fix for missing citations (D19).
- **Find on page:** "are not ZDR-eligible by default"

#### D38. With async tools, a wordy "running" reply can pass for the finished result, and Claude may call the tool twice, so keep it short and make repeat calls safe
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, harness, haiku-5.5
- **What it says:** In the first result say only that the work is running, plus a job ID. In rare cases Claude calls the same tool again and doesn't use the late result, so where a second run would cost money or change something, return the job already running. Claude can also end its turn while a job runs; a loop that stops there never delivers the result. Only custom tools you define can be async, so slow shell commands need a custom tool of their own. On Haiku 5.5, send a late result in a separate request from the user's text, because it disregards the result more often when they come together.
- **Source:** Make tool calls async, https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async. Main rules read, code skipped.
- **Kind:** documented. Anthropic on its own API; no rates given.
- **Current?** Current. Practical additions to D20 and D21.
- **Find on page:** "reads like a final outcome"; "disregards a late result more often"

#### D39. The SDK's website check for browser use covers only Claude's `navigate` calls, not clicks, forms or redirects, so block hosts at the network too
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, browsers, computer-use, security, prompt-injection
- **What it says:** Anthropic's SDKs can run the browser loop using a driver you write or one from a provider (Browser Use, Browserbase, Daytona and E2B publish them). The `url_policy` function you supply sees only the address in a `navigate` call. A link Claude clicks, a form it submits, a redirect or a script on an allowed page can still reach a host you meant to refuse. The docs say to add outgoing-network rules to the container and use a separate container or virtual machine for each session. With a hosted browser the provider controls the network, so your own network rules don't apply. A `javascript:` address passed to `navigate` runs code on the page even when the script tool is off, so your driver must refuse it.
- **Source:** Browser and computer use with the SDK toolsets, https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-sdk, "Write a URL policy", "Put egress policy on the container" and "Remote and hosted browsers". Prose of those parts read, code samples skimmed.
- **Kind:** documented. Anthropic on its own SDK.
- **Current?** Current. Adds to D26 and D27.
- **Find on page:** "It isn’t a network control"; "Your driver must refuse javascript: URLs"

#### D40. In browser use, an approval step can't pick out purchases or sent messages, because they are ordinary clicks and typing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, computer-use, permissions, security, agents
- **What it says:** In the SDK toolsets a purchase, a sent message or accepted terms goes through `left_click` or `type`, so the `confirm` function you write can't recognize one by the tool's name. To have a person approve them you must ask about those tools too. In computer use, `confirm` gets the tool and its input but not the screen, so it can't tell what a click will do. An approval also covers the page as last reported, which can change before the call runs. For a desktop, the docs suggest approving only the harmless tools automatically (screenshot, zoom, cursor position, wait) and asking about everything else.
- **Source:** Browser and computer use with the SDK toolsets, https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-sdk, "Gate consequential members" and "Run the computer toolset safely". Those sections read.
- **Kind:** documented. Anthropic on its own SDK.
- **Current?** Current. A limit on the approvals that D21 and D32 recommend.
- **Find on page:** "so confirm can’t pick them out by name"

#### D41. MCP tunnels let Claude reach MCP servers inside a private network without opening it to the internet, but on the API this is only a research preview
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, mcp, security, privacy
- **What it says:** Two programs run inside your network: a connector from Cloudflare, which only makes outgoing connections, and an Anthropic proxy that passes each request to the right server. Managed Agents or the Messages API can then call those servers. Requests and replies are encrypted as far as your proxy, so Cloudflare sees when and how much is sent but not the contents. The tunnel doesn't sign in to your servers, so each still needs its own sign-in such as OAuth. It works only on the Claude API itself, not through other clouds, and doesn't qualify for zero data retention or health-data (HIPAA) use. Claude Enterprise sets up a separate tunnel for claude.ai.
- **Source:** MCP tunnels on Claude Platform, https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-platform/overview, "How it works", "Security model" and "Availability". Prose read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current, in research preview, so details may change. Goes with D11, whose connector otherwise needs a server reachable from outside.
- **Find on page:** "Three independent layers protect every request"

#### D42. An MCP tunnel doesn't prove a request came from Anthropic, and someone with stolen setup credentials can pose as your proxy
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, security, claude-app, connectors
- **What it says:** From Anthropic's list of threats that remain in the Claude Enterprise version: a stolen connect token together with either a setup token or a private key, or an Owner's claude.ai account alone, is enough to run a proxy Anthropic trusts and read your requests, including OAuth tokens. Anthropic sends no email when a certificate authority (the file that decides which proxy is trusted) is added, and an added one stays trusted after the token that added it is revoked. So revoke the setup token after setup and check the list on a schedule. Claude can call a server for any member, so set who may use it on the server itself, and have every server check its callers.
- **Source:** MCP tunnel security model in Claude Enterprise, https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/claude-enterprise/security. Read in full.
- **Kind:** documented. Anthropic on the limits of its own product.
- **Current?** Current. Written for the Claude Enterprise tunnel; the API one in D41 has its own security page, not read here.
- **Find on page:** "Anthropic sends no email about a CA change"

#### D43. Version 2 of the MCP Python SDK renamed FastMCP to MCPServer, so code from version 1 tutorials fails at the import
- **Track:** status: current | by: Model Context Protocol project; Anthropic (Claude Academy) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, protocols, learning-with-ai
- **What it says:** Version 1 code starts with an import of `FastMCP` from `mcp.server.fastmcp`. On version 2 that gives a "No module named" error; the class is now `MCPServer`. To follow version 1 code as written, install `"mcp[cli]<2"`; otherwise use the project's migration guide. The Academy's older MCP course is version 1. A separate project that is itself called FastMCP still exists.
- **Source:** Migration guide, https://py.sdk.modelcontextprotocol.io/migration/, "FastMCP renamed to MCPServer", that section only; Defining tools with MCP (Introduction to Model Context Protocol, lesson 3), https://academy.claude.com/courses/introduction-to-model-context-protocol/defining-tools-with-mcp, read in full; MCP Python SDK README, https://github.com/modelcontextprotocol/python-sdk.
- **Kind:** documented. The SDK's own guide, and an Anthropic course that says the same.
- **Current?** Current. The course is retiring (H7).
- **Find on page:** "FastMCP renamed to MCPServer"; "Version 2 renamed FastMCP to MCPServer"

### E. Context, caching, batches, files and citations

#### E1. The context window holds everything, previous thinking now counts, and quality drops as it fills
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, long-context, tokens
- **What it says:** The window holds the system prompt, all messages (including tool results, images and documents), tool definitions and Claude's output including thinking. On current models (Opus 4.5 and later, Sonnet 4.6 and later, Haiku 5.5, Fable and Mythos 5.x) earlier thinking blocks are kept by default and count as input. Current models have 1M tokens by default (about 555K words on the newer tokenizer). "Context rot": accuracy and recall fall as tokens grow, so what's in context matters as much as how much fits. Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5 see a running token count; Opus 4.7 and later, Sonnet 5.5, Fable 5.2 and Haiku 5.5 (among others) don't, and task budgets fill that gap. Caching lowers price but not how much counts toward the window.
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows (summarized fetch); Models overview, footnote on context window (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. How this plays out in long chats is in `Long chats and context.md`. **28 December 2026:** The main points hold, but the page now says only Sonnet 4.5 and Haiku 4.5 see a running token count, not Sonnet 5 or Sonnet 4.6 (https://platform.claude.com/docs/en/build-with-claude/context-windows, "Context awareness"). Sonnet 4.5 has since been retired (B10), which leaves Haiku 4.5. Kept thinking is billed again as input at its full length, even when you see only an empty block. In Anthropic's example on Opus 5.5, a first request had 64 input and 505 output tokens, 163 of them hidden thinking, and the follow-up had 583 input tokens (Thinking context and caching, https://platform.claude.com/docs/en/build-with-claude/thinking/reference/context-and-caching).
- **Find on page:** "Only Claude Sonnet 4.5 and Claude Haiku 4.5 have context awareness"; "accuracy and recall degrade, a phenomenon known as context rot"
- **Bears on:** A 1M window is not a reason to load everything (see E2).

#### E2. The four context patterns: load just in time, compact, cache, and remember, layered together
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: context, caching, compaction, memory
- **What it says:** Just-in-time context (a design choice: give Claude a lookup tool for the building-code section it needs rather than the whole code book); server-side compaction (summarize old turns automatically past a threshold); prompt caching (reuse stable parts at a fraction of the price); the memory tool (Claude reads and writes a memory folder through tool calls; you own the storage; the API tells Claude to check memory first). Each handles a different failure: cost, window size, or forgetting between sessions. Production apps usually layer all four; Managed Agents ship with caching and compaction on by default. "The goal is to fit the right things in."
- **Source:** Context management, https://academy.claude.com/courses/claude-platform-101/context-management (lesson). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** The patterns are current; the code uses an older compaction header (`compact-2026-01-12`) on Opus 5. The memory tool's details are in `Files, memory and organization.md`, B4.
- **Bears on:** Any long-running assistant: decide what lives in the prompt, what is fetched on demand, and what is saved between sessions.

#### E3. [Partly unconfirmed 28 Dec 2026] Compaction now comes in several kinds; test the summary on real conversations because it is lossy
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, context, api
- **What it says:** On-demand compaction (beta, `compact-2026-09-04`): you decide when, and send the returned compaction block in place of the old messages; the docs say to use it wherever available. Threshold compaction: the API compacts inside the request that crosses a token trigger. Background: the summary is made while work continues. Keep-recent-turns: older turns summarized, the last few kept word for word. You can supply your own summary prompt (on-demand) when the default drops what later turns need. Pitfalls: summaries can omit needed details, and the page says to test the default summary against real conversations; thinking blocks in reinserted turns need care; on-demand pauses the conversation unless run in the background.
- **Source:** Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction (summarized fetch); Features overview, compaction rows (raw text read); release notes 14 September 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Anthropic recommends server-side compaction over SDK compaction, and API version 2026-10-21 removed client-side compaction from the tool runner. What a summary should preserve is in `Current models.md`, G12, and `Files, memory and organization.md`, C6. **28 December 2026:** The kinds of compaction still hold, but the advice to test the default summary on real conversations is no longer on the overview (https://platform.claude.com/docs/en/build-with-claude/compaction) or on its on-demand, threshold, background, keep-recent-turns and preserved-thinking pages. The overview now says only to write your own prompt when the default summary drops something a later turn needs. Testing is still sensible, but don't quote it as Anthropic's current advice. The page still recommends on-demand compaction where it is available; Opus 5.6 writes longer summaries, so leave room for them. How to run the background and keep-recent-turns kinds is in E14.
- **Find on page:** "when the default summary drops something a later turn needs"; "Use on-demand compaction wherever it is available"
- **Bears on:** Long agent tasks: write a custom summary prompt that keeps decisions and user wording exactly (helper's inference, consistent with those findings).

#### E4. Context editing clears old tool results or thinking by rule; it costs cache writes, so clear in big chunks
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, caching, api | see: B12
- **What it says:** Beta. Tool-result clearing replaces the oldest tool results with placeholders (default trigger 100,000 input tokens, keep the last 3); thinking clearing sets how many recent turns keep their thinking. Your client keeps the full history. Claude gets a warning before clearing and can save to memory first. Each clear invalidates the cache, so use `clear_at_least` to make each clear worth the write. Anthropic recommends server-side compaction for most long conversations and context editing when you need fine control over what's removed.
- **Source:** Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta header dated 2025-06-27). **28 December 2026:** Still right except for the warning: Opus 5.6 and Sonnet 5.6 don't get one before results are cleared, so test that nothing needed is lost.
- **Find on page:** "server-side compaction is generally preferred"
- **Bears on:** Agents that read many files or pages whose raw contents aren't needed later.

#### E5. Prompt caching: put stable content first, keep it byte-identical, and watch for silent misses
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: caching, api, pricing
- **What it says:** The cached prefix runs tools, then system, then messages; a change at one level invalidates it and everything after. Automatic caching (one top-level `cache_control`) is the recommended start; explicit breakpoints (up to 4) give control. Minimum cacheable length is 512 tokens on current models (shorter prompts silently don't cache). The 5-minute cache refreshes free on each use; use the 1-hour cache when requests come 5 to 60 minutes apart. Invalidators: any tool definition change; system prompt changes; changes to `tool_choice`, images, thinking settings, effort or speed; editing earlier messages. Pitfalls: a timestamp or per-request detail before the breakpoint means you pay a write every time and never read; fanning out parallel requests before the first one has started writing; unstable JSON key order. If both cache counters in `usage` are 0, nothing cached. Cache diagnostics (now generally available) reports where the prefix changed. Pre-warm with `max_tokens: 0`. Cached reads don't count toward input rate limits.
- **Source:** Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching (summarized fetch); Rate limits, https://platform.claude.com/docs/en/api/rate-limits (summarized fetch); release notes 23 September 2026. Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this, and the 512-token minimum covers the 5.6 models. Older ones need more: 1,024 tokens on Sonnet 5, Sonnet 4.6 and Opus 4.8, 2,048 on Opus 4.7, and 4,096 on Haiku 4.5, Opus 4.5 and Opus 4.6. Also, two easy ways to miss the cache are in E12 and E13, and how to use cache diagnostics is in E15.
- **Find on page:** "You can define up to 4 cache breakpoints"; "cache_read_input_tokens (tokens read from cache)"
- **Bears on:** Caching is usually the biggest cost lever (G8). Design prompts so the changing part (the user's question, today's date) comes last (helper's inference from the pitfalls).

#### E6. The Batch API halves the price for anything nobody is waiting on
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, pricing, evals
- **What it says:** Up to 100,000 requests or 256 MB per batch; most finish within an hour, all within 24 hours or they expire; results kept 29 days; 50 percent off, stacking with caching (cache hits best-effort, typically 30 to 98 percent). Results come back in any order, matched by a unique `custom_id`. Validation errors appear only after the batch ends, so test request shapes on the normal API first. Not supported: streaming, fast mode, fallbacks. Failed or expired requests aren't billed. Uses: evaluations, moderation, bulk analysis or summaries, bulk generation.
- **Source:** Batch processing, https://platform.claude.com/docs/en/build-with-claude/batch-processing (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this, including the 30 to 98 percent cache hit range, which it says depends on traffic patterns (https://platform.claude.com/docs/en/build-with-claude/batch-processing); async tools and resumable replies don't work in batches.
- **Find on page:** "cache hit rates ranging from 30 percent to 98 percent"; "limited to either 100,000 Message requests or 256 MB"; "Batch results are available for 29 days after creation"
- **Bears on:** Running an eval, grading a class set of responses, or processing a folder of documents overnight.

#### E7. The Files API: upload once, refer by ID, and never trust a file ID that came from a user
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, data, security
- **What it says:** Generally available (no beta header needed). Documents (PDF, plain text) go in `document` blocks; images in `image` blocks; data files to code execution via `container_upload`; convert .docx and .xlsx to PDF or text first. 500 MB per file, 1 TB per organization; files can't be edited; optional expiry from 1 hour to 90 days. File operations are free; file content used in a request is billed as input. Only files made by skills or code execution can be downloaded. Files belong to the workspace, not to your app's users, so keep your own mapping of which user owns which file and never accept file IDs from users.
- **Source:** Files API, https://platform.claude.com/docs/en/build-with-claude/files (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (out of beta). **28 December 2026:** The limits and the warning about file IDs are still on the page.
- **Find on page:** "never accept file IDs from untrusted sources"; "Maximum file size: 500 MB for each file"
- **Bears on:** Multi-user apps: a user-supplied file ID could expose another user's file.

#### E8. Citations ground answers in your documents more reliably than asking for quotes, and the quoted text is free
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: citations, api, accuracy
- **What it says:** Turn citations on per document (all or none). Plain text and PDFs are split into sentences; custom content blocks are cited as you chunked them. The API returns valid pointers to exact passages, Anthropic's tests found more relevant quotes than prompting for them, and `cited_text` doesn't count as output tokens. Citations can't be combined with structured outputs; for structured fields with citations, ask for one `field: value` line per field and parse it. Put each retrieved chunk in its own document; cache large documents; check every field has a citation.
- **Source:** Citations, https://platform.claude.com/docs/en/build-with-claude/citations (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this.
- **Find on page:** "for convenience and does not count toward output tokens"
- **Bears on:** Research or study tools that answer from a set of sources: citations make claims checkable (see also `Accuracy, invention and sources.md`).

#### E9. Task budgets tell Claude how many tokens it has for a whole agent turn so it can pace itself
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, context, agents, tokens
- **What it says:** Beta (`task-budgets-2026-03-13`). A soft, advisory budget across one agentic turn (thinking, tool calls, results, output), with a countdown Claude can see; `max_tokens` stays the hard cap per request. Minimum 20,000 tokens; too small causes early stops or refusals; changing it invalidates the cache. Supported on Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable/Mythos 5.x; not in Claude Code, Cowork or Managed Agents (which have dollar session budgets instead).
- **Source:** Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets (summarized fetch); Features overview, "Session budgets" row (raw text read). Live docs, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta. **28 December 2026:** Still in beta with the same 20,000-token minimum, and now supported on Opus 5.6.
- **Find on page:** "The minimum accepted task_budget.total"; "Task budgets are a soft hint, not a hard cap"
- **Bears on:** Keeping an agent's cost predictable.

#### E10. Switching to a cheaper model mid-conversation can cost more, because each model has its own cache
- **Track:** status: partly | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-04-30 | checked: 2026-12-28 | shelf: 120d | about: caching, pricing, subagents, claude-code, opus-5.6, haiku-5.5 | see: C12
- **What it says:** The Claude Code team's example: 100k tokens into an Opus conversation, sending an easy question to Haiku would cost more than letting Opus answer, since Haiku has to rebuild the cache. To use another model, hand a subagent a written brief; Claude Code's Explore agents run on Haiku this way. The team alerts on cache hit rate and declares incidents when it drops.
- **Source:** Lessons from building Claude Code: Prompt caching is everything, https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything, "Don't change models mid-session". Read in full.
- **Kind:** opinion. An Anthropic engineer on experience building Claude Code; the cost example has no figures.
- **Current?** In part. Each model still has its own cache, but the April example no longer always holds. By this folder's own arithmetic from list prices on 28 December 2026, 100,000 tokens cost about $0.02 to read from Opus 5.6's cache, and about $0.0125 to write into Haiku 5.5's. So the switch can now be cheaper up to 100,000 tokens. Above that Haiku's input price is five times higher, about $0.06 for the same amount, and the switch costs more. Output and any switch back are not counted. Adds to E5, and C12 covers the reasoning lost in a switch.
- **Find on page:** "Prompt caches are unique to models"

#### E11. A separate summarizing call pays full price for the whole history; compact by appending to the parent request
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-04-30 | checked: 2026-12-28 | shelf: 120d | about: compaction, caching, harness
- **What it says:** A summary call with its own system prompt and no tools shares no prefix with the conversation, so none of the cache applies, and it is most expensive exactly when history is longest. Claude Code instead keeps the same system prompt, tools and messages and appends the compaction instruction as a new user message. This needs spare room in the window for that message and the summary. The same rule applies to any side task forked from a conversation.
- **Source:** Lessons from building Claude Code: Prompt caching is everything, https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything, "Compacting without breaking the cache". Read in full.
- **Kind:** documented. Anthropic describing its own harness.
- **Current?** For anyone writing their own compaction. The API's built-in kinds (E3) are the alternative.
- **Find on page:** "the solution: cache-safe forking"

#### E12. The five-minute cache clock starts when a request starts, so slow replies and slow tools use up the time
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: caching, pricing, subagents, api
- **What it says:** The clock runs from the start of the last request that used the cache, not from the end of the reply. If Claude takes four minutes to answer, the person has about one minute to send the next message. An agent held up longer than that by a tool or a helper pays to write everything again at 1.25 times the input price, instead of the much lower read price. The fixes are the one-hour cache (twice the input price to write), or a small keep-alive request with `max_tokens: 0`. The cost page suggests the one-hour cache once about 1 turn in 20 follows a pause of between five minutes and an hour, provided few pauses run over an hour. It adds that on Fable 5.2, Fable 5.1, Opus 5.5 and Sonnet 5.5, keeping the five-minute cache warm can cost less.
- **Source:** Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching, "How prompt caching works"; Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence, "Pick the cache duration". Those sections read.
- **Kind:** documented. Anthropic on its own billing. The 1-in-20 rule rests on its own tests with Sonnet 5.5 and Opus 5.5.
- **Current?** Current. Sharpens E5.
- **Find on page:** "The lifetime is measured from the start of the request"; "once about 1 turn in 20 follows a pause"

#### E13. Adding 20 or more blocks in one turn, such as 25 documents, can miss the cache and bill the whole conversation again
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, caching
- **What it says:** The API looks back only 20 positions from each cache marker for something it saved earlier. Each document is one block, so a person who attaches 25 at once pushes the saved part out of reach and everything is written again. The fix is a second marker on Claude's previous reply. On the Claude API, a run of parallel tool calls counts as one position, and so does a run of their results, so those alone don't cause it.
- **Source:** Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching, "How automatic prefix checking works"; Cache a conversation that has many turns, https://academy.claude.com/courses/give-claude-the-right-context/cache-a-long-conversation, "Fix caching when it stops working". Read.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current. Adds to E5.
- **Find on page:** "The lookback window is 20 blocks"; "only among the last 20 content blocks"

#### E14. Summarizing in the background, or keeping the last few turns word for word, is something your own code arranges
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, context, api, thinking
- **What it says:** Both build on on-demand compaction (beta, `compact-2026-09-04`). In the background: send the summary request on a copy of the history and carry on with the full one. When the summary arrives, replace exactly the messages you sent and keep everything added since. Start while there is still room for new turns, and don't start a second request until the first is swapped in or has failed. To keep recent turns: no setting does it, so you pick a cut, send only the older messages to be summarized, and put the rest after the summary. Never split a tool call from its result. Thinking in the kept turns stays valid only if the API wrote the summary on a model that preserves thinking, `system` and `tools` are the same throughout, and the kept turns follow directly and unaltered. If your own code writes the summary, remove the kept turns' thinking or send `drop_block` (C27).
- **Source:** Compaction in the background, https://platform.claude.com/docs/en/build-with-claude/compaction-background; Compaction that keeps recent turns, https://platform.claude.com/docs/en/build-with-claude/compaction-keep-recent-turns; Compaction and preserved thinking, https://platform.claude.com/docs/en/build-with-claude/compaction-thinking-blocks. Prose read in full.
- **Kind:** documented. Anthropic on its own API, beta.
- **Current?** Current. Adds the how to the kinds listed in E3.
- **Find on page:** "No parameter sets which turns are kept"; "runs while the conversation continues on its full history"; "system and tools don’t change"

#### E15. Cache diagnostics names the first thing that changed between two requests: the model, system prompt, tools or messages
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: caching, api, monitoring
- **What it says:** Add `diagnostics` to every request, with `previous_message_id` set to the last reply's ID (null on the first turn). The reply says `model_changed`, `system_changed`, `tools_changed` or `messages_changed`, with a count of the cache tokens missed. It names only the earliest difference, so fix that and look again. If it finds no difference but little or nothing was read from the cache, the saved copy had expired or the prompt was too short to cache. A change to `tool_choice`, thinking, output settings or beta headers comes back only as `unavailable`, and so can a change deep in a very long conversation. The API keeps hashes and token estimates, not your text, for a short time and within one workspace. It is on the Claude API and the Anthropic-managed Google Cloud version, not Managed Agents.
- **Source:** Cache diagnostics, https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics. Prose read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current, generally available. Gives the detail behind the mention in E5.
- **Find on page:** "reports the earliest divergence only"; "identifying exactly where the prompt prefix diverged"

#### E16. Results from Anthropic's own tools are cached for five minutes, even if every cache marker you set says one hour
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, caching, pricing, search
- **What it says:** If a request has at least one `cache_control` marker and Claude uses web search, web fetch or code execution, the API adds its own cache point after the result, so the next step within the same request can read it cheaply. That one always lasts five minutes. So five-minute cache writes can show up in your usage when you asked only for one-hour ones; it isn't a fault in your code. Requests that don't use caching don't get it.
- **Source:** Tool use with prompt caching, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching, "Server tool results are cached automatically". Read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current. Adds to E5.
- **Find on page:** "always uses the default 5-minute TTL"

#### E17. In a batch, a refused request is reported as "succeeded", so check each reply's stop reason
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: api, evals
- **What it says:** Each result is marked succeeded, errored, expired or canceled, and a request that a safety classifier declined counts as succeeded. Check that `stop_reason` isn't `refusal` before using the reply. An `invalid_request_error` usually means a badly formed request, but can mean your account hit a spending limit you set, so read the message before resending. This API isn't offered on Amazon Bedrock, Microsoft Foundry or the Google-managed version of Claude, though Bedrock and Google Cloud have their own ways to send batches.
- **Source:** Send Claude hundreds of requests in one batch, https://academy.claude.com/courses/give-claude-the-right-context/send-many-requests-in-one-batch. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; the lesson uses Opus 5.5. Adds to E6, and is the batch version of C20.
- **Find on page:** "A declined request still comes back as succeeded"; "reached a spend limit that you set"

#### E18. Search your documents before calling Claude when one search will find everything; give Claude a search tool when questions often need several
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: rag, api, agents, search, citations
- **What it says:** Searching first answers in one request, so the person waits less, but one search can miss part of a two-part question. With a search tool, Claude writes the searches and can search again, at the cost of at least two requests. Decide feature by feature: a help box about returns searches first, while a general support chat lets Claude search. Either way, send each document as a search result block with citations turned on, and each citation gives back the title and address for your app to link to.
- **Source:** Send Claude only the documents that match a user's question, https://academy.claude.com/courses/give-claude-the-right-context/pass-retrieved-passages-as-search-results, "Searching first, or letting Claude search with a tool". Read in full.
- **Kind:** opinion. Anthropic's design advice, with no test figures.
- **Current?** Current; from the course Anthropic now points new learners to (H7).
- **Find on page:** "can one search find everything that a feature"

### F. The Agent SDK and Managed Agents (overview)

#### F1. The Agent SDK is Claude Code as a library, with its tools, hooks, subagents, permissions, sessions and skills
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, claude-code, harness
- **What it says:** "Build production AI agents with Claude Code as a library." It gives the same tools, agent loop and context management that power Claude Code, in Python and TypeScript, and loads skills, commands and memory from the project's `.claude/` folder and `~/.claude/` like Claude Code. Other languages can run the CLI as a subprocess with `-p` and JSON output. Third-party products may not offer claude.ai login or rate limits for their products without approval; use API keys. Branding: "Claude Agent" or "Powered by Claude" are allowed; "Claude Code" is not.
- **Source:** Agent SDK overview, https://code.claude.com/docs/en/agent-sdk/overview (raw text read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this; what it takes to host it is in F6 and F7.
- **Bears on:** A project that wants an agent working in a folder of files (like a Claude Code session) inside its own program.

#### F2. Managed Agents is Anthropic's hosted agent harness: agents, environments, sessions and events, with memory, outcomes and schedules
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, harness
- **What it says:** An agent (model, system prompt, tools, MCP servers, skills; versioned, created once, referenced by ID) runs in an environment (Anthropic cloud sandbox or your own) as sessions that exchange events with your app. Built in: bash, file tools, web search and fetch, MCP, persistent files and history, streaming, steering or interrupting a running agent, and caching and compaction by default. Extras listed on the features page: memory stores and dreams, multiagent orchestration and dynamic workflows, outcomes (a rubric checked by a separate grader until met), permission policies (including a server-side `auto` policy), scheduled deployments, session budgets in dollars, vaults for user credentials, webhooks, and a Console agent builder. Beta (header `managed-agents-2026-04-01`, on by default for API accounts); not ZDR or HIPAA eligible; sessions and files persist until you delete them. Pricing is tokens plus $0.08 per running session-hour (B5).
- **Source:** Claude Managed Agents overview, https://platform.claude.com/docs/en/managed-agents/overview (summarized fetch); Features overview, "Managed Agents features" (raw text read); What is Claude Managed Agents?, https://academy.claude.com/tutorials/what-is-claude-managed-agents (tutorial page text only). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy tutorial
- **Current?** Current, beta. Memory stores and dreams are in `Files, memory and organization.md`, B5; agent design is another helper's topic. **28 December 2026:** Still in beta; there are now more places to run it, and the self-hosted version can fall under an older zero-retention deal (F11).
- **Find on page:** "The managed-agents-2026-04-01 beta header on all requests"
- **Bears on:** Recurring or long autonomous jobs (for example a weekly research digest) without running your own server loop.

#### F3. Scheduled deployments run a Managed Agent on a cron schedule; each run is a new session with its own budget (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, agents
- **What it says:** Set a cron expression (minute granularity) and an IANA time zone; each trigger starts a new session, and each deployment needs at least one initial event (a user message or a defined outcome). Wall-clock matching means daylight-saving changes can skip or double a run, so avoid 1 to 3 AM local time or use UTC; runs can be delayed by up to 15 percent of the interval between runs (minimum 5 seconds, maximum 9 minutes). Up to 1,000 per organization. Pausing stops scheduled runs (manual runs still work) and missed runs aren't backfilled; archiving is permanent; some errors auto-pause. A budget caps each run separately: a $20 cap means about $20 per run, and a run can go a little past its cap. The budget can be removed and set again later. Deployments can optionally take files, GitHub, memory stores and vaults. Test with a manual run first.
- **Source:** Scheduled deployments, https://platform.claude.com/docs/en/managed-agents/scheduled-deployments (summarized fetch; details added from the checker's reading of the raw page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta. **28 December 2026:** The page still says this; async tools can now be turned on for scheduled runs.
- **Find on page:** "jitter of up to 15 percent of the interval between runs"; "Missed triggers are not backfilled"
- **Bears on:** Recurring jobs such as a weekly digest: set a per-run budget, and attach a memory store if runs should build on each other, since each run is a separate session (helper's inference).

#### F4. Session budgets are hard dollar caps that pause (not kill) a Managed Agents session (added after first check)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, pricing
- **What it says:** Set when the session is created, as whole US cents in a string ("125" is $1.25), priced at public list prices (tokens, web searches, runtime); models without a public list price can't be used with a budget, and a multiagent session shares one budget. When reached, the session stops calling the model and goes idle with `stop_reason: "budget_reached"`; history and sandbox are kept, and raising the cap (strictly above the consumed list cost) resumes it. The request already in flight completes and overshooting tool calls still run and count, so a 50-cent cap can stop at 53 cents. A budget can't be added to a session created without one, or re-added once removed. Task budgets (E9) are different: advisory, in tokens, managed by the model within one loop.
- **Source:** Session budgets, https://platform.claude.com/docs/en/managed-agents/budgets (summarized fetch; details added from the checker's reading of the raw page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta. **28 December 2026:** The page still says this.
- **Find on page:** "added to a session created without one, or re-added after removal"; "(50 cents) can pause with"
- **Bears on:** The simplest guard against an agent running up a bill (helper's inference).

#### F5. Platform 101's first managed agent: create an agent, an environment and a session, then open the event stream before sending the first message (added after first check)
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: managed-agents, agents | see: F8
- **What it says:** Four primitives in order: agent (model, system prompt, toolset; reusable), environment (cloud or self-hosted, networking), session (one run), events (everything in and out). The example uses Anthropic's bundled agent toolset and a cloud environment with limited networking (only listed hosts reachable; use unrestricted only when the agent must reach sites you can't list). "Open the event stream before sending your kickoff message", because the stream only delivers later events. Check the idle event's stop reason (`end_turn` versus `requires_action`) before treating work as done. Event history is stored on the server, so after a dropped connection you list past events and resume. Use managed agents when a loop would run too long, do too much, or need to survive interruptions; use your own loop for full control.
- **Source:** Building your first managed agent, https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent (lesson). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Ideas current; code uses `claude-opus-5`. **28 December 2026:** The order of steps holds, but checking the idle event is not enough to catch every tool call waiting for an answer.
- **Bears on:** The practical shape of a Managed Agents app. Extends F2.

#### F6. Each Agent SDK session is a separate claude process with its state on local disk, so host it as a stateful service
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, harness
- **What it says:** `query()` spawns a `claude` CLI subprocess that owns a shell, a working directory and transcript files; none survive a container restart or a move. A `SessionStore` adapter mirrors transcripts only (not CLAUDE.md or other files), and mirroring is best-effort: a batch it can't deliver is dropped with a `mirror_error` message and the run continues. A session has no timeout of its own, so cap turns. The suggested starting size is 1 GiB RAM, 5 GiB disk and 1 CPU per agent, with memory growing as the session runs. The docs put a minimal container at about $0.05 an hour and say token cost typically exceeds infrastructure cost by ten times or more. If you don't need to run the loop yourself, they point to Managed Agents.
- **Source:** Hosting the Agent SDK, https://code.claude.com/docs/en/agent-sdk/hosting. Read in full.
- **Kind:** documented. Anthropic on its own SDK; the cost comparison is its estimate.
- **Current?** Current. Adds to F1.
- **Find on page:** "A minimally provisioned container runs roughly $0.05 per hour"

#### F7. An Agent SDK server shared between customers can leak one tenant's context to another under default settings
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, security, memory, claude-md
- **What it says:** By default the SDK reads settings and CLAUDE.md files from disk, and auto memory loads into the system prompt even when setting sources are turned off. To isolate tenants: pass empty setting sources, set `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, give each tenant its own `CLAUDE_CONFIG_DIR`, working directory and session-store location, and apply egress rules per tenant. Separately, check users at a gateway in front of the agent, and keep tool credentials out of its environment by having a proxy add them after the request leaves the container.
- **Source:** Hosting the Agent SDK, https://code.claude.com/docs/en/agent-sdk/hosting, "Multi-tenant isolation" and "Auth and secrets". Read in full.
- **Kind:** documented. Anthropic on its own SDK.
- **Current?** Current. Adds to F1.
- **Find on page:** "those files can leak one tenant’s context"

#### F8. A Managed Agents session can be waiting for you while it still says it is running, and an interrupted turn looks like a finished one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, harness
- **What it says:** With async tools or open workflow runs, a tool call or an approval request can wait while the session keeps running, and the idle event may come much later or never. So answer each call when it arrives, and run it only once, since several idle events can list the same call. If you interrupt the agent to redirect it, the idle event afterwards says `end_turn`, the same as a normal finish, so your app has to remember that it interrupted. An interrupt doesn't end open workflow runs.
- **Source:** Session event stream, https://platform.claude.com/docs/en/managed-agents/events-and-streaming, "Respond when the session goes idle", "Answer tool calls that pause the session" and "Interrupt the agent". Prose read, most code skipped.
- **Kind:** documented. Anthropic on its own product, beta.
- **Current?** Current. F5 says to check the idle event before treating work as done; that is not enough for answering tool calls.
- **Find on page:** "The idle event can come much later or never"; "the same value as a turn that completes on its own"

#### F9. Moving a hand-written agent loop to Managed Agents hands over history, sandbox and looping, but drops some request options and SDK features
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, agent-sdk, harness
- **What it says:** The server keeps the history and runs built-in tools in its sandbox; your code still runs custom tools when asked. Web search and fetch lose `max_uses`, `citations` and `cache_control`. Coming from the Agent SDK, plan mode becomes a separate planning session, turn limits and slash commands move into your client, the CLAUDE.md hierarchy becomes one system string, and hooks become your own checks on tool events. For built-in tools, only `always_ask` shows you every call; under `auto`, calls judged safe run without reaching your client.
- **Source:** Migration, https://platform.claude.com/docs/en/managed-agents/migration, "From a Messages API agent loop" and "From the Claude Agent SDK". Prose read; code samples skipped.
- **Kind:** documented. Anthropic on its own products.
- **Current?** Current, beta. Useful when choosing between the paths in A1.
- **Find on page:** "Plan mode | Run a planning-only session first"; "it runs without reaching your client"

#### F10. Managed Agents never moves an agent to a newer model for you, and changing the model resets any model setting you leave out
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, effort
- **What it says:** Updating the `model` field replaces the whole value, so effort, fast mode and the US inference pin fall back to defaults unless resent. Version pins, scheduled deployments and agents that list the updated agent stay on the old version. After a model is retired, existing sessions fail on each new turn and a scheduled deployment stops starting sessions. The docs advise testing a copy of the agent on the same tasks for results, cost and latency first, handling refusals, and checking that progress text still reaches users (on some models, such as Opus 5.5, longer text between tool calls might not).
- **Source:** Migration, https://platform.claude.com/docs/en/managed-agents/migration, "Migrating between model versions" and "When a model is retired".
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current, beta. The Managed Agents version of B8.
- **Find on page:** "doesn’t move your agents to a newer model"; "resets each setting that it leaves out"

#### F11. Managed Agents can now run in four places, and they differ in who runs the agent, who sees the data and what you must look after
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, privacy, security, amazon
- **What it says:** (1) Anthropic runs everything. (2) Your machines, or a provider's, run the tools while Anthropic runs the agent loop (self-hosted sandboxes, May 2026). (3) You run the whole service, including the database and session history, and choose where the model calls go (private beta since November 2026; one deployment serves one customer). (4) AWS runs it on Amazon Bedrock, with prompts, outputs and history staying in AWS and the tools running in your own AWS account (public preview since early December 2026, billed as Bedrock model use plus AWS resources). Even in the third, every model call sends the conversation so far to Anthropic or whichever provider you picked.
- **Source:** Self-hosted Claude Managed Agents, https://platform.claude.com/docs/en/managed-agents/self-hosted, read in full; Operate Claude Managed Agents inside your security perimeter, https://claude.com/resources/articles/self-hosted-claude-managed-agents; Data and access in self-hosted Claude Managed Agents, https://platform.claude.com/docs/en/managed-agents/self-hosted-data-and-access, parts; New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels, https://claude.com/resources/articles/claude-managed-agents-updates; Claude Managed Agents for Amazon Bedrock is now available in public preview, https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock.
- **Kind:** documented. Anthropic on its own products; none is a finished release: Managed Agents itself is in public beta, the third is a private beta and the fourth a public preview.
- **Current?** Current. A1 and F2 describe only the first two.
- **Find on page:** "You host the service and the sandboxes"; "Each deployment serves one tenant at one trust level"; "AWS operates Claude Managed Agents for Amazon Bedrock"

#### F12. Managed Agents can use a secret in a command-line tool without ever seeing it, with limits on which clients work
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-06-09 | checked: 2026-12-28 | shelf: 120d | about: managed-agents, security, agents
- **What it says:** An environment-variable credential in a vault puts only a placeholder in the sandbox; the real value is swapped in as the request leaves, only for hosts you allow. The agent can therefore use a CLI or SDK that needs an API key without the key entering its context. It works only if the client sends the secret verbatim: clients that sign requests with it (such as AWS SigV4) or check its format locally fail. By default both headers and body are substituted; the docs say the body is the broader exposure and header-only is narrower.
- **Source:** New in Claude Managed Agents, https://claude.com/resources/articles/whats-new-in-claude-managed-agents (read in full); Vaults, https://platform.claude.com/docs/en/managed-agents/vaults, environment variable credentials.
- **Kind:** documented. Anthropic on its own product, launched in public beta.
- **Current?** Current, beta. Explains the vaults that F2 only names.
- **Find on page:** "The agent never sees your key because the sandbox only holds a placeholder", "clients that compute a request signature from the secret"

#### F13. An Agent SDK program signed in with your claude.ai account also loads your claude.ai connectors, even with settings turned off
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, connectors, security, privacy, mcp
- **What it says:** Neither empty setting sources nor an empty list of MCP servers stops this. To keep connectors out, set `strictMcpConfig: true`, or `disableClaudeAiConnectors: true` in settings, or `ENABLE_CLAUDEAI_MCP_SERVERS=false` in the environment. They load only when the session signs in with your claude.ai login, not when it uses a token from `claude setup-token`.
- **Source:** Use Claude Code features in the SDK, https://code.claude.com/docs/en/agent-sdk/claude-code-features, "What settingSources does not control". Prose read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Adds to F7, which covers memory and settings files.
- **Find on page:** "does not suppress the connectors"

#### F14. The Agent SDK's dollar figure is its own estimate from a built-in price list, not your bill
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, pricing, monitoring, subagents
- **What it says:** `total_cost_usd` is worked out on your machine and can be wrong when prices change or the SDK doesn't know the model, so the docs say not to bill users from it. The `usage` field leaves out subagents; `total_cost_usd` and `modelUsage` include them. Output token counts on individual messages are placeholders, so read them from the final result. A resumed session reports the whole session's spending, so adding results together counts some twice (before Claude Code 2.1.277 each call started from zero).
- **Source:** Track cost and usage, https://code.claude.com/docs/en/agent-sdk/cost-tracking. Prose read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current: a live page about today's versions. For exact spending use the Console's own reports.
- **Find on page:** "not authoritative billing data"; "usage field undercounts as soon as nesting"

#### F15. The Agent SDK's skills list limits what Claude picks, not what can be run or read
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, skills, security, permissions
- **What it says:** Claude can't see or invoke a skill you leave off the `skills` list, but its files can still be read with the Read and Bash tools, subagents aren't restricted, and a prompt that begins with `/name` still runs it if users are allowed to call that skill. So if your program passes people's text straight through as the prompt, the list won't stop someone running an unlisted skill (this reader's inference).
- **Source:** Extend agents with skills, https://code.claude.com/docs/en/agent-sdk/skills, "Allow only specific skills" and "Dispatch commands by name". Prose read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current: a live page about today's versions.
- **Find on page:** "stay reachable through Read and Bash"; "even when your skills list omits it"

#### F16. On newer models Claude Code no longer has its todo list tools unless you ask, so an app that draws progress from them shows nothing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, claude-code, agents, harness
- **What it says:** The task-tracking tools are on by default only for Opus 4.7, Sonnet 4.6, Haiku 4.5 and earlier models. Anthropic says newer models follow multi-step work without a written list. An app that reads these tool calls to show progress sees none on a newer model until it opts in, for example with `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` or by naming one of the tools in the allowed tools.
- **Source:** Track todos, https://code.claude.com/docs/en/agent-sdk/todo-tracking, "Model availability". Prose read in full.
- **Kind:** documented. Anthropic on its own product; no test figures behind the claim about newer models.
- **Current?** Current, from Claude Code 2.1.268.
- **Find on page:** "Newer models track multi-step work without a written todo list"

#### F17. If an MCP server fails to connect, an Agent SDK or Managed Agents run carries on without its tools, so check before trusting the answer
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, managed-agents, mcp, monitoring, agents
- **What it says:** In the Agent SDK, Claude can fall back to built-in tools, so the answer may not come from the source you meant. Read each server's status and treat `failed` or `needs-auth` as unusable; `pending` alone is not a failure, so check again later. The SDK doesn't open a browser to sign in: your app must get the token itself, or someone signs in from Claude Code on the same machine first. In Managed Agents, starting a session doesn't test the connection or the credentials. If no stored credential matches the server's address, it tries without one, and a failure shows only as a `session.error` event. A host blocked by the environment's own network rules does stop the session from starting.
- **Source:** Connect to external tools with MCP, https://code.claude.com/docs/en/agent-sdk/mcp, "Error handling" and "OAuth2 authentication", those parts read; MCP connector, https://platform.claude.com/docs/en/managed-agents/mcp-connector, "Handle connection and authentication failures", read in full.
- **Kind:** documented. Anthropic on its own products; Managed Agents is in beta.
- **Current?** Current: both live pages said this on 28 December 2026.
- **Find on page:** "Claude can fall back to built-in tools when the server is unavailable"; "Session creation does not validate MCP connectivity or credentials"

#### F18. An Agent SDK run asked for a set JSON shape can say "success" and still have no usable answer
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, api, accuracy
- **What it says:** The SDK checks the answer against your schema and asks again when it doesn't match; when the retries run out, the result is an error. Even with a success subtype, treat the result as failed if `is_error` is true or `structured_output` is missing. Schemas are checked as JSON Schema draft-07 and ones declaring a newer version are rejected, which includes what the Zod library produces unless told otherwise. The `format` keyword, such as `email`, isn't enforced.
- **Source:** Get structured output from agents, https://code.claude.com/docs/en/agent-sdk/structured-outputs, "Error handling" and "Output format configuration". Prose read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. The Agent SDK version of D16.
- **Find on page:** "by itself mean the run produced an answer"; "accepted as an annotation"

#### F19. Resuming or forking an agent's session brings back the conversation, not the files, and passing results into a fresh session is often sturdier
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, context, harness
- **What it says:** A session is the saved history of prompts, tool calls and answers, kept on the machine that made it. A fork copies that history only: if it edits files, the original sees the changes when both work in the same folder. Undoing file changes needs a separate feature, file checkpointing. To continue on another machine you can copy the session file or attach a store, but the docs say it is often more robust to save the findings, decisions and changes you need and put them into a new session's prompt.
- **Source:** Work with sessions, https://code.claude.com/docs/en/agent-sdk/sessions, "Fork to explore alternatives" and "Resume across hosts". Prose read in full.
- **Kind:** documented. Anthropic on its own product; the advice comes without a test.
- **Current?** Current. Adds to F6.
- **Find on page:** "Forking branches the conversation history, not the filesystem"; "often more robust than shipping transcript files around"

#### F20. Stopping a running Agent SDK response doesn't cancel the messages already waiting for it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, agents, harness
- **What it says:** When your app sends messages into an open session, one that arrives while tools are running reaches Claude after they finish, and Claude can answer it together with the earlier one. Calling `interrupt()` ends the current response with an `error_during_execution` result, but messages Claude hadn't read yet still reach it afterwards. So a chat's stop button doesn't by itself cancel what the person typed ahead (this reader's inference).
- **Source:** Send messages to a running agent, https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode, "Send more than one message to a session" and "Interrupt Claude's response". Prose read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. F8 has the Managed Agents version of interrupting.
- **Find on page:** "read yet still reach Claude"

#### F21. `ant apply` keeps API agents, skills and schedules as files in your repository, but manages only what its lockfile lists
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, skills, agents
- **What it says:** The command-line tool shows a plan, then creates or updates agents, environments, skills, memory stores, deployments and vaults from files, and records their IDs in `claude-lock.json`, which you commit. It can't take over something made earlier in the Console: applying a file that describes it makes a second one, unless you used the Console's "Export as code", which comes with its own lockfile. Deleting a file leaves the resource in place unless you pass `--prune`. If someone changed a resource elsewhere, it refuses until you pass `--force`, which overwrites their change. If the lockfile from an automated run never reaches your main branch, the next run creates the new resources again, scheduled jobs included.
- **Source:** Manage resources as code with ant apply, https://platform.claude.com/docs/en/cli-sdks-libraries/cli/apply. Read in full.
- **Kind:** documented. Anthropic on its own tool.
- **Current?** Current; needs command-line version 1.30.0 or later, and some parts a newer one.
- **Find on page:** "adopt a resource you created in the Console"; "Deleting a file leaves its resource in place"

#### F22. A Managed Agents server you host yourself lacks several hosted features, and some gaps give no error
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, security, api
- **What it says:** Running the whole service yourself (the third option in F11) means no cloud environments, webhooks, outcomes, dreams, prebuilt document skills or Messages API. MCP servers, Git repositories, web tools and file uploads are off until you set them up. Three gaps are silent: agents with the default tools run without web tools, a session stalls if no worker is running, and long text in a custom tool's result is cut. If your server calls the Claude API directly, images and documents that a user message gives by web address are loaded from any site even with web tools off, so an address can carry data out.
- **Source:** Differences from the hosted service, https://platform.claude.com/docs/en/managed-agents/self-hosted/differences. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; the self-hosted server is a private beta (F11).
- **Find on page:** "Agents with the default toolset run without web tools"; "Long text in a custom tool result is cut without warning"

#### F23. On a self-hosted Managed Agents server a sandbox stops after about an hour, even mid-turn, and the interrupted command may run again
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, harness, limits
- **What it says:** On the Kubernetes and Docker Compose setups no setting changes this limit, and your app gets no event when the turn moves to a new sandbox. Files in `/workspace` survive; `/tmp`, unsaved memory changes and background commands don't. The interrupted tool call runs again from the start, or returns an error if your app had approved it. So have long jobs save their work as they go, and avoid commands that do harm if run twice.
- **Source:** Sandbox files and time limit in self-hosted Claude Managed Agents, https://platform.claude.com/docs/en/managed-agents/self-hosted/sandbox-files. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. For the server you host yourself (F11), not Anthropic's cloud sandboxes.
- **Find on page:** "a sandbox stops after about 1 hour"; "Runs again from the start"

#### F24. Since 14 December 2026 the Claude API has been phasing in refusals of some calls made from inside Managed Agents sandboxes with limited networking
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, security
- **What it says:** A script in such a sandbox can fail with a 400, 403 or 404 error even though its key is valid and `api.anthropic.com` is allowed. Some calls fail with any key, such as creating or updating agents and sessions, or changing a memory store. Almost any other call, including an ordinary message, fails if the key belongs to a different organization from the one running the session, even a second one your company owns. Move these calls out of the sandbox. A few already failed before that date and the rest arrive in stages, so one that still works may stop. Memory stores mounted as folders keep working.
- **Source:** Claude API restrictions in limited sandboxes, https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls; Claude API calls that fail from limited sandboxes, https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls/rejected-calls. Both read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current, and still being phased in.
- **Find on page:** "rejects some calls that come from cloud sandboxes with limited networking"; "The other errors reach sandboxes in stages from that date"

#### F25. A Managed Agents session can try a different model or tools for one run, but each change replaces the whole field, effort included
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, effort, evals
- **What it says:** Starting a session with `agent_with_overrides` changes the model, system prompt, tools, MCP servers or skills without making a new version of the agent. Nothing is merged: a tools override must list every tool wanted, and a model override that leaves out `effort` runs at that model's default, not the agent's, and drops the agent's US-only processing setting. So set effort again when comparing models this way, or you are comparing effort levels too (this reader's inference).
- **Source:** Start a session, https://platform.claude.com/docs/en/managed-agents/sessions, "Override agent configuration for a session". Prose read, code skipped.
- **Kind:** documented. Anthropic on its own product, beta.
- **Current?** Current, beta. F10 has the same reset when an agent is updated for good.
- **Find on page:** "Overrides never merge with the agent’s configuration"; "runs at that model’s default effort level"

#### F26. Managed Agents saves any tool output over 100,000 characters to a file and shows the model only a preview
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, context, harness, limits
- **What it says:** Above that size (about 25,000 tokens) the output goes to a file in the sandbox. The model gets a shortened preview with the file's path and can read the rest from there. The same applies to tools from MCP servers. On Amazon Bedrock the built-in web search and web fetch tools are missing.
- **Source:** Tools, https://platform.claude.com/docs/en/managed-agents/tools; MCP connector, https://platform.claude.com/docs/en/managed-agents/mcp-connector, "MCP tool output handling". Both read in full.
- **Kind:** documented. Anthropic on its own product, beta.
- **Current?** Current for the hosted service. A server you host yourself refuses MCP results over 8 MiB and cuts long custom-tool text without warning (F22).
- **Find on page:** "exceeds 100,000 characters"

### G. Evaluate, guard and ship

#### G1. The docs' eval page is unchanged since 31 October; the newer, more practical material is in the Academy evals course
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals
- **What it says:** "Define success criteria and build evaluations" still covers success criteria that are specific, measurable, achievable and relevant, task-specific and automated evals, "volume over quality", and code, human and LLM grading; it still uses `claude-opus-5-5` for both generating and grading despite its own comment recommending a different grader model. It doesn't mention Fable 5.2, cost per task, CI or drift.
- **Source:** Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Unchanged; see `Testing changes (evals).md` (sections A to C) for its content and the other first-party eval guides. **28 December 2026:** The page is still much the same; its examples now use Opus 5.6 for both writing and grading, against its own advice.
- **Bears on:** Pointer only.

#### G2. Academy's "Introduction to evals": fix the prompt before upgrading the model, and keep evaluating after launch
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: evals, model-choice, monitoring
- **What it says:** Course objectives: set an accuracy floor from the cost of one wrong answer; pick the cheapest model that clears it by cost per completed task (B3); build a small case set from your own data with expected answers; grade exact fields with code and free text with an LLM judge and rubric; fix the prompt from its failed cases before upgrading the model. After launch: run a small "smoke" eval (10 of 50 cases covering every kind of input, on a cheap model, about a minute) on every pull request, with a threshold (88 percent in the example) and a branch rule that blocks the merge if it fails; run the full suite through the Batch API whenever the prompt or model changes; grade a 1 to 5 percent sample of live traffic nightly with an LLM judge, alert only when a night falls more than two standard deviations below the recent average, and turn each judged failure into a new case. In the example, a prompt simplification dropped two rules (return null when a report gives no top risk, and quote the line the risk comes from before answering); the smoke score fell to 80 percent, and the check stopped it.
- **Source:** Introduction to evals, https://academy.claude.com/courses/introduction-to-evals (course objectives); Evals in production: CI, batch, and drift, https://academy.claude.com/courses/introduction-to-evals/evals-in-production (lesson; demo recorded August 2026). Read 9 November 2026.
- **Kind:** Academy course and lesson
- **Current?** Method current; demo models pre-5.5. The lesson "Iterate the prompt before you upgrade the model" was not read in full (only its title and the course objective); it was read in full after the first check, see G11, and the minimum-viable-eval lesson, see G10.
- **Find on page:** "Fix the prompt from its failed cases before you upgrade the model"; "more than two standard deviations below the trailing baseline"
- **Bears on:** Any app whose prompt gets edited: keep a few cases that run before every change goes live. The idea of turning every real failure into a test case matches `Testing changes (evals).md`, A.

#### G3. Reducing hallucinations: allow "I don't know", quote first, cite, and check across runs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: hallucination, accuracy, citations
- **What it says:** Basic: explicitly allow Claude to say it doesn't know; for documents over 20K tokens, have it extract word-for-word quotes before the task; require a quote or source for each claim and retract claims without one. Advanced: read the summarized thinking when an answer looks wrong; run the prompt several times and compare (best-of-N); feed outputs back for checking; restrict Claude to the provided documents. The page gives sample prompts for the basic strategies (sample text) and says these reduce but don't eliminate hallucinations.
- **Source:** Reduce hallucinations, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** No model-specific notes. Overlaps with `Accuracy, invention and sources.md`. **28 December 2026:** The page still gives these steps.
- **Find on page:** "If it can’t find a quote, it must retract the claim"
- **Bears on:** Fact-heavy apps; pair with citations (E8).

#### G4. Consistency: use structured outputs for format, examples for style, retrieval for facts, and chains for complex tasks
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: accuracy, prompting, rag
- **What it says:** Strategies: structured outputs for strict JSON; precise format specification; examples of the exact output; retrieval from a fixed knowledge base; splitting complex tasks into chained prompts; setting a role in the system prompt with common scenarios. The page still lists prefilling as a strategy, then notes it isn't supported on Claude 4.6 and later.
- **Source:** Increase output consistency, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Mostly current; the prefill item is stale for current models. **28 December 2026:** The page still gives these techniques; its prefill example does not work on current models (B9).
- **Find on page:** "For JSON that follows a schema, use structured outputs instead"
- **Bears on:** With temperature gone (B9), consistency comes from prompts, examples and schemas (helper's inference).

#### G5. Prompt injection: treat outside content as data, keep it in tool results, and screen with a small model
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompt-injection, jailbreaks, security
- **What it says:** For direct jailbreaks: pre-screen user input with Haiku 5.5 and structured outputs returning a yes/no "harmful" verdict (a refusal from the screen counts as harmful); filter known patterns; state boundaries in the system prompt; throttle repeat offenders. For indirect injection (instructions hidden in emails, pages or documents Claude reads): send untrusted content only in `tool_result` blocks, never in the system prompt or plain user text; label its source; say in the system prompt that tool, document and search content is data, not commands; JSON-encode third-party strings; put your own instructions after the tool result, not inside it; least privilege and sandboxing; optionally screen tool outputs with Haiku 5.5; red-team the agent with deliberate injections; monitor.
- **Source:** Mitigate jailbreaks and prompt injections, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Haiku 5.5). Fits with the pasted-text advice in `Current models.md`, D3.
- **Find on page:** "Put untrusted content only in tool results"
- **Bears on:** Any app that reads web pages, emails or uploaded files.

#### G6. Prompt-leak protection can hurt performance; use it "only when absolutely necessary" and try monitoring first
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompt-injection, security, prompting
- **What it says:** Strategies: keep key information in the system prompt, post-process outputs to catch leaks (regex, keywords, or an LLM), leave out details Claude doesn't need, audit regularly. Leak-proofing makes the task more complex and can degrade other parts of it, so try output screening first, and if you add protections, test that quality holds. (It also mentions prefill, unsupported on current models.)
- **Source:** Reduce prompt leak, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak (summarized; quote re-fetched word for word). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Mostly current; prefill line stale.
- **Find on page:** "leak-resistant prompt engineering strategies only when absolutely necessary"
- **Bears on:** Don't spend prompt space defending a system prompt unless there's a real reason (helper's inference).

#### G7. Rate limits: tiers, a token bucket, and spend caps that block until next month
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: limits, api
- **What it says:** Limits are requests, input tokens and output tokens per minute per model class, refilled continuously (so short bursts can hit limits). Tiers: Evaluation, Start, Build, Scale, Custom; organizations move up automatically. Start-tier limits: Opus 5.5, Sonnet 5.5 and Haiku 5.5 at 4,000 requests, 2,000,000 input and 400,000 output tokens per minute; Fable 5.2 at 4,000 requests, 500,000 input and 100,000 output tokens per minute. Monthly spend caps: Start $500, Build $1,000, Scale $200,000; hitting the cap returns 429 with no retry time until the 1st of next month. On a 429, wait for `retry-after`; ramp traffic gradually; cache (cached reads don't count toward the input limit); batch offline work; `max_tokens` doesn't count against output limits.
- **Source:** Rate limits, https://platform.claude.com/docs/en/api/rate-limits (summarized fetch). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (includes Fable 5.2). **28 December 2026:** The caps and limits are unchanged; Opus 5.6 shares its limits with Opus 5.5, and Sonnet 5.6 with Sonnet 5.5. A fast rise in traffic has its own limit (C23).
- **Find on page:** "Start | $500 USD"; "Claude Fable 5.2 | 4,000 | 500,000 | 100,000"
- **Bears on:** Small projects rarely hit request limits; the spend cap and the workspace spend limit are the useful safety net (helper's inference).

#### G8. Cost optimization: free wins first (cache, trim, batch, audit prompts), then trade-offs (upgrade the model, tune effort, re-run failures, output caps), then combine models
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: pricing, caching, effort, model-choice
- **What it says:** The page splits free wins that don't lower quality from trade-offs. Free wins, in the page's order: cache repeated context (usually the largest lever; it cut a research benchmark's bill 4.8x to 7.2x, and agent loops read a median 84 percent of input from cache); trim input (defer unused tool definitions, keep data files out of the prompt, manage context); batch work that can wait (50 percent off, including cached tokens); audit prompts against the current model (one audit made Opus 5 cheaper and more accurate). Trade-offs, in the page's order: upgrade the model and compare on cost per solved task (Opus 5.5 at default matched Fable 5.1 on SWE-bench Pro for about a fifth of the cost per solved task); lower effort; re-run failures at higher effort (low-then-high cost about 40 percent less than everything at high, same pass rate); ask for shorter answers and show elapsed time; set output caps (`max_tokens` 64,000 for agentic work; only 7 of about 18,000 turns were longer). Last, combine models: the advisor strategy (about 2.1x cost for a 1.7-point gain on one coding benchmark) and the orchestrator strategy (Opus 5.5 with Sonnet 5.5 subagents cost about a third less than one Opus 5.5 session per part at default effort and scored about the same; delegation paid off on routine work with a long cost tail). The page's "Start here" table is organized by situation instead, for example: costs too high but quality fine, try lower effort on your current model; not on the latest model, upgrade. Fable 5.2 figures: on DeepResearch Bench II it cost 4.3x Sonnet 5.5 with no measurable score gain; at low effort on SWE-bench Pro it solved 94.6 percent for $0.39 per solved task, more than Fable 5.1 at default. Measurement advice: compare cost per completed task, price the expensive tail, sweep two or three effort levels in separate sessions (changing effort mid-session breaks the cache), and repeat the baseline to measure run-to-run noise. (An earlier summary also said to hold out a test split; the checker could not confirm it.)
- **Source:** Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence (summarized fetch; last ~4K characters not read). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; now includes Fable 5.2 numbers. The "Combine models" part was summarized on 31 October in `Current models.md`, E3; the ordering and the other levers are new here. **28 December 2026:** The order and figures are still on the page; the newest models it measured are the 5.5 ones and Fable 5.2, so Opus 5.6 and Sonnet 5.6 may differ.
- **Find on page:** "agent loops read a median 84% of their input from the cache"; "At low, Fable 5.2 solved 94.6% for $0.39"
- **Bears on:** Before reaching for a bigger model or a multi-agent design, try caching, trimming and effort.

#### G9. "What a task costs on Opus 5.5": per-token price doesn't decide per-task cost; turns, cache hits and output do
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-09-25 | checked: 2026-12-28 | shelf: 120d | about: pricing, caching, effort, opus-5.5
- **What it says:** Each turn resends the conversation, so a model or setup that needs more turns costs more at the same price: two models "can cost very different amounts on the same task". Illustrations at list price: a 40-turn task (about 2.8M input tokens) costs about $1.62 at 90 percent cache hits versus $11.20 with no caching, and about $0.99 at 96 percent; a 60K-token output costs as much as about 6M cache-read tokens; extra thinking at high effort (about 20K tokens) costs about $0.40; a compaction at 150K pays back in about 10 turns. An illustrative Claude Code session cost about 31 percent less on Opus 5.5 than on Opus 5. An internal 44-ticket test: moving from Opus 4.8 to Opus 5.5 at low effort cut cost about 18 percent, and a prompt audit cut about 9 percent more. Advice: medium effort for well-scoped work, high only when it stalls; give the model a way to check its work (tests, builds) to cut turns; use Sonnet or Haiku for lookups and keep core edits on Opus 5.5; switch to a bigger model only after repeated failures and switch back afterward; keep sessions warm, avoid mid-session MCP or model changes, clear between unrelated tasks, compact at natural breaks; measure the same task on both models. Caveats: most figures are illustrations at list price, not bills; the benchmark is one internal test; cache lifetime differs (one hour on subscriptions, five minutes by default on API keys).
- **Source:** What a task costs on Opus 5.5, by Addy Osmani, https://claude.dev/blog/what-a-task-costs-on-opus-5-5/ (25 September 2026; quote re-fetched word for word); a long-form version by the same author on https://claude.com/blog/what-a-task-costs-on-opus-5-5 (22 September 2026); the checker confirmed the figures match. It is one post in two places, not two sources. Read 9 November 2026.
- **Kind:** Anthropic engineering post (developer blog)
- **Current?** Written for Opus 5.5 and Fable 5.1; Fable 5.2's lower price ($8/$40) postdates it. Written mainly about Claude Code sessions, but the arithmetic applies to any API agent loop. **28 December 2026:** The arithmetic carries over, since Opus 5.6 has the same prices as Opus 5.5, but the measured results were not repeated on it.
- **Bears on:** Estimating what an agent feature will really cost: measure turns and cache hit rate, not just token price.

#### G10. Build a minimum viable eval: cases from real data, answers written first, code where possible, a judge with a rubric and an "unknown" option (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: evals, judges
- **What it says:** An eval has realistic inputs, expected answers and a grader. Pick the quickest reliable grader per field: code for exact values (IDs, fixed categories, null), an LLM judge for free text where different wordings can both be right, people for specialized or judgment-heavy work. Design the cases to look like production: task-specific, automatically graded, volume over polish, and edge cases in about their real share; "a set of 20 to 50 simple ones is a great start". Write expected answers yourself before any model runs. Give the judge the input, the answer and a detailed rubric in separate XML tags, but not your expected answer, so it judges from the source; return a structured verdict (explanation, then correct, incorrect or unknown). First test the judge on cases code can also grade, then hand-grade a sample before trusting it on free text, and grade with a different model from the one that wrote the answers.
- **Source:** Build a minimum viable eval, https://academy.claude.com/courses/introduction-to-evals/build-a-minimum-viable-eval (lesson; demo recorded August 2026 on Haiku 4.5, Sonnet 5, Opus 5). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Method current; demo models pre-5.5. Overlaps with `Testing changes (evals).md`, A and B (the "Unknown" option and calibration are there); new here is the step-by-step build with a structured verdict schema.
- **Bears on:** The smallest eval worth building for any app.

#### G11. Iterate the prompt before upgrading the model: read failures by kind, fix what the prompt left out, rerun everything twice (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: evals, prompting, model-choice
- **What it says:** (Worked example with a fictional company, Meridian, recorded August 2026; the lesson says results will differ on newer models.) A low score doesn't say whether the model or the prompt is at fault, and a bigger model raises the price of every later request, so check the prompt first. Sort failures by input type and field: in the example, five of Haiku 4.5's eight failures were reports with no risk section, where it invented a risk, because the prompt allowed null but never said when. Fixes chosen from five standard ones (let it say it doesn't know; quote before answering; cite and retract; add a verification pass; restrict to the document): the team added when-to-return-null and quote-first lines, which lifted Haiku 4.5 from 84 to 100 percent in that sample run, making it the cheapest model that cleared the 90 percent floor. Code must then parse only the part after the quote. Check every column, not just the one you fixed, and run each setup two or more times, since one run can differ from the next. "Upgrade to a bigger model only once prompt changes stop moving the score."
- **Source:** Iterate the prompt before you upgrade the model, https://academy.claude.com/courses/introduction-to-evals/iterate-the-prompt-before-you-upgrade-the-model (lesson; demo recorded August 2026). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Method current; demo models pre-5.5. The five fixes match G3. **28 December 2026:** The lesson still says this and now adds a step: try a higher effort level before paying for a bigger model. The closing quote now reads "prompt changes and a higher effort level", and the lesson suggests beginning a new eval with Haiku 5.5.
- **Bears on:** Before paying for Opus or Fable, see whether a missing instruction explains the failures.

#### G12. "Automating eval design and hillclimbing with Claude": let Claude build and climb evals, but guard against fooling yourself (added after first check)
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-09-28 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, prompting
- **What it says:** A good eval mirrors production, scores higher with stronger models and more effort, leaves headroom below 100 percent, and has low run-to-run noise. The Claude API skill's `build-eval` command gathers inputs in priority order (production transcripts, bug reports, hand-written, then synthetic), has you approve them, proposes a grader (code when outputs are constrained, a rubric judge otherwise; the judge should not be the model under test), warns when the baseline is already around 95 percent or more, and runs a baseline with confidence intervals. `hillclimb` splits cases into train and test, proposes one change per round, and keeps it only if both improve. Results reported: on the 30 search tickets of a 44-ticket support benchmark, decision accuracy with the same prompt was 88.9 percent for Sonnet 5 at low effort and 87.8 percent for Opus 5.5 at low effort (1.9 cents per ticket); after an improved prompt, Sonnet 5 at low effort reached 98.9 percent at about 1 cent per ticket, versus 74.4 percent at 4.6 cents for the Opus 4.8 baseline at high effort (on 14 held-out tickets, 90.5 versus 78.6 percent at about a fifth of the cost). The claude-api skill's own eval rose from 66.1 to 87.9 percent, partly by fixing flawed graders. Guardrails: watch for train gains with flat test scores; never paste failing transcripts into prompts or let the model see reference answers; a task that fails every run, however many repeats, is a common sign of an impossible or ambiguous task (or a grader problem); don't act on gains within noise; read sampled transcripts. The subtitle's aim: designing evals and climbing them "without fooling yourself".
- **Source:** Automating eval design and hillclimbing with Claude, by Lance Martin, https://claude.dev/blog/automating-eval-design-and-hillclimbing/ (28 September 2026; quote re-fetched word for word; benchmark details corrected from the checker's reading). Read 9 November 2026.
- **Kind:** Anthropic engineering post (developer blog)
- **Current?** September 2026; experiments on Opus 4.8, Opus 5.5 and Sonnet 5. The skill's eval guides are summarized in `Testing changes (evals).md`, F; the measured results and the train/test hillclimb rule are new here.
- **Find on page:** "a task fails every evaluation run, regardless of the number of replicates"; "bringing Sonnet 5 to 98.9% at about the same cost"
- **Bears on:** Improving a prompt or skill in rounds without overfitting to the test cases.

#### G13. Prompt habits written for older models raised cost and lost accuracy on Opus 5.5 in Anthropic's support test
- **Track:** status: partly | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: prompting, instructions, pricing, opus-5.5, opus-4.8
- **What it says:** Six faults were planted one at a time in a customer support prompt. Moving from Opus 4.8 to 5.5 cut cost about 18%; removing the faults with `/claude-api prompt-audit` cut about 9% more and raised accuracy about 2 points, averaged over the six prompts. The retired thinking setting made every routing request fail, contradictory refund rules led Opus 5.5 to withhold four refunds it owed, and a manual scratchpad led it on three tickets to write the tool call in its reasoning and never run it. The article also names "double-check your work" lines, all-caps emphasis and stale examples as waste.
- **Source:** Reducing cost and improving performance with Claude Platform, https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform, "Instructions". Read in full.
- **Kind:** measured. Anthropic testing its own models and tool on one benchmark with faults it planted itself.
- **Current?** In part: shown on Opus 5.5 only. Adds the kinds of fault to G9, which already has the 18% and 9%. Opus 5.6 was not tested.
- **Find on page:** "withhold four refunds it owed"

#### G14. What more effort buys differs sharply by task: a steep gain on hard coding, noise at the top step on exam questions
- **Track:** status: partly | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: effort, benchmarks, pricing, fable-5, fable-5.1
- **What it says:** Fable 5 on the hardest 50 FrontierCode Diamond tasks scored 11.5% at low effort ($5.35 a task) and 30.9% at max ($19.00). Fable 5.1 on Humanity's Last Exam without tools went from about 53% at low ($0.30 a question) to about 61% at max ($2.23), and the final step added about half a point, inside run-to-run noise, for 46% more cost. On CursorBench 3.2, Fable 5.1 at low effort matched Fable 5 at high for a third of the cost.
- **Source:** Reducing cost and improving performance with Claude Platform, https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform, "Effort". Read in full.
- **Kind:** measured. Anthropic running public benchmarks on its own models.
- **Current?** In part: shown on Fable 5 and 5.1, which Fable 5.2 has since overtaken. The lesson to measure effort on your own task still stands; the scores and costs are not today's.
- **Find on page:** "scores 11.5% at low effort for $5.35"

#### G15. An automated cost pass cut spend 24% to 73% on four public benchmarks, mostly with scores held
- **Track:** status: partly | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: pricing, caching, effort, evals, opus-5.5
- **What it says:** `/claude-api cost-optimize`, starting from Opus 5.5, saved about 67% on LegalBench (caching, low effort, batch; accuracy moved under a point), 73% on tau2-bench retail (caching), 72% on OfficeQA Pro (batch and trimming long documents) and 24% on SWE-bench Verified, where caching was already on, so the saving came from medium effort and shorter output. The post gives no score change for the SWE-bench run. The spread shows the saving depends on what was already being done.
- **Source:** Reducing cost and improving performance with Claude Platform, https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform, "Automating cost reduction". Read in full.
- **Kind:** measured. Anthropic testing its own skill on benchmarks it chose; figures rounded, baselines not tuned by anyone outside.
- **Current?** In part: tested in September 2026 on Opus 5.5, not on Opus 5.6. An automated version of the order in G8.
- **Find on page:** "cost dropped by ~67%"

#### G16. Anthropic's own tests missed weeks of worse answers in 2025, so test the live app, not only the model before launch
- **Track:** status: current | by: Anthropic (Sam McAllister and others) | from: anthropic | published: 2025-09-17 | checked: 2026-12-28 | shelf: 365d | about: evals, monitoring, inference
- **What it says:** In August and September 2025 three faults in Anthropic's servers, not the models, made some answers worse; about 30% of Claude Code users active in the period had at least one message sent to the wrong kind of server. Benchmarks and trial rollouts did not show what users were reporting. Anthropic gives three reasons: its evals were too noisy, Claude often recovers from single mistakes, and privacy rules limit which chats engineers can read. Its fixes were more sensitive evals, run all the time on the live systems. For an app builder the parallel is to keep testing the live path (my inference).
- **Source:** A postmortem of three recent issues, https://www.anthropic.com/research/a-postmortem-of-three-recent-issues, "Why detection was difficult" and "What we're changing". Read in full.
- **Kind:** reported. Anthropic on its own process; the changes are stated plans with no measured result.
- **Current?** The lesson does not depend on the models involved. The same model name can answer differently because of the machines serving it.
- **Find on page:** "we relied too heavily on noisy evaluations"

### H. Courses, cookbook and release notes

#### H1. Claude Platform 101 (beginner, 14 lessons) is the shortest tour of the whole platform, but parts of it predate the current models
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: learning-with-ai, api | see: H7
- **What it says:** Lessons: what the platform is; first API call; choosing a model (B3); the agent loop (send with tools, run the requested tool, send the result back, stop on `end_turn`; you own the loop and the tools while Claude owns the reasoning, and Managed Agents can run the loop for you); tool use; thinking; built-in tools (web search, code execution, web fetch); skills; MCP; context management (E2); managed agents and building a first one; building with Claude Code (including reviewing the code an agent writes); a quiz. 13 of the lessons have videos.
- **Source:** Claude Platform 101, https://academy.claude.com/courses/claude-platform-101 (course page); lessons "Choosing the right model", "The agent loop explained", "Context management" (read in full). Read 9 November 2026.
- **Kind:** Academy course
- **Current?** Partly dated: its model lesson says videos were recorded on Opus 4.7 and Sonnet 4.6, still calls Fable 5.1, Sonnet 5 and Haiku 4.5 current, and doesn't mention Fable 5.2; the compaction code uses an older header. **28 December 2026:** Still the place to start, but it now has 13 lessons and its model lesson has been rewritten around starting with Opus; some code still names Opus 5.
- **Find on page:** "13 lessons · 1.5 hr"
- **Bears on:** A good first course; check model names and beta headers against the docs.

#### H2. Building with the Claude API (intermediate, 75 lessons) is the broadest course, but some lessons teach things current models reject
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: learning-with-ai, api | see: H7
- **What it says:** Sections: accessing the API (keys, requests, multi-turn, system prompts, temperature, streaming, structured data); prompt evaluation (eval workflow, generating test datasets, model-based and code-based grading); prompt engineering (clear and direct, specific, XML tags, examples); tool use (schemas, message blocks, multi-turn with tools, multiple tools, fine-grained tool calling, text editor, web search); RAG (chunking, embeddings, BM25, multi-index pipelines); features (extended thinking, images, PDFs, citations, prompt caching, code execution and Files API); MCP (servers, clients, inspector, resources, prompts); Claude Code and computer use; agents and workflows (parallelization, chaining, routing, workflows vs agents); final assessment. The "Temperature" lesson teaches setting temperature from 0 to 1 by task type, which current models and the new API version reject (B9).
- **Source:** Building with the Claude API, https://academy.claude.com/courses/building-with-the-claude-api (course outline); lessons "Temperature" and "Workflows vs agents" (read in full). Read 9 November 2026.
- **Kind:** Academy course
- **Current?** Mixed. Only two lessons were read in full; others may also carry older patterns (for example "extended thinking" with budgets, now replaced by adaptive thinking on current models). **28 December 2026:** The course is retiring soon and now lists 67 lessons; Anthropic sends new learners to four shorter courses instead.
- **Find on page:** "67 lessons · 8 quizzes"
- **Bears on:** Use it for concepts (evals, RAG, MCP, workflows); take parameters from the current docs.

#### H3. Tool use with the Messages API (intermediate, 10 lessons) is built on measured before-and-after examples
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: learning-with-ai, api, agents
- **What it says:** Lessons: creating tools Claude picks (D3); strict tool use; parallel tool calling; streaming tool calls (show the chosen tool as soon as its name arrives); code execution with the Files API; web search limited to chosen sites; computer use; cutting the cost of tool-heavy workflows (D9); quiz; next steps. Each lesson follows one fictional company and measures the change with an eval.
- **Source:** Tool use with the Messages API, https://academy.claude.com/courses/tool-use-with-the-messages-api (course page and two lessons read in full). Read 9 November 2026.
- **Kind:** Academy course
- **Current?** Demos recorded September 2026 on Sonnet 5; the lessons warn results may differ on newer models. **28 December 2026:** Still offered, now as 9 lessons, and named as one of the replacements for the older API course (H7).
- **Find on page:** "9 lessons · 1.5 hr"; "Meridian, a fictional engineering consultancy, fixed one problem"
- **Bears on:** The best first-party course for making an app's tools reliable and cheap.

#### H4. [Partly out of date since December 2026] The Claude Cookbook is organized by pattern, with newest entries in November 2026
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, agents, learning-with-ai
- **What it says:** Filters: Agent Patterns, Evals, Claude Managed Agents, Observability, Cybersecurity, Tools, Multimodal, Skills, Responses, Thinking, RAG and Retrieval, Integrations, Fine-Tuning, Claude Agent SDK. Notable entries: Latency Optimization (November 2026), Dreaming with a dynamic workflow (November 2026), multi-agent teams under latency pressure and budgets (September 2026), Cost Optimization (August 2026), Outcomes: agents that verify their own work (May 2026), Managed Agents prompt versioning and rollback (April 2026), Context engineering: memory, compaction, and tool clearing (March 2026), programmatic tool calling and tool search (November 2025), contextual retrieval for RAG (September 2024), basic workflows, orchestrator-workers and evaluator-optimizer (December 2024). Entries range back to 2023. The GitHub README adds a `cost_optimization/` checklist measuring pass rate and cost per task.
- **Source:** Claude Cookbook, https://platform.claude.com/cookbook (summarized fetch); anthropics/claude-cookbooks, https://github.com/anthropics/claude-cookbooks (README, summarized fetch). Read 9 November 2026.
- **Kind:** Anthropic docs (cookbook); Anthropic GitHub
- **Current?** Each recipe has its own date; check it, because older recipes use older models and features (helper's inference). **28 December 2026:** Still arranged this way, and the entries named here are still listed, but November is no longer the newest month: the top entry is from December 2026, a code-review agent on Managed Agents (https://platform.claude.com/cookbook).
- **Find on page:** "Unblocking Code Review with Claude Managed Agents"; "measuring pass rate and cost per task"
- **Bears on:** Working code to start from for a given pattern.

#### H5. Release notes since September 2026: five model launches, many betas, and a new API version
- **Track:** status: history | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: never | about: api, claude-lineup
- **What it says:** Models: Fable 5.1 and Mythos 5.1 (1 September), Opus 5.5 (22 September), Sonnet 5.5 (28 September), Haiku 5.5 (7 October), Fable 5.2 and Mythos 5.2 (9 November). API: compaction on demand beta (14 September), inline tools in mid-conversation system messages (22 September), cache diagnostics GA (23 September), refusal billing resumed for some categories (24 September), Models API capability fields (1 to 15 October), API version 2026-10-21 with breaking changes and Apache-licensed SDKs (21 October), request size limit raised from 32 MB to 128 MB (28 October), message threads beta (2 November). Platform: fast mode GA for Opus 5.5 (15 October), Claude on Google Cloud (Anthropic managed) (22 October), user profiles and organization webhooks (20 October), usage and cost analytics API (29 October), IP allowlisting (5 November), text watermarks on more models (3 November), monthly API credits included with Max, Ultra and Team plans (7 October). Managed Agents: `auto` permission policy (10 September), dynamic workflows beta (9 October), web domain controls (7 and 20 October). Deprecations: Sonnet 4.5 retires 30 November 2026; fast mode for Opus 4.8 ends the same day.
- **Source:** Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview (summarized fetch of entries from 1 September 2026 on). Read 9 November 2026.
- **Kind:** Anthropic docs (release notes)
- **Current?** Current to 9 November 2026. **28 December 2026:** A record up to 9 November 2026; H6 carries on from there.
- **Bears on:** Check release notes before relying on a tutorial; features move from beta to GA and parameters disappear within weeks.

#### H6. What changed on the platform from 10 November to 22 December 2026: the 5.6 models, async tools, resumable replies, and Managed Agents on Bedrock
- **Track:** status: history | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: never | about: api, managed-agents, opus-5.6, sonnet-5.6
- **What it says:** **Models:** Opus 4.5 deprecated (23 November); Sonnet 4.5 retired and fast mode removed from Opus 4.8 (30 November); Opus 5.6 and Sonnet 5.6 launched (21 December). **API:** async tools (9 December, in beta on Managed Agents); images from MCP tools, beta (18 December); the stop reason `schema_enforcement_failed` and thinking titles, beta (21 December); Resumable Messages, beta (22 December). **Managed Agents:** beta on Amazon Bedrock (1 December); agents that sign in to MCP servers as themselves, beta (8 December); approval rules for custom tools (9 December). **Accounts and tools:** Terraform provider, beta (3 December); OpenTelemetry traces out of beta, Sign in with Claude and a Rust SDK in beta (16 December); Enterprise Frontier Safeguards can be offered to a company's own customers (17 December). The API's security certificates are also changing, and it will require TLS 1.3 in the future.
- **Source:** Claude Platform release notes, https://platform.claude.com/docs/en/release-notes/overview. Entries from 10 November to 22 December 2026 read; the many Enterprise-only entries left out.
- **Kind:** documented. Anthropic's own change log.
- **Current?** A record of the past, complete to 22 December 2026, the newest entry on 28 December. Continues H5.
- **Find on page:** "We’ve launched async tools on the Messages API"; "We’ve launched Resumable Messages in beta"

#### H7. Five older Academy courses are retiring soon, and each names its replacement
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: learning-with-ai, api, mcp
- **What it says:** Building with the Claude API (now 67 lessons), Introduction to Model Context Protocol, Model Context Protocol: Advanced topics, Claude with Amazon Bedrock, and Claude on Google Cloud all carry a notice that they retire soon. The first points to four shorter courses: Claude Platform 101, Tool use with the Messages API, Introduction to evals, and Give Claude the right context. Both MCP courses point to Build an MCP server. The two cloud courses point to setup tutorials for their cloud and the same four courses. The Google Cloud lessons, written for Haiku 4.5, still teach setting temperature and starting Claude's reply for it, which current models reject (B9). A badge earned before a course retires stays valid. Platform 101 now has 13 lessons, and its model lesson has been rewritten to start with Opus.
- **Source:** Building with the Claude API, https://academy.claude.com/courses/building-with-the-claude-api; Introduction to Model Context Protocol, https://academy.claude.com/courses/introduction-to-model-context-protocol; Model Context Protocol: Advanced topics, https://academy.claude.com/courses/model-context-protocol-advanced-topics; Claude Platform 101, https://academy.claude.com/courses/claude-platform-101; Claude with Amazon Bedrock, https://academy.claude.com/courses/claude-with-amazon-bedrock; Claude on Google Cloud, https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai, with its lessons Temperature, https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/temperature, and Structured data, https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/structured-data. Course pages read, and those two lessons in full.
- **Kind:** documented. Anthropic on its own courses; no retirement date is given.
- **Current?** Current. Changes the advice in H1, H2 and D12 about where to start.
- **Find on page:** "This course is retiring soon."; "If you’re just starting, we recommend a newer course."

#### H8. The `claude-api` skill in Claude Code can move an app to a newer model, find the history edits that lose Claude's thinking, and check a Managed Agent's security settings
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, skills, api, managed-agents, thinking, security
- **What it says:** The skill comes with Claude Code and is also in Anthropic's public skills repository. `/claude-api migrate` changes model names, settings that no longer work and effort levels, and ends with a list for you to check. `/claude-api preserved-thinking-migration` records a few of your own sessions, replays them and fixes the edits that break the check in C27; the replays are billed, and it asks first. `/claude-api managed-agents-secure` reads an agent's settings and reports what to change without changing anything.
- **Source:** Claude API skill, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/claude-api-skill. Read in full.
- **Kind:** documented. Anthropic on its own skill; no figures on how well it does these jobs.
- **Current?** Current. A tool for the work in B8, B12 and C27. Its cost and prompt commands were tested in G13 and G15; its eval command is in G12.
- **Find on page:** "preserved-thinking-migration subcommand"

### I. Clouds, sign-in, data rules and billing

#### I1. On AWS and Google Cloud you choose between Claude run by Anthropic and Claude run by the cloud, and that decides who handles your data
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: api, privacy, amazon, google
- **What it says:** Claude Platform on AWS (May 2026) and Claude Models on Google Cloud, Anthropic managed (October 2026), give Anthropic's own service with the cloud's sign-in and billing; Anthropic handles the data. With Amazon Bedrock and the Google-managed version, the cloud company does, and Anthropic points buyers with strict data-location rules there. The Anthropic-run versions get most new features the same day but not all: the AWS one lacks fast mode, Sign in with Claude and Linked billing, and the Google one has no API keys, MCP tunnels or Linked billing. On AWS, workspaces made before 18 September 2026 may have data processed outside AWS.
- **Source:** Introducing the Claude Platform on AWS, https://claude.com/resources/articles/claude-platform-on-aws; Claude Platform is now available on Google Cloud, https://claude.com/resources/articles/claude-models-on-google-cloud-anthropic-managed; Claude Platform on AWS, https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws, "Features not supported"; Claude Models on Google Cloud (Anthropic managed), https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed. Articles read in full, docs in part.
- **Kind:** documented. Anthropic announcing its own products.
- **Current?** Current. The May article's line that data is always processed outside AWS has changed since.
- **Find on page:** "Anthropic operates the service and acts as the data processor"; "Fast mode: Not available on Claude Platform on AWS"

#### I2. Claude can now run inside a customer's own data center through AWS AI Factories
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-02 | checked: 2026-12-28 | shelf: 120d | about: api, amazon, data-centers, privacy
- **What it says:** AWS builds and operates a dedicated deployment in the customer's data center (the customer supplies space, power and cooling), and Claude is served through Amazon Bedrock with inference entirely on that hardware, so inputs and outputs stay on premises. Opus, Sonnet and Haiku are offered; access to Fable models varies by geography. It is limited to approved geographies and arranged through an Anthropic account team. The page notes that Amazon invests in Anthropic.
- **Source:** Run Claude on premises via AWS AI Factories, https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories. Read in full.
- **Kind:** documented. Anthropic announcing a product sold with an investor; no prices given.
- **Current?** New in December 2026.
- **Find on page:** "inputs and outputs stay on premises", "Access to Claude Fable models will vary by geography"

#### I3. US-only processing costs 1.1 times as much on Claude 4.6 and later, and there is no EU option on Anthropic's own API
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: api, privacy, pricing
- **What it says:** Two separate settings exist. `inference_geo` is set per request (`global`, the default, or `us`) and can be restricted or defaulted per workspace; `us` multiplies every token price, including cache reads and writes, by 1.1, and models older than 4.6 reject the parameter. Workspace geo, which governs storage and processing such as code execution, is fixed when the workspace is created, and `us` is the only choice. Rate limits are shared across geos. Bedrock and Google-managed Claude on Google Cloud set their own regional pricing.
- **Source:** Data residency, https://platform.claude.com/docs/en/manage-claude/data-residency. Read in full apart from most code samples.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. The 1.1x price is also in B4. This page offers no location other than the US for the first-party API.
- **Find on page:** "priced at 1.1x the standard rate"; "Only \"us\" and \"global\" are available"

#### I4. Servers can now sign in with tokens that expire instead of a stored API key, but an old key left in place quietly wins
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, security
- **What it says:** With Workload Identity Federation (since 17 June 2026), a server or an automated job proves who it is through a sign-in system it already has, such as AWS, Google Cloud or GitHub Actions, and gets a token that lasts an hour by default (the Console's setup wizard fills in 10 minutes). Nothing secret is stored. When you switch, unset `ANTHROPIC_API_KEY` everywhere and then delete the key, because the software uses the key first if it finds one. Each identity token usually works only once, so a retry loop that sends the same one again is refused. The docs say it is only as strong as the sign-in system behind it.
- **Source:** Workload Identity Federation, https://platform.claude.com/docs/en/manage-claude/workload-identity-federation, read apart from most code; Secure access to the Claude Platform with Workload Identity Federation, https://claude.com/resources/articles/workload-identity-federation, read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. A2 only said to check whether this could replace a key. The start page now recommends it for servers, a sign-in through the command-line tool on your own computer, and an API key only where neither works.
- **Find on page:** "instead of long-lived static API keys"; "the API key still wins at this stage"

#### I5. "Sign in with Claude" gives an app a user's identity only, not Claude usage, and some users can't use it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: api, plugins, connectors, mcp
- **What it says:** In beta since 16 December 2026, developers can let people sign up or in with their Claude account, from a plugin or connector's MCP server or from their own site (OpenID Connect). The app receives an account identifier and, if requested and approved, email and name; it cannot use or bill the user's Claude. Billing a customer's organization for API use is a separate beta, Linked billing. A new app works only for test users until Anthropic reviews it; some Claude Enterprise members cannot sign in this way, and the in-connector dialog also does not appear in the Claude mobile apps, so offer another login.
- **Source:** Let users sign up and connect to your plugin with their Claude account, https://claude.com/resources/articles/connect-plugins-with-claude-account (read in full); Let people sign in with Claude, https://platform.claude.com/docs/en/manage-claude/oauth-apps/sign-in-with-claude (read in full).
- **Kind:** documented. Anthropic on its own product, beta.
- **Current?** New in December 2026, beta. To show the choice while someone adds your connector in Claude, the connector also needs a published directory listing marked Verified, which Anthropic decides; on Enterprise plans the choice appears only on your test page (Add Claude as a sign-in option for your connector, https://claude.com/docs/connectors/building/sign-in-with-claude).
- **Find on page:** "doesn’t include Claude credits or usage from a Claude plan", "Give every account another way to log in"

#### I6. An iPhone or Mac app can call Claude straight from the device with no API key inside it and no server of your own
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, security, apple, frameworks
- **What it says:** Apple's App Attest proves that a copy of the app is genuine, and Anthropic then gives it a one-hour token that can only send messages and count tokens, billed to the developer. It identifies the app, not the person, so limits per user are up to the app. It works through the Claude for Foundation Models Swift package, which lets an app do small jobs on Apple's on-device model and pass harder ones to Claude. The package is in beta and needs the version 27 systems. Turning off an app's access is permanent.
- **Source:** App Attest for iOS and macOS apps, https://platform.claude.com/docs/en/manage-claude/app-attest, read in full; Building intelligent apps for Apple platforms with Claude in the Foundation Models framework, https://claude.com/resources/articles/claude-for-foundation-models (8 June 2026), read in full.
- **Kind:** documented. Anthropic on its own product, beta.
- **Current?** Current. An exception to the rule in A2 of keeping keys out of apps: there is no key to leak. The June announcement still describes signing in with an API key.
- **Find on page:** "ships no API key, and there is no proxy"; "They carry no end-user identity"

#### I7. A product can now charge Claude use to its customer's own Anthropic account, without ever holding the customer's key
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-17 | checked: 2026-12-28 | shelf: 30d | about: api, pricing, business, privacy
- **What it says:** With Linked billing (beta since 17 November 2026), the customer's admin approves the product once and can set a monthly cap. The product then chooses for each request who pays; if the customer can't be billed, the request is refused, never charged to the product. The requests still run under the product's account, so the customer's own zero-retention deal, health-data agreement and address limits don't apply. It doesn't cover batches, Managed Agents or code execution that is charged for. Customers billed through AWS, Google Cloud or Azure can't use it, and the monthly API credits in Max, Ultra and Team plans can't pay.
- **Source:** Linked billing on the Claude Platform, https://claude.com/resources/articles/linked-billing-on-claude-platform; Linked billing documentation, https://platform.claude.com/docs/en/manage-claude/oauth-apps/linked-billing. Both read.
- **Kind:** documented. Anthropic announcement and documentation, beta.
- **Current?** Current, beta; the list of what it covers may grow.
- **Find on page:** "No API key changes hands"; "It never bills you instead"; "monthly API credits that come with Claude Max"

#### I8. The API can send OpenTelemetry traces itself, with prompts and replies left out unless you ask for them
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-14 | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, monitoring, evals, privacy
- **What it says:** Generally available since 16 December 2026: the Anthropic SDKs and the API (for Messages, Message Batches and Managed Agents) emit spans for model calls and tool use to any OpenTelemetry tool; API-side tracing needs only a destination set in the Console or Admin API, no code change. The default content mode is metadata only; "Full content" adds prompts and responses, up to about 0.75 MB per span by default, dropping the system prompt and earliest messages first when over. Delivery is best effort, so spans are not a complete usage record. Organizations with HIPAA or FERPA restrictions get metadata only from API destinations.
- **Source:** Agent observability on the Claude Platform, https://claude.com/resources/articles/agent-observability-on-the-claude-platform (read in full); OpenTelemetry tracing for the Claude API, https://platform.claude.com/docs/en/manage-claude/opentelemetry (read through content modes, counting tokens).
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; opened as a public beta in October and left beta on 16 December 2026.
- **Find on page:** "OpenTelemetry tracing is now generally available", "Don’t rely on spans for a complete record"

#### I9. Zero data retention on the strongest models has gaps: files, batches and Managed Agents aren't covered
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, managed-agents, privacy, monitoring, fable-5.2, opus-5.6
- **What it says:** Enterprise Frontier Safeguards lets approved companies use models such as Fable 5.2 without Anthropic keeping their prompts and replies; encrypted safety records go to storage the company owns. It covers Messages API requests, not what other features store: code execution containers, uploaded files, batch results and Managed Agents sessions. In such a workspace, Managed Agents won't run sessions and new batches are refused, so use separate workspaces for other work. Since 17 December 2026 approved companies can also offer it to their own customers, in beta; both sides must be eligible.
- **Source:** Enterprise Frontier Safeguards, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview; Human Review and Access Transparency, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/human-review-and-access-transparency; Offer zero data retention with Enterprise Frontier Safeguards to your eligible customers, https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards. All read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. For companies only. Opus 5.6 also needs 30-day retention unless the organization qualifies (B12).
- **Find on page:** "It does not cover data that Claude Platform features store for their own use"; "both your company and your customers need to be eligible"

#### I10. The Compliance API gives Claude API organizations an audit trail of admin and resource actions, not their prompts or replies
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-30 | checked: 2026-12-28 | shelf: 120d | about: api, privacy, monitoring, security
- **What it says:** Launched for the Claude Platform in March 2026, it returns events such as adding a member, creating an API key, or creating, downloading and deleting files, filtered by time, user or key, and does not log model interactions. A Console organization's admin can now usually turn it on from the Console's Compliance page (at launch it took the account team), and it records nothing from before that. The current docs still say chat, file and session content endpoints serve Claude Enterprise data only, not Console API workloads.
- **Source:** Audit Claude Platform activity with the Compliance API, https://claude.com/resources/articles/claude-platform-compliance-api, read in full; Compliance API, https://platform.claude.com/docs/en/manage-claude/compliance-api, "How the Compliance API works"; Set up the Compliance API, https://platform.claude.com/docs/en/manage-claude/compliance-api-access, "Enable the Compliance API".
- **Kind:** documented. Anthropic about its own product.
- **Current?** Current per the live docs page. The docs also describe newer Enterprise features outside this claim.
- **Find on page:** "The API does not log inference activities" ; "serve Claude Enterprise data only"

#### I11. With Enterprise Frontier Safeguards your own team reviews flagged cases, but can't read the stored prompts and replies, even in your own storage
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-23 | checked: 2026-12-28 | shelf: 120d | about: api, privacy, monitoring, fable-5.2, opus-5.6
- **What it says:** Prompts, replies and Claude's reasoning are written, encrypted in Anthropic's format, to Amazon or Google storage the company owns. Automated monitoring reads them there for misuse spread over many requests, including agents going beyond what the user meant. When it finds something it creates a "Safety Case", which leaves out the prompts and replies, for the company's staff to review; Anthropic's staff don't. Anthropic doesn't charge for it, though the cloud provider bills for storage. On the Claude Platform it covers every model used in the workspace, and is open only to organizations that don't process protected health information.
- **Source:** Zero data retention with Enterprise Frontier Safeguards is now in beta, https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards; Enterprise Frontier Safeguards, https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview. Both read in full.
- **Kind:** documented. Anthropic on its own product; no figures on how often the monitoring is right or wrong.
- **Current?** Current, in public beta, for companies Anthropic approves. What it doesn't cover is in I9. On Amazon Bedrock and the Google-managed version, Opus 5.6 data might not go to the company's storage at all.
- **Find on page:** "They do not include inputs and outputs"; "read Sealed Safety Data, even in your own bucket"

#### I12. If your product runs Claude for customers and doesn't send user profile IDs, one customer's misuse can get your whole organization restricted or banned
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, business, privacy, misuse
- **What it says:** Every request your product makes for its customers arrives under your organization. A user profile is an ID you create for each customer and send with each of their requests, so that a restriction or ban can fall on that customer alone. You don't have to share identifying details. This includes products where customers never see the name Claude, such as a support chatbot. You don't need it if only your own company uses Claude.
- **Source:** User profiles, https://platform.claude.com/docs/en/manage-claude/user-profiles. Read in full.
- **Kind:** documented. Anthropic on its own platform; it doesn't say how often such bans happen.
- **Current?** Current: the live page said this on 28 December 2026.
- **Find on page:** "one end customer’s usage can lead to a restriction or a ban"

#### I13. A system prompt alone doesn't stop a product counting as open-ended, which limits which customers can get no-retention terms
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, business, privacy
- **What it says:** Anthropic calls an offering "promptable" if customers can both ask in their own words and get back whatever they ask for, even within one field such as legal research. Only a limit your product enforces makes it non-promptable. In a promptable offering, each customer must be eligible before you serve them with Enterprise Frontier Safeguards or, on certain models, zero data retention; the rest get standard retention, for example in a separate workspace. If unsure, treat it as promptable until Anthropic answers, and classify it again before adding a chat box, custom instructions, an API or file uploads.
- **Source:** Promptable and non-promptable offerings, https://platform.claude.com/docs/en/manage-claude/user-profiles/promptable-offerings, read in full; Offer zero data retention to your end customers, https://platform.claude.com/docs/en/manage-claude/user-profiles/offer-zero-data-retention, "How offering ZDR works".
- **Kind:** documented. Anthropic's rules for its own programs.
- **Current?** Current; adds to I9. Matters only if you sell a product to other businesses.
- **Find on page:** "A system prompt alone isn’t enough"; "offer ZDR only to eligible business customers"

#### I14. A server that forwards a browser's request unchanged can get a 401 with a valid key, if the organization has older zero-retention or HIPAA settings
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, security, privacy
- **What it says:** The API takes a call straight from a browser only if it carries a special header, and some organization settings, including Legacy zero data retention and HIPAA readiness, block such calls altogether. Both rules look for an `Origin` header, which browsers add. A server that passes the browser's request on as it is keeps that header and is treated as a browser, so have it build a new request instead.
- **Source:** Authentication, https://platform.claude.com/docs/en/manage-claude/authentication, "Browser-based applications". Read in full.
- **Kind:** documented. Anthropic on its own API.
- **Current?** Current. Keys still don't belong in a web page (A2).
- **Find on page:** "CORS requests are not allowed for this Organization"; "keeps the browser’s Origin header"

## Changes since the 31 October research

- **New top model.** Claude Fable 5.2 and Mythos 5.2 launched 9 November 2026 at $8/$40 per million tokens (Fable 5.1 was $10/$50). Fable 5.1 is now listed as legacy. The models overview, intro and choosing-a-model pages now say to move to Fable 5.2 (not 5.1) when Opus 5.5 at higher effort falls short. `Current models.md` (F1, F2, and its Fable 5.1 sections) describes Fable 5.1 as the top model; that is now out of date (B1, B6).
- **One Fable 5.1 tip no longer works on Fable 5.2.** "Answer directly without deliberating"-style lines don't stop Fable 5.2 from thinking at medium and above; lower the effort instead (B6). `Current models.md`, B5, cites a similar line for Opus 5.5, which is unaffected.
- **New Fable 5.2 behaviors** to know: early stopping at low and medium effort, close following of style rules, self-review with subagents at xhigh and max effort, and stale "never" rules piling up caution (B6, B7).
- **API version 2026-10-21** (21 October) removed `temperature`, `top_p` and `top_k`; the earlier research doesn't mention it (B9).
- **Message threads beta** (2 November) and **cost and usage analytics API** (29 October) are new since the earlier research (C1, H5).
- **The cost-optimization page's full list of levers was read this time, and it now has Fable 5.2 figures** (G8). The 31 October reading covered mainly the "Combine models" section and skipped the last ~11 KB, so the lever list may be newly read rather than newly added.
- **Rate limits** now list Fable 5.2 with lower Start-tier token limits than Opus 5.5 (G7).

## Where sources disagree

- **Which model to start with: now mostly settled.** On 9 November the docs, the Academy and the pricing page each gave a different starting model. On 28 December all three say to start with Opus when unsure and to change the effort before the model (B10). Two other routes remain: the choosing-a-model page still offers starting from Haiku 5.5 for simple, high-volume or cost-sensitive work (B2), and the Academy's evals course says to begin your own test with Haiku 5.5 and take the cheapest model that clears your floor (B3, G11). All agree that your own test decides.
- **Citations in web search.** The documentation says web search always gives citations. An Academy lesson says searches that filter their results, the default on newer versions, currently return none. Nobody has settled it here, so look at a real reply (D6, D19).
- **Fine-tuning.** A legal guide describes retraining Claude on your own examples; the glossary says the Claude API doesn't currently offer it. The glossary is the page that speaks about availability (A12).
- **Temperature.** The Academy "Temperature" lesson (in Building with the Claude API and its cloud copies) teaches setting temperature between 0 and 1 by task (the same lesson title appears in the Bedrock and Google Cloud courses). The current docs say a non-default value returns a 400 error on Claude 4.7 and later models, and with API version 2026-10-21 any value does (B9, H2). Follow the docs: all three courses are retiring (H7).
- **Prefill.** The "Increase output consistency" and "Reduce prompt leak" pages still list prefilling as a technique while noting it isn't supported from Claude 4.6 on; the Messages API page says it returns a 400 error (B9, G4, G6).
- **Which compaction to use.** The context windows page calls server-side compaction the primary strategy; the compaction page says to use on-demand compaction wherever available; Platform 101's code uses an older threshold-compaction header on Opus 5 (E1 to E3). All three still said this on 28 December 2026. These may be compatible, since both are server-side (helper's inference), but they point to different features.
- **Fable for deep research.** The selection matrix lists Fable 5.2 for multistep deep research, but the cost page reports that on DeepResearch Bench II Fable 5.2 cost 4.3x Sonnet 5.5 with no measurable score gain (B2, G8). The cost page's own advice: "On research tasks, measure the model you ship."
- **Grader model on the eval page.** Still says to grade with a different model while its examples use one model for both, Opus 5.6 as of 28 December 2026 (G1; already noted in `Testing changes (evals).md`).

## What first-party sources don't cover

Written 9 November 2026; later changes are dated.

- **Fable 5.2 in Academy.** No Academy course or tutorial mentions Fable 5.2 yet (it launched today); Platform 101 still calls Fable 5.1, Sonnet 5 and Haiku 4.5 current. Searched with the Academy list tool (product api). **28 December 2026:** Out of date for Platform 101, whose model lesson has been rewritten (B3, B10).
- **A docs-side rule for choosing between the Agent SDK and Managed Agents.** The only side-by-side table is on the Agent SDK page (code.claude.com); the Managed Agents overview compares itself only with the Messages API. (After the first check: the use-case guides overview gives a short three-way framing; see A6.) Searched the intro, Messages API, tool use overview and Managed Agents overview.
- **How tier upgrades work in numbers.** The rate limits page names the tiers and spend caps but gives no deposit thresholds for moving up (summarized fetch).
- **Budget advice for students or very small projects.** Beyond spend limits, no first-party page read here addresses hobby or school-scale budgets. **28 December 2026:** New accounts no longer get free credits (B11).
- **The MCP tunnels page** was not read in full in November; it has been since (D41, D42) (the "Iterate the prompt before you upgrade the model" lesson was read after the first check, see G11); nor were most of the 75 lessons in Building with the Claude API.
- **The full release notes page** (over 100,000 characters) was read only from 1 September 2026 onward.
- **What to do when Claude itself is overloaded (added 28 December 2026).** The pages read for C21 to C26 give no figure for how often 529 errors happen and no advice on moving to another model or cloud while they last. Built-in fallback covers refusals only (C23). Accounts from people who run such apps, and status.claude.com, would be the places to look.
- **Timeouts in the other SDKs (added 28 December 2026).** Only the Python and TypeScript pages were read (C22). The troubleshooting pages for fallback, and the page of rules for server-side fallback requests, were not read.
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
