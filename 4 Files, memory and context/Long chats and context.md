# Long chats and managing context

What Anthropic says about context rot, very long (1M-token) windows, compaction and its relatives, fresh sessions, hand-off files, the "two failed corrections" advice, context awareness, and where to put long documents.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too. No first-party measurement of context rot on Opus 5.5 or Fable 5.2 was found by 16 November 2026; finding 3 is still the newest data.

**Updates, 22 December 2026** (newer than the findings they name):
- **Findings 7 and 11:** Claude Code itself summarizes near 400,000 tokens by default (about 367,000 seen on this Mac), not near 1M. Up to five recently changed file paths survive, and `CLAUDE.md` is read again from disk.

## Findings

### A. Context rot: what it is and the evidence

#### 1. Anthropic's live docs still say more context lowers accuracy
- **What it says:** Everything in the request counts toward the window. As the token count grows, accuracy and recall drop ("context rot"), so what goes into context matters as much as how much room there is. The page sends readers to the context-engineering post for more.
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows, "How the context window works". Live doc, undated, read 31 October 2026. Quote: "more context isn't automatically better".
- **Kind:** Anthropic docs
- **Current?** The page lists current models (Opus 5.5, Fable 5.1, Sonnet 5.5, Haiku 5.5), so it is current.

#### 2. Context rot is a slope, not a cliff, and Anthropic gives the cause
- **What it says:** Every token attends to every other token (n² pairs), so attention gets stretched thin as context grows. Models also see fewer long sequences in training. The result is a gradual loss of precision in retrieval and long-range reasoning, not a sudden failure. The post frames context as an attention budget that each new token draws down.
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, "Why context engineering is important to building capable agents" (the context rot discussion). Published 29 September 2025; page metadata shows a modified date of 18 October 2026, but no update note in the text. Quote: "a performance gradient rather than a hard cliff".
- **Kind:** Anthropic engineering post
- **Current?** Written in the Claude 4.5 era. The live context-windows doc (finding 1) still links to it, and nothing newer contradicts the mechanism.

#### 3. Anthropic research measured large recall drops for Opus 4.6 deep into long transcripts
- **What it says:** The task was a monitor checking long coding-agent transcripts for one subtly bad action. For Opus 4.6 with thinking, recall on planted "needle" actions fell from 99.7% at 100K tokens to 69% at 800K. On the subtler benchmark it fell from 98.6% to 88% when 800K tokens of benign activity came first. The abstract says Opus 4.6, GPT 5.4 and Gemini 3.1 together miss these actions 2× to 30× more often after 800K tokens of benign activity, with no per-model split. Detection was worst when the key item sat in the middle of the transcript, and much worse without thinking. A reminder after each tool call helped with obvious cases but not subtle ones. (Figures as the fetch reported them from the paper's HTML.)
- **Source:** Sam Martin (Anthropic Fellows Program) and Fabien Roger (Anthropic), "Classifier Context Rot: Monitor Performance Degrades with Context Length", https://arxiv.org/abs/2605.12366 and https://arxiv.org/html/2605.12366, Abstract. Submitted 12 May 2026. Quote: "Monitor evaluations that do not consider long-context degradation are likely overestimating monitor performance."
- **Kind:** Anthropic research paper (Anthropic author plus an Anthropic Fellow; affiliations as printed in the HTML version)
- **Current?** Tested on Opus 4.6, two generations back. I found no equivalent measurement for Opus 5.5 or Fable 5.1 (see "What first-party sources don't cover").

#### 4. Anthropic's robotics study: weaker models get confused by old context, and some newer ones use it
- **What it says:** In context-truncation tests (LIBERO-40; truncation always kept the first 10 turns), models leaned mostly on recent steps. Cutting old context sometimes helped weaker models, which the authors tie to context rot. Only Opus 4.6 got significantly worse when old context was dropped, and Mythos Preview didn't degrade. The page says Opus 4.5 and 4.6 benefit much more from iteration than older models, and that newer models improve by learning from failed attempts. That this learning happens in context within the same run is my inference, not the page's words. Dropping the very first turn made models forget basic conventions and loop.
- **Source:** How Claude performs on robotics tasks, https://www.anthropic.com/research/claude-plays-robotics, "What's the bottleneck? > Can they learn from experience?". Published 9 July 2026, modified 23 October 2026. Quote: "rely much more on the recent past than on a broad accumulated understanding".
- **Kind:** Anthropic research (Frontier Red Team)
- **Current?** Covers models up to Opus 4.7 and Mythos Preview, with no Opus 5.5 or Fable 5.1. This is a robotics setting with objective feedback on each try, not writing.

#### 5. Model pages and launch posts claim long-context quality now holds up
- **What it says:** The Opus 5 prompting page says Opus 5 has a 1M window as default and maximum, and that its instruction following, tool use and reasoning hold steady across it. The March 2026 1M-GA post says long-context retrieval has improved every generation and that Opus 4.6 and Sonnet 4.6 keep accuracy across the full 1M window (figure caption; the chart wasn't in the fetched text). It gives an MRCR v2 score of 78.3% for Opus 4.6, and a customer reports 15% fewer compaction events.
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, capabilities section on long-context work. Live doc, undated, read 31 October 2026. Quote: "its instruction following, tool calling, and reasoning stay consistent throughout the window". Also: 1M context is now generally available for Opus 4.6 and Sonnet 4.6, https://claude.com/blog/1m-context-ga, 13 March 2026. Quote: "Long context retrieval has improved with each model generation."
- **Kind:** Anthropic docs; Anthropic news (claude.com blog)
- **Current?** Opus 5 page: one generation back. The Opus 5.5 page says the Opus 5 patterns remain a reasonable starting point. It makes no context-window claim of its own, but it does say the model catches details that are easy to miss in large inputs. Blog: Opus 4.6 era.

### B. How the advice on long contexts has changed with 1M windows

#### 6. Managing the context window aggressively is now listed as old advice, but /clear between tasks stays
- **What it says:** Under "What you can stop doing", the Claude Code best-practices page retires the old advice that the context window is the main constraint. Most current models have 1M tokens and compact on their own, so running out is rare. It still recommends `/clear` between tasks, because a focused context gives better answers and costs less. "Keep cost and context down" adds that every request re-sends the whole conversation, so a session holding three unrelated tasks re-reads all three on every turn of the fourth. One leftover elsewhere: on the Claude Code "Explore the context window" page, the link text for best practices under "Related resources" still describes context as the primary constraint. That text predates the stop-doing table.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "What you can stop doing" and "Keep cost and context down". Live doc, undated, read 31 October 2026. Quote is in finding 13.
- **Kind:** Anthropic docs
- **Current?** Names Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1, so it is current.

#### 7. Context windows in the Claude apps: 1M for the current models
- **What it says:** In the Claude apps on paid plans, Opus 5.5, Fable 5.1, Sonnet 5.5, Haiku 5.5 and others have 1M tokens; Fable 5 and the 4.6 to 4.8 models have 500K. In Claude Cowork most current models have 1M. With code execution on, the apps summarize earlier messages automatically near the limit, and the full history is kept so Claude can still refer to it. Longer chats that trigger this use more of the usage limit.
- **Source:** How large is the context window on paid Claude plans?, https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans. Page shows "Updated today" (read 31 October 2026). Quote: "Your full chat history is preserved so Claude can reference it." Also: How do usage and length limits work?, https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work, "Automatic context management" and tips. Page shows "Updated today".
- **Kind:** Anthropic docs (support)
- **Current?** Current.

### C. Compaction, context editing, /clear, /compact, memory

#### 8. Compaction is Anthropic's main in-session tool, and it exists partly because quality drops
- **What it says:** Server-side compaction swaps older turns for a summary Claude writes on the server. This keeps the conversation inside the window and keeps the active context small. You can write your own summarization prompt when the default drops something a later turn needs, and your prompt replaces the default one. On-demand compaction (beta `compact-2026-09-04`) lets the app choose when to compact. The Opus 5.5 "what's new" page says Opus 5.5 supports it.
- **Source:** Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction, overview. Live doc, undated (beta header dated 2026-09-04), read 31 October 2026. Quote: "response quality degrades as a conversation grows". Also: What's new in Claude Opus 5.5, https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5, "Compaction on demand (beta)".
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5 era).

#### 9. Compaction keeps the gist and loses exact wording and obscure details
- **What it says:** In Anthropic's cookbook test, compaction kept 3 of 3 high-level facts and 0 of 3 obscure specifics. The summary keeps goals, decisions and major findings, but the exact wording and sequence of earlier turns are lost. Tool-result clearing is the opposite: it drops old tool outputs whole, which costs nothing when the tool can just be called again. Memory files keep, word for word, whatever the agent chose to save, and they are the only one of the three that helps a new session.
- **Source:** Context engineering: memory, compaction, and tool clearing, https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools, compaction probe results and the analysis sections on clearing, compaction and memory. Published 20 March 2026, by Isabella He. Uses Sonnet 4.6. Quote: "may drop specific numbers or exact phrasing".
- **Kind:** Anthropic GitHub / cookbook (published on platform.claude.com)
- **Current?** Sonnet 4.6 era. Nothing newer contradicts the mechanism. The Fable 5.1 summary prompt (finding 10) addresses the same weakness.

#### 10. Anthropic's current recipe for a summary that lets work continue (closest thing to a hand-off checklist)
- **What it says:** For client-side compaction, the Fable 5.1 page gives a summarization prompt. The summary must keep:
  1. problems that came up and how they were handled;
  2. options raised, tried or set aside, and why;
  3. everything asked for, decided, ruled out or set as a preference or constraint, stated exactly;
  4. exactly where things stand;
  5. what is still open or promised;
  6. hard-to-rebuild details (names, numbers, dates, exact wording, links), kept exactly.

  It also says to keep the user's own words closely and condense Claude's own reasoning much more. The same page warns that compacting early to save cost can trade away intelligence, so experiment with later compaction points. It also asks for an append-only history: summarize by replacing the whole history with one summary message, not by editing turns in place.
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Tell the model what to preserve in compaction summaries" and "Keep the conversation history append-only". Live doc, undated (beta headers dated August 2026), read 31 October 2026. Quote: "Weight the two voices differently".
- **Kind:** Anthropic docs
- **Current?** Current: written for Fable 5.1 and Mythos 5.1.

#### 11. In Claude Code, early-chat instructions can be lost to compaction, and CLAUDE.md is reloaded from disk
- **What it says:** Claude Code clears old tool outputs first, then summarizes. Your requests and key code snippets are kept, but detailed instructions from early in the conversation may be lost, so persistent rules belong in CLAUDE.md. After compaction:
  - The project-root CLAUDE.md, auto memory, plan-mode plans and skill descriptions are re-injected from disk.
  - Invoked skill bodies come back capped at 5,000 tokens per skill (the start of the file is kept), with the oldest dropped first.
  - Up to five recently edited files are re-read. Files over 5,000 tokens come back only as a path.
  - Nested CLAUDE.md files and path-scoped rules are summarized away until a matching file triggers them again.

  A "Compact Instructions" section in CLAUDE.md, or `/compact <focus>`, steers what the summary keeps.
- **Source:** How Claude Code works, https://code.claude.com/docs/en/how-claude-code-works, "When context fills up". Live doc, undated, read 31 October 2026. Quote: "detailed instructions from early in the conversation may be lost". Also: Explore the context window, https://code.claude.com/docs/en/context-window, "What survives compaction" (live doc, mentions v2.1.304). Also: How Claude remembers your project, https://code.claude.com/docs/en/memory, "Instructions seem lost after `/compact`".
- **Kind:** Anthropic docs
- **Current?** Current.

#### 12. The tools for trimming context, and when each fits
- **What it says:**
  - `/clear` starts over, costs nothing, and is the recommended move between unrelated tasks.
  - `/compact <focus>` summarizes with a focus you choose. On a long session it is itself a big request.
  - `/rewind` can restore, or "Summarize from here / up to here", to compress a stale stretch while keeping the opening instructions.
  - `/btw` asks a side question without adding it to history.
  - `/rename` plus `claude --resume <name>` or `--continue` reopens the same session with its full history. Resuming is not a fresh start; forking copies the history.

  On the API, context editing clears old tool results (default trigger 100K tokens, keeping the last 3) or old thinking blocks. Anthropic recommends server-side compaction as the main strategy. Compaction suits long tasks, and it fits less well for tasks that need "precise recall of early conversation details".
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Keep cost and context down" and "Steer the session" (live doc). Checkpointing, https://code.claude.com/docs/en/checkpointing, "Rewind and summarize" (live doc). How Claude Code works, "Resume or fork sessions". Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing (live doc, beta `context-management-2025-06-27`), "When to use compaction" > "Less ideal use cases". All read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Some of these are terminal commands; whether the Claude app with a linked folder exposes them all is not stated on these pages.

### D. When Anthropic recommends a fresh session

#### 13. "After two failed corrections, start fresh" is still in the current docs, with its reasoning
- **What it says:** The tip box under "Steer the session" says to watch the first minute, press Esc when Claude drifts, and after two failed corrections run `/clear` and write a better prompt instead of a third. The reason: if you've corrected the same thing twice and it's still wrong, the conversation already holds two failed attempts that Claude keeps re-reading, so a third correction mostly adds to that. `/clear` plus one new prompt that folds in what you learned works better almost every time.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Steer the session". Live doc, undated, read 31 October 2026. Quote: "a third correction mostly adds to a conversation that already contains two failed attempts".
- **Kind:** Anthropic docs
- **Current?** Current (the page names Opus 5.5 and Fable 5.1). The old anthropic.com/engineering/claude-code-best-practices URL now redirects (302) to this page, so this is the replacement.

#### 14. A second "twice" signal: the same mistake twice means a rule is missing
- **What it says:** Anthropic's Help Center article "Give Claude context: CLAUDE.md and better prompts" (15 April 2026) says that when Claude gets something wrong twice, a rule is missing, and to add one line to CLAUDE.md. For a single slip, it says to say just what is wrong rather than rephrasing the whole request. The same article says long sessions collect noise: keep one task per conversation and `/clear` between tasks, because CLAUDE.md carries the lasting context. The Claude Code memory page likewise lists "Claude makes the same mistake a second time" as a reason to add to CLAUDE.md.
- **Source:** Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts, "How often to update it" and "6. One task per conversation; /clear between them". Dated 15 April 2026; for Claude Code. Quote: "When Claude gets something wrong twice — that is the signal a rule is missing." Also: https://code.claude.com/docs/en/memory, "When to add to CLAUDE.md" (live doc).
- **Kind:** Anthropic docs (support; Claude Code docs)
- **Current?** Dated April 2026, before Opus 5.5. Nothing newer contradicts it.

#### 15. Write a spec or plan file, then build from it in a fresh session
- **What it says:** "Brainstorm with Claude first" suggests having Claude interview you until it could write the spec, saving it to SPEC.md, and then starting a fresh session to build from it. That way the build starts with a clean context and a written definition of done, and the same file is what a reviewer checks against later.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Brainstorm with Claude first" and "Review against your spec". Live doc, read 31 October 2026. (One quote per page already used in finding 13.)
- **Kind:** Anthropic docs
- **Current?** Current.

#### 16. A fresh window can beat compaction when the state lives in files, but "start fresh" isn't a blanket rule
- **What it says:** For tasks spanning several context windows, the general prompting guide says that when a window is cleared, consider starting brand new rather than compacting, because the latest models are very good at rebuilding state from the local filesystem. It says to be prescriptive about how the new window starts, for example: review progress.txt, tests.json and the git log, then run a basic check before new work. Other first-party pages pull the other way:
  - The harness-design post dropped context resets once Opus 4.5 removed the early-wrap-up behavior, and ran one continuous session with automatic compaction (finding 21).
  - The Fable 5.1 page warns against compacting early to save cost (finding 10).
  - Best practices notes that if you don't need the history at all, a fresh session costs less.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Long-horizon reasoning and state tracking > Workflows across multiple context windows". Live doc, undated; covers models from Haiku 4.5 to Fable 5.1. Read 31 October 2026. (Quote for this page is in finding 24; a second, from this section, is in the "Re-checked 18 November 2026" line below.)
- **Kind:** Anthropic docs
- **Current?** The page lists current models, but this section reads as Claude 4.5-era agentic-coding advice. No newer page replaces it.
- **Re-checked 18 November 2026 (raw page text):** exact words: "Claude’s latest models are extremely effective at discovering state from the local filesystem." It sits in item 4, "Choose between starting fresh and compacting", after "When a context window is cleared, consider starting with a brand new context window rather than using compaction." and before "In some cases, you might want to take advantage of this over compaction." The page's opening now lists models up to Claude Fable 5.2 and Mythos 5.2 (this finding's Source line says "Haiku 4.5 to Fable 5.1").

#### 17. What a good hand-off contains, according to Anthropic's long-running-agent work
- **What it says:** Compaction alone wasn't enough. The next session had to guess what had happened, agents tried to do too much at once, and some saw existing progress and declared the job done. What worked:
  - An initializer session that writes a feature list (JSON, each item with test steps and a pass/fail field, all failing at the start), a progress log, a startup script and a first git commit.
  - Every later session runs pwd, reads the progress log and git log, picks the top unfinished item, and runs a basic end-to-end check before new work.
  - Each session works on one feature, commits, updates the log, and leaves a clean state.

  The model was less likely to wrongly edit or overwrite JSON than Markdown. Agents could change only the pass field, and editing or removing tests was called unacceptable. The memory-tool docs restate this pattern: set the files up on purpose at the start, read them first each session, update the log before ending, and mark an item complete only after end-to-end verification.
- **Source:** Effective harnesses for long-running agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents, sections on the initializer agent, feature list, "Getting up to speed" and failure modes. Published 26 November 2025, by Justin Young; page metadata shows modified 18 October 2026. Uses Opus 4.5. Quote: "compaction isn't sufficient". Also: Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool, "Multisession software development pattern" (live doc). Quote: "Mark a feature complete only after end-to-end verification confirms it works".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** Written for Opus 4.5. The live context-windows and memory-tool pages still point to it, and I found no replacement.

#### 18. When a session ends idle, the summary-versus-fresh choice is also a cost choice
- **What it says:** On the one-hour cache (subscriptions), a session past about 200K tokens that sits idle is compacted shortly before the cache expires, so after a break you continue from a summary. Best practices notes that a fresh session costs less if you don't need the history. Anthropic's Opus 5.5 cost post advises compacting before you step away rather than after, and picking the model at the start of a session rather than switching midway.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, note under "Keep cost and context down" (live doc). Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind., https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context, 24 September 2026, by Michael Segner. Quote: "Compact before you step away rather than after".
- **Kind:** Anthropic docs; Anthropic news (claude.com blog)
- **Current?** Current (Opus 5.5).

#### 19. Anthropic's general-user advice: open a new chat when a conversation has gone off track
- **What it says:** Claude 101 treats first drafts as starting points and asks for specific feedback. It also says that if a conversation has gone off track, it is sometimes faster to open a new chat with a clearer prompt than to steer it back.
- **Source:** Getting better results, Claude 101, https://academy.claude.com/courses/claude-101/getting-better-results, "iteration mindset" section. Undated (© 2026), no model named, read 31 October 2026. Quote: "open a new chat with a clearer prompt".
- **Kind:** Anthropic docs (Claude Academy)
- **Current?** Undated and model-agnostic.

### E. Context awareness and stopping early

#### 20. Opus 5.5 and Fable don't get Anthropic's built-in context countdown
- **What it says:** Context awareness, where the API injects the total budget and a token-usage note (used, total, remaining) after each tool call, is listed only for Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5. Opus 4.7 and later Opus models, Sonnet 5.5, Fable 5 and 5.1, Mythos 5 and 5.1, and Haiku 5.5 don't receive these tags. On those models the API offers task budgets (beta) instead. Task budgets give the model a running countdown so it paces itself and wraps up gracefully. A budget that is too small can cause refusal-like behavior, aggressive scope cuts or early stops. Task budgets aren't supported in Claude Code or Cowork. The general guide's older advice: on context-aware models in a harness that compacts, tell Claude so, or it may try to wrap up its work as it nears the limit (it gives a sample prompt telling Claude not to stop tasks early).
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows, "Context awareness" (live doc). Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets (live doc, beta `task-budgets-2026-03-13`), callout "Task budgets are advisory, not enforced". Quote: "A budget that is too small for the task can cause refusal-like behavior." Prompting best practices, "Context awareness and multiwindow workflows" (live doc). All read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The general guide's wrap-up advice is tied to the Sonnet 4.5/4.6/5 and Haiku 4.5 family. **24 December 2026:** out of date on which models. The page now names only Sonnet 4.5 and Haiku 4.5; Sonnet 5 and Sonnet 4.6 are no longer listed (finding 27). What it says of Opus 5.5 and Fable still holds.

#### 21. "Context anxiety": some models wrap up early near a perceived limit; Opus 4.5 largely fixed it
- **What it says:** Sonnet 4.5 showed "context anxiety" strongly: it began wrapping up work early as it neared what it believed was its context limit. Compaction didn't cure this, because the agent kept its history, so the author used full context resets with a structured hand-off. Resets add orchestration, tokens and latency. With Opus 4.5 the behavior largely disappeared, resets were dropped, and the build ran as one continuous session with automatic compaction. The post also says models tend to lose coherence on long tasks as the window fills.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, context management section. Published 24 March 2026, by Prithvi Rajasekaran. Quote: "Opus 4.5 largely removed that behavior on its own".
- **Kind:** Anthropic engineering post
- **Current?** Opus 4.5/4.6 era. Finding 22 shows a milder form reappearing in Fable 5.

#### 22. Fable 5 may suggest a new session or a hand-off because of context concern; Anthropic says to discourage it
- **What it says:** In very long sessions, Fable 5 can occasionally suggest a new session, offer to summarize and hand off, or trim its own work. This is most often triggered when the harness shows a remaining-token countdown. Anthropic advises not showing context-budget counts, and gives a reassurance line if counts must be shown. Fable 5 can also end a turn deep in a long session with a plan but no action. The Fable 5.1 page's prompt for unattended work tells the model not to stop because the context or session is long.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Rare cases of context-budget concern" and "Rare cases of early stopping". Live doc, undated, read 31 October 2026. Quote: "Avoid surfacing explicit context-budget counts where possible." Also: Prompting Claude Fable 5.1, "Finish the whole task" (live doc). That prompt is aimed at complex asynchronous workloads where the user isn't watching.
- **Kind:** Anthropic docs
- **Current?** Fable 5 page, one version back. The behavior is documented only on the Fable 5 page. The Fable 5.1 page has only one line in its unattended-work prompt telling the model not to stop because the context or session is long, and it doesn't say whether 5.1 still shows the tendency.

### F. Revisiting or anchoring on earlier answers

#### 23. Opus 5.5 sometimes re-examines earlier answers (documented; whether it bears on anchoring is my inference)
- **What it says:** In multi-turn chat, Opus 5.5 sometimes goes back over an earlier answer while thinking about a new message, which adds thinking time and latency. Anthropic offers a two-sentence instruction to treat earlier answers as settled; in its testing this cut follow-up thinking without hurting quality. It says to leave the instruction out in long analyses, or anywhere a later step can reveal an earlier mistake, because it may make the model less likely to flag an earlier error on its own. The Opus 5 page similarly says Opus 5 narrates corrections of its earlier statements more than prior models. The Fable 5 page's planning prompt tells the model not to re-derive established facts or re-litigate a decision the user has already made.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Thinking instructions in chat system prompts". Live doc, undated (beta headers dated August 2026), read 31 October 2026. Quote: "Once you have answered something, treat that answer as done." Also: Prompting Claude Fable 5, "Longer turns by default" (live doc).
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5).

#### 24. Long documents first, question last, and quote the relevant parts before the task (still current)
- **What it says:** For inputs of 20K+ tokens, put long documents near the top, above the query, instructions and examples. Wrap each document in `<document>` tags with `<source>` and `<document_content>`. For long-document tasks, ask Claude to quote the relevant parts first, which helps it focus and ignore the rest. Examples strongly steer format, tone and structure, so they should vary enough that Claude doesn't pick up unintended patterns. The style of the prompt can also influence the style of the reply.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Long context prompting", "Use examples effectively" and "Control the format of responses". Live doc, undated, read 31 October 2026. Quote: "Queries at the end can improve response quality by up to 30 percent".
- **Kind:** Anthropic docs
- **Current?** The live page lists current models. The underlying experiment is old: Anthropic's 23 September 2023 test on Claude Instant 1.2 found that pulling quotes into a scratchpad helped in every head-to-head comparison, and that instructions at the end matter (https://www.anthropic.com/news/prompting-long-context, quote: "Pulling relevant quotes into the scratchpad is helpful in all head-to-head comparisons."). A November 2025 claude.com article says the old "lost-in-the-middle" problem has eased in newer models, but splitting big tasks into focused chunks still helps (https://claude.com/resources/articles/best-practices-for-prompt-engineering, 10 November 2025). I found no newer page that drops the advice.

#### 25. Subagents start fresh unless forked; a fork inherits the whole conversation
- **What it says:** A subagent works in its own context window and starts fresh, unless it's a fork, which starts with a copy of the conversation so far. Either way, only a summary comes back. The main conversation's auto memory isn't loaded into non-fork subagents. A fresh reviewer helps because it hasn't seen your reasoning, and `/code-review` runs in a subagent that never saw your conversation.
- **Source:** How Claude Code works, https://code.claude.com/docs/en/how-claude-code-works, "Manage context with skills and subagents" (live doc). How Claude remembers your project, https://code.claude.com/docs/en/memory, "How it works" under auto memory (live doc). Best practices, "Give Claude a check to run". Read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

### G. Added 16 November 2026

#### 26. Keep what loads on every run lean, load an index rather than every note, and save what must last to memory along the way (13 November 2026)
- **What it says:** An agent that works across many separate runs loads its system prompt, tool definitions and memory files before doing any work; that start-up overhead is paid on every run, so keep it lean (and use prompt caching to cut its cost). As a rule of thumb, memory should hold only what the agent can't look up again; for anything kept in another system, save a pointer. User instructions go in their own file, loaded at the start of every run. For the user's notes, once they grow into several files, exact words: "only an index is loaded at the start of each run", and the agent pulls in a file when it needs the detail. Each ongoing task keeps a progress file of what's done and what's left. When a session gets too long, compacting it and starting a new one both lose detail, so anything that must last is saved to memory along the way.
- **Source:** Building always-on agents, https://claude.com/resources/articles/building-always-on-agents, "Memory" and "Inside the context window". Published 13 November 2026, by William Hu. Read 16 November 2026 with the built-in browser's page text; quotes checked against the live page.
- **Kind:** Anthropic (claude.com) article
- **Current?** Names Opus 5.5 and Opus 5 only for a cost comparison; the memory and context advice isn't tied to a model. Written for agents built on the Claude Platform, not for chats in the app; it doesn't mention subagents or how to write instructions. It agrees with findings 9, 16 and 17 and with `Files, memory and organization.md`.

### H. Added 24 December 2026

#### 27. Only two older models are told how much room is left; Opus 5.6 is not
- **What it says:** "Only Claude Sonnet 4.5 and Claude Haiku 4.5 have context awareness": the API tells those two their total room and what remains after each tool call. No other model gets this. To give another model a budget it can see, the page points to task budgets (API, beta, some models).
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows, "Context awareness". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Replaces the list of models in finding 20, which also named Sonnet 5 and Sonnet 4.6. The page also says Sonnet 4.5 is retired on Anthropic's own platforms.

#### 28. On long coding tasks Opus 5.6 ran out of room more than 5.5, and did best once shown how much was left
- **What it says:** The test (ProgramBench, 166 tasks, one window of 1M tokens) gave no sign of how much room remained. Opus 5.6 scored 78.6%, Opus 5.5 91.2%, Fable 5.2 85.6%, Sonnet 5.5 79.7%. It ran out before handing in on 52% of tasks (Opus 5.5 39%, Fable 5.2 68%). When the remaining tokens were shown after each step, Opus 5.6 scored 95.4%, above Opus 5.5 (91.1%) and Fable 5.2 (91.6%).
- **Source:** System card, Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 8.10.1. 21 December 2026, read 24 December 2026.
- **Kind:** Anthropic system card
- **Current?** Yes. New: the first long-run scores here for these models. Coding only, not writing or reading files.

## Changes since the 30 October notes

- **Confirmed, with fuller reasoning:** "Restart rather than correct a third time" is still on the live best-practices page, word for word, under "Steer the session". The reasoning is that the two failed attempts stay in context for Claude to keep re-reading. The fix is `/clear` plus one new prompt that folds in what was learned (finding 13).
- **Confirmed:** "More is not better / context rot" is still on the live context-windows page. New supporting evidence: an Anthropic-authored May 2026 paper measured Opus 4.6 recall falling from 99.7% to 69% between 100K and 800K tokens on a monitoring task, worst for items in the middle (finding 3).
- **Context added to "Prefer a fresh window":** The quoted line comes from a multi-window agentic-coding section and depends on good state files plus a prescriptive start-up routine. Other current first-party pages favor later compaction (Fable 5.1), or dropped resets once the model allowed it (harness design, Opus 4.5) (findings 10, 16, 21). So it isn't a general rule that fresh beats compaction.
- **Partly unsupported as worded:** the common claim that Anthropic finds "long chats lock onto early attempts." The first-party support I found is narrower:
  - The two-failed-corrections passage (finding 13).
  - The Claude 101 advice to open a new chat when a conversation has gone off track (finding 19).
  - The statement that compaction can lose early instructions (finding 11).

  No first-party page says long chats in general anchor on early drafts, The Opus 5.5 page documents that the model sometimes re-examines earlier answers (finding 23). Reading that as the opposite of locking on is my inference; the page doesn't test anchoring.
- **New:** The 30 October notes don't cover context awareness. Opus 5.5 and Fable 5.1 get no injected context countdown (finding 20). Fable 5 may suggest a new session or a hand-off because of context concern, and Anthropic advises discouraging that (finding 22).
- **New:** What compaction loses: exact wording and obscure details (finding 9). Also Anthropic's six-item list for a summary that lets work continue, including keeping the user's words exactly (finding 10).
- **New:** The context window is no longer described as the main constraint. `/clear` between tasks is kept for focus and cost (finding 6).
- **Confirmed:** "Long documents first, question last, quote first" is still on the live prompting page (finding 24). Its main evidence is a 2023 Claude Instant study.

## Where sources disagree

- **How much long context still hurts.** The context-windows doc, the compaction doc ("response quality degrades as a conversation grows"), the context-engineering post and the May 2026 monitor paper all describe real degradation (findings 1 to 3). Against them: the Opus 5 prompting page says reasoning and instruction following "stay consistent throughout the window," and the March 2026 1M-GA post says Opus 4.6 and Sonnet 4.6 keep accuracy across 1M (finding 5). A likely reconciliation, which is my inference and not stated by Anthropic: the vendor claims concern retrieval and instruction following on benchmarks, while the paper measures catching a subtle item buried deep in a long, noisy transcript.
- **Fresh window or compaction.** Prompting best practices says consider a brand-new window over compaction when state lives in files (finding 16). Harness design dropped resets for continuous compaction once Opus 4.5 stopped wrapping up early (finding 21). Fable 5.1 warns that compacting early can cost intelligence (finding 10). Best practices says a fresh session costs less when the history isn't needed (finding 18). The pages agree on one thing: a fresh start depends on written state that is good enough to rebuild from.
- **Do failed attempts in context help or hurt?** Best practices says two failed corrections clog the conversation (finding 13). Anthropic's robotics research found that Opus 4.5 and 4.6 benefit much more from iteration than older models, with objective feedback each try. That this happens through failed attempts kept in context is my inference (finding 4). The settings differ (subjective corrections in a chat versus scored retries), so these may not conflict.
- **What to do after the same mistake twice.** Best practices says `/clear` and write a better prompt (finding 13). The Help Center article "Give Claude context: CLAUDE.md and better prompts" (15 April 2026) and the Claude Code memory page say it signals a missing rule to add to CLAUDE.md (finding 14). These fit together as within-chat and across-chat fixes, but they are different responses to the same signal.
- **Revisiting earlier answers.** Opus 5.5 sometimes re-examines earlier answers, and Anthropic offers a line to settle them, with the caveat that it may hide earlier mistakes (finding 23). The Fable 5 page tells the model not to re-litigate decisions the user has made. Neither page talks about anchoring on earlier drafts.

## What first-party sources don't cover

- **Anchoring on earlier drafts in writing.** Nothing first-party says a long chat makes Claude cling to an early draft, or that earlier drafts in context steer new ones. The closest is the general point that examples strongly steer output (finding 24). Searches tried: Anthropic sites for "failed attempts" + context + fresh session; "writing drafts iterate new conversation earlier drafts"; reads of the Opus 5.5, Opus 5, Fable 5, Fable 5.1 and general prompting pages, the harness-design post and the Opus 5.5 cost post.
- **Long-context scores for Opus 5.5 or Fable 5.1.** The Opus 5.5 system card (22 September 2026, https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf) lists "8.10 Long context" (p. 183) in its contents, but the fetched text cut off before that section. I couldn't read it, so I don't know its contents. The Opus 5.5 announcement and the Opus 5.5 "what's new" page make no long-context quality claims. **24 December 2026:** the Opus 5.6 card gives scores for Opus 5.5, 5.6 and Fable 5.2 on one long coding test (finding 28). Still nothing on writing.
- **A threshold for "long."** No first-party page gives a token count or turn count at which quality drops enough to restart. Context rot is described as gradual (finding 2).
- **What the Claude app harness tells the model about context.** The API docs say Opus 5.5 and Fable 5.1 get no injected budget. Whether the Claude desktop app or Cowork with a linked folder shows the model any context count is not stated on any page I read. Also not stated: which Claude Code commands (`/clear`, `/compact`, `/rewind`, `/btw`) are available in that app.
- **A first-party hand-off template for non-coding work.** The nearest are the Fable 5.1 compaction-summary list (finding 10) and the coding-agent progress-file pattern (finding 17). I found no first-party `/handoff` feature or template. An anthropics/claude-code GitHub issue (#54254) requests a `/handover` command, but it is a user's feature request with no staff reply visible, so it isn't guidance.
- **Whether the "two failed corrections" advice was tested.** The page says the restart works better almost every time but cites no data.

## Sources

- Building always-on agents, https://claude.com/resources/articles/building-always-on-agents (13 November 2026, William Hu; read 16 November 2026, built-in browser page text).
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 31 October 2026. (The old anthropic.com/engineering/claude-code-best-practices URL redirects here.)
- Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows. Live doc, read 31 October 2026. Read again 24 December 2026 (finding 27).
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc, read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 31 October 2026.
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc, read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc, read 31 October 2026.
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc, read 31 October 2026.
- What's new in Claude Opus 5.5, https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5. Live doc, read 31 October 2026.
- Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction. Live doc, read 31 October 2026.
- Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing. Live doc, read 31 October 2026.
- Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool. Live doc, read 31 October 2026.
- Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets. Live doc, read 31 October 2026.
- Explore the context window, https://code.claude.com/docs/en/context-window. Live doc, read 31 October 2026.
- How Claude Code works, https://code.claude.com/docs/en/how-claude-code-works. Live doc, read 31 October 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, read 31 October 2026.
- Checkpointing, https://code.claude.com/docs/en/checkpointing. Live doc, read 31 October 2026.
- Model configuration, https://code.claude.com/docs/en/model-config. Live doc, read 31 October 2026 (only partly read: the fetch was truncated at 100K characters; used only for the auto-compact window and 1M availability).
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025, read 31 October 2026.
- Effective harnesses for long-running agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents. 26 November 2025 (metadata modified 18 October 2026), read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps. 24 March 2026, read 31 October 2026.
- Context engineering: memory, compaction, and tool clearing (cookbook), https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools. 20 March 2026, read 31 October 2026 (last ~6K characters not read).
- 1M context is now generally available for Opus 4.6 and Sonnet 4.6, https://claude.com/blog/1m-context-ga. 13 March 2026, read 31 October 2026.
- Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind., https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context. 24 September 2026, read 31 October 2026.
- Introducing Claude Opus 5.5, https://www.anthropic.com/claude-opus-5-5. 22 September 2026, read 31 October 2026 (no long-context claims found).
- System Card: Claude Opus 5.5, https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf. 22 September 2026. Long-context section not reachable in the fetched text.
- System card: Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card. 21 December 2026, section 8.10.1 read 24 December 2026 (finding 28).
- How Claude performs on robotics tasks, https://www.anthropic.com/research/claude-plays-robotics. 9 July 2026 (modified 23 October 2026), read 31 October 2026.
- Classifier Context Rot: Monitor Performance Degrades with Context Length, https://arxiv.org/abs/2605.12366 and https://arxiv.org/html/2605.12366. 12 May 2026, read 31 October 2026.
- Prompt engineering for Claude's long context window, https://www.anthropic.com/news/prompting-long-context. 23 September 2023, read 31 October 2026.
- How large is the context window on paid Claude plans?, https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans. "Updated today", read 31 October 2026.
- How do usage and length limits work?, https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work. "Updated today", read 31 October 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts. 15 April 2026, read 31 October 2026.
- Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated, read 31 October 2026.
- Prompt engineering best practices for 2026, https://claude.com/resources/articles/best-practices-for-prompt-engineering. 10 November 2025, read 31 October 2026.
