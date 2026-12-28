# Re-check of the 30 October notes against their source pages

This re-checks every point in `Anthropic notes (30 October 2026).md` against its cited page as it reads today, and says whether a newer page exists for today's models (Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.1).

Checked 31 October 2026 by a helper.

**Summary count (34 web points, sub-points counted separately):**
- Confirmed: 34
- Wording differs: 0 (three small formatting or truncation notes, given under their points)
- Not found on page: 0
- Misattributed: 0
- Page unreachable: 0
- Non-web claims checked for labelling: 2 (both correctly labelled; see "the local test" under Helpers, and the attribution note under Thoroughness)

**How the check was done.** Every page was fetched today with WebFetch. For three pages (the Claude Code memory page, best practices page and features overview), WebFetch returned the page's full text, and each quote was searched for in that text. For the other pages, WebFetch's reader returned the exact sentences that contain each quote, with their section headings. Those are quoted sentences, not summaries, but they were not checked by searching the raw page text myself, so they are slightly less certain. Raw downloads with curl were not possible (that needed approval nobody gave).

**Is the page current?** The Claude Code docs, the prompting best practices page, the context windows page and the develop-tests page all name Opus 5.5 and Fable 5.1, so they are written for today's models. The Opus 5 and Fable 5 prompting pages each now have a newer page (Opus 5.5, Fable 5.1); those are compared below. The engineering posts are dated and were written for Claude 4.x models.

## Instruction files and rules

### Keep CLAUDE.md short
- **Source:** https://code.claude.com/docs/en/memory, section "Write effective instructions" (both quotes, in the "Size" and "Consistency" bullets).
- **Status:** Confirmed (searched in full page text).
- **Current?** Yes. Live doc for current Claude Code. The same 200-line advice is repeated on the features overview ("Rule of thumb: Keep CLAUDE.md under 200 lines"). New since the notes: the memory page now points to a `/doctor prompt-audit` command for finding conflicting instructions. That doesn't change the point.

### Every line costs attention
- **Source:** https://code.claude.com/docs/en/best-practices. First quote is in "Keep CLAUDE.md short"; the "write down only…" quote is a callout under "Tell Claude what it can't see".
- **Status:** Confirmed (searched in full page text). The page italicises *every*, as the notes do.
- **Current?** Yes. The page names Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1 under "Change the model and effort".

### No emphasis words
- **Source:** best practices, section "What you can stop doing" (table row).
- **Status:** Confirmed. The row reads "Add IMPORTANT or ALL CAPS to instructions Claude keeps missing"; the notes quote its start. The second quote is in that row's "Why it's gone" text, which begins "Current ones follow…" (the notes paraphrase "Current models" outside the quotation marks, which is fine).
- **Current?** Yes.

### Rules are guidelines
- **Source:** best practices. The quote is a callout under "Enforce the rules that can't have exceptions". The "keep that set small" point is under "Choose who a rule applies to".
- **Status:** Confirmed. The page's list is "a hook, a deny rule, or a managed setting" (the notes say "settings, hooks or permissions", a fair paraphrase). The small-set line reads "keep the enforced set small."
- **Current?** Yes.

### When to add a rule
- **Source:** memory page, section "When to add to CLAUDE.md"; features overview (https://code.claude.com/docs/en/features-overview), section "Build your setup over time".
- **Status:** Confirmed. The memory page has the exact bullet "Claude makes the same mistake a second time" and, in the same section, says a multi-step procedure or something that matters for only one part of the codebase belongs in a skill or a path-scoped rule. The features overview gives the same triggers in a table (a convention got wrong twice goes in CLAUDE.md; a playbook pasted a third time becomes a skill).
- **Current?** Yes.

### Give the reason
- **Source:** https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, section "Add context to improve performance".
- **Status:** Confirmed (both fragments are in full sentences there).
- **Current?** Yes. The page says it covers Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5 and Haiku 5.5, among others.

### Skills
- **Source:** https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. "Default assumption" is under "Core principles > Concise is key"; specificity vs fragility is under "Set appropriate degrees of freedom"; evaluations first is under "Evaluation and iteration > Build evaluations first".
- **Status:** Confirmed. The quote is exact. The other two are paraphrases in the notes (not in quotation marks) and match the page; the page writes "Create evaluations BEFORE writing extensive documentation."
- **Current?** Live doc, undated; it names no model generation (only generic Haiku, Sonnet, Opus). One search found no newer first-party skill-authoring page. Mark as "model generation not stated; nothing newer found".

#### Sub-point: Fable 5 page, skills too prescriptive
- **Source:** https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Recommended scaffolding changes", bullet "Refactor existing prompts and skills".
- **Status:** Confirmed.
- **Current?** A newer page exists: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. It does not repeat this line. It says existing Fable 5 prompts "should perform well on Claude Fable 5.1 without changes". Its nearest advice is narrower: remove old lines that suppress progress updates, and remove anti-formatting rules.

## Context

### More is not better
- **Source:** https://platform.claude.com/docs/en/build-with-claude/context-windows, section "How the context window works".
- **Status:** Confirmed (the page italicises *context rot*).
- **Current?** Yes. Lists Opus 5.5, Fable 5.1 and the other current models as 1M-token models. See the note at the end about the best practices page saying running out of context is now rare.

### Use the smallest set that matters
- **Source:** https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Both quotes and "We do not recommend this." are in "The anatomy of effective context". Just-in-time retrieval is under "Context retrieval and agentic search"; condensed helper results are under "Sub-agent architectures".
- **Status:** Confirmed. The retrieval and condensed-results parts are paraphrases and match (the page says subagents return "a condensed, distilled summary").
- **Current?** Published 29 September 2025; the only model it names is Sonnet 4.5. Written for Claude 4.5-era models. Nothing newer replaces it directly, but see the note at the end on the best practices page's "What you can stop doing".

### Long documents
- **Source:** prompting best practices, section "Long context prompting".
- **Status:** Confirmed. The quote is exact (in the "Ground responses in quotes" item). "Documents first, question last" is the notes' paraphrase; the page says to put long documents near the top, above the query.
- **Current?** Yes.

## Thoroughness and verification

### Stop asking for double-checks
- **Source:** https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, section "Task scope and over-verification".
- **Status:** Confirmed.
- **Current?** Written for Opus 5. A newer page exists for Opus 5.5 (see the sub-point).

#### Sub-point: the Opus 5.5 page
- **Source:** https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, intro.
- **Status:** Confirmed. The page says existing Opus 5 prompts should work without changes and that the Opus 5 patterns "remain a reasonable starting point." It indeed does not repeat the over-verification advice.
- **Current?** Yes, this is the current Opus page.

### "Be thorough" is just words
- **Source:** best practices, section "Write a specific prompt" (also repeated in the "What you can stop doing" table).
- **Status:** Confirmed. The sentence starts "Phrases like `think step by step`…"; the notes quote from the backticked words on.
- **Current?** Yes.

### "Keep going" lines backfire
- **Source:** best practices, "What you can stop doing", row "Tell Claude to keep going, loop until done, don't be lazy".
- **Status:** Confirmed.
- **Non-web note:** The notes' line "attribution corrected 30 October 2026" is a local note, not a web claim. It is accurate: on the page, "keep going" and "be thorough" are separate rows.
- **Current?** Yes.

### General guidance can beat a script
- **Source:** prompting best practices, section "Leverage thinking and interleaved thinking capabilities", bullet "Prefer general instructions over prescriptive steps".
- **Status:** Confirmed (the page uses curly quotes around think thoroughly).
- **Current?** Yes.

## Fable 5

Source for all three: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.

### Fresh verifier helpers beat self-critique
- **Section:** "Recommended scaffolding changes", bullet "Make self-verification explicit in long-run prompts".
- **Status:** Confirmed.
- **Current?** The Fable 5.1 page does not repeat it, and says nothing about verifier helpers or self-critique. It carries Fable 5 prompts over unchanged.

### Skills for prior models too prescriptive
- **Section:** "Recommended scaffolding changes", bullet "Refactor existing prompts and skills".
- **Status:** Confirmed. (Same line as the sub-point under "Skills" above.)
- **Current?** Not repeated on the Fable 5.1 page.

### Readable beats concise
- **Section:** First quote is in "Strong instruction following"; second in "Readability when communicating with the user".
- **Status:** Confirmed, with one point of context: both lines sit inside example prompt text (code blocks the page suggests pasting into a system prompt), not in the page's own explanatory prose. The notes present them as page statements.
- **Current?** The Fable 5.1 page doesn't repeat them ("short and clear" isn't on it). It adds two related points under "Writing density" and "Formatting in chat": Fable 5.1's prose can be denser than Fable 5's (longer sentences, fewer paragraph breaks), and it uses less bold and fewer headers and lists than earlier models.

## Judging work

### Self-review is lenient; separate the judge; a separate judge is still lenient
- **Source:** https://www.anthropic.com/engineering/harness-design-long-running-apps. The first two quotes are in "Why naive implementations fall short"; the "poor QA agent" quotes are in "Running the harness".
- **Status:** Confirmed. Truncation note: the "strong lever" sentence goes on: "…a strong lever to address this issue." The notes end it with a full stop.
- **Current?** Published 24 March 2026. Written for Sonnet 4.5, Opus 4.5 and Opus 4.6. No newer replacement looked for beyond the pages cited.

#### Sub-point: what helped
- **Status:** Confirmed as a paraphrase. The page describes calibrating the judge with few-shot examples and detailed score breakdowns ("Frontend design"), and a tuning loop of reading the judge's logs for cases where its judgment diverged from the author's ("Running the harness").

#### Sub-point: strip parts as models improve
- **Section:** "Iterating on the harness".
- **Status:** Confirmed.
- **Context:** The post's own examples: context resets were dropped with Opus 4.5, and sprint breakdown and per-sprint judging were dropped with Opus 4.6.

### Use another model to grade
- **Source:** https://platform.claude.com/docs/en/test-and-evaluate/develop-tests. The quote is a code comment repeated in three examples under "Example evals". Rubrics and grader thinking are under "Tips for LLM-based grading".
- **Status:** Confirmed. Note that the quote is a code comment in sample code, not body text.
- **Current?** Yes; the sample code uses `claude-opus-5-5`.

### A fresh reviewer helps; plain delegation doesn't
- **Source:** best practices. "Fresh reviewer" is in the "What you can stop doing" row "Delegate to a subagent for a better answer". "Second session" is under "Run sessions in parallel". "Always find *something*" is a callout under "Review against your spec".
- **Status:** Confirmed (all three).
- **Current?** Yes.

### Report everything, filter later
- **Source:** Opus 5 page, section "Capability improvements" (code review and bug-finding bullet).
- **Status:** Confirmed. The page's example also includes "be conservative" beside "only report high-severity issues".
- **Current?** Written for Opus 5. The Opus 5.5 page doesn't repeat it. It says early testers found Opus 5.5 code review caught more bugs than Opus 5, with fewer false alarms. Its general "Opus 5 patterns remain a reasonable starting point" still covers it.

### Evals
- **Source:** https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents. The first quote is in "Step 0. Start early"; the second in "Step 5: Design graders thoughtfully".
- **Status:** Confirmed. Both fragments are inside longer sentences ("In reality, 20-50 simple tasks…"; "…it's often better to grade what the agent produced, not the path it took").
- **Current?** Published 9 January 2026. Names only Opus 4.5. Written for Claude 4.5-era models; no newer replacement looked for.

## Helpers (subagents)

### What a helper sees
- **Source:** https://code.claude.com/docs/en/sub-agents (the "fresh, isolated context" passage, and "what loads at startup").
- **Status:** Confirmed. The page says each subagent "doesn't see your conversation history"; a fork is the exception. Other subagents load the CLAUDE.md files, and the built-in Explore and Plan agents skip them.
- **Current?** Yes; the examples use `claude-opus-5-5`. New since the notes: the page and the features overview now describe an `omitClaudeMd` setting that starts a custom subagent without the user, project and local CLAUDE.md files. The page also says Explore uses the `opus` alias on some providers.

#### Sub-point: the local test of 30 October 2026
- **Labelled as a local test?** Yes. The line says it was a local test on 30 October 2026, and it is set apart from the web claim. Not re-tested.

### Cost
- **Source:** https://www.anthropic.com/engineering/multi-agent-research-system. "15×" is in "Benefits of a multi-agent system"; the four needs are in "Prompt engineering and evaluations for research agents", principle 2.
- **Status:** Confirmed.
- **Current?** Published 13 June 2025. Written for Claude Opus 4 (lead) and Sonnet 4 (helpers). The 15× figure is a Claude 4-era measurement; nothing newer found with a new figure (none looked for beyond the cited pages).

### Not smarter, just fresher
- **Source:** best practices, section "Know what subagents cost".
- **Status:** Confirmed. The sentence before the quote says "the same model (or a smaller one) on the same task."
- **Current?** Yes.

## Long chats

### Restart rather than correct a third time
- **Source:** best practices, section "Steer the session" (a callout, and the `/clear` bullet).
- **Status:** Confirmed (both quotes).
- **Current?** Yes.

### Start from a written plan
- **Source:** best practices, section "Brainstorm with Claude first".
- **Status:** Confirmed. Formatting only: the page puts SPEC.md in backticks, and the sentence goes on ("…so the build begins with a clean context…").
- **Current?** Yes.

### Prefer a fresh window
- **Source:** prompting best practices, section "Workflows across multiple context windows", item "Choose between starting fresh and compacting".
- **Status:** Confirmed (full sentence begins "When a context window is cleared, consider…").
- **Current?** Yes.

## Replies to the user

### Ask for short replies explicitly
- **Source:** Opus 5 page. Length quotes are in "Response length and verbosity"; the positive-examples quote is in "User-facing progress updates".
- **Status:** Confirmed (all three).
- **Current?** Written for Opus 5. The Opus 5.5 page has no response-length or positive-examples guidance. It says Opus 5.5's reports say plainly what it did, what it found and what it needs, and suggests stating in the system prompt how often you want updates. The Fable 5.1 page adds that Fable 5.1's prose can be denser.

### Cap only the final reply
- **Source:** https://www.anthropic.com/engineering/april-23-postmortem (page title "An update on recent Claude Code quality reports"), section "A system prompt change to reduce verbosity".
- **Status:** Confirmed. The full item reads that, combined with other prompt changes, the line "hurt coding quality and was reverted on April 20."
- **Current?** Published 23 April 2026; a dated incident report. The "brevity rules belong on the final reply" conclusion is the notes' inference, not the page's wording.

## Points whose meaning changed for current models

None of the quotes has been removed or reworded on its own page. But for these points, the newer page for today's model doesn't repeat the advice, so its support for current models is narrower than the notes suggest:

1. **Stop asking for double-checks (Opus 5).** Not repeated on the Opus 5.5 page; it stands only through "Opus 5 patterns remain a reasonable starting point." For Fable, the picture differs: the Fable 5 page puts its verifier advice under "Make self-verification explicit in long-run prompts", and the Fable 5.1 page says that in some low-effort search cases "a prompt nudge toward verification helps." So "remove verification instructions" is Opus-specific guidance, not general guidance.
2. **Report everything, filter later (Opus 5).** Not repeated for Opus 5.5, which is described as having fewer false alarms in code review. Covered only by the general carry-over line.
3. **Ask for short replies explicitly (Opus 5).** The Opus 5.5 page has no length guidance and describes plainer reports by default. The Fable 5.1 page warns of denser prose (longer sentences, fewer paragraph breaks) and less formatting than earlier models.
4. **Fable 5 points (verifier helpers, prescriptive skills, readable over concise).** None is repeated on the Fable 5.1 page, which says Fable 5 prompts carry over unchanged. The readability lines are example prompt text, not the page's own claims.
5. **Context points (context rot, smallest set).** Still stated on the current context windows page. But today's best practices page, under "What you can stop doing", says most current models have a 1M-token window and running out is rare. It also lists "Use subagents to protect your context window" as outdated (subagents are still useful for parallel work and independent review). The quality concern (context rot) stands; the running-out concern has faded.
6. **Engineering posts (harness design, evals, multi-agent, context engineering).** All four were written for Claude 4 to 4.6 models (dated June 2025 to March 2026). No newer first-party replacements were looked for beyond the pages cited, so they stand as "written for Claude 4.x models; not contradicted by current docs." The harness-design post itself says some harness parts stopped being needed as models improved.
