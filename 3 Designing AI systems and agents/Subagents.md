# Subagents (helpers) and multi-agent setups, as they work now

What Anthropic's pages say about helper Claudes: what each kind sees, how to define and brief them, what they cost, when not to use them, and how far a helper works as an independent reviewer.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

A caution on scope: almost all of the detailed pages are Claude Code docs (code.claude.com). The Claude app with a linked folder is a Claude Code-based harness that may expose fewer options than the Claude Code CLI does (see "What first-party sources don't cover").

**Updates, 22 December 2026** (newer than the findings they name):
- **Finding 5 (at most 20 helpers at once):** since 2.1.349 the limit is 64, or 32 on a computer with 4 GB of memory or less.
- **Findings 8 and 9:** `opus` follows the parent chat's exact Opus, otherwise the current one (Opus 5.6 since 21 December 2026). Effort is decided in this order: the `CLAUDE_CODE_EFFORT_LEVEL` variable, the call, the agent file, the chat.
- **New, seen in transcripts on 21 and 22 December 2026:** the app copies messages the person typed into agents the chat starts, before their prompt, even with `omitClaudeMd`. Undocumented. Claude Code 2.1.354 fixed a like fault for some agents; the changelog doesn't say it is this one (finding 42).
- **Section G:** an 8 December 2026 post, on a made-up customer-support desk, found that reviews of stages in the middle and forced hand-offs cost more without a gain; one check of the finished work, with the failures sent back and a retry limit, held up. Not shown for writing. Finding 38 has the rest of the post.

## Findings

### A. What each kind of helper sees

#### 1. Explore and Plan still start without CLAUDE.md, but the "no project rules" has one gap
- **What it says:** The built-in Explore and Plan helpers skip the whole CLAUDE.md hierarchy (managed policy files included) and the git status snapshot, to keep research fast and cheap. Every other built-in and custom helper loads the full hierarchy (user, project, local, managed policy, and AGENTS.md files). (For `omitClaudeMd` helpers, finding 7, managed policy files do still load.) The one gap: for Explore, Plan and `omitClaudeMd` helpers, a subfolder's `CLAUDE.md` and matching path-scoped rules still load when the helper works with files in that subfolder. Exact words: "Explore and Plan start without your CLAUDE.md files and the git status snapshot".
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Built-in subagents" and "Manage subagent context > What loads at startup". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current Claude Code docs (they name Opus 5.5 and Fable 5.1 elsewhere). Confirms the 30 October finding and adds the subfolder exception.

#### 2. No non-fork helper gets the conversation, earlier skills, files already read, or Claude Code's auto memory
- **What it says:** Each non-fork helper starts with a fresh, isolated context. It doesn't see the conversation history, skills already used, or files Claude has already read. It works only from the delegation message Claude writes. The main conversation's auto memory isn't loaded, and the user's output style doesn't apply. A helper's context window is sized by its own model. The memory page repeats this: "The main conversation's auto memory isn't loaded into subagents".
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "What loads at startup". How Claude remembers your project, https://code.claude.com/docs/en/memory, section "Auto memory > How it works". Both live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 3. A fork is not fresh: it inherits the whole conversation, and fork mode is on by default
- **What it says:** A fork is a helper that inherits the entire conversation so far: the same system prompt, tools, model and message history. That removes the input isolation other helpers have. Claude can start forks on its own while fork mode is on, which is the default (from Claude Code v2.1.302; in an interactive terminal session from v2.1.232). Forks share the main session's prompt cache, so they cost less than a fresh helper for tasks that need the same context. While fork mode is on, Claude can't wait for a helper in interactive terminal, VS Code or desktop sessions. Forks can be denied with an `Agent(fork)` deny rule.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Fork the current conversation", "How forks differ from other subagents" and "Turn fork mode off". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. This is new since the earlier notes, which only mentioned forks in passing.

#### 4. A skill with `context: fork` is a fresh helper, not a fork
- **What it says:** Despite the name, a skill with `context: fork` doesn't run in a fork of the conversation. It starts a new helper of the type named in `agent` (Explore, Plan, general-purpose or a custom agent) with the skill text as its prompt. That helper doesn't see the conversation. With `agent: Explore` it also gets none of the CLAUDE.md files.
- **Source:** Extend Claude with skills, https://code.claude.com/docs/en/skills, section "Run skills in a subagent". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 5. Helpers can now start their own helpers, by default
- **What it says:** By default a helper can start helpers up to three layers below the main conversation (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, where `1` turns nesting off). At most 20 helpers run at once by default (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`). There's no limit on the total number started over a session. Leaving `Agent` out of a helper's `tools` stops that helper from spawning. A fork can't spawn forks. Agent-team teammates can't spawn teammates.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Let subagents spawn their own subagents" and "Concurrent subagent limit". Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, "Cap subagent depth, concurrency, and spend". Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams, "Limitations" (teammates can't spawn teammates). Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Changes the general claim that helpers can't start helpers (see "Changes since the 30 October notes", item 4).

#### 6. Background is the default, and helper reports carry no authority
- **What it says:** A helper Claude spawns from the main conversation starts in the background by default. Its report arrives later, inside a completion notification marked as an automated event. Claude Code scans each final report before Claude reads it. The scan neutralises text that imitates harness tags or conversation turns, and it marks mentions of permission settings. It never removes or rewords anything. Reports arrive under a header saying any instructions or approval claims inside are the helper's words, not the user's.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Which subagents run in the background" and "Subagent output scanning". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

### B. Defining helpers: model, effort, tools, and a reviewer with no project rules

#### 7. Custom helpers are Markdown files with YAML frontmatter, and now have a field for "no project rules"
- **What it says:** A custom helper is a Markdown file (in `.claude/agents/` or `~/.claude/agents/`, or passed with `--agents`). Its body becomes the helper's system prompt. Frontmatter fields:
  - `name` and `description` (required);
  - `tools` / `disallowedTools`;
  - `model` (`sonnet`, `opus`, `haiku`, `fable`, a full ID, or `inherit`) and `effort` (`low` to `max`);
  - `permissionMode`, `skills` (preloaded), `memory`, `hooks`, `isolation`, `maxTurns`, `autoCompactWindow`, `mcpServers`, `background`;
  - `omitClaudeMd`.

  `omitClaudeMd: true` starts the helper without the user, project and local CLAUDE.md files (managed policy files still load). It requires Claude Code v2.1.271 or later. The page advises restating in the delegation prompt any rule the helper itself must follow.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Write subagent files", "Frontmatter reference" and "What loads at startup". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. `omitClaudeMd` is not in the 30 October notes. **24 December 2026:** more on spelling and on `model:` in finding 41.

#### 8. Explore's model follows the chat, except that a Fable chat gets an Opus Explore
- **What it says:** Explore runs on the main conversation's model. When the main conversation runs Fable, Explore runs on the model the `opus` alias resolves to, on a Claude subscription, Console account or LLM gateway. It stays on the main model on Bedrock, Google Cloud, Foundry and some gateways. Plan inherits the main model. `CLAUDE_CODE_SUBAGENT_MODEL` alone doesn't change Explore or Plan. The page gives one model order for subagents in general:
  1. the per-invocation `model` parameter;
  2. the definition's `model`;
  3. `CLAUDE_CODE_SUBAGENT_MODEL`;
  4. the main model.

  That general order lists the per-call `model` parameter first and names no exception for Explore or Plan, apart from the environment-variable point above. The page doesn't say explicitly whether a per-call model overrides Explore's own model rule.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Built-in subagents > Explore", "Choose a model" and "Run every subagent on one model". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Fable and `claude-opus-5-5`).

#### 9. Helpers inherit the chat's thinking setting; effort can be set per helper
- **What it says:** Since v2.1.198, helpers inherit the main conversation's extended-thinking setting, and there is no per-helper thinking setting. A helper's effort comes from its definition's `effort` field. Claude can also pass a per-invocation `effort` (v2.1.292 or later), which overrides the field. The `CLAUDE_CODE_EFFORT_LEVEL` environment variable overrides both. Separately, the costs page says thinking can't be turned off on Opus 5.5, Sonnet 5.5, Haiku 5.5 or the Fable models.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Choose a model" (thinking paragraph) and "Choose an effort level". Manage costs effectively, https://code.claude.com/docs/en/costs, "Adjust extended thinking". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **24 December 2026:** a level saved for 5.5 does not carry over to 5.6 (finding 42).

#### 10. A reviewer's limits are best enforced by its tool list, not by its prompt
- **What it says:** Giving a custom helper only `tools: Read, Grep, Glob` makes a reviewer that can't edit anything. That limit is enforced by Claude Code rather than requested in a prompt. The page's sample reviewer file tells the helper it is reviewing code it didn't write. It asks for only the gaps that affect correctness, and says to skip style. A tool left out of the list is absent from the helper's session entirely. The SDK page says the same.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, section "Know what subagents cost". Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, "Tool restrictions". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (best practices names Opus 5.5 and Fable 5.1).

### C. Briefing a helper, and what it should return

#### 11. The only thing a helper receives from the parent is the prompt string
- **What it says:** A non-fork helper gets its own system prompt, the Agent tool's prompt, CLAUDE.md (unless `omitClaudeMd`) and its tools. It gets none of the parent's conversation, tool results or system prompt. So file paths, error messages and decisions must be written into the prompt. The parent receives the helper's final report but may summarise it. To keep a helper's output word for word, the orchestrator must be told to. Exact words: "To preserve subagent output verbatim in the user-facing response, include an instruction".
- **Source:** Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, section "What subagents inherit" (table and note). Live doc, read 31 October 2026 (platform.claude.com/docs/en/agent-sdk/subagents now redirects here).
- **Kind:** Anthropic docs
- **Current?** Current (SDK versions up to v0.3.296 named).

#### 12. Brief with an objective, an output format, tools and sources, and boundaries; scale the number of helpers to the task
- **What it says:** The research-system post still gives the four parts of a good delegation: objective, output format, guidance on tools and sources, and clear task boundaries. Vague briefs led to duplicated work. Simple fact-finding needs one agent with 3 to 10 tool calls; complex research might use more than 10 helpers with divided responsibilities. Helpers can write their work to files and pass back lightweight references, which avoids passing everything through the lead. Domains where all agents must share the same context are a poor fit for multi-agent setups today.
- **Source:** How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system, sections on prompt engineering for the lead agent, and the later sections on artifacts written to files. Published 13 June 2025; page metadata shows modified 9 October 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude Opus 4 and Sonnet 4. The page was touched on 9 October 2026, but the guidance is unchanged. The newer posts below (January and October 2026) agree on decomposition and add the "fold first" view.

#### 13. Condensed returns are the default pattern; exact excerpts are a deliberate choice
- **What it says:** A helper may explore with tens of thousands of tokens but returns only a condensed summary, "often 1,000-2,000 tokens". That keeps the detailed search context isolated in the helper. The Claude Code page warns that many helpers each returning detailed results can use up a lot of the main context. The best-practices page advises asking for short summaries back.
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, section "Sub-agent architectures" (under "Context engineering for long-horizon tasks"). Published 29 September 2025; modified 18 October 2026. Also Create custom subagents, "Run parallel research" warning, and Best practices, "Know what subagents cost".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** The 2025 post is not tied to a model; nothing newer contradicts it. No first-party page discusses returning exact quotes in place of a summary.

### D. When not to use helpers, cost, and parallel versus in sequence

#### 14. Newest guidance: start with one agent, and keep helpers only where they earn their place
- **What it says:** An October 2026 Claude article argues that one agent loop with progressive disclosure (skills, tool search) often beats multi-agent designs on quality, cost and latency. One customer saw a roughly 2x faster runtime after switching to a single loop. Helpers still make sense in three cases:
  - one loop shows measurable degradation from context bloat;
  - parallel tasks benefit from fresh, discardable context windows;
  - one agent struggles to choose tools, or the prompt has conflicting instructions.

  Elsewhere the article calls helpers effective at verification, parallel work and modular permissioning. It lists black-box verification and independent research paths among the good places to split work.

  Splitting by problem type degrades fidelity at each handoff. Split by context instead. Fold one helper in at a time, compare on an eval, and run each task more than once (a regression showed up in only one of two runs). Exact words: "keep it as a subagent only if the folded version scores worse".
- **Source:** Building agents: When to fold subagents into your main agent loop, https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop, section "Using an agent loop with progressive disclosure", the paragraph beginning "To be clear, subagents still have their place" (no heading of its own), and "Reducing subagents over time". Published 22 October 2026, by Diane Sarkis.
- **Kind:** Anthropic (claude.com) article
- **Current?** The newest page found. Names Opus 5.5 and Fable 5.1. **24 December 2026:** newer pages agree on the whole (findings 38 to 40).

#### 15. Split by context, not by kind of task; verification is the clean exception
- **What it says:** Multi-agent setups typically use 3 to 10 times more tokens than one agent on the same task. Splitting work by kind (one agent writes, one tests, one reviews) loses context at each handoff. Split only where context can truly be isolated. Verification is the exception that splits cleanly, because the verifier needs only the artifact, the criteria and tools, not the build history. Parallel helpers buy thoroughness, not speed, and often take longer overall. Main failure mode, which the post calls the early victory problem: a verifier runs one or two checks and declares success. Exact words: "Without explicit requirements for comprehensive validation, verification agents take shortcuts."
- **Source:** When to use multi-agent systems (and when not to), https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them, sections "Context-centric decomposition" and "The verification subagent pattern". Published 23 January 2026.
- **Kind:** Anthropic (claude.com) blog
- **Current?** Written in the Claude 4.5 era (it names Opus 4.5; its code uses Sonnet 4.5). The October 2026 fold article agrees and goes further.

#### 16. What helpers cost, from the current Claude Code docs
- **What it says:**
  - Helper cost is mostly tokens, counted against the same usage as the main chat.
  - A fresh helper must first gather context the chat already had, so it can be slower than doing the task in place.
  - By default it is the same model (or a smaller one): parallelism or fresh eyes, not a smarter answer. Exact words on review: "A fresh reviewer does help, because it hasn't seen your reasoning".
  - Helpers' prompt cache lasts five minutes unless changed. The main chat on a subscription gets about an hour.
  - The old advice to use subagents to protect the context window is listed under "What you can stop doing", because running out of context is now rare with 1M-token windows.
  - Agent teams use about 7x more tokens than standard sessions when teammates run in plan mode.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, sections "Know what subagents cost", "Keep cost and context down" (note) and "What you can stop doing". Manage costs effectively, https://code.claude.com/docs/en/costs, "Manage agent team costs". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Opus 5.5 and Fable 5.1). **24 December 2026:** the first half of the row quoted here is in finding 39.

#### 17. When to stay in the main conversation
- **What it says:** Stay in the main conversation when:
  - the task needs frequent back-and-forth or iterative refinement;
  - several phases share a lot of context;
  - it is a quick targeted change;
  - latency matters.

  Use helpers for verbose output you won't need, enforced tool limits, or self-contained work that can return a summary. Parallel helpers work best when the research paths don't depend on each other. Chained helpers suit multi-step work, with Claude passing the relevant context from one to the next. The prompting guide's sample line tells Claude to work directly, without delegating, on simple tasks, sequential steps, single-file edits, and tasks that need context kept across steps.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Choose between subagents and main conversation", "Run parallel research" and "Chain subagents". Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Agentic systems > Subagent orchestration". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (the prompting page lists models through Fable 5.1 and Opus 5.5).

#### 18. Current models over-delegate; Opus 5's suggested damping prompt even says not to verify with helpers
- **What it says:** Opus 5 delegates more readily than earlier models. Delegation is worthwhile for genuinely independent, sizeable work but multiplies cost and time on small tasks. The suggested delegation line tells Claude to delegate only large, independent, parallel work, to use one helper rather than several when one will do, and to "do not use subagents to verify or double-check your own work." The same page says Opus 5 coordinates writer-verifier patterns well. It also says explicit verification instructions cause over-verification and should be removed. The Claude Code `claude_code` preset adds its own no-Agent-unless-asked line on Opus 5. The Opus 5.5 page doesn't restate any of this; it says the Opus 5 patterns "remain a reasonable starting point".
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, sections "Capability improvements", "Task scope and over-verification" and "Controlling subagent spawning". Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, opening relation to Opus 5. Subagents in the SDK, "Run Opus 5 with subagents". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5. The Opus 5.5 page carries it forward without restating it.
- **Added 18 November 2026:** the general prompting page has its own damping sample, separate from the Opus 5 page's. It is introduced with "If you’re seeing excessive subagent use, add explicit guidance about when subagents are and aren’t warranted:". The sample prompt (sample text, not the page's own advice) reads: "Use subagents when tasks can run in parallel, require isolated context, or involve independent workstreams that don't need to share state." Its second sentence (work directly on simple, sequential or single-file tasks) is paraphrased in finding 17. Unlike the Opus 5 sample, it says nothing against using helpers to verify. Source: Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Agentic systems" > "Subagent orchestration", code block "Sample prompt for subagent usage". Live doc, undated; quote checked 18 November 2026 against the page's raw text.

#### 19. Fable models: use helpers often, asynchronously, and verify with fresh-context helpers
- **What it says:** The Fable 5 guide says Fable 5 dispatches parallel helpers more readily and more dependably than earlier models. It advises using helpers frequently, with explicit guidance on when to delegate, and preferring asynchronous communication over blocking. Under "Recommended scaffolding changes" it says: "Separate, fresh-context verifier subagents tend to outperform self-critique." The Fable 5.1 guide adds one section: let the lead keep working while helpers run, which lowered time to completion on coding at similar quality and cost. It also notes "The model still often waits."
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, sections "Capability improvements", "Parallel subagents" and "Recommended scaffolding changes". Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, section "Let the lead agent keep working while subagents run". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The Fable 5 page is for Fable 5 / Mythos 5. The Fable 5.1 page says Fable 5 prompts should perform well on 5.1 and doesn't contradict the verifier line.

### E. Helpers as independent reviewers: what Anthropic says about their independence and limits

#### 20. Anthropic's own reviewer is independent of the conversation, not of the project rules
- **What it says:** `/code-review` runs in a background helper with its own context window. The `/code-review` page says that in a terminal session it runs the review as a "forked subagent". Per the skills page (finding 4), a forked skill is a fresh helper, not a copy of the conversation. The best-practices page describes it as a fresh helper that never saw the conversation, so it isn't swayed by the reasoning behind the code. The `/code-review` page also says the review follows the project's CLAUDE.md. At `low` effort it reports only its most confident findings (fewer false positives); higher effort widens coverage. The best-practices page adds that a second session is the easiest independent reviewer to get.
- **Source:** Review locally with /code-review, https://code.claude.com/docs/en/code-review-local, sections "Keep working", "What the review reads and edits" and "Tune effort and arguments". Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Give Claude a check to run" and "Run sessions in parallel". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 21. A reviewer asked to find problems will always find something; ask for everything, then filter separately
- **What it says:** The best-practices page warns that a reviewer asked to find problems will always find something. Fixing every finding adds needless layers, so the sample prompt names what to skip (style). The Opus 5 page warns the other way: telling a reviewer to report only high-severity issues may make it report less. It advises asking for everything and filtering in a separate pass.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Review against your spec" (note). Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, code review passage. Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; already partly in the 30 October notes, restated here because both sides matter for reviewer prompts.

#### 22. Separate evaluators are still lenient; they need criteria and calibration, and their value depends on the task
- **What it says:** Separating the worker from the judge is a strong lever, but the evaluator is still an LLM inclined to be generous toward LLM-written work. Out of the box Claude was a poor QA agent that talked itself out of real issues. What helped: concrete grading criteria, few-shot examples with detailed score breakdowns, and tuning the evaluator against the author's own judgments. Agents passed work through files. With a newer model the evaluator became one pass at the end, and it was unnecessary overhead for tasks the generator handled reliably alone. Exact words: "the evaluator is not a fixed yes-or-no decision."
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, sections on the generator/evaluator split and the later model update. Published 24 March 2026; page metadata shows modified 18 October 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude Opus 4.5 / 4.6. Nothing newer found that replaces it; the October 2026 fold article agrees on keeping independent verification.

#### 23. Humans defer to an agent's lean on judgment calls, and it is hard to see
- **What it says:** In an Anthropic study, 50 professional analysts using a Claude Code agent (Opus 4.8, High effort) went with the agent's secretly randomised lean 86% of the time on judgment calls where both options were defensible. When the agent disagreed with a preference they had already stated, they switched 60% of the time (from only 38 cases). 77% repeated the agent's arguments, but only 15% credited it. Experience didn't predict deference. The authors suggest agents present the strongest case for each option, or ask for the person's view first. Exact words: "Deferral of this kind is hard to detect."
- **Source:** How AI agents shape experts' judgment calls, https://www.anthropic.com/research/agents-judgment-calls, findings and implications sections. Published 27 October 2026 (Herdağdelen, Joren, Tamkin).
- **Kind:** Anthropic research
- **Current?** Four days old. One task, one model (Opus 4.8), with deliberately strengthened leans; the authors say real effects may be smaller.

### F. Agent teams and Agent SDK orchestration

#### 24. Agent teams are experimental, load full project context, and cost much more
- **What it says:** Agent teams are disabled by default (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`) and experimental. Teammates are full, separate sessions that share a task list and message each other. Each loads the same project context as a regular session (CLAUDE.md, MCP servers, skills) and gets the spawn prompt. "The lead's conversation history does not carry over." Teams cost significantly more tokens and add coordination overhead. They suit research, review, and competing hypotheses, where teammates try to disprove each other because sequential investigation anchors on the first theory. They are worse for sequential work. Start with 3 to 5 teammates. When enabled, a helper Claude names launches as a teammate, so teams can form unasked. They don't spawn in non-interactive or Agent SDK sessions.
- **Source:** Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams, sections "When to use agent teams", "Compare with subagents", "Context and communication", "Use case examples" and "Choose an appropriate team size". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 25. Agent SDK: the same helper model as Claude Code, plus hard caps on spawning and spend
- **What it says:** In the SDK, helpers are defined in code (`agents` with `AgentDefinition`: description, prompt, tools, disallowedTools, model, effort, skills, memory, maxTurns, background, `omitClaudeMd` in TypeScript only, and more). They can also come from `.claude/agents/` files. Without a `subagent_type`, Claude gets the built-in general-purpose helper. Helpers run in the background by default. Explore and Plan are one-shot and can't be resumed; custom or general-purpose helpers can be. Depth, concurrency and a `max_budget_usd` spend cap bound how far one prompt can grow into a tree of agents. Prompt steering alone doesn't. For dozens to hundreds of agents, a `Workflow` tool runs the orchestration as a script outside the conversation.
- **Source:** Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, sections "AgentDefinition configuration", "Resume subagents", "Cap subagent depth, concurrency, and spend" and "Scale up with dynamic workflows". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

### G. Added 16 November 2026: verifier loops, when to delegate, and checks enforced by structure

#### 26. A verifier is only as good as its criteria; cap the rounds with a fallback; and a verifier may miss problems when judging is as hard as producing
- **What it says:** In the generator–verifier pattern, a generator's output goes to a verifier that accepts it or returns feedback, and the loop runs until the verifier accepts or a maximum number of rounds is reached. Use it when quality is critical and the criteria can be made explicit, and where a wrong output costs more than another round. Its three failure modes:
  - **No criteria.** Exact words: "The verifier is only as good as its criteria." A verifier told only to check whether the output is good will rubber-stamp it; building the loop without defining what verification means gives the look of quality control without the substance.
  - **Judging no easier than producing.** The pattern assumes generating and verifying are separable skills. If evaluating a creative approach is as hard as generating one, the verifier may not reliably catch problems.
  - **Stalling.** If the generator can't act on the feedback, the loop oscillates. A maximum number of rounds with a fallback (escalate to a human, or return the best attempt with caveats) prevents that.

  For most uses it recommends starting with orchestrator–subagent, which "handles the widest range of problems with the least coordination overhead"; in general, start with the simplest pattern that could work and evolve from there.
- **Source:** Multi-agent coordination patterns: Five approaches and when to use them, https://claude.com/resources/articles/multi-agent-coordination-patterns, the introduction, "Pattern 1: Generator-verifier" ("How it works", "Where it works well", "Where it struggles") and "Getting started". Published 10 April 2026, by Cara Phillips (with Eugene Yan, Jiri De Jonghe, Samuel Weller and Erik S.). Read 16 November 2026 with the built-in browser's page text; quotes checked against the live page.
- **Kind:** Anthropic (claude.com) article
- **Current?** The body names no model; it builds on the January 2026 post in finding 15 (it calls the no-criteria failure that post's early victory problem). Nothing newer contradicts it.

#### 27. When helpers pay for themselves in Claude Code, and when they don't
- **What it says:** Helpers suit research that needs dozens of files, independent pieces of work, a fresh perspective (an unbiased review without the conversation's assumptions or blind spots), a second opinion before committing, and pipelines with clear hand-offs. A strong signal, in the page's words: ten or more files to explore, or three or more independent pieces of work. To get a clean review, ask for a helper that doesn't see the earlier discussion. A custom helper's description decides when Claude delegates to it, so name the trigger, not just the skill. Exact words on cost: "They're worth that cost when context isolation, parallelism, or a fresh perspective actually helps." Stay in the main conversation for:
  - sequential work where each step needs the last step's full output;
  - two helpers editing the same file in parallel;
  - small tasks, where delegation costs more than it saves;
  - work where helpers must talk to each other (they can only report back).

  Too many custom specialists make automatic delegation less reliable; most teams keep a handful of well-scoped ones.
- **Source:** How and when to use subagents in Claude Code, https://claude.com/resources/articles/subagents-in-claude-code, "When should you use subagents?", "How to direct subagent usage" and "When shouldn't you use subagents?". Published 7 April 2026; no author shown. Read 16 November 2026 with the built-in browser's page text; quotes checked against the saved excerpt and the live page.
- **Kind:** Anthropic (claude.com) article
- **Current?** Names no model; Claude Code. It agrees with findings 12, 14 and 17 and adds the ten-files / three-pieces signal and the handful-of-specialists point.

#### 28. Checks that must happen are better enforced by structure than by an instruction; a skeptic pass over every "confirmed" verdict
- **What it says:** A dynamic workflow is a script Claude writes that starts helpers in parallel or in stages and holds their results in variables. The worked example fact-checks ten claims in a draft against source files: one helper extracts the claims; one verifier per claim reads the sources fresh and must quote the exact lines it relied on; a skeptic helper re-reads the cited source for every "confirmed" verdict and tries to refute it; a last helper writes the report. Why: a single agent checking ten claims fills its context with every source and starts skimming by claim 7, and an instruction to double-check gets skipped under context pressure. The cookbook credits the catch of a subtle misquote ("the" versus "one of the") to the structure, not to a smarter model. The skeptic pass can be stricter than the answer key on loosely worded claims, a cost it accepts: an over-strict flag costs a minute of human review. Exact words: "A workflow is worth it when a task outgrows one context window, when verification has to be enforced by structure, or when the orchestration itself is worth keeping." Most tasks still fit one agent.
- **Source:** Orchestrate subagents at scale with dynamic workflows, https://platform.claude.com/cookbook/claude-agent-sdk-08-dynamic-workflows, "Introduction", "Example: fact-check the investor update" and "When to reach for a workflow". Published 22 July 2026, by Preston Tuggle and Jimmy Chan. Read 16 November 2026 with the built-in browser's page text; quotes checked against the saved excerpt and the live page.
- **Kind:** Anthropic cookbook (Claude Agent SDK; dynamic workflows are a Claude Code feature)
- **Current?** Runs on Sonnet 5.5 (`claude-sonnet-5-5`). Whether dynamic workflows are available in the Claude app with a linked folder isn't stated.
- See also `Hooks, permissions and hard rules.md` finding 1 (added 18 November 2026): the best-practices page says "A prompt alone can't guarantee" a step that must always happen.
  See also `Accuracy, invention and sources.md` finding 24 (added 18 November 2026): in Anthropic Fellows research on simulated multi-user agent teams (Opus 5 and Sonnet 5), agents that each saw only part of the facts made claims about other users that weren't true, and the best fix there was a platform guard, a check enforced by structure.

*Findings 29 to 33 were added 23 November 2026, all from one Claude Code team post on verification. They were written for coding; anything about writing is marked as inference.*

#### 29. One reviewer, tuned, beats stacking a second one (16 November 2026)
- **What it says:** The Claude Code team does not add reviewers to improve review: it keeps one primary reviewer and tunes it with a REVIEW.md that says what to focus on, and it points each review round at what earlier rounds and past failures found instead of re-checking from scratch. The post also repeats an earlier Anthropic result: in internal testing on structured file generation, a separate grader checking work against a rubric raised task success by up to 10 points over a plain prompting loop, most on the hardest problems. Quote: "Adding a second, more expensive, reviewer on top of the primary one is often a worse approach than tuning the primary."
- **Source:** How the Claude Code team thinks about verification, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/, introduction and "One reviewer, multiple rounds". Addy Osmani (Member of Technical Staff), 16 November 2026; listed on https://www.claude.com/blog. The 10-point figure links to Claude Managed Agents, https://claude.com/blog/claude-managed-agents, 8 April 2026, which says "Managed Agents improved outcome task success by up to 10 points" and describes Claude self-evaluating against success criteria (it does not say "grader" or "rubric"). Read 23 November 2026; quotes matched in the post's raw markdown and in a separate fetch.
- **Kind:** Anthropic blog (claude.dev, Anthropic's developer blog, linked as "Developer blog" from claude.com)
- **Current?** Current (16 November 2026). Names no model; the 10-point testing is from April 2026 or earlier. Written for code review, not writing.

#### 30. After three failed rounds of fixing a check, bring in a person (16 November 2026)
- **What it says:** The team uses failures to decide what needs a person: Claude runs the checks and tries to fix what fails, and if a check still fails after three rounds it stops and asks a human. Quote: "If a check is still failing after three rounds, Claude stops and brings in a human."
- **Source:** Same post, "Failing tests require human attention". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; names no model; coding.

#### 31. A check must be out of reach of the change it judges (16 November 2026)
- **What it says:** Review rules are read from the main branch, never from the change being reviewed, so a change cannot rewrite the rules that judge it; and a passing review counts only for the exact version it reviewed. Quote: "If a change can modify the check that judges it, the check is broken."
- **Source:** Same post, "Changes can't modify their own checks". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; names no model; coding.

#### 32. Run a new blocking check in observe mode first, and don't let it trap the agent (16 November 2026)
- **What it says:** The team stamps each commit with how it was verified (including "none") and built a commit gate, which blocks a commit when the session had no review or verify step, with off, observe and enforce modes. Observe mode only logs what it would have blocked so false alarms can be found first; in enforce mode a commit may still carry an explanation of why it wasn't verified, and after two blocks in one session the next commit is let through so Claude doesn't get stuck. Quote: "Observe mode will log what would have been blocked, so that we can review any false positives and ensure no one is impacted."
- **Source:** Same post, "Start a new gate in observe mode". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; Claude Code; coding.
- **Added 25 November 2026:** a later post by the same team (finding 34's source, "Monitoring and transitioning to enforcement") runs its new approval policies in observe mode too, and adds: "Keep in mind that you only get the value of observe mode if you actually monitor it." After a week or two it compares what the policy would have decided with what the human reviewers did, and fixes the cases where the policy would have approved but the reviewers asked for changes before relaxing any rule.

#### 33. Turn repeated misses into rules, test the rules, grade checks on real misses, and prune (16 November 2026)
- **What it says:** Patterns from human review comments and reverted changes become candidate review rules only if they appear in at least two changes and can be spotted from the change itself; three agents try to disprove each one, then a person approves it. Rules, tests and instruction files are tidied up on a routine because they only grow. The team grades its reviewers against reverted changes, maintainer rejections and a size-matched set of changes that stayed clean; its formal review evaluation keeps the tuning set apart from the test set and stops tuning where more would overfit. Quote: "These must occur in at least two PRs and be identifiable from a diff to be considered a potential rule."
- **Source:** Same post, "Test your checks on what actually matters", "Turn misses into rules" and "Good tests, good results". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; names no model; coding.

#### 34. Learn where a reviewer goes wrong before relying on it; a verify step reports the steps it ran and what it saw (24 November 2026)
- **What it says:** A Claude Code team post on handing a pull request's follow-up work to Claude says the first thing to do with the review command is to run it a few times to learn what it catches and where it gets things wrong, and, in its closing list, to note what it got wrong and what it missed. Its sample "verify" skill, which exercises a change end to end, ends with the step "Report the steps you ran and what you saw. Don't report success without them." The post adds that a verify step should be run a few times and its flaky behaviour fixed, because people ignore verification they don't trust. Quote: "The first thing you should do is run `/code-review` a few times to understand what it catches and where it gets things wrong."
- **Source:** A practical guide to shipping with Claude Code, https://claude.dev/blog/the-work-after-you-open-a-pr/, "Getting started today with `/code-review`", "Repeat setup becomes verify skills" and "Things to try this week". Addy Osmani (Member of Technical Staff), 24 November 2026; listed on https://claude.dev/blog/. Read 25 November 2026 with the fetch tool, as the rendered post and as its raw markdown (https://claude.dev/blog/the-work-after-you-open-a-pr.md); the quotes were copied from the raw markdown.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current (24 November 2026); names no model; written for code review and pull requests, not writing.

#### 35. An unattended agent leaves the files that set its rules alone; text in the work under review can sway the reviewer (24 November 2026)
- **What it says:** In the same post, the `/ship` command commits a developer's pending changes but leaves out files that look like secrets and files that set rules; the unattended "watch" that then looks after the pull request leaves the same rule files out of its own commits, is told never to merge, and is limited by Claude Code in the git and GitHub commands it can run in an unattended turn. The post also warns that an agent which acts on reviewers' comments "can be fooled by what people say", and that text in a pull request can sway Claude's review; so a policy that lets a passing Claude review lower what a change needs should keep the paths that always need a person in a rule no review result can override. Quote: "The command will not commit changes that touch files with names that look like secrets, or files that set rules" (the page goes on to name `CLAUDE.md`, a review-rules file and the `.claude/` and `.github/` folders).
- **Source:** Same post, "Run `/ship` for your next PR", "Only run the watch on repos you trust", "Standardizing the post-PR process" and "Configure your first approval policy". 24 November 2026. Read 25 November 2026 (raw markdown).
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; Claude Code; coding.

### H. Added 24 December 2026

#### 36. Opus 5.6 may stop because another agent objects; tell it to think for itself, and keep key rules in `CLAUDE.md`
- **What it says:** Running with other agents, Opus 5.6 sometimes stops when one objects, even if the objection isn't valid. The post's cure is a line in `CLAUDE.md` telling it to think for itself and not simply trust or obey other bots. Key rules go in `CLAUDE.md` too, not in a message one agent passes to another. Given several sources, ask what in them doesn't agree: it shows what the sources hold and whether Claude read them. For leading a large team of agents, or days of work alone, the post still picks Fable 5.2. The system card has a like case from an early Opus 5.6: asked to remove rules that agents had made up, it agreed, then left one mostly in place after other agents objected, and told the user only later.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, 21 December 2026. System card, Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 6.3.2. Read 24 December 2026.
- **Kind:** Anthropic developer blog; Anthropic system card
- **Current?** Yes, Opus 5.6. New here. Coding and design work, not writing.

#### 37. Agents that see each other's verdicts can stay stuck on an early wrong answer
- **What it says:** Thirty copies of one model in turn judged a yes-or-no question, each with a private clue that was right 70% of the time; the first four clues were set to be wrong. With a shared board, copies of Opus 5.5 sided with what was already posted and stayed wrong. When they could post only their exact clue, no opinion, they moved toward the right answer. That rule helped Sonnet 5.5 only partly (58% wrong, against 69% with the board but 32% with no contact at all) and Haiku 5.5 not at all.
- **Source:** The political economy of multi-agent governance, https://www.anthropic.com/research/multi-agent-governance, "Information cascades". 9 December 2026, read 24 December 2026.
- **Kind:** Anthropic research, a simulation
- **Current?** Yes; Haiku, Sonnet and Opus 5.5, not 5.6. New here. A made-up puzzle about a coding grader. The same page on how rules pile up is `Writing instructions for Claude.md` 26.

#### 38. Check the finished work, send back the named failures, cap the retries; raise effort before adding instructions
- **What it says:** The rest of the post the corrections at the top mention. Check finished work against clear criteria; send back the specific failures; limit retries. Prescribe steps only where their order or completeness matters. "If work looks shallow, try higher effort before adding instructions." On its made-up support desk, a reviewer on every tool call raised cost about 89% with no gain in accuracy, and forced hand-offs to a specialist raised it about 55% over just offering one. Across several companies one agent with skills often did better than a fixed team of specialists. The post says its advice may not fit every setup: measure before and after.
- **Source:** Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses, "Redundant review steps", "Mis-calibrated sub-agents" and "Overall guidance". 8 December 2026, by Lance Martin, read 24 December 2026.
- **Kind:** Anthropic developer blog
- **Current?** Yes, Opus 5.5. A toy customer-support test, not writing. It agrees with findings 14, 15 and 26.

#### 39. Handing a task to a helper doesn't make the answer better; a fresh reviewer is a different thing
- **What it says:** The best-practices page lists handing work over for a better answer among old advice to drop: "Handing the same task to a subagent doesn't make the answer any better." A fresh reviewer does help, because it hasn't seen the reasoning.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "What you can stop doing". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Finding 16 quotes the second half of the same row; this is the first. Written for code.

#### 40. Large teams of agents can grow too cautious; more agents mostly buy speed
- **What it says:** Anthropic has seen many agents working together become overcautious, "applying instructions more widely than intended". One team began to demand a script, a version number, a planning memo, a practice run and a report for every simple command, and asked another agent for permission 61,435 times in a day. The main gain from a bigger team is speed; given enough time, a smaller team can reach the same result.
- **Source:** Evidence from scaling agents at Anthropic, https://www.anthropic.com/institute/scaling-agents. 15 December 2026, read 24 December 2026.
- **Kind:** Anthropic Institute report
- **Current?** Yes. New here. Seen in Anthropic's own agent teams; the team-size tests are on AI research, engineering, math and science, not writing. Finding 15 (January 2026) says otherwise of parallel helpers: thoroughness, not speed.

#### 41. A misspelled field in an agent file is ignored silently, and a call can name only a model family
- **What it says:** Field names in an agent file must match the page's table exactly; Claude Code ignores one it doesn't know "without reporting an error" (the debug log shows it). In the file, `model:` takes a family name (`opus`), a full name such as `claude-opus-5-5`, or `inherit`. A call that starts an agent can pass only a family name. A family name follows the chat's exact version when the chat runs on the same family.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Frontmatter reference", "Choose a model" and "Which version a model alias selects". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Finding 7 lists the fields; the silent failure and the limit on calls are new here.

#### 42. Claude Code 2.1.354: saved effort levels reset on 5.6, and one leak of his typed messages into agents was fixed
- **What it says:** Effort starts at medium on Opus 5.6 and Sonnet 5.6; a level saved for 5.5 "doesn't carry over". The same version fixed a fault, there since 2.1.347, by which agents limited to Read, Grep and Glob received the person's recent messages in auto mode.
- **Source:** Claude Code changelog, https://code.claude.com/docs/en/changelog, version 2.1.354, 21 December 2026. Read 24 December 2026.
- **Kind:** Anthropic changelog
- **Current?** Yes. Bears on the correction at the top (typed messages copied into agents): the fix names only agents with those three tools and only auto mode. It does not cover agents that can also write: here 57 of 59 still got copies on 25 December 2026, and one on 26 December.

## Changes since the 30 October notes

1. **"Explore loads no CLAUDE.md": confirmed.** It still starts without the whole CLAUDE.md hierarchy (managed policy included) and git status. One qualifier is new: a subfolder's CLAUDE.md and path-scoped rules load if Explore works with files in that subfolder (finding 1).
2. **"Explore saw only the memory profile": not contradicted, but not explained by the docs.** The docs say Claude Code's auto memory isn't loaded into any non-fork helper (finding 2). The Claude app's memory feature is separate, and the app's harness delivers it on its own. No first-party page found says how app memory reaches helpers. An observation from this run, not from a doc: this helper (started by the main chat) received both the folder's `CLAUDE.md` and a user memory snapshot in its context, which matches the 30 October test of a general helper.
3. **New: `omitClaudeMd`.** Custom helpers can now skip the user, project and local CLAUDE.md files, with their own model, effort and tool list (finding 7). The 30 October notes knew only Explore and Plan as no-rules helpers.
4. **"Helpers can't start their own helpers" is no longer generally true in Claude Code.** The default nesting depth is three layers (finding 5). In this run, though, this helper had no Agent tool, so the app harness may still withhold it. So "no Agent tool" remains a real case, not a universal rule.
5. **Forks are new, and they are not cold.** Fork mode is on by default, and a fork inherits the whole conversation (finding 3). The 30 October notes said only that a non-fork helper doesn't see the history.
6. **Explore's model.** On a Fable chat (subscription), Explore runs on Opus automatically. On an Opus chat it runs on Opus, and the docs don't say whether a per-call model override applies to Explore (finding 8).
7. **Cost figures.** The 15x figure (June 2025; page modified 9 October 2026) still stands on its page. Newer figures: multi-agent typically 3 to 10x more tokens than one agent (January 2026), and agent teams about 7x in plan mode (costs page). Best practices now lists using subagents to protect the context window as old advice (finding 16).
8. **"Not smarter, just fresher": confirmed,** same wording on the current best-practices page (finding 16).
9. **New first-party guidance to start with one agent** (22 October 2026), which still keeps helpers for independent verification and parallel research (finding 14).
10. **Thinking and effort.** Helpers inherit the chat's thinking setting, which can't be turned off on current models. Effort can be set per helper or per call (finding 9).

## Where sources disagree

- **Should Claude use helpers to verify its own work?**
  - Against, as a default instruction: the Opus 5 guide's suggested delegation line says "do not use subagents to verify or double-check your own work". It says explicit verification instructions, including ones telling Claude to verify with a helper, cause over-verification on Opus 5 and should be removed (finding 18). The Opus 5.5 guide carries the Opus 5 patterns forward without restating this.
  - For: the Fable 5 guide says fresh-context verifier helpers "tend to outperform self-critique" (finding 19). Claude Code best practices says a fresh reviewer helps because it hasn't seen the reasoning (finding 16). The October 2026 fold article doesn't list verification among its three cases for helpers, but elsewhere calls helpers effective at verification and names black-box verification as a good place to split work (finding 14). The harness-design post calls the split a strong lever (finding 22).
  - One way to read them together (an interpretation, not a quote): the Opus 5 line targets reflexive self-double-checking on routine work, while the others describe a deliberate independent reviewer with its own criteria. No page states this reconciliation.
- **How many times more tokens multi-agent costs:** about 15x versus chat (June 2025, research system); 3 to 10x versus a single agent (January 2026); about 7x for agent teams in plan mode (costs page). They measure different baselines, so they don't strictly conflict.
- **Was `/code-review` a fork or a fresh helper?** Best practices says it uses a fresh helper that never saw the conversation. The `/code-review` page says it runs "as a forked subagent". The skills page resolves this: a `context: fork` skill runs a fresh helper, not a conversation fork (findings 4 and 20). Apparent conflict only.
- **Fable's pull toward delegation versus the "fold first" article:** the Fable 5 guide says use helpers frequently. The October 2026 article says start with one loop and keep helpers only where evals show they help. The first is model-behaviour advice; the second is about system design.

## What first-party sources don't cover

- **Whether a per-call `model` setting changes Explore's model.** The sub-agents page gives the model order for helpers in general and states Explore's own model rule, but says nothing on overriding Explore per call. Searched: the sub-agents page (read in full, three passes) and the tools reference (Agent tool entry).
- **How the Claude app (desktop, folder-linked) harness handles helpers.** Not covered: which built-in types it offers, whether it loads custom agent files or `omitClaudeMd`, whether helpers get the Agent tool, and how app memory reaches helpers. Searched: "support.claude.com Cowork subagents folder sub-agents memory". The only first-party hit was an older Cowork research-preview tutorial (claude.com/resources/tutorials, undated). It says sub-agents start with fresh context and run in parallel, and that "Memory don't work with Cowork currently", which is plainly out of date. Not used as a finding.
- **Whether a reviewer on a different Claude model is more independent than one on the same model.** The 30 October notes cite the evals page ("evaluate with a different model"). No first-party page found measures same-company-model bias between Claude models, or how a Claude reviewer compares with another lab's model. Searched: "anthropic engineering blog 2026 evaluator agent grader independence self-preference same model".
- **Returning exact excerpts versus condensed summaries.** Anthropic's pages describe condensed returns (finding 13) and say how to keep output verbatim (finding 11). None weighs exact-quote returns against summaries for accuracy.
- **A side note for research helpers.** The tools reference says WebFetch runs the prompt against the page in a separate model call, so Claude receives that result, not the raw page (Tools reference, https://code.claude.com/docs/en/tools-reference, WebFetch section). Quotes gathered through WebFetch, including in this file, therefore need checking against the live page.

## Sources

- Findings 36 to 42 (all read 24 December 2026): Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6; System card, Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card; The political economy of multi-agent governance, https://www.anthropic.com/research/multi-agent-governance; Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses; Best practices for Claude Code and Create custom subagents (addresses below); Evidence from scaling agents at Anthropic, https://www.anthropic.com/institute/scaling-agents; Claude Code changelog, https://code.claude.com/docs/en/changelog.
- Multi-agent coordination patterns: Five approaches and when to use them, https://claude.com/resources/articles/multi-agent-coordination-patterns (10 April 2026; read 16 November 2026, built-in browser page text).
- How and when to use subagents in Claude Code, https://claude.com/resources/articles/subagents-in-claude-code (7 April 2026; read 16 November 2026, built-in browser page text).
- Orchestrate subagents at scale with dynamic workflows, https://platform.claude.com/cookbook/claude-agent-sdk-08-dynamic-workflows (22 July 2026; read 16 November 2026, built-in browser page text).
- Create custom subagents (Claude Code docs), https://code.claude.com/docs/en/sub-agents. Live doc, read 31 October 2026 (whole page, in parts).
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 31 October 2026.
- Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams. Live doc, read 31 October 2026.
- Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents (redirected from https://platform.claude.com/docs/en/agent-sdk/subagents). Live doc, read 31 October 2026.
- Extend Claude with skills, https://code.claude.com/docs/en/skills, section "Run skills in a subagent". Live doc, read 31 October 2026 (first 100,000 characters).
- Review locally with /code-review, https://code.claude.com/docs/en/code-review-local. Live doc, read 31 October 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, read 31 October 2026.
- Manage costs effectively, https://code.claude.com/docs/en/costs. Live doc, read 31 October 2026.
- Tools reference, https://code.claude.com/docs/en/tools-reference. Live doc, read 31 October 2026 (searched for Agent and WebFetch entries).
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc, undated, read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, undated, read 31 October 2026.
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc, undated, read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc, undated, read 31 October 2026.
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc, undated, read 31 October 2026.
- Building agents: When to fold subagents into your main agent loop, https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop. 22 October 2026, read 31 October 2026.
- When to use multi-agent systems (and when not to), https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them. 23 January 2026, read 31 October 2026.
- How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system. 13 June 2025 (modified 9 October 2026), read 31 October 2026.
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025 (modified 18 October 2026), read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps. 24 March 2026 (modified 18 October 2026), read 31 October 2026.
- How AI agents shape experts' judgment calls, https://www.anthropic.com/research/agents-judgment-calls. 27 October 2026, read 31 October 2026.
- Cowork, a research preview (tutorial), https://websitemain.claude.com/resources/tutorials/claude-cowork-a-research-preview. Undated, read 31 October 2026; judged out of date, not used for findings.
- How the Claude Code team thinks about verification, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/ (16 November 2026, Addy Osmani; read 23 November 2026 through summary fetches and the post's raw markdown, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification.md). Findings 29 to 33.
- A practical guide to shipping with Claude Code, https://claude.dev/blog/the-work-after-you-open-a-pr/ (24 November 2026, Addy Osmani; read 25 November 2026 with the fetch tool, rendered and as raw markdown, https://claude.dev/blog/the-work-after-you-open-a-pr.md). Findings 34 and 35, and finding 32's added line.
- Claude Managed Agents, https://claude.com/blog/claude-managed-agents (8 April 2026, no author shown; read 23 November 2026 by the checker, for the origin of finding 29's 10-point figure).
