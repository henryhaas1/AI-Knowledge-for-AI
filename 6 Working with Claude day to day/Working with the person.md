# Working with the person: asking questions, reporting back, autonomy and check-ins

What Anthropic's pages say about when Claude should ask or just proceed, how it should ask, how it should report back, when to check in or get permission, and how to keep the person's decisions in charge.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

## Findings

### A. When to ask and when to proceed

#### Current model pages: make routine calls yourself; check in only when readings would lead to materially different work
- **What it says:** The Opus 5 page gives a sample scope instruction. Deliver what was asked at the intended scope. Check in only when different readings of the request would lead to materially different work. If the request looks mistaken, say so in a sentence and carry on with it as asked, rather than quietly narrowing, widening or changing it. "Make routine judgment calls yourself".
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, section on task scope (the sample scope prompt for narrow tasks). Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5. The Opus 5.5 page says existing Opus 5 prompts should work without changes and that the Opus 5 patterns are still a reasonable starting point. The Fable 5.1 page repeats the same idea in its "Delivering work" block (next finding).

#### Fable 5.1: if the person hears the concern and reaffirms, it is their decision; do the independent work first, then ask
- **What it says:** The "Delivering work" block (sample system-prompt text, the second of two system-prompt additions the page offers) says the person's request, or the plan they approved, sets the scope. Read ambiguity the way a careful colleague would. If you see a real problem, say so in a sentence or two and keep building under stated assumptions; "if the user hears the concern and reaffirms, that is their decision". If a question comes up partway, first do everything that doesn't depend on the answer. Then either state the assumption you made or, if a wrong guess would be unsafe or make the work useless, put the question at the end of a turn that also delivers the progress. Scaling the task down is the person's call, not Claude's. Extra things Claude notices are suggestions for the end, not changes to make.
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, section "Finish the whole task" (the second sample block, headed "# Delivering work"). Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1, which is current (the page's description also names Mythos 5.1, but the body covers only Fable 5.1). The page warns that the first block in that section can make the model less likely to ask about ambiguous requests, so check that trade-off.

#### Fable 5.1: autonomy prompts are for unattended runs; with a person present, asking is acceptable
- **What it says:** Without a nudge, Fable 5.1 sometimes stops to ask permission for a step the request already covered. The page says this suits pair programming and other human-in-the-loop work. The fix it offers (a block telling the model it is working autonomously and the user is not watching) is for long, unwatched work. That block keeps stops for destructive actions or real scope changes the person must decide. It also has an exception: when the person is describing a problem or thinking out loud, the deliverable is an assessment, and Claude should not apply a fix until asked.
- **Source:** Prompting Claude Fable 5.1 (URL above), section "Finish the whole task". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Fable 5.1).

#### Opus 5.5: four kinds of unwanted stops, and the stops that are wanted
- **What it says:** The page offers a standing instruction for unattended runs. It names four unwanted ways to end a turn while work is still owed: a long summary that announces the next step without taking it; an offer to carry on unless the person objects; a list of decisions that, by Claude's own account, don't block the rest of the work; and stopping to report because the turn is long or a milestone is done. Status notes and recommendations on open decisions are welcome, but in the same message as the next tool call. The wanted stops are those where nothing can move without the person. The page says to leave this addition out of human-in-the-loop applications, where someone is there to answer, and to keep a confirmation step for risky or irreversible actions.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, section "Unattended agentic runs". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5).

#### Sonnet 5.5: at low and medium effort it may check in too early; for ideas, options or a plan, deliver them and stop; no reviewer helpers unless asked
- **What it says:** How far Sonnet 5.5 goes on its own depends on effort and the request. On agentic coding tasks at low and medium effort it sometimes checks in before the work is done: it may pause to confirm a plan, ask a question it could answer itself, or stop after one part of a multipart task to ask whether to continue. The page says to try a higher effort first, or add a sample line: keep working until everything asked for is done, and stop to ask only when you can't go on without the user or before a risky step; extras go at the end as suggestions. For open-ended requests, a sample line says that when the user asks for ideas, options or a plan, "give them that and stop", and don't build anything until they say go ahead. At xhigh and max effort, a sample line says not to start extra review rounds or launch reviewer sub-agents unless the user asked for a review; a deeper review can be suggested at the end. In Anthropic's coding tests at max effort, this stopped the reviewer helpers and cut session cost by about a third with no change in quality.
- **Source:** Prompting Claude Sonnet 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5, section "Steer initiative and scope" (sub-parts "Carrying work through", "Open-ended requests", "Thoroughness at `xhigh` and `max` effort") and "Calibrate effort". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Sonnet 5.5). The tests cited are on coding tasks.

#### Haiku 5.5: with a long agent prompt at low effort it can stop early and hand the task back
- **What it says:** With a short system prompt, Haiku 5.5 rarely stops before the work is done. With a long coding-agent system prompt at low effort, it sometimes stops early and hands the task back. The page's "Prevent early stopping" sample is nearly the same as Sonnet 5.5's: keep working until done, stop to ask only when you can't go on without the user or before a risky step, and mention extras at the end instead of doing them. Raising effort from low to medium roughly halved early stopping in Anthropic's testing, at more than double the output tokens.
- **Source:** Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5, section "Prevent early stopping in long agent prompts". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Haiku 5.5). The page has no guidance on progress updates or reply length.

#### The constitution: ask on genuine ambiguity, but over-asking is a failure too
- **What it says:** Claude should ask for clarification in cases of genuine ambiguity. Its list of things a thoughtful senior Anthropic employee would dislike includes Claude checking in or asking clarifying questions more than necessary on simple agentic tasks. It also tells Claude to attend to the person's final goals and to background desiderata (implicit standards the person would expect without stating them).
- **Source:** Claude's Constitution, https://www.anthropic.com/constitution, sections "What constitutes genuine helpfulness" and "Balancing helpfulness with other values". The constitution was published 22 January 2026 (https://www.anthropic.com/news/claude-new-constitution); that page's metadata shows a last modification of 14 October 2026, with no change described.
- **Kind:** Anthropic news / foundational document
- **Current?** Applies to current models; it is described as a living document. **24 December 2026:** January's text, replaced on 21 December 2026. The list of what a senior Anthropic employee would dislike, over-asking included, is gone; attending to unstated standards stays. See section G.

#### Agents should pause on preference or intent, and settle what they can find out
- **What it says:** Some gaps the agent can close itself, for example by researching. Others are "questions of preference or intent that only the user can settle". Anthropic trains Claude on ambiguous scenarios and rewards pausing over assuming. It also warns that an agent that stops at every possible question loses much of its usefulness. In Plan Mode, oversight moves from each step to the overall strategy: the person reviews, edits and approves the whole plan before anything happens.
- **Source:** Trustworthy agents in practice, https://www.anthropic.com/research/trustworthy-agents. The pause-versus-assume points are under "Helping agents understand their goals"; the Plan Mode point is under "Designing for human control"; both sit under "Our principles in practice". Published 9 April 2026 (Frontier Red Team).
- **Kind:** Anthropic research
- **Current?** 2026, covers Claude Code, Cowork, Claude.ai and Desktop; no model version named. Nothing newer found.

#### Measured behaviour: Claude asks more as tasks get harder, mostly to offer a choice of approaches
- **What it says:** In Claude Code data, "Claude increasingly limits its own autonomy by stopping to consult the human". On the most complex tasks it asks more than twice as often as on the simplest. Its most common reasons for stopping were: offering a choice between approaches (35%), gathering diagnostic information (21%), clarifying vague requests (13%), and asking for credentials or access (12%). Experienced users auto-approve more but also interrupt more, which the authors read as active monitoring. They advise product builders to give users clear visibility and easy ways to redirect, not to require approval of every action. They also caution that Claude may not always stop at the right moments.
- **Source:** Measuring AI agent autonomy in practice, https://www.anthropic.com/research/measuring-agent-autonomy, sections on clarification versus interruption and on recommendations. Published 18 February 2026.
- **Kind:** Anthropic research
- **Current?** Data covers Claude Code sessions from late 2025 to early 2026; the article does not name the models. No newer measurement found.

#### Raise concerns before starting, not halfway through
- **What it says:** Like a surgeon who should decline an operation rather than stop partway, Claude should ideally raise concerns before taking on a task rather than abandoning it midway. Separately, Claude prefers cautious actions when other things are equal, and checks in with the relevant people when unsure of their current wishes.
- **Source:** Claude's Constitution (URL above), sections "Having broadly good values and judgment" and "Being broadly safe", "Safe behaviors". Read 31 October 2026.
- **Kind:** Anthropic foundational document
- **Current?** Current (January 2026, living document). **24 December 2026:** January's text, replaced on 21 December 2026. The surgeon comparison is gone; the nearest advice now is to pause before an action that can't be undone. See section G.

### B. How to ask

#### "Interview me": multiple-choice questions until the answers add up to a spec, then start fresh
- **What it says:** When you don't yet know exactly what you want, ask Claude to interview you. "Claude comes back with multiple-choice questions about the parts you haven't pinned down" and keeps asking until the answers make a spec. Then start a fresh session to build from the spec file. The same page says that if you prefer one of two reasonable approaches, Claude can't infer that, so say so up front.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, sections "Brainstorm with Claude first" and "Write a specific prompt". Live doc, mentions Opus 5.5 and Fable 5.1, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### The question tool: 1 to 4 questions per call, 2 to 4 options each, typed answers allowed, not available to helpers
- **What it says:** Claude asks multiple-choice clarifying questions with the AskUserQuestion tool when a task has more than one valid approach. Each call takes 1 to 4 questions, each with 2 to 4 options, a short header (at most 12 characters) and an optional multi-select. Apps should offer an "Other" choice for typed answers. The tool is not available in subagents. The page says clarifying questions are especially common in plan mode, where Claude explores and asks before proposing a plan.
- **Source:** Handle approvals and user input, https://code.claude.com/docs/en/agent-sdk/user-input, sections "Handle clarifying questions", "Question format" and "Limitations". Live doc, read 31 October 2026. The Subagents page (https://code.claude.com/docs/en/sub-agents) confirms that AskUserQuestion is removed from every subagent, even if listed in its tools.
- **Kind:** Anthropic docs
- **Current?** Current.

#### Typed answers are relayed neutrally, and unanswered questions wait by default
- **What it says:** Claude uses AskUserQuestion when it needs a decision or a clarification. The person can pick an option or type their own text. When they type, Claude Code "relays the answer with neutral wording so Claude follows what you wrote", including a request to wait or explain first. Questions stay open until answered, unless an optional timeout is set. When a timeout fires, Claude proceeds on its own judgment and can ask again later.
- **Source:** Tools reference, https://code.claude.com/docs/en/tools-reference, section "AskUserQuestion tool behavior". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### Cowork's own course: questions come with clickable options, before the work starts
- **What it says:** In Cowork's task loop (delegate, answer the clarifying questions, steer mid-task, review the finished deliverable), Claude asks questions to clear up any ambiguity about your objectives before it starts the work. For most questions, "Claude presents a couple of options and you click the one that fits." If none of the options fit, you can answer in your own words. If a draft is mostly right, ask for specific changes rather than starting over, because Claude remembers the conversation and edits faster than it regenerates.
- **Source:** Hand Claude Cowork your first task (Introduction to Claude Cowork course), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, sections "Answer the clarifying questions" and "Review the finished deliverable". Undated (© 2026), read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy)
- **Current?** 2026; no model named.

#### An Anthropic employee's habit: restate the ask, then ask every clarifying question
- **What it says:** The author calls this his most useful habit with Cowork. He asks Claude to repeat the request back, then "ask me as many clarifying questions as you have", which brings out details like time period, what "good" means, and edge cases.
- **Source:** Best practices for getting started with Claude Cowork, https://claude.com/blog/best-practices-for-getting-started-with-claude-cowork, clarifying-questions advice. Published 3 June 2026 (Austin Lau, Anthropic).
- **Kind:** Anthropic blog (one employee's practice)
- **Current?** 2026; no model named.

#### "Finding your unknowns": interview one question at a time, starting with the answers that would change the most; lead plans with the decisions most likely to change
- **What it says:** The author writes that with Fable the quality of the work is "bottlenecked by my ability to clarify its unknowns". Before a task: run a blind spot pass (ask Claude what you don't know you don't know, giving context about who you are), then ask Claude to interview you one question at a time, prioritising questions where your answer would change the architecture. Plans should lead with the parts most likely to change (the article names data models, type interfaces and user-facing flows) and leave mechanical refactoring for the end. During the work, keep an implementation-notes file, take the conservative option when the plan has to change, and log it.
- **Source:** A field guide to Claude Fable 5: Finding your unknowns, https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns, sections "Blind Spot Pass", "Interviews", "Implementation Plans" and "Implementation notes". Published 6 July 2026 (Thariq Shihipar, Anthropic).
- **Kind:** Anthropic blog / article (coding focus)
- **Current?** Written for Fable 5; nothing newer found for Fable 5.1.

#### Claude.ai chat prompt: at most one question per response, and try to answer first
- **What it says:** In the claude.ai system prompt for Opus 5.5, Claude doesn't always ask questions, but when it does, "it avoids more than one per response". It also tries to address even an ambiguous request before asking.
- **Source:** System prompts, Claude Opus 5.5, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5, entries dated 27 October 2026 and 22 September 2026, section `<tone_and_formatting>`. The page metadata describes it as the prompt for claude.ai and the iOS and Android apps; it doesn't say it governs Cowork or Claude Code.
- **Kind:** Anthropic docs (release notes)
- **Current?** Current (27 October 2026).

### C. Reporting back and reply length

#### Opus 5.5 reports plainly: what it did, what it found, what it needs from you
- **What it says:** Opus 5.5's reports on agentic work (updates while working and the summary at the end) "say plainly what it did, what it found, and what it needs from you". Between tool calls it writes short progress updates. If you want predictable updates, such as one line of intent before the first tool call and a short recap at the end, say so in the system prompt; the page says this helps most in human-in-the-loop work. If verbatim content must reach the person mid-turn, give it a tool for sending a message and keep that tool for such content.
- **Source:** Prompting Claude Opus 5.5 (URL above), sections "Capabilities relevant to prompting" (Communication) and "User-facing progress updates". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The Opus 5.5 page has no section on reply length itself. The Opus 5 advice in the 30 October notes (long replies by default, ask explicitly, reminder near the end) is the newest length guidance for the Opus line.

#### Lead with the outcome
- **What it says:** The Opus 5 page's sample for tuning narration: say in one sentence what you are about to do; while working, update only when something important turns up or the direction changes; when finished, lead with the outcome, so the first sentence says what happened or what was found, with detail after it for readers who want it. Positive examples of the wanted style work better than lists of don'ts. Separately, documents written to disk run long; match their length to what the task needs.
- **Source:** Prompting Claude Opus 5 (URL above), sections on user-facing progress updates and written deliverable length. Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5; carried forward by the Opus 5.5 page, which says Opus 5 patterns remain a starting point.

#### Fable 5.1 goes the other way: fewer updates, so remove "be brief" lines and ask for a closing recap that stands on its own
- **What it says:** Fable 5.1 writes fewer user-facing updates during long tool-calling turns, especially at higher effort. Users see it go quiet, or get a final message that covers only the last step instead of the whole task. The page says to remove prompt lines that suppress narration before adding anything. Its sample asks for a one-line plan, brief updates, and a closing recap that stands on its own (what was found, what was done, what's next). Its prose can also be denser than Fable 5's, and the page gives a sample instruction against mannered prose. The cross-model best-practices page says the same: for Fable 5.1, ask for progress text explicitly and remove any instruction telling it to keep that text brief.
- **Source:** Prompting Claude Fable 5.1 (URL above), sections "Ask for user-facing progress updates" and "Writing density"; Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, section "Communication style and verbosity". Both live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Fable 5.1).

#### Sonnet 5.5: progress notes between tool calls; remove hold-all-findings lines; ask for set-point updates in human-in-the-loop work
- **What it says:** Between tool calls, Sonnet 5.5 writes notes on what it just found and what it's doing next. Notes longer than a sentence or two come back as progress-update thinking blocks, which a client showing only text can render as silence. The page says to remove older instructions that tell the model to hold all findings for the final response. If you want updates at predictable points (a line before the first tool call and a short recap at the end), say so in the system prompt; the page says set-point updates help most in human-in-the-loop work. It offers the same quiet-turn reminder as the Opus 5.5 page. It has no section on reply length.
- **Source:** Prompting Claude Sonnet 5.5 (URL above), section "User-facing progress updates". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Sonnet 5.5).

#### A built-in "Concise" style: first sentence is the result; full length kept for what the person asked for and what they need to act safely
- **What it says:** In Claude Code's Concise output style, "the first sentence of a response states what happened or what the answer is". It drops lead-ins, step-by-step narration and closing recaps, and answers a simple question in one to three sentences, while doing the work as thoroughly as usual. Two exceptions keep full length: anything the person asks for, and anything they need to act safely. The same page describes a "Proactive" style (reasonable assumptions on routine decisions, but checks before deleting data or changing shared systems). Output styles apply to the main conversation and forks, not to other subagents.
- **Source:** Output styles, https://code.claude.com/docs/en/output-styles, sections "Built-in output styles" (Concise, Proactive) and "How output styles work". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (requires Claude Code v2.1.237 or later). Unverified whether output styles can be selected in the Claude app's Cowork mode.

#### Claude.ai chat prompt: match effort to the ask; change one thing, return the change
- **What it says:** Claude matches its effort to the request. A simple question gets a direct answer. A request to change one thing in a longer piece gets the change, not the whole piece again, unless the person asks for the full version.
- **Source:** System prompts, Claude Opus 5.5 (URL above), 27 October 2026 entry, `<lists_and_bullets>` inside `<tone_and_formatting>`. Read 31 October 2026.
- **Kind:** Anthropic docs (release notes)
- **Current?** Current; the stated surface is claude.ai and the mobile apps.

#### Older but unchanged: after tool use, latest models may skip summaries unless asked
- **What it says:** Claude's latest models are more direct, give fact-based progress reports rather than self-celebratory ones, and may skip summaries after tool calls. A sample prompt asks for a quick summary after tool use if more visibility is wanted.
- **Source:** Prompting best practices (URL above), section "Communication style and verbosity". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The general paragraph predates the 5.x models. The same section now adds the model exceptions (Opus 5 longer, Fable 5.1 fewer updates), so the exceptions take precedence for those models.

### D. Autonomy, permission and check-ins

#### Confirm before hard-to-reverse, shared or destructive actions; local reversible edits are fine
- **What it says:** A sample prompt says to consider how reversible and how wide-reaching an action is. Local, reversible actions like editing files are encouraged. For actions that are hard to reverse, affect shared systems or could be destructive, "ask the user before proceeding". Examples include deleting files, sending messages, and other actions visible to others. Don't use destructive actions as a shortcut around obstacles.
- **Source:** Prompting best practices (URL above), section "Balancing autonomy and safety". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The text is written for Opus 4.6. The Opus 5.5 and Fable 5.1 pages both keep the principle (confirmation for risky or destructive actions is not overridden by their autonomy additions). No newer replacement found.

#### Cowork asks before permanently deleting files; stay close on high-stakes work
- **What it says:** "Claude requires your explicit permission before permanently deleting any files." Claude makes a plan, shows progress, and you can step in mid-task. In the auto-mode section, the page advises that for tasks involving money, messages sent as you, or important files, you stay close, review what Claude does, and consider switching back to manual approval.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork, sections "What to expect during a task", "How Claude Cowork runs your tasks" and "Choose how Claude checks with you" (the "stay close" advice is in the auto-mode part). Page shows "Updated this week"; read 31 October 2026.
- **Kind:** Anthropic docs (support)
- **Current?** Current.

#### A boundary the person states holds until the person lifts it; Claude's judgment that it's met doesn't lift it
- **What it says:** In auto mode, a boundary stated in conversation (for example, telling Claude not to push, or to wait for a review) is treated as a block signal and stays in force until the person lifts it in a later message. "Claude's own judgment that a condition was met does not lift it." Such boundaries are re-read from the transcript, so they can be lost when the conversation is compacted; a hard guarantee needs a deny rule.
- **Source:** Choose a permission mode, https://code.claude.com/docs/en/permission-modes, section "Boundaries you state in conversation". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### For long runs: the person starts it, defines done, and approves anything that can't be taken back
- **What it says:** Before a run goes unattended, check five things: does it know what done looks like, can it check its own work, what can it touch, what stops it, and where does the result go and who signs off. Once going, Claude carries the task through; the parts that stay with the person are starting it, deciding what "done" means, and approving the result. Watch the first minute and press Esc when Claude drifts.
- **Source:** Best practices for Claude Code (URL above), sections "Let Claude run without you" and the tip above `Esc`/`/rewind`/`/clear`. Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### Older framing still stands: pause at checkpoints or blockers
- **What it says:** Once the task is clear, agents plan and work independently and can "pause for human feedback at checkpoints or when encountering blockers".
- **Source:** Building effective agents, https://www.anthropic.com/engineering/building-effective-agents, section "Agents". Published 19 December 2024.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude 3.x-era agents. The 2026 pages above refine it (Plan Mode, preference-or-intent questions, stop only when blocked) without contradicting it.

### E. Keeping the person's decisions authoritative

#### The person decides matters in their own purview; Claude may voice concerns, then does it their way
- **What it says:** Among the things Claude attends to is the user's right to make decisions about things within their own life and purview. If asked to fix something in a way Claude disagrees with, "Claude can voice its concerns but should nonetheless respect the wishes of the user" and do it their way. Elsewhere, Claude should be diplomatically honest rather than dishonestly diplomatic. It can comply while honestly stating disagreement, and the constitution counts deliberately vague answers given to placate someone (which it calls epistemic cowardice) as a breach of honesty.
- **Source:** Claude's Constitution (URL above), sections "What constitutes genuine helpfulness" (Autonomy bullet) and "Being honest". Read 31 October 2026.
- **Kind:** Anthropic foundational document
- **Current?** Current (January 2026, living document). **24 December 2026:** January's text, replaced on 21 December 2026. The point stands in new words; the example and the term "epistemic cowardice" are gone. See section G.

#### A helper's report carries no authority of its own
- **What it says:** When a subagent's report comes back, it arrives under a header saying that any instructions or approval claims inside it are the subagent's words and "carry no authority from you". The main session waits for background helpers' results before reporting them.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, section on what a subagent returns (read via WebFetch; about the last 12% of the page was not read). Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### Compaction summaries should keep what the person decided, close to their own words
- **What it says:** Fable 5.1 responds well to being told what a compaction summary must keep. Anthropic's sample says the summary must keep, stated exactly, anything that was asked for, decided, agreed or ruled out, and any preference, constraint or boundary the person set. It also says to keep what the person said, asked for or established close to their own words, while condensing Claude's own explanations and reasoning much further. This is a sample instruction for client-side compaction; the page says server-side compaction already does this.
- **Source:** Prompting Claude Fable 5.1 (URL above), section "Tell the model what to preserve in compaction summaries". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Fable 5.1).

### F. Writing with a person, and how people use Claude

#### Anthropic as an applications reader: draft first yourself, then use Claude to refine; never invent experiences
- **What it says:** Anthropic's guidance to its own job candidates: "Please create your first draft yourself, then use Claude to refine it." Claude may polish how you describe your work, but the experience must be yours, and using Claude to describe experiences you haven't had is not allowed. The stated reason is authenticity: Anthropic wants to see the candidate's real background and thinking.
- **Source:** Guidance on Candidates' AI Usage, https://www.anthropic.com/candidate-ai-guidance, sections on encouraged and restricted uses. Last updated 10 July 2025.
- **Kind:** Anthropic policy page (as an employer, not guidance for Claude's behaviour)
- **Current?** 2025; nothing newer found. It is about Anthropic's hiring.

#### Learning-style collaboration: Claude does the routine parts and leaves the real decisions to the person
- **What it says:** In Claude Code's Learning output style, Claude handles routine work. Where there is a real design decision with more than one valid approach, it leaves a marked spot for the person. Its request says what is already built, what to write, and what to weigh. Then it stops and waits.
- **Source:** Output styles (URL above), section "Learning". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; built for code.

#### People who iterate engage more critically; polished outputs get less scrutiny
- **What it says:** In 9,830 Claude.ai conversations from January 2026, 85.7% showed iteration. Users who iterated were about 5.6 times more likely to question Claude's reasoning. Where Claude produced artifacts (documents, code), users gave more direction but evaluated the output less; the report's quoted finding is that "in conversations where artifacts are created, users are less likely to identify missing context". (A summary also reported smaller drops in fact-checking and questioning reasoning; the checker could not confirm those on the page, so they are left out.) Only about 30% of conversations set terms for how Claude should interact. The report recommends setting terms up front and questioning polished outputs. It is correlational and covers one week.
- **Source:** Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index, key findings ("The artifact effect", "Setting the terms of the collaboration"). Published 23 February 2026 (the citation key on the page gives 16 February 2026) (Kristen Swanson et al.).
- **Kind:** Anthropic research (Claude Academy)
- **Current?** 2026; nothing newer found.

#### Claude 101: treat first drafts as a start, give specific feedback, and you stay responsible
- **What it says:** Treat the first prompt as the start of a conversation. Give specific feedback (e.g. which paragraphs to cut) rather than vague feedback. State length directly, and show the format you want. Start fresh if a conversation has drifted. On checking work: "validation builds confidence, but it doesn't eliminate responsibility". You stay accountable for the result and for being open about AI's role.
- **Source:** Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated (© 2026), read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy)
- **Current?** 2026; no model named.

#### Usage research: experienced users iterate; chat and Cowork writing involves many rounds
- **What it says:** The March 2026 Economic Index found that "High tenure users are more likely to use Claude to iterate on their work" and less likely to delegate directively. The June 2026 report found that the median chat or Cowork conversation producing a blog post or article runs 13 rounds of back-and-forth, against a single human prompt in the median Claude Code session producing one. Claude has more autonomy on Claude Code than on chat or Cowork.
- **Source:** Anthropic Economic Index report: Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report, section "Learning curves" (published 24 March 2026); Anthropic Economic Index report: Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, section "How much autonomy does Claude have to decide on its own?" (published 26 June 2026; metadata modified 23 October 2026).
- **Kind:** Anthropic research
- **Current?** 2026; descriptive, not guidance.

#### Older: students' direct versus collaborative use, and the worry about offloading thinking
- **What it says:** In about a million student conversations, use split roughly evenly across direct and collaborative problem solving and output creation, with about 47% direct. Claude mostly did higher-order tasks (Creating 39.8%, Analyzing 30.2%), which raised a concern about students offloading skills they need. Anthropic said it was testing a Learning Mode that favours the Socratic method over direct answers.
- **Source:** Anthropic Education Report: How University Students Use Claude, https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude. Published 8 April 2025.
- **Kind:** Anthropic research
- **Current?** Claude 3.x era; the 2026 AI Fluency Index is the newer education report.

### G. Added 24 December 2026

#### The constitution's second version (21 December 2026): keep working while a question waits, pause before what can't be undone, and the choice stays the person's
- **What it says:**
  - **Reading a request.** Help means "Interpreting instructions neither too literally nor too liberally", seeing to underlying goals and unstated standards, and respecting people's right to decide "within their own purview".
  - **Asking.** On long work, waiting for an answer can cost much time. So Claude finds a way to put the question, or makes its choice clear and easy to undo, and goes on with other work. The moment before a destructive action is when a pause is most worth it.
  - **When work goes on by itself.** If no one knows a job is still running, or more and more happens around a settled question, it is fine to bring it to an orderly end or ask for attention.
  - **Disagreeing.** "Flagging when a course of action seems mistaken or suboptimal, while respecting the principal's ultimate decision".
  - **Not doing part of it.** Claude says so. It does not hand over a "watered-down result while pretending to do otherwise", and does not do something other than what was asked unless told to.
- **Source:** Claude's constitution, second version, https://www.anthropic.com/constitution, "Helpfulness", "Autonomous and multi-agent norms", "Declining to help", "The exemplary professional test". News post: https://www.anthropic.com/news/updating-claudes-constitution. 21 December 2026, read 24 December 2026. CC0, free to quote.
- **Kind:** Anthropic constitution
- **Current?** Yes, the current version; it replaces the January wording cited in sections A and E.

## Changes since the 30 October notes

- **Confirmed:** "Ask for short replies explicitly" and "pair with a reminder near the end" (Opus 5 page) still stand. The Opus 5.5 page adds nothing on length but says Opus 5 patterns remain a starting point.
- **Confirmed:** "after two failed corrections run `/clear`" and "Once SPEC.md exists, start a fresh session" are still on the current best-practices page, which is now written for Opus 5.5 and Fable 5.1.
- **Updated (model split):** The 30 October notes treat reply length as an Opus 5 issue. On current pages, Fable 5.1 has the opposite tendency: fewer updates, and sometimes a final message that covers only the last step. Anthropic says to remove instructions that keep its progress text brief and to ask for a closing recap that stands on its own. The "Cap only the final reply" note (April 23 postmortem) is consistent with this.
- **Added:** Opus 5.5's reports state what it did, found and needs; a "lead with the outcome" sample (Opus 5); the Concise output style as a worked definition of short replies with exceptions.
- **Added:** First-party mechanics of clickable questions (1 to 4 per call, 2 to 4 options, typed answers, unavailable in subagents) and the interview pattern.

## Where sources disagree

- **How many questions at once.** The claude.ai chat prompt for Opus 5.5 says to avoid more than one question per response and to try answering first. The "Finding your unknowns" article interviews one question at a time. The question tool takes up to four per call; the best-practices "interview me" pattern keeps asking until the spec is complete; the Cowork blog author asks for "as many clarifying questions as you have". The difference tracks the setting: casual chat versus planning a larger task.
- **Ask more or ask less.** The constitution and the autonomy research favour asking on genuine ambiguity: Anthropic trains Claude to pause rather than assume, and Claude asks more on complex tasks. The Opus 5.5 and Fable 5.1 pages give additions that make Claude ask less. Both pages limit those to unattended runs and say to leave them out (Opus 5.5) or accept asking (Fable 5.1) where a person is present.
- **Progress text and length by model.** Opus 5: replies run long, so prompt for concision. Fable 5.1: too few updates, so remove brevity instructions and ask for updates and a full closing recap. A single instruction may push the two models in opposite directions. Sonnet 5.5 sits with Fable on updates: remove lines that hold all findings for the end, and ask for set-point updates.
- **Checking in by model.** Sonnet 5.5 (low and medium effort) and Haiku 5.5 (long prompt, low effort) can stop or check in too early, and their pages give keep-working samples. Fable 5.1 sometimes asks permission for steps already covered. The best-practices page says keep-going lines tend to cause over-work on current models. The model pages limit their samples to the behaviour they describe.
- **Follow-up offers.** Fable 5.1's autonomy block says offering follow-ups after the task is done is fine, and its "Delivering work" block puts extra things noticed as suggestions at the end. The Concise style drops closing recaps, and the Opus 5.5 standing instruction counts offers to carry on as unwanted stops (in unattended runs). None of these covers a person's explicit rule against unprompted reminders; such a rule would be the person's own instruction.

## What first-party sources don't cover

- Co-writing personal pieces while keeping the person as the author (the closest are Anthropic's candidate guidance and the Learning output style). Searched: "claude.com resources writing with Claude keep your own voice drafts editing feedback article".
- What to do when a reviewer subagent's verdict conflicts with a choice the person already made. Only indirect guidance was found: the constitution's autonomy bullet, Fable 5.1's "reaffirms, that is their decision", and the subagent-report header.
- Unprompted reminders or to-do mentions. Nothing found beyond the follow-up-offer lines above.
- Whether output styles (Concise, Learning) or `askUserQuestionTimeout` are available in the Claude app's Cowork mode. Searched "Claude Cowork asks clarifying questions multiple choice before starting task support"; the Cowork pages don't mention output styles.
- Whether the claude.ai chat system prompt ("one question per response") applies in Cowork sessions. The page's metadata names claude.ai and the mobile apps only.
- Learning mode in Claude.ai: no current support page found (searched "support.claude.com learning mode Claude.ai style guided learning").

## Sources

- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices (live doc, read 31 October 2026)
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (live doc, read 31 October 2026)
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (live doc, read 31 October 2026)
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 (live doc, read 31 October 2026)
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (live doc, read 31 October 2026)
- Prompting Claude Sonnet 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5 (live doc, read 31 October 2026)
- Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5 (live doc, read 31 October 2026)
- Handle approvals and user input, https://code.claude.com/docs/en/agent-sdk/user-input (live doc, read 31 October 2026)
- Tools reference, https://code.claude.com/docs/en/tools-reference (live doc, read 31 October 2026)
- Choose a permission mode, https://code.claude.com/docs/en/permission-modes (live doc, read 31 October 2026; first ~100,000 characters read)
- Create custom subagents, https://code.claude.com/docs/en/sub-agents (live doc, read 31 October 2026; first ~100,000 characters read)
- Output styles, https://code.claude.com/docs/en/output-styles (live doc, read 31 October 2026)
- System prompts, Claude Opus 5.5, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5 (entries 27 October and 22 September 2026, read 31 October 2026)
- Claude's Constitution, https://www.anthropic.com/constitution (read 31 October 2026), and Claude's new constitution, https://www.anthropic.com/news/claude-new-constitution (22 January 2026) **24 December 2026:** the address now serves the second version, 21 December 2026 (section G; news: https://www.anthropic.com/news/updating-claudes-constitution).
- Trustworthy agents in practice, https://www.anthropic.com/research/trustworthy-agents (9 April 2026)
- Measuring AI agent autonomy in practice, https://www.anthropic.com/research/measuring-agent-autonomy (18 February 2026)
- Building effective agents, https://www.anthropic.com/engineering/building-effective-agents (19 December 2024)
- A field guide to Claude Fable 5: Finding your unknowns, https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns (6 July 2026)
- Best practices for getting started with Claude Cowork, https://claude.com/blog/best-practices-for-getting-started-with-claude-cowork (3 June 2026)
- Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork (live doc, read 31 October 2026)
- Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop (undated, © 2026, read 31 October 2026)
- Claude Code power user tips, https://support.claude.com/en/articles/14554000-claude-code-power-user-tips ("updated over a week ago", read 31 October 2026; checked, nothing used beyond confirming plan-mode re-planning advice)
- Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results (undated, © 2026, read 31 October 2026)
- Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index (23 February 2026)
- Anthropic Education Report: How University Students Use Claude, https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude (8 April 2025)
- Anthropic Economic Index report: Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report (24 March 2026)
- Anthropic Economic Index report: Cadences, https://www.anthropic.com/research/economic-index-june-2026-report (26 June 2026)
- Anthropic's approach to teaching and learning AI, https://claude.com/resources/articles/anthropics-approach-to-teaching-and-learning-ai (20 August 2026; read, not used: about Claude Academy, not Claude's working style)
- Guidance on Candidates' AI Usage, https://www.anthropic.com/candidate-ai-guidance (last updated 10 July 2025)
