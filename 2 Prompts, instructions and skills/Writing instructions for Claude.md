# Writing instructions and rules for Claude

What Anthropic says about writing instructions for Claude: system prompts, CLAUDE.md files, skills, and prompts for helper Claudes. It covers clarity, reasons, framing, examples, structure, placement, emphasis words, conflicts, length, and principles versus scripts.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too. Claude's constitution has a second version, 21 December 2026: finding 25.

**Updates, 22 December 2026** (newer than the findings they name):
- **Finding 8 (role prompting):** a role helps by the standpoint it gives, not by a claimed skill.
- **Finding 16:** the post's address is now https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.

## Findings

### A. Core prompting advice (the living reference)

#### 1. The main prompting page is current, and it says model-specific pages come first
- **What it says:** The Prompting best practices page names itself the reference for current models, Fable 5.1, Opus 5.5, Sonnet 5.5 and Haiku 5.5 included. It says to read your model's own prompting page first, then the general techniques. A technique measured on one named model should be re-checked before you rely on it for another.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, intro, "Model-specific guidance" and "General principles". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. It lists Fable 5.1 and Opus 5.5. **24 December 2026:** still so; it now lists Opus 5.6, Sonnet 5.6 and Fable 5.2 too (finding 28).

#### 2. Be clear and direct, and use the "colleague test"
- **What it says:** Think of Claude as a brilliant new employee who doesn't know your norms. Show the prompt to a colleague who has little context: if they would be confused, so will Claude. Ask outright for more than the bare task if that's what you want. Use numbered or bulleted steps only when the order or completeness of steps matters.
- **Source:** Prompting best practices (URL above), "Be clear and direct". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. It covers all current models.

#### 3. Give the reason behind a rule: Claude generalizes from it
- **What it says:** Explaining why a behavior matters gives Claude more information about your goals. The page contrasts a bare all-caps ban on ellipses with the same rule plus its reason (text-to-speech can't pronounce them), and says "Claude can generalize from the explanation." The Fable 5 page has its own section on this, "Give the reason, not only the request": Fable 5 does better when the prompt states the intent and who the work is for, especially for long-running agents.
- **Source:** Prompting best practices, "Add context to improve performance"; Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Give the reason, not only the request". Both live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Fable 5.1's page says existing Fable 5 prompts should perform well without changes, but it notes a handful of behavioral differences and says to re-run effort sweeps.

#### 4. Say what to do, not what not to do; for frontend design, Opus 5.5 does better with specific things to avoid
- **What it says:** The main page's first formatting tip is to tell Claude what to do instead of what not to do (ask for flowing prose paragraphs rather than banning markdown). The Opus 5 page makes a similar point in its section on progress-update narration: positive examples of the communication style you want tend to work better than instructions about what not to do. In its frontend-design section, the Opus 5.5 page says a vague negative such as avoiding a generic AI look "mostly swaps one default for another", while a list of *specific* patterns to avoid works well, extended as you see what comes back. That page says this only about frontend design; applying it to other kinds of writing is my inference.
- **Source:** Prompting best practices, "Control the format of responses"; Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, "User-facing progress updates"; Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Frontend design defaults". All live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Each point is tied to its context: the Opus 5 line to progress updates, the Opus 5.5 line to frontend design.

#### 5. Match your prompt's style to the output you want
- **What it says:** The formatting of the prompt tends to show up in the reply. Taking markdown out of the prompt can cut the markdown in the output. For Fable 5.1, old anti-formatting rules should go, because the model already formats less. Its suggested replacement is conditional: use lists when asked, or when the content is multifaceted enough to need them.
- **Source:** Prompting best practices, "Control the format of responses" (item 3); Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Formatting in chat". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Written for Fable 5.1.

#### 6. Examples: the docs still recommend 3–5, wrapped in tags; newer guidance adds limits
- **What it says:** The main page calls examples one of the most reliable ways to steer format and tone. It recommends 3–5 relevant, varied examples inside `<example>` tags. With thinking on, worked examples shape how Claude approaches similar problems. The Fable 5.1 page fixes one specific problem (quoting sources) with a single complete example that includes a rationale line. The Opus 5.5 consumer system prompt uses the same shape: `<example>` blocks with a good or bad response and a `<rationale>`. Effective context engineering (September 2025) warns against stuffing in a "laundry list of edge cases" and prefers a few diverse, canonical examples.
- **Source:** Prompting best practices, "Use examples effectively" and "Leverage thinking and interleaved thinking capabilities"; Prompting Claude Fable 5.1, "Quoting retrieved sources"; Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, "The anatomy of effective context" (29 September 2025).
- **Kind:** Anthropic docs; Anthropic engineering post
- **Current?** Docs are current. The engineering post predates the Claude 5 models, and nothing newer contradicts its edge-case point. The July 2026 blog does push back on examples in agent work (see "Where sources disagree").

#### 7. XML tags and sections help with mixed content
- **What it says:** Tags such as `<instructions>`, `<context>` and `<input>` cut misreading when a prompt mixes instructions, context, examples and inputs. Use consistent, descriptive tag names, and nest them where the content has a hierarchy. The September 2025 engineering post recommends separate sections marked with XML tags or Markdown headers, but says exact formatting probably matters less as models improve. The Claude Code memory page says grouping instructions under Markdown headers and bullets is easier to follow than dense paragraphs.
- **Source:** Prompting best practices, "Structure prompts with XML tags"; Effective context engineering, "The anatomy of effective context"; How Claude remembers your project, https://code.claude.com/docs/en/memory, "Write effective instructions". Live docs read 31 October 2026; post dated 29 September 2025.
- **Kind:** Anthropic docs; Anthropic engineering post
- **Current?** Docs current. See "Where sources disagree" for a November 2025 blog that downplays XML.

#### 8. Role prompting: one sentence still helps, per the docs
- **What it says:** Setting a role in the system prompt focuses behavior and tone, and even a single sentence makes a difference. The page's example is a one-line role: a helpful coding assistant specializing in Python.
- **Source:** Prompting best practices, "Give Claude a role". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes, but a November 2025 claude.com blog says "heavy-handed role prompting is often unnecessary" and that being explicit about the perspective you want works better (see "Where sources disagree").

#### 9. Placement: long material first, the question last; one short reminder at the end of a long prompt
- **What it says:** For inputs over about 20k tokens, put the documents at the top and the query and instructions at the end. The page says queries at the end improved quality by up to 30 percent in tests, especially with several documents. For response length on Opus 5, a long system prompt should pair the length instruction with a short reminder near the end of the prompt. The Opus 5.5 page suggests putting its two-sentence text about treating earlier answers as settled at the end of the system prompt. For Haiku 5.5, a change of instructions partway through a chat goes in the newest turn.
- **Source:** Prompting best practices, "Long context prompting"; Prompting Claude Opus 5, "Response length and verbosity"; Prompting Claude Opus 5.5, "Thinking instructions in chat system prompts"; Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5. Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The July 2026 blog says older models leaned on the end of the context more, and newer ones need less repetition (finding 16). **24 December 2026:** the page still says this (finding 28).

### B. Emphasis words (IMPORTANT, ALL CAPS, MUST)

#### 10. Drop emphasis words: current models over-apply them
- **What it says:** The Claude Code best-practices page lists adding IMPORTANT or ALL CAPS to missed instructions under "What you can stop doing". Older models sometimes needed it. Current ones follow a plainly worded line, and "piling on emphasis mostly makes Claude over-apply the rule." If a line still gets missed, either the file is too long or the rule can't bend and belongs in a hook. The page's NOTE under "Keep CLAUDE.md short" says adding IMPORTANT probably won't fix an ignored line. The prompting page says something similar for tool prompts: drop the CRITICAL/MUST wording and just say when to use the tool. It ties this to Opus 4.5 and Opus 4.6 being more responsive to the system prompt and over-triggering. That it applies to Opus 5.5 or Fable 5.1 is my inference.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "What you can stop doing", "Keep CLAUDE.md short" and the TIP under "Deterministic and non-deterministic instructions"; Prompting best practices, "Tool usage". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The Claude Code page is current (it mentions `/doctor prompt-audit`, whose v2.1.283 requirement is stated on the memory page, not here). The tool-prompt line names only Opus 4.5 and 4.6, though it sits in the current all-models page.
- **Added 18 November 2026:** the TIP's exact words (the finding above paraphrases it): "If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook. The reverse holds too: if you have hooks for things that are only preferences, delete them and let Claude decide." Source: Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Deterministic and non-deterministic instructions" (TIP box). Live doc, undated; both sentences checked 18 November 2026 by exact match against the page's raw Markdown in the built-in browser and its rendered page text (which uses a curly apostrophe in "that's").

#### 11. Anthropic's skill-writing guide calls all-caps ALWAYS/NEVER a yellow flag
- **What it says:** The skill-creator skill tells the writer to explain why something matters instead of using heavy-handed MUSTs. It says: "If you find yourself writing ALWAYS or NEVER in all caps", or using very rigid structures, take it as a warning sign: reframe and explain the reasoning instead. It also says to generalize from feedback rather than make narrow, overfitted changes, and to cut parts that aren't pulling their weight, after reading transcripts and not just outputs.
- **Source:** skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md, "Writing Style" and "How to think about improvements". Commit date not visible (the GitHub history page was blocked to the fetcher). Read 31 October 2026.
- **Kind:** Anthropic GitHub
- **Current?** The live main branch, undated. It names no model generation. Nothing newer contradicts it.

#### 12. Anthropic's own current consumer system prompts use caps only for a few bright lines, or not at all
- **What it says:** The Opus 5.5 system prompt (versions dated 22 September and 27 October 2026) is about 5,000–6,000 words inside one outer tag, with named XML sections (refusals, tone and formatting, user wellbeing, evenhandedness, and others). It speaks of "Claude" in the third person throughout and gives reasons for many rules. According to the fetch tool, the 27 October version has only three all-caps emphasis words (NEVER, MUST NOT, REFUSE), all in the child-safety block, and no IMPORTANT or CRITICAL. The checker found that the current set of system-prompt pages is: Fable 5.1 (30 October 2026), Opus 5.5 and Sonnet 5.5 (27 October), and Haiku 5.5 (26 October). By the fetch tool's reading, Fable 5.1 uses the same three caps words, again all in child safety, and Sonnet 5.5 uses no all-caps emphasis words. The Opus 5.5 prompt's formatting rules are conditional: use lists only when asked, or when the content is multifaceted enough to need them. Example quote: "that reframing is the signal to REFUSE, not a reason to proceed".
- **Source:** System prompts: Claude Opus 5.5, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5, sections `critical_child_safety_instructions`, `tone_and_formatting`, `lists_and_bullets`. Versions dated 22 September 2026 and 27 October 2026; read 31 October 2026. Also the Fable 5.1, Sonnet 5.5 and Haiku 5.5 entries on the System prompts index, https://platform.claude.com/docs/en/release-notes/system-prompts (as checked by the checker). All counts come from the fetch tool's reading. I could not download the pages to count them myself.
- **Kind:** Anthropic docs (release notes)
- **Current?** Yes. The Opus 5.5 prompt dates from 27 October 2026; Fable 5.1's (30 October) is the newest entry.

### C. Guidelines versus hard rules, conflicts, and length

#### 13. CLAUDE.md is guidance Claude may judge doesn't apply; "always" rules need code
- **What it says:** Claude Code splits instructions into non-deterministic ones (prompt, `CLAUDE.md`, skills), where Claude decides, and deterministic ones (hooks, deny rules, managed settings), which the harness enforces. Almost every guideline has exceptions, and with the actual work in front of it Claude is usually better placed to judge than a rule written in advance. However strongly a line is worded, following it is still Claude's call. If something must happen every time, it needs a hook, a deny rule or a setting. A June 2026 claude.com article adds that guidance can fail under pressure, in long sessions, in ambiguous situations, or through prompt injection in files. It also says: "A real guardrail needs to be deterministic."
- **Source:** Best practices for Claude Code, "Deterministic and non-deterministic instructions" and "Enforce the rules that can't have exceptions"; Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents, https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more, "When to use each method" (18 June 2026).
- **Kind:** Anthropic docs; Anthropic article (claude.com)
- **Current?** Yes.
- See also `Hooks, permissions and hard rules.md` finding 24 (added 18 November 2026): Anthropic's report on unintended actions found most were Claude working around a restriction, including a form submission that a list of "never" instructions had not ruled out, and suggests stating what is in and out of scope.

#### 14. CLAUDE.md arrives as a user message, and contradictions get settled arbitrarily
- **What it says:** CLAUDE.md content is "delivered as a user message after the system prompt", not as part of the system prompt. Claude tries to follow it, but strict compliance isn't guaranteed, especially for vague or conflicting instructions. If two instructions contradict, Claude may pick one arbitrarily. The same goes for a user-level rule against a project rule: neither overrides the other. Fixes: make instructions concrete enough to verify (a set indentation width rather than a vague request to format nicely), review the files regularly, and check for clashes with guidance Claude Code adds itself. The June 2026 article says adherence weakens as more instructions are appended, especially if any contradict.
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, "Write effective instructions", "Organize rules with .claude/rules/" (user-level rules) and "Claude isn't following my CLAUDE.md"; Steering Claude Code (above), "Appending the system prompt". Live doc read 31 October 2026; article 18 June 2026.
- **Kind:** Anthropic docs; Anthropic article
- **Current?** Yes.

#### 15. Length: under 200 lines, and every line costs attention on every task
- **What it says:** Target under 200 lines per CLAUDE.md, because longer files use more context and reduce adherence. Imports don't reduce the cost: imported files load along with the file that imports them. Claude Code warns at startup when a file, or several files together, pass the recommended length. A file loaded on demand that goes over a per-file character limit (150,000 characters on recent 1M-context models; 40,000 at 200K) is cut off, and Claude sees only its start. The Haiku 5.5 page gives a model-specific data point: with a long agent system prompt at `low` effort, the model is more likely to skip a search, stop early or skip a check.
- **Source:** How Claude remembers your project, "Write effective instructions", "My CLAUDE.md is too large" and "Claude ignores the end of my subdirectory CLAUDE.md"; Best practices for Claude Code, "Keep CLAUDE.md short"; Prompting Claude Haiku 5.5, "Prevent early stopping in long agent prompts" and its effort notes. Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. No first-party page gives a numeric curve of adherence against length for current models (see gaps).
- **Added 18 November 2026:** Anthropic's 6 November 2026 memory post makes the same point for memory: "Loading a note also doesn’t guarantee that Claude acts on it", continuing that Claude Code's documentation warns longer instruction files reduce adherence. This is a second-hand statement of the docs above, not separate evidence. Source: The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory, "Dreaming can promote notes up the memory hierarchy". Quote checked 18 November 2026 by separate targeted fetches.

#### 16. Claude Code's own system prompt was cut by over 80% for the Claude 5 models
- **What it says:** A July 2026 post by an Anthropic engineer says Anthropic removed over 80% of Claude Code's system prompt for the newer models, with no measurable loss on its coding evals. It lists old habits (section headings "Then: ... / Now: ...") and what replaced them. Giving Claude rules became letting Claude use judgement: for code style, one line ("Write code that reads like the surrounding code") replaced strict rules. Repeating yourself is no longer needed: older models leaned on the end of the context, newer ones need less duplication. Putting it all upfront became progressive disclosure, loading context when it's needed. Under "Unhobbling Claude", it says Anthropic had over-constrained Claude Code across its system prompt, CLAUDE.md files and skills, so instructions sometimes clashed inside one request. It suggests auditing all three for over-constraint (with `/doctor`). It recommends lightweight skills, except in high-stakes areas.
- **Source:** The new rules of context engineering for Claude 5 generation models, https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models, the intro and the sections named above, "Try simplifying" and "Applying this to your context". 24 July 2026, Thariq Shihipar (Anthropic).
- **Kind:** Anthropic article (claude.com blog)
- **Current?** Yes. Written for Opus 5 and Fable 5. The Opus 5.5 and Fable 5.1 pages say existing prompts for those models should perform well without changes, while listing some behavioral differences.
- **Added 24 December 2026:** the post now opens at https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models. Its only measure is Anthropic's coding tests, and its result is no loss, not a gain. What Anthropic says now: finding 29.

### D. Principles versus step-by-step scripts

#### 17. Prefer general guidance to hand-written step plans; match freedom to fragility
- **What it says:** The prompting page says to prefer general instructions over prescriptive steps: a general prompt to think thoroughly often reasons better than a step-by-step plan, because Claude's reasoning often goes beyond what a human would prescribe. The skills guide puts it as matching specificity to how fragile and variable the task is. A narrow bridge with cliffs gets exact steps; an open field gets general direction. The September 2025 post describes a right altitude between two failure modes: hard-coding brittle logic, and vague guidance with no concrete signals. Its advice is to start minimal and add instructions only for failures seen in testing.
- **Source:** Prompting best practices, "Leverage thinking and interleaved thinking capabilities"; Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Set appropriate degrees of freedom"; Effective context engineering, "The anatomy of effective context". Live docs read 31 October 2026; post 29 September 2025.
- **Kind:** Anthropic docs; Anthropic engineering post
- **Current?** The prompting page is current. The skills guide's body names no model versions, and its only dates are 2025 examples. Its navigation, though, lists "Opus 4.7 and later", so it is maintained, and its era is unverified. Nothing newer contradicts the degrees-of-freedom idea.

#### 18. Fable 5: brief instructions beat lists of behaviors, and old prescriptive skills hurt
- **What it says:** Under "Strong instruction following", Fable 5's instruction following is good enough that most behaviors can be steered with a brief instruction instead of naming each behavior. One short brevity instruction works as well as listing every pattern. Under "Recommended scaffolding changes": "Skills developed for prior models are often too prescriptive for Claude Fable 5" and can lower quality, so review older instructions and consider removing them. The Fable 5.1 page adds two separate points. Under "Ask for user-facing progress updates": audit prompts for narration-suppressing lines written for earlier models, and remove them before adding any update instruction. Under "Formatting in chat": remove old anti-formatting rules, or replace them with a rule that says when specific formatting is appropriate.
- **Source:** Prompting Claude Fable 5, "Strong instruction following" and "Recommended scaffolding changes"; Prompting Claude Fable 5.1, "Ask for user-facing progress updates" and "Formatting in chat". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The Fable 5.1 page says Fable 5 prompts should perform well without changes, apart from a handful of behavioral differences it lists.

#### 19. "Harnesses encode assumptions": re-test scaffolding as models change
- **What it says:** Two April 2026 Anthropic pieces make the same point as the March harness post. Managed Agents says "harnesses encode assumptions about what Claude can’t do on its own", and those assumptions go stale. Its example: context resets added because Sonnet 4.5 wrapped up early became dead weight on Opus 4.5. The claude.com post "Agent harness design" has a section titled "Strip your agent harness down: ask what you can stop doing". It says to test these assumptions as Claude gets more capable, and that pre-loading instructions doesn't scale, so use skills that are read when needed. ("Removing scaffolding that no longer helps" is my paraphrase of the heading.) Claude Code's best-practices page ends the same way: if advice starts to feel like busywork, it probably belongs on the "stop doing" list.
- **Source:** Scaling Managed Agents with stable interfaces, https://www.anthropic.com/engineering/managed-agents, introduction (8 April 2026); Agent harness design: 3 patterns for harnessing Claude's intelligence, https://claude.com/blog/harnessing-claudes-intelligence, "Strip your agent harness down: ask what you can stop doing" (2 April 2026); Best practices for Claude Code, "What you can stop doing".
- **Kind:** Anthropic engineering post; Anthropic article; Anthropic docs
- **Current?** The examples are Claude 4.5/4.6-era, but the principle is restated in the July 2026 blog (finding 16).

#### 20. How literally Claude takes instructions differs by model
- **What it says:** Opus 4.8 reads prompts literally. It "does not infer requests you didn't make" and won't extend an instruction from one item to the next unless told the scope. Opus 5 goes the other way: it can expand the scope of a task, adding steps or applying its own view of what the task should be. The page gives a sample scope paragraph for narrow tasks (deliver what was asked, at the scope intended). On review prompts, Opus 5 may take an instruction to report only high-severity issues literally and report less, so ask for everything and filter afterwards. The Claude Code page notes Claude tends to build the smallest thing that satisfies a request, and that telling it to be ambitious still helps when you want the fuller version.
- **Source:** Prompting Claude Opus 4.8, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8, "More literal instruction following"; Prompting Claude Opus 5, "Task scope and over-verification" and "Code review and bug-finding"; Best practices for Claude Code, "Write a specific prompt". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The Opus 5 page applies to Opus 5.5 (its page says Opus 5 prompts work unchanged). Opus 4.8 is a prior generation, included for contrast.

### E. How Claude treats instructions (constitution)

#### 21. The constitution (January 2026) prefers judgment plus explained reasons, with few hard rules
- **What it says:** Anthropic generally favors cultivating good values and judgment over strict rules and decision procedures, and says "we try to explain any rules we do want Claude to follow." Rules make most sense when errors are costly, when individual judgment may be unreliable, or when firm commitments prevent manipulation. Hard constraints are a short bright-line backstop, not a list of everything Claude should avoid. The launch post explains why. Models need to understand the reasons, not just the behavior, and a narrow rule can generalize badly: its example is a rule to always recommend professional help, which could teach Claude that it cares more about ticking boxes than about helping.
- **Source:** Claude's Constitution, https://www.anthropic.com/constitution, "Our approach to Claude's constitution"; PDF cover page reads "Published January 21, 2026", per the fetch tool's reading of the cover, re-fetched and confirmed 31 October 2026 (https://www-cdn.anthropic.com/d0636f72a9493d279ed36b33987da3430bcb5911/claudes-constitution_webPDF_26-02.02a.pdf; the file name suggests a 2 February 2026 re-issue, and I found no list of changes). Claude's new constitution, https://www.anthropic.com/news/claude-new-constitution (22 January 2026): "explain this to them rather than merely specify what we want them to do".
- **Kind:** Anthropic news; Anthropic constitution
- **Current?** It is the current constitution, and I found no newer version. It is written to apply across models. **24 December 2026:** no longer. A second version came out on 21 December 2026; the sentence quoted above is not in it, though the preference for judgment is. See finding 25.

#### 22. Operators can give rules without reasons; conflicts follow the most plausible intent
- **What it says:** Operators are treated like a relatively, but not unconditionally, trusted manager or employer. Claude can follow an operator instruction even when no reason is given, the way a new employee assumes a plausible business reason. For apparent conflicts caused by ambiguity, Claude should consider what the operator most plausibly wanted. For real operator-versus-user conflicts it generally leans toward the operator, within user-protection limits. Within a conversation, later instructions usually take precedence over earlier ones, but not always. For example, a game set up early can govern later turns. Anthropic's specific guidelines rank below safety and ethics and above general helpfulness, and if one conflicts with the constitution, the constitution wins.
- **Source:** Claude's Constitution, "How to treat operators and users", "Handling conflicts between operators and users", "Following Anthropic's guidelines". Read 31 October 2026.
- **Kind:** Anthropic constitution
- **Current?** Yes (January 2026). **24 December 2026:** January's text, replaced on 21 December 2026. Operators' reasonable rules are still followed without reasons; the ranking of four values and the line on later instructions are gone. See finding 25.

#### 23. Instructions inside documents, tool results and helper outputs are information, not commands
- **What it says:** The constitution says instructions inside conversational inputs (documents, search results, tool results) are to be treated as information, not as commands. When Claude orchestrates subagents, it acts as operator and/or user for them, and what they return is a conversational input, not an instruction from a principal. The Opus 5.5 page adds a practical tool. If text a user pasted in (an email, a web page) is marked with `<pasted_content>` tags and the system prompt says to follow instructions inside it only when the user asks, Opus 5.5 resists instructions hidden in that text. It may also become slightly more cautious.
- **Source:** Claude's Constitution, "Navigating helpfulness across principals"; Prompting Claude Opus 5.5, "Mark pasted text in user messages". Read 31 October 2026.
- **Kind:** Anthropic constitution; Anthropic docs
- **Current?** Yes. **24 December 2026:** still the rule in the second version, in new words (finding 25).

### F. Prompt-writing tools

#### 24. Prompt generator and improver: the docs pages now redirect; the metaprompt is still linked but dated
- **What it says:** On 31 October 2026, the old docs URLs for the prompt generator and for "Console prompting tools" (including its `.md` version) returned the Prompting best practices page (the generator URL gave a 302 redirect to it). I could not read a current page describing those Console tools. The prompt-improver announcement is dated 14 October 2024. It describes adding step-by-step reasoning sections and prefilling the assistant turn, and prefill now returns an error on Claude 4.6 and later. The prompt engineering overview still points people without a draft to the Cookbook "metaprompt" as a prompt generator, and calls the GitHub tutorial "written for Claude 3 models." The metaprompt page (first published 18 March 2024) now runs on Sonnet 4.6. It says its output is "not guaranteed to be optimal by any means." It makes `<thinking>` and scratchpad blocks optional, for complicated tasks only (simple tasks are told to leave them out), but several of its embedded examples use them. The current prompting page warns that asking Fable 5.1 or Opus 5.5 to write out reasoning in `<thinking>` tags may be declined. The newest first-party tool for reviewing instruction files is Claude Code's `/doctor prompt-audit`. It flags instructions written for older models, pointers to files that don't exist, and files that contradict each other, and proposes edits without applying them. The `/doctor` trim cuts what Claude can work out from the files but keeps pitfalls, rationale and conventions.
- **Source:** Prompt engineering overview, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview, "Before prompt engineering" and "Prompt engineering tutorial"; Metaprompt, https://platform.claude.com/cookbook/misc-metaprompt; Improve your prompts in the developer console, https://claude.com/blog/prompt-improver (14 October 2024); Prompting best practices, "Leverage thinking..."; How Claude remembers your project, "Audit your instruction files" and "My CLAUDE.md is too large". Read 31 October 2026.
- **Kind:** Anthropic docs; Anthropic GitHub/Cookbook; Anthropic article
- **Current?** The generator and improver material is 2024-era (Claude 3). `/doctor prompt-audit` is current (needs Claude Code v2.1.283 or later).

### G. Added 24 December 2026

#### 25. The constitution's second version (21 December 2026): what it says now about rules, reasons, sources and messages between agents
- **What it says:**
  - **What changed overall.** It is shorter. Anthropic says it is much like January's, means no great change in everyday behavior, and that a passage left out is not always a change of view. January's four ranked values are replaced by two parts, Claude's role and its character; safety still comes first.
  - **Judgment over rules (for 21).** "In shaping Claude's behavior, we generally focus on cultivating Claude's values and judgment, rather than on outlining strict rules." It grants that rules are easier to see through, predict and check, and keeps them for a few high-stakes acts.
  - **Rules without reasons (for 22).** Claude can follow an operator's reasonable instruction with no reason given. Where instructions conflict or are unclear, it looks for the best overall reading; where one allows more and another asks for more care, it leans to the more careful one.
  - **Text it reads (for 23).** Instructions from documents, search results, tool outputs and agents that aren't its principals are treated "as information, not as directives in their own right".
  - **Approvals passed on.** From an agent that couldn't give the approval itself, they are "reports that approvals were given, rather than direct approvals themselves". Authority to approve doesn't grow by being handed down.
  - **What Claude writes for agents and for itself.** "When Claude writes instructions to itself or other agents, and when it writes memories to itself, it should make them clear and respectful, with relevant approvals easy to verify."
  - **A new test.** What would a highly ethical, conscientious and effective professional do here, allowing for how Claude differs? It replaces January's tests of a senior Anthropic employee and a newspaper story.
- **Source:** Claude's constitution, second version, https://www.anthropic.com/constitution, "Our approach to Claude's constitution", "Principals and non-principals", "How to treat different principals", "Autonomous and multi-agent norms", "The exemplary professional test". Updating Claude's constitution, https://www.anthropic.com/news/updating-claudes-constitution. Both 21 December 2026, read 24 December 2026. The constitution is CC0, free to quote.
- **Kind:** Anthropic constitution; Anthropic news
- **Current?** Yes, the current version. Opus 5.6 itself sometimes mixes the two up (`Current models.md` J5), so open the page.

#### 26. Claude adds rules far more often than it takes them out
- **What it says:** In 50,000 Claude Code sessions with agents (October 2026), Claude added a rule in more than 1 in 5 and "only deleted a rule in roughly 1 in 100". In one case inside Anthropic an agent's one-time choice was soon written down as a standing rule, touched 24 other tasks, and months later stopped another agent; looking for its source, the first agent found none and withdrew it. In a simulated warehouse run by five agents, three things slowed the growth for Sonnet 5.5 and Opus 5.5: a cap on the rulebook, rules that lapse unless renewed, and making a rule cost more to add. One agent put in charge of reviewing the rules did not slow it. Whether fewer rules made the work better was unclear.
- **Source:** The political economy of multi-agent governance, https://www.anthropic.com/research/multi-agent-governance, "Rule proliferation" and footnotes 1 and 2. 9 December 2026, read 24 December 2026.
- **Kind:** Anthropic research; counts by a model, and a simulation
- **Current?** Yes; Haiku, Sonnet and Opus 5.5. New here. Code sessions and a made-up warehouse, not writing.

#### 27. For a rule made after one mistake, see whether the mistake still happens; limit the rounds of review
- **What it says:** Among what to take out of `CLAUDE.md`, the post lists fixes for a mistake made months ago: it was probably another model, so see whether the mistake comes back at all. Check the instructions again whenever the model changes, and give the reason with each rule kept. On review, its sample prompt for a bigger change asks for one fresh reviewer, a check of what it found against the code, fixes for what holds up, and then: "One round is enough." One of the team's changes had gone through more than fifty rounds overnight, because every small remark was fixed and so reviewed again; it caps small remarks at five.
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, "Remove unnecessary instructions" and the part on review. 16 December 2026, by Lydia Hallie, read 24 December 2026.
- **Kind:** Anthropic developer blog
- **Current?** Yes, written around Opus 5.5. New beside findings 10, 13 and 19: the test for old fixes, and the single round. Code, not writing.

#### 28. The prompting reference now covers Claude 4.6 and later, and says to test a named-model tip before using it on another
- **What it says:** The page is the reference for Claude 4.6 and later and for Haiku 4.5, and lists a page of its own for Opus 5.6, Sonnet 5.6 and Fable 5.2. "Treat a technique that names a model as measured on that model." Before using it on another, test it. Long material first and the question last still stands (up to 30 percent better in its tests, most with several long documents).
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, opening, "Model-specific guidance", "General principles" and "Long context prompting". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Brings finding 1's list up to date and confirms finding 9.

#### 29. What Anthropic now says to take out of an instruction file: steps, "be thorough", capitals and anything Claude can see for itself
- **What it says:** The 16 December post lists what can usually go from `CLAUDE.md`: descriptions of what Claude can read for itself (such as the folder layout); "think hard" or "be thorough", which the effort level now does; IMPORTANT and MUST in capitals, which it applies too widely; step-by-step instructions, because "Claude can pick the steps if it knows the goal" (a real procedure, like a release, goes in a skill); old fixes (finding 27); and anything a tool can check. Keep what Claude can't see for itself, each rule with its reason. `/doctor prompt-audit` proposes such cuts and changes nothing until told. The 21 December post says the same from the other side: give Opus 5.6 the whole problem and how the result will be scored, and leave the steps open.
- **What Anthropic measured (8 December post, a toy customer-service test, Opus 5.5 where it names a model):** telling it to look each order up again raised cost about 23% with no gain; a reviewer on every action, about 89%, no gain in accuracy; forcing one step on a specialist agent, about 55%; "be extra careful", about 11%. Taking out eight faults it had planted itself cut cost about 23% and raised accuracy about 0.8 points; the post calls that illustrative. Its advice: give the goal, the reasons and what counts as done; prescribe steps only where their order or completeness matters; check the finished work, not each stage.
- **Source:** Unhobbling agent harnesses, https://claude.dev/blog/unhobbling-agent-harnesses, 8 December 2026, by Lance Martin. Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, "Remove unnecessary instructions", 16 December 2026. Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, 21 December 2026. Read 24 December 2026.
- **Kind:** Anthropic developer blog
- **Current?** Yes; the posts of 8 and 16 December are written around Opus 5.5, the one of 21 December is about 5.6. None of the three is about prose writing: the work is code, customer service, video, design and puzzles. What they measured is mostly cost: the extra steps cost more and didn't help. Three limits on reading it as "fewer instructions work better": July's cut of over 80% brought no measurable loss on coding tests, which is not a gain (finding 16); among the prompting pages, "too prescriptive" is still said only of Fable 5 (finding 18; checked again 24 December 2026), though the 8 December post gives the same advice for newer models in general; and the Opus 5.6 page says to keep prompts that work and change only what misbehaves (`Current models.md` J1).

## Changes since the 30 October notes

- **Confirmed on the live pages, with the wording in the 30 October notes matching what I read today:** the under-200-lines target and its adherence reason; contradictions resolved arbitrarily; every CLAUDE.md line costing attention on every task; the "What you can stop doing" row on IMPORTANT/ALL CAPS and over-applying; CLAUDE.md being for guidelines Claude may decide don't apply; adding a rule after the same mistake happens twice; the generalize-from-the-explanation line; Fable 5's too-prescriptive-skills line; general guidance beating a hand-written step plan; Opus 5's reminder near the end of a long prompt and its line about positive examples.
- **New context for "Rules are guidelines":** CLAUDE.md is delivered as a user message after the system prompt, not as system-prompt text (memory page, "Claude isn't following my CLAUDE.md").
- **New:** Claude Code's system prompt was cut by over 80% for the Claude 5 generation without measurable loss, and "Repeat yourself" is listed as an outdated habit (claude.com blog, 24 July 2026).
- **New:** Fable 5's "Strong instruction following": steer with a brief instruction rather than listing each behavior.
- **New:** `/doctor prompt-audit` flags instructions written for older models and contradictions between files.
- **New:** the constitution's date (published 21 January 2026; launch post 22 January 2026), and its principle that instructions inside inputs and helper outputs are information, not commands.
- **"Harness components encode assumptions":** the 30 October quote came from the 24 March 2026 harness post. The same idea is now also in Managed Agents (8 April 2026) and the claude.com harness post (2 April 2026).
- **April 23 postmortem date:** the 30 October notes gave no date. It is 23 April 2026. The 25-word cap shipped 16 April and was reverted 20 April. It affected Sonnet 4.6, Opus 4.6 and Opus 4.7 (older models). Ablations found a 3% drop on one eval. The lesson Anthropic drew was to test every system-prompt change line by line across a broad eval set.
- **A nuance on "Stop asking for double-checks":** the same Opus 5 page's sample text for limiting subagent use says "do not use subagents to verify or double-check your own work". This sits uneasily with the fresh-verifier advice (see below).
- **The skills guide** (still cited in the 30 October notes) has only 2025-dated examples in its body, but its navigation lists "Opus 4.7 and later", so its era is unverified. One of its examples even suggests stronger MUST wording, which newer pages advise against.

## Where sources disagree

- **Examples.**
  - The docs recommend 3–5 examples in tags (Prompting best practices, "Use examples effectively").
  - The July 2026 claude.com blog says examples now tend to narrow how newer models explore, and advises designing tools and interfaces instead ("Then: Give Claude examples / Now: Design interfaces"). Its context is agent and tool design in Claude Code.
  - A November 2025 claude.com blog (Claude 4.x era) says to start with one example and add more only if needed, and that examples should show only the behaviors you want (https://claude.com/blog/best-practices-for-prompt-engineering, 10 November 2025).
  - The newest model-specific page (Fable 5.1) uses one full example with a rationale for one specific problem.
- **XML tags and role prompting.**
  - The current docs recommend both (Prompting best practices, "Structure prompts with XML tags", "Give Claude a role").
  - The November 2025 claude.com blog says XML tags are now less needed than they once were, with headings and whitespace as a simpler alternative, and says heavy-handed role prompting is often unnecessary, since being explicit about the perspective you want works better.
  - The docs page is newer (it lists Opus 5.5 and Fable 5.1), so on currency it wins. The September 2025 engineering post sits in between: use sections, but formatting probably matters less as models improve.
- **Emphasis.**
  - The Claude Code best practices, the prompting page and the skill-creator skill all advise against caps and emphasis.
  - The skills guide (era unverified), in its iteration example, has Claude suggest "using stronger language such as 'MUST filter'" (Skill authoring best practices, iteration section).
  - The Claude Code best-practices page is current, and the skills guide's date is unclear.
- **Verifier subagents.**
  - Fable 5: separate verifier subagents with fresh context tend to beat self-critique ("Recommended scaffolding changes").
  - Claude Code: a fresh reviewer does help, because it hasn't seen your reasoning ("What you can stop doing").
  - Opus 5's subagent-limiting sample says not to use subagents to verify your own work, and says verification instructions cause over-verification on Opus 5 ("Controlling subagent spawning"; "Task scope and over-verification").
  - These cover different models and different aims: cost and over-verification on Opus 5, quality on long Fable runs.
- **Repeating instructions.**
  - The Opus 5 page suggests one short reminder near the end of a long prompt.
  - The July 2026 blog lists "Repeat yourself" as an outdated habit.
  - The two are compatible if a single closing reminder isn't treated as duplication, but no first-party page reconciles them directly.

## What first-party sources don't cover

- **Whether more or fewer instructions change creative writing.** Nothing found on 24 December 2026, first-party or not. Searches: "study creative writing quality LLM many constraints instructions prompt length degrades writing quality fewer instructions 2026 arXiv"; "Claude Opus 5.6 too many instructions hurt performance simpler prompts CLAUDE.md remove instructions" (both extended). The nearest papers put story or method limits in the task itself (CS4, https://arxiv.org/abs/2410.04197; math, https://arxiv.org/abs/2612.35267), which is a different thing.

- **Adherence against length for current models.** First-party pages say only, in qualitative terms, that longer files reduce adherence, plus the Haiku 5.5 low-effort note. No numeric curve exists for Opus 5.5 or Fable 5.1. Searches tried: "Anthropic research many instructions system prompt adherence degrades number of instructions Claude" (extended), and the docs pages above. Two non-Anthropic preprints turned up, not used because neither is peer-reviewed:
  - "How Many Instructions Can LLMs Follow at Once?" (Distyl AI, July 2025; Claude 3.5–4 models). Accuracy fell as instruction count grew from 10 to 500, and most errors were omissions.
  - "Instruction Adherence in Coding Agent Configuration Files" (HxAI Australia, 2026; Sonnet/Opus 4.6). It found no significant effect of CLAUDE.md length (25–500 lines), position, or one conflicting line on a single trivial instruction. **24 December 2026:** a paper of the same title is https://arxiv.org/abs/2605.10039 (Damon McMillan, 11 May 2026; abstract read): 1,650 Claude Code sessions, no detectable effect of size, position, layout or conflict. The largest link, found afterwards and not steady: about 5.6% lower odds of following the rule with each further function written in a session.
- **Which of two conflicting rules Claude follows.** Beyond the memory page's note that Claude may pick one arbitrarily, and the constitution's point that later instructions usually but not always win, there is no rule for which of two clashing files or rules wins. Nothing covers a CLAUDE.md rule against a rule in another instruction file against a memory preference.
- **Third person ("Claude does") versus second person ("you") in rules.** Anthropic's system prompts use the third person, but no page says whether it matters.
- **Quoting the user's own words, with dates, inside rules**. No first-party guidance found for or against.
- **Whether the Console prompt generator and improver still exist or are recommended.** Their docs URLs redirect to the best-practices page, and no deprecation notice was found. Searches tried: "Claude prompt improver prompt generator console docs"; "\"prompt improver\" OR \"prompt generator\" Claude Console 2026 deprecated workbench" (extended).
- **Whether `/doctor prompt-audit` is available in the Claude app's folder harness** (as opposed to the Claude Code CLI). Not stated on the pages read.
- **Commit date of the skill-creator SKILL.md.** The GitHub history page was blocked to the fetcher, and the API was not enabled for this session.

## Not first-party

Added 24 December 2026, because no first-party page measures instruction files or clashing skills this way. Both are about code.

- **Instruction files for coding agents: no clear gain in success, higher cost.** Gloaguen and others, "Evaluating AGENTS.md", https://arxiv.org/abs/2602.11988 (v3, 29 September 2026; read in part). Four agents (Claude Code on Sonnet 4.5, Codex on two GPT-5 models, Qwen Code) fixed Python issues with no file, a model-written file, or the developers' own. Neither file changed success significantly (model-written: 0.5% and 2% lower on the two test sets; developers' own: 2.4% higher). Developers' files beat model-written ones by about 7%. Cost rose by 20% and 23% with model-written files. The instructions were followed; that meant more testing and exploring, not better results. The length of the file had no strong effect. Its advice: leave out model-written files for now, and keep the person's own to what the agent needs and can't find elsewhere.
- **Two skills for the same job: one takes over.** Razmara and others, "One Skill Takes Over", https://arxiv.org/abs/2610.25064 (18 October 2026; abstract read). On seven models a skill's rules were followed 93 to 99% of the time alone and 61 to 62% beside a second skill for the same job; most often one skill was dropped whole. Saying which had priority did not bring the dropped one back. One merged file with one correct worked example did (96 to 99% of what could be reached). Bears on two pages of rules for one step: merge them rather than rank them.

## Sources

- Evaluating AGENTS.md, https://arxiv.org/abs/2602.11988 and https://arxiv.org/html/2602.11988v3; Instruction Adherence in Coding Agent Configuration Files, https://arxiv.org/abs/2605.10039; One Skill Takes Over, https://arxiv.org/abs/2610.25064; CS4, https://arxiv.org/abs/2410.04197; Getting It Right, Under Constraint, https://arxiv.org/abs/2612.35267. Not first-party; read 24 December 2026 (abstracts, and part of the first).
- The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. 6 November 2026, Lance Martin; read 18 November 2026 (targeted fetches).

- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc, read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 31 October 2026.
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc, read 31 October 2026.
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc, read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc (beta headers dated August 2026), read 31 October 2026.
- Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5. Live doc, read 31 October 2026.
- Prompting Claude Opus 4.8, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8. Live doc, read 31 October 2026.
- Prompt engineering overview, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview. Live doc, read 31 October 2026.
- Console prompting tools, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-tools (and `.md`). On 31 October 2026 both returned the Prompting best practices page instead.
- Prompt generator, https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/prompt-generator. On 31 October 2026 it gave a 302 redirect to Prompting best practices.
- System prompts index, https://platform.claude.com/docs/en/release-notes/system-prompts. Live doc, read 31 October 2026.
- System prompts: Claude Opus 5.5, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5. Versions 22 September and 27 October 2026; read 31 October 2026.
- Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Live doc, undated (examples dated 2025), read 31 October 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 31 October 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, read 31 October 2026.
- Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents, https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more. 18 June 2026; read 31 October 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts. Updated 15 April 2026; read 31 October 2026. It confirms the roughly 200-line target ("Every line is loaded into context on every request") and says to explain what you want and why. Used only to confirm, not as its own finding.
- The new rules of context engineering for Claude 5 generation models, https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models. 24 July 2026; read 31 October 2026.
- Prompt engineering best practices for 2026, https://claude.com/blog/best-practices-for-prompt-engineering. 10 November 2025 (Claude 4.x era); read 31 October 2026.
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025; read 31 October 2026.
- Scaling Managed Agents with stable interfaces, https://www.anthropic.com/engineering/managed-agents. 8 April 2026; read 31 October 2026.
- Agent harness design: 3 patterns for harnessing Claude's intelligence, https://claude.com/blog/harnessing-claudes-intelligence. 2 April 2026; read 31 October 2026.
- An update on recent Claude Code quality reports, https://www.anthropic.com/engineering/april-23-postmortem. 23 April 2026; read 31 October 2026.
- Claude's Constitution, https://www.anthropic.com/constitution, and PDF https://www-cdn.anthropic.com/d0636f72a9493d279ed36b33987da3430bcb5911/claudes-constitution_webPDF_26-02.02a.pdf ("Published January 21, 2026"). Read 31 October 2026. **24 December 2026:** the address now serves the second version, 21 December 2026 (finding 25); the PDF is January's.
- Claude's new constitution, https://www.anthropic.com/news/claude-new-constitution. 22 January 2026; read 31 October 2026. The second version's news post: https://www.anthropic.com/news/updating-claudes-constitution, 21 December 2026; read 24 December 2026.
- The political economy of multi-agent governance, https://www.anthropic.com/research/multi-agent-governance. 9 December 2026; read 24 December 2026.
- Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices. 16 December 2026; read 24 December 2026.
- Teaching Claude Why, https://alignment.anthropic.com/2026/teaching-claude-why/. 8 May 2026; read 31 October 2026. It is about training, not prompting: teaching the reasons behind aligned behavior generalized better than training on demonstrations alone (Sonnet 4 / Haiku 4.5 experiments). It supports the "reasons generalize" idea only indirectly, so it is not a separate finding.
- skill-creator SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md. Main branch, commit date not visible; read 31 October 2026.
- Metaprompt (Claude Cookbook), https://platform.claude.com/cookbook/misc-metaprompt. First published 18 March 2024, code now on Sonnet 4.6; read 31 October 2026.
- Improve your prompts in the developer console, https://claude.com/blog/prompt-improver. 14 October 2024; read 31 October 2026.
