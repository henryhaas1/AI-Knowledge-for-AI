# Delegating and preparing tasks

What Anthropic says about getting a task ready and handing it to Claude, especially longer or agentic work: deciding what to hand over, writing the brief, planning and questions before the work starts, steering while it runs, checking what comes back, turning repeated work into a standing setup, and keeping long work on track across sessions. This matters for any project run with Claude (a history paper, a physics project, a class, a coding app). Most bad results trace back to the hand-off: what Claude was told, what it could reach, and whether anyone could tell when it was done.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

## Contents

- Findings
  - A. Deciding what to hand over
  - B. What a good brief contains
  - C. Before Claude starts: plans and questions
  - D. While it runs: steering and check-ins
  - E. Defining "done" and checking the result
  - F. Turning repeated work into a standing setup
  - G. Long tasks and work that spans sessions
  - H. Shared work: writing things down, roles and a goal
  - Added after the first check: A7, B10, C6, C7, C8, F7, F8
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

Related files from 31 October 2026 that this one does not repeat: `Working with the person.md` (when to ask, clickable questions, reporting back, autonomy), `Long chats and context.md` (fresh sessions, compaction, hand-off contents), `Subagents.md` (briefing a helper), `Skills.md`, `Judging subjective work.md` (reviewers and evidence), `Testing changes (evals).md`.

## Findings

### A. Deciding what to hand over

#### A1. Chat is for thinking with Claude; delegating is for whole pieces of work that end in a real deliverable
- **What it says:** The Cowork course's first lesson sums it up as: chat is for thinking with Claude, Cowork is for delegating to Claude, Code is for building software. Chat is turn by turn, and you stitch the steps together. Delegation means describing an outcome and having Claude plan, do and deliver the whole thing. The biggest shift for new users is to stop typing a question, reading the answer and following up, and instead reach for Claude "for the work you'd normally do yourself, not the work you'd normally ask about". The "Choosing between Claude Cowork or Chat" tutorial gives a four-row table: your goal (still working it out vs. clear deliverable), the work (a few turns vs. multi-step, multi-source or long), your role (present every turn vs. describe once, check back), the output (text you read vs. a finished file or an action).
- **Source:** What is Claude Cowork (Introduction to Claude Cowork, lesson 1), https://academy.claude.com/courses/introduction-to-claude-cowork/what-is-cowork, sections "What Cowork actually is" and "Chat, Cowork, and Claude Code"; Choosing between Claude Cowork or Chat, https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat. Both undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** No model named. The split between "chat" and "Cowork" as two places to choose from is being removed (see A2), but the difference between thinking and delegating still stands.
- **Bears on:** Before starting, decide which kind of request this is. "Help me figure out my thesis" is thinking. "Read these 12 sources and build an annotated bibliography in this format" is delegation, and it needs a brief (section B).

#### A2. Chat and Cowork are now being merged into one conversation, so you no longer pick a mode first
- **What it says:** A new support article says chat and Cowork are "merged into a single conversation". Claude decides which tools to use. Quick questions get quick answers; larger work (research, reports, spreadsheets, decks) comes back as finished files. The rollout is staged: Pro, Max and Ultra on web, desktop and mobile first; on Team (beta) and Enterprise plans, it is available where the setting "Chat and Cowork unified" is turned on. If your message box still shows separate Chat and Cowork options, you don't have it yet. The article's advice for a task: include your desired outcome, the format, and the inputs Claude will need. Longer agentic tasks use more of your plan's usage.
- **Source:** Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude. Page shows "Updated over a week ago", read 9 November 2026.
- **Kind:** Support article
- **Current?** New since the 31 October research (not in its sources). The Cowork course's first lesson already notes that in some app versions Cowork has its own tab and in others you describe the task in a normal conversation; the tutorial videos and the lesson 4 transcript show only the tab.
- **Bears on:** The brief matters more, not less (helper's inference): since Claude decides how big a job your message is, saying "I want a finished file" or "just a quick answer" tells it which (the Get started article makes the same point; see B4).

#### A3. Good tasks to hand over: several steps, real files, several tools, repeated, and easy for you to judge
- **What it says:** The course names three patterns that suit delegation: multi-step (gather, compare, draft, format), file-based (real files in, a real file out), and multi-tool (the lesson lists Gmail, Slack, the M365 suite, your calendar and your CRM). An Anthropic employee's blog post lists five ingredients; a good task hits a few, not all: multiple inputs; a file as output; repetition (the sweet spot, since it can be scheduled); a known quality standard you can judge quickly; and "The middle is the boring part": you do the thinking at the start (what you want) and the end (whether it's right), and hand off the extracting, compiling, reconciling and reformatting in between. Common mistakes: using chat for everything, or using delegation for quick questions.
- **Source:** What Claude Cowork can do for you (lesson 3), https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, section "What makes a task right for Claude Cowork" (undated, © 2026). Best practices for getting started with Claude Cowork, https://claude.com/blog/best-practices-for-getting-started-with-claude-cowork, section on the five ingredients. 3 June 2026, Austin Lau. Both read 9 November 2026.
- **Kind:** Academy course lesson; news (claude.com blog, one employee's practice)
- **Current?** 2026; no model named. The 31 October research used this blog post only for its clarifying-questions habit (see `Working with the person.md`, B).
- **Bears on:** "Known quality standard" is the one most worth checking before you delegate. If you can't tell a good result from a bad one quickly, the task needs a clearer definition of done first (section E). (Helper's inference.)

#### A4. Before involving Claude, know your goal and what success looks like; then split the work and decide who does each part
- **What it says:** The AI Fluency course calls this "Delegation", with three parts. Problem awareness: know what you are trying to make or solve and what success looks like, before bringing AI in. Platform awareness: know what different AI tools are good and bad at. Task delegation: split the work and decide, piece by piece, what you do, what you do together with Claude, and what Claude does on its own. It also says the most effective AI users are experts in their field first. The project-planning lesson has you start a chat, share the idea, "invite Claude to ask you some questions" until the vision is clear, list the major tasks, discuss each one (which skills it needs, where human strengths matter, where Claude helps most), and save the plan.
- **Source:** A closer look at Delegation, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-delegation; Project planning and Delegation, https://academy.claude.com/courses/ai-fluency-framework-foundations/project-planning-and-delegation (AI Fluency: Framework and foundations). Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Model-agnostic framework. No sign of replacement.
- **Bears on:** The lesson's exercise ends with a saved project plan listing the major tasks and the delegation decision for each. For a big school project, marking each line as "me", "together" or "Claude" is one way to write those decisions down (helper's format, not the lesson's).

#### A5. For builders: delegate implementation hardest, keep judgment, and write "done" tests before building
- **What it says:** The AI Fluency for builders course lists six stages of building something: empathy (what users need), design, architecture, implementation, judgment (is it actually good?) and shipping. It rates AI strongest at implementation and weakest at empathy and judgment, so it says to delegate implementation the most and keep judgment in your hands. Its first exercise asks for three things before any code: a one-page problem brief (who the users are, what they need, what a great solution feels like, real constraints), a delegation plan (one row per stage, choosing AI does it and you check, you work it together, or AI acts inside limits you set), and five to seven acceptance tests. Each test must be concrete enough "that a stranger could tell you" whether the product passes. Its good example: a patient with a basic smartphone can find the current wait time in under 30 seconds without creating an account. Its bad example: a line saying the system is easy to use.
- **Source:** Delegation & the builder's toolkit (AI Fluency for builders), https://academy.claude.com/courses/ai-fluency-for-builders/delegation-the-builder-s-toolkit. Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Model-agnostic.
- **Bears on:** The "stranger test" works outside code too (helper's inference): for a lab report, "every figure has labelled axes with units" passes it; "the report is clear" does not.

#### A6. Start with one real task, not a toy
- **What it says:** Several first-party pages say the same thing. The course's setup lesson says to point Claude at a real folder of current work ("real material, not toy files"), and if you don't want to risk the live folder, copy it first. The product guide says one real task teaches more about Claude's strengths, weaknesses and the context it needs than ten demos. The course's task-loop lesson adds: start with tasks that have clear boundaries.
- **Source:** Setting up Claude Cowork (lesson 2), https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up, "Try it now"; Hand Claude Cowork your first task (lesson 4), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop; Claude Cowork product guide, chapter "Getting started", https://claude.com/resources/guides/claude-cowork-product-guide/getting-started, "First ten minutes". All undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs (product guide)
- **Current?** Current.
- **Bears on:** Testing a new workflow on a made-up example can hide the problems that real files cause (messy names, missing data), so a copy of real material is the safer test. (Helper's inference.)

#### A7. What people actually hand to Cowork: mostly "connective" work, keeping the judgment part (added after first check)
- **What it says:** An Anthropic article classified 1.2 million anonymized Cowork sessions from 11 to 31 May 2026 into 20 work types. Business process and operations led with 33.4% (turning updates into reports, checklists, reconciling spreadsheets), then content creation and copywriting at 16.4% (drafts, decks, posts, proposals). Software development was 8.7%, DevOps 7%, research 6.4%, data analysis 5.8%, document processing 4.1%; education was 2.4%. The article calls the top two "connective" work: pulling information together, passing on decisions and know-how. Its examples (a lawyer handing off formatting and filing, a hiring manager handing off scheduling and feedback summaries) all keep the judgment-heavy part with the person. Limits it states: automatic classification with no human reading sessions; rate-capped sampling, so figures are shares rather than volumes; a three-week window chosen because of a labeling change around 11 May; and about 5% personal use. The sample covers more than 600,000 organizations.
- **Source:** How people are using Claude Cowork, https://claude.com/resources/articles/how-people-are-using-claude-cowork. Published 7 July 2026 (page metadata), no author listed. Read 9 November 2026.
- **Kind:** Research (Anthropic usage data, published on claude.com)
- **Current?** A snapshot of three weeks in May 2026; the article says usage is changing fast. It gives no how-to advice.
- **Bears on:** Matches A3 and A5: the parts people hand over are gathering, compiling and formatting; the parts they keep are deciding. (Helper's inference.)

### B. What a good brief contains

#### B1. The Cowork course's three parts: name the deliverable, name the inputs, name the nuance Claude can't guess
- **What it says:** A good delegation prompt does three things. It names the deliverable, with format and length ("a one-page brief", "a ranked list with notes per candidate"). It names the inputs: which folder, which channels, which date range. It names the specifics only you know; the lesson's example is asking for base, best and worst cases that also account for three new locations opened last year. The lesson admits this is more up-front work than chatting: the back-and-forth moves to before Claude starts, instead of over five rounds of follow-ups that each add one more thing. Its interactive exercise says that leaving any part out usually means Claude asks a clarifying question first.
- **Source:** Hand Claude Cowork your first task (lesson 4), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, section "Delegate your first task". Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current; no model named.
- **Bears on:** A checklist short enough to use every time: what do I want back, from what, and what do I know that Claude doesn't?

#### B2. A fuller brief, from the Claude Tag course: goal and why, inputs and an example, a way to check, priorities, and the form of the result
- **What it says:** This lesson is about handing Claude a task or a responsibility rather than a question. Before writing, think in outcomes, check Claude can reach the inputs, and decide how you'll know it worked. Then write:
  1. The goal and why, what a good result looks like and where it will go. Add only the steps or limits you care about; knowing the intent lets Claude decide the rest.
  2. The inputs, and an example of a good result if you have one.
  3. A way to check the work: a rubric, links to sources, or asking Claude to separate what it verified from what it inferred.
  4. What to prioritize: audience, level of polish, what to avoid, and which decisions to bring back to you.
  5. The form of the result: a short answer, or a page people will reopen.

  Three variations: for big tasks, ask Claude to propose an outline of its plan first; for exploratory work, say so and let it propose a few directions; for scheduled work, say what Claude owns and where you decide.
- **Source:** Write a request Claude can work with (Introduction to Claude Tag, lesson 9), https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with, "Step 1" and "Step 2". Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Claude Tag is in public beta (Slack). The brief itself doesn't depend on Slack.
- **Bears on:** This is the only first-party brief list that includes both "a way to check" and "which decisions come back to you". Those two are what most often go missing (helper's inference; the lesson's own exercise shows requests that were done accurately but still missed what the person needed).

#### B3. Front-load context; weak prompts make Claude guess
- **What it says:** The product guide's tips chapter says the best users front-load context, are specific about the result, and know when to stop and hand off. It gives four weak/strong pairs (sample text, not the page's own advice). For example, a weak one-line request to summarize a project becomes: read these named docs and the last two weeks of one channel, summarize where things landed and what's still open, and skip anything older than a set date. Another strong sample tells Claude to ignore standups and bot posts. On output, it says to name the format (markdown, docx, xlsx, pdf), the length (one page, three bullets, a full brief), the audience and the tone.
- **Source:** Claude Cowork product guide, chapter "Best practices and tips", https://claude.com/resources/guides/claude-cowork-product-guide/best-practices-and-tips, sections 1 and 2. Undated (© 2026), read 9 November 2026.
- **Kind:** Anthropic docs (product guide)
- **Current?** Undated; a sample file name elsewhere in the guide (weekly-update-2026-04-10.md) suggests spring 2026 (helper's inference).
- **Bears on:** The strong versions all say what to leave out (older material, bot posts). Exclusions are easy to forget and cheap to add. (Helper's inference.)

#### B4. Say when you want only a quick answer
- **What it says:** The current Get started article's closest advice on writing a task: describe the outcome and Claude works toward it; use global instructions for your preferred tone, output format or background on your role, and folder instructions for project-specific context; and tell Claude when you need only a quick answer rather than a file or finished deliverable. That last tip sits in the article's usage-limits section, as a way to use less of your plan.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork. Page shows "Updated this week", read 9 November 2026.
- **Kind:** Support article
- **Current?** Current; written for the merged chat-and-Cowork experience.
- **Bears on:** With one merged conversation (A2), size is part of the brief.

#### B5. A brief has three layers: what you want, how to do it, and how Claude should behave with you
- **What it says:** The AI Fluency course splits "Description" into three. Product: what you want (output, format, audience, style). Process: how Claude should go about it (data to use, issues to cover and in what order, a method, or examples). Performance: how Claude should behave during the work, such as narrowing to an answer or exploring options, challenging your assumptions or following your lead, being concise or detailed, explaining why or just answering. The lesson's main message is that AI tools are interactive partners, "not databases or vending machines".
- **Source:** A closer look at Description, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Model-agnostic.
- **Bears on:** The task-focused lists in B1 to B4 leave out "performance". For a study task, "quiz me and don't give the answer until I try" is a performance instruction, and it changes the whole session. (Helper's inference.)

#### B6. Claude Code's version: only write what Claude can't find, say what a fix looks like, and hand over things instead of describing them
- **What it says:** The best-practices page now starts from the idea that a plain first prompt usually works, and that setup is for what Claude can't see. Its test before writing anything down: could Claude find this by reading the files, and would it actually look? If both are yes, leave it out. A specific prompt still helps because it gives Claude information it doesn't have: name the file, describe the symptom, say what a fix looks like, and say which of two reasonable approaches you prefer. If you already have the thing (a file, a screenshot, error output), hand it over rather than describe it. Phrases asking Claude to think step by step are ordinary text; effort is the real control. For when you want the fuller version, see `Writing instructions for Claude.md` (the line about asking Claude to be ambitious).
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, sections "Tell Claude what it can't see" and "Write a specific prompt". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The page's structure has changed: it is now organized around "tell Claude what it can't see", "give it a check to run", "enforce the rules that can't have exceptions" and "change a default".
- **Bears on:** The "can it find it, would it look?" test works for any folder: don't paste a file's contents into a brief if the file is in the folder and the brief names it. (Helper's inference.)

#### B7. Name the outcome, not the activity; when a mistake would be costly, write the detail as constraints
- **What it says:** Claude Tag's good-habits page says to put a checkable outcome in the first sentence. Asking Claude to post the project status and tag you when it's up has an end state; asking it to look at something invites an open-ended report. Its line: "Give Claude the destination, not the route." If the background is already written somewhere Claude can read, link to it and state the outcome in one sentence. When a mistake would be costly to undo, add detail as constraints: the rules the change must respect, the checks that count as proof, and what must not be touched. The page warns that constraints in a prompt steer Claude but don't stop it; anything that must never happen needs a real control (permissions, protected branches, required checks).
- **Source:** Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits, sections "Work in the open" and "Write tasks that close". Live doc (public beta), undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta product.
- **Bears on:** Matches `Hooks, permissions and hard rules.md`: a "never" rule written in a brief is a request, not a lock. The Cowork safety lesson adds a related habit for briefs: be specific about destructive verbs, since "cut" or "update" can mean remove from view or delete, add to or rewrite. Its sample says to remove a section from the draft but keep the file (Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Write prompts that leave no room for the wrong action").

#### B8. The shared shape of Anthropic's sample delegation prompts (sample text, pattern pulled out by this helper)
- **What it says:** Anthropic's use-case pages and product guide give many sample prompts. They are sample text, not advice. Pages sampled: the textbook-adaptation, vendor-batch, daily-briefing and thread-to-decision use cases (Cowork); "Turn research into presentations" (chat); and the six workflows in the product guide's "Popular use cases" chapter. No page states a shared template.
- **Pattern across the samples (helper's inference, not stated on any page):** elements that recur:
  - **Situation in one line:** who it's for and why (the presentation sample gives the time limit, the audience of professors and students, and the number of presenters).
  - **Inputs listed by name, each with a short label** of what it is (the textbook sample lists three attached files and what each holds).
  - **Deliverables as a list, with counts and sizes** (a deck of 8 to 10 slides, one-page handouts, a three-question exit ticket).
  - **Required sections or categories**, numbered (the research-brief sample asks for four numbered parts: trends, what each competitor does differently, gaps, two recommendations).
  - **What must stay the same** across versions (the textbook sample keeps every version on the same concepts and standard).
  - **Rules for the record:** cite the source file for each claim, link back to source messages, name an owner and date.
  - **Limits and forbidden actions:** the inbox-triage sample says to send nothing and only draft; the decision-log sample asks for no commentary.
  - **Where to save it**, with a file name.
  - **A request for a change list** (the textbook sample asks for the vocabulary simplified for the lowest reading level).
- **Source:** Use cases at https://academy.claude.com/use-cases/adapt-a-standard-textbook-page-to-every-reading-level, https://academy.claude.com/use-cases/process-batches-of-vendors-with-cowork, https://academy.claude.com/use-cases/build-a-daily-briefing-across-your-tools, https://academy.claude.com/use-cases/thread-to-decision, https://academy.claude.com/use-cases/turn-research-into-presentations; product guide chapter "Popular use cases", https://claude.com/resources/guides/claude-cowork-product-guide/popular-use-cases. All undated (© 2026), read 9 November 2026.
- **Kind:** Academy use cases; Anthropic docs (product guide)
- **Current?** The textbook use case is written for Opus 5.5. Others name no model.
- **Bears on:** The vendor-batch sample is much looser (it names no tracker file and says only that the documents are spread across the desktop), and the page says Claude may ask questions and build a plan first. So a loose prompt is workable when you expect questions back. (Helper's inference.)

#### B9. Three small additions that make output easier to check
- **What it says:** Tips from the use-case pages:
  - Ask Claude to list what it changed and what it left out when it rewrites or adapts something. "That list is what you review": you check Claude's decisions instead of comparing every output to the original. (Textbook use case; its sample result also lists material left out and why.)
  - Add an example you like to the folder, and Claude matches its structure and voice. (Thread-to-decision use case.)
  - Ask Claude to flag anything it isn't confident about, so you know where to look first. (Thread-to-decision use case.)
- **Source:** https://academy.claude.com/use-cases/adapt-a-standard-textbook-page-to-every-reading-level, "Tricks, tips, and troubleshooting"; https://academy.claude.com/use-cases/thread-to-decision, "Get a better draft". Undated (© 2026), read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Textbook page written for Opus 5.5.
- **Bears on:** A change-and-omission list is useful for any summary or rewrite of sources (notes from readings, a simplified explanation), because what got dropped is the hardest thing to notice. (Helper's inference.) See also `Accuracy, invention and sources.md` on sourcing.

#### B10. Brief Claude like a colleague: context says what the work is for, constraints only say what to avoid (added after first check)
- **What it says:** An Anthropic article on using Fable 5 in Cowork says to brief the model as you would a colleague: the audience, the deadline and the purpose, then trust its judgment. Its key distinction: a constraint (length, tone) only says what not to do, while context "tells it what the work is for", so Claude can make the right call in situations your constraints didn't foresee. Give concrete material to judge against, such as an early draft and the final version, so it can infer your standards from the changes. Write out the steps yourself when the process matters (for example, a metric that must be calculated the same way every time); when the outcome matters most, describe the goal and let Claude find the path, since a step-by-step prompt limits it to the steps you thought of. It names three ways to hand off work, each with a sample prompt (sample text, not advice): give the material and the outcome you want (for example, last quarter's feedback and a question about why cancellations rose); name a procedure your skills already encode (put together the review the usual way); or state a timing goal for recurring work, which Claude can turn into a scheduled task. It also notes that long chats use more of your limit because Claude rereads the whole conversation, so start new tasks in fresh conversations. Scheduled tasks also count toward your limit, so check them now and then and turn off any you no longer need.
- **Source:** Working with Claude Fable 5 in Claude Cowork, https://claude.com/resources/articles/working-with-claude-fable-5-in-claude-cowork, sections "Provide context with your constraints" and "Delegate larger, more complex jobs to Claude Fable 5". 16 July 2026, Josefina Albert (Anthropic Education team). Read 9 November 2026.
- **Kind:** Anthropic article (claude.com resources)
- **Current?** Written for Fable 5, two versions back (Fable 5.2 is current). It also says Sonnet 5 was the default model at publication. The briefing advice is not model-specific.
- **Bears on:** Adds a reason to B1–B3: purpose and audience do more than a list of rules, because they cover cases the rules missed. A draft-and-final pair is an easy way to show a standard you can't describe. (Helper's inference.)

### C. Before Claude starts: plans and questions

#### C1. The core loop: Claude proposes a plan, you adjust it, then it acts
- **What it says:** The task-loop lesson and its matching tutorial show the loop with a messy Downloads folder. The sample prompt asks Claude to scan the folder and propose categories, sorting, naming rules and files to flag, and ends: "Show me the plan before making changes." (quoted from the tutorial's transcript). Claude proposes a structure and flags four likely duplicates. The person sees two are real versions to keep and says to move those to a review folder and go ahead with the rest. The lesson: Claude proposes a plan and waits for your approval; you can adjust it, redirect, or skip steps. The current Get started article lists the same flow: describe the task, review Claude's approach, then let it run; Claude breaks complex work into subtasks and shows progress.
- **Source:** Hand Claude Cowork your first task (lesson 4), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop (video transcript); Delegating your first task in Claude Cowork, https://academy.claude.com/tutorials/delegating-your-first-task-in-claude-cowork; Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork ("Updated this week"). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; support article
- **Current?** The video predates the merged experience (it says to click the Cowork tab). The plan-then-act loop is still described in the current support article.
- **Bears on:** For any task that moves, renames or deletes things, "show me the plan before making changes" is the sample line to borrow.

#### C2. Read the plan properly; it is the cheapest place to fix a mistake
- **What it says:** The Claude Code in Action lesson on long sessions says: when you get the plan, "actually read it. Don't skim it." Ask Claude to add whatever is missing; iterating on a plan is much faster than cleaning up afterwards. The Claude Code 101 lesson calls the plan review "the best place to course correct because it's before any code is written", and says to make your success criteria explicit when writing the plan. The Cowork safety lesson gives three questions for a plan: does it make sense, are the steps in the right order, is it using the right sources? Note that this lesson says to skim the plan, while the Claude Code lesson says not to skim it (see "Where sources disagree").
- **Source:** Steering long sessions (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions, "Scope the work first with plan mode"; The explore → plan → code → commit workflow (Claude Code 101), https://academy.claude.com/courses/claude-code-101/the-explore-plan-code-commit-workflow; Best practices for working safely (Cowork lesson 11), https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "In the moment". All undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. The explore-plan-code-commit workflow is taught in Claude Code 101 but is not a section of the current Claude Code best-practices page (B6). The 31 October files don't record whether it was there then.
- **Bears on:** The three plan questions (sense, order, sources) work for any plan, including a research plan. (Helper's inference.)

#### C3. Clarifying questions close gaps before the work; skipping one means Claude guesses
- **What it says:** The task-loop lesson says most non-trivial tasks start with a question or two, and that the questions are how Claude closes gaps in its understanding before the work starts, not friction in the way. Its practice widget shows four sample questions (format, scope, audience, what to do with facts that can't be checked). Skipping a question shows a note that Claude will guess, which may or may not work out. Several use-case pages add that Claude may ask how to handle a batch and then build a plan in the sidebar, and that "this front-loading helps it run end-to-end with fewer interruptions".
- **Source:** Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, "Key takeaways" and "Answer the clarifying questions"; Process batches of vendors with Cowork, https://academy.claude.com/use-cases/process-batches-of-vendors-with-cowork, "What to expect". Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson; Academy use case
- **Current?** Current. How questions are asked (clickable options, how many at once) is in `Working with the person.md`, section B; not repeated here.
- **Bears on:** Answering the questions carefully is part of preparing the task, not a delay.

#### C4. For a bigger project, write the definition of done before the work: a spec, then a fresh start
- **What it says:** Already covered in `Long chats and context.md` (finding 15) and `Working with the person.md` (B): have Claude interview you until it could write a spec, save it, then build from it in a fresh session. New here: the AI Fluency builders exercise produces the same kind of document for non-experts (problem brief, delegation plan, acceptance tests; see A5), and the Tag lesson lists asking for a plan outline as one way to write the request differently "for big, complex tasks that need planning" (B2).
- **Source:** As cited in A5 and B2. Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current.
- **Bears on:** Not every task needs a plan step. Small, clear tasks can just run; big or unclear ones should start with a plan or spec. (Helper's inference, matching the Tag lesson's split.)

#### C5. Setting effort is part of preparing a task
- **What it says:** An Academy tutorial explains effort as how thoroughly Claude works before returning. It suggests matching effort to the task's shape: lower for clear, well-specified tasks; default for bounded pattern-finding; higher for open-ended or high-stakes, hard-to-check work. Signs of too little effort: instructions missed, or long work wrapped up before it's finished. Signs of too much: longer answers with no better quality, or scope growing past the request. The right setting finishes in one or a few turns. Lowering effort on a frontier model often beats switching to a cheaper model. The Fable 5.2 prompting page adds: you can plan at medium effort, then raise effort for the long unattended part.
- **Source:** How to select the right effort setting in Claude, https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat (undated, © 2026); Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Calibrate effort" (live doc, undated). Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic docs
- **Current?** Current. Model choice and effort in depth belong to `Current models.md`.
- **Bears on:** "It stopped early" and "it went overboard" can both be effort problems, not brief problems. See also C8 (added after the first check).

#### C6. Planning a project in writing: ask for prior art, force two or three approaches, and say which parts you'll write (added after first check)
- **What it says:** Two Cowork use cases show how to get a planning document before building. The design-doc sample (sample text) asks Claude to look up prior art and constraints, then draft in the team's template: problem, goals and non-goals, two or three approaches with trade-offs, a recommendation, and open questions, ending with a line saying the person will fill in the parts only they know. The page's "why this works" notes: ask for prior art explicitly so the doc cites what was tried before; "Force two or three approaches." so you get a real trade-off table instead of a pitch for the first idea; say which parts you'll fill in, so Claude does structure and lookup and you spend time on the judgment call; and give it your template. In the demo, Claude pauses to ask whether the person wants certain rollout sections drafted or left blank, and leaves them titled but empty. The design-doc page also suggests adding an example to match. The PRD sample asks Claude to interview the person first (the problem, who hits it, constraints, how success is measured), then draft in a named template, list goals and non-goals, match the depth of a named past document, and flag every open question for design review; the page's notes add that each open question should get a named owner. The PRD page's advice: a real template, one example you like and honest interview answers move the draft further than rewording the prompt. Before sending it on, check the goals and open questions against what you actually said, because Claude fills gaps with reasonable guesses.
- **Source:** Write the design doc or RFC, https://academy.claude.com/use-cases/design-doc; PRD from a problem statement, https://academy.claude.com/use-cases/prd-from-a-one-pager. Both undated (© 2026), read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** No model named.
- **Bears on:** The same shape fits a school research project or an app plan: ask what has been done before, ask for two or three ways to do it with trade-offs, and leave marked blanks for the decisions that are yours. (Helper's inference.) It also adds to C4 and to B9's "flag uncertainty" line.

#### C7. Starting from only an idea: ask Claude to interview you, or to show three directions (added after first check)
- **What it says:** The Fable 5 in Cowork article says the model can act as a thinking partner while an idea is still rough, spotting gaps while they are easy to change. Because brainstorming and doing happen in one conversation, the goal, constraints and decisions stay in hand. Two sample prompts (sample text, paraphrased): before starting, ask me everything you need to know to get this right; and, here is roughly what I want, so give me three ways you could take it, each with a quick sample. While the work runs, watch the plan: a mistake that would show up in the finished output instead appears as one wrong step in the plan, which you can correct in one sentence without restarting. Afterwards, read the output like a colleague's work and ask where a figure came from. Start with work you can check yourself, and hand over larger jobs as results prove reliable.
- **Source:** Working with Claude Fable 5 in Claude Cowork, https://claude.com/resources/articles/working-with-claude-fable-5-in-claude-cowork, sections "Start with as little as an idea" and "Review Claude's thought process". 16 July 2026. Read 9 November 2026.
- **Kind:** Anthropic article (claude.com resources)
- **Current?** Written for Fable 5. The interview pattern matches `Working with the person.md` (B); the plan-correction point matches C2.
- **Bears on:** Asking for three directions, each with a quick sample, is a cheap way to choose a direction before committing to a long task. (Helper's inference.)

#### C8. Spend your effort up front and on checking; a detailed spec matters more than the effort setting (added after first check)
- **What it says:** A post by an Anthropic engineer on Claude Code's effort setting gives a general loop: give Claude a spec and have it interview you about missing details, build at low effort, review whether it got the gist, iterate, then verify and test at high effort. With a detailed spec, "the models behaved much more similarly" across effort levels; with a vague prompt, higher effort made more choices on its own. Higher effort mostly cuts failures from missed edge cases, but it doesn't fix a wrong approach. With a person in the loop, Claude may ask how to set up an ambiguous problem; without one, higher effort does better. Higher effort also costs time: in the post's worked examples, low effort took about 1 to 16 minutes and max about 28 to 79. Rule of thumb: low for in-the-loop sketching and easy changes, medium for most of the author's regular software engineering work, high where checking and edge cases matter, max for fully autonomous hard problems. In Claude Code, `/effort` changes the level mid-conversation.
- **Source:** Using Claude Code: Spending your effort, https://claude.dev/blog/spending-your-effort/. Published 25 September 2026, Thariq Shihipar. Read 9 November 2026.
- **Kind:** Anthropic blog (claude.dev, which describes itself as tips and points of view from Anthropic's developers; Claude Code)
- **Current?** Tested on Opus 5.5 and Fable 5.1, from the author's own benchmark runs. Claude Code details are left to other files; see C5 for effort in Cowork and chat.
- **Bears on:** Effort can't make up for a missing brief. Writing the spec (C4, C6) shapes the result more than the effort setting does, and since effort doesn't fix a wrong approach, your own review still has to catch misreadings of the task. (Helper's inference.)

### D. While it runs: steering and check-ins

#### D1. Steer mid-task instead of waiting and regenerating
- **What it says:** Watch the plan and progress. If Claude goes off track (wrong source, wrong format, wrong tone), interrupt. Most people's chat habit is to wait for the end and regenerate; the lesson says to resist that, because redirecting costs little and earlier progress carries forward. If the run is badly off, stop it, fix the prompt, and start again with what you learned. The scheduling tutorial's example: halfway through meeting prep the person remembers a missing source ("Please check my email…") and Claude adds it without restarting.
- **Source:** Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, "Steer mid-task"; Delegating and scheduling tasks in Claude Cowork, https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork. Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. Claude Code's matching advice (watch the first minute, Esc, two failed corrections then start over) is in `Long chats and context.md`, finding 13.
- **Bears on:** Gaps that turn up after the start can be fixed mid-task, which lowers the cost of a missed detail. This doesn't replace the up-front brief (B1). (Helper's inference.)

#### D2. Watch for files or sites you didn't mention, and for scope creep
- **What it says:** The Cowork safety lesson says you don't need to check every step, but if Claude touches files or sites you didn't mention, or the scope grows past what you asked, stop the task; a sense that something is off is a real signal. Read confirmation prompts before approving; most mistakes come from clicking through one that wasn't quite the intended action. The support safety page also says to watch for unexpected files or sites and scope creep, and to stop the task immediately if something feels off. Separately, under protecting yourself from malicious attackers (prompt injection), its item on reporting suspicious behavior lists warning signs: unrelated topics, unexpected resource access, and unprompted requests for sensitive information.
- **Source:** Best practices for working safely (Cowork lesson 11), https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model (undated); Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely ("Updated this week"). Read 9 November 2026.
- **Kind:** Academy course lesson; support article
- **Current?** Current. The lesson uses the old permission-mode names (see "Changes since the 31 October research").
- **Bears on:** Limits stated in the brief (only these files, drafts only) are what make drift easy to spot.

#### D3. Say which decisions come back to you, and ask Claude to group its questions with a recommendation
- **What it says:** If you don't say which decisions Claude may make and which it must bring to you, it judges each case itself. It may make a change you wanted to see first, or stop so often it spends most of the task waiting. Sample text: handle test failures and lint yourself; come back before changing any public interface, and for anything you're not sure is in scope. These lines steer but don't enforce. The Tag ownership lesson adds that once Claude runs bigger jobs, your attention is the limit, so ask it to group its questions and bring each decision with what it recommends. Anthropic's blog on human-agent teams describes the same coaching: batch questions, restate key context, limit how much each person sees at once; some teams also cap how much work agents do per day. The Tag good-habits page adds a matching habit on your side: keep the number of running tasks in line with how fast you can review them, and batch your reviews, since each return to a task costs a context reload ("Keep thread count and review rate matched").
- **Source:** Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits, "Say which decisions come back to you"; Expand what Claude owns (Claude Tag lesson 10), https://academy.claude.com/courses/introduction-to-claude-tag/expand-what-claude-owns; Lessons from Anthropic on building effective human-agent teams, https://claude.com/blog/building-effective-human-agent-teams, "Lesson 4: Build trust over time". Blog 24 June 2026 (Kristen Swanson); others undated. Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson; news (claude.com blog)
- **Current?** Current.
- **Bears on:** A brief can carry a one-line decision rule, for example "decide wording and formatting yourself; ask me before changing the argument or cutting a source". (Helper's inference; sample, not from a page.)

#### D4. When you resume or approve, say exactly what you want; rules are applied as written
- **What it says:** The Fable 5.2 prompting page says that when you tell the model to keep going, say what you want instead of a bare "continue" or "go": say yes and name the step you are approving. The model applies approval rules exactly as worded, so name the exact actions they cover. In Anthropic's tests on simulated tasks, a rule that listed sending messages to people outside the conversation as needing approval made the model hold back about half of its routine requests to colleagues and other teams. A related section warns that cautious notes pile up across sessions and that the model follows them closely: in one test, one of a dozen notes from earlier sessions said never to retry, and with those notes in context (and nothing allowing retries) the model retried after a busy tool in about four in ten tries, down from nearly all without them. Remedies include deleting notes you no longer need and writing the exception into the rule itself. The page also says to keep your own confirmation step for risky or irreversible actions.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Finish the whole task" (sub-part "Approvals") and "Keep caution from piling up". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New since 31 October (Fable 5.2). The approvals test was on simulated tasks with nobody there to approve. The page says a few early testers saw the build-up of caution, mostly where several agents work together.
- **Bears on:** A project's standing notes can quietly make Claude over-cautious. Old "never" lines should state their scope and reason, or be removed when they no longer apply. (The page's advice; applying it to project notes is helper's inference.)

#### D5. To change a running task, reply to it; edits to the original request don't reach it
- **What it says:** In Claude Tag, a running task keeps working from the request it read. Editing your first message has no effect; reply in the task's thread instead. Longer tasks show one progress checklist edited in place, which sends no notification, so ask for a message at the bigger decision points if you want one. Quiet usually means working; if blocked, Claude usually says so.
- **Source:** Write a request Claude can work with (Claude Tag lesson 9), https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with, "Step 3: Let Claude work". Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Specific to Claude Tag (beta).
- **Bears on:** The general point, that corrections go to the running task as new messages, matches Cowork's mid-task steering (D1). (Helper's inference.)

### E. Defining "done" and checking the result

#### E1. Every task needs a definition of done, and it decides who can close the task
- **What it says:** Claude Tag's good-habits page gives a table:
  - An objective check passes (for example, the automated tests come back green): Claude closes it on its own.
  - You approve a prepared result (for example, a drafted memo posted for your approval): you close it with one click.
  - You choose between options (for example, research two approaches and recommend one): you close it with one word.
  - No checkable condition exists: no one can close it, so reframe it as a question instead of a task.

  Two refinements. Claude must be able to see the condition (it can't check test results in a system it has no access to). Spell out everything the condition includes: the page's example of watching a code change until it merges could end with a merge as soon as approvals arrive, before open review comments are dealt with. For tasks Claude closes itself, ask it to attach proof (the link, chart, test output or diff) so you read the proof, not the transcript. Start by checking everything in a new setting, and widen what Claude closes on its own as its work holds up.
- **Source:** Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits, "Give every task a definition of done". Live doc (public beta), undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta product; the table itself is general.
- **Bears on:** For most personal projects, "you approve a prepared result" and "you choose between options" are the realistic end states. Writing which one applies into the brief tells Claude whether to finish or to stop and present. (Helper's inference.)

#### E2. Give Claude a check it can run, and ask for evidence, not a claim
- **What it says:** The Claude Code best-practices page says Claude stops when the work looks done; without something to run, looking done is all it has to go on, and you become the test. "Give Claude something it can run that comes back pass or fail." Options run from a line in the prompt (run these tests afterwards and keep going until they pass), to `/goal`, to a Stop hook the harness enforces, to a review by a fresh helper that never saw the conversation. Whatever you use, ask for evidence: the command it ran and its output. Outside code, the human-agent teams course lists checks as a rubric, a test, or a second agent reviewing an agent's key work before a person sees it, and Anthropic's blog names rubrics and style guides for non-code work. The course's getting-started checklist says to give an agent a rubric for what passing looks like on every task, and that this builds trust between people and agents fastest. For unattended runs, the best-practices page's "Let Claude run without you" section adds five questions (does it know what done looks like, can it check its own work, what may it touch, what stops it, where does the result go and who signs off); these are already covered in `Working with the person.md`, section D.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Give Claude a check to run" and "Let Claude run without you" (live doc); Some practical ways to get started (lesson 5), https://academy.claude.com/courses/building-effective-human-agent-teams/practical-ways-to-get-started; Organizational checklist (Building effective human-agent teams, lesson 4), https://academy.claude.com/courses/building-effective-human-agent-teams/organizational-checklist (undated); Lessons from Anthropic on building effective human-agent teams, https://claude.com/blog/building-effective-human-agent-teams (24 June 2026). Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson; news (claude.com blog)
- **Current?** Current. Evidence and fresh reviewers are covered in depth in `Judging subjective work.md` ("'Fresh' means not having seen the reasoning…") and `Subagents.md`; not repeated.
- **Bears on:** For writing or research, the "check" is usually a short rubric written in the brief that Claude must report against line by line. (Helper's inference.)

#### E3. In Claude Code, `/goal` keeps Claude working until a separate model confirms a stated condition
- **What it says:** `/goal <condition>` sets a completion condition. After each turn, a small fast model reads the conversation and returns "not yet met" (Claude keeps going, using the reason as guidance), "met", or "impossible". The evaluator doesn't run commands or read files, so "write the condition as something Claude's own output can demonstrate". A good condition has one measurable end state, a stated check (for example, a test command that exits without errors), and the constraints that matter (for example, that no other test file changes). Adding a turn or time limit to the condition bounds how long it runs. Conditions can be up to 4,000 characters. The best-practices page says you rarely need it in a watched session; it matters for long background runs that end a turn with a progress summary while items are still open.
- **Source:** Keep Claude working toward a goal, https://code.claude.com/docs/en/goal (live doc, undated); Best practices for Claude Code, "Give Claude a check to run" and "What you can stop doing"; Steering long sessions, https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions, "Goal". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current; some behaviour needs Claude Code v2.1.234 or later. No Cowork equivalent was found (see "What first-party sources don't cover").
- **Bears on:** Even without the command, the three-part shape (one end state, how to prove it, what must not change) is a good way to write "done" into any brief. (Helper's inference.)

#### E4. Review the result like a draft from someone you trust but don't yet know
- **What it says:** The task-loop lesson's checks, especially for the first few tasks: does it meet the actual objective, or something subtly different? Are the facts right? Start by asking Claude which documents it used, then check them yourself. Does anything sound made up? A date, name or quote you can't trace to an input "is a flag, not a feature". The product guide adds: read outputs before sending, publishing or acting on them, with extra care for numbers, names, citations and money. Its line: Cowork speeds up your work but "doesn't replace your judgment".
- **Source:** Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, "Review the finished deliverable"; product guide chapter "Best practices and tips", https://claude.com/resources/guides/claude-cowork-product-guide/best-practices-and-tips, "Review before you ship". Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs (product guide)
- **Current?** Current.
- **Bears on:** "Which documents did you pull from?" is a one-line follow-up that makes fact-checking fast for any research task.

#### E5. Fixing a result: edit if it's mostly right; if it's wrong at the core, the brief was missing something
- **What it says:** If a draft is mostly right (the product guide says about 80 percent right), tell Claude what to change instead of starting over; it keeps the conversation and edits faster than it regenerates. If it's wrong in a load-bearing way, the prompt was missing a load-bearing piece of context: point Claude to it and ask for adjustments. The Tag lesson adds a diagnosis list: if Claude looked in the wrong place, give it access or move the task; if the work is incomplete, ask which sources it searched (it may have been blocked or stopped early); if the request was unclear, rewrite it with what you want, the form, the priorities and where to look; if it missed a pattern your team follows, save that to memory.
- **Source:** Hand Claude Cowork your first task (lesson 4), "Review the finished deliverable"; product guide "Best practices and tips", "Iterate in place"; Write a request Claude can work with (Claude Tag lesson 9), "Step 4: Review the result". Read 9 November 2026.
- **Kind:** Academy course lessons; Anthropic docs (product guide)
- **Current?** Current.
- **Bears on:** "Which sources did you search?" separates "Claude did it badly" from "Claude couldn't reach the material". The second needs a setup fix, not a better prompt. (Helper's inference.)

#### E6. You stay responsible: Claude can prepare, you ship
- **What it says:** The safety lesson's list of things Cowork isn't for includes anything you wouldn't trust a smart, quick colleague to do unsupervised (sending a legal document, posting a public announcement): "Claude can prepare; you ship." The support safety page lists what you remain responsible for: content published and messages sent, purchases, data accessed or changed, actions by scheduled tasks, and computer use. The rollout tutorial says accountability for automated output stays with people, who must be able to "explain it, defend it, and fix it".
- **Source:** Best practices for working safely (Cowork lesson 11), "When Cowork isn't the right tool"; Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely, "Your responsibility"; Scaling workflows with Claude Cowork at your organization, https://academy.claude.com/tutorials/scaling-workflows-with-claude-cowork-at-your-organization, "The scaling mindset". Read 9 November 2026.
- **Kind:** Academy course lesson; support article; Academy tutorial
- **Current?** Current.
- **Bears on:** Anything that goes out under your name (an email to a teacher, a submitted assignment) is the step to keep for yourself. (Helper's inference.)

### F. Turning repeated work into a standing setup

#### F1. Add standing context only when you notice repeats: global instructions, then projects, then skills, then plugins
- **What it says:** The course names four building blocks that let context you give once keep paying off: global instructions (who you are and how you work, for every session), projects (one stream of work, with its own instructions, folders, scheduled tasks and memory built from its chats), skills (how a specific process should be done), and plugins (bundles of skills and connectors for a role). You don't start with all four. Corrections you keep giving are candidates for global instructions; recurring streams become projects; a workflow you keep explaining becomes a skill. Outside a project, each session starts fresh apart from global instructions; inside one, every conversation adds to what Claude knows. One caveat from the same lesson: Claude also remembers things from your conversations on its own, and that memory applies in Cowork tasks too; the deliberately set-up context is what carries over reliably.
- **Source:** Get better results faster (lesson 5), https://academy.claude.com/courses/introduction-to-claude-cowork/research-analysis-at-scale; Standing context: Global instructions and projects (lesson 6), https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. How these files work and how to organize them is covered in `Files, memory and organization.md` and `Skills.md`; this finding is only the "when to add each" rule.
- **Bears on:** The trigger for each step up is repetition you've actually noticed, not planning ahead. The product guide's getting-started chapter also says folder instructions exist and that Claude "can also update them on its own during a session".

#### F2. Put a project's rules in project instructions, so each new item is one short prompt
- **What it says:** The textbook use case contrasts chat, where you upload the page and restate your rules in every new conversation, with a project, where the rules sit in project instructions and Claude reads a folder. Write the standards and version rules once, drop each new source page in the folder, and the sample follow-up becomes one line: build the set for this new page, using the rules in project instructions.
- **Source:** Adapt a standard textbook page to every reading level, https://academy.claude.com/use-cases/adapt-a-standard-textbook-page-to-every-reading-level, "Set it up to repeat in Cowork". Undated, written for Opus 5.5, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current.
- **Bears on:** A sign that a project needs standing instructions: you are pasting the same rules into every new chat. (Helper's inference.)

#### F3. Do it once by hand, check it, then schedule it
- **What it says:** The course's "more natural path" to a scheduled task: do the task once, confirm the output looks right, then type `/schedule` to turn that exact process into a recurring one. The course lists hourly, daily, weekdays or manual cadences; the support article lists hourly, daily, weekly, on weekdays, or manually. The support article's steps: describe the task and how often it should run, answer Claude's questions, review the proposed name, schedule and instructions, then confirm. "Each scheduled task runs as its own Cowork session." Scheduled tasks run remotely even when the computer is asleep or the app is closed; a task that needs local files or apps runs only on your computer. The "Delegating and scheduling" tutorial says each run is its own session "with fresh context", so Claude works from the latest state of your files and tools. The course's lesson 6 says scheduled tasks set up inside a project run with the project's context every time.
- **Source:** What Claude Cowork can do for you (lesson 3), https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, "Scheduled tasks"; Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork ("Updated this week"); Delegating and scheduling tasks in Claude Cowork, https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork; Standing context: Global instructions and projects (lesson 6), https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. Read 9 November 2026.
- **Kind:** Academy course lesson; support article
- **Current?** The support article is newest. An older tutorial says the desktop app must stay open (see "Where sources disagree").
- **Bears on:** Each run starts as a new session, so everything the task needs must be in its saved prompt, project or files, not in the chat where you set it up. (Helper's inference from the tutorial and the project lesson.) The Daily bookends use case shows one way to link runs: each run writes a dated file in the working folder and the next run reads the previous one.

#### F4. Start scheduled tasks safe: copies, drafts, low-risk summaries, and check each run
- **What it says:** The safety lesson: test new workflows on copies of the data first, and have scheduled tasks draft for your review rather than send, until you trust them. The support safety page: start with low-risk tasks such as summaries; avoid sensitive data and hard-to-undo actions (messages, purchases, changes); review outputs after each run; pause or delete tasks you aren't using. The rollout tutorial: check the first run the way you would check a new employee's first report, because a task that runs on time but posts the wrong thing is one people quietly stop trusting.
- **Source:** Best practices for working safely (Cowork lesson 11); Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely, "Be cautious with scheduled tasks"; Scaling workflows with Claude Cowork at your organization, "Phase 3: Habit". Read 9 November 2026.
- **Kind:** Academy course lesson; support article; Academy tutorial
- **Current?** Current.
- **Bears on:** A weekly study summary or reading digest is a good first scheduled task; anything that emails a teacher is not. (Helper's inference.)

#### F5. A recurring request needs five parts, including what to do when there's nothing to report
- **What it says:** The Tag scheduling lesson's exercise checks a routine request for five parts: when to run, where to look, how to decide what counts, what to post, and what to do in edge cases. Its sample (sample text) ends: "If nothing needs attention, post nothing." So a post from that routine always means something needs a look. Treat the first result as a draft and reply with what you want different; Claude applies the feedback to later runs. The good-habits page adds: for anything recurring, spell out each post's format (length per item, a status legend, what to leave out), or point at a past post whose format you liked and tell Claude to use it from now on.
- **Source:** Put recurring work on a schedule (Claude Tag lesson 8), https://academy.claude.com/courses/introduction-to-claude-tag/put-recurring-work-on-a-schedule; Good habits for working with Claude Tag, "Specify the output format for anything recurring". Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** Claude Tag (beta). The five parts apply to any scheduled prompt (helper's inference).
- **Bears on:** The lesson's reason for the empty-day rule: on a quiet day the routine posts nothing, so a post from it always means there is something to look at. That this is the part most often left out is the helper's inference.

#### F6. Turn a task you just did into a skill by asking for it
- **What it says:** Several Cowork use cases end with the same sample line: "Make what we've done in this task so far into a skill", or edit an existing skill with my feedback. The course's skills lesson suggests starting a chat that names the recurring process you're tired of re-explaining and asks Claude to walk you through what it needs to know. Claude asks what the skill should do, when it should trigger, what good output looks like and what resources to use; answer with real examples. To change a skill later, give Claude the correction and ask it to update the skill. Before relying on or sharing a skill, the course's eval lesson compares outputs with and without the skill and says to change one thing at a time.
- **Source:** Thread to decision doc, https://academy.claude.com/use-cases/thread-to-decision, "Make Cowork work for you" (the same line appears on other use cases, including Daily bookends, https://academy.claude.com/use-cases/morning-evening, and Prep call look-ahead, https://academy.claude.com/use-cases/week-ahead-prep); Skills: Teach Claude Cowork your way (lesson 7), https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks, "Build a skill with Claude"; Validating skills for plugins (lesson 12), https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins. Read 9 November 2026.
- **Kind:** Academy use cases; Academy course lessons
- **Current?** Current. Skill design and evals in depth: `Skills.md` and `Testing changes (evals).md`.
- **Bears on:** The order is: do the task well once, then capture it. A skill written before a successful run captures guesses. (Helper's inference.)

#### F7. Turning a repeated chore into a workflow: sort the steps, describe them, test on past cases, and keep a review step (added after first check)
- **What it says:** Two AI Fluency lessons walk through building a repeated workflow with human review (an event team's email replies; a shop's weekly bill-payment recommendation). Both say that before building, you should use an AI tool that doesn't train on your data, since both workflows handle personal or financial details. The shared steps:
  1. Look at your real workload first: list 5 to 10 repetitive tasks with how often they happen, how long they take, whether they are standard, and (small-business version) what happens if one is done imperfectly.
  2. Sort each into: AI can handle; AI can assist, a person decides; a person should handle (high stakes, emotional, complex judgment). The question is whether AI should do it, not whether it can.
  3. Describe the product (inputs and outputs), the process (first step, decision points, when to hand to a person, what it needs access to) and the performance (tone, how to handle uncertainty, what it must never do; for example, never guess and flag for review instead).
  4. Test with 3 to 5 real past examples, or, as the shop owner did, on past months where the right answers were already known. His tests found already-paid invoices counted as owed (about $18,000 too much) and a priority rule (largest invoices first) that was wrong for his vendors; both were fixed over two rounds of describe, check, adjust. The small-business lesson says to plan on at least 2 to 3 rounds of refinement before the system feels reliable.
  5. Plan the review: every output or a sample, what evidence would let you reduce checking, and what would make you pause the workflow. The person still makes and sends the final decisions.
- **Source:** Workflow augmentation (AI Fluency for nonprofits), https://academy.claude.com/courses/ai-fluency-for-nonprofits/workflow-augmentation; Tying it all together (AI Fluency for small businesses), https://academy.claude.com/courses/ai-fluency-for-small-businesses/tying-it-all-together. Both undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Model-agnostic. Both also cover being open about AI's role with the people affected.
- **Bears on:** Testing on past cases where you already know the right answer is a check anyone can run before trusting a repeated task (see F3–F4 and E2). (Helper's inference.)

#### F8. After a model change, review old skills and memory: corrections written for the old model can hold back the new one (added after first check)
- **What it says:** The Fable 5 in Cowork article says saved instructions such as skills and memory files written for an earlier model often carry corrections that model needed, and that carried forward, those old corrections can hold back a new model. Its sample prompt (sample text, paraphrased) asks Claude to go through your skills and saved memory and say which still fit and which were written for an older model. It also says Fable 5 tends toward a more terse or hard-to-follow writing style in longer sessions, and suggests setting your style preferences in prompts or project instructions.
- **Source:** Working with Claude Fable 5 in Claude Cowork, https://claude.com/resources/articles/working-with-claude-fable-5-in-claude-cowork, section "Invest in your Claude Cowork setup". 16 July 2026. Read 9 November 2026.
- **Kind:** Anthropic article (claude.com resources)
- **Current?** Written for Fable 5. The Fable 5.2 page says the same about stale notes (D4), and Anthropic's human-agent teams blog says to retest tasks when models change (G5).
- **Bears on:** A project's standing files need a review after each model change, not only when something breaks. (Helper's inference.)

### G. Long tasks and work that spans sessions

#### G1. Keep a progress file that records failed approaches and why
- **What it says:** An Anthropic research post on a multi-day scientific coding project (Opus 4.6) describes the setup. Iterate on the plan with Claude first, then store it in a CLAUDE.md file at the project root, which Claude keeps in context and can update. Keep a progress file (a CHANGELOG) as the agent's lab notes; the post says a good one could track current status, completed tasks, accuracy tables at checkpoints, known limits, and failed approaches with reasons (suggestions, not a fixed list). Without the failures, "successive sessions will re-attempt the same dead ends". The post's example rules for CLAUDE.md: commit and push after each meaningful unit of work, and run the tests before every commit. It also says to give the agent a way to measure progress (a reference to compare against). A loop sent the agent back when it claimed it was done. What went wrong: for a while the agent tested only at one parameter point, which greatly reduced how many bugs the tests could catch, and it spent hours chasing bugs a domain expert would spot instantly.
- **Source:** Long-running Claude for scientific computing, https://www.anthropic.com/research/long-running-claude. Published 23 March 2026, Siddharth Mishra-Sharma. Read 9 November 2026.
- **Kind:** Research
- **Current?** Opus 4.6 era. Not in the 31 October research. The progress-file idea matches the long-running-agents post covered in `Long chats and context.md` (finding 17); the new detail here is the stress on logging failures with reasons. The Fable 5.1 compaction list in that file (finding 10) also asks the summary to keep options raised, tried or set aside, and why.
- **Bears on:** For any multi-session project, a running "tried, didn't work, because…" list stops a new chat from repeating dead ends. (Helper's inference; the post is about code.)

#### G2. Make getting the result somewhere lasting part of "done" for long work
- **What it says:** For long-running work, make delivery to a durable place part of the definition of done: post the file, push the branch, or open the draft as it goes. The same page says to start a new thread for each new task, so each session starts with full room and stays reviewable, and to keep follow-ups on the same task in the same thread.
- **Source:** Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits, "Give every task a definition of done" and "Start a new thread for a new task". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, beta product. The one-task-per-session idea matches `Long chats and context.md` (findings 6 and 14).
- **Bears on:** Long work should save as it goes, so a stopped session doesn't lose everything. (Helper's inference.)

#### G3. Long Cowork tasks keep running in the cloud, but tasks that use local files need the app open
- **What it says:** The current Get started article says long tasks can run for long periods without conversation timeouts or context limits. Cloud sessions keep running when you close the laptop. Tasks that use local files or the browser still need the desktop app open. The safety article says new desktop tasks on Pro, Max and Ultra now run in the cloud, while tasks started on your computer before October 6 keep running there. Grouping related work into one task and starting new conversations for unrelated work helps you stay within usage limits.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork; Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely, section 9. Both "Updated this week", read 9 November 2026.
- **Kind:** Support articles
- **Current?** Newer than the Academy tutorial videos, which say the app must stay open.
- **Bears on:** Before leaving a long task, check whether it needs your computer's files. If so, the computer and app must stay on. (Helper's inference from the two articles.)

#### G4. Ask for a closing report written for someone who didn't watch
- **What it says:** The Fable 5.2 page says people who read a final report after long agentic work "usually haven't seen the tool calls or files behind it". Its sample text tells the model to write for an intelligent but low-context reader, put key points first, use plain words, avoid terms it made up during the work, and use short sentences. In testing, reports got less dense. It also gives sample text asking for a one-line plan at the start, brief updates, and a closing recap that stands on its own (what was found, what was done, what's next).
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Make reports easy to follow" and "Keep users informed during long turns". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New since 31 October (Fable 5.2). Similar advice for Opus 5.5 and Fable 5.1 is in `Working with the person.md`, section C.
- **Bears on:** "Write the summary for someone who didn't see the work" is a useful line for any delegated task's last step, since that reader is usually you, later. (Helper's inference.)

#### G5. Grow Claude's independence one kind of task at a time, based on its record
- **What it says:** The human-agent teams course: "Grant autonomy in proportion to demonstrated reliability, then expand it deliberately." Its getting-started checklist: give the agent one visible job first, have a person review its output for the first few days, and after it has handled one kind of task well several times in a row, widen what it may do on that kind of task. When you explain the same thing twice, turn it into written instructions. Hold a weekly look-back on what's working. Anthropic's blog adds that its engineers have sent agents to handle 500 bug fixes on their own, but that it didn't start that way; they started with manual review and checklists, and tracked which task types each agent had earned. It also says to "retest tasks as models change and improve", because old guardrails can hold back a more capable model. The Tag ownership lesson draws a scale from minutes (an answer) to weeks (a job Claude owns).
- **Source:** What a strong human-agent team looks like (lesson 3), https://academy.claude.com/courses/building-effective-human-agent-teams/what-a-strong-team-looks-like; Some practical ways to get started (lesson 5), https://academy.claude.com/courses/building-effective-human-agent-teams/practical-ways-to-get-started; Lessons from Anthropic on building effective human-agent teams, https://claude.com/blog/building-effective-human-agent-teams (24 June 2026); Expand what Claude owns, https://academy.claude.com/courses/introduction-to-claude-tag/expand-what-claude-owns. Read 9 November 2026.
- **Kind:** Academy course lessons (beta course); news (claude.com blog)
- **Current?** 2026. Written for teams, but the trust rule is general.
- **Bears on:** For one person: let Claude do more on its own only for the kinds of task where it has already done well several times, and recheck after a model change. (Helper's inference.)

### H. Shared work: writing things down, roles and a goal

#### H1. If it isn't written down where Claude can read it, Claude can't use it
- **What it says:** The human-agent teams course's key rule: work in public and give agents broad context, because "if it isn't written down and accessible, it doesn't exist". Decisions made in a meeting or a private message should be posted the same day. Its reflection question asks which recent decision "was made out loud and never written down". The blog adds that agents are now a main reader of team documents, so write them so agents can find them.
- **Source:** Some practical ways to get started (lesson 5), https://academy.claude.com/courses/building-effective-human-agent-teams/practical-ways-to-get-started (the quoted line; lesson 3, "Key takeaways", says the same); How is a multiplayer agent different from traditional AI tools? (lesson 2), https://academy.claude.com/courses/building-effective-human-agent-teams/how-multiplayer-agents-differ, "Lesson reflection"; Lessons from Anthropic on building effective human-agent teams, "Lesson 1". Read 9 November 2026.
- **Kind:** Academy course lessons (beta); news (claude.com blog)
- **Current?** 2026.
- **Bears on:** For a solo project the same holds across chats: a decision made in one chat doesn't exist for the next unless it is saved to a file the next chat reads. (Helper's inference.) See `Files, memory and organization.md`.

#### H2. Clear roles and a written goal set by a person let Claude propose useful work
- **What it says:** The course's four principles: clear roles (one list of jobs, each with one owner, agents included, with human judgment on the most important calls), a written "north star" goal that humans set, gradual release of trust (G5), and the right access to information. An agent that knows the goal can bring useful work nobody assigned; the course's example is an agent noticing a dip in a key number and bringing an analysis to the team meeting. The Tag ownership lesson gives sample text for handing over an ongoing job: the goal, what Claude owns, what to read, what to get itself, and what to bring back ("anything about scope, timeline, or a real trade-off, grouped twice a week").
- **Source:** What a strong human-agent team looks like (lesson 3); Some practical ways to get started (lesson 5); Expand what Claude owns (Claude Tag lesson 10), "Try it". Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** 2026, beta course.
- **Bears on:** A one-line written goal at the top of a project's instructions file gives Claude something to measure suggestions against. (Helper's inference.)

#### H3. Five readiness questions before handing work to an agent
- **What it says:** Is the information open and searchable rather than in private messages? Is it written down who owns what, agents included? Does everyone, agents too, have the tools for the job? Can an agent's key work be checked (rubric, test, or second agent) before a person sees it? Is there a written goal everyone can point to? An agent without access "does thin work, guesses, or makes mistakes".
- **Source:** Organizational checklist (lesson 4), https://academy.claude.com/courses/building-effective-human-agent-teams/organizational-checklist. Undated (© 2026), read 9 November 2026.
- **Kind:** Academy course lesson (beta)
- **Current?** 2026.
- **Bears on:** The same five questions work as a quick check before any big delegated task: is the material reachable, is ownership clear, does Claude have the tools, is there a check, is the goal written? (Helper's inference.)

## Changes since the 31 October research

- **Chat and Cowork are being merged into one conversation** (staged rollout), so you no longer pick a mode first. Claude decides how big a job your message is (A2). The tutorial videos and the lesson 4 transcript still show a separate Cowork tab; the course's first lesson already allows for both versions.
- **Permission modes renamed.** The current Get started article lists Manual (formerly "Ask before acting"), Auto (Claude reviews each action for safety; default on Pro, Max, Ultra and Team), and Skip (formerly "Act without asking"). The safety article calls them "Manually approve", "Automatically approve" and "Skip all approvals". Manual is the default on Enterprise. The Academy course still uses the old names.
- **Where tasks run.** New desktop tasks on Pro, Max and Ultra now run in the cloud; tasks started on the computer before October 6 keep running there. Scheduled tasks run remotely unless they need local files or apps (F3, G3). An "Ultra" plan now appears in plan lists.
- **Fable 5.2 page** (new model since 31 October): say exactly what you want when resuming instead of "continue"; approval rules are applied as written; cautious notes pile up across sessions and should be pruned; final reports should be written for a low-context reader (C5, D4, G4). The page also reports one observation: in an agentic coding product at higher effort (xhigh and max), Fable 5.2 used helpers to review its own work, which Fable 5.1 didn't do on the same tasks ("Set expectations for subagents").
- **Claude Code best practices restructured** around "tell Claude what it can't see", "give it a check to run", "enforce the rules that can't have exceptions" and "change a default". It now features `/goal`, a separate model checking a completion condition after each turn (E3). Explore-plan-code-commit is taught in the Academy's Claude Code 101 but is not a section of the current page. (The 31 October files don't record whether it was there then.)
- **New sources not in the 31 October research:** the human-agent teams course and blog (24 June 2026), the Claude Tag good-habits page and course, the Cowork product guide, and the long-running scientific computing post (23 March 2026).
- **Dispatch** (assigning tasks from your phone) is no longer offered to new users, per the "one Claude" article.

## Where sources disagree

- **Do scheduled tasks need the computer on?** The tutorial "Delegating and scheduling tasks in Claude Cowork" says the computer must be awake and the desktop app open, and that missed runs happen when you're back. The course's lesson 3 says tasks that only use connectors run remotely, and tasks needing local files run on your computer. The current support article says scheduled tasks run remotely even when the computer is asleep or the app is closed, unless they need local files or apps. The support article is the newest.
- **Which elements make a brief.** Cowork course: deliverable, inputs, nuance. Support ("one Claude"): outcome, format, inputs. Product guide: context, output (format, length, audience, tone). Tag lesson: goal and why, inputs and an example, a way to check, priorities (including which decisions come back), form. AI Fluency: product, process, performance. The lists don't conflict. Among these brief lists, only the Tag lesson includes a way to check and a decision rule, though the Tag good-habits page (B7, D3, E1) and the human-agent teams checklist (H3) also cover checks and decisions. Only AI Fluency includes how Claude should behave with you.
- **Plan first, or just run?** The Cowork course says Claude shows its plan and waits for approval. The Claude Code best-practices page says a plain first prompt usually does the right thing. The Tag lesson suggests asking for a plan outline for big, complex tasks that need planning. The current Get started article says "review Claude's approach, then let it run", and Auto mode is now the default on most plans. These fit a split by task size (C4), but no page states that rule.
- **"Keep going" lines.** Claude Code's "What you can stop doing" table says lines telling Claude to keep going or loop until done now cause over-work more than they fix stalls; use a check or `/goal` instead. The Fable 5.2 page offers a "Finishing work" block for long multistep tasks because the model sometimes ends early, especially at low and medium effort. The settings differ (Claude Code's harness versus an API system prompt for unattended work). Its fix is a prompt block that begins by asking the model to avoid stopping while it still owes work. A sharper conflict: the Claude Code table says that if a run stops short, say `continue`; the Fable 5.2 page says to say clearly what you want instead of a bare "continue".
- **Skim the plan, or read it closely?** The Cowork safety lesson says Claude lays out its plan in the progress tab and to skim it, with three questions in mind. The Claude Code in Action lesson says to actually read the plan and not skim it. The settings differ (a Cowork task versus a long coding session), but the advice points opposite ways (C2).
- **Constraints in the prompt.** The Cowork safety lesson says to name the bounds in the prompt (for example, draft only and message no one). Tag's good-habits page says constraints in a prompt steer but don't restrict. These fit together: write the bound in the brief and also set the permission mode or access to enforce it.

## What first-party sources don't cover

- **Delegating schoolwork specifically** (a history paper, a lab report) beyond the AI Fluency courses and the student presentation use case. The student course "AI Fluency for students" (including "AI as a learning partner") is covered in the separate research file `Learning and schoolwork.md`; this file did not read its lessons. Searched Academy for "student research paper study plan": my search returned one result ("Turn research into presentations"); the checker's later run of the same search returned five, including "AI as a learning partner".
- **A `/goal`-style completion check in Cowork or chat.** Searched Academy for "completion condition goal keep working until done Cowork"; results included Cowork lessons and use cases as well as Claude Code pages, but only the Claude Code pages describe a user-set completion condition. The Cowork pages describe Claude checking its own output ("Verify" step).
- **A hand-off template for non-coding work.** Still none beyond the progress-file pattern (G1) and the Fable 5.1 compaction list (`Long chats and context.md`, finding 10).
- **How large a delegated task can be before quality drops.** No page gives a size or time limit for one Cowork task. The Tag lesson's scale (minutes to weeks) is about trust, not capacity.
- **What scheduled-task runs carry over from earlier runs.** The support article says each run is its own session; the "Delegating and scheduling" tutorial says each run has fresh context; the course's lesson 6 says project scheduled tasks run with the project's context. None says whether a run sees earlier runs' output other than through files or project memory. The Daily bookends use case shows the file route on purpose: each run writes a dated file and the next run reads it, so context builds up without re-explaining.
- **Both quiz lessons** (Cowork course lesson 15, human-agent teams lesson 6) are outline-only on the Academy server and were not read. The product guide's plugins chapter was read only through a summarizing fetch. Video-only lessons were read from their text and transcripts only.

## Sources

- Introduction to Claude Cowork (course page), https://academy.claude.com/courses/introduction-to-claude-cowork (undated, © 2026; read 9 November 2026). Lessons read:
  - What is Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/what-is-cowork
  - Setting up Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up
  - What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks
  - Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop
  - Get better results faster, https://academy.claude.com/courses/introduction-to-claude-cowork/research-analysis-at-scale
  - Standing context: Global instructions and projects, https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context
  - Skills: Teach Claude Cowork your way, https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks
  - Plugins: Encode your team's expertise, https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist
  - Claude in Chrome, https://academy.claude.com/courses/introduction-to-claude-cowork/claude-in-chrome (video transcript mentions Sonnet 4.5, so the video is older)
  - Claude for Microsoft 365, https://academy.claude.com/courses/introduction-to-claude-cowork/claude-for-microsoft-365
  - Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model
  - Validating skills for plugins, https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins
  - Share what you build with your team, https://academy.claude.com/courses/introduction-to-claude-cowork/share-what-you-build-with-your-team
  - Wrap up and next steps, https://academy.claude.com/courses/introduction-to-claude-cowork/troubleshooting-next-steps
  - Quiz on Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/quiz-on-claude-cowork (outline only)
- Building effective human-agent teams (beta) (course page), https://academy.claude.com/courses/building-effective-human-agent-teams (undated, © 2026; read 9 November 2026). Lessons read:
  - Why multiplayer AI matters, https://academy.claude.com/courses/building-effective-human-agent-teams/why-multiplayer-ai-matters
  - How is a multiplayer agent different from traditional AI tools?, https://academy.claude.com/courses/building-effective-human-agent-teams/how-multiplayer-agents-differ
  - What a strong human-agent team looks like, https://academy.claude.com/courses/building-effective-human-agent-teams/what-a-strong-team-looks-like
  - Organizational checklist, https://academy.claude.com/courses/building-effective-human-agent-teams/organizational-checklist
  - Some practical ways to get started, https://academy.claude.com/courses/building-effective-human-agent-teams/practical-ways-to-get-started
  - Course quiz, https://academy.claude.com/courses/building-effective-human-agent-teams/course-quiz (outline only)
- Delegating your first task in Claude Cowork (tutorial), https://academy.claude.com/tutorials/delegating-your-first-task-in-claude-cowork (undated; read 9 November 2026)
- Delegating and scheduling tasks in Claude Cowork (tutorial), https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork (undated; read 9 November 2026)
- Get started in Claude Cowork in three steps (tutorial), https://academy.claude.com/tutorials/get-started-in-claude-cowork-in-three-steps (undated; read 9 November 2026)
- Scaling workflows with Claude Cowork at your organization (tutorial), https://academy.claude.com/tutorials/scaling-workflows-with-claude-cowork-at-your-organization (undated; read 9 November 2026)
- Choosing between Claude Cowork or Chat (tutorial), https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat (undated; read 9 November 2026)
- How to select the right effort setting in Claude (tutorial), https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat (undated; read 9 November 2026)
- Claude Cowork product guide, https://claude.com/resources/guides/claude-cowork-product-guide (undated, © 2026; read 9 November 2026), chapters: What is Claude Cowork? (/what-is-claude-cowork), Product overview (/product-overview), Getting started (/getting-started), Extending Claude Cowork with plugins (/extending-claude-cowork-with-plugins; summary only), Popular use cases (/popular-use-cases), Best practices and tips (/best-practices-and-tips), Upleveling your work with Claude Cowork (/upleveling-your-work-with-claude-cowork)
- Building your first workflow with Cowork (webinar page), https://claude.com/resources/webinars/recurring-building-your-first-workflow-with-cowork ("multiple dates", presenters Amelia Pedone and Shannon McNeil; read 9 November 2026). Page text only: a 45-minute session building a weekly digest, explaining permissions, and turning it into a scheduled task. No findings drawn beyond that outline.
- Introduction to Claude Tag (course page), https://academy.claude.com/courses/introduction-to-claude-tag (read 9 November 2026), and lessons: Put recurring work on a schedule (/put-recurring-work-on-a-schedule), Write a request Claude can work with (/write-a-request-claude-can-work-with), Expand what Claude owns (/expand-what-claude-owns)
- AI Fluency: Framework and foundations (course page), https://academy.claude.com/courses/ai-fluency-framework-foundations (read 9 November 2026), and lessons: A closer look at Delegation (/a-closer-look-at-delegation), Project planning and Delegation (/project-planning-and-delegation), A closer look at Description (/a-closer-look-at-description)
- AI Fluency for students (course page only), https://academy.claude.com/courses/ai-fluency-for-students (read 9 November 2026; lessons not read)
- Delegation & the builder's toolkit (AI Fluency for builders), https://academy.claude.com/courses/ai-fluency-for-builders/delegation-the-builder-s-toolkit (undated; read 9 November 2026)
- Steering long sessions (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions (undated; read 9 November 2026)
- The explore → plan → code → commit workflow (Claude Code 101), https://academy.claude.com/courses/claude-code-101/the-explore-plan-code-commit-workflow (undated; read 9 November 2026)
- Academy use cases (all undated, read 9 November 2026): Adapt a standard textbook page to every reading level, https://academy.claude.com/use-cases/adapt-a-standard-textbook-page-to-every-reading-level; Process batches of vendors with Cowork, https://academy.claude.com/use-cases/process-batches-of-vendors-with-cowork; Build a daily briefing across your tools, https://academy.claude.com/use-cases/build-a-daily-briefing-across-your-tools; Thread to decision doc, https://academy.claude.com/use-cases/thread-to-decision; Turn research into presentations, https://academy.claude.com/use-cases/turn-research-into-presentations; Daily bookends, https://academy.claude.com/use-cases/morning-evening; Prep call look-ahead, https://academy.claude.com/use-cases/week-ahead-prep
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices (live doc, undated; read 9 November 2026)
- Keep Claude working toward a goal, https://code.claude.com/docs/en/goal (live doc, undated; read 9 November 2026)
- Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits (live doc, public beta, undated; read 9 November 2026)
- Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (live doc, undated; read 9 November 2026)
- Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork ("Updated this week"; read 9 November 2026)
- Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude ("Updated over a week ago"; read 9 November 2026)
- Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork ("Updated this week"; read 9 November 2026)
- Use Claude Cowork safely, https://support.claude.com/en/articles/13364135-use-claude-cowork-safely ("Updated this week"; read 9 November 2026)
- Best practices for getting started with Claude Cowork, https://claude.com/blog/best-practices-for-getting-started-with-claude-cowork (3 June 2026, Austin Lau; read 9 November 2026)
- Lessons from Anthropic on building effective human-agent teams, https://claude.com/blog/building-effective-human-agent-teams (24 June 2026, Kristen Swanson; read 9 November 2026)
- Long-running Claude for scientific computing, https://www.anthropic.com/research/long-running-claude (23 March 2026, Siddharth Mishra-Sharma; read 9 November 2026)
- Write the design doc or RFC (use case), https://academy.claude.com/use-cases/design-doc (undated, © 2026; read 9 November 2026)
- PRD from a problem statement (use case), https://academy.claude.com/use-cases/prd-from-a-one-pager (undated, © 2026; read 9 November 2026)
- Using Claude Code: Spending your effort, https://claude.dev/blog/spending-your-effort/ (25 September 2026, Thariq Shihipar; read 9 November 2026)
- Working with Claude Fable 5 in Claude Cowork, https://claude.com/resources/articles/working-with-claude-fable-5-in-claude-cowork (16 July 2026, Josefina Albert; read 9 November 2026)
- How people are using Claude Cowork, https://claude.com/resources/articles/how-people-are-using-claude-cowork (7 July 2026, no author listed; read 9 November 2026)
- Workflow augmentation (AI Fluency for nonprofits), https://academy.claude.com/courses/ai-fluency-for-nonprofits/workflow-augmentation (undated, © 2026; read 9 November 2026)
- Tying it all together (AI Fluency for small businesses), https://academy.claude.com/courses/ai-fluency-for-small-businesses/tying-it-all-together (undated, © 2026; read 9 November 2026)
