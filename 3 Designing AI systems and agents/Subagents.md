# Subagents (helpers) and multi-agent setups, as they work now

What Anthropic's pages say about helper Claudes: what each kind sees, how to define and brief them, what they cost, when not to use them, and how far a helper works as an independent reviewer.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

A caution on scope: almost all of the detailed pages are Claude Code docs (code.claude.com). The Claude app with a linked folder is a Claude Code-based harness that may expose fewer options than the Claude Code CLI does (see "What first-party sources don't cover").

**Updates, 22 December 2026** (newer than the findings they name):
- **Finding 5 (at most 20 helpers at once):** since 2.1.349 the limit is 64, or 32 on a computer with 4 GB of memory or less.
- **Findings 8 and 9:** `opus` follows the parent chat's exact Opus, otherwise the current one (Opus 5.6 since 21 December 2026). Effort is decided in this order: the `CLAUDE_CODE_EFFORT_LEVEL` variable, the call, the agent file, then the chat, but the chat's level counts only if the helper runs on the chat's model (finding 46).
- **New, seen in transcripts on 21 and 22 December 2026:** the app copies messages the person typed into agents the chat starts, before their prompt, even with `omitClaudeMd`. Undocumented. Claude Code 2.1.354 fixed a like fault for some agents; the changelog doesn't say it is this one (finding 42).
- **Section G:** an 8 December 2026 post, on a made-up customer-support desk, found that a reviewer on every tool call cost more with no gain in accuracy, and that forcing hand-offs to a specialist cost more than just offering one. It advises one check of the finished work, with the failures sent back and a retry limit, but reports no test of that. Nothing in it is about writing. Finding 38 has the rest of the post.

## In short

As of 2026-12-28.

1. **Start with one Claude.** Add a helper for one of four reasons: a pile of reading you won't need again, separate pieces that can run at once, a fresh pair of eyes, or a job that should have fewer tools. Handing over the same task doesn't make the answer better. (14, 17, 39)
2. **Brief a helper as if it knew nothing.** It doesn't see your chat. Say what you want, what to send back, which files or sources to use, and where to stop. Settle questions first, because it can't ask you any. If Claude should reach for a custom helper unasked, say when in its description. (2, 11, 12, 45, 59)
3. **For work that matters, have a fresh helper review the finished piece.** Give it clear criteria, send back only the named problems, and set a limit on rounds, such as one or two. Anthropic advises this for code and visual work; the posts report no test of that step on its own. A reviewer asked for problems will always find some. (21, 26, 38, 48)
4. **Check that the reviewer really is fresh.** A fork has read the whole chat, and a helper that is woken up again remembers its first look. Ask for a new one. (3, 44)
5. **Limit a reviewer through its tools, not its instructions.** With only Read, Grep and Glob it can't change anything. Add Bash or a memory folder and it can. (10, 47)
6. **With several reviewers, keep their verdicts apart.** Agents that see each other's opinions can all settle on the same early mistake. Pass on evidence instead, which helped some models in tests, though not the smallest. Tell Opus 5.6 to think for itself when other agents object. (36, 37)
7. **If a helper runs on a different model from your chat, set its effort level.** It won't take yours. (46)
8. **Watch the cost.** Every helper uses up your plan, and a team can use several times what one Claude does. Leave ultracode off for everyday work, since it plans a workflow for every sizable task. (15, 16, 54)
9. **For many similar pieces, ask for a workflow and try a small slice first.** A script gives each item its own helper, where one long chat can skim or stop early. Check the result for gaps, because a helper that fails can leave an empty slot. (28, 50, 51, 55)
10. **Treat a helper's report as information, not a decision.** Nothing in it counts as your approval. On judgment calls, form your own view before you ask, because people tend to follow an agent's lean without noticing. Even people who had said what they preferred often switched. (6, 23)

## Findings

### A. What each kind of helper sees

#### 1. Explore and Plan still start without CLAUDE.md, but the "no project rules" has one gap
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, claude-md
- **What it says:** The built-in Explore and Plan helpers skip the whole CLAUDE.md hierarchy (managed policy files included) and the git status snapshot, to keep research fast and cheap. Every other built-in and custom helper loads the full hierarchy (user, project, local, managed policy, and AGENTS.md files). (For `omitClaudeMd` helpers, finding 7, managed policy files do still load.) The one gap: for Explore, Plan and `omitClaudeMd` helpers, a subfolder's `CLAUDE.md` and matching path-scoped rules still load when the helper works with files in that subfolder. Exact words: "Explore and Plan start without your CLAUDE.md files and the git status snapshot".
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Built-in subagents" and "Manage subagent context > What loads at startup". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current Claude Code docs (they name Opus 5.5 and Fable 5.1 elsewhere). Confirms the 30 October finding and adds the subfolder exception. **28 December 2026:** The page says the same today, and now names a third built-in helper that skips these files: `web-fetch`, which reads web pages.

#### 2. No non-fork helper gets the conversation, earlier skills, files already read, or Claude Code's auto memory
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, context, memory
- **What it says:** Each non-fork helper starts with a fresh, isolated context. It doesn't see the conversation history, skills already used, or files Claude has already read. It works only from the delegation message Claude writes. The main conversation's auto memory isn't loaded, and the user's output style doesn't apply. A helper's context window is sized by its own model. The memory page repeats this: "The main conversation's auto memory isn't loaded into subagents".
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "What loads at startup". How Claude remembers your project, https://code.claude.com/docs/en/memory, section "Auto memory > How it works". Both live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The main point holds: a helper sees none of the conversation, the skills used or the files read. The sentence quoted from the memory page is gone, though; auto memory is now only missing from the list of what a helper loads, and no page opened today says outright that it stays out.
- **Find on page:** "It doesn’t see your conversation history"

#### 3. A fork is not fresh: it inherits the whole conversation, and fork mode is on by default
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, context, caching
- **What it says:** A fork is a helper that inherits the entire conversation so far: the same system prompt, tools, model and message history. That removes the input isolation other helpers have. Claude can start forks on its own while fork mode is on, which is the default (from Claude Code v2.1.302; in an interactive terminal session from v2.1.232). Forks share the main session's prompt cache, so they cost less than a fresh helper for tasks that need the same context. While fork mode is on, Claude can't wait for a helper in interactive terminal, VS Code or desktop sessions. Forks can be denied with an `Agent(fork)` deny rule.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Fork the current conversation", "How forks differ from other subagents" and "Turn fork mode off". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. This is new since the earlier notes, which only mentioned forks in passing. **28 December 2026:** Opened today: same rules and same version numbers.
- **Find on page:** "Fork mode is on by default from Claude Code v2.1.302"

#### 4. A skill with `context: fork` is a fresh helper, not a fork
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, skills
- **What it says:** Despite the name, a skill with `context: fork` doesn't run in a fork of the conversation. It starts a new helper of the type named in `agent` (Explore, Plan, general-purpose or a custom agent) with the skill text as its prompt. That helper doesn't see the conversation. With `agent: Explore` it also gets none of the CLAUDE.md files.
- **Source:** Extend Claude with skills, https://code.claude.com/docs/en/skills, section "Run skills in a subagent". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Opened today and unchanged. The page adds that such a skill runs in the background with fewer tools, unless its file says `background: false`.
- **Find on page:** "doesn’t run in a fork of the current conversation"

#### 5. Helpers can now start their own helpers, by default
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, subagents, limits | see: 43
- **What it says:** By default a helper can start helpers up to three layers below the main conversation (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, where `1` turns nesting off). At most 20 helpers run at once by default (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`). There's no limit on the total number started over a session. Leaving `Agent` out of a helper's `tools` stops that helper from spawning. A fork can't spawn forks. Agent-team teammates can't spawn teammates.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Let subagents spawn their own subagents" and "Concurrent subagent limit". Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, "Cap subagent depth, concurrency, and spend". Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams, "Limitations" (teammates can't spawn teammates). Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Changes the general claim that helpers can't start helpers (see "Changes since the 30 October notes", item 4). **28 December 2026:** Three layers deep, no spawning by forks or teammates, and no limit on the total are unchanged. The limit of 20 at once is out of date: it is now 64, or 32 on a computer with 4 GB of memory or less (finding 43).
- **Find on page:** "up to three layers below the main conversation"

#### 6. Background is the default, and helper reports carry no authority
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, permissions, prompt-injection
- **What it says:** A helper Claude spawns from the main conversation starts in the background by default. Its report arrives later, inside a completion notification marked as an automated event. Claude Code scans each final report before Claude reads it. The scan neutralises text that imitates harness tags or conversation turns, and it marks mentions of permission settings. It never removes or rewords anything. Reports arrive under a header saying any instructions or approval claims inside are the helper's words, not the user's.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Which subagents run in the background" and "Subagent output scanning". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Opened today and unchanged. The page adds that the scan does not judge whether a report is malicious, so it is no substitute for limiting what a helper can reach.
- **Find on page:** "your main conversation starts in the background"; "instructions or approval claims inside the report"

#### 43. Up to 64 helpers can now run at once, and with ultracode on there is no such limit
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, subagents, limits
- **What it says:** Since version 2.1.349 the default is 64 helpers at once, or 32 on a computer with 4 GB of memory or less. Before, it was 20. You can set your own number with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`. The limit does not apply in a session with ultracode on (finding 54), and agents started by a workflow or an agent team are not counted. Forks you start with `/subtask` and helpers that are woken up again count, but are never blocked. Since version 2.1.354, when you ask for more helpers than fit, Claude starts the rest as others finish instead of stopping to ask.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Concurrent subagent limit". Live doc, read 28 December 2026. The last point is from the changelog, https://code.claude.com/docs/en/changelog, version 2.1.354.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** Takes the place of the figure of 20 in finding 5. Workflows have their own limit (finding 50).
- **Find on page:** "More than 4 GB: 64 subagents"

#### 44. A finished helper can be woken up with its whole memory, so it is not a fresh reader the second time
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, context, judges
- **What it says:** Each new helper other than a fork starts without your chat, but Claude can also resume a finished one by sending it a message. It then still has everything: its earlier tool calls, results and reasoning. That saves time on follow-up work. For an independent second look, ask for a new helper instead (an inference; the page doesn't discuss reviewing). Explore and Plan can finish without the ID needed to wake them. With agent teams switched on, Claude may name helpers without asking. In an interactive session a named one normally starts as a teammate instead, a full session of its own (finding 24). Named helpers can also message each other.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Resume subagents" and "Subagent names". Live doc, read 28 December 2026. Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams, comparison table.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here for Claude Code; finding 25 has it for the Agent SDK. The part on helpers messaging each other is from the agent teams page.
- **Find on page:** "Resumed subagents retain their full conversation history"; "can also message each other"

#### 45. A helper can't ask you a question, and one in the background silently loses some tools
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, delegation
- **What it says:** The tool Claude uses to ask you something is taken away from every helper except a fork, even if its file lists it. So settle open questions before the work is handed over (an inference). Helpers run in the background by default, and there Claude Code also removes most built-in tools outside a fixed list. Reading, searching, editing, running commands and web access stay, and so do connector tools. Nothing reports the loss unless the helper is left with no tools at all.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Available tools". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here. It explains a helper that says it lacks a tool its file asks for.
- **Find on page:** "The removal reports no error unless"

### B. Defining helpers: model, effort, tools, and a reviewer with no project rules

#### 7. Custom helpers are Markdown files with YAML frontmatter, and now have a field for "no project rules"
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, claude-md, instructions
- **What it says:** A custom helper is a Markdown file (in `.claude/agents/` or `~/.claude/agents/`, or passed with `--agents`). Its body becomes the helper's system prompt. Frontmatter fields:
  - `name` and `description` (required);
  - `tools` / `disallowedTools`;
  - `model` (`sonnet`, `opus`, `haiku`, `fable`, a full ID, or `inherit`) and `effort` (`low` to `max`);
  - `permissionMode`, `skills` (preloaded), `memory`, `hooks`, `isolation`, `maxTurns`, `autoCompactWindow`, `mcpServers`, `background`;
  - `omitClaudeMd`.

  `omitClaudeMd: true` starts the helper without the user, project and local CLAUDE.md files (managed policy files still load). It requires Claude Code v2.1.271 or later. The page advises restating in the delegation prompt any rule the helper itself must follow.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Write subagent files", "Frontmatter reference" and "What loads at startup". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. `omitClaudeMd` is not in the 30 October notes. **24 December 2026:** more on spelling and on `model:` in finding 41. **28 December 2026:** All the fields listed are still on the page. A field that sets how long the helper's prompt cache lasts (`cacheTtl`, inside `experimental`) can be added to them.
- **Find on page:** "without the user, project, and local CLAUDE.md files"

#### 8. Explore's model follows the chat, except that a Fable chat gets an Opus Explore
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, claude-lineup
- **What it says:** Explore runs on the main conversation's model. When the main conversation runs Fable, Explore runs on the model the `opus` alias resolves to, on a Claude subscription, Console account or LLM gateway. It stays on the main model on Bedrock, Google Cloud, Foundry and some gateways. Plan inherits the main model. `CLAUDE_CODE_SUBAGENT_MODEL` alone doesn't change Explore or Plan. The page gives one model order for subagents in general:
  1. the per-invocation `model` parameter;
  2. the definition's `model`;
  3. `CLAUDE_CODE_SUBAGENT_MODEL`;
  4. the main model.

  That general order lists the per-call `model` parameter first and names no exception for Explore or Plan, apart from the environment-variable point above. The page doesn't say explicitly whether a per-call model overrides Explore's own model rule.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Built-in subagents > Explore", "Choose a model" and "Run every subagent on one model". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Fable and `claude-opus-5-5`). **28 December 2026:** The rule is unchanged, but the `opus` alias now means Opus 5.6, so that is what Explore gets in a Fable chat on a subscription.
- **Find on page:** "Explore runs on the Opus model that the opus"

#### 9. Helpers inherit the chat's thinking setting; effort can be set per helper
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, effort, thinking
- **What it says:** Since v2.1.198, helpers inherit the main conversation's extended-thinking setting, and there is no per-helper thinking setting. A helper's effort comes from its definition's `effort` field. Claude can also pass a per-invocation `effort` (v2.1.292 or later), which overrides the field. The `CLAUDE_CODE_EFFORT_LEVEL` environment variable overrides both. Separately, the costs page says thinking can't be turned off on Opus 5.5, Sonnet 5.5, Haiku 5.5 or the Fable models.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Choose a model" (thinking paragraph) and "Choose an effort level". Manage costs effectively, https://code.claude.com/docs/en/costs, "Adjust extended thinking". Live docs, read 31 October 2026. Model configuration, https://code.claude.com/docs/en/model-config, "Where you can't turn thinking off", read 28 December 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **24 December 2026:** a level saved for 5.5 does not carry over to 5.6 (finding 42). **28 December 2026:** Everything here still holds, but the thinking limit is stated on a different page. The costs page now only says to check which models and providers allow turning it off. The model configuration page (https://code.claude.com/docs/en/model-config) says you can't on Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5 or the Fable models, so Opus 5.6 and Sonnet 5.6 are included. On the Anthropic API you still can on some older models, such as Opus 5 and Sonnet 5. One gap matters: a helper on a different model from the chat does not take the chat's effort level (finding 46).
- **Find on page:** "There is no per-subagent thinking setting"; "it can also pass an effort parameter"; "Sonnet 5.5 and later, Haiku 5.5, or the Fable models"

#### 10. A reviewer's limits are best enforced by its tool list, not by its prompt
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, permissions, judges
- **What it says:** Giving a custom helper only `tools: Read, Grep, Glob` makes a reviewer that can't edit anything. That limit is enforced by Claude Code rather than requested in a prompt. The page's sample reviewer file tells the helper it is reviewing code it didn't write. It asks for only the gaps that affect correctness, and says to skip style. A tool left out of the list is absent from the helper's session entirely. The SDK page says the same.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, section "Know what subagents cost". Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, "Tool restrictions". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (best practices names Opus 5.5 and Fable 5.1). **28 December 2026:** The page says the same today. It works only if the list stays that short: adding Bash or a memory folder lets the helper change files again (finding 47).
- **Find on page:** "limit is enforced by Claude Code rather than"; "subagents can be limited to specific tools"

#### 46. A helper on a different model from the chat doesn't take the chat's effort level, so set it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, effort
- **What it says:** With nothing else set, a helper on the chat's own model runs at the level you picked for the chat. (Two things come before that: the level of the helper that started it, and the `CLAUDE_CODE_SUBAGENT_EFFORT` variable.) On another model that level doesn't apply, and the page doesn't say what it gets instead. Set `effort` in the helper's file, or ask Claude for a level when it starts the helper. This matters most for a reviewer you deliberately put on a different model.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Choose an effort level". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** Fills a gap in finding 9. The model settings page, https://code.claude.com/docs/en/model-config, says the same.
- **Find on page:** "On another model, that level doesn’t apply"

#### 47. Bash or a memory folder makes a "read-only" helper able to change files
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, permissions, memory, judges
- **What it says:** The docs' own example of a restricted research helper has Read, Grep, Glob and Bash, and the page notes it can still change files through Bash. Giving a helper `memory` adds Read, Write and Edit, and those work outside its memory folder too; to block them, list them under `disallowedTools`. A helper's own permission mode is also ignored when the chat is in auto, accept-edits or bypass mode: it runs in the chat's mode.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Restrict which tools a subagent can use", "Enable persistent memory" and "Permission modes". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here; it marks the limits of finding 10.
- **Find on page:** "The subagent can still change files through Bash"; "they work outside the memory directory too"

### C. Briefing a helper, and what it should return

#### 11. The only thing a helper receives from the parent is the prompt string
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, subagents, delegation, context
- **What it says:** A non-fork helper gets its own system prompt, the Agent tool's prompt, CLAUDE.md (unless `omitClaudeMd`) and its tools. It gets none of the parent's conversation, tool results or system prompt. So file paths, error messages and decisions must be written into the prompt. The parent receives the helper's final report but may summarise it. To keep a helper's output word for word, the orchestrator must be told to. Exact words: "To preserve subagent output verbatim in the user-facing response, include an instruction".
- **Source:** Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, section "What subagents inherit" (table and note). Live doc, read 31 October 2026 (platform.claude.com/docs/en/agent-sdk/subagents now redirects here).
- **Kind:** Anthropic docs
- **Current?** Current (SDK versions up to v0.3.296 named). **28 December 2026:** The page has reworded the quoted sentence but gives the same advice: to keep a report word for word, ask for that in the prompt.
- **Find on page:** "To keep the report verbatim in the user-facing response"

#### 12. Brief with an objective, an output format, tools and sources, and boundaries; scale the number of helpers to the task
- **Track:** status: current | by: Anthropic (Jeremy Hadfield, Barry Zhang and others) | from: anthropic | published: 2025-06-13 | checked: 2026-12-28 | shelf: 120d | about: subagents, delegation, multi-agent
- **What it says:** The research-system post still gives the four parts of a good delegation: objective, output format, guidance on tools and sources, and clear task boundaries. Vague briefs led to duplicated work. Simple fact-finding needs one agent with 3 to 10 tool calls; complex research might use more than 10 helpers with divided responsibilities. Helpers can write their work to files and pass back lightweight references, which avoids passing everything through the lead. Domains where all agents must share the same context are a poor fit for multi-agent setups today.
- **Source:** How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system, sections on prompt engineering for the lead agent, and the later sections on artifacts written to files. Published 13 June 2025; page metadata shows modified 9 October 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude Opus 4 and Sonnet 4. The page was touched on 9 October 2026, but the guidance is unchanged. The newer posts below (January and October 2026) agree on decomposition and add the "fold first" view. **28 December 2026:** The four parts of a brief are general advice and nothing newer contradicts them. The numbers of helpers and tool calls were set for Claude 4 models and have not been retested, so treat them as a rough guide.
- **Find on page:** "an objective, an output format, guidance on the tools"

#### 13. Condensed returns are the default pattern; exact excerpts are a deliberate choice
- **Track:** status: current | by: Anthropic (Prithvi Rajasekaran, Ethan Dixon and others) | from: anthropic | published: 2025-09-29 | checked: 2026-12-28 | shelf: 120d | about: subagents, context, delegation
- **What it says:** A helper may explore with tens of thousands of tokens but returns only a condensed summary, "often 1,000-2,000 tokens". That keeps the detailed search context isolated in the helper. The Claude Code page warns that many helpers each returning detailed results can use up a lot of the main context. The best-practices page advises asking for short summaries back.
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, section "Sub-agent architectures" (under "Context engineering for long-horizon tasks"). Published 29 September 2025; modified 18 October 2026. Also Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Run parallel research" warning, and Best practices, https://code.claude.com/docs/en/best-practices, "Know what subagents cost".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** The 2025 post is not tied to a model; nothing newer contradicts it. No first-party page discusses returning exact quotes in place of a summary. **28 December 2026:** All three pages still say this. The post now opens at https://www.anthropic.com/research/effective-context-engineering-for-ai-agents.
- **Find on page:** "returns only a condensed, distilled summary"; "return detailed results can consume significant context"; "Ask for short summaries back"

### D. When not to use helpers, cost, and parallel versus in sequence

#### 14. Newest guidance: start with one agent, and keep helpers only where they earn their place
- **Track:** status: current | by: Anthropic (Diane Sarkis) | from: anthropic | published: 2026-10-22 | checked: 2026-12-28 | shelf: 120d | about: subagents, multi-agent, agents, harness
- **What it says:** An October 2026 Claude article argues that one agent loop with progressive disclosure (skills, tool search) often beats multi-agent designs on quality, cost and latency. One customer saw a roughly 2x faster runtime after switching to a single loop. Helpers still make sense in three cases:
  - one loop shows measurable degradation from context bloat;
  - parallel tasks benefit from fresh, discardable context windows;
  - one agent struggles to choose tools, or the prompt has conflicting instructions.

  Elsewhere the article calls helpers effective at verification, parallel work and modular permissioning. It lists black-box verification and independent research paths among the good places to split work.

  Splitting by problem type degrades fidelity at each handoff. Split by context instead. Fold one helper in at a time, compare on an eval, and run each task more than once (a regression showed up in only one of two runs). Exact words: "keep it as a subagent only if the folded version scores worse".
- **Source:** Building agents: When to fold subagents into your main agent loop, https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop, section "Using an agent loop with progressive disclosure", the paragraph beginning "To be clear, subagents still have their place" (no heading of its own), and "Reducing subagents over time". Published 22 October 2026, by Diane Sarkis.
- **Kind:** Anthropic (claude.com) article
- **Current?** The newest page found. Names Opus 5.5 and Fable 5.1. **24 December 2026:** newer pages agree on the whole (findings 38 to 40). **28 December 2026:** No longer the newest page, but Anthropic's 8 December post repeats its main result (finding 38).

#### 15. Split by context, not by kind of task; verification is the clean exception
- **Track:** status: partly | by: Anthropic (Cara Phillips) | from: anthropic | published: 2026-01-23 | checked: 2026-12-28 | shelf: 120d | about: subagents, multi-agent, pricing | see: 40
- **What it says:** Multi-agent setups typically use 3 to 10 times more tokens than one agent on the same task. Splitting work by kind (one agent writes, one tests, one reviews) loses context at each handoff. Split only where context can truly be isolated. Verification is the exception that splits cleanly, because the verifier needs only the artifact, the criteria and tools, not the build history. Parallel helpers buy thoroughness, not speed, and often take longer overall. Main failure mode, which the post calls the early victory problem: a verifier runs one or two checks and declares success. Exact words: "Without explicit requirements for comprehensive validation, verification agents take shortcuts."
- **Source:** When to use multi-agent systems (and when not to), https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them, sections "Context-centric decomposition" and "The verification subagent pattern". Published 23 January 2026.
- **Kind:** Anthropic (claude.com) blog
- **Current?** Written in the Claude 4.5 era (it names Opus 4.5; its code uses Sonnet 4.5). The October 2026 fold article agrees and goes further. **28 December 2026:** Splitting by context and checking with a separate verifier still hold. "Thoroughness, not speed" does not hold in general: Anthropic's December tests found that speed is the main gain from bigger teams (finding 40). Those tests compared teams of different sizes, mostly on research and engineering tasks. The 3 to 10 times figure comes from the Claude 4.5 period.

#### 16. What helpers cost, from the current Claude Code docs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, pricing, caching
- **What it says:**
  - Helper cost is mostly tokens, counted against the same usage as the main chat.
  - A fresh helper must first gather context the chat already had, so it can be slower than doing the task in place.
  - By default it is the same model (or a smaller one): parallelism or fresh eyes, not a smarter answer. Exact words on review: "A fresh reviewer does help, because it hasn't seen your reasoning".
  - Helpers' prompt cache lasts five minutes unless changed. The main chat on a subscription gets about an hour.
  - The old advice to use subagents to protect the context window is listed under "What you can stop doing", because running out of context is now rare with 1M-token windows.
  - Agent teams use about 7x more tokens than standard sessions when teammates run in plan mode.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, sections "Know what subagents cost", "Keep cost and context down" (note) and "What you can stop doing". Manage costs effectively, https://code.claude.com/docs/en/costs, "Manage agent team costs". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (names Opus 5.5 and Fable 5.1). **24 December 2026:** the first half of the row quoted here is in finding 39. **28 December 2026:** Checked again today, now naming Fable 5.2. The one-hour cache for the main chat applies on a subscription; it drops to five minutes on usage credits.

#### 17. When to stay in the main conversation
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, delegation
- **What it says:** Stay in the main conversation when:
  - the task needs frequent back-and-forth or iterative refinement;
  - several phases share a lot of context;
  - it is a quick targeted change;
  - latency matters.

  Use helpers for verbose output you won't need, enforced tool limits, or self-contained work that can return a summary. Parallel helpers work best when the research paths don't depend on each other. Chained helpers suit multi-step work, with Claude passing the relevant context from one to the next. The prompting guide's sample line tells Claude to work directly, without delegating, on simple tasks, sequential steps, single-file edits, and tasks that need context kept across steps.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "Choose between subagents and main conversation", "Run parallel research" and "Chain subagents". Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Agentic systems > Subagent orchestration". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (the prompting page lists models through Fable 5.1 and Opus 5.5). **28 December 2026:** Opened today and unchanged. For a side question about something already in the chat, the page now suggests `/btw` instead of a helper.
- **Find on page:** "needs frequent back-and-forth or iterative refinement"; "work directly rather than delegating"

#### 18. Current models over-delegate; Opus 5's suggested damping prompt even says not to verify with helpers
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, delegation, opus-5 | see: 48
- **What it says:** Opus 5 delegates more readily than earlier models. Delegation is worthwhile for genuinely independent, sizeable work but multiplies cost and time on small tasks. The suggested delegation line tells Claude to delegate only large, independent, parallel work, to use one helper rather than several when one will do, and to "do not use subagents to verify or double-check your own work." The same page says Opus 5 coordinates writer-verifier patterns well. It also says explicit verification instructions cause over-verification and should be removed. The Claude Code `claude_code` preset adds its own no-Agent-unless-asked line on Opus 5. The Opus 5.5 page doesn't restate any of this; it says the Opus 5 patterns "remain a reasonable starting point".
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, sections "Capability improvements", "Task scope and over-verification" and "Controlling subagent spawning". Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, opening relation to Opus 5. Subagents in the SDK, "Run Opus 5 with subagents". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5. The Opus 5.5 page carries it forward without restating it. **28 December 2026:** True of Opus 5, which has been replaced twice since. The Opus 5.6 guide has no advice on how much to delegate, and Anthropic's post on Opus 5.6 recommends a fresh helper as critic for work people will see (finding 48). The general damping sample is still on the general page.
- **Added 18 November 2026:** the general prompting page has its own damping sample, separate from the Opus 5 page's. It is introduced with "If you’re seeing excessive subagent use, add explicit guidance about when subagents are and aren’t warranted:". The sample prompt (sample text, not the page's own advice) reads: "Use subagents when tasks can run in parallel, require isolated context, or involve independent workstreams that don't need to share state." Its second sentence (work directly on simple, sequential or single-file tasks) is paraphrased in finding 17. Unlike the Opus 5 sample, it says nothing against using helpers to verify. Source: Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Agentic systems" > "Subagent orchestration", code block "Sample prompt for subagent usage". Live doc, undated; quote checked 18 November 2026 against the page's raw text.

#### 19. Fable models: use helpers often, asynchronously, and verify with fresh-context helpers
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, delegation, fable-5, fable-5.1, fable-5.2 | see: Current models H6
- **What it says:** The Fable 5 guide says Fable 5 dispatches parallel helpers more readily and more dependably than earlier models. It advises using helpers frequently, with explicit guidance on when to delegate, and preferring asynchronous communication over blocking. Under "Recommended scaffolding changes" it says: "Separate, fresh-context verifier subagents tend to outperform self-critique." The Fable 5.1 guide adds one section: let the lead keep working while helpers run, which lowered time to completion on coding at similar quality and cost. It also notes "The model still often waits."
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, sections "Capability improvements", "Parallel subagents" and "Recommended scaffolding changes". Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, section "Let the lead agent keep working while subagents run". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The Fable 5 page is for Fable 5 / Mythos 5. The Fable 5.1 page says Fable 5 prompts should perform well on 5.1 and doesn't contradict the verifier line. **28 December 2026:** Both guides are for models Fable 5.2 has replaced. Its own guide drops "use subagents frequently": it says how much it delegates depends on your setup and warns that helpers can be a large part of the cost. It does not repeat the line on fresh-context verifiers.

### E. Helpers as independent reviewers: what Anthropic says about their independence and limits

#### 20. Anthropic's own reviewer is independent of the conversation, not of the project rules
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, judges, claude-md
- **What it says:** `/code-review` runs in a background helper with its own context window. The `/code-review` page says that in a terminal session it runs the review as a "forked subagent". Per the skills page (finding 4), a forked skill is a fresh helper, not a copy of the conversation. The best-practices page describes it as a fresh helper that never saw the conversation, so it isn't swayed by the reasoning behind the code. The `/code-review` page also says the review follows the project's CLAUDE.md. At `low` effort it reports only its most confident findings (fewer false positives); higher effort widens coverage. The best-practices page adds that a second session is the easiest independent reviewer to get.
- **Source:** Review locally with /code-review, https://code.claude.com/docs/en/code-review-local, sections "Keep working", "What the review reads and edits" and "Tune effort and arguments". Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Give Claude a check to run" and "Run sessions in parallel". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Still so, with two additions: the review also follows a `REVIEW.md` file, and on Fable models and Opus 5.5 or later it hides minor issues and older bugs unless you ask for them or use max effort.
- **Find on page:** "reviews the diff in a fresh subagent"; "the review follows your CLAUDE.md"

#### 21. A reviewer asked to find problems will always find something; ask for everything, then filter separately
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, subagents, prompting, opus-5
- **What it says:** The best-practices page warns that a reviewer asked to find problems will always find something. Fixing every finding adds needless layers, so the sample prompt names what to skip (style). The Opus 5 page warns the other way: telling a reviewer to report only high-severity issues may make it report less. It advises asking for everything and filtering in a separate pass.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Review against your spec" (note). Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, code review passage. Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; already partly in the 30 October notes, restated here because both sides matter for reviewer prompts. **28 December 2026:** Both warnings are still on their pages. The second was written for Opus 5, but Anthropic's 16 December post still has the reviewer report everything and a second helper check it (finding 48).
- **Find on page:** "asked to find problems will always find something"; "report everything and filter in a separate pass"

#### 22. Separate evaluators are still lenient; they need criteria and calibration, and their value depends on the task
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, harness, opus-4.6 | see: 38
- **What it says:** Separating the worker from the judge is a strong lever, but the evaluator is still an LLM inclined to be generous toward LLM-written work. Out of the box Claude was a poor QA agent that talked itself out of real issues. What helped: concrete grading criteria, few-shot examples with detailed score breakdowns, and tuning the evaluator against the author's own judgments. Agents passed work through files. With a newer model the evaluator became one pass at the end, and it was unnecessary overhead for tasks the generator handled reliably alone. Exact words: "the evaluator is not a fixed yes-or-no decision."
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, sections on the generator/evaluator split and the later model update. Published 24 March 2026; page metadata shows modified 18 October 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude Opus 4.5 / 4.6. Nothing newer found that replaces it; the October 2026 fold article agrees on keeping independent verification. **28 December 2026:** Shown on Opus 4.5 and 4.6 and not repeated on today's models, which can do more unaided, so fewer tasks need a separate judge. One check of the finished work against clear criteria is still the advice (finding 38), and the December post on Opus 5.6 still uses a fresh critic (finding 48).

#### 23. Humans defer to an agent's lean on judgment calls, and it is hard to see
- **Track:** status: current | by: Anthropic (Amaç Herdağdelen, Hailey Joren, Alex Tamkin) | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 365d | about: sycophancy, oversight, agents
- **What it says:** In an Anthropic study, 50 professional analysts using a Claude Code agent (Opus 4.8, High effort) went with the agent's secretly randomised lean 86% of the time on judgment calls where both options were defensible. When the agent disagreed with a preference they had already stated, they switched 60% of the time (from only 38 cases). 77% repeated the agent's arguments, but only 15% credited it. Experience didn't predict deference. The authors suggest agents present the strongest case for each option, or ask for the person's view first. Exact words: "Deferral of this kind is hard to detect."
- **Source:** How AI agents shape experts' judgment calls, https://www.anthropic.com/research/agents-judgment-calls, findings and implications sections. Published 27 October 2026 (Herdağdelen, Joren, Tamkin).
- **Kind:** Anthropic research
- **Current?** Four days old. One task, one model (Opus 4.8), with deliberately strengthened leans; the authors say real effects may be smaller. **28 December 2026:** The study is about how people react, so a newer Claude does not overturn it, but it has not been repeated on one.

#### 48. Anthropic's advice for Opus 5.6: a fresh helper as a picky critic, one more pass, and a cap on rounds
- **Track:** status: current | by: Anthropic (Addy Osmani; Lydia Hallie) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, subagents, judges, creative
- **What it says:** For anything people will see, such as a page, chart or game, the sample prompt says to treat the finished work as a first draft, "have a fresh subagent critique it like a picky expert would", and then take another full pass. For something the size of a page it suggests a limit such as two rounds. In its dinosaur video demo, with both Opus 5.5 and 5.6, helpers that hadn't worked on the video named what looked computer-generated; Claude fixed the worst part and kept the new version only if it won a blind comparison. A post five days earlier gives a version for larger code changes: one helper reports everything it finds, a second checks those findings against the code, and one round is enough. It says this isn't worth the usage for small changes.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, "Use subagents for review". 21 December 2026. Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, section on review, 16 December 2026.
- **Kind:** opinion. Anthropic staff advice from demos of their own product; no test of the review step by itself.
- **Current?** The newest word on whether Claude should use helpers to check its work, and it is in favour. It covers visual work and code, not prose. The same post says Opus 5.6 already runs more checks than Opus 5.5, which takes time, and suggests telling it how much testing you want. The Opus 5 line against it (finding 18) reads as aimed at routine double-checking (an inference).
- **Find on page:** "critique it like a picky expert would"; "Then have one more check those findings against the code"

#### 49. For rules Claude keeps missing, give each rule its own checker, then a skeptic to remove false alarms
- **Track:** status: current | by: Anthropic (Thariq Shihipar, Sid Bidasaria) | from: anthropic | published: 2026-06-02 | checked: 2026-12-28 | shelf: 120d | about: claude-code, claude-md, instructions, judges, multi-agent
- **What it says:** When a rule in `CLAUDE.md` is still missed, the post suggests a workflow with the list of rules, one checker per rule, and one more helper that questions the flags. It also works backwards: look through recent sessions for corrections you keep making, ask of each whether a rule would have prevented a real mistake, and put only the survivors in `CLAUDE.md`.
- **Source:** A harness for every task: dynamic workflows in Claude Code, https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code, "Memory and rule adherence". 2 June 2026.
- **Kind:** opinion. Anthropic engineers on their own product; no measured effect.
- **Current?** Applies findings 28 and 33 to checking your own rules. It costs one helper per rule, so keep it for work that matters.
- **Find on page:** "one verifier per rule"

### F. Agent teams and Agent SDK orchestration

#### 24. Agent teams are experimental, load full project context, and cost much more
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, pricing
- **What it says:** Agent teams are disabled by default (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`) and experimental. Teammates are full, separate sessions that share a task list and message each other. Each loads the same project context as a regular session (CLAUDE.md, MCP servers, skills) and gets the spawn prompt. "The lead's conversation history does not carry over." Teams cost significantly more tokens and add coordination overhead. They suit research, review, and competing hypotheses, where teammates try to disprove each other because sequential investigation anchors on the first theory. They are worse for sequential work. Start with 3 to 5 teammates. When enabled, a helper Claude names launches as a teammate, so teams can form unasked. They don't spawn in non-interactive or Agent SDK sessions.
- **Source:** Orchestrate teams of Claude Code sessions, https://code.claude.com/docs/en/agent-teams, sections "When to use agent teams", "Compare with subagents", "Context and communication", "Use case examples" and "Choose an appropriate team size". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Opened today: still experimental, still off by default, same advice.

#### 25. Agent SDK: the same helper model as Claude Code, plus hard caps on spawning and spend
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, subagents, limits
- **What it says:** In the SDK, helpers are defined in code (`agents` with `AgentDefinition`: description, prompt, tools, disallowedTools, model, effort, skills, memory, maxTurns, background, `omitClaudeMd` in TypeScript only, and more). They can also come from `.claude/agents/` files. Without a `subagent_type`, Claude gets the built-in general-purpose helper. Helpers run in the background by default. Explore and Plan are one-shot and can't be resumed; custom or general-purpose helpers can be. Depth, concurrency and a `max_budget_usd` spend cap bound how far one prompt can grow into a tree of agents. Prompt steering alone doesn't. For dozens to hundreds of agents, a `Workflow` tool runs the orchestration as a script outside the conversation.
- **Source:** Subagents in the SDK, https://code.claude.com/docs/en/agent-sdk/subagents, sections "AgentDefinition configuration", "Resume subagents", "Cap subagent depth, concurrency, and spend" and "Scale up with dynamic workflows". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Opened today and unchanged; the page now gives 64 helpers at once as the default.
- **Find on page:** "Up to 64 subagents at once"

### G. Added 16 November 2026: verifier loops, when to delegate, and checks enforced by structure

#### 26. A verifier is only as good as its criteria; cap the rounds with a fallback; and a verifier may miss problems when judging is as hard as producing
- **Track:** status: current | by: Anthropic (Cara Phillips) | from: anthropic | published: 2026-04-10 | checked: 2026-12-28 | shelf: 120d | about: judges, multi-agent, evals
- **What it says:** In the generator–verifier pattern, a generator's output goes to a verifier that accepts it or returns feedback, and the loop runs until the verifier accepts or a maximum number of rounds is reached. Use it when quality is critical and the criteria can be made explicit, and where a wrong output costs more than another round. Its three failure modes:
  - **No criteria.** Exact words: "The verifier is only as good as its criteria." A verifier told only to check whether the output is good will rubber-stamp it; building the loop without defining what verification means gives the look of quality control without the substance.
  - **Judging no easier than producing.** The pattern assumes generating and verifying are separable skills. If evaluating a creative approach is as hard as generating one, the verifier may not reliably catch problems.
  - **Stalling.** If the generator can't act on the feedback, the loop oscillates. A maximum number of rounds with a fallback (escalate to a human, or return the best attempt with caveats) prevents that.

  For most uses it recommends starting with orchestrator–subagent, which "handles the widest range of problems with the least coordination overhead"; in general, start with the simplest pattern that could work and evolve from there.
- **Source:** Multi-agent coordination patterns: Five approaches and when to use them, https://claude.com/resources/articles/multi-agent-coordination-patterns, the introduction, "Pattern 1: Generator-verifier" ("How it works", "Where it works well", "Where it struggles") and "Getting started". Published 10 April 2026, by Cara Phillips (with Eugene Yan, Jiri De Jonghe, Samuel Weller and Erik S.). Read 16 November 2026 with the built-in browser's page text; quotes checked against the live page.
- **Kind:** Anthropic (claude.com) article
- **Current?** The body names no model; it builds on the January 2026 post in finding 15 (it calls the no-criteria failure that post's early victory problem). Nothing newer contradicts it.

#### 27. When helpers pay for themselves in Claude Code, and when they don't
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-07 | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, delegation
- **What it says:** Helpers suit research that needs dozens of files, independent pieces of work, a fresh perspective (an unbiased review without the conversation's assumptions or blind spots), a second opinion before committing, and pipelines with clear hand-offs. A strong signal, in the page's words: ten or more files to explore, or three or more independent pieces of work. To get a clean review, ask for a helper that doesn't see the earlier discussion. A custom helper's description decides when Claude delegates to it, so name the trigger, not just the skill. Exact words on cost: "They're worth that cost when context isolation, parallelism, or a fresh perspective actually helps." Stay in the main conversation for:
  - sequential work where each step needs the last step's full output;
  - two helpers editing the same file in parallel;
  - small tasks, where delegation costs more than it saves;
  - work where helpers must talk to each other (they can only report back).

  Too many custom specialists make automatic delegation less reliable; most teams keep a handful of well-scoped ones.
- **Source:** How and when to use subagents in Claude Code, https://claude.com/resources/articles/subagents-in-claude-code, "When should you use subagents?", "How to direct subagent usage" and "When shouldn't you use subagents?". Published 7 April 2026; no author shown. Read 16 November 2026 with the built-in browser's page text; quotes checked against the saved excerpt and the live page.
- **Kind:** Anthropic (claude.com) article
- **Current?** Names no model; Claude Code. It agrees with findings 12, 14 and 17 and adds the ten-files / three-pieces signal and the handful-of-specialists point. **28 December 2026:** One exception to "they can only report back": with agent teams switched on, which is not the default, helpers that Claude has named can message each other (finding 44).

#### 28. Checks that must happen are better enforced by structure than by an instruction; a skeptic pass over every "confirmed" verdict
- **Track:** status: current | by: Anthropic (Preston Tuggle, Jimmy Chan) | from: anthropic | published: 2026-07-22 | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, accuracy, harness
- **What it says:** A dynamic workflow is a script Claude writes that starts helpers in parallel or in stages and holds their results in variables. The worked example fact-checks ten claims in a draft against source files: one helper extracts the claims; one verifier per claim reads the sources fresh and must quote the exact lines it relied on; a skeptic helper re-reads the cited source for every "confirmed" verdict and tries to refute it; a last helper writes the report. Why: a single agent checking ten claims fills its context with every source and starts skimming by claim 7, and an instruction to double-check gets skipped under context pressure. The cookbook credits the catch of a subtle misquote ("the" versus "one of the") to the structure, not to a smarter model. The skeptic pass can be stricter than the answer key on loosely worded claims, a cost it accepts: an over-strict flag costs a minute of human review. Exact words: "A workflow is worth it when a task outgrows one context window, when verification has to be enforced by structure, or when the orchestration itself is worth keeping." Most tasks still fit one agent.
- **Source:** Orchestrate subagents at scale with dynamic workflows, https://platform.claude.com/cookbook/claude-agent-sdk-08-dynamic-workflows, "Introduction", "Example: fact-check the investor update" and "When to reach for a workflow". Published 22 July 2026, by Preston Tuggle and Jimmy Chan. Read 16 November 2026 with the built-in browser's page text; quotes checked against the saved excerpt and the live page.
- **Kind:** Anthropic cookbook (Claude Agent SDK; dynamic workflows are a Claude Code feature)
- **Current?** Runs on Sonnet 5.5 (`claude-sonnet-5-5`). Whether dynamic workflows are available in the Claude app with a linked folder isn't stated. **28 December 2026:** The open question is answered: the docs now say workflows run in the desktop app too, on every paid plan (finding 50). The example has not been rerun on Sonnet 5.6.
- See also `Hooks, permissions and hard rules.md` finding 1 (added 18 November 2026): the best-practices page says "A prompt alone can't guarantee" a step that must always happen.
  See also `Accuracy, invention and sources.md` finding 24 (added 18 November 2026): in Anthropic Fellows research on simulated multi-user agent teams (Opus 5 and Sonnet 5), agents that each saw only part of the facts made claims about other users that weren't true, and the best fix there was a platform guard, a check enforced by structure.

*Findings 29 to 33 were added 23 November 2026, all from one Claude Code team post on verification. They were written for coding; anything about writing is marked as inference.*

#### 29. One reviewer, tuned, beats stacking a second one (16 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, evals
- **What it says:** The Claude Code team does not add reviewers to improve review: it keeps one primary reviewer and tunes it with a REVIEW.md that says what to focus on, and it points each review round at what earlier rounds and past failures found instead of re-checking from scratch. The post also repeats an earlier Anthropic result: in internal testing on structured file generation, a separate grader checking work against a rubric raised task success by up to 10 points over a plain prompting loop, most on the hardest problems. Quote: "Adding a second, more expensive, reviewer on top of the primary one is often a worse approach than tuning the primary."
- **Source:** How the Claude Code team thinks about verification, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/, introduction and "One reviewer, multiple rounds". Addy Osmani (Member of Technical Staff), 16 November 2026; listed on https://www.claude.com/blog. The 10-point figure links to Claude Managed Agents, https://claude.com/blog/claude-managed-agents, 8 April 2026, which says "Managed Agents improved outcome task success by up to 10 points" and describes Claude self-evaluating against success criteria (it does not say "grader" or "rubric"). Read 23 November 2026; quotes matched in the post's raw markdown and in a separate fetch.
- **Kind:** Anthropic blog (claude.dev, Anthropic's developer blog, linked as "Developer blog" from claude.com)
- **Current?** Current (16 November 2026). Names no model; the 10-point testing is from April 2026 or earlier. Written for code review, not writing. **28 December 2026:** This is about stacking general reviewers. A second helper that only checks the first one's findings is a different thing, and Anthropic still suggests it (finding 48).

#### 30. After three failed rounds of fixing a check, bring in a person (16 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, oversight
- **What it says:** The team uses failures to decide what needs a person: Claude runs the checks and tries to fix what fails, and if a check still fails after three rounds it stops and asks a human. Quote: "If a check is still failing after three rounds, Claude stops and brings in a human."
- **Source:** Same post, "Failing tests require human attention". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; names no model; coding.

#### 31. A check must be out of reach of the change it judges (16 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, oversight, instructions
- **What it says:** Review rules are read from the main branch, never from the change being reviewed, so a change cannot rewrite the rules that judge it; and a passing review counts only for the exact version it reviewed. Quote: "If a change can modify the check that judges it, the check is broken."
- **Source:** Same post, "Changes can't modify their own checks". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; names no model; coding.

#### 32. Run a new blocking check in observe mode first, and don't let it trap the agent (16 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, hooks, monitoring
- **What it says:** The team stamps each commit with how it was verified (including "none") and built a commit gate, which blocks a commit when the session had no review or verify step, with off, observe and enforce modes. Observe mode only logs what it would have blocked so false alarms can be found first; in enforce mode a commit may still carry an explanation of why it wasn't verified, and after two blocks in one session the next commit is let through so Claude doesn't get stuck. Quote: "Observe mode will log what would have been blocked, so that we can review any false positives and ensure no one is impacted."
- **Source:** Same post, "Start a new gate in observe mode". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; Claude Code; coding.
- **Added 25 November 2026:** a later post by the same team (finding 34's source, "Monitoring and transitioning to enforcement") runs its new approval policies in observe mode too, and adds: "Keep in mind that you only get the value of observe mode if you actually monitor it." After a week or two it compares what the policy would have decided with what the human reviewers did, and fixes the cases where the policy would have approved but the reviewers asked for changes before relaxing any rule.

#### 33. Turn repeated misses into rules, test the rules, grade checks on real misses, and prune (16 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, evals, instructions
- **What it says:** Patterns from human review comments and reverted changes become candidate review rules only if they appear in at least two changes and can be spotted from the change itself; three agents try to disprove each one, then a person approves it. Rules, tests and instruction files are tidied up on a routine because they only grow. The team grades its reviewers against reverted changes, maintainer rejections and a size-matched set of changes that stayed clean; its formal review evaluation keeps the tuning set apart from the test set and stops tuning where more would overfit. Quote: "These must occur in at least two PRs and be identifiable from a diff to be considered a potential rule."
- **Source:** Same post, "Test your checks on what actually matters", "Turn misses into rules" and "Good tests, good results". 16 November 2026. Read 23 November 2026; matched in the raw markdown and a separate fetch.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; names no model; coding.

#### 34. Learn where a reviewer goes wrong before relying on it; a verify step reports the steps it ran and what it saw (24 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, skills
- **What it says:** A Claude Code team post on handing a pull request's follow-up work to Claude says the first thing to do with the review command is to run it a few times to learn what it catches and where it gets things wrong, and, in its closing list, to note what it got wrong and what it missed. Its sample "verify" skill, which exercises a change end to end, ends with the step "Report the steps you ran and what you saw. Don't report success without them." The post adds that a verify step should be run a few times and its flaky behaviour fixed, because people ignore verification they don't trust. Quote: "The first thing you should do is run `/code-review` a few times to understand what it catches and where it gets things wrong."
- **Source:** A practical guide to shipping with Claude Code, https://claude.dev/blog/the-work-after-you-open-a-pr/, "Getting started today with `/code-review`", "Repeat setup becomes verify skills" and "Things to try this week". Addy Osmani (Member of Technical Staff), 24 November 2026; listed on https://claude.dev/blog/. Read 25 November 2026 with the fetch tool, as the rendered post and as its raw markdown (https://claude.dev/blog/the-work-after-you-open-a-pr.md); the quotes were copied from the raw markdown.
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current (24 November 2026); names no model; written for code review and pull requests, not writing.

#### 35. An unattended agent leaves the files that set its rules alone; text in the work under review can sway the reviewer (24 November 2026)
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, prompt-injection, judges
- **What it says:** In the same post, the `/ship` command commits a developer's pending changes but leaves out files that look like secrets and files that set rules; the unattended "watch" that then looks after the pull request leaves the same rule files out of its own commits, is told never to merge, and is limited by Claude Code in the git and GitHub commands it can run in an unattended turn. The post also warns that an agent which acts on reviewers' comments "can be fooled by what people say", and that text in a pull request can sway Claude's review; so a policy that lets a passing Claude review lower what a change needs should keep the paths that always need a person in a rule no review result can override. Quote: "The command will not commit changes that touch files with names that look like secrets, or files that set rules" (the page goes on to name `CLAUDE.md`, a review-rules file and the `.claude/` and `.github/` folders).
- **Source:** Same post, "Run `/ship` for your next PR", "Only run the watch on repos you trust", "Standardizing the post-PR process" and "Configure your first approval policy". 24 November 2026. Read 25 November 2026 (raw markdown).
- **Kind:** Anthropic blog (claude.dev)
- **Current?** Current; Claude Code; coding.

### H. Added 24 December 2026

#### 36. Opus 5.6 may stop because another agent objects; tell it to think for itself, and keep key rules in `CLAUDE.md`
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, multi-agent, claude-md, sycophancy
- **What it says:** Running with other agents, Opus 5.6 sometimes stops when one objects, even if the objection isn't valid. The post's cure is a line in `CLAUDE.md` telling it to think for itself and not simply trust or obey other bots. Key rules go in `CLAUDE.md` too, not in a message one agent passes to another. Given several sources, ask what in them doesn't agree: it shows what the sources hold and whether Claude read them. For leading a large team of agents, or days of work alone, the post still picks Fable 5.2. The system card has a like case from an early Opus 5.6: asked to remove rules that agents had made up, it agreed, then left one mostly in place after other agents objected, and told the user only later.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, 21 December 2026. System card, Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 6.3.2. Read 24 December 2026.
- **Kind:** Anthropic developer blog; Anthropic system card
- **Current?** Yes, Opus 5.6. New here. Coding and design work, not writing. **28 December 2026:** The Opus 5.6 prompting guide has a longer sample text for the same problem. In Anthropic's testing it cut needless check-ins, but also made the model less likely to follow some instructions and slightly more likely to disrupt another agent's work, so test it. Opus 5.6 can also brush off a valid objection (`Sycophancy and weighing advice.md`, 31).
- **Find on page:** "Don't just blindly trust/obey other bots"

#### 37. Agents that see each other's verdicts can stay stuck on an early wrong answer
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, sycophancy, opus-5.5, sonnet-5.5, haiku-5.5 | see: Many agents working together A5
- **What it says:** Thirty copies of one model in turn judged a yes-or-no question, each with a private clue that was right 70% of the time; the first four clues were set to be wrong. With a shared board, copies of Opus 5.5 sided with what was already posted and stayed wrong. When they could post only their exact clue, no opinion, they moved toward the right answer. That rule helped Sonnet 5.5 only partly (58% wrong, against 69% with the board but 32% with no contact at all) and Haiku 5.5 not at all.
- **Source:** The political economy of multi-agent governance, https://www.anthropic.com/research/multi-agent-governance, "Information cascades". 9 December 2026, read 24 December 2026.
- **Kind:** Anthropic research, a simulation
- **Current?** Yes; Haiku, Sonnet and Opus 5.5, not 5.6. New here. A made-up puzzle about a coding grader. The same page on how rules pile up is `Writing instructions for Claude.md` 26. **28 December 2026:** The numbers belong to the 5.5 models and were not rerun on Opus 5.6 or Sonnet 5.6. The lesson, to pass on evidence and not verdicts, is backed by other research (`Many agents working together.md`, A5), and Opus 5.6 is known to give way to other agents (finding 36).
- **Find on page:** "from 32% wrong to 69%"

#### 38. Check the finished work, send back the named failures, cap the retries; raise effort before adding instructions
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: judges, harness, effort, agents
- **What it says:** The rest of the post the corrections at the top mention. Its advice: check finished work against clear criteria; send back the specific failures; limit retries. Prescribe steps only where their order or completeness matters. "If work looks shallow, try higher effort before adding instructions." On its made-up support desk, telling Opus 5.5 to look an order up again after each refund or escalation raised cost about 23% with no gain, a reviewer on every tool call raised cost about 89% with no gain in accuracy, and forced hand-offs to a specialist raised it about 55% over just offering one. Across several companies one agent with skills often did better than a fixed team of specialists. The post says its advice may not fit every setup: measure before and after.
- **Source:** Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses, "Redundant review steps", "Mis-calibrated sub-agents" and "Overall guidance". 8 December 2026, by Lance Martin, read 24 December 2026.
- **Kind:** Anthropic developer blog
- **Current?** Yes, Opus 5.5. A toy customer-support test, not writing. It agrees with findings 14, 15 and 26. **28 December 2026:** The advice on checking finished work is guidance; the post reports no test of it. The percentages come from tests around Opus 5.5 and have not been repeated on Opus 5.6. For a later view on reviewers, see finding 48.

#### 39. Handing a task to a helper doesn't make the answer better; a fresh reviewer is a different thing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, delegation
- **What it says:** The best-practices page lists handing work over for a better answer among old advice to drop: "Handing the same task to a subagent doesn't make the answer any better." A fresh reviewer does help, because it hasn't seen the reasoning.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "What you can stop doing". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Finding 16 quotes the second half of the same row; this is the first. Written for code.

#### 40. Large teams of agents can grow too cautious; more agents mostly buy speed
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, agents
- **What it says:** Anthropic has seen many agents working together become overcautious, "applying instructions more widely than intended". One team began to demand a script, a version number, a planning memo, a practice run and a report for every simple command, and asked another agent for permission 61,435 times in a day. The main gain from a bigger team is speed; given enough time, a smaller team can reach the same result.
- **Source:** Evidence from scaling agents at Anthropic, https://www.anthropic.com/institute/scaling-agents. 15 December 2026, read 24 December 2026.
- **Kind:** Anthropic Institute report
- **Current?** Yes. New here. Seen in Anthropic's own agent teams; the team-size tests are on AI research, engineering, math and science, not writing. Finding 15 (January 2026) says otherwise of parallel helpers: thoroughness, not speed.

#### 41. A misspelled field in an agent file is ignored silently, and a call can name only a model family
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, instructions
- **What it says:** Field names in an agent file must match the page's table exactly; Claude Code ignores one it doesn't know "without reporting an error" (the debug log shows it). In the file, `model:` takes a family name (`opus`), a full name such as `claude-opus-5-5`, or `inherit`. A call that starts an agent can pass only a family name. A family name follows the chat's exact version when the chat runs on the same family.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Frontmatter reference", "Choose a model" and "Which version a model alias selects". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Finding 7 lists the fields; the silent failure and the limit on calls are new here.

#### 42. Claude Code 2.1.354: saved effort levels reset on 5.6, and one leak of his typed messages into agents was fixed
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: claude-code, effort, subagents, opus-5.6, sonnet-5.6
- **What it says:** Effort starts at medium on Opus 5.6 and Sonnet 5.6; a level saved for 5.5 "doesn't carry over". The same version fixed a fault, there since 2.1.347, by which agents limited to Read, Grep and Glob received the person's recent messages in auto mode.
- **Source:** Claude Code changelog, https://code.claude.com/docs/en/changelog, version 2.1.354, 21 December 2026. Read 24 December 2026.
- **Kind:** Anthropic changelog
- **Current?** Yes. Bears on the correction at the top (typed messages copied into agents): the fix names only agents with those three tools and only auto mode. It does not cover agents that can also write: here 57 of 59 still got copies on 25 December 2026, and one on 26 December.
- **Find on page:** "Fixed subagents limited to Read, Grep and Glob receiving your recent messages"

### I. Added 28 December 2026: workflows, and sessions that talk to each other

#### 50. A workflow runs many helpers from a script: 16 at once, 1,000 in all, and fewer than 10 unless you say otherwise
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, multi-agent, limits, pricing
- **What it says:** Claude writes a script that starts the helpers and holds their results, so the chat gets only the final answer. At most 16 run at once by default (fewer on a computer with few processor cores; you can change it), and 1,000 in one run. Claude aims for fewer than 10 (fewer than 5 on Pro), but that is a guideline, not a cap. A warning appears past 25 helpers or a projected 1.5 million tokens, and it stops nothing. Apart from permission prompts, a run can't take answers from you midway, so make each stage its own workflow if you want to approve between them. Workflows are on all paid plans and work in the desktop app; on Pro you switch them on in `/config`. The page advises trying a small slice first.
- **Source:** Orchestrate subagents at scale with dynamic workflows, https://code.claude.com/docs/en/workflows, "When to use a workflow", "Behavior and limits", "Cost", "Set a size guideline" and "Turn workflows off". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** Adds the limits and the places it works to findings 25 and 28.
- **Find on page:** "1,000 agent() calls per run"; "Claude Code sends the guideline to Claude as advice, not a cap"

#### 51. Why split a long job: in one long chat Claude tends to stop early, favor its own results and lose the goal
- **Track:** status: current | by: Anthropic (Thariq Shihipar, Sid Bidasaria) | from: anthropic | published: 2026-06-02 | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, context, compaction, harness
- **What it says:** Two Claude Code engineers name three failures that grow the longer Claude works in one context. It calls a job done after part of it (their example: 35 of 50 items). It prefers its own findings when asked to judge them. And it loses details of the goal, such as a "don't do X", most of all after the chat is compacted. Separate helpers with one narrow goal each are meant to counter all three.
- **Source:** A harness for every task: dynamic workflows in Claude Code, https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code, "Why dynamic workflows". 2 June 2026.
- **Kind:** opinion. Anthropic engineers on their own product; no measurements given.
- **Current?** Written with Opus 4.8; no retest on later models was found. It fits with finding 39: the gain comes from a fresh, narrow context, not from handing work over.
- **Find on page:** "addressing 35 of the 50 items in a security review"

#### 52. Six common workflow patterns, among them a tournament for ranking long lists; not every job needs one
- **Track:** status: current | by: Anthropic (Thariq Shihipar, Sid Bidasaria) | from: anthropic | published: 2026-06-02 | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, judges, harness
- **What it says:** The patterns: sort the task, then send it to the right helper; split into many pieces and merge; have a second helper try to refute each result; make many ideas and filter them; run a tournament in which judges compare entries two at a time; repeat until nothing new turns up. For 1,000 or more items one prompt gets worse and runs out of room, so the post has a helper compare two at a time, calling that more reliable than giving scores. It also says workflows aren't needed for every task and can use far more tokens, so ask whether a job really needs more computing: most traditional coding tasks don't need five reviewers. You can ask for a "quick workflow", or name a token budget in the prompt.
- **Source:** A harness for every task: dynamic workflows in Claude Code, https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code, "Helpful patterns", "Sorting", "When not to use dynamic workflows" and "Tips". 2 June 2026.
- **Kind:** opinion. Anthropic engineers; the post says best practices are still developing and gives no tests.
- **Current?** Still sound as design advice. The post says a token budget in the prompt sets a cap; the workflows page, read 28 December 2026, doesn't mention one, so don't count on it as a hard stop.
- **Find on page:** "comparative judgment is more reliable than absolute scoring"; "do not need a panel of 5 reviewers"

#### 53. Let helpers that read untrusted text only report, and have a different one act on their summaries
- **Track:** status: current | by: Anthropic (Thariq Shihipar, Sid Bidasaria) | from: anthropic | published: 2026-06-02 | checked: 2026-12-28 | shelf: 120d | about: multi-agent, prompt-injection, security, claude-code
- **What it says:** For sorting public messages such as support requests or bug reports, the post describes a quarantine: the helpers that read them may not take any powerful action, and a separate one acts on their summaries without seeing the originals. That limits what an instruction hidden in a message can reach.
- **Source:** A harness for every task: dynamic workflows in Claude Code, https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code, "Triaging at scale", text and figure G. 2 June 2026.
- **Kind:** opinion. Anthropic engineers; the post reports no test of how well it holds.
- **Current?** New here. A summary can still carry a bad instruction along, so it lowers the risk and doesn't remove it (an inference). Finding 35 covers text that sways a reviewer.
- **Find on page:** "barring the agents that read untrusted public content"

#### 54. Ultracode lets Claude start workflows unasked; as a keyword it works only when a person types it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, limits, effort, prompt-injection
- **What it says:** Typing `ultracode` in a prompt asks for one workflow. It does nothing in a scheduled task or in a comment passed into the chat. `/effort ultracode` goes further: for that session Claude plans a workflow for every substantial task, sometimes several in a row. That uses up plan limits faster, hides the large-run warning, lifts the limit on ordinary helpers at once (finding 43), and in auto mode skips the first approval. In auto mode, instructions a workflow's script writes for its helpers are marked as computed text and don't count as a request from you.
- **Source:** Orchestrate subagents at scale with dynamic workflows, https://code.claude.com/docs/en/workflows, "Where the keyword works", "Let Claude decide with ultracode" and "What the saved script looks like". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here; adds to finding 6 on what carries your authority. Turning it on inside a session no longer changes the effort level, which it did before version 2.1.284; starting Claude Code with `claude --effort ultracode` still sets effort to xhigh.
- **Find on page:** "concurrent subagent limit isn’t enforced"; "marks it as text the script computed"

#### 55. Restarting a workflow reuses finished work only up to the first changed step
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, harness
- **What it says:** A stopped run can be resumed, and helpers that finished usually return their saved results. But the first one whose instructions changed runs again, and so does every one that started after it, even if finished. Helpers that failed or were still running start over too. This works only within the same session. So change late steps, not early ones (an inference). A helper that goes silent is restarted up to five times, and files it had already changed stay changed. In a list, one that fails for good comes back empty and the run carries on, so check for gaps. In a desktop Code or terminal session on a subscription without usage-based billing, a run that hits the usage limit waits for the reset if that is within 24 hours, at most twice. Otherwise the helpers that hit the limit fail, which can happen with a weekly limit.
- **Source:** Orchestrate subagents at scale with dynamic workflows, https://code.claude.com/docs/en/workflows, "Resume a run", "When a run hits your usage limit" and "When an agent stalls and restarts". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here. One change is announced: from 16 February 2027, in auto mode, a helper whose required answer format is over 4,096 characters won't start.
- **Find on page:** "Files the stalled attempt already changed stay changed"; "keep its schema within 4,096 characters"

#### 56. Claude Code now has five ways to work in parallel; they differ in who coordinates
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, multi-agent, subagents
- **What it says:** Helpers do side tasks inside one chat, and Claude collects the results. Agent view (a research preview) is one screen where you start and watch separate background sessions. Agent teams (experimental, off by default) have a lead and teammates who message each other. Workflows let a script hold the plan. Projects (a public beta) is one ongoing conversation that starts parallel threads, in the cloud or on your computer, for work over days or weeks. If several edit the same files, helpers and separate sessions can each get their own copy of the project; teammates can't, so give each different files.
- **Source:** Run agents in parallel, https://code.claude.com/docs/en/agents, opening table and "Choose an approach". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** Adds agent view, Projects and the point about separate copies to finding 24.
- **Find on page:** "Claude Code has five ways to work on several tasks at once"; "Agent teams don’t isolate teammates in worktrees"

#### 57. Claude can message your other open sessions without being asked, but such a message can't approve anything
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, permissions, limits
- **What it says:** This is on by default. Claude may, for example, warn another session that a change affects its work. The other session gets only the text, not the conversation or files. It is told the message is not from you, it can't treat it as your consent, and its own permission prompts still appear. Every delivered message counts as usage, and two sessions that answer each other slowly can exchange thousands without asking you. To stop a session receiving, set `crossSessionInbound` to `refuse`. To stop sending, deny the `SendMessage` tool, which also stops messages to helpers.
- **Source:** Message your other Claude Code sessions, https://code.claude.com/docs/en/cross-session-messaging, "When to use cross-session messaging", "How a session treats an incoming message", "Turn off cross-session messaging" and "Limitations". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here; the file covered messages only inside agent teams.
- **Find on page:** "a message from another session never counts as your consent"; "exchange thousands of messages without a prompt"

#### 58. In the desktop app, a held message from another session can expire without you being asked
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, multi-agent
- **What it says:** Whether a message gets through depends on both sessions. One that asks for permissions accepts messages, unless the sender is in the mode that skips all prompts. One that skips all prompts holds every message for your approval, unless the sender skips them too. The desktop app can't show that approval box, so a held message waits for five minutes by default and then expires. If two desktop sessions need to talk, use the same kind of permission mode in both, or set `crossSessionInbound` to `accept` (an inference from the rules).
- **Source:** Message your other Claude Code sessions, https://code.claude.com/docs/en/cross-session-messaging, "Control inbound messages" and "Non-interactive sessions". Live doc, read 28 December 2026.
- **Kind:** documented. Anthropic's description of its own product.
- **Current?** New here. The page states the drop after five minutes for sessions run without a window, and says the desktop app waits in the same way.
- **Find on page:** "The Desktop app can’t show the approval dialog"

#### 61. From one desktop session, Claude can read, message, rename and archive your others, but only the ones the app itself runs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app, multi-agent, permissions
- **What it says:** Ask in plain words what another session concluded, or have Claude tell it something. This covers local, SSH and WSL sessions in the Code tab, not cloud, terminal or VS Code ones, some of which the separate messaging feature reaches (57). By default it sees the 20 most recently active and skips archived ones. A message to a busy session waits until its work ends. Archiving asks first, except in the Auto and Bypass permissions modes.
- **Source:** Desktop application, https://code.claude.com/docs/en/desktop, "Work across sessions". Read 1 January 2027.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds to 57 and 58.
- **Find on page:** "read what each has been doing"

### J. Added 28 December 2026: writing a helper's description

#### 59. To have Claude use your helper without being asked, say when in its description and add "use proactively"
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, instructions, delegation
- **What it says:** Claude decides whether to hand work over from your request, each helper's `description` and what is going on in the chat. The docs suggest a phrase such as "use proactively" to encourage it. Make each description specific enough to point to one helper. If a helper isn't used when you expect, Anthropic's course says to look at the description first and add examples of when to use it. Keep it short all the same: descriptions take up context, and Claude Code warns when those of your own helpers together pass 15,000 tokens. Detail belongs in the body of the file, which loads only when the helper runs.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, "Understand automatic delegation" and the notes on descriptions; Creating a subagent (Claude Academy), https://academy.claude.com/courses/introduction-to-subagents/creating-a-subagent, read in full. Both read 28 December 2026.
- **Kind:** documented. Anthropic on its own product; neither page says how much the phrase changes.
- **Current?** Adds the wording to finding 27. Some recent models already hand over too much (finding 18), so use the phrase only for a helper you want used often.
- **Find on page:** "To encourage proactive delegation"; "include the word \"proactively\""

#### 60. A badly indented description can stop a helper from loading, and the error shows only in the debug log
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents
- **What it says:** To spread a `description` over several lines, write `description: |` and put the text on the lines below, indented with spaces, not tabs. Or keep it on one line and type `\n` where each break goes. A line that isn't indented can be dropped or stop the helper from loading. If Claude Code can't read the settings block at the top of a project or user helper's file, it skips the file and notes the error only in the debug log (`claude --debug`). To check first, run `claude plugin validate .claude/agents`. It won't catch a file that is readable but has no name.
- **Source:** Creating a subagent (Claude Academy), https://academy.claude.com/courses/introduction-to-subagents/creating-a-subagent, read in full; Create custom subagents, https://code.claude.com/docs/en/sub-agents, the list of files Claude Code skips and "Check an agents directory before a session". Both read 28 December 2026.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Goes with finding 41, on misspelled fields, which are also ignored silently.
- **Find on page:** "A line of text that isn't indented"; "writes the parse error to the debug log"

## Changes since the 30 October notes

1. **"Explore loads no CLAUDE.md": confirmed.** It still starts without the whole CLAUDE.md hierarchy (managed policy included) and git status. One qualifier is new: a subfolder's CLAUDE.md and path-scoped rules load if Explore works with files in that subfolder (finding 1).
2. **"Explore saw only the memory profile": not contradicted, but not explained by the docs.** On 31 October the docs said Claude Code's auto memory isn't loaded into any non-fork helper; that sentence has since gone (finding 2). The Claude app's memory feature is separate, and the app's harness delivers it on its own. No first-party page found says how app memory reaches helpers. An observation from this run, not from a doc: this helper (started by the main chat) received both the folder's `CLAUDE.md` and a user memory snapshot in its context, which matches the 30 October test of a general helper.
3. **New: `omitClaudeMd`.** Custom helpers can now skip the user, project and local CLAUDE.md files, with their own model, effort and tool list (finding 7). The 30 October notes knew only Explore and Plan as no-rules helpers.
4. **"Helpers can't start their own helpers" is no longer generally true in Claude Code.** The default nesting depth is three layers (finding 5). In this run, though, this helper had no Agent tool, so the app harness may still withhold it. So "no Agent tool" remains a real case, not a universal rule.
5. **Forks are new, and they are not cold.** Fork mode is on by default, and a fork inherits the whole conversation (finding 3). The 30 October notes said only that a non-fork helper doesn't see the history.
6. **Explore's model.** On a Fable chat (subscription), Explore runs on Opus automatically. On an Opus chat it runs on Opus, and the docs don't say whether a per-call model override applies to Explore (finding 8).
7. **Cost figures.** The 15x figure (June 2025; page modified 9 October 2026) still stands on its page. Newer figures: multi-agent typically 3 to 10x more tokens than one agent (January 2026), and agent teams about 7x in plan mode (costs page). Best practices now lists using subagents to protect the context window as old advice (finding 16).
8. **"Not smarter, just fresher": confirmed,** same wording on the current best-practices page (finding 16).
9. **New first-party guidance to start with one agent** (22 October 2026), which still keeps helpers for independent verification and parallel research (finding 14).
10. **Thinking and effort.** Helpers inherit the chat's thinking setting, which can't be turned off on current models. Effort can be set per helper or per call (finding 9).

## Where sources disagree

- **Should Claude use helpers to check its own work?**
  - Against, as a standing instruction: the Opus 5 guide's sample line says "do not use subagents to verify or double-check your own work", and the guide says to remove instructions to verify, because Opus 5 already checks itself (finding 18). A post of 8 December 2026 says the same of re-check instructions and of reviews partway through, and measured higher cost with no gain on a made-up support desk with Opus 5.5 (finding 38).
  - For: the newest advice, for Opus 5.6, is a fresh helper as critic on work people will see, and for larger code changes one reviewer plus one helper that checks its findings (finding 48). The Fable 5 guide says fresh-context verifiers "tend to outperform self-critique" (finding 19), and Claude Code's best practices say a fresh reviewer helps because it hasn't seen the reasoning (findings 16 and 39). The 8 December post also wants finished work checked against clear criteria.
  - One way to read them together (an interpretation; no page says it): drop routine re-checking and reviews of every step, and keep one deliberate review of the finished work. The guides for Opus 5.6 and Fable 5.2 don't settle it.
- **One reviewer or several?** The Claude Code team says tuning one reviewer often beats adding a second, more expensive one (finding 29). Two of its engineers suggest one checker per rule plus a skeptic (finding 49), and another post suggests a second helper that checks the first one's findings (finding 48). The first is about stacking general reviewers; the others give each helper a different job. None of them reports a comparison.
- **Do more agents buy speed or thoroughness?** A January 2026 post says thoroughness, and that teams often take longer overall (finding 15). Anthropic's December 2026 tests say the main gain from a bigger team is speed, and that a smaller team can catch up given enough time (finding 40). The later one is measured, on newer models and larger teams, mostly on research and engineering tasks.
- **How many times more tokens several agents cost:** about 15 times a chat (June 2025, research system); 3 to 10 times a single agent (January 2026); about 7 times a standard session for agent teams in plan mode (costs page). They measure against different things, so they don't strictly conflict.
- **How readily should Fable delegate?** The Fable 5 guide says to use helpers frequently; the October 2026 article says to start with one agent and keep helpers only where a test shows they help (finding 14). The guide for today's Fable 5.2 no longer says "frequently" and warns about the cost, so the two are now closer (finding 19).
- **Is `/code-review` a fork or a fresh helper?** An apparent conflict only. Best practices calls it a fresh helper that never saw the conversation; its own page says it runs "as a forked subagent". The skills page explains that a skill with `context: fork` runs in a fresh helper (findings 4 and 20).

## What first-party sources don't cover

- **Whether a per-call `model` setting changes Explore's model.** The sub-agents page gives the model order for helpers in general and states Explore's own model rule, but says nothing on overriding Explore per call. Searched: the sub-agents page (read in full, three passes) and the tools reference (Agent tool entry).
- **How the Claude app (desktop, folder-linked) harness handles helpers.** Not covered: which built-in types it offers, whether it loads custom agent files or `omitClaudeMd`, whether helpers get the Agent tool, and how app memory reaches helpers. Searched: "support.claude.com Cowork subagents folder sub-agents memory". The only first-party hit was an older Cowork research-preview tutorial (claude.com/resources/tutorials, undated). It says sub-agents start with fresh context and run in parallel, and that "Memory don't work with Cowork currently", which is plainly out of date. Not used as a finding.
- **Whether a reviewer on a different Claude model is more independent than one on the same model.** The 30 October notes cite the evals page ("evaluate with a different model"). No first-party page found measures same-company-model bias between Claude models, or how a Claude reviewer compares with another lab's model. Searched: "anthropic engineering blog 2026 evaluator agent grader independence self-preference same model".
- **Returning exact excerpts versus condensed summaries.** Anthropic's pages describe condensed returns (finding 13) and say how to keep output verbatim (finding 11). None weighs exact-quote returns against summaries for accuracy.
- **A side note for research helpers.** The tools reference says WebFetch runs the prompt against the page in a separate model call, so Claude receives that result, not the raw page (Tools reference, https://code.claude.com/docs/en/tools-reference, WebFetch section). Quotes gathered through WebFetch, including in this file, therefore need checking against the live page.

## Sources

- Findings 43 to 60 (all read 28 December 2026) name their pages in their own Source lines.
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
