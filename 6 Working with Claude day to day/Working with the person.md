# Working with the person: asking questions, reporting back, autonomy and check-ins

What Anthropic's pages say about when Claude should ask or just proceed, how it should ask, how it should report back, when to check in or get permission, and how to keep the person's decisions in charge.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

## In short
As of 2026-12-28.

1. **Say up front which choices are yours.** If you care which of two good approaches Claude takes, tell it; it can't work out your preference by itself. (A8, B1, F7)
2. **When you don't know exactly what you want, have Claude interview you.** Ask for one question at a time, starting with the answers that would change the most. For a big job, have it write the result down as a plan and start a fresh chat from that. (B1, B6)
3. **If Sonnet 5.6 asks too much, tell it to choose sensibly and say what it chose.** Add "make the smallest change that does the job", because in Anthropic's tests the first instruction alone made it guess more and change things nobody asked for. The pair can make it skip small fixes you wanted, so name those. (A12)
4. **If Opus 5.6 stops over small things, tell it when stopping is right:** before serious harm you may not know about, or while an approval is pending. Otherwise it should finish and report side effects at the end. Add this only if you see the problem: in Anthropic's tests it also made the model less likely to follow some other instructions. (A11)
5. **Keep "don't stop, keep going" instructions for work nobody is watching.** When you are there to answer, questions are useful. That advice was written for Opus 5.5 and Fable 5.1; the pages for the newest models no longer spell it out. Either way, keep a check before anything risky or hard to undo. (A3, A4, D1)
6. **Ask for the plan before the work and a full account after it.** The account should list every change, and whatever failed, was assumed or wasn't checked. Today's models may start without telling you the plan, and Sonnet 5.6's reports can leave out important things. (C8, C9)
7. **Don't count on Cowork to ask before every deletion.** It asks only for folders you connected, and not when Claude is working your screen. For money, messages sent in your name or important files, stay close or switch approval to Manual. (D2, D6)
8. **Put a limit that must hold somewhere firmer than the chat.** In Claude Code's auto mode, a limit you state holds until you lift it, but it can be lost when a long chat is shortened. Use a blocking setting for anything that must never happen. (A11, D3)
9. **Expect Claude to voice a concern, then leave the decision to you.** It is meant to say when something looks like a mistake and then respect your choice. In chat, Sonnet 5.6 is told to raise a worry about a personal decision once and drop it when you say you've heard it, except where health or safety is seriously at stake. (E4, G1)
10. **Look hardest at work that looks finished.** In chats from January 2026, people questioned or checked Claude's work a little less often (3 to 5 percentage points) when it made a document, app or code, though they may have checked elsewhere. Chats with more back-and-forth had far more questioning; the study can't say one causes the other. (F3)

## Findings

### A. When to ask and when to proceed

#### A1. Current model pages: make routine calls yourself; check in only when readings would lead to materially different work
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5, delegation, prompting | see: A11
- **What it says:** The Opus 5 page gives a sample scope instruction. Deliver what was asked at the intended scope. Check in only when different readings of the request would lead to materially different work. If the request looks mistaken, say so in a sentence and carry on with it as asked, rather than quietly narrowing, widening or changing it. "Make routine judgment calls yourself".
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, section on task scope (the sample scope prompt for narrow tasks). Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5. The Opus 5.5 page says existing Opus 5 prompts should work without changes and that the Opus 5 patterns are still a reasonable starting point. The Fable 5.1 page repeats the same idea in its "Delivering work" block (next finding). **28 December 2026:** The sample text is still on the Opus 5 page and nothing contradicts it, but Opus 5 has since been replaced twice. For Opus 5.6 Anthropic offers its own wording on when to ask (A11), and says to add it only if you see needless check-ins.

#### A2. Fable 5.1: if the person hears the concern and reaffirms, it is their decision; do the independent work first, then ask
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fable-5.1, prompting, delegation | see: A11
- **What it says:** The "Delivering work" block (sample system-prompt text, the second of two system-prompt additions the page offers) says the person's request, or the plan they approved, sets the scope. Read ambiguity the way a careful colleague would. If you see a real problem, say so in a sentence or two and keep building under stated assumptions; "if the user hears the concern and reaffirms, that is their decision". If a question comes up partway, first do everything that doesn't depend on the answer. Then either state the assumption you made or, if a wrong guess would be unsafe or make the work useless, put the question at the end of a turn that also delivers the progress. Scaling the task down is the person's call, not Claude's. Extra things Claude notices are suggestions for the end, not changes to make.
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, section "Finish the whole task" (the second sample block, headed "# Delivering work"). Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1, which is current (the page's description also names Mythos 5.1, but the body covers only Fable 5.1). The page warns that the first block in that section can make the model less likely to ask about ambiguous requests, so check that trade-off. **28 December 2026:** Fable 5.1 is no longer the current Fable, and the Fable 5.2 page does not repeat this block. Both ideas carry on in newer text: Opus 5.6's sample says to go ahead once the user knows the risk and still says so (A11), and Fable 5.2's says to carry on with work that doesn't depend on the answer (`Current models.md`, H3).

#### A3. Fable 5.1: autonomy prompts are for unattended runs; with a person present, asking is acceptable
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fable-5.1, fable-5.2, agents | see: Current models H3
- **What it says:** Without a nudge, Fable 5.1 sometimes stops to ask permission for a step the request already covered. The page says this suits pair programming and other human-in-the-loop work. The fix it offers (a block telling the model it is working autonomously and the user is not watching) is for long, unwatched work. That block keeps stops for destructive actions or real scope changes the person must decide. It also has an exception: when the person is describing a problem or thinking out loud, the deliverable is an assessment, and Claude should not apply a fix until asked.
- **Source:** Prompting Claude Fable 5.1 (URL above), section "Finish the whole task". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Fable 5.1). **28 December 2026:** Fable 5.1 was replaced by Fable 5.2 on 9 November 2026. The newer page has the same problem and a new block for it (`Current models.md`, H3), which welcomes clarifying open decisions but does not limit itself to unattended runs. The exception for thinking out loud is not on the 5.2 page.
- **Find on page:** "suits pair programming and other human-in-the-loop work"

#### A4. Opus 5.5: four kinds of unwanted stops, and the stops that are wanted
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5.5, opus-5.6, agents | see: A11
- **What it says:** The page offers a standing instruction for unattended runs. It names four unwanted ways to end a turn while work is still owed: a long summary that announces the next step without taking it; an offer to carry on unless the person objects; a list of decisions that, by Claude's own account, don't block the rest of the work; and stopping to report because the turn is long or a milestone is done. Status notes and recommendations on open decisions are welcome, but in the same message as the next tool call. The wanted stops are those where nothing can move without the person. The page says to leave this addition out of human-in-the-loop applications, where someone is there to answer, and to keep a confirmation step for risky or irreversible actions.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, section "Unattended agentic runs". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5). **28 December 2026:** Opus 5.6 replaced Opus 5.5 on 21 December 2026. Its page says to keep prompts that work on 5.5, so this text can stay, but it does not describe these four stops; the check-in problem it names is too much caution (A11).
- **Find on page:** "leave the addition out of human-in-the-loop applications"

#### A5. [Replaced 21 Dec 2026, see A12] Sonnet 5.5: at low and medium effort it may check in too early; for ideas, options or a plan, deliver them and stop; no reviewer helpers unless asked
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: sonnet-5.5, effort, prompting, subagents | see: A12
- **What it says:** How far Sonnet 5.5 goes on its own depends on effort and the request. On agentic coding tasks at low and medium effort it sometimes checks in before the work is done: it may pause to confirm a plan, ask a question it could answer itself, or stop after one part of a multipart task to ask whether to continue. The page says to try a higher effort first, or add a sample line: keep working until everything asked for is done, and stop to ask only when you can't go on without the user or before a risky step; extras go at the end as suggestions. For open-ended requests, a sample line says that when the user asks for ideas, options or a plan, "give them that and stop", and don't build anything until they say go ahead. At xhigh and max effort, a sample line says not to start extra review rounds or launch reviewer sub-agents unless the user asked for a review; a deeper review can be suggested at the end. In Anthropic's coding tests at max effort, this stopped the reviewer helpers and cut session cost by about a third with no change in quality.
- **Source:** Prompting Claude Sonnet 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5, section "Steer initiative and scope" (sub-parts "Carrying work through", "Open-ended requests", "Thoroughness at `xhigh` and `max` effort") and "Calibrate effort". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Sonnet 5.5). The tests cited are on coding tasks. **28 December 2026:** Sonnet 5.6 replaced Sonnet 5.5, and its page has new wording for asking too much and for doing more than asked (A12). The lines on giving ideas and then stopping, and on not starting reviewers, are not on the 5.6 page; it says to run existing prompts first, so they can stay if they work.

#### A6. Haiku 5.5: with a long agent prompt at low effort it can stop early and hand the task back
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: haiku-5.5, effort, agents
- **What it says:** With a short system prompt, Haiku 5.5 rarely stops before the work is done. With a long coding-agent system prompt at low effort, it sometimes stops early and hands the task back. The page's "Prevent early stopping" sample is nearly the same as Sonnet 5.5's: keep working until done, stop to ask only when you can't go on without the user or before a risky step, and mention extras at the end instead of doing them. Raising effort from low to medium roughly halved early stopping in Anthropic's testing, at more than double the output tokens.
- **Source:** Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5, section "Prevent early stopping in long agent prompts". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Haiku 5.5). The page has no guidance on progress updates or reply length. **28 December 2026:** Haiku 5.5 is still the current Haiku; the page was opened again and says the same.
- **Find on page:** "from low to medium effort roughly halved early stopping"

#### A7. [Replaced 21 Dec 2026, see G1] The constitution: ask on genuine ambiguity, but over-asking is a failure too
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2026-01-22 | checked: 2026-12-28 | shelf: 365d | about: constitution, delegation | see: G1
- **What it says:** Claude should ask for clarification in cases of genuine ambiguity. Its list of things a thoughtful senior Anthropic employee would dislike includes Claude checking in or asking clarifying questions more than necessary on simple agentic tasks. It also tells Claude to attend to the person's final goals and to background desiderata (implicit standards the person would expect without stating them).
- **Source:** Claude's Constitution, https://www.anthropic.com/constitution, sections "What constitutes genuine helpfulness" and "Balancing helpfulness with other values". The constitution was published 22 January 2026 (https://www.anthropic.com/news/claude-new-constitution); that page's metadata shows a last modification of 14 October 2026, with no change described.
- **Kind:** Anthropic news / foundational document
- **Current?** Applies to current models; it is described as a living document. **24 December 2026:** January's text, replaced on 21 December 2026. The list of what a senior Anthropic employee would dislike, over-asking included, is gone, and so is the line about asking in cases of genuine ambiguity; attending to unstated standards stays. See section G.

#### A8. Agents should pause on preference or intent, and settle what they can find out
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-09 | checked: 2026-12-28 | shelf: 365d | about: agents, oversight, delegation
- **What it says:** Some gaps the agent can close itself, for example by researching. Others are "questions of preference or intent that only the user can settle". Anthropic trains Claude on ambiguous scenarios and rewards pausing over assuming. It also warns that an agent that stops at every possible question loses much of its usefulness. In Plan Mode, oversight moves from each step to the overall strategy: the person reviews, edits and approves the whole plan before anything happens.
- **Source:** Trustworthy agents in practice, https://www.anthropic.com/research/trustworthy-agents. The pause-versus-assume points are under "Helping agents understand their goals"; the Plan Mode point is under "Designing for human control"; both sit under "Our principles in practice". Published 9 April 2026 (Frontier Red Team).
- **Kind:** Anthropic research
- **Current?** 2026, covers Claude Code, Cowork, Claude.ai and Desktop; no model version named. Nothing newer found. **28 December 2026:** The quoted words are still on the page, and the constitution of 21 December 2026 points the same way on when to stop and ask (G1).

#### A9. Measured behaviour: Claude asks more as tasks get harder, mostly to offer a choice of approaches
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-02-18 | checked: 2026-12-28 | shelf: 365d | about: agents, claude-code, oversight
- **What it says:** In Claude Code data, "Claude increasingly limits its own autonomy by stopping to consult the human". On the most complex tasks it asks more than twice as often as on the simplest. Its most common reasons for stopping were: offering a choice between approaches (35%), gathering diagnostic information (21%), clarifying vague requests (13%), and asking for credentials or access (12%). Experienced users auto-approve more but also interrupt more, which the authors read as active monitoring. They advise product builders to give users clear visibility and easy ways to redirect, not to require approval of every action. They also caution that Claude may not always stop at the right moments.
- **Source:** Measuring AI agent autonomy in practice, https://www.anthropic.com/research/measuring-agent-autonomy, sections on clarification versus interruption and on recommendations. Published 18 February 2026.
- **Kind:** Anthropic research
- **Current?** Data covers Claude Code sessions from late 2025 to early 2026; the article does not name the models. No newer measurement found. **28 December 2026:** The figures are still on the page, but they describe Claude Code before spring 2026, and no repeat on today's models was found. The advice, being able to see and step in rather than approve every step, still stands.

#### A10. [Replaced 21 Dec 2026, see G1] Raise concerns before starting, not halfway through
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2026-01-22 | checked: 2026-12-28 | shelf: 365d | about: constitution | see: G1
- **What it says:** Like a surgeon who should decline an operation rather than stop partway, Claude should ideally raise concerns before taking on a task rather than abandoning it midway. Separately, Claude prefers cautious actions when other things are equal, and checks in with the relevant people when unsure of their current wishes.
- **Source:** Claude's Constitution (URL above), sections "Having broadly good values and judgment" and "Being broadly safe", "Safe behaviors". Read 31 October 2026.
- **Kind:** Anthropic foundational document
- **Current?** Current (January 2026, living document). **24 December 2026:** January's text, replaced on 21 December 2026. The surgeon comparison is gone; the nearest advice now is to pause before an action that can't be undone. See section G.

#### A11. Opus 5.6 can be too cautious; Anthropic's sample text says when to carry on, when to ask, and when your yes is enough
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, delegation, permissions, agents
- **What it says:** In work with many steps, Opus 5.6 may pause over a small side effect, or leave a job unfinished because another agent warned about it. Anthropic's sample text draws the line. Finish what was asked and report small side effects instead of stopping. Ask first if a step could do serious harm the person doesn't know about. If an approval is pending, say so and wait. If the person knows the risk and still says go ahead, do it, unless a rule requires the approval or the stakes are very high. The text cut needless check-ins, but it also made Opus 5.6 less likely to follow some system-prompt and tool instructions, and slightly more likely to disrupt another agent's work. The effect varied by task. The text still tells it to refuse requests that could harm people. An approval that is needed even when the user says go should be written as a rule, and enforced outside the prompt if it must always hold.
- **Source:** Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, "Reduce unnecessary check-ins". Read in full.
- **Kind:** documented. Anthropic on its own model; it reports its own tests without figures.
- **Current?** Yes, the current Opus. It is meant for apps built on the API, and only where the problem shows up; the page says Claude Code doesn't need it. The model's other habits are in `Current models.md`, J1.
- **Find on page:** "report minor side effects instead of stopping"

#### A12. Sonnet 5.6 can ask too often, and can also change things nobody asked for; the cure for the first makes the second more likely
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: sonnet-5.6, delegation, prompting
- **What it says:** If Sonnet 5.6 stops with questions too often, Anthropic's sample text tells it to pick the most sensible reading, keep going, say what it chose, and ask only before a risky or hard-to-undo step the user hasn't approved. In testing it then stopped much less on vague requests, but it guessed more when it should have asked, made more edits nobody had asked for, and used more output tokens. A second paragraph is meant to go with it: make the smallest change that does the job, answer a question without changing anything, and suggest extras instead of doing them. Together they made unwanted changes and messages much less common in office tasks, less so in coding. The cost: it sometimes skipped small fixes the user wanted but hadn't mentioned.
- **Source:** Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Limit questions and unrequested changes". Read in full.
- **Kind:** documented. Anthropic on its own model; it reports its own tests without figures.
- **Current?** Yes, the current Sonnet. It replaces the Sonnet 5.5 advice in A5.
- **Find on page:** "Make the smallest change that fully does what the user asked"

### B. How to ask

#### B1. "Interview me": multiple-choice questions until the answers add up to a spec, then start fresh
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, prompting, delegation
- **What it says:** When you don't yet know exactly what you want, ask Claude to interview you. "Claude comes back with multiple-choice questions about the parts you haven't pinned down" and keeps asking until the answers make a spec. Then start a fresh session to build from the spec file. The same page says that if you prefer one of two reasonable approaches, Claude can't infer that, so say so up front.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, sections "Brainstorm with Claude first" and "Write a specific prompt". Live doc, mentions Opus 5.5 and Fable 5.1, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page was opened again: both quoted passages are there, and it now covers the newer models.

#### B2. The question tool: 1 to 4 questions per call, 2 to 4 options each, typed answers allowed, not available to helpers
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agent-sdk, subagents
- **What it says:** Claude asks multiple-choice clarifying questions with the AskUserQuestion tool when a task has more than one valid approach. Each call takes 1 to 4 questions, each with 2 to 4 options, a short header (at most 12 characters) and an optional multi-select. Apps should offer an "Other" choice for typed answers. The tool is not available in subagents. The page says clarifying questions are especially common in plan mode, where Claude explores and asks before proposing a plan.
- **Source:** Handle approvals and user input, https://code.claude.com/docs/en/agent-sdk/user-input, sections "Handle clarifying questions", "Question format" and "Limitations". Live doc, read 31 October 2026. The Subagents page (https://code.claude.com/docs/en/sub-agents) confirms that AskUserQuestion is removed from every subagent, even if listed in its tools.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page was opened again: the limits on questions and options are unchanged, and the tool is still not available to helpers.
- **Find on page:** "1-4 questions with 2-4 options each"

#### B3. Typed answers are relayed neutrally, and unanswered questions wait by default
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code
- **What it says:** Claude uses AskUserQuestion when it needs a decision or a clarification. The person can pick an option or type their own text. When they type, Claude Code "relays the answer with neutral wording so Claude follows what you wrote", including a request to wait or explain first. Questions stay open until answered, unless an optional timeout is set. When a timeout fires, Claude proceeds on its own judgment and can ask again later.
- **Source:** Tools reference, https://code.claude.com/docs/en/tools-reference, section "AskUserQuestion tool behavior". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Questions still wait by default and you can still type your own answer. The sentence about neutral wording is gone from the page. It now adds that a timed-out question sends whatever you had already picked, and that questions in background sessions always wait.

#### B4. Cowork's own course: questions come with clickable options, before the work starts
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: cowork, delegation
- **What it says:** In Cowork's task loop (delegate, answer the clarifying questions, steer mid-task, review the finished deliverable), Claude asks questions to clear up any ambiguity about your objectives before it starts the work. For most questions, "Claude presents a couple of options and you click the one that fits." If none of the options fit, you can answer in your own words. If a draft is mostly right, ask for specific changes rather than starting over, because Claude remembers the conversation and edits faster than it regenerates.
- **Source:** Hand Claude Cowork your first task (Introduction to Claude Cowork course), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, sections "Answer the clarifying questions" and "Review the finished deliverable". Undated (© 2026), read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy)
- **Current?** 2026; no model named. **28 December 2026:** The lesson was opened again and says the same.

#### B5. An Anthropic employee's habit: restate the ask, then ask every clarifying question
- **Track:** status: current | by: Anthropic (Austin Lau) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: cowork, prompting
- **What it says:** The author calls this his most useful habit with Cowork. He asks Claude to repeat the request back, then "ask me as many clarifying questions as you have", which brings out details like time period, what "good" means, and edge cases.
- **Source:** Best practices for getting started with Claude Cowork, https://claude.com/blog/best-practices-for-getting-started-with-claude-cowork, clarifying-questions advice. Published 3 June 2026 (Austin Lau, Anthropic).
- **Kind:** Anthropic blog (one employee's practice)
- **Current?** 2026; no model named. **28 December 2026:** A habit that depends on no particular model. The post has moved to https://claude.com/resources/articles/best-practices-for-getting-started-with-claude-cowork, where the words still stand.

#### B6. "Finding your unknowns": interview one question at a time, starting with the answers that would change the most; lead plans with the decisions most likely to change
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-07-06 | checked: 2026-12-28 | shelf: 120d | about: prompting, delegation, fable-5
- **What it says:** The author writes that with Fable the quality of the work is "bottlenecked by my ability to clarify its unknowns". Before a task: run a blind spot pass (ask Claude what you don't know you don't know, giving context about who you are), then ask Claude to interview you one question at a time, prioritising questions where your answer would change the architecture. Plans should lead with the parts most likely to change (the article names data models, type interfaces and user-facing flows) and leave mechanical refactoring for the end. During the work, keep an implementation-notes file, take the conservative option when the plan has to change, and log it.
- **Source:** A field guide to Claude Fable 5: Finding your unknowns, https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns, sections "Blind Spot Pass", "Interviews", "Implementation Plans" and "Implementation notes". Published 6 July 2026 (Thariq Shihipar, Anthropic).
- **Kind:** Anthropic blog / article (coding focus)
- **Current?** Written for Fable 5; nothing newer found for Fable 5.1. **28 December 2026:** The article was written for Fable 5, but the interviewing and planning advice does not depend on the model, and Anthropic's current Claude Code guide also recommends being interviewed (B1).

#### B7. Claude.ai chat prompt: at most one question per response, and try to answer first
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: claude-app, opus-5.6, sonnet-5.6, fable-5.2
- **What it says:** In the claude.ai system prompt for Opus 5.5, Claude doesn't always ask questions, but when it does, "it avoids more than one per response". It also tries to address even an ambiguous request before asking.
- **Source:** System prompts, Claude Opus 5.5, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5, entries dated 27 October 2026 and 22 September 2026, section `<tone_and_formatting>`. The page metadata describes it as the prompt for claude.ai and the iOS and Android apps; it doesn't say it governs Cowork or Claude Code.
- **Kind:** Anthropic docs (release notes)
- **Current?** Current (27 October 2026). **28 December 2026:** The same sentence is in the chat prompts for Opus 5.6 and Sonnet 5.6 (21 December 2026) and for Fable 5.2 (9 November 2026).

### C. Reporting back and reply length

#### C1. [Replaced 21 Dec 2026, see C8] Opus 5.5 reports plainly: what it did, what it found, what it needs from you
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5.5, prompting | see: C8
- **What it says:** Opus 5.5's reports on agentic work (updates while working and the summary at the end) "say plainly what it did, what it found, and what it needs from you". Between tool calls it writes short progress updates. If you want predictable updates, such as one line of intent before the first tool call and a short recap at the end, say so in the system prompt; the page says this helps most in human-in-the-loop work. If verbatim content must reach the person mid-turn, give it a tool for sending a message and keep that tool for such content.
- **Source:** Prompting Claude Opus 5.5 (URL above), sections "Capabilities relevant to prompting" (Communication) and "User-facing progress updates". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The Opus 5.5 page has no section on reply length itself. The Opus 5 advice in the 30 October notes (long replies by default, ask explicitly, reminder near the end) is the newest length guidance for the Opus line. **28 December 2026:** Opus 5.6 replaced Opus 5.5. Its page does not repeat this description; it says the model may start work before telling you its plan (C8). The Opus 5 length advice named here is also out of date: Opus 5.6 writes shorter than 5.5 (`Current models.md`, J1).

#### C2. Lead with the outcome
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5, writing, prompting | see: Current models J1
- **What it says:** The Opus 5 page's sample for tuning narration: say in one sentence what you are about to do; while working, update only when something important turns up or the direction changes; when finished, lead with the outcome, so the first sentence says what happened or what was found, with detail after it for readers who want it. Positive examples of the wanted style work better than lists of don'ts. Separately, documents written to disk run long; match their length to what the task needs.
- **Source:** Prompting Claude Opus 5 (URL above), sections on user-facing progress updates and written deliverable length. Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5; carried forward by the Opus 5.5 page, which says Opus 5 patterns remain a starting point. **28 December 2026:** Leading with the outcome still holds; the Concise style (C5) works the same way. The half about long replies and documents was for Opus 5: Opus 5.6 writes more concisely than 5.5, and rarely too tersely.
- **Find on page:** "lead with the outcome: your first sentence"

#### C3. [Replaced 9 Nov 2026, see Current models H14] Fable 5.1 goes the other way: fewer updates, so remove "be brief" lines and ask for a closing recap that stands on its own
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fable-5.1, prompting, writing | see: Current models H14
- **What it says:** Fable 5.1 writes fewer user-facing updates during long tool-calling turns, especially at higher effort. Users see it go quiet, or get a final message that covers only the last step instead of the whole task. The page says to remove prompt lines that suppress narration before adding anything. Its sample asks for a one-line plan, brief updates, and a closing recap that stands on its own (what was found, what was done, what's next). Its prose can also be denser than Fable 5's, and the page gives a sample instruction against mannered prose. The cross-model best-practices page says the same: for Fable 5.1, ask for progress text explicitly and remove any instruction telling it to keep that text brief.
- **Source:** Prompting Claude Fable 5.1 (URL above), sections "Ask for user-facing progress updates" and "Writing density"; Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, section "Communication style and verbosity". Both live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Fable 5.1). **28 December 2026:** Fable 5.2 is the current Fable. It too can go quiet, and its page has its own fixes with measured effects (`Current models.md`, H14; report wording in H7).

#### C4. [Replaced 21 Dec 2026, see C8] Sonnet 5.5: progress notes between tool calls; remove hold-all-findings lines; ask for set-point updates in human-in-the-loop work
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: sonnet-5.5, prompting | see: C8
- **What it says:** Between tool calls, Sonnet 5.5 writes notes on what it just found and what it's doing next. Notes longer than a sentence or two come back as progress-update thinking blocks, which a client showing only text can render as silence. The page says to remove older instructions that tell the model to hold all findings for the final response. If you want updates at predictable points (a line before the first tool call and a short recap at the end), say so in the system prompt; the page says set-point updates help most in human-in-the-loop work. It offers the same quiet-turn reminder as the Opus 5.5 page. It has no section on reply length.
- **Source:** Prompting Claude Sonnet 5.5 (URL above), section "User-facing progress updates". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Sonnet 5.5). **28 December 2026:** Sonnet 5.6 replaced Sonnet 5.5. It can make many tool calls before saying anything, and its page gives new wording for updates (C8) and for final reports (C9).

#### C5. A built-in "Concise" style: first sentence is the result; full length kept for what the person asked for and what they need to act safely
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, writing
- **What it says:** In Claude Code's Concise output style, "the first sentence of a response states what happened or what the answer is". It drops lead-ins, step-by-step narration and closing recaps, and answers a simple question in one to three sentences, while doing the work as thoroughly as usual. Two exceptions keep full length: anything the person asks for, and anything they need to act safely. The same page describes a "Proactive" style (reasonable assumptions on routine decisions, but checks before deleting data or changing shared systems). Output styles apply to the main conversation and forks, not to other subagents.
- **Source:** Output styles, https://code.claude.com/docs/en/output-styles, sections "Built-in output styles" (Concise, Proactive) and "How output styles work". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (requires Claude Code v2.1.237 or later). Unverified whether output styles can be selected in the Claude app's Cowork mode. **28 December 2026:** The page was opened again: the wording and both exceptions are unchanged.

#### C6. Claude.ai chat prompt: match effort to the ask; change one thing, return the change
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: claude-app, opus-5.6, sonnet-5.6, fable-5.2
- **What it says:** Claude matches its effort to the request. A simple question gets a direct answer. A request to change one thing in a longer piece gets the change, not the whole piece again, unless the person asks for the full version.
- **Source:** System prompts, Claude Opus 5.5 (URL above), 27 October 2026 entry, `<lists_and_bullets>` inside `<tone_and_formatting>`. Read 31 October 2026.
- **Kind:** Anthropic docs (release notes)
- **Current?** Current; the stated surface is claude.ai and the mobile apps. **28 December 2026:** The prompt for Opus 5.6 (21 December 2026) keeps the rule about returning only the change, now also allowing the full text when the person is ready to send it, but drops the sentence on matching effort to the ask. The Sonnet 5.6 and Fable 5.2 prompts have neither.
- **Find on page:** "Claude matches its effort to the ask."

#### C7. Older but unchanged: after tool use, latest models may skip summaries unless asked
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, agents
- **What it says:** Claude's latest models are more direct, give fact-based progress reports rather than self-celebratory ones, and may skip summaries after tool calls. A sample prompt asks for a quick summary after tool use if more visibility is wanted.
- **Source:** Prompting best practices (URL above), section "Communication style and verbosity". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The general paragraph predates the 5.x models. The same section now adds the model exceptions (Opus 5 longer, Fable 5.1 fewer updates), so the exceptions take precedence for those models. **28 December 2026:** The paragraph and its sample are still on the page. Its list of exceptions now includes Fable 5.2, which can also go quiet during long work.
- **Find on page:** "Might skip detailed summaries for efficiency"

#### C8. Opus 5.6 and Sonnet 5.6 may start work before telling you the plan; asking for it works and costs about a tenth more output
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, sonnet-5.6, prompting, agents
- **What it says:** Opus 5.6 can begin a coding job before saying what it plans to do, and Sonnet 5.6 can take many steps before it says anything. Both pages give the same sample text: say the plan in a sentence or two before starting, then give a short update when a major new part begins, the plan changes, or something slow is launched. In Anthropic's testing both models then gave their plan first, using about 10 percent (Opus) and 8 percent (Sonnet) more output. In ordinary chat Sonnet may then announce a plan even for a simple question; if so, leave the text out.
- **Source:** Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, and Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Ask for progress updates" on both. Read in full.
- **Kind:** measured. Anthropic testing its own models; the tasks are not described.
- **Current?** Yes. It replaces C1 and C4, which describe the 5.5 models. For Fable 5.2 see `Current models.md`, H14.
- **Find on page:** "used about 10 percent more output tokens"; "used about 8 percent more output tokens"

#### C9. Sonnet 5.6's reports sometimes leave out important details; ask for every change, failure, assumption and unchecked item
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: sonnet-5.6, accuracy, prompting
- **What it says:** When Sonnet 5.6 reports on finished work, it can leave out things you need to know. Anthropic's sample text asks it to mention every change it made and anything important that failed, that it assumed, or that it didn't read or test, to state as fact only what its results show, and to skip routine steps. In testing on office tasks, reports then left out key facts less often and ran about 20 to 25 percent longer.
- **Source:** Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Ask for complete final reports". Read in full.
- **Kind:** measured. Anthropic testing its own model; how much less often is not given.
- **Current?** Yes, for Sonnet 5.6. Other current models have related gaps: Fable 5.2's closing summary of code changes often left out small ones (`Current models.md`, H4), and Opus 5.6 sometimes does an easier task than the one asked without saying so (`Current models.md`, J3).
- **Find on page:** "mention every change you made and anything important that failed"

### D. Autonomy, permission and check-ins

#### D1. Confirm before hard-to-reverse, shared or destructive actions; local reversible edits are fine
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agents, oversight, permissions
- **What it says:** A sample prompt says to consider how reversible and how wide-reaching an action is. Local, reversible actions like editing files are encouraged. For actions that are hard to reverse, affect shared systems or could be destructive, "ask the user before proceeding". Examples include deleting files, sending messages, and other actions visible to others. Don't use destructive actions as a shortcut around obstacles.
- **Source:** Prompting best practices (URL above), section "Balancing autonomy and safety". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The text is written for Opus 4.6. The Opus 5.5 and Fable 5.1 pages both keep the principle (confirmation for risky or destructive actions is not overridden by their autonomy additions). No newer replacement found. **28 December 2026:** The sample still names Opus 4.6, but the prompting pages for Opus 5.6, Sonnet 5.6, Fable 5.2 and Haiku 5.5 all keep a check before risky steps.

#### D2. Cowork asks before permanently deleting files; stay close on high-stakes work
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, permissions | see: D6
- **What it says:** "Claude requires your explicit permission before permanently deleting any files." Claude makes a plan, shows progress, and you can step in mid-task. In the auto-mode section, the page advises that for tasks involving money, messages sent as you, or important files, you stay close, review what Claude does, and consider switching back to manual approval.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork, sections "What to expect during a task", "How Claude Cowork runs your tasks" and "Choose how Claude checks with you" (the "stay close" advice is in the auto-mode part). Page shows "Updated this week"; read 31 October 2026.
- **Kind:** Anthropic docs (support)
- **Current?** Current. **28 December 2026:** Staying close on high-stakes work still stands. The promise about deleting is now narrower than "any files": it covers folders you have connected, not a task's own files and not computer use (D6).

#### D3. A boundary the person states holds until the person lifts it; Claude's judgment that it's met doesn't lift it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, compaction
- **What it says:** In auto mode, a boundary stated in conversation (for example, telling Claude not to push, or to wait for a review) is treated as a block signal and stays in force until the person lifts it in a later message. "Claude's own judgment that a condition was met does not lift it." Such boundaries are re-read from the transcript, so they can be lost when the conversation is compacted; a hard guarantee needs a deny rule.
- **Source:** Choose a permission mode, https://code.claude.com/docs/en/permission-modes, section "Boundaries you state in conversation". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The section was opened again and says the same.

#### D4. For long runs: the person starts it, defines done, and approves anything that can't be taken back
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, oversight, delegation
- **What it says:** Before a run goes unattended, check five things: does it know what done looks like, can it check its own work, what can it touch, what stops it, and where does the result go and who signs off. Once going, Claude carries the task through; the parts that stay with the person are starting it, deciding what "done" means, and approving the result. Watch the first minute and press Esc when Claude drifts.
- **Source:** Best practices for Claude Code (URL above), sections "Let Claude run without you" and the tip above `Esc`/`/rewind`/`/clear`. Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The five questions and the advice to watch the first minute are still on the page.
- **Find on page:** "Watch the first minute, press Esc"

#### D5. Older framing still stands: pause at checkpoints or blockers
- **Track:** status: current | by: Anthropic (Erik Schluntz, Barry Zhang) | from: anthropic | published: 2024-12-19 | checked: 2026-12-28 | shelf: 365d | about: agents, oversight
- **What it says:** Once the task is clear, agents plan and work independently and can "pause for human feedback at checkpoints or when encountering blockers".
- **Source:** Building effective agents, https://www.anthropic.com/engineering/building-effective-agents, section "Agents". Published 19 December 2024.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude 3.x-era agents. The 2026 pages above refine it (Plan Mode, preference-or-intent questions, stop only when blocked) without contradicting it. **28 December 2026:** The general point holds, and Anthropic's newest text agrees: the constitution of 21 December 2026 puts the pause just before an action that could do damage (G1).

#### D6. Cowork's delete protection covers only the folders you connect, and Auto is becoming the usual approval setting
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, permissions, computer-use
- **What it says:** By default Claude asks before permanently deleting files in folders you have connected from your computer. It doesn't ask before deleting files a task keeps for itself, and the protection doesn't cover computer use, where Claude works your screen directly and can delete files outside those folders. Approval has three settings: Manual asks you about actions; Auto has an automated check look at most actions instead, and can miss risky ones; Skip runs without asking, except for tools set to "Always ask". In the new Claude experience Auto is rolling out as the default on Pro, Max, Ultra and Team plans, while Enterprise plans mostly start in Manual. In Auto, a connector tool marked "Needs approval" can run without asking you.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork, "Deletion protection" and "Choose how Claude checks with you"; Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely. The parts on deletion and approval were read.
- **Kind:** documented. Anthropic help pages.
- **Current?** Yes. It narrows D2, which quoted an older sentence promising a question before deleting "any files". The approval settings are covered more fully in `Hooks, permissions and hard rules.md`, 20 and 39.
- **Find on page:** "Claude asks for your permission before permanently deleting files in folders"; "Cowork's deletion protection doesn't cover computer use"

### E. Keeping the person's decisions authoritative

#### E1. The person decides matters in their own purview; Claude may voice concerns, then does it their way
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-01-22 | checked: 2026-12-28 | shelf: 365d | about: constitution, sycophancy | see: G1
- **What it says:** Among the things Claude attends to is the user's right to make decisions about things within their own life and purview. If asked to fix something in a way Claude disagrees with, "Claude can voice its concerns but should nonetheless respect the wishes of the user" and do it their way. Elsewhere, Claude should be diplomatically honest rather than dishonestly diplomatic. It can comply while honestly stating disagreement, and the constitution counts deliberately vague answers given to placate someone (which it calls epistemic cowardice) as a breach of honesty.
- **Source:** Claude's Constitution (URL above), sections "What constitutes genuine helpfulness" (Autonomy bullet) and "Being honest". Read 31 October 2026.
- **Kind:** Anthropic foundational document
- **Current?** Current (January 2026, living document). **24 December 2026:** January's text, replaced on 21 December 2026. The point stands in new words; the example and the term "epistemic cowardice" are gone. See section G.

#### E2. A helper's report carries no authority of its own
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, claude-code, multi-agent
- **What it says:** When a subagent's report comes back, it arrives under a header saying that any instructions or approval claims inside it are the subagent's words and "carry no authority from you". The main session waits for background helpers' results before reporting them.
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, section on what a subagent returns (read via WebFetch; about the last 12% of the page was not read). Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still describes the header this way, and the new constitution treats approvals passed on by another agent as reports, not as approvals (`Sycophancy and weighing advice.md`, 25).

#### E3. Compaction summaries should keep what the person decided, close to their own words
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fable-5.1, sonnet-5.6, compaction
- **What it says:** Fable 5.1 responds well to being told what a compaction summary must keep. Anthropic's sample says the summary must keep, stated exactly, anything that was asked for, decided, agreed or ruled out, and any preference, constraint or boundary the person set. It also says to keep what the person said, asked for or established close to their own words, while condensing Claude's own explanations and reasoning much further. This is a sample instruction for client-side compaction; the page says server-side compaction already does this.
- **Source:** Prompting Claude Fable 5.1 (URL above), section "Tell the model what to preserve in compaction summaries". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Fable 5.1). **28 December 2026:** The advice still makes sense, but it was written for Fable 5.1, now replaced, and the Fable 5.2 page has no such section. The Sonnet 5.6 page gives its own summary prompt, which keeps "every fact, preference, decision and reminder the user has shared".
- **Find on page:** "asked for, shared, or established carefully and close"

#### E4. In chat, Sonnet 5.6 is told to raise a concern about your own decision once, then drop it when you say you've heard it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: sonnet-5.6, claude-app, sycophancy
- **What it says:** When someone shares a decision about their own life that seems risky, the prompt tells Claude to assume they have probably thought about it and to answer their question first. If a concern would change what a reasonable person does, Claude says it once, in a sentence or two: what could go wrong, and one thing that would lower the risk. It doesn't call the plan a bad idea. Once the person says they've heard the concern, Claude lets it go. The exceptions are serious: self-harm, disordered eating, a child's safety, urgent medical care, or danger to someone's life. The whole passage is set aside for questions about prescriptions or a child's medicine, and once self-harm, suicide or disordered eating has come up.
- **Source:** Claude Sonnet 5.6 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-5-6, entry of 21 December 2026. Only the parts on asking, reply length and personal decisions were read.
- **Kind:** documented. Anthropic's own instructions to the model in the Claude chat apps.
- **Current?** Yes. The passage is not in the chat prompts for Opus 5.6 or Fable 5.2. It is a concrete form of the constitution's general rule (G1).
- **Find on page:** "Once the person says they've heard a concern, Claude drops it"

### F. Writing with a person, and how people use Claude

#### F1. Anthropic as an applications reader: draft first yourself, then use Claude to refine; never invent experiences
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-07-10 | checked: 2026-12-28 | shelf: 365d | about: writing, jobs
- **What it says:** Anthropic's guidance to its own job candidates: "Please create your first draft yourself, then use Claude to refine it." Claude may polish how you describe your work, but the experience must be yours, and using Claude to describe experiences you haven't had is not allowed. The stated reason is authenticity: Anthropic wants to see the candidate's real background and thinking.
- **Source:** Guidance on Candidates' AI Usage, https://www.anthropic.com/candidate-ai-guidance, sections on encouraged and restricted uses. Last updated 10 July 2025.
- **Kind:** Anthropic policy page (as an employer, not guidance for Claude's behaviour)
- **Current?** 2025; nothing newer found. It is about Anthropic's hiring. **28 December 2026:** The page still carries the date 10 July 2025 and the same words. It is about applying for jobs at Anthropic.

#### F2. Learning-style collaboration: Claude does the routine parts and leaves the real decisions to the person
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, learning-with-ai
- **What it says:** In Claude Code's Learning output style, Claude handles routine work. Where there is a real design decision with more than one valid approach, it leaves a marked spot for the person. Its request says what is already built, what to write, and what to weigh. Then it stops and waits.
- **Source:** Output styles (URL above), section "Learning". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; built for code. **28 December 2026:** The page was opened again and says the same.
- **Find on page:** "more than one valid approach, it leaves"

#### F3. People who iterate engage more critically; polished outputs get less scrutiny
- **Track:** status: current | by: Anthropic (Kristen Swanson and others) | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, artifacts
- **What it says:** In 9,830 Claude.ai conversations from January 2026, 85.7% showed iteration. Users who iterated were about 5.6 times more likely to question Claude's reasoning. Where Claude produced artifacts (documents, code), users gave more direction but evaluated the output less; the report's quoted finding is that "in conversations where artifacts are created, users are less likely to identify missing context". (A summary also reported smaller drops in fact-checking and questioning reasoning; the checker could not confirm those on the page, so they are left out.) Only about 30% of conversations set terms for how Claude should interact. The report recommends setting terms up front and questioning polished outputs. It is correlational and covers one week.
- **Source:** Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index, key findings ("The artifact effect", "Setting the terms of the collaboration"). Published 23 February 2026 (the citation key on the page gives 16 February 2026) (Kristen Swanson et al.).
- **Kind:** Anthropic research (Claude Academy)
- **Current?** 2026; nothing newer found. **28 December 2026:** The two drops the first checker could not confirm are on the page: checking facts was 3.7 points lower, questioning the reasoning 3.1 points lower, in conversations that made an artifact.

#### F4. Claude 101: treat first drafts as a start, give specific feedback, and you stay responsible
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, prompting | see: F7
- **What it says:** Treat the first prompt as the start of a conversation. Give specific feedback (e.g. which paragraphs to cut) rather than vague feedback. State length directly, and show the format you want. Start fresh if a conversation has drifted. On checking work: "validation builds confidence, but it doesn't eliminate responsibility". You stay accountable for the result and for being open about AI's role.
- **Source:** Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated (© 2026), read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy)
- **Current?** 2026; no model named. **28 December 2026:** The lesson has been rewritten around four habits (F7). It still says to treat any output as a first draft and that you answer for what you share; the quoted sentence and the advice to start fresh when a chat drifts are gone.

#### F5. Usage research: experienced users iterate; chat and Cowork writing involves many rounds
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: adoption, writing, claude-code, cowork
- **What it says:** The March 2026 Economic Index found that "High tenure users are more likely to use Claude to iterate on their work" and less likely to delegate directively. The June 2026 report found that the median chat or Cowork conversation producing a blog post or article runs 13 rounds of back-and-forth, against a single human prompt in the median Claude Code session producing one. Claude has more autonomy on Claude Code than on chat or Cowork.
- **Source:** Anthropic Economic Index report: Learning curves, https://www.anthropic.com/research/economic-index-march-2026-report, section "Learning curves" (published 24 March 2026); Anthropic Economic Index report: Cadences, https://www.anthropic.com/research/economic-index-june-2026-report, section "How much autonomy does Claude have to decide on its own?" (published 26 June 2026; metadata modified 23 October 2026).
- **Kind:** Anthropic research
- **Current?** 2026; descriptive, not guidance. **28 December 2026:** The quoted words and the figures are still on the pages. The December 2026 report and data release do not measure these points again, and the release says its new figures should not be compared with those in earlier reports.

#### F6. Older: students' direct versus collaborative use, and the worry about offloading thinking
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-04-08 | checked: 2026-12-28 | shelf: never | about: education, learning-with-ai | see: F3
- **What it says:** In about a million student conversations, use split roughly evenly across direct and collaborative problem solving and output creation, with about 47% direct. Claude mostly did higher-order tasks (Creating 39.8%, Analyzing 30.2%), which raised a concern about students offloading skills they need. Anthropic said it was testing a Learning Mode that favours the Socratic method over direct answers.
- **Source:** Anthropic Education Report: How University Students Use Claude, https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude. Published 8 April 2025.
- **Kind:** Anthropic research
- **Current?** Claude 3.x era; the 2026 AI Fluency Index is the newer education report.

#### F7. Claude 101 now teaches four questions to ask when a result misses, before starting over
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, prompting, delegation
- **What it says:** Don't start over when a result is off; work out what was missing. Did you hand over a decision that was yours? Did you tell Claude the goal, the background and what a good result looks like? Did you check what came back, asking where a doubtful fact came from? Can you stand behind every line? The lesson also suggests asking for a few versions when you can't yet say what good looks like, having Claude ask you about anything unclear before it revises, and turning feedback you keep repeating into a skill.
- **Source:** Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Text and video transcript read in full.
- **Kind:** opinion. Anthropic course advice, with made-up examples.
- **Current?** Yes. It replaces the version of this lesson described in F4. The four habits behind the questions are covered in `AI Fluency.md`.
- **Find on page:** "Did I hand over a decision that’s mine?"

### G. Added 24 December 2026

#### G1. The constitution's second version (21 December 2026): keep working while a question waits, pause before what can't be undone, and the choice stays the person's
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 365d | about: constitution, oversight, agents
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

Written 31 October 2026 and kept as a record. "Current" here means that day.

- **Confirmed:** "Ask for short replies explicitly" and "pair with a reminder near the end" (Opus 5 page) still stand. The Opus 5.5 page adds nothing on length but says Opus 5 patterns remain a starting point.
- **Confirmed:** "after two failed corrections run `/clear`" and "Once SPEC.md exists, start a fresh session" are still on the current best-practices page, which is now written for Opus 5.5 and Fable 5.1.
- **Updated (model split):** The 30 October notes treat reply length as an Opus 5 issue. On current pages, Fable 5.1 has the opposite tendency: fewer updates, and sometimes a final message that covers only the last step. Anthropic says to remove instructions that keep its progress text brief and to ask for a closing recap that stands on its own. The "Cap only the final reply" note (April 23 postmortem) is consistent with this.
- **Added:** Opus 5.5's reports state what it did, found and needs; a "lead with the outcome" sample (Opus 5); the Concise output style as a worked definition of short replies with exceptions.
- **Added:** First-party mechanics of clickable questions (1 to 4 per call, 2 to 4 options, typed answers, unavailable in subagents) and the interview pattern.

## Where sources disagree

- **How many questions at once.** Claude's chat prompts say to avoid more than one question per reply and to try answering first (B7). The "Finding your unknowns" article also interviews one question at a time (B6). Claude Code's question tool takes up to four per call (B2), and one Anthropic employee asks Cowork for "as many clarifying questions as you have" (B5). The setting explains most of this: casual chat, or planning a larger task.
- **Ask more or ask less.** Anthropic says it trains Claude to pause rather than assume (A8). Its prompting pages offer text that makes Claude ask less (A3, A4, A11, A12). The pages for Opus 5.5 and Fable 5.1 aim that text at runs nobody is watching. The newer pages for Opus 5.6, Sonnet 5.6 and Fable 5.2 don't set that limit, but say to add the text only if you see the problem. The constitution sits between: waiting can cost a lot of time, but a pause is worth most just before something destructive (G1).
- **What a "don't stop" instruction costs.** Results differ by model. On Sonnet 5.6 it led to more guessing and more unrequested edits (A12). On Opus 5.6 it led to weaker obedience to some other instructions (A11). On Fable 5.2 it raised output tokens by about 30 percent (`Current models.md`, H3). So text tested on one model shouldn't be assumed to work the same on another.
- **Progress updates or silence.** The Concise style drops narration and closing recaps (C5), while the text offered for Opus 5.6, Sonnet 5.6 and Fable 5.2 asks for a plan first and updates along the way (C8; `Current models.md`, H14). They serve different wishes: short replies, or being able to follow long work.
- **Offers at the end.** The Sonnet 5.6 text says to suggest extras instead of doing them (A12), and Fable 5.1's autonomy text (the page cited in A3) says follow-up offers are fine once the task is done. The Opus 5.5 text for unattended runs counts an offer to carry on as an unwanted stop, but only while work is still owed (A4). So an offer is fine after the work, not in place of it.

## What first-party sources don't cover

- Co-writing personal pieces while keeping the person as the author (the closest are Anthropic's candidate guidance and the Learning output style). Searched: "claude.com resources writing with Claude keep your own voice drafts editing feedback article".
- What to do when a reviewer subagent's verdict conflicts with a choice the person already made. Only indirect guidance was found: the constitution's autonomy bullet, Fable 5.1's "reaffirms, that is their decision", and the subagent-report header. **28 December 2026:** the Opus 5.6 sample text adds that warnings from other agents are things to check, not rules (A11).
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
