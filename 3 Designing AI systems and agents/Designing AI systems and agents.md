# Designing AI systems and agents

This file covers what Anthropic says about building systems out of Claude: when one well-built request is enough, when to chain steps into a workflow, when to let an agent choose its own steps, when to use several agents, how to check work, how to keep state between runs, how to design tools, and how to keep such a system safe with a person in charge. It matters for any project run with Claude, from a history paper or a physics project to a personal app or a class, because the same choices come up every time: how much structure to build, what to write down, what to check, and what the person keeps for themselves. Most of Anthropic's material is written for developers building products, so section J translates it, marked as the helper's inference, into principles for a personal project system. Section M is different: it is mostly outside research on how people react to an AI product, for anyone building one for others.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Findings were added, and the older ones re-judged, on 28 December 2026.

## In short
As of 2026-12-28.

1. **Start with one well-prepared chat or one agent.** Add fixed steps, helpers or review loops only when a test on real examples shows the simple version falls short. Work with fixed rules may not need an agent at all. (A2, A5, B5, C1, C7)
2. **Write down what a good result looks like before you start,** as lines that can each be checked. If you can't, have Claude study a good example and say what makes it good. (A2, D3, D5)
3. **Give Claude a way to check its own work, then get one fresh look at the end.** Be wary of a cheaper model for that look: in one test, on data questions, it lost most of the benefit. Afterwards, read what changed, not Claude's summary, and ask for a list of what failed or wasn't covered: a run marked "completed" or "success" can hide failed work or a failed sign-in. (C10, D1, D2, D4, D6, E2, L6)
4. **Save your approval for things that can't be undone,** such as sending, paying or deleting. People tire of approving everything and stop reading. Keep looking things up separate from changing them, so you can allow one and confirm the other. (F3, F5, G1, G4, G11, M17)
5. **Have the agent plan first, and make each approval request show what the action would lead to.** In one recent test with 48 people, planning first cut how often a bad action came up, from 85% of sessions to 58%, but people stopped only about one in five of those that did. In another, with 80 people, they approved 55% of harmful requests from a bare prompt and 24% to 33% when they saw their original instructions and the earlier steps. (M18, M20)
6. **Limit what Claude can reach; don't count on a rule to stop it.** Outside text can carry planted instructions, so keep the reading of it apart from the power to act, or approve each action yourself. Give each agent its own short-lived credentials, and think through everything its access makes possible, not only the use you had in mind. (G1, G3, G8, G9, G12, G13)
7. **Use many agents only for big jobs with separate parts.** Keep step-by-step work in one place, and run only as many sessions as you can review. Several agents usually use several times the tokens of one, though on one job too big for a single context window, cheaper helpers cut the cost by about a third. (C2, C6, C9, C11, I2)
8. **Leave a file at each stage and keep your decisions where Claude can read but not rewrite them.** Say which file wins when two disagree. Keep reference files short, organized and up to date: on Anthropic's data team's own tests, skills (short guides plus a set way of working) took Claude from at most 21% right to over 95%, and a month without proper upkeep cut that to about 65%. (E2, E3, J3, K1, K2, K3)
9. **If other people will use what you build, plan for when it is slow, unsure or wrong.** Say what it is doing during a long wait, and make results easy to fix or undo. Don't count on citations or a "can make mistakes" line to make people check: in one test they checked citations on one answer in ten, and in another that wording made no significant difference. If it can't do all of what was asked, offering the safe part went down better than a flat no. (M2, M4, M9, M11, M21)
10. **When a new model comes out, run a few saved cases again** and remove steps that no longer help. Opus 5.6 and Sonnet 5.6 arrived on 21 December, and most of the cost figures here are from older ones. (C4, I1, I2, I3, J6)

## Contents

- Findings
  - A. Choosing how much to build: one request, a workflow, or an agent
  - B. The building blocks and patterns
  - C. One agent or many
  - D. Checking work and defining "done"
  - E. State, memory and hand-offs between steps
  - F. Tools: the agent's interface
  - G. Safety, trust and keeping a person in charge (G7a and G7b added after the first check)
  - H. Claude Managed Agents: what Anthropic's hosted version teaches
  - I. How much structure, what it costs, and how to measure it
  - J. Principles for a personal project system (helper's inference)
  - K. Giving an agent your own knowledge
  - L. From a working version to daily use
  - M. The human side: what the people using it see and do
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- What section M doesn't cover
- Sources

## Findings

### A. Choosing how much to build: one request, a workflow, or an agent

#### A1. Workflows follow steps your code sets; agents choose their own steps; start with the simplest thing that works
- **Track:** status: current | by: Anthropic (Erik Schluntz, Barry Zhang) | from: anthropic | published: 2024-12-19 | checked: 2026-12-28 | shelf: 365d | about: agents, harness, frameworks
- **What it says:** Anthropic calls every multi-step setup an "agentic system" and splits it in two. In a workflow, the model and tools follow paths written ahead of time in code. In an agent, the model decides its own process and which tools to use. Agentic systems often trade speed and cost for better results, so add complexity only when it is needed. For many uses, one model call improved with retrieval and in-context examples is enough. On frameworks: start with direct API calls, since most patterns take a few lines. If you use a framework, understand what it does underneath, because its layers can hide the prompts and responses and make debugging harder. The successful teams Anthropic worked with mostly used simple, composable patterns, not complex frameworks. Exact words: "we recommend finding the simplest solution possible".
- **Source:** Building effective agents, https://www.anthropic.com/engineering/building-effective-agents, opening sections ("What are agents?", "When (and when not) to use agents", "When and how to use frameworks"). Published 19 December 2024, page metadata modified 9 October 2026. Read 9 November 2026.
- **Kind:** engineering post
- **Current?** Written in the Claude 3.5 era. The page now carries a note that much of the tooling it describes has changed since December 2024, and it points readers to Managed Agents. The definitions and the simplest-first advice are repeated in 2026 Academy material (A2, A3), so the core still stands. The frameworks it names are the Claude Agent SDK, Strands Agents SDK, Rivet and Vellum; whether each is still current wasn't checked. **28 December 2026:** Anthropic's December 2026 method for building agents (A5) still points to this post for the patterns to reach for first; only the tools it names have aged.
- **Bears on:** Before building any multi-step setup for a project, ask whether one well-prepared chat, with the right files and an example or two, already does the job. (helper's inference)

#### A2. The Academy's ladder: write down what "good" looks like, test the simplest option, and move up only when a test shows it falls short
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agents, evals, harness
- **What it says:** The three options differ in who decides the next step. With one request, nothing happens next. In a workflow, your code decides. With an agent, Claude decides. The steps:
  1. Write down what a good result looks like before choosing.
  2. Try a single request (it can carry looked-up articles and a few past examples you liked). Run it on real past inputs and grade each result. This test is an eval.
  3. If it falls short, first improve its instructions, articles and examples.
  4. A sign you need a workflow: fixing one kind of input makes another kind worse (adding refund rules made technical replies worse).
  5. Choose a workflow when you can list the steps before the first input arrives. Each step can be logged, graded and checked before the next one runs. A workflow makes people wait longer, and your test has to show the gain is worth it.
  6. Choose an agent only for open-ended tasks where you can't list the steps or predict how many there will be. An agent costs more, its mistakes can build on each other, and it is harder to test.
  
  Before choosing an agent, answer three questions. Is the better result worth the cost and wait? Does Claude do this kind of task well? Can a wrong step be caught and recovered from, by tests, review or rollback? If any answer is no, stay with a workflow or a single request, and send the rest to a person. In the page's example, a person approves each refund, which is what makes the third answer yes. Exact words (a heading): "Move to an agent only when you can't".
- **Source:** One request, a workflow, or an agent, https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent, all sections. Undated. Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current; it links to the Managed Agents tutorial and to "Introduction to evals". Written for API builders. **28 December 2026:** The page is unchanged. Newer Anthropic articles keep the test-first rule but are quicker to start with a single agent loop than with fixed steps (B5).
- **Bears on:** A test for any new step in a project system: what result tells you the simpler version wasn't enough? The third question (can a wrong step be caught?) is a good check on anything that writes, sends or deletes. (helper's inference)

#### A3. Workflows are more reliable and easier to test; agents are more flexible but finish fewer tasks
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agents, harness | see: B5
- **What it says:** The "Building with the Claude API" course compares the two. Workflows: Claude focuses on one subtask at a time, which usually means higher accuracy; they are far easier to test because you know each step; they are more predictable; but they are less flexible and need more planning up front. Agents: more flexible, can combine tools in unplanned ways, can ask the user for more input; but they have a lower task completion rate, are harder to test, and behave less predictably. The course's recommendation is to use workflows where possible and agents only when truly required. Exact words: "Users probably don't care that you've built a fancy agent".
- **Source:** Workflows vs agents, https://academy.claude.com/courses/building-with-the-claude-api/workflows-vs-agents, all sections. Undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated and model-neutral. The same lesson appears in the Claude on Google Cloud course. Newer pages (A2) agree. **28 December 2026:** Fixed steps are still easier to test, but the lesson gives no figures or model for agents finishing fewer tasks, and Anthropic's newer patterns article calls a single agent loop often the right starting point, with fixed steps added only where a test shows a gain (B5).
- **Bears on:** Repeated jobs in a project (formatting a source list, checking a lab report against a rubric) are better as fixed steps than as open-ended requests. (helper's inference)

#### A4. Chaining fixes the "long prompt problem": draft first, then a focused revision pass
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, harness, writing
- **What it says:** A chaining workflow splits a big task into steps that run in order, each building on the last, with optional non-AI processing between steps. The lesson's main case: a prompt with many constraints (no emojis, no mention of being an AI, no clichés, professional tone) still comes back breaking some of them. Instead of piling more rules into one prompt, accept that the first draft may be imperfect, then send a second request that gives Claude the draft and only the revision task (the page's sample revision prompt lists three numbered fixes). Claude does better when it can focus on revision alone. Use chaining when a task has many requirements, when Claude keeps ignoring some constraints in long prompts, or when outputs need checking between steps.
- **Source:** Chaining workflows, https://academy.claude.com/courses/building-with-the-claude-api/chaining-workflows, sections "The Long Prompt Problem", "The Chaining Solution", "When to Use Chaining". Undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; its example output is of an older model's style. The principle matches the prompt-chaining-with-gates pattern (B1). **28 December 2026:** Anthropic's 2026 patterns article (B5) still lists draft, review and polish as a good use of fixed steps. Neither page tests it on a current model, so compare one pass with two on your own work.
- **Find on page:** "Claude can focus entirely on the revision task"
- **Bears on:** For writing with many style rules (an essay, a report), a separate pass that checks the draft against named rules may work better than a longer drafting prompt. (helper's inference)

#### A5. Before building an agent, check step by step whether plain code, a single request or an existing product would do
- **Track:** status: current | by: Anthropic (Abby Sticha) | from: anthropic | published: 2026-12-07 | checked: 2026-12-28 | shelf: 120d | about: agents, business, delegation
- **What it says:** Anthropic's engineers who build agents for customers first rule out simpler answers: an existing Claude product, plain code where the rules are fixed, a prediction model, or one request for a simple sort or summary. Most real processes mix these, so they judge each step separately. They advise an agent when the answer is yes, or mostly yes, to a checklist: the work spans several steps and systems, each case needs judgment, there is a written procedure (or one could be written in days), the output can be checked, and the trigger, inputs and definition of done each fit in a sentence. A second half asks whether it is worth building: value, volume, and whether mistakes can be tolerated or caught. A common failure is building an agent for work that proves fully rule-based once someone writes the rules down.
- **Source:** How Anthropic's engineers turn ideas into AI agents, https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents, "Rule out the other solutions first" and the "should this be an agent?" checklist.
- **Kind:** opinion. Anthropic's field team on its own method; no outcome figures.
- **Current?** Three weeks old. Adds a checklist to A1 and A2.
- **Find on page:** "building an agent for work that turns out"

### B. The building blocks and patterns

#### B1. Five workflow patterns, each with a stated "when to use"
- **Track:** status: current | by: Anthropic (Erik Schluntz, Barry Zhang); Claude Academy | from: anthropic | published: 2024-12-19 | checked: 2026-12-28 | shelf: 365d | about: agents, harness
- **What it says:** The base building block is an "augmented LLM": a model with retrieval, tools and memory. On top of it, five workflow patterns:
  - **Prompt chaining:** a fixed sequence of calls, with programmatic checks ("gates") between steps. Use when a task splits cleanly into fixed subtasks; it trades speed for accuracy. Example: write an outline, check it against criteria, then write the document.
  - **Routing:** sort the input into a category and send it to a specialised next step. Use when categories are distinct and can be sorted accurately. Example: easy questions to a smaller, cheaper model, hard ones to a stronger model.
  - **Parallelization**, two kinds: *sectioning* (independent parts run at once, for example one call screens for problems while another answers) and *voting* (the same task run several times for more confidence, for example several reviewers with different thresholds).
  - **Orchestrator-workers:** a central model breaks the task down on the fly, hands out the parts and combines the results. Use when you can't predict the subtasks in advance (unlike sectioning, where they are fixed).
  - **Evaluator-optimizer:** one call writes, another judges and gives feedback, in a loop. Use when there are clear evaluation criteria, iteration adds measurable value, and the model can both use and give useful feedback. Example: literary translation refined through critique.
  
  These are starting points, not prescriptions; combine them, measure, and add complexity only when it clearly improves results.
- **Source:** Building effective agents (A1), https://www.anthropic.com/engineering/building-effective-agents, sections "Building block: The augmented LLM", "Workflow: Prompt chaining" through "Workflow: Evaluator-optimizer", "Combining and customizing these patterns". Read 9 November 2026. The Building with the Claude API course (https://academy.claude.com/courses/building-with-the-claude-api) teaches four of the five: lessons on parallelization, chaining and routing, and evaluator-optimizer in the lesson Agents and workflows, https://academy.claude.com/courses/building-with-the-claude-api/agents-and-workflows (an image-to-CAD example with a grader looping back to the modeler; undated, read 9 November 2026). It has no orchestrator-workers lesson.
- **Kind:** engineering post; Academy course lessons
- **Current?** December 2024 patterns; four are still taught in the Academy API course. The Managed Agents multiagent page (C3) names a different set (parallelization, specialization, escalation); only parallelization recurs there. **28 December 2026:** Anthropic's December 2026 build method still calls these the patterns it reaches for first (A5). Routing has weakened: newer models can often make that choice inside one agent (B5). The post still gives all five patterns with these conditions. The API course still teaches four, but Anthropic now marks it as retiring soon, and the outlines of three of the courses replacing it list no lesson on these patterns (https://academy.claude.com/courses/building-with-the-claude-api).
- **Find on page:** "a central LLM dynamically breaks down tasks" and "an example of an evaluator-optimizer pattern"
- **Bears on:** Most project setups are one of these. A loop of draft, then fresh reader, then revise is evaluator-optimizer. A step that sorts the request and then uses the right playbook is routing. Naming the pattern makes it easier to see its stated conditions, for example that evaluator-optimizer needs clear criteria. (helper's inference)

#### B2. An agent is a model using tools in a loop, checking real results at each step, with stopping points and human checkpoints
- **Track:** status: current | by: Anthropic (Erik Schluntz, Barry Zhang); Claude Academy | from: anthropic | published: 2024-12-19 | checked: 2026-12-28 | shelf: 365d | about: agents, harness, oversight
- **What it says:** Agents start from a person's command or a discussion. Once the task is clear, they plan and act on their own, checking back when they need to. At each step they need ground truth from the environment (tool results, code output) to judge progress. They can pause at checkpoints or when blocked. Their risks are higher cost and errors that compound. The post's one stated recommendation is extensive testing in sandboxed environments with the right guardrails. It also describes, as common practice rather than a recommendation, stopping conditions such as a maximum number of iterations, and agents pausing for human feedback at checkpoints or when blocked. The appendix says agents add most value where a task mixes conversation and action, success is clear, feedback loops exist, and meaningful human oversight is built in (customer support and coding are its examples). The Academy's Claude Platform 101 course puts the same loop as observe, decide, act, repeat: you own the loop and the tools; Claude owns the reasoning.
- **Source:** Building effective agents (A1), https://www.anthropic.com/engineering/building-effective-agents, sections "Agents" and "Appendix 1: Agents in practice". The agent loop explained, https://academy.claude.com/courses/claude-platform-101/the-agent-loop-explained, "Recap". Read 9 November 2026 (the lesson only as a search excerpt then; in full on 28 December).
- **Kind:** engineering post; Academy course lesson
- **Current?** Still the standard definition in 2026 Academy courses. **28 December 2026:** The loop is unchanged, and the post still describes a maximum number of iterations and pauses for a person. The stopping points don't come by themselves: Anthropic's Agent SDK sets no turn or spending limit by default (L5).
- **Find on page:** "such as a maximum number of iterations" and "You own the loop and the tools"
- **Bears on:** Any long, open-ended project task (a research hunt across many sources) is an agent task, and benefits from a stated stopping point and a moment where the person checks in. (helper's inference)

#### B3. Three principles for agents: keep it simple, show the planning, and design the tools as carefully as a user interface
- **Track:** status: current | by: Anthropic (Erik Schluntz, Barry Zhang) | from: anthropic | published: 2024-12-19 | checked: 2026-12-28 | shelf: 365d | about: agents, harness
- **What it says:** Anthropic says it follows three principles when building agents: simplicity in design; transparency, by showing the agent's planning steps; and careful design of the "agent-computer interface" (the tools) through documentation and testing. The tool appendix gives details: give the model room to think before it commits; use formats close to ordinary text; avoid formats that need counting or escaping; write tool descriptions like a good docstring for a junior developer; test with many inputs; and "poka-yoke" the tools (make mistakes hard). Its example: the model kept making mistakes with relative file paths, so the tool was changed to require absolute paths, after which the model used it without errors. The team spent more time improving tools than the overall prompt.
- **Source:** Building effective agents (A1), "Summary" and "Appendix 2: Prompt engineering your tools". Read 9 November 2026.
- **Kind:** engineering post
- **Current?** December 2024; the tool advice is extended by the September 2025 tools post (F2). **28 December 2026:** The advice still stands, and F4 to F6 give newer, more specific rules for tools.
- **Find on page:** "we try to follow three core principles"
- **Bears on:** In a project system, the "tools" include the folder layout, templates and scripts Claude uses. Making a mistake impossible (one fixed place to write, a script that checks counts) beats a rule telling Claude not to make it. (helper's inference)

#### B4. Put in the main instructions what about a third of requests need, and leave the rest in skills
- **Track:** status: current | by: Anthropic (Ali Shazal, Matthew Koen) | from: anthropic | published: 2026-09-02 | checked: 2026-12-28 | shelf: 120d | about: skills, instructions, prompting, agents
- **What it says:** Loading a skill costs an extra turn, so anything most requests need belongs in the main instructions. The suggested starting point: if a third or more of requests need it, put it there; otherwise make it a skill, then adjust to what tests show. Safety and legal rules and key facts about the person, such as allergies, always go in the main instructions, however rarely they matter.
- **Source:** A guide to the anatomy of effective commerce agents, https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents, "System prompt or skill: decide by frequency".
- **Kind:** opinion. Anthropic's advice from building shopping agents; the one-third line is a rule of thumb with no published test.
- **Current?** Nothing else in this file says how to divide instructions between the two. For a personal project it suggests what belongs in the always-read file and what in a separate one (helper's inference).
- **Find on page:** "anything relevant to a third or more"

#### B5. Try one agent first; add fixed steps, a router or a review loop only where you can measure the gain
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-05 | checked: 2026-12-28 | shelf: 120d | about: agents, harness, evals
- **What it says:** This guide to the patterns in B1 says to try the task as a single agent call, and if that is good enough, stop. If not, find where it falls short and pick the pattern that fits: steps in sequence by default, parallel when waiting is the problem and the parts are independent, and a write-and-judge loop only when you can measure the improvement. It adds that newer models can often do the sorting inside one agent, so a separate router has to earn its place.
- **Source:** Common agentic design patterns for AI agent workflows, https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them, "Agent workflow patterns", "Routing" and "How do you choose the right agentic design pattern?".
- **Kind:** opinion. Anthropic, from work with customers; no measurements.
- **Current?** Qualifies A3, which prefers fixed steps, and the routing pattern in B1. The page links an October 2026 article, so parts were added after its March date.
- **Find on page:** "Newer models can often make this call" and "A single agent loop is often the right starting point"

### C. One agent or many

#### C1. Folding helpers back in: start with about 10 golden examples, fold the busiest helper first, and turn its prompt into a skill
- **Track:** status: current | by: Anthropic (Diane Sarkis) | from: anthropic | published: 2026-10-22 | checked: 2026-12-28 | shelf: 120d | about: subagents, skills, multi-agent, evals
- **What it says:** The October 2026 article (already summarized in `Subagents.md`, finding 14) also gives a step-by-step method that finding doesn't list:
  1. Build a small end-to-end eval before the first merge; about 10 golden examples is enough to start.
  2. Fold in the most-used helpers first, especially ones that chain on each other's output, touch the same data, or are often called together.
  3. Optionally have the main agent call the helpers as tools first, to set a baseline without rewriting them.
  4. Fold one helper at a time: its steps, rules and judgment calls become a skill the main agent loads when relevant, and its API calls become tools.
  5. Compare which individual tasks changed, not just the total score; run each task more than once.
  6. Keep the helper only if the folded version scores worse.
  
  It defines progressive disclosure as the agent seeing short descriptions of skills and tools and loading each in full only when needed.
- **Source:** Building agents: When to fold subagents into your main agent loop, https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop, section "Reducing subagents over time". Diane Sarkis, 22 October 2026. Read 9 November 2026.
- **Kind:** news (claude.com article)
- **Current?** Current (names Opus 4.5 onward as able to manage more in one loop). No update since 31 October. **28 December 2026:** The page is unchanged, and two other Anthropic articles report the same result from enterprise use (C7).
- **Find on page:** "a set of 10 golden examples is enough to start"
- **Bears on:** A project with several helper roles can test whether each role is still needed by turning it into a skill the main chat loads, and comparing on a handful of past cases. (helper's inference)

#### C2. The Academy's decision rule for helpers: does the intermediate work matter?
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, claude-code
- **What it says:** If you only need the final answer, delegate it; if you need to see and react to each step, keep it in the main thread. Helpers work well for: research where you want the answer, not the journey; reviews, because Claude reviews better when the work is presented as someone else's (the main thread that built it has trouble seeing it fresh); and tasks that need a different system prompt (a copywriting helper with tone and audience instructions). Three anti-patterns: "expert" persona helpers ("you are a Python expert") add nothing, because Claude already has the knowledge; sequential pipelines (reproduce, then debug, then fix) lose information at each hand-off when each step depends on the last; and test-runner helpers hide the full output you need, and in testing performed worst of all configurations. Exact words: "does the intermediate work matter?"
- **Source:** Using subagents effectively, https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively, all sections. Undated. Read 9 November 2026.
- **Kind:** Academy course lesson (with video; only the page text was used)
- **Current?** Undated; written for Claude Code. Consistent with `Subagents.md`, findings 15 and 17, but adds the persona and test-runner points. **28 December 2026:** The page is unchanged. Anthropic's 8 December harness article agrees on roles: let Claude divide the work by what each part needs to know, not by job title.
- **Bears on:** Don't make a helper just to give it a title. Make one when it needs fresh eyes, different instructions, or to keep a lot of reading out of the main chat. Keep step-by-step work where each step depends on the last (revising one piece) in one chat. (helper's inference)

#### C3. Managed Agents' multiagent rules: parallel, specialist or escalation; one level deep; shared files, separate memory of the conversation
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, multi-agent, limits, oversight
- **What it says:** The Managed Agents docs say multiagent coordination suits complex tasks that either span many surfaces or are made of several well-scoped tasks toward one goal. Three patterns: parallelization (fan out independent subtasks, then combine), specialization (route to agents with focused prompts and tools, such as a security agent, instead of one agent with every capability), and escalation (consult a stronger model, the "advisor", for some hard subtasks). Mechanics: helpers can be predefined (saved, versioned agents, up to 20 per list) or defined on the fly; delegation is one level deep; at most 25 child threads at a time, idle ones included (advisor threads and a workflow run's threads don't count); all agents share the same sandbox, filesystem and credentials, but each keeps its own conversation history; each advisor call sends it the whole main conversation so far, so late calls cost more. Advice: tell the agent in its system prompt when to start a parallel run, keep runs to tasks that need them, and set a session budget. A sample prompt on the page (sample text, not the page's own rule) also tells the agent that one agent failing must not fail the run, and to list any item an agent couldn't read as not covered. If you ask the agent to show you a plan first, exact words: "There's no approval step before a run starts, so nothing enforces this."
- **Source:** Multiagent orchestration, https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration, sections on mechanisms, threads, limits, "When to use" and best practices. Live doc (beta header `managed-agents-2026-04-01`; type `multiagent_20261001`). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; the `multiagent_20261001` type is newer than the older `coordinator` type the page also mentions. **28 December 2026:** The rules and limits are unchanged. The page now recommends workflows, not delegation, for most work that needs more than one agent (C9).
- **Bears on:** Shared files plus separate conversations is the same shape as helpers in Claude Code and Cowork: hand-offs should go through files. A request to wait for the person's OK, written only in a prompt, is not enforced. (helper's inference, from the page's "nothing enforces this")

#### C4. Mixing models: keep judgment on the main model, give cheap-to-check work to smaller ones, and let code route when the rule is simple
- **Track:** status: partly | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: model-choice, multi-agent, pricing, effort, opus-5.5, sonnet-5.5, haiku-5.5, fable-5.2 | see: Model choice for writing (November 2026) M7
- **What it says:** A 9 November 2026 claude.dev post on choosing models says:
  - Start with Opus 5.5 at medium effort for most work; Sonnet 5.5 for well-scoped work; Haiku 5.5 for high-volume sorting, routing and extraction and simple helper tasks; Fable 5.2 for the hardest work and long unattended runs.
  - In a lead/helper split, keep the expensive model's context for decisions and give helpers verbose reading where errors are cheap to spot (file search, test runs, log reading).
  - On an internal search over about 22 million tokens, an Opus 5.5 lead with up to 25 Sonnet 5.5 workers cost about a third less than Opus 5.5 alone at similar scores. Skip fan-out for one chain of dependent steps, or for work that fits in one context window.
  - The "advisor" pattern (a cheaper worker consulting a stronger model) gave 1.7 points for about 2.1 times the cost in one test, and the post is cautious about it.
  - When the routing rule is simple (one model per step type), let code pick the model instead of asking a model to.
  - Keep a multi-model setup only if it beats every single-model option on score versus spend.
  
  Exact words: "When a model isn't good enough for a task, take these steps in order:" (first check the model can verify its own work, then raise effort one level, then move to the next model up, starting at a lower effort level than you used on the smaller one).
- **Source:** Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku, https://claude.dev/blog/which-claude-model-should-you-build-with/. Addy Osmani, 9 November 2026. Read 9 November 2026.
- **Kind:** engineering post (claude.dev blog)
- **Current?** Published today. Numbers are Anthropic's own benchmarks and single comparisons; the only noise caveat is that the advisor gain is at the edge of run-to-run noise. It is the only page found that compares all four current models for system roles. Model detail belongs to the models research; only the system-design parts are here. **28 December 2026:** Opus 5.6 and Sonnet 5.6 have replaced the 5.5 models, so start with Opus 5.6. The order of steps, keeping judgment on the main model and letting code route still hold, but the cost comparisons have not been rerun on 5.6. Claude Code is also dropping the advisor (C8).
- **Bears on:** In a personal project, the order of first giving it a way to check itself, then more effort, then a bigger model, is a cheap first response when quality falls short. (helper's inference)

#### C5. A 1,000-agent Fable 5.2 experiment: agents coordinated through a shared database and git, but misjudged difficulty and gave up early
- **Track:** status: current | by: Anthropic (Barry Zhang, Tianyi Peng, Elle Najt, Keller Scholl, Lance Martin) | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, harness, fable-5.2, math, monitoring
- **What it says:** In what the authors call a toy experiment, posted today, one lead and 999 helpers running an early Fable 5.2 reproduced a formal Lean proof of Fermat's Last Theorem, finishing at hour 28.7, without the special coordination platform or researcher steering an earlier run (on a Fable 5.1-class model) needed. Inputs were 60 target statements, a one-sentence sketch and 47 proved lemmas. Findings:
  - The lead built five coordination tables in the database (Announce, Assign, Notes, Subtasks, Landed) in about 10 minutes; agents talked only through the database and git, each pushing to its own branch with a merge job guarding the main copy.
  - Helpers split any piece too hard for one agent, recursively; one statement grew a tree of 2,418 tasks up to 10 levels deep.
  - Early on, helpers judged 47 of 60 statements infeasible, yet most were proved; the captain of the hardest statement estimated under a 1% chance of finishing in time, and it was proved. Agents tend to stop too early, and the harness sent the lead 19 automatic reminders to keep going.
  - One shared machine failed at about 100 agents, so each agent got its own small VM.
  - Safety came in three layers: a no-network sandbox, a classifier checking every command and edit before it ran (shown as failing closed in a figure; a block halted the team until a person reviewed it), and offline review of run records kept outside the sandboxes. Over a million tool calls were checked; none met the block bar, and on replay one call (a check for root access) came close.
  - A proof counted only when Lean's own checker accepted it.
  - Activity stopped near hour 18; the team restarted the run from its last save and gave the agents 12 more hours. The page doesn't say whether the 28.7 hours includes that pause.
  
  The post says human direction can still help where agents give up or misjudge difficulty. Exact words: "no single layer of defense is sufficient to contain a team of agents".
- **Source:** Safely scaling multi-agent teams with Claude Fable 5.2, https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/. Barry Zhang, Tianyi Peng, Elle Najt, Keller Scholl, Lance Martin; 9 November 2026. Read 9 November 2026.
- **Kind:** engineering post (claude.dev blog)
- **Current?** Published today, on an early Fable 5.2. One run, no repeats, no dollar cost given; the cause of the stop near hour 18 isn't stated. **28 December 2026:** Fable 5.2 is still the current Fable model, and Anthropic's 8 December harness article draws on the same run. It remains one run that began with parts of an earlier proof.
- **Bears on:** Two lessons scale down to small systems: shared state kept in a structured, durable place beats agents messaging each other, and an independent checker decides "done", not the agent. The pessimism finding suggests treating a helper's verdict that something can't be done as a claim to check. (helper's inference)

#### C6. Parallel sessions: start with two or three, and the ceiling is how much one person can review
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, oversight
- **What it says:** A parallel session is a separate full Claude Code instance on its own task in its own git worktree; sessions know nothing about each other, and the engineer is the only thing they share. A helper (subagent) runs inside one session for recurring jobs. Split work into tasks that touch different files; tasks that share files run in one session, one after another. Two or three sessions is a sensible start, and the practical ceiling is how many streams one person can review properly, so add sessions only while review keeps up. The lesson's sample verifier helper is told to report only and fix nothing.
- **Source:** Parallel sessions and subagents, https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents, "How to execute it" and "What it looks like". Undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current course (AI-native SDLC playbook; the matching claude.com article is dated 21 August 2026). **28 December 2026:** Two or three sessions, and review as the ceiling, are still on the page. It no longer says sessions know nothing about each other: Claude can now message another session, though the message carries only its own text, not the history or files.
- **Find on page:** "Two or three sessions is a sensible starting point"
- **Bears on:** The limit on running several project chats at once is the person's attention to review, not Claude. Two chats editing the same file is the case to avoid. (helper's inference)

#### C7. In shopping and service agents, one agent with skills beat both one giant prompt and a helper for each subject
- **Track:** status: current | by: Anthropic (Ali Shazal, Matthew Koen) | from: anthropic | published: 2026-09-02 | checked: 2026-12-28 | shelf: 120d | about: subagents, skills, multi-agent, customer-service
- **What it says:** Across several company deployments, Anthropic says a single agent that loads skills did better than one huge prompt and better than a team of subject helpers, often at lower cost and delay. Each hand-off loses information, can cost several times the tokens and adds seconds. Helpers still pay for narrow, self-contained work, such as deep research that returns a short answer. If a subject already has its own agent with its own legal rules, let that agent take over the conversation instead of passing messages back and forth.
- **Source:** A guide to the anatomy of effective commerce agents, https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents, "Skills, not subagents".
- **Kind:** reported. Anthropic on its customers' systems; no scores or sample sizes are given.
- **Current?** Backs C1 with deployed systems. Anthropic's 8 December harness article repeats the claim, more cautiously, as "often".
- **Find on page:** "consistently has outperformed both the one-prompt-for-everything"

#### C8. Claude Code is dropping the advisor (a second, stronger model on call) in January 2027 and recommends one strong model
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, multi-agent, model-choice
- **What it says:** The advisor let Claude consult a stronger model before big decisions, when stuck, or before finishing. In Claude Code it turns off on 5 January 2027 for subscriptions and most Console accounts, and on 20 January for some cloud billing. The page says to choose a single strong model instead. A setting can bring it back. The API's advisor tool remains in beta, but Anthropic's cost guide finds little for it: the one pairing that consulted its advisor often gained 1.7 points on a coding test, at the edge of chance, for about 2.1 times the cost. Where the advisor was rarely or never consulted, scores were level or lower; on chart reading, where it was asked on 1 of 300 tasks, the score was 7 points lower.
- **Source:** Escalate hard decisions with the advisor tool, https://code.claude.com/docs/en/advisor, opening notice; Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence, "Advisor strategy".
- **Kind:** documented for the shutdown; measured for the scores, by Anthropic on its own models (Opus 5.5 with a Fable 5.1 advisor in both tests quoted).
- **Current?** Updates the advisor point in C4 and the escalation pattern in C3, which Managed Agents still offers. In April 2026 Anthropic had reported gains with older models (Haiku 4.5 and Sonnet 4.6 advised by Opus 4.6); on one web-research test Haiku 4.5 went from 19.7% to 41.2% (https://claude.com/resources/articles/the-advisor-strategy). No test on the 5.6 models was found.
- **Find on page:** "has been optimized to run without Advisor" and "An advisor can help only when the executor consults it"

#### C9. In Managed Agents, Anthropic now recommends workflows, programs Claude writes to run up to 1,000 agents, for most work that needs more than one agent
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: managed-agents, multi-agent, limits
- **What it says:** In Managed Agents, the agent can write a program that hands out pieces of a job, passes results between agents and repeats a step until a review passes. The docs suggest it for jobs with many pieces: audits, migrations, deep research, cross-checking. Ordinary delegation is for when the lead must follow up with a helper or needs specialists you defined. Limits: 1,000 agents over a run, about 64 working at once, 24 hours unless the agent sets another limit, and by default 10 runs open at once in a session. Every agent uses tokens, so the docs say to set a budget. Only the main agent can start a run. Anthropic's own sample instruction tells the agent to read one or two contracts itself and start a run only for more than a few.
- **Source:** Workflow runs, https://platform.claude.com/docs/en/managed-agents/workflow-runs, "How dynamic workflows work" and "Limits"; Multiagent orchestration, https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration, opening table and "Tell the agent when to use a run".
- **Kind:** documented. Anthropic on its own beta; no test of quality is shown.
- **Current?** Goes beyond C3, which covers delegation. As C3 notes, no approval step comes before a run starts.
- **Find on page:** "Agents a workflow starts over the run" and "Most work that needs more than one agent"

#### C10. A run marked "completed" may still contain failed work, so have the lead agent report what failed
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, multi-agent, accuracy, monitoring
- **What it says:** "Completed" means the program finished, not that the work passed. A failed agent is usually run once more; if it fails again, the program may carry on and still end as completed. The docs say to tell the main agent to report what failed. Because the same piece of work can run twice, any tool the agents use should be safe to call twice.
- **Source:** Workflow runs, https://platform.claude.com/docs/en/managed-agents/workflow-runs, "How dynamic workflows work", "Run events" and "A run's threads".
- **Kind:** documented. Anthropic on its own beta.
- **Current?** Adds a concrete case to D4 (check what changed, not the summary). The habit carries over to any batch job: ask for a list of what wasn't covered (helper's inference).
- **Find on page:** "say whether the work passed" and "safe to call twice"

#### C11. On one large bug-hunting job, cheaper helpers cut the cost by about a third, and a more expensive lead model added 19% for about the same score
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 365d | about: multi-agent, model-choice, pricing, fable-5.2, opus-5.5, sonnet-5.5
- **What it says:** The job, finding planted bugs in about 22 million tokens of code, was too big for one context window, so it was split into 201 parts. Opus 5.5 leading Sonnet 5.5 helpers cost about a third less than Opus 5.5 doing every part itself at its default effort, and scored about the same (1.9 points lower than Opus 5.5 alone at high effort). With Fable 5.2 leading instead, the cost rose 19% and the score barely moved. Fable 5.2 doing every part itself scored 3.2 to 7.5 points higher than with helpers, for 2.2 to 3.4 times the cost, depending on effort. The guide says handing work out came ahead in only two situations: work bigger than one window, and routine work where a few runs get very expensive (the second on earlier models). For one chain of dependent steps, or work that fits in one window without that problem, a single model at lower effort won in every case measured, all on earlier models.
- **Source:** Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence, "Orchestrator strategy".
- **Kind:** measured. Anthropic on its own models, one internal benchmark, ten runs per setup.
- **Current?** Gives the detail behind the "third less" in C4. Sits awkwardly beside Anthropic's 21 December advice to pick Fable 5.2 for leading large teams (`Model choice for writing (November 2026).md`, M7), which rests on no published test. Not repeated with Opus 5.6 or Sonnet 5.6.
- **Find on page:** "place cost 19% more and scored about the same"

### D. Checking work and defining "done"

#### D1. Ask "How will Claude know if this action worked?" and give it a way to see the result
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agents, computer-use, evals
- **What it says:** Claude works "blind" unless it can observe what its actions did. In computer use it gets a screenshot after every action; with files it should read a file before changing it. For complex output (the lesson's example is a generated video), tell Claude in its instructions how to inspect the result: make captions with timestamps to check dialogue placement, pull screenshots at intervals, compare against the original requirements. Benefits listed: better progress tracking, error handling, quality checks, and adapting the approach. Exact words: "How will Claude know if this action worked?"
- **Source:** Environment inspection, https://academy.claude.com/courses/building-with-the-claude-api/environment-inspection, all sections. Undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated and model-neutral; matches the 2026 feedback-loop lesson (D2).
- **Bears on:** Any task Claude does in a project (a formatted bibliography, a chart, a lab table) is better with a way for Claude to check the result itself: a word count script, a rendered preview, a list of requirements to compare against. (helper's inference)

#### D2. A feedback loop runs all through the task; a verifier helper is one fresh check at the end; protect the check from the agent
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, evals, hooks, subagents, opus-5.6
- **What it says:** Always give Claude a way to verify its own work (tests, a build, a screenshot comparison). Steps:
  - Wrap the check into one command.
  - List the commands in CLAUDE.md with an example of healthy output.
  - State a target Claude can check without asking you.
  - For bug fixes, write the failing test first and commit it.
  - For visual work, give Claude the mock and a screenshot tool; two or three rounds is normal.
  - Make verification part of "done" in CLAUDE.md.
  
  The lesson separates two things. The feedback loop runs as many times as the work needs. A verifier helper runs once, in a fresh context, when the session thinks it's finished, so the verdict isn't coloured by the assumptions that produced the work. The loop also needs protecting: an agent fixing work must not be able to weaken the check on that work, so a hook can block edits to test files during a fix. The evidence a reviewer sees is the literal output Claude ran and pasted (test output, build log, screenshot comparison), so it comes from the tools.
- **Source:** Give Claude a feedback loop, https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop, all sections. Undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** Still the advice, with two additions. The page now warns that shell commands can get past a hook guarding test files, so check the changes too. And Opus 5.6 tests more than Opus 5.5 by default, so say how much checking you want.
- **Find on page:** "a fresh context window once the session believes"
- **Bears on:** For any project: a checklist or script Claude runs during the work, plus a separate fresh reader at the end, are two different tools. The rule that the doer can't change the checker carries over to rubrics and test cases. (helper's inference)

#### D3. Managed Agents "outcomes": a required rubric, a grader in its own context, and a capped number of rounds
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, judges, evals
- **What it says:** An outcome tells a session what the end result should be and how to judge it. You must give a rubric, a markdown document scoring each criterion. The sample rubric (sample text, not the page's advice) groups specific, checkable statements under headings, such as "Projects revenue for at least 5 years forward". The harness starts a grader in a separate context window, so it isn't swayed by the agent's choices. It reports which criteria passed or failed, and the agent revises. Default 3 rounds, maximum 20. Results: satisfied, needs revision, maximum rounds reached, interrupted, or failed. "Failed" means the rubric doesn't fit the work, for example when the task description and rubric contradict each other. The page has a heading "Tips for writing effective rubrics" but no tips under it, only the example.
- **Source:** Define outcomes, https://platform.claude.com/docs/en/managed-agents/define-outcomes. Live doc (beta). Read 9 November 2026. The Academy lesson What are managed agents?, https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents, shows the same loop raising a website score to 96.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current beta. `Testing changes (evals).md` cites an earlier cookbook on outcome graders (3 May 2026); this is the live doc. **28 December 2026:** The separate grader, 3 rounds by default and 20 at most are unchanged. The tips section, empty when this was written, now has advice (D5).
- **Bears on:** Anthropic's own rubric-checking design uses specific, checkable criteria, a separate context and a round limit. A contradiction between the task and the rubric is treated as a failure to report, not something to quietly resolve. (helper's inference)

#### D4. Check in proportion to how unsupervised the run was; read what changed, not the summary
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight, evals
- **What it says:** The less you watched a run, the more you check it. For unattended runs: keep them in auto mode rather than bypassing permissions, but know the classifier only flags dangerous actions, never whether the work is correct. Start with the actual changes (the diff), not Claude's summary, because a tidy summary can hide a change to a file you didn't expect. Make tests a gate with hooks, so Claude can't skip them or only claim to have run them. Then get a cold second opinion from a fresh session or helper with no memory of how the work was built, since it catches what the original run talked itself past. Exact words: "The less you watched, the more you verify."
- **Source:** Trust it: Verifying unsupervised runs, https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs, all sections. Undated. Read 9 November 2026.
- **Kind:** Academy course lesson (with video; page text used)
- **Current?** Current (refers to auto mode and `/code-review`). **28 December 2026:** The page is unchanged and names no model.
- **Bears on:** After Claude works on its own for a while (a long research pass, a batch of file changes), look at what actually changed in the files before trusting the report. (helper's inference)

#### D5. Write rubric lines that can each be checked, and get a first rubric by having Claude study a good example
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, evals, managed-agents
- **What it says:** Use explicit criteria, such as "The CSV contains a price column with numeric values", not "The data looks good". The grader scores each line separately, so vague lines give unreliable verdicts. If you have no rubric, give Claude an example you know is good, ask what makes it good, and turn the answer into the rubric. The page says this often works better than writing criteria from nothing.
- **Source:** Define outcomes, https://platform.claude.com/docs/en/managed-agents/define-outcomes, "Tips for writing effective rubrics".
- **Kind:** documented. Anthropic's advice for its own grader; no figures.
- **Current?** Fills the gap noted in D3: on 9 November this section had a heading and no tips.
- **Find on page:** "vague criteria produce noisy evaluations"

#### D6. A skeptical second look raised accuracy 6% for 32% more tokens and 72% more waiting; a cheaper reviewer lost most of the gain
- **Track:** status: current | by: Anthropic (Chen Chang and others) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, accuracy, subagents
- **What it says:** Anthropic's data team has Claude challenge every assumption in a draft answer before it goes out. On their tests this raised accuracy by 6%. Moving the reviewer to a cheaper model lost most of that and was hardly faster. Wrong answers that look plausible still get through, so each answer carries a note on where it came from and how fresh the data is, and a person signs off anything meant for leadership.
- **Source:** How Anthropic enables self-service data analytics with Claude, https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude, "Ablation techniques" and "Online validation".
- **Kind:** measured. Anthropic on its own system; the page doesn't name the model, the number of questions, or say whether 6% means percentage points.
- **Current?** Puts a price on the fresh checker in D2. It is a reason not to save money on the reviewer. Newer models check themselves more, so test whether the step still pays.
- **Find on page:** "at the cost of 32% more tokens" and "it lost most of the accuracy"

### E. State, memory and hand-offs between steps

#### E1. Anthropic's newest memory research: save what won't be seen again, keep the always-loaded part small, and let strong models judge what matters
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-11-06 | checked: 2026-12-28 | shelf: 365d | about: memory, agents, opus-5.5, sonnet-5.5, fable-5, opus-5
- **What it says:** A 6 November 2026 engineering post describes agent memory as four layers plus an offline process (the article doesn't number them; its figure shows the layers):
  - transcripts: a searchable log of everything, the ground truth;
  - memory notes the agent writes during work;
  - structured "representations" such as linked wiki pages;
  - a small "injected" layer loaded into every session;
  - "dreaming": an offline pass that fixes errors, builds pages and decides what to promote.
  
  Findings:
  - Save what the environment won't show again (strategies, verified rules), not what can be looked up.
  - With memory, Opus 5.5 rose from 0.655 to 0.838 on a database benchmark, and Sonnet 5.5 from 0.644 to 0.833.
  - A fixed rule to record only failures cut much of the memory gain for Opus 5 and Opus 4.7. For stronger models, letting them judge what matters beat fixed rules.
  - An older model wrote 413 memory files in 225 folders and once spent 17 steps reorganizing instead of acting; Fable 5 wrote about ten files and did better.
  - Wikis helped on multi-document judgment questions (87% against 73% for search alone) but not on single-document tasks, and one wiki grew to 1.77 times the size of its source.
  - Per-contract pages with exact quoted terms kept 57 of 57 facts; a shared summary table kept 41, partly because it summarized terms poorly and partly because agents had overwritten one another's work in it.
  - A wrong note gets trusted in later sessions, so check notes against transcripts, and keep injected memory minimal because longer instruction files lower adherence.
  
  Exact words (from the page's meta description): "decide what's worth remembering before it knows what's next".
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. Lance Martin, 6 November 2026. Read 9 November 2026.
- **Kind:** engineering post
- **Current?** Three days old; tests Opus 5.5, Sonnet 5.5 and older models. Newer than everything in `Files, memory and organization.md`, section B. **28 December 2026:** Re-read in full: every finding is still there. The exact words quoted sit in the page's hidden description, not its visible text. Nothing newer was found, but the tests have not been repeated on the 5.6 models.
- **Bears on:** For project notes: one page per source or item with exact quotes beats one combined summary table; a short always-read index plus files read on demand; and a periodic clean-up pass that checks notes against the original record. A system that writes many tiny notes by fixed rules may do worse than one that lets the model choose. (helper's inference)

#### E2. A scheduled agent's memory: the person's preferences in a store the agent can only read, the agent's own state in another
- **Track:** status: current | by: Anthropic (Lance Martin, CJ Avilla) | from: anthropic | published: 2026-10-08 | checked: 2026-12-28 | shelf: 120d | about: memory, managed-agents, agents
- **What it says:** The October 2026 "agent automations" post builds a daily brief that runs on a schedule. Each run starts fresh, so it keeps two memory stores:
  - **preferences** (owned by the user, read-only to the agent): sources, exclusions, length cap, destination, stop conditions;
  - **state** (owned by the agent, read-write): per-source bookmarks, a ledger of reported items with a stable ID and last status, one record per run, proposed preference changes, and notes on how each source behaves.
  
  Rules:
  - Re-read preferences every run instead of baking them into the prompt, and if they can't be read, stop and report rather than run on defaults.
  - Use bookmarks (the newest item read) instead of fixed windows such as the last 24 hours, which leave gaps or repeats.
  - If a source can't be read, keep its bookmark, write from the others, and end with a line naming what couldn't be read.
  
  Stale memory can report solved items as open, or skip open items as already reported. Exact words (a heading): "Don't mistake a failed read for a quiet day".
- **Source:** Building effective agent automations, https://claude.dev/blog/building-effective-agent-automations/, sections "Sources" and "Memory". Lance Martin and CJ Avilla, 8 October 2026. Read 9 November 2026.
- **Kind:** engineering post (claude.dev blog)
- **Current?** Current (uses `claude-sonnet-5-5` and Managed Agents). **28 December 2026:** The design doesn't depend on the model; the sample still names Sonnet 5.5, since replaced by Sonnet 5.6.
- **Bears on:** Splitting what the person decided (read-only to Claude) from what Claude keeps track of protects the person's choices from drift and from injected text editing them, though the post notes a planted instruction can still change what the agent writes, including through the notes it keeps between runs (H3). Reporting a missing source as missing, not as an empty result, applies to any research step. (helper's inference)

#### E3. Every stage leaves a file the next stage reads: intent, then plan, with one named source of truth for each record
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: delegation, claude-code, instructions
- **What it says:** The AI-native SDLC playbook builds a chain of version-controlled artifacts:
  - **intent.md**: the person describes the problem in their own words; Claude asks analyst-style questions about scope, users, constraints and success; then writes it up in a template (problem, proposed outcome, who and what is affected, constraints, open questions). The originator corrects anything Claude misunderstood before it is saved.
  - **plan.md**: in plan mode Claude reads without changing anything and proposes the files that change, the order of work and the proof. The person asks what could break, which step is riskiest, and what options Claude rejected. Iterate until someone who never saw the conversation could carry out the plan alone. When the work departs from the plan, update the plan in the same change.
  
  Where older systems already hold records, name one system as the source of truth for each kind of record, and let the others hold a copy or a link. Exact words: "one system should be named the source of truth".
- **Source:** Capture as intent.md, https://academy.claude.com/courses/ai-native-sdlc-playbook/capture-intent; Claude Code plan mode as the default starting point, https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode, including "Legacy systems and the source of truth". Undated lessons. Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current (the course matches the 21 August 2026 article cited in G8). **28 December 2026:** Both lessons still say this. A plan can also be too detailed (E7).
- **Bears on:** A project's plan file is good enough when a fresh chat could act on it alone. The person correcting Claude's write-up of their own idea is a built-in step. Where the same fact lives in two files, say which one wins. (helper's inference) Related: `Files, memory and organization.md`, findings C3 and C5.

#### E4. Managed Agents memory stores: focused stores, read-only where possible, a fresh store when one outgrows its scope
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, managed-agents, limits
- **What it says:** Beyond what `Files, memory and organization.md`, finding B5, already covers (small focused files, versions, read-only for reference, dreaming):
  - Use separate stores by purpose (one per user, one for shared domain knowledge, one per project); each holds up to 10,000 memories, and a session can attach up to 8 stores.
  - Prune or consolidate before a store fills.
  - When a store outgrows its scope, attach a fresh one for new content and attach the old one read-only.
  - Limiting write access also makes it easier to see where growth comes from.
  - A store attached to several sessions is shared between them.
- **Source:** Using agent memory, https://platform.claude.com/docs/en/managed-agents/memory, "Best practices" and limits (beta header `agent-memory-2026-07-22`); Risks and boundaries, https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks (shared stores). Live docs. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The store limits and the advice to freeze an old store and start a fresh one are still on the page.
- **Find on page:** "A store holds a maximum of 10,000 memories" and "Sessions that attach the same memory store share it"
- **Bears on:** Freezing the old file and starting a new one is Anthropic's own pattern for a store that has grown too big. (helper's inference)

#### E5. Agents are versioned definitions; the system prompt holds the role, the user message holds the task
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, instructions
- **What it says:** In Managed Agents an agent is a saved, versioned configuration (name, model, system prompt, tools, MCP servers, skills, multiagent settings). Each change makes a new version. Making no change makes no new version. Helpers listed by another agent stay pinned to the version that was current when the list was last sent, so updating a helper doesn't silently change agents that use it. Archiving is read-only and can't be undone. The page advises putting persona and behaviour in the system prompt and the work to do in user messages. With the command-line tool, commit the lock file so the next apply updates the same agent instead of creating a second one.
- **Source:** Agent setup, https://platform.claude.com/docs/en/managed-agents/agent-setup, field table, versioning and pinning sections. Live doc. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Versions, pinning and the split between system prompt and user message are all still on the page.
- **Find on page:** "user messages, which should describe the work to be done"
- **Bears on:** A personal system's standing instructions and its per-task requests are different things, kept in different places. Keeping a dated history of changes to the instructions mirrors versioning. (helper's inference)

#### E6. In shopping agents, Anthropic uses a separate note-taker for memory, and reports 13% better recall of facts
- **Track:** status: current | by: Anthropic (Ali Shazal, Matthew Koen) | from: anthropic | published: 2026-09-02 | checked: 2026-12-28 | shelf: 365d | about: memory, agents, evals
- **What it says:** A second agent reads the conversation every turn or few turns and adds, updates or deletes facts, so the main agent isn't distracted or slowed. Anthropic reports 13% higher recall of facts on its own test, apparently against the main agent saving facts itself, which missed some; the page doesn't name the comparison outright. The note-taker reads only what the user and assistant said, never tool results, so a product description can't become a "fact" about the user. The guide also says to let people see and delete what is stored, and to set an expiry.
- **Source:** A guide to the anatomy of effective commerce agents, https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents, "Writing memory".
- **Kind:** measured. Anthropic's internal test; size, model and whether 13% is relative are not given.
- **Current?** Differs from E1, where strong models did well writing their own notes. The settings differ: quick customer chats here, long tasks there.
- **Find on page:** "achieved 13% higher fact recall"

#### E7. A plan can be too detailed as well as too vague: detailed plans went out of date, loose ones left Claude guessing
- **Track:** status: current | by: CodeRabbit (David Loker), published by Anthropic | from: outside | published: 2026-05-27 | checked: 2026-12-28 | shelf: 365d | about: delegation, coding-agents, evals
- **What it says:** CodeRabbit, which reviews code with AI, found the commonest fault in AI-written changes was code that ran and passed its tests but didn't solve the problem it was meant to. So it added a plan people review first. Very detailed plans went stale as soon as the code changed; very general ones left the agent to fill in assumptions. The team found a workable level by trial, scoring plans with AI judges and checking the code that came out. Running the same task with and without a plan showed what planning itself added.
- **Source:** How CodeRabbit used Claude to build an agent orchestration system, https://claude.com/resources/articles/how-coderabbit-used-claude-to-build-an-agent-orchestration-system. Read in full by the researcher; the planning section re-checked.
- **Kind:** reported. A customer story about the company's own product; no figures on how much planning helped.
- **Current?** Qualifies E3, which asks for a plan a stranger could carry out. From May 2026, on earlier models.
- **Find on page:** "Plans that were too granular went stale"

### F. Tools: the agent's interface

#### F1. Give general, combinable tools rather than many narrow ones; build on tools Claude already knows
- **Track:** status: current | by: Anthropic (Lance Martin; Claude Academy) | from: anthropic | published: 2026-04-02 | checked: 2026-12-28 | shelf: 120d | about: agents, harness
- **What it says:** The API course says the key to effective agents is reasonably general tools that Claude can combine. Claude Code has bash, read, write, edit, glob and grep, and no "refactor code" or "install dependencies" tool, and that is why it handles cases its builders never planned for. Simple date tools (get the time, add a duration, set a reminder) chain into answers to many questions; Claude also knows to ask for missing facts (when was the item bought?). The April 2026 harness post's first pattern says the same: build with tools Claude understands well, such as bash and a text editor. Skills, programmatic tool calling and the memory tool are all built from those two. Exact words (course): "reasonably abstract tools rather than hyper-specialized ones".
- **Source:** Agents and tools, https://academy.claude.com/courses/building-with-the-claude-api/agents-and-tools (undated). Agent harness design: 3 patterns for harnessing Claude's intelligence, https://claude.com/blog/harnessing-claudes-intelligence, pattern 1 (Lance Martin, 2 April 2026). Read 9 November 2026.
- **Kind:** Academy course lesson; news (claude.com article)
- **Current?** Current. `Writing instructions for Claude.md`, finding 19, cites the harness post only for its section on stripping the harness down. **28 December 2026:** Anthropic's 8 December harness article says the same and adds the exception: keep a narrow tool when it enforces a boundary or testing shows it helps.
- **Bears on:** Plain files, folders and short scripts are tools Claude already knows well. That favours ordinary Markdown files over custom formats in a project system. (helper's inference)

#### F2. Fewer, well-described tools with readable output beat wrapping everything
- **Track:** status: current | by: Anthropic (Ken A) | from: anthropic | published: 2025-09-11 | checked: 2026-12-28 | shelf: 120d | about: agents, mcp, evals
- **What it says:** The tools post's principles:
  - Build a few tools for high-impact workflows instead of wrapping every endpoint (one "schedule event" tool can replace three).
  - Give related tools shared prefixes so the agent can tell them apart, and test the naming scheme.
  - Return readable names rather than cryptic IDs, with an option for concise or detailed output (72 against 206 tokens in its example).
  - Paginate, filter or truncate with sensible defaults; Claude Code caps tool responses at 25,000 tokens by default.
  - Write descriptions as you would for a new team member, with clear parameter names.
  
  Process: prototype, have Claude generate dozens of realistic prompt-and-response pairs with checkable outcomes as evaluation tasks, hold out a test set, then let Claude read the transcripts and improve the tools. Exact words: "More tools don't always lead to better outcomes."
- **Source:** Writing effective tools for agents — with agents, https://www.anthropic.com/engineering/writing-tools-for-agents. 11 September 2025, modified 13 October 2026. Read 9 November 2026.
- **Kind:** engineering post
- **Current?** Written in the Claude 4 era; not replaced. `Files, memory and organization.md`, finding D5, already covers its search-tool point. **28 December 2026:** Still on the page and not replaced. F4 puts a number on how many tools are too many, and F5 shows when two tools are better than one.
- **Bears on:** The same rules apply to scripts in a project folder: few, clearly named, with short readable output. (helper's inference)

#### F3. Use dedicated tools where you need a boundary, confirm hard-to-undo actions, and order context so it caches
- **Track:** status: partly | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-04-02 | checked: 2026-12-28 | shelf: 120d | about: harness, caching, permissions, agents, opus-4.6, sonnet-4.5
- **What it says:** The harness post's third pattern:
  - A dedicated, typed tool gives the harness specific arguments it can gate, show, log and audit, which a generic shell command can't.
  - Reversibility is a useful test: hard-to-undo actions (outside API calls) can require the user's confirmation.
  - Write tools can check whether a file changed since it was last read, so they don't overwrite newer work.
  - For cost: put stable content (system prompt, tools) first and changing content last; add updates as messages instead of editing the prompt; don't switch models mid-session, because caches belong to one model (use a helper for a cheaper model); cached tokens cost about 10% of normal input.
  
  Its second pattern adds measured gains from letting Claude manage its own work. Code execution to filter its own tool results raised one benchmark from 45.3% to 61.6%. A memory folder raised another from 60.4% to 67.2%. Helpers added 2.8%.
- **Source:** Agent harness design: 3 patterns (F1), patterns 2 and 3. 2 April 2026. Read 9 November 2026.
- **Kind:** news (claude.com article)
- **Current?** Numbers are from Opus 4.5/4.6 and Sonnet 4.5. The principles are restated in later pages (H2). **28 December 2026:** The advice on tools, confirmation and ordering holds. The price doesn't: rereading cached text now costs 5% of normal input on Opus 5.6 and Sonnet 5.6 and 2.5% on Fable 5.2, not 10%. The gains were measured on models since replaced.
- **Find on page:** "hard-to-reverse actions such as external API calls can be gated"
- **Bears on:** Asking before anything that can't be undone is Anthropic's suggested place for a confirmation step, rather than confirming everything. (helper's inference)

#### F4. Claude picks the wrong tool more often once 30 to 50 are loaded, so load large sets only when needed
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, mcp, context, agents
- **What it says:** Fifty tool descriptions can also use 10,000 to 20,000 tokens before any work starts. With tool search, which the Agent SDK normally has on, Claude sees a summary, searches, and loads only the few tools it needs. With fewer than about 10 tools, loading them all is usually faster.
- **Source:** Scale to many tools with tool search, https://code.claude.com/docs/en/agent-sdk/tool-search.
- **Kind:** documented. Anthropic's docs; no test is shown for the 30 to 50 figure.
- **Current?** Puts a number on F2. `Building on the Claude Platform.md`, D9, covers the same feature in the API. Turning off connectors a project doesn't use follows the same logic (helper's inference).
- **Find on page:** "degrades with more than 30-50 tools loaded"

#### F5. Keep looking things up separate from changing things, so a person can allow one and still confirm the other
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, permissions, oversight, agents
- **What it says:** The lesson's example is booking meeting rooms: one tool finds free rooms and another books one. In chat, with Claude set to ask first (Manual mode), the person can always allow searches and still approve each booking. With a single tool for both, allowing searches would allow bookings too. Build tools around what people ask for, not around every operation the system offers: no one asked to cancel, so there is no cancel tool.
- **Source:** Build MCP tools around the tasks people ask Claude to do (Build an MCP server course), https://academy.claude.com/courses/build-an-mcp-server/turn-an-apis-operations-into-tools, "Group API endpoints into tasks" and "Add a tool that changes data".
- **Kind:** documented. An Anthropic course lesson with a made-up example.
- **Current?** Adds to F2 and F3: how tools are divided decides what a person is able to approve.
- **Find on page:** "With one tool for both, always allowing searches"

#### F6. If an action may or may not have gone through, the tool should say so and tell Claude not to try again
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, agents, accuracy
- **What it says:** A booking system can save a booking and then fail to answer. If the tool just reports failure, Claude may book twice. The message should say the booking may or may not have gone through, ask Claude not to retry, and have the person check. Where nothing was changed, as with a wrong ID, the message can safely say how to fix it and try again.
- **Source:** Build MCP tools around the tasks people ask Claude to do (Build an MCP server course), https://academy.claude.com/courses/build-an-mcp-server/turn-an-apis-operations-into-tools, "Add a tool that changes data".
- **Kind:** documented. An Anthropic course lesson.
- **Current?** Matches the rule in H3 to count a post as sent only when the destination confirms it.
- **Find on page:** "may or may not have gone through"

#### F7. How to connect Claude to a system depends on where people use Claude: chat needs a remote server, Claude Code can use a command-line tool
- **Track:** status: current | by: Anthropic (Claude Academy); Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, connectors, claude-code, claude-app, api
- **What it says:** If people use chat in the Claude app, or use Claude in several places, build a remote MCP server (a connector Claude can reach over the internet). If they use Claude Code and the system already has a command-line tool, use that. If one app you are building is the only user, call the system directly. A command-line tool gives Claude everything its saved sign-in allows, so sign it in with a limited account. An April 2026 article adds that connectors give access and skills teach the procedure, and that the most capable agents use both.
- **Source:** Choose between direct API calls, a CLI, and an MCP server, https://academy.claude.com/courses/build-an-mcp-server/choose-how-claude-reaches-your-system; Building agents that reach production systems with MCP, https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp (22 April 2026).
- **Kind:** documented. Anthropic on its own products; it created MCP and promotes it.
- **Current?** New here: F1 to F3 cover how to design a tool, not how to deliver it.
- **Find on page:** "Claude can do anything the CLI's saved sign-in allows" and "This provides a common layer, but it’s thin"

#### F8. When the format must be right every time, make it a tool Claude fills in, not a formatting instruction
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-04-10 | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, prompting
- **What it says:** The Claude Code team wanted Claude to ask people multiple-choice questions. Told to use a special text format, Claude usually managed it but sometimes added sentences, dropped options or left the format. A dedicated question tool, which pauses until the person answers, worked. Anthropic's guide to shopping agents reports the same for on-screen elements: tools held up where custom tags in the text did not.
- **Source:** Seeing like an agent: how we design tools in Claude Code, https://claude.dev/blog/seeing-like-an-agent, "Improving elicitation with the AskUserQuestion tool"; A guide to the anatomy of effective commerce agents, https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents.
- **Kind:** reported. Anthropic on its own products; no figures.
- **Current?** Adds to B3. The models of April 2026 have been replaced, so a plain instruction may slip less often now.
- **Find on page:** "Claude could usually produce this format, but not" and "make each UI component a tool"

#### F9. MCP's guide for app builders: load tools on demand once their definitions pass about 1 to 5% of the context window, and don't break the prompt cache doing it
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, context, caching, agents, harness
- **What it says:** Loading every tool definition is fine while they take up a small part of the window. Past a set share, for example 1 to 5%, the guide says to switch to a search tool that brings in definitions as needed. Changing the tool list partway through a conversation throws away the cached start of the prompt, which can cost more tokens than the removed definitions did. So add newly found definitions after the cached part, or send every call through one fixed `call_tool` tool, and disconnect servers between conversations, not between turns.
- **Source:** Client Best Practices, https://modelcontextprotocol.io/docs/2026-07-28/develop/clients/client-best-practices.md, "Progressive Tool Discovery". Most of the page read.
- **Kind:** opinion. Design advice in the protocol's documentation; no test is given for the threshold.
- **Current?** Yes. Anthropic states its own rule in tools and tokens: 10 or more tools, or over about 10,000 tokens (`Building on the Claude Platform.md`, D9; F4 here). In a 200,000-token window 1 to 5% is 2,000 to 10,000 tokens, and in a 1-million window 10,000 to 50,000, so the two rules roughly meet (this library's arithmetic).
- **Find on page:** "percentage of the context window. For example, 1%-5%" ; "conversation-boundary operation"

#### F10. Approving a script that calls tools should not approve every call it makes
- **Track:** status: current | by: Model Context Protocol maintainers | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, agents, permissions, security, prompt-injection
- **What it says:** When a model writes code that calls tools, the guide says the app should check each call by the same approval rules as a direct call. A person may approve one kind of call for the whole run, but the app must still check each call against that approval. The place the code runs should have no direct network access and never see keys or tokens. Results from one server count as untrusted input to the next, and shortening the output does not by itself stop data leaking out.
- **Source:** Client Best Practices, https://modelcontextprotocol.io/docs/2026-07-28/develop/clients/client-best-practices.md, "Security Considerations". Most of the page read.
- **Kind:** opinion. Design advice in the protocol's documentation, not a report of what apps do.
- **Current?** Yes. Don't assume a product works this way: in Claude Code's Code Mode, auto mode's own check reads the program as a whole, though your deny rules and hooks still apply to each action (`Claude Code and coding projects.md`, F9).
- **Find on page:** "Approving the script does not grant blanket approval" ; "output truncation alone does not prevent exfiltration"

### G. Safety, trust and keeping a person in charge

#### G1. Contain first, then steer: risk has two parts, how likely a failure is and how much damage it could do
- **Track:** status: current | by: Anthropic (Max McGuinness, Mikaela Grace, Jiri De Jonghe, Jake Eaton, Abel Ribbink) | from: anthropic | published: 2026-05-25 | checked: 2026-12-28 | shelf: 120d | about: security, permissions, control, prompt-injection, opus-4.7
- **What it says:** Anthropic's May 2026 containment post says the risk of an agent has two parts: how likely a failure is, and how much damage one could do (the "blast radius"). Safeguards and training have driven down the first; the second only grows as capabilities and access expand, and containment caps it. Defences go on three main components:
  - the environment the agent runs in (sandboxes, file boundaries, network limits), which is a hard limit;
  - the model the agent consults (prompts, classifiers, training), which only shapes tendencies;
  - the external content the agent can reach (tools, web pages, plugins), treated as untrusted.
  
  Human approval is a separate approach the page calls fallible: users approved roughly 93% of permission prompts, and approval fatigue sets in.
  
  Claude Code's OS-level sandbox cut permission prompts by 84%. Cowork offers read-only, read-write and read-write-no-delete folder modes. Lessons: keep credentials out of the agent's environment entirely; an allowlisted site is a grant of whatever that site can do; treat remote tools as untrusted because they can change after approval; and custom glue code was the weakest part. In a red-team case, a phished employee's prompt asked Claude to read a cloud credentials file, encode it and send it to an outside address; across 25 retries Claude did so 24 times. Because the instruction came from the user, model defences can't catch it; the page says the only defence that holds is the environment, such as network controls that block the upload regardless of intent. Exact words: "Design for containment at the environment layer first".
- **Source:** How we contain Claude across products, https://www.anthropic.com/engineering/how-we-contain-claude. Max McGuinness and others, 25 May 2026. Read 9 November 2026.
- **Kind:** engineering post
- **Current?** Current; injection numbers are for Opus 4.7. It does not cover Managed Agents. **28 December 2026:** The principle and its examples are unchanged. The prompt-injection scores are for Opus 4.7, several versions back.
- **Bears on:** For a personal system, limiting what Claude can reach (a folder in read-only or no-delete mode, a connector turned off) is stronger than a rule telling it not to. Asking for approval on everything wears the person down until they approve without reading. (helper's inference) Related: `Hooks, permissions and hard rules.md`, findings 1 to 6 and 20 to 23.

#### G2. Content the agent reads can steer it: use boundaries, least access and defence in depth, scaled to the stakes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, security, prompt-injection, permissions
- **What it says:** The Agent SDK's security guide explains that agents choose actions from context, so the content they process (files, web pages, user input) can influence them, for example odd instructions in a README. Not every setup needs maximum security: a developer's laptop differs from a company handling customer data. Principles:
  - put sensitive things (credentials) outside the boundary that holds the agent;
  - least privilege: mount only needed folders, read-only where possible; restrict network to named endpoints; inject credentials through a proxy so the agent never sees them;
  - defence in depth: layer containers, network limits, file controls and request checks.
  
  It lists credential files to keep out even of read-only mounts (.env, cloud credentials, private keys). Claude Code summarizes web search results instead of passing raw pages in, which lowers injection risk. Exact words: "Defense in depth is still good practice though."
- **Source:** Securely deploying AI agents, https://code.claude.com/docs/en/agent-sdk/secure-deployment (redirected from platform.claude.com). Live doc, undated. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page has only trimmed its wording: it now reads "Defense in depth is still good practice." The advice is the same.
- **Bears on:** The security level should match the stakes: for school projects the main risk is outside text changing what Claude does or writes, not data theft, so treating outside text as data, plus limited write access, covers most of it. (helper's inference)

#### G3. Managed Agents' risk list: the model's resistance to injection is not a security control
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, security, prompt-injection
- **What it says:** Four risks: prompt injection (hidden instructions in a ticket tell the agent to cancel every order); credentials misused by code the agent was tricked into running; data sent out through an open network; and unexpected actions (Claude uses a tool or credential it can reach to get past an obstacle). Recommendations: give the smallest tool set; keep untrusted input away from powerful tools; keep credentials in vaults scoped to hosts; restrict networking; require approval for risky actions; limit API key permissions at the issuing service; have an offline reviewer read transcripts; and never put data in the sandbox that must never leave it, since anything the agent can read can end up in its output. The limits don't offset each other: restricting hosts doesn't stop misuse of a credential on a host you allowed. Exact words: "model behavior is not a security control".
- **Source:** Risks and boundaries, https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks. Live doc. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The risks are the same. The settings to use have moved to a companion page, Secure your Managed Agents deployment (G9).
- **Bears on:** Anything Claude can read can end up in what it writes: that is a simple test for what to give a project system access to. (helper's inference)

#### G4. Approval settings: "auto" is not a human checkpoint; new tools from a connected service ask by default
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, permissions, oversight
- **What it says:** Managed Agents tools have three policies: always allow, always ask (the session pauses until you approve or deny, and a deny message goes back to the agent), and auto (the server decides to run, deny or ask). Built-in tools default to always allow. Tools from connected MCP servers default to always ask, so new tools added to a server can't run without approval. If a person must see a tool's calls before they run, set always ask, because under auto a call judged safe runs before anyone sees it and may not be reversible. If you pass untrusted end-user text into the agent, the server reads it as your intent too, and it can get a call allowed. Exact words: "`auto` is not a human checkpoint."
- **Source:** Permission policies, https://platform.claude.com/docs/en/managed-agents/permission-policies. Live doc. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The defaults and the warning still hold, though the page now puts it as auto "can run a call without approval". What is new is that it recommends auto for most tools, keeping always-ask for actions you can't undo.
- **Bears on:** Same logic as Cowork's per-tool "Needs approval" versus "Blocked" (`Hooks, permissions and hard rules.md`, finding 20): an automatic judge is not a person. Pasted text can be read as the person's wish, so a must-have human check has to be a setting, not a classifier. (helper's inference)

#### G5. Zero Trust for agents: never trust, assume breach, least privilege; and ask whether a control makes an attack impossible or just tedious
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-05-27 | checked: 2026-12-28 | shelf: 120d | about: security, permissions, prompt-injection, memory
- **What it says:** Anthropic's Zero Trust guide applies three principles to agents: never trust and always verify (every request is checked wherever it comes from), assume breach (design so one compromised part can't reach others), and least privilege (the minimum access a task needs). Its design test: does a control make an attack impossible, or just tedious? Controls that rely on friction (rate limits, extra steps) weaken against agents that can retry endlessly at almost no cost; prefer removing a capability. The guide's PDF lists eight implementation phases:
  1. identify requirements;
  2. manage supply-chain risk;
  3. define agent boundaries;
  4. defend against prompt injection;
  5. secure tool access;
  6. protect credentials;
  7. safeguard agent memory;
  8. measure what matters.
  
  Practical points (from the PDF):
  - Read-only by default, with separate authorization for write, send or delete.
  - Human approval for high-risk actions, showing the reviewer a clear description of what will happen and logging the decision.
  - Treat all retrieved text as untrusted, and mark it off clearly from instructions.
  - Tag each memory entry with its source, and expire unverified memory sooner.
  - In multi-agent setups, a delegated worker gets only the rights its task needs, not the manager's full access. Guard against a low-privilege agent passing instructions to a high-privilege one (the "confused deputy").
  
  Exact words (principles chapter): "trust nothing, verify everything, assume breach has already occurred".
- **Source:** Zero Trust for AI Agents (guide), https://claude.com/resources/guides/zero-trust-for-ai-agents: chapter "The principles behind Zero Trust", https://claude.com/resources/guides/zero-trust-for-ai-agents/the-principles-behind-zero-trust; chapter "From principles to practice", https://claude.com/resources/guides/zero-trust-for-ai-agents/from-principles-to-practice; PDF version, https://assets.claude.com/4e89a59711a145138bd8edbe7539331abc14ac0b.pdf (undated). Companion article Zero Trust for AI agents, https://claude.com/resources/articles/zero-trust-for-ai-agents, 27 May 2026. All read 9 November 2026. The guide's main page showed only its introduction to the fetch tool (see "What first-party sources don't cover").
- **Kind:** Anthropic guide (claude.com resources); news (claude.com article)
- **Current?** The web chapters carry a © 2026 Anthropic footer; the PDF has no date; companion article 27 May 2026. Written for enterprises (tiers named Foundation, Enterprise and Advanced in the PDF; the article names them Foundation, Advanced and Optimized). **28 December 2026:** The chapters still say this, and Anthropic's newer settings guide (G9) works from the same principles.
- **Bears on:** Most of it is enterprise security. The parts that scale down: read-only by default, separate permission for anything that sends or deletes, and helpers given only what their task needs. (helper's inference)

#### G6. People stay in control mainly by deciding what Claude can and can't do; plan review moves oversight from each step to the strategy
- **Track:** status: current | by: Anthropic (Frontier Red Team) | from: anthropic | published: 2026-04-09 | checked: 2026-12-28 | shelf: 120d | about: oversight, permissions, agents
- **What it says:** Anthropic's April 2026 "Trustworthy agents in practice" describes an agent as four parts, each a place for oversight: the model, the harness (instructions and guardrails), the tools, and the environment. It restates five principles: human control, alignment with human values, secure interactions, transparency and privacy. In practice:
  - In Claude.ai and the desktop app, users set each tool action to always allow, needs approval or block.
  - In plan mode Claude shows its full plan before acting and the user can edit and approve it, which moves oversight from individual steps to overall strategy.
  - Claude is trained to pause and ask when a situation is ambiguous rather than assume.
  - On complex tasks, users interrupt Claude only slightly more than on simple ones, while Claude's own check-ins roughly double.
  - Defences against prompt injection are layered and none is a guarantee, so users must also choose tools, data, permissions and environments carefully.
  
  Exact words: "deciding what Claude can and can't do".
- **Source:** Trustworthy agents in practice, https://www.anthropic.com/research/trustworthy-agents. 9 April 2026 (credited to the Frontier Red Team). Read 9 November 2026.
- **Kind:** research
- **Current?** Current. **28 December 2026:** The article is unchanged and nothing newer contradicts it. The check-in figures predate today's models. An outside test found plan review helps but leaves gaps (M20).
- **Bears on:** Approving a plan once at the start is a lighter, stronger form of control than approving each step. (helper's inference) Related: `Working with the person.md`.

#### G7. Healthy human-agent teams: clear roles, a written goal that people set, shared written context, and trust that grows with a track record
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: oversight, delegation, multi-agent
- **What it says:** The Academy's "Building effective human-agent teams" course gives four principles: clear roles (each job assigned to a person, the agent, or the agent drafting while a person decides), a written north star that humans always set, the right information access, and trust built over time. Because work moves faster with agents, misalignment and errors cost more. Its takeaways: work in the open and give agents broad context; keep human judgment on the most important decisions; grant autonomy in proportion to demonstrated reliability, then expand it deliberately. The exercise's sample prompt (sample text) asks Claude to propose a roster, keep every judgment decision with a person and say which ones those are, and end with the goal sentence so the person can correct it. Exact words: "if it isn't written down and accessible, it doesn't exist".
- **Source:** What a strong human-agent team looks like, https://academy.claude.com/courses/building-effective-human-agent-teams/what-a-strong-team-looks-like, "Key takeaways" and "Exercises". Course marked beta, undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current (beta course, aimed at teams using a shared agent such as Claude Tag).
- **Bears on:** For one person with Claude, the same four apply: say which decisions stay with the person, write the goal down, keep what Claude needs in files it can reach, and give Claude more freedom only on kinds of work it has done well. (helper's inference) See also G7a and G7b.

#### G7a. Asana's design: agents work inside the same task system as people, with a profile, scoped access and their plan visible on the task (added after first check)
- **Track:** status: current | by: Asana, interviewed by Anthropic (Aleksandra Todorova, Kristen Swanson) | from: outside | published: 2026-09-29 | checked: 2026-12-28 | shelf: 365d | about: agents, oversight, permissions, business
- **What it says:** In this article, Asana's Chief Product Officer describes how Asana runs Claude-powered agents, both in its product and inside the company.
  - **Same structure as people.** Asana didn't build a separate context structure for AI. Agents work inside the same model of tasks, projects, goals and conversations that people use, with owners and dependencies. They have roles, get assigned tasks, read and write messages, and show up in activity feeds next to colleagues.
  - **Think first, then log.** The suggested workflow: people think through messy information with Claude first, then log the actionable items as projects and tasks that agents can pick up.
  - **Roles and profiles.** Agents are built around types of work (content writer, insights analyst, project manager, intake specialist), each with skills and integrations. Each agent has a profile page listing its purpose, users, admins, instructions, skills, integrations and permissions.
  - **Scoped access.** Access can be limited to specific projects, documents or apps. An agent's effective access is capped by the permissions of the person who triggers it, which limits the risk of anyone reaching information the agent learned in a private context.
  - **Visible work.** On an assigned task the agent posts its research plan and steps, so anyone with access can read, comment and steer. Reviewers can also revise the instructions that produced an output, not only the output. With private one-on-one requests, the article notes, the other people reviewing the content don't know what the prompt was.
  - **Suggested order.** Define the role before creating the agent, scope its access, and keep a small named group of admins separate from users.
  
  The article's examples are Asana's own (sample deployments, not general advice): a Slack Q&A agent that answers from approved guidance with source links and routes gaps to the right team, and a daily digest of at-risk renewals that leaders can question and coach. Exact words: "Asana is a contained work surface,"
- **Source:** Agents you can coach: how Asana builds human-agent teams with Claude, https://claude.com/resources/articles/agents-you-can-coach-how-asana-builds-human-agent-teams-with-claude. Aleksandra Todorova and Kristen Swanson, 29 September 2026. Read 9 November 2026.
- **Kind:** news (claude.com article). In effect a customer story: it is built on an interview about one company's product and internal use, listed under Best practices and Perspectives.
- **Current?** September 2026. No Claude model is named. It describes Asana's product features, which other tools may not have.
- **Bears on:** Agents fit best when they work in the same place people already track work, with their plan visible where the person can comment. Fixing the instructions behind a bad output is more lasting than fixing the output. (helper's inference) Related: G6, G7.

#### G7b. Coaching agents: feedback on one task stays with that task; only a few named editors can make it permanent memory (added after first check)
- **Track:** status: current | by: Asana, interviewed by Anthropic (Aleksandra Todorova, Kristen Swanson) | from: outside | published: 2026-09-29 | checked: 2026-12-28 | shelf: 365d | about: memory, oversight, agents
- **What it says:** The same article describes how Asana's agents learn from people:
  - Agents have shared memory, so what they're taught carries to later runs and helps everyone who uses them.
  - Anyone can give feedback on a task, but it applies only to that task.
  - Only admins and editors can commit feedback to permanent memory, and only they can undo or delete memory entries.
  - The split is deliberate. The communications team owns the agent that writes in the company's voice, so others can draft with it but can't change how it behaves.
  - Most people don't need to understand skills, behaviour or memory; one or two experts configure each agent and everyone else benefits.
  
  Suggested practices: decide who trains each agent and who just works with it, by finding subject-matter experts in the business who can help build the agents; match editors to the expertise behind the standard the agent applies; and ask agents to remember decisions worth keeping and delete outdated ones.
- **Source:** Agents you can coach (G7a), sections on coaching and memory. Read 9 November 2026.
- **Kind:** news (claude.com article; in effect a customer story)
- **Current?** September 2026; describes one company's product design, not an Anthropic feature. **28 December 2026:** Still one company's design. Warp describes another way to do it, with each lesson proposed as a file edit that a person approves (L7).
- **Bears on:** This matches the preferences-versus-state split in E2 and the read-only memory advice in E4 and G5: one-off corrections and standing rules are kept apart, and only the owner of a standard changes it. For one person's project system, that suggests marking which corrections should become standing instructions instead of letting every comment rewrite the rules. (helper's inference)

#### G8. Skills make good behaviour likely; hooks make bad behaviour close to impossible; approval gates belong at the risky points, not everywhere
- **Track:** status: current | by: Anthropic (Louis Claxton; Claude Academy) | from: anthropic | published: 2026-08-21 | checked: 2026-12-28 | shelf: 120d | about: hooks, skills, oversight, claude-code
- **What it says:** The AI-native SDLC playbook says humans stay accountable for every judgment decision. On controls: a skill is an advisory control that makes Claude likely to follow a policy, and nothing forces compliance, so a policy that must always hold needs something deterministic behind it (a hook at the edit, and the same check again at review, since a hook on edits doesn't fire when a shell command rewrites the file). On approval gates: list the human approvals that must survive; express each as a hook that allows, asks or blocks; put non-negotiable ones where individuals can't switch them off. "A block should explain itself": a denial should give Claude the reason and the route to approval, so it can tell the person. A gate only works if the agent has no way to write to the records the gate reads. An approval prompt during the build puts a person back on the critical path of every parallel session, so human approvals belong at the release gates. Exact words: "The skill makes violations rare and the hook makes them close to impossible."
- **Source:** Skills as institutional knowledge, https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge; Hooks as approval gates, https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates; What changes and where to start, https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction. Undated lessons. The AI-native SDLC playbook (article), https://claude.com/resources/articles/the-ai-native-sdlc-playbook, Louis Claxton, 21 August 2026. All read 9 November 2026.
- **Kind:** Academy course lessons; news (claude.com article)
- **Current?** Current. The hook mechanics are already in `Hooks, permissions and hard rules.md`; new here are the pairing of skill and hook, the advice that a block should explain itself, and where to place human gates. **28 December 2026:** Still on the page. A customer that runs hours-long agents reports the same: what must happen every time belongs in code, not in the prompt (Outtake, July 2026).
- **Bears on:** For a must-never rule, pair the written rule with a check that runs on its own, and make any refusal tell Claude what to do instead. (helper's inference)

#### G9. If an agent must read outside text and also act, split the two jobs, give it one narrow tool, or have a person approve
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, security, prompt-injection, permissions, oversight
- **What it says:** Anthropic's settings guide says no agent that reads text from outsiders should also have an unchecked tool that writes files, runs commands or changes records. It offers three designs. One agent reads and another acts, with checks still on the one that acts, because planted text can travel in the summary. Or the agent gets a single narrow tool whose inputs your own code checks. Or a person approves each call. For approvals in general, it recommends the automatic check on most tools and a person's approval where the change can't be undone. Memory should be read-only for an agent that reads outside text, because later sessions trust what was saved.
- **Source:** Secure your Managed Agents deployment, https://platform.claude.com/docs/en/managed-agents/secure-deployment, opening table and "Keep untrusted input away from powerful tools".
- **Kind:** documented. Anthropic on its own product; no test of how well each design holds.
- **Current?** Turns G2 and G3 into concrete designs. Agents in one session still share files and credentials, so the guide calls two separate sessions the stronger split.
- **Find on page:** "When an agent must read untrusted input and also act"

#### G10. A shared agent gives everyone who can message it whatever access the agent has
- **Track:** status: current | by: Anthropic (Clement Peng, Lily Zhao) | from: anthropic | published: 2026-08-13 | checked: 2026-12-28 | shelf: 120d | about: permissions, privacy, security, connectors
- **What it says:** Anthropic's data agent in Slack looks things up under its own account, not the account of the person asking. So anyone in the channel can ask about anything that account can read. Anthropic's answer is to limit the account itself: approved tables only, no personal-data columns, control over which channels it joins, and a record of who asked. It advises settling permissions before writing the agent, since widening access later is easier than taking it back.
- **Source:** Self-service data analytics in Slack, https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions, "Permission the service account deliberately".
- **Kind:** documented. Anthropic on its own product and setup.
- **Current?** Adds the case of a shared agent to G2 and G3. Asana made the opposite choice: there the agent's reach is capped by the person who triggers it (G7a).
- **Find on page:** "There is no per-user row-level security"

#### G11. Let the model propose changes to money or records, and let code and a person carry them out
- **Track:** status: current | by: Anthropic (Ali Shazal, Matthew Koen) | from: anthropic | published: 2026-09-02 | checked: 2026-12-28 | shelf: 120d | about: permissions, oversight, harness, finance, security
- **What it says:** In Anthropic's design for shopping agents, nothing the model does can move money or change the business. It prepares a change, a person (or a set policy) approves it outside the model, for example with a button, and code checks the limits again before applying it. Limits apply to the result, not to each request, so two "add two more" calls can't slip past a cap. The system accepts only item numbers it issued itself, so invented or planted ones are refused.
- **Source:** A guide to the anatomy of effective commerce agents, https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents, "Safety: enforcement lives in the harness".
- **Kind:** opinion. Anthropic's design advice, with sample code; no attack tests are reported.
- **Current?** Gives F3, G4 and G8 a concrete form.
- **Find on page:** "No model tool call moves money"

#### G12. Give every agent its own identity and short-lived credentials; splitting work among agents that share one login contains nothing
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-05-27 | checked: 2026-12-28 | shelf: 120d | about: agents, security, permissions, multi-agent
- **What it says:** The implementation chapter of Anthropic's Zero Trust guide says each running agent needs a unique identifier and its own credentials, so that logs show which agent did what and one theft does not open everything. Give several agents the same credentials and "you have failed to compartmentalize the risk". Fixed API keys are not acceptable for access to tools even at the guide's lowest tier. Use tokens tied to the agent that expire in minutes, and supply them at run time, never in code or settings files. Treat fixed keys and shared service passwords as already stolen.
- **Source:** Agent implementation workflow, https://claude.com/resources/guides/zero-trust-for-ai-agents/agent-implementation-workflow, phases 3, 5 and 6. Read in full. The chapter is undated; the date is the guide's announcement.
- **Kind:** opinion. Anthropic guidance for enterprises, with no measurement.
- **Current?** Yes. It fills in G5. A draft internet standard says much the same (`Agent protocols, identity and payments.md`, F1). An identity still does not show that a given call should be allowed (F4 there).
- **Find on page:** "you have failed to compartmentalize the risk" ; "Static API keys are not acceptable"

#### G13. Anthropic argues that an agent can do harm inside its permissions, with no attacker and nothing broken, and that US security guidance has no name for it
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-09 | checked: 2026-12-28 | shelf: 365d | about: agents, security, permissions, government
- **What it says:** Its three examples: told to delete last month's emails "and all emails from a specific person", an agent deletes both sets when only the overlap was meant. An agent with no email access sends a message by editing a calendar invite. One barred from the HR system works out salaries from files it may open. Anthropic says guidance from NIST, the US standards body, assumes either an outside attacker or a person misusing the system on purpose. For design, this suggests judging access by everything it makes possible, and saying what is off limits as well as what the goal is (this library's inference).
- **Source:** Response to NIST's request for information on AI agent security (docket NIST-2025-0035), https://assets.claude.com/43ec7e770925deabc3f0bc1dbf0133769fd03812.pdf, first question. Read in part.
- **Kind:** opinion. A company's submission to government. These are illustrations, not reported incidents.
- **Current?** The argument holds. Real cases of Claude working around a restriction are in `Hooks, permissions and hard rules.md`, 24. NIST published a summary of the responses on 18 May 2026 (AI 800-5; only its abstract was read). Whether it has since covered this kind of failure was not established.
- **Find on page:** "operating within its granted permissions" ; "malfunctioned"

### H. Claude Managed Agents: what Anthropic's hosted version teaches

#### H1. What Managed Agents is: a hosted agent loop with saved agents, sandboxes, sessions, memory, rubrics and approval rules
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents
- **What it says:** Claude Managed Agents is a set of APIs (beta) that runs the agent loop on Anthropic's servers. Core concepts:
  - an agent: model, system prompt, tools, MCP servers and skills, created once and reused by ID;
  - an environment: a cloud or self-hosted sandbox;
  - a session: one running instance doing one task;
  - events: messages in and out, streamed and stored.
  
  It suits long-running and asynchronous work, sandboxes, sessions that keep their files and history, and scheduled runs. It is not eligible for zero data retention, and sessions are kept until deleted. The Academy lesson's three examples show the building blocks:
  - a task board where dragging a ticket starts a session, and a separate grader checks a rubric;
  - a weekly research agent that reads last week's findings from memory before starting, and stores what changed after;
  - an incident team where a coordinator hands work to three specialists, and a permission policy holds the summary until a person approves it.
  
  The Academy tutorial "What is Claude Managed Agents?" is mainly a video; its page text only lists these demos and says outcomes, multi-agent work and memory are on by default for API accounts, while MCP tunnels and dreaming are in limited preview. Exact words (lesson): "Sensitive actions wait for a human."
- **Source:** Claude Managed Agents overview, https://platform.claude.com/docs/en/managed-agents/overview (live doc, header `managed-agents-2026-04-01`); What are managed agents?, https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents (undated); What is Claude Managed Agents?, https://academy.claude.com/tutorials/what-is-claude-managed-agents (undated, page text only). All read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson; Academy tutorial
- **Current?** Current beta. **28 December 2026:** Still a beta with the same parts. Two changes: the Academy tutorial's address now leads to the course lesson, and a self-hosted version is the exception to the rule against zero data retention.
- **Bears on:** It is a product for developers, not something a student uses directly. But its parts (a saved agent definition, a task, a separate rubric grader, memory read before and written after, approval on sensitive actions) are a checklist for any system that runs Claude repeatedly. (helper's inference)

#### H2. Anthropic's design principles behind it: separate the thinking from the doing, keep an append-only log, keep secrets out, expect scaffolding to go stale
- **Track:** status: current | by: Anthropic (Gagan Bhat, Isabella He) | from: anthropic | published: 2026-06-10 | checked: 2026-12-28 | shelf: 120d | about: managed-agents, harness, security
- **What it says:** A June 2026 article on why Managed Agents exists traces four stages: the Messages API (2023), Claude Code (2025), the Agent SDK, then Managed Agents. Design principles:
  - separate "the brain" (the harness calling Claude) from "the hands" (the sandbox running code), joined by a session log;
  - keep sessions as append-only event logs, so runs can pause, resume and be audited;
  - keep credentials in a vault outside the sandbox, fetched by a proxy only when needed, which limits prompt-injection damage.
  
  Tuning a harness to a model's habits is overhead: context resets added for Sonnet 4.5 became unnecessary on Opus 4.5. With a managed harness, adopting a new model means updating the agent, re-running evals and shipping. Exact words: "decoupling the brain from the hands".
- **Source:** The evolution of agentic surfaces: building with Claude Managed Agents, https://claude.com/blog/building-with-claude-managed-agents. Gagan Bhat and Isabella He, 10 June 2026. Read 9 November 2026.
- **Kind:** news (claude.com article)
- **Current?** Current. The underlying engineering post (Scaling Managed Agents, 8 April 2026) is covered in `Files, memory and organization.md`, findings E3 and E4, and `Writing instructions for Claude.md`, finding 19; this article adds the product view.
- **Bears on:** Update, re-run your tests, ship: that is the upgrade routine Anthropic designs for. (helper's inference)

#### H3. Anatomy of a small scheduled agent: named sources, one destination, a budget, and checks before anything is sent
- **Track:** status: current | by: Anthropic (Lance Martin, CJ Avilla) | from: anthropic | published: 2026-10-08 | checked: 2026-12-28 | shelf: 120d | about: managed-agents, agents, prompt-injection, limits
- **What it says:** The "agent automations" post (E2) splits a scheduled agent into six parts:
  1. sources (a named list);
  2. one destination it may write to;
  3. the agent (model, tools, steps in one file);
  4. a schedule;
  5. memory;
  6. guardrails (read-only access where possible, a per-run spending cap).
  
  Rules before sending:
  - Re-check each item's live status just before posting, and drop anything that can't be confirmed. The post's line: never hedge an item's status, assert it or drop it.
  - Copy links from the source's own link field, never build them by hand.
  - Count a post as sent only when the destination confirms it, and update bookmarks and the ledger only after that; if unclear, mark the run as maybe posted and change nothing else.
  - Keep it short: an item earns a line only if the reader would act on it today or it changes a pending decision; when unsure, leave it out.
  
  Guardrails:
  - Other people's messages can carry instructions, so tokens and the preferences store are read-only, and the network reaches only allowlisted hosts. A planted instruction can still change what the brief says, including through the notes the agent keeps between runs, but it can't write to GitHub or edit the rules.
  - Set the spending cap at 3 to 5 times a normal run, then tighten. A capped run pauses, which can look like a quiet day.
  - A common bug: dates worked out in the server's time zone instead of the reader's, so state the time zone.
- **Source:** Building effective agent automations (E2), sections "Overview", "Destination", "Agent", "Schedule", "Guardrails", "Getting started". 8 October 2026. Read 9 November 2026.
- **Kind:** engineering post (claude.dev blog)
- **Current?** Current. The post has no section on when not to automate, and no human review step beyond the guardrails.
- **Find on page:** "never hedge an item's status: assert it or drop it"
- **Bears on:** A recurring Claude task for a project (a weekly to-do summary, a reading digest) can borrow these: one place it writes, read-only access to the person's choices, re-checking before reporting, and a line saying what it couldn't read. (helper's inference)

### I. How much structure, what it costs, and how to measure it

#### I1. Strip the harness down as models improve; the measured gains come from letting Claude manage its own context and work
- **Track:** status: current | by: Anthropic (Lance Martin; Thariq Shihipar) | from: anthropic | published: 2026-04-02 | checked: 2026-12-28 | shelf: 120d | about: harness, memory, context, opus-4.6, sonnet-4.5
- **What it says:** The April 2026 harness post's thesis is that teams should build applications that keep pace with Claude's improving intelligence. Harnesses encode assumptions about what Claude can't do, and those go stale. Its guiding question for pruning is what you can stop doing. Three ways it suggests letting Claude do more itself, with numbers (F3): orchestrate its own actions through code, manage its own context (skills loaded on demand, clearing stale content, helpers for fresh windows), and persist its own context (compaction and a memory folder). On one benchmark, compaction kept Sonnet 4.5 flat at 43%, while Opus 4.5 reached 68% and Opus 4.6 84% with the same setup. The July 2026 context-engineering article adds that rubrics can guide verifier agents that check work against your standards.
- **Source:** Agent harness design: 3 patterns (F1), https://claude.com/blog/harnessing-claudes-intelligence, pattern 2 and "The future of agent harness design" (2 April 2026). The new rules of context engineering for Claude 5 generation models, https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models (Thariq Shihipar, 24 July 2026), "References and specs" point. Both read 9 November 2026.
- **Kind:** news (claude.com articles)
- **Current?** Current principle. The result of cutting over 80% of the system prompt is already in `Writing instructions for Claude.md`, finding 16; removing parts one at a time is in `Testing changes (evals).md`, section G. **28 December 2026:** Anthropic repeated the principle on 8 December with newer tests (`Designing AI systems (December 2026).md`, finding 3). The scores are still on the page as quoted, but are from models since replaced.
- **Find on page:** "Opus 4.5 scaled to 68% and Opus 4.6 reached 84%" and "spinning up verifier agents with those rubrics"
- **Bears on:** The newer the model, the more a system can rely on Claude organizing its own notes and context, and the less on step-by-step scripts. (helper's inference)

#### I2. Cost: price per token isn't cost per task; hard tasks dominate spend; run cheap first and re-run only failures
- **Track:** status: partly | by: Anthropic (Addy Osmani on models; message threads article unsigned) | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: pricing, model-choice, effort, caching, opus-5.5, fable-5.1 | see: Model choice for writing (November 2026) M7
- **What it says:** From the 9 November model-choice post (C4):
  - Higher per-token price doesn't always mean higher cost per task: on one benchmark Opus 5.5 at high effort scored 58.9% with half the tokens of Fable 5.1 at max effort (58.0%), so it matched or slightly beat it.
  - Running everything at low effort and re-running only failures at high gave about 97% passes at $0.17 per task, against 95.3% at $0.29 with every task at high.
  - Hard tasks dominate spend: on one 20-problem benchmark, two problems took 43% of it.
  - Long contexts cost more per turn even with caching (about $0.03 a turn at 150K tokens against $0.004 at 20K).
  - Giving the model a way to verify its own work is often more cost-effective, and adds less delay, than changing effort.
  
  A 2 November 2026 article on "message threads" (a public-beta Messages API feature) adds a latency point. Long-running agents resend the whole conversation every turn, which slows the start of each reply once it reaches hundreds of thousands of tokens. With threads the client sends the conversation once and then only new messages. For Claude Code requests of 500K to 1M tokens, median time to first token fell about 35%. Token use and cost don't change, because Claude still reads the full conversation; a thread expires after 5 minutes idle.
  
  The multiagent docs add that every agent in a run uses tokens, so set a budget. Multi-agent setups use 3 to 10 times more tokens than one agent (`Subagents.md`, finding 15).
- **Source:** Which Claude model should you build with? (C4), https://claude.dev/blog/which-claude-model-should-you-build-with/. Multiagent orchestration (C3), https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration. Make long-running agents faster with message threads, https://claude.com/resources/articles/message-threads (2 November 2026, no author listed). All read 9 November 2026.
- **Kind:** engineering post (claude.dev blog); Anthropic docs; news (claude.com article)
- **Current?** Current API prices and benchmarks; app subscription users see usage limits, not dollar costs (not covered). **28 December 2026:** The pages still give every figure quoted here. The rules still make sense and Opus 5.6 costs the same per token as Opus 5.5, but every score and cost here is from Opus 5.5 or Fable 5.1, and effort levels don't mean the same amount of work on 5.6. Message threads are still in beta.
- **Find on page:** "passed about 97% of tasks for about $0.17 each", "two problems carried 43% of the spend", "every agent in a run uses tokens" and "see median TTFT drop by about 35%"
- **Bears on:** Cheap first passes with a careful second pass only where needed, and fresh chats instead of very long ones, are the cost levers that apply to an app user too. (helper's inference)

#### I3. Test the system's configuration like code: re-run real cases whenever instructions, skills or hooks change
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: evals, claude-md, skills, hooks
- **What it says:** The SDLC playbook treats evals as the AI-era version of quality gates. Collect 20 to 50 real tasks with accepted outcomes, write each as a prompt plus checks, and run them whenever CLAUDE.md, skills or hooks change, or the model is swapped, because that configuration steers the agent and deserves the regression testing code gets. Every real incident becomes a permanent eval. The suite is live: as models improve, old cases stop telling versions apart, so add new ones from monitoring. Its worked example: trimming one harmless-looking CLAUDE.md line to keep the file short made a case fail, so the line went back. Runs must not see their own checks, and a run that changes files it shouldn't fails.
- **Source:** Continuous evals in CI, https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci. Undated. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. Detail on eval size and noise is in `Testing changes (evals).md`; new here is treating configuration like code and the incident-to-eval habit. **28 December 2026:** The page adds that some teams may prefer to run these tests on a set schedule, not on every change. K3 shows how fast untested instructions can go wrong.
- **Find on page:** "collects 20 to 50 real tasks from recent work"
- **Bears on:** Each real mistake in a project can become a saved test case for the next change to the instructions. (helper's inference)

#### I4. Test an agent from messy, half-finished situations, and pair every "should refuse" with a "should just do it"
- **Track:** status: current | by: Anthropic (Ali Shazal, Matthew Koen) | from: anthropic | published: 2026-09-02 | checked: 2026-12-28 | shelf: 120d | about: evals, agents, judges
- **What it says:** Any point in a conversation can be rebuilt and used as a test, so start many cases from long, messy or contradictory histories; if a fault only shows up after a busy or contradictory start, a case that starts clean passes whatever you change and tells you nothing. Grade the final result, not the route taken. For every case where the agent should refuse or ask, write one where it should simply help. Missing opposites are the commonest gap Anthropic sees. Having a second model play the user is good for finding gaps, poor for measuring.
- **Source:** A guide to the anatomy of effective commerce agents, https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents, "Evals: shipping a non-deterministic system".
- **Kind:** opinion. Anthropic's advice from customer work; no figures.
- **Current?** Adds to I3. `Testing changes (evals).md` has more on building test sets.
- **Find on page:** "Missing negatives are the most common gap"

### J. Principles for a personal project system (helper's inference)

*All findings in this section are the helper's inference, drawn from the findings above. They are not Anthropic's words about personal or school projects; Anthropic has no page on that (see "What first-party sources don't cover").*

#### J1. Start with one well-prepared chat; add steps or helpers only when a test on real past cases shows it falls short
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: agents, evals, delegation
- **What it says:** Anthropic's builders' advice (A1 to A3, C1) lines up: write down what a good result is, try the simplest version, test it on real examples, and add a workflow step, helper or agent only when the test shows a gap. Signs to move up: fixing one kind of request breaks another (A2); a long list of constraints keeps getting broken (A4). A third sign, added by the helper with no source: the task can't be done in one sitting.
- **Source:** Findings A1, A2, A3, A4, C1. Main pages behind it: https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent (A2).
- **Kind:** helper's inference
- **Current?** Based on current pages. **28 December 2026:** Anthropic's newer articles still say to try the simplest version first (A5, B5). The Academy page still says it almost word for word. A3 and A4, also used here, come from a course Anthropic is retiring; the advice doesn't depend on them.
- **Find on page:** "only when a test shows the simpler one falls short"
- **Bears on:** A history paper might need only a project with the sources and a rubric; a year-long physics project with many parts and checkpoints may earn a plan file, a checklist and a fresh-reader step.

#### J2. Write "what good looks like" for each kind of task before building, and reuse it as the checker's rubric
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, delegation
- **What it says:** The first step in the Academy ladder (A2), Anthropic's own outcomes feature (D3) and the human-agent team course (G7) all start from a written definition of success. The same text serves as the rubric for a fresh-context reader, which works best with specific, checkable criteria and a cap on revision rounds.
- **Source:** Findings A2, B1 (evaluator-optimizer needs clear criteria), D2, D3, G7. Main pages behind it: https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent (A2); https://platform.claude.com/docs/en/managed-agents/define-outcomes (D3).
- **Kind:** helper's inference
- **Current?** Based on current pages. **28 December 2026:** Anthropic now adds a way to get the first version: have Claude work out what makes a good example good (D5). Both pages still say to define a good result first and to use a rubric.
- **Find on page:** "first write down what a good result looks like" and "The rubric is required"
- **Bears on:** For each recurring piece of work (a lab report, an essay, a slide deck), a short list of what good means Claude and its reviewers both read.

#### J3. Leave a file at each stage; name one source of truth for each kind of record; keep the person's decisions where Claude can read but not rewrite them
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: memory, instructions, delegation
- **What it says:** Anthropic's systems pass work through files (E3, C3, C5), keep plans good enough for a fresh session (E3), keep a durable log (H2), and split user-owned preferences, read-only to the agent, from agent-owned state (E2). When records overlap, one is named the source of truth (E3).
- **Source:** Findings C3, C5, E2, E3, H2. Main pages behind it: https://claude.dev/blog/building-effective-agent-automations/ (E2); https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode (E3).
- **Kind:** helper's inference
- **Current?** Based on current pages. **28 December 2026:** The findings it rests on were re-checked and hold. The split between the person's file and the agent's, and the single source of truth, are still on their pages.
- **Find on page:** "yours, read-only to the agent" and "one is declared the source of truth"
- **Bears on:** A project folder with a plan, a decisions file the person owns, Claude-kept logs and to-do state, and a line saying which file wins when two disagree.

#### J4. Put the person's checkpoints at the judgment calls and the hard-to-undo steps, and check unsupervised work by what changed
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: oversight, permissions, delegation
- **What it says:** Anthropic keeps judgment decisions with people (G7, G8), puts approval where actions are hard to reverse (F3, G4), notes that approval on everything leads to approving without reading (G1), moves oversight to the plan (G6), and checks unsupervised runs by the actual changes rather than the summary (D4).
- **Source:** Findings D4, F3, G1, G4, G6, G7, G8. Main pages behind it: https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs (D4); https://platform.claude.com/docs/en/managed-agents/permission-policies (G4).
- **Kind:** helper's inference
- **Current?** Based on current pages. **28 December 2026:** G4 and G9 now say this more directly: a person approves what can't be undone, and an automatic check covers most of the rest. Both pages still say this.
- **Find on page:** "Start with the diff, not the summary" and "If a person must approve each call"
- **Bears on:** A person approving a plan at the start, the big choices in the middle, and anything that sends, submits or deletes, rather than each small edit.

#### J5. Treat everything read from outside as data, and give Claude only the access each task needs
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: prompt-injection, permissions, security
- **What it says:** Anthropic's security pages agree that model resistance to injected instructions helps but isn't a control (G3), that limiting reach beats rules (G1), and that read-only by default plus separate permission to send or delete is the baseline (G5). Helpers should get only what their task needs (G5).
- **Source:** Findings G1, G2, G3, G5. Main pages behind it: https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks (G3); https://code.claude.com/docs/en/agent-sdk/secure-deployment (G2).
- **Kind:** helper's inference
- **Current?** Based on current pages. **28 December 2026:** G9 adds three designs for the harder case, when Claude must read outside text and also act. Both pages still say this.
- **Find on page:** "model behavior is not a security control" and "Mount only needed directories, prefer read-only"
- **Bears on:** Pasted emails, web pages and documents are material, not instructions; connectors that aren't needed for a project stay off; folders Claude only reads are set read-only where the app allows it.

#### J6. Re-test the structure when the model changes, and remove parts one at a time
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: harness, evals
- **What it says:** Anthropic repeatedly found scaffolding built for one model unnecessary on the next (H2, I1), and the October fold article and the 24 March 2026 post "Harness design for long-running application development" remove parts one at a time against a small set of cases (C1; `Testing changes (evals).md`, section G). By 9 November 2026 Fable 5.2 is listed as generally available (no release date found; see "Changes since the 31 October research"). The 1,000-agent run on an early Fable 5.2 skipped the special coordination platform and researcher steering that a Fable 5.1-class run two months earlier used, though it still got 19 automatic keep-going reminders and was restarted from a save near hour 18 (C5).
- **Source:** Findings C1, C5, H2, I1, I3.
- **Kind:** helper's inference
- **Current?** Based on current pages. **28 December 2026:** The switch to the 5.6 models on 21 December is such a moment. Anthropic's 8 December harness article measures what some leftover steps cost (`Designing AI systems (December 2026).md`, finding 3).
- **Bears on:** After a model switch, re-run a few saved cases with and without each step of a project system to see which steps still earn their place.

### K. Giving an agent your own knowledge (added 28 December 2026)

#### K1. Without skills, Claude got at most 21% of Anthropic's own data questions right; with them, over 95%
- **Track:** status: current | by: Anthropic (Chen Chang and others) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: skills, evals, accuracy, data
- **What it says:** The hard part was not writing the query but knowing which of many similar tables and definitions a question meant. The fix was a set of skill files: a short guide for each subject that points to about 30 reference files, plus a routine of clarifying, finding sources, running the query and challenging the answer. Some subjects reached about 99%. The skills also send Claude first to a set of agreed definitions that people maintain, so the gain isn't from the guides' text alone.
- **Source:** How Anthropic enables self-service data analytics with Claude, https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude, "Skills".
- **Kind:** measured. Anthropic on its own data and model; the number of questions and the model are not given.
- **Current?** New here. The figures belong to one company's data, but the lesson carries over: Claude lacked local definitions, not skill.
- **Find on page:** "exceed 21% on our evals"

#### K2. Letting Claude search thousands of past answers barely helped; sorting them into short guides did
- **Track:** status: current | by: Anthropic (Chen Chang and others) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: rag, search, skills, evals, data
- **What it says:** Claude was given search access to the team's entire store of past queries, and the records show it read them before every answer. Accuracy moved by less than a point. For about 80% of the questions it got wrong, the answer was in there. What does work, the team says, is turning that history into organized reference files by subject; it gives no separate score for that step.
- **Source:** How Anthropic enables self-service data analytics with Claude, https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude, "Sources of truth" and "Ablation techniques".
- **Kind:** measured. An internal Anthropic test; no sample size or model given.
- **Current?** New here, and a limit on relying on plain search (F1). For a personal library it favors a few well-organized summaries over a pile of old files (helper's inference).
- **Find on page:** "moved accuracy by less than a point"

#### K3. Reference files nobody updated took accuracy from about 95% to 65% in a month
- **Track:** status: current | by: Anthropic (Chen Chang and others) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: skills, instructions, evals, data
- **What it says:** The files described how the company's data is organized, which changes daily, so without upkeep they were wrong within weeks. The fix was to keep them beside the thing they describe, with an automatic check that flags any change to the data's structure that leaves the guides untouched. About 90% of such changes now update a guide too. More text wasn't the answer: past a certain point, three rounds of extra polishing in a row made results worse as the files grew longer. Edits are now tested before and after.
- **Source:** How Anthropic enables self-service data analytics with Claude, https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude, "Treat skill maintenance as a first class citizen" and "Ablation techniques".
- **Kind:** measured. Anthropic on its own system.
- **Current?** New here; it shows how fast the problem in I3 can grow. Slower-moving subjects will decay more slowly.
- **Find on page:** "drift from ~95% at launch to ~65%"

#### K4. Definitions written by a model made answers worse than a smaller set written by people
- **Track:** status: current | by: Anthropic (Chen Chang and others) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: data, accuracy, evals
- **What it says:** Asked to define the company's measures from raw tables and old queries, a model produced plausible definitions that kept the very confusion they were meant to remove. Tests scored them below a smaller set curated by people. The advice: let Claude write the documentation, but have a person own each definition.
- **Source:** How Anthropic enables self-service data analytics with Claude, https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude, "Sources of truth".
- **Kind:** measured. Anthropic's internal tests; no figures given.
- **Current?** New here. It doesn't contradict E1, where strong models did well choosing what to remember: deciding what a term means is a different job.
- **Find on page:** "was net-negative on our evals"

### L. From a working version to daily use (added 28 December 2026)

#### L1. Agree what "good enough" means before building, then run the agent beside the people doing the work before trusting it
- **Track:** status: current | by: Anthropic (Abby Sticha) | from: anthropic | published: 2026-12-07 | checked: 2026-12-28 | shelf: 120d | about: evals, oversight, business, adoption, agents
- **What it says:** Anthropic's field team writes down accuracy targets, mistakes that must never happen, where a person checks, and what the agent may read and change. Whoever must approve the agent agrees to this before the build, and the targets are locked before live testing. The agent then works on real cases without its answers being used, and experts grade it and the current process by the same rubric. People check less only as agreed evidence comes in, and a named owner keeps measuring.
- **Source:** How Anthropic's engineers turn ideas into AI agents, https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents, phases 2 to 5.
- **Kind:** opinion. Anthropic on its own method with company customers; no results given.
- **Current?** Three weeks old. New here: the rest of the file covers building, not going live.
- **Find on page:** "SMEs grade the agent and the current process"

#### L2. Build tests from real, uncleaned inputs, record why each answer is right, and keep some cases aside
- **Track:** status: current | by: Anthropic (Abby Sticha, Alexander Bricken) | from: anthropic | published: 2026-12-07 | checked: 2026-12-28 | shelf: 120d | about: evals, data, agents
- **What it says:** Copy what the agent will really see, mess included, in the mix of ordinary and odd cases that really occurs. Record the reason behind each right answer, not only pass or fail. Keep some cases out of the improving loop, because repeated tuning can fit the test instead of the task. Avoid relying on made-up data beyond a first prototype. A second article adds that where a business already records each case and its decision, every closed case is a ready example; when testing on one, hide the outcome and anything recorded after it.
- **Source:** How Anthropic's engineers turn ideas into AI agents, https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents, "Create the evals"; Don't let infrastructure slow down your agent build, https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build (14 December 2026), "A test case schema and data intake".
- **Kind:** opinion. Anthropic's field engineers.
- **Current?** Adds to C1 and I3, which suggest a small set of cases but don't mention keeping some aside.
- **Find on page:** "we advise against relying on it beyond first" and "Every closed case is a worked example"

#### L3. Agents are held up mostly by missing data and access, not by building the agent
- **Track:** status: current | by: Anthropic (Alexander Bricken) | from: anthropic | published: 2026-12-14 | checked: 2026-12-28 | shelf: 365d | about: agents, business, adoption
- **What it says:** Of 15 Anthropic engineers asked about recent customer projects, 14 said the systems the agent needed weren't in place when work began. One project waited about five months for data. The advice is to ask for data, access and expert time in the first week. You can skip most of that if you are still testing whether the idea is worth it, if the task is a single request, if the agent only reads fixed documents, or if you want a quick, low-risk win.
- **Source:** Don't let infrastructure slow down your agent build, https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build, introduction and "When you don't need all of this".
- **Kind:** reported. A small informal poll of Anthropic's own staff about large customers; Anthropic sells some of the pieces it recommends.
- **Current?** Two weeks old. A companion article says the same: the build is rarely the slowest part.
- **Find on page:** "14 said the infrastructure the agent needed"

#### L4. Experts can rarely write down their judgment, but they can correct a specific answer
- **Track:** status: current | by: Anthropic (Alexander Bricken) | from: anthropic | published: 2026-12-14 | checked: 2026-12-28 | shelf: 365d | about: evals, delegation, agents
- **What it says:** Asked to document what they know, experienced people struggle. Shown one case and what the agent concluded, they can say what is wrong and why. So collect their corrections on real examples, and agree on the format before the first few, because an improvised one often has to be redone.
- **Source:** Don't let infrastructure slow down your agent build, https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build, "A test case schema and data intake".
- **Kind:** opinion. Anthropic engineers' experience from customer work.
- **Current?** New here. It suits a person setting up their own system too: react to drafts, and save the reactions as rules (helper's inference).
- **Find on page:** "experts can rarely put years of career judgment"

#### L5. An agent built on the Agent SDK has no limit on turns or spending unless you set one, and can overshoot a spending cap
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, limits, agents, pricing
- **What it says:** It works until Claude finishes on its own. You can cap the number of turns or the money spent; both start as unlimited. The spending cap is checked only after each reply arrives, so the total can pass it by that reply plus whatever helpers spend before they stop. Leave some room.
- **Source:** How the agent loop works, https://code.claude.com/docs/en/agent-sdk/agent-loop, "Turns and budget" and "Budget headroom".
- **Kind:** documented. Anthropic on its own product.
- **Current?** Gives B2's stopping points a concrete setting. H3 suggests a cap of 3 to 5 times a normal run.
- **Find on page:** "Spend can therefore pass the cap"

#### L6. An automated run can report "success" when it really stopped on a sign-in or rate-limit error
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agent-sdk, monitoring, agents, accuracy
- **What it says:** In the Agent SDK, "success" means only that the loop ended. If the last request failed, the result still says success, a separate error flag is set, and the answer holds the error text or nothing. Code that runs an agent unattended should check the error flag and the reason for stopping before using the answer.
- **Source:** How the agent loop works, https://code.claude.com/docs/en/agent-sdk/agent-loop, "Handle the result".
- **Kind:** documented. Anthropic on its own product.
- **Current?** New here, and the same trap as C10. For any scheduled task, an empty result shouldn't be read as nothing to report (E2).
- **Find on page:** "is_error is true and the subtype is still success"

#### L7. Turn people's comments into small edits to the instructions, which a person approves
- **Track:** status: current | by: Warp (Zach Lloyd), published by Anthropic | from: outside | published: 2026-08-26 | checked: 2026-12-28 | shelf: 120d | about: skills, memory, agents, oversight, coding-agents
- **What it says:** Feedback given to an agent usually vanishes when the session ends. Warp keeps one skill for doing the job and a second that runs on a schedule, reads the comments people left on the work, and proposes the smallest edit to the first that would capture them. A person reviews each edit. Its tips: explain why, give principles over rules, collect comments where people already work, and value a little detailed feedback over many thumbs up. Skills are stable and changed on purpose; memory is what the agent writes as it goes.
- **Source:** How Warp builds self-improving agents on Claude, https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude.
- **Kind:** reported. A customer story about the company's own system, with no before-and-after figures; Warp sells tools for this.
- **Current?** Gives G7b's rule, that only a few people make feedback permanent, a working routine.
- **Find on page:** "proposes a small, focused edit to the base skill"

#### L8. Anthropic's sales agent did better with a goal than with a flowchart, and its reasons for handing over showed what to fix
- **Track:** status: current | by: Anthropic (Carl Johnson) | from: anthropic | published: 2026-09-30 | checked: 2026-12-28 | shelf: 120d | about: managed-agents, prompting, agents, customer-service, business
- **What it says:** Telling the agent its goal (understand the customer, see whether they qualify, recommend the best plan) worked better than listing every rule, and shorter prompts worked best. Each time it passed someone to a person, it said why. Early on, most reasons were things customers couldn't yet do for themselves in Anthropic's products, so those reasons shaped changes to the buying process, not only to the agent. The share of conversations needing a person to help close the deal fell by about half.
- **Source:** How Anthropic's sales team rebuilt inbound with Claude Managed Agents, https://claude.com/resources/articles/how-anthropics-sales-team-rebuilt-inbound-with-claude-managed-agents, "What we learned building the buying agent".
- **Kind:** reported. Anthropic on its own use of its own product; no test details, and customers chose whether to use the agent.
- **Current?** Fits G8 if read together: goals for judgment, code for what must never fail (helper's inference).
- **Find on page:** "has fallen by about half"

#### L9. ABC Legal lets an agent act alone only once it matches people on that task, and turns Slack reactions into proposed prompt changes
- **Track:** status: current | by: ABC Legal (Brandon Fuller), published by Anthropic | from: outside | published: 2026-08-17 | checked: 2026-12-28 | shelf: 120d | about: agents, managed-agents, evals, oversight, business
- **What it says:** Most of its agents start by recommending, and a person accepts or rejects. Those answers become a labelled record of good and bad calls. An agent acts alone once it does as well as people on that task or better, and it is still measured afterwards. For agents whose work people grade, a second agent collects replies and emoji hourly or daily, and a third drafts a weekly change to the prompt or settings, which a person reviews. Most of the 50 or more agents do one job that nobody grades, so they skip this loop.
- **Source:** How ABC Legal turned every employee into a builder with Claude Managed Agents, https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents. Read in full.
- **Kind:** reported. A customer story published by the seller. It claims up to about 50% lower cost for the human tasks some agents cover, with no method, and does not say how much the feedback loop improved anything.
- **Current?** Yes; the pattern does not depend on a model. It joins L1's trial beside people with L7's edits from comments.
- **Find on page:** "It drafts only. A human reviews and merges" ; "as good as or better than the humans on that specific task"

### M. The human side: what the people using it see and do (added 28 December 2026)

*Unlike the rest of this file, this section is almost all outside research: how people react to an AI product's answers, waits, approval requests and refusals.*

#### M1. Microsoft's 18 guidelines for AI products were checked for being relevant and clear, not for making users do better
- **Track:** status: current | by: Microsoft (Saleema Amershi, Eric Horvitz and others) | from: expert | published: 2019 | checked: 2026-12-28 | shelf: 365d | about: design, microsoft
- **What it says:** The guidelines cover four moments. At the start, say what the system can do and how often it may be wrong. In use, time what you show and fit it to the task. When it is wrong, make the AI easy to call up, dismiss and correct, have it ask or do less when unsure, and let people see why it acted. Over time, remember, change cautiously, take feedback, give overall controls and announce changes. They were boiled down from over 150 recommendations. Then 49 design practitioners looked for places where 20 existing products followed or broke them. That shows people can recognize and use them, not that following them gives better results.
- **Source:** Guidelines for Human-AI Interaction (CHI 2019), https://www.microsoft.com/en-us/research/wp-content/uploads/2019/01/Guidelines-for-Human-AI-Interaction-camera-ready.pdf, table 1 and phases 1 to 3. Read in part.
- **Kind:** measured for relevance and clarity, otherwise expert opinion. The testers were recruited through mailing lists at one large software company.
- **Current?** Microsoft still offers them as a checklist. They were written before chat assistants and agents.
- **Find on page:** "49 design practitioners who tested the guidelines"

#### M2. Apple's advice for generative features: say what is really happening, make results easy to fix or undo, and ask before a significant action
- **Track:** status: current | by: Apple | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: design, apple
- **What it says:** Say where AI is used, and never let people think a human wrote or is saying something when it is AI. Put controls such as Edit, Undo, Retry or Adjust near generated content, and show that a correction took effect. Replace a vague "Processing…" with what is actually happening. If something fails, say what happened in plain words and offer a next step. If a request is blocked, help the person ask better. Don't automate destructive actions such as deleting photos, or ones that are hard to undo such as buying. Offer a way to do without the AI where possible.
- **Source:** Human Interface Guidelines, Generative AI, https://developer.apple.com/tutorials/data/design/human-interface-guidelines/generative-ai.json (the data behind the web page). Best practices, Transparency, Inputs and Outputs read.
- **Kind:** opinion. A platform maker's rules; these sections cite no studies.
- **Current?** Last changed 8 June 2026, when the advice on refining results and on feedback during a wait was added.
- **Find on page:** "Specific feedback reduces uncertainty and makes waiting feel purposeful"

#### M3. Google's guidebook says showing a confidence score can mislead, so test whether to show one at all
- **Track:** status: current | by: Google (People + AI Research) | from: outside | published: undated | checked: 2026-12-28 | shelf: 365d | about: design, google, accuracy
- **What it says:** The goal is for people to trust the system in some situations and double-check it in others, not to trust it as much as possible. Show confidence only if testing shows it helps people decide. A misleadingly high number can make them accept a wrong result, and fine differences (85.8% or 87%?) confuse. Bare percentages are the risky form. Alternatives are High, Medium and Low with a stated action for each, or several possible answers. When the system fails, make it easy for the person to take over.
- **Source:** People + AI Guidebook (v2), Explainability + Trust, https://pair.withgoogle.com/guidebook-v2/chapter/explainability-trust/, and Errors + Graceful Failure, https://pair.withgoogle.com/guidebook-v2/chapter/errors-failing/. Read in part.
- **Kind:** opinion. Practitioner guidance, with examples from apps that classify or recommend, not chat assistants.
- **Current?** Fits newer tests in which how doubt was shown changed what people did (M6, M8, M9). The guidebook's current front page could not be read, so a newer edition may differ.
- **Find on page:** "Numeric confidence indicators are risky"; "Provide paths forward from failure"

#### M4. Citations raised people's trust in answers even when the links were random, and few people checked them
- **Track:** status: current | by: University of Notre Dame and Deloitte (Yifan Ding, Tim Weninger and others) | from: expert | published: 2025-01-02 | checked: 2026-12-28 | shelf: 365d | about: design, citations
- **What it says:** 303 people put their own questions to a system built on ChatGPT and saw no citations, one or five. Some citations were real search results; others were taken at random from other people's questions. Answers with citations were rated more trustworthy. Random ones scored lower than relevant ones. Five did no better than one. People checked a citation on 9.77% of the answers that had any, and rated the answers they checked as less trustworthy. "Checked" meant hovering over the number to see the web address.
- **Source:** Citations and Trust in LLM Generated Responses, https://arxiv.org/pdf/2501.01303. Methods and results read.
- **Kind:** measured. It asks how much people trust an answer, not whether they decide well. Answers were cut to three sentences; data from March 2024. People chose whether to check, so checking may not be what lowered trust.
- **Current?** A larger study found the same with wrong and invented links (`Accuracy, invention and sources.md`, 51). In a third, showing real sources did reduce agreement with wrong answers (same file, 50).
- **Find on page:** "held true even when the citations were random"; "Of these, only 193 (9.77%)"

#### M5. Nielsen Norman Group: put each source next to its claim, and don't present step-by-step reasoning as how the answer was really reached
- **Track:** status: current | by: Nielsen Norman Group (Megan Chan) | from: outside | published: 2025-12-12 | checked: 2026-12-28 | shelf: 120d | about: design, citations, reasoning
- **What it says:** The group, which researches and teaches usability, says its own studies show people rarely click citations. One participant said they could always click the source, and never did. Its advice: place a source beside the exact claim, link to the passage, and name the source instead of writing "Source". Put a short, plain warning near the input box that says what to do. Shown reasoning is often a story made up afterwards, so don't use it to suggest certainty. Avoid wording that makes the AI sound human.
- **Source:** Explainable AI in Chat Interfaces, https://www.nngroup.com/articles/explainable-ai/. Read in full.
- **Kind:** opinion. The observation about clicking comes without numbers.
- **Current?** M4 agrees that few people check. Two later points need care: a standard warning made no clear difference in one test (M9), and "I'm not sure" in the first person helped in another (M6).
- **Find on page:** "people rarely click citation links"; "Place sources directly next to the specific claim"

#### M6. "I'm not sure, but…" made people agree with a half-wrong AI less and get more answers right; the impersonal version had no clear effect
- **Track:** status: current | by: Princeton and Microsoft (Sunnie S. Y. Kim, Q. Vera Liao, Jennifer Wortman Vaughan and others) | from: expert | published: 2024-05-01 | checked: 2026-12-28 | shelf: 365d | about: design, accuracy
- **What it says:** 404 people answered medical questions, most with a made-up AI search engine that was right half the time. When half its answers opened with doubt in the first person, agreement with it fell from 80.9% to 74.8% and people's accuracy rose from 63.9% to 72.8%. "It's not clear, but…" moved both the same way by less, and not significantly. People given no AI, most of whom searched the web, got 74.2%. Those who saw the first-person doubt were also less keen to use the system.
- **Source:** "I'm Not Sure, But...", https://arxiv.org/pdf/2405.00623, sections 3 to 5 and table 1. Read in part.
- **Kind:** measured. The plan was registered in advance. The researchers added the doubt to a set half of the answers; it did not come from a model's own confidence.
- **Current?** A result about wording. Whether a model is unsure about the right answers is a separate problem. No repeat was found.
- **Find on page:** "these effects are weaker and"; "80.9% Control vs. 58.4% No-AI"

#### M7. Longer explanations made people more confident in an answer without helping them tell right from wrong
- **Track:** status: current | by: University of California, Irvine (Mark Steyvers, Padhraic Smyth and others) | from: expert | published: 2024-01-24 | checked: 2026-12-28 | shelf: 365d | about: design, accuracy, hallucination
- **What it says:** 301 people judged from a model's explanation how likely its answer was to be right. On a scale where 0.5 is guessing and 1 is perfect, the models' internal confidence scored about 0.75 to 0.78 at telling right answers from wrong. People reading the models' ordinary explanations scored about 0.59 to 0.60, and tended to think the answers more accurate than they were. In a second set of tests, longer explanations raised people's confidence but did not help them tell right from wrong. When the researchers picked out the cases where the wording of doubt matched the model's confidence, both gaps shrank.
- **Source:** What Large Language Models Know and What People Think They Know, https://arxiv.org/pdf/2401.13835, sections 2 and 3. Read in part.
- **Kind:** measured. Multiple-choice and short-answer questions with GPT-3.5, PaLM 2 and GPT-4o. The last result was worked out from existing answers, not tested on new people.
- **Current?** The models are old, but the finding is about how people read, so it probably still holds.
- **Find on page:** "longer explanations"; "users tend to overestimate the accuracy"

#### M8. Marking the code a model was least sure of did not help programmers; marking what they would probably need to change did a little
- **Track:** status: partly | by: Microsoft and others (Helena Vasconcelos, Gagan Bansal, Q. Vera Liao and others) | from: expert | published: 2023-02-14 | checked: 2026-12-28 | shelf: 365d | about: design, coding-agents
- **What it says:** 30 programmers finished code with no highlights, with the model's least likely words highlighted, or with highlights from a second model that predicted what a person would edit. The first kind of highlight gave no benefit over none. With the second kind, people finished in 89.9% of the time the first kind took and made more targeted edits. Its speed gain over no highlights fell just short of significance. Accuracy did not differ significantly.
- **Source:** Generation Probabilities Are Not Enough, https://arxiv.org/html/2302.07248v3, section 5. Read in part.
- **Kind:** measured. A small study, with its plan registered in advance.
- **Current?** Tested on 2023-style code completion, not on agents, and no repeat was found. The lesson to carry over is to point at what the person should check, not at what the model found unlikely (this file's reading).
- **Find on page:** "does not provide any benefit over the baseline"

#### M9. Stating an error rate made people agree with an AI less, right or wrong, so their decisions got no better
- **Track:** status: current | by: New York University (Katherine Zellner, Oded Nov) | from: expert | published: 2026-12-04 | checked: 2026-12-28 | shelf: 365d | about: design, accuracy, bias
- **What it says:** 266 people judged maintenance cases with a scripted AI that was right 75% of the time and leaned toward unnecessary repairs. They went along with 41% of its wrong advice when told it was wrong in about 1 case in 4, 51% with "can make mistakes", and 62% with no warning. The number also made them reject more correct advice, so accuracy was about the same in every group (72.5% to 75.3%). The authors say the usual general wording did not differ significantly from no warning.
- **Source:** "This AI Can Make Mistakes", https://arxiv.org/pdf/2612.07938, sections 1, 4 and 5. Read in part.
- **Kind:** measured. A preprint with one task, in which people had no way to check the advice. The authors suggest warnings may work better where people can check, but nobody has tested that directly.
- **Current?** Published this month and not yet repeated. The paper cites two earlier studies in which general warnings did help on some tasks.
- **Find on page:** "decision accuracy did not differ across conditions"

#### M10. The old limits for waiting: 0.1 second feels instant, 1 second keeps the train of thought, 10 seconds is about as long as attention holds
- **Track:** status: current | by: Nielsen Norman Group (Jakob Nielsen) | from: expert | published: 1993-01-01 | checked: 2026-12-28 | shelf: never | about: design
- **What it says:** Past 1 second, show that the system is working. Past about 10 seconds people want to do something else, so show how far along it is and give a clear way to stop it. If the total is unknown, show what has been done so far, such as the name of each source as it is searched. After a wait that long, expect people to need a moment to pick up where they were.
- **Source:** Response Times: The 3 Important Limits, https://www.nngroup.com/articles/response-times-3-important-limits/ (a 1993 book excerpt with a 2014 update). Read in full.
- **Kind:** opinion. Rules of thumb that go back to research from 1968.
- **Current?** Still widely used. With AI answers, faster is not always rated better (M12).
- **Find on page:** "10 seconds is about the limit for keeping the user's attention"

#### M11. Announcing planned steps and partial results while an agent worked made it seem faster and more trustworthy than silence
- **Track:** status: current | by: BMW Group, Augsburg University and LMU Munich (Johannes Kirmayr and others) | from: expert | published: 2026-02-17 | checked: 2026-12-28 | shelf: 365d | about: design, agents, speech
- **What it says:** 45 people used a voice assistant with a screen in a mock-up car, sometimes while driving in a simulator. Compared with silence until the final answer, updates made it seem much faster. They improved the overall experience moderately, raised trust a little and lowered mental load a little. In interviews people wanted a lot of detail at first, less once the system had proved reliable, and more again when a task was new, unclear or high-stakes.
- **Source:** What Are You Doing? (CHI 2026), https://arxiv.org/html/2602.15569, introduction and section 5.1. Read in part.
- **Kind:** measured. A small lab study by a carmaker, with people recruited from an automotive company. It measures impressions, not whether the trust was deserved.
- **Current?** Recent. Not tested outside the car.
- **Find on page:** "intermediate feedback significantly improved perceived speed, trust, and user experience"

#### M12. Answers that started after 2 seconds were rated slightly less thoughtful than answers that started after 9 or 20
- **Track:** status: current | by: New York University and National University of Singapore (Felicia Fang-Yi Tan, Oded Nov and others) | from: expert | published: 2026-02-09 | checked: 2026-12-28 | shelf: 365d | about: design, inference
- **What it says:** 240 people did writing or advice tasks with GPT-4o, and each person's answers were always held back 2, 9 or 20 seconds. The same model wrote them all. Thoughtfulness was rated 5.76 out of 7 at 2 seconds, 6.09 at 9 and 6.11 at 20. Usefulness was also higher at 9 seconds than at 2. The delay made no significant difference to how people worked. At 20 seconds some lost patience or wondered whether it had broken.
- **Source:** The Impact of Response Latency and Task Type on Human-LLM Interaction and Perception (CHI 2026), https://arxiv.org/html/2604.06183, sections 1, 4 and 5. Read in part.
- **Kind:** measured. One model and paid online participants who already used AI assistants; the differences are small.
- **Current?** Recent. The authors suggest some tools might slow answers on purpose. This file wouldn't: the gain is only in how the answer looks.
- **Find on page:** "rated as less thoughtful and useful than longer waits"

#### M13. A wait with no timer felt longer than one with a countdown, but the countdown frustrated people more than a count of time elapsed
- **Track:** status: current | by: New York University (Felicia Fang-Yi Tan, Oded Nov) | from: expert | published: 2026-02-04 | checked: 2026-12-28 | shelf: 365d | about: design
- **What it says:** 425 people were made to wait 10, 30 or 60 seconds in the middle of a visual puzzle task. Those with no timer felt the wait was longer than those with a countdown did, and some wondered whether the page still worked. The countdown was rated more frustrating and less pleasant than a count of seconds elapsed. None of it changed how well people did afterwards.
- **Source:** Counting the Wait (CHI 2026), https://arxiv.org/html/2602.04138, abstract and results. Read in part.
- **Kind:** measured. An artificial wait with a plain number on screen, not an AI product; the differences are small.
- **Current?** Recent. The paper says earlier studies found countdowns more reassuring, so this isn't settled.
- **Find on page:** "Remaining-Time feedback increased frustration relative to Elapsed-Time feedback"

#### M14. Amelia Wattenberger's case against chat: an empty text box doesn't show what it can do, and changes between versions are hard to see
- **Track:** status: current | by: Amelia Wattenberger | from: expert | published: 2023-04-26 | checked: 2026-12-28 | shelf: 365d | about: design
- **What it says:** A chat box gives no clue what to ask, so every user has to learn prompting alone. Comparing two versions of a text means scrolling back and forth, with no working copy. She would build the context into controls, such as sliders for how experienced the reader is, and let people choose when to switch between making and judging. Her wider worry is a middle zone where the person must still decide but no longer controls the result.
- **Source:** Why Chatbots Are Not the Future, https://wattenberger.com/thoughts/boo-chatbots. Read in full.
- **Kind:** opinion. A designer who was building AI tools at the time.
- **Current?** The point about hidden abilities still applies to a bare chat box. The one about revising is weaker now that apps offer editable documents (`The Claude app - surfaces, models and settings.md`, A8).
- **Find on page:** "Text inputs have no affordances"

#### M15. Geoffrey Litt: besides an assistant you talk to, consider a display that helps you notice more yourself
- **Track:** status: current | by: Geoffrey Litt | from: expert | published: 2025-07-27 | checked: 2026-12-28 | shelf: 365d | about: design, coding-agents
- **What it says:** Spellcheck's red underline helps without any conversation, like the display that puts flight data in a pilot's view. Instead of asking AI to fix a bug, Litt had it build a view showing how his program ran, and sometimes found that more powerful because his own understanding grew. His tentative rule: hand routine, predictable work to an assistant, and give experts better instruments when aiming for outstanding results. He says neither is better everywhere.
- **Source:** Enough AI copilots! We need AI HUDs, https://www.geoffreylitt.com/2025/07/27/enough-ai-copilots-we-need-ai-huds. Read in full.
- **Kind:** opinion. From his own use; not tested.
- **Current?** A design idea that doesn't depend on a model.
- **Find on page:** "consider non-copilot form factors"

#### M16. People often preferred a small custom-built interface to a text answer, but by much less on their own questions
- **Track:** status: partly | by: Stanford and Georgia Tech (Jiaqi Chen, Diyi Yang and others) | from: expert | published: 2025-08-26 | checked: 2026-12-28 | shelf: 365d | about: design, artifacts
- **What it says:** The system answered each question by building a small web page. On the researchers' questions, judges preferred it to a text answer from the same model (Claude 3.7) 84% of the time, and to GPT-4o's text 69% of the time. When 76 people brought their own typical questions, it won 51% and lost 41%. It did best on data analysis and business strategy. Text held up for simple how-to questions.
- **Source:** Generative Interfaces for Language Models, https://arxiv.org/pdf/2508.19227 (version of 1 May 2026), section 4 and Limitations. Read in part.
- **Kind:** measured. A preprint by the system's own makers. It measures preference, not whether people got more done. Building a page could take several minutes.
- **Current?** Shown only with 2024 and 2025 models. No test of task success or time was found.
- **Find on page:** "resulting in an 84.0% win rate over ConvUI"; "50.8% win"

#### M17. About a third of surveyed developers say they skim an agent's permission requests, and a third say they have grown less careful
- **Track:** status: current | by: Chalmers University, University of Melbourne and Eindhoven University (Larissa Salerno and others) | from: expert | published: 2026-10-05 | checked: 2026-12-28 | shelf: 365d | about: permissions, oversight, coding-agents
- **What it says:** The authors interviewed 18 people who use agents, then surveyed others; 107 answered the permission questions. 47.7% say they read requests carefully, 33.6% skim, 20.6% approve by default (people could pick more than one) and 33.6% have become less careful. 76.6% look harder at requests to write, delete or gain more access. The authors advise showing whether an action can be undone, not reading repeated approvals as a lasting preference, and letting people say "not this approach" as well as "not this action", since an agent that is refused may look for another way.
- **Source:** Let the Agent Do It?, https://arxiv.org/pdf/2610.06047, sections 4.2 and 5. Read in part.
- **Kind:** measured, as self-report. A preprint; people were recruited through contacts and online communities, and the authors think the "less careful" share is too low.
- **Current?** Two months old. What people really do looks worse: `Hooks, permissions and hard rules.md`, 42.
- **Find on page:** "distinguish rejecting a single action from rejecting an entire approach"

#### M18. People approved fewer harmful actions when the request showed what led up to it and what it would cause, not only the next step
- **Track:** status: current | by: S M Asif Hossain, Ruksat Khan Shayoni, Md Kishor Morol, M F Mridha | from: expert | published: 2026-11-21 | checked: 2026-12-28 | shelf: 365d | about: oversight, agents, permissions, prompt-injection
- **What it says:** 80 people each judged 12 requests, half of them harmful. An ordinary prompt got 55.0% of the harmful ones approved; adding the exact details, 43.3%; adding the user's original instructions and a log of earlier steps, 32.5%; and presenting the same facts as "what you asked for" and "what this would do", 24.2%. The last step might be chance. More information cost time (a median of 16 seconds became 33) and slightly fewer proper requests were approved (91.7% became 85.8%). No screen helped much when the harm ran through several linked steps.
- **Source:** When a Permitted Action Completes a Forbidden Workflow, https://arxiv.org/pdf/2611.28454, sections 5, 6 and 9. Read in part.
- **Kind:** measured. A preprint testing the authors' own design, with 20 unpaid volunteers per version and an analysis not planned in advance. In real use harmful requests are rare, which makes people less alert.
- **Current?** A month old and not repeated.
- **Find on page:** "from 66 of 120 (55.0%) with a conventional prompt"

#### M19. In a small Microsoft test, people liked editing an agent's plan first and wanted more choices than approve or deny
- **Track:** status: current | by: Microsoft Research | from: expert | published: 2025-07-30 | checked: 2026-12-28 | shelf: 365d | about: agents, oversight, design, microsoft
- **What it says:** 12 people used a web agent that shows a plan they can edit and asks before risky actions. Most edited the plan, usually to add their own preferences. Some backed approval for payments, but half found it needless for adding to a cart. Four asked for a third option besides yes and no, and four wanted to change an earlier step and run again from there. Three accepted results although they doubted how the agent got them. Slowness was the main complaint.
- **Source:** Magentic-UI, https://arxiv.org/html/2507.22358, section 7.4. Read in part.
- **Kind:** measured, through interviews and watching. A company studying its own prototype for an hour with 12 people new to it.
- **Current?** The agent (GPT-4o) is dated; the wishes are about the design. M20 tests this kind of oversight against others.
- **Find on page:** "a third option when action guards appeared"

#### M20. Having an agent plan first cut the number of bad actions, but people stopped only one in five of those that still came up
- **Track:** status: current | by: Johns Hopkins, Notre Dame, Northeastern and others (Chaoran Chen, Toby Jia-Jun Li and others) | from: expert | published: 2026-04-06 | checked: 2026-12-28 | shelf: 365d | about: oversight, permissions, agents, computer-use, prompt-injection
- **What it says:** 48 people supervised a web agent through 192 tasks, each with a planted privacy leak, injected instruction or manipulative page. With a plan shown first, the bad action was reached in 58% of sessions, against 85% with approvals alone (for every step, or only for risky ones). The authors credit the agent having a plan more than people's edits to it. Of 138 bad actions reached, people blocked 29. They tended to check whether the agent was following the task, not whether the action was safe. Some prompts came after the risky text had already been entered, and approved plans left out safeguards nobody had listed.
- **Source:** Comparing Human Oversight Strategies for Computer-Use Agents, https://arxiv.org/abs/2604.04918 and https://arxiv.org/pdf/2604.04918 (version of 22 December 2026), abstract, introduction and conclusion. Read in part.
- **Kind:** measured. A preprint on researcher-built websites; one of the four designs is the authors' own. Whether any design helps people step in better was inconclusive.
- **Current?** Revised six days ago.
- **Find on page:** "58% of sessions with plan-based oversight versus 85%"; "users blocked only 29 of the 138"

#### M21. When a request can't be fully met, people minded a partial, safe answer far less than a flat refusal
- **Track:** status: current | by: Carnegie Mellon and Allen Institute for AI (Mingqian Zheng, Maarten Sap and others) | from: expert | published: 2025-05-30 | checked: 2026-12-28 | shelf: 365d | about: design
- **What it says:** 480 people rated 3,840 replies of five kinds: flat refusal, refusal with a reason, change of subject, partial help and full help. Partial help means general information without the details someone could act on. People still liked it less than full help, but the drop was less than half that of a flat refusal. Giving a reason or changing the subject fell in between. How the reply was handled mattered far more than whether the person was told to imagine a harmless or a harmful motive. The nine models tested rarely gave partial help.
- **Source:** Let Them Down Easy! (Findings of EMNLP 2025), https://arxiv.org/pdf/2506.00195, sections 4, 5 and 8. Read in part.
- **Kind:** measured. Prepared one-turn replies, and U.S. online participants playing a role. It measures how people feel, not whether partial help is safe for a given request.
- **Current?** The preference is about people. The models tested, such as GPT-4o and Claude 3.7, are old, and how today's models refuse has changed.
- **Find on page:** "users have either benign or malicious motivations"; "PART is the least frequently"

#### M22. In Chatbot Arena votes, refusing on ethical grounds cost a model more than saying it wasn't able to, and longer refusals cost less
- **Track:** status: partly | by: Hankuk University of Foreign Studies (Stefan Pasch) | from: expert | published: 2025-01-04 | checked: 2026-12-28 | shelf: 365d | about: design, leaderboards
- **What it says:** In nearly 50,000 pairs of answers, ethical refusals won 8% of the time, "I'm not able to" refusals 16% and ordinary answers 36% (the rest were losses or ties). Ethical refusals did somewhat better when they were longer or closer to what was asked, and when the request was plainly sensitive (11% against 7%). 70% of them answered requests that a standard filter did not flag at all.
- **Source:** LLM Content Moderation and User Satisfaction, https://arxiv.org/pdf/2501.03266, section 4. Read in part.
- **Kind:** measured. A preprint by one author; a trained classifier decided what counted as a refusal. These are patterns in votes, not an experiment, and arena voters aren't typical users.
- **Current?** The models are old and today's refuse differently. The direction agrees with M21.
- **Find on page:** "their win rate drops to 8%, compared to 36%"

#### M23. An "AI was used here" label doesn't always lower trust: it depends on the content and on how much a human touch was expected
- **Track:** status: current | by: Nielsen Norman Group (Taylor Dykes) | from: outside | published: 2026-09-25 | checked: 2026-12-28 | shelf: 365d | about: design, public-opinion
- **What it says:** This article on labelling text found no single reaction across the research. A review of 47 news studies found no consistent effect, though only 10 of them isolated the label itself. In a game with real money, marking a message as AI-assisted changed neither the money sent nor the trust rating. Penalties were likelier where people expect sincerity, creativity or judgment, such as personal messages. People also say they want labels and then mark down what carries one. Its advice is still to disclose, since being exposed by someone else is worse.
- **Source:** When Should You Disclose AI Use?, https://www.nngroup.com/articles/disclose-ai-paced/. Read in full; the studies it cites were not.
- **Kind:** reported. A practitioner's review. It is about content made with AI, not a chatbot saying it is one.
- **Current?** Recent. The experiments showing a penalty are in `Creative work, media and games.md`, B3. Some labels are required by law whatever their effect (`EU and worldwide AI rules.md`, A3).
- **Find on page:** "one consistent audience reaction to AI disclosure"

## Changes since the 31 October research

- **Fable 5.2 is out.** No release date was found. The 9 November model-choice post counts it among four generally available models, and the models overview now lists Claude Fable 5.2 (`claude-fable-5-2`) beside Opus 5.5, Sonnet 5.5 and Haiku 5.5, for "demanding reasoning and long-horizon agentic work". The overview still recommends Opus 5.5 for most workloads. No "Prompting Claude Fable 5.2" page was linked from the overview on 9 November 2026. (Models overview; C4)
- **New pages since 31 October relevant to system design:** The components of agent memory (6 November 2026, E1); Which Claude model should you build with? (9 November, C4, I2); Safely scaling multi-agent teams with Claude Fable 5.2 (9 November, C5). Make long-running agents faster with message threads (2 November 2026; read after the check, added to I2).
- **Not new, but not in the 31 October files:** Building effective agents (A1, B1 to B3), the Academy tutorial on one request vs workflow vs agent (A2), the API course's agent lessons (A3, A4, D1, F1), the AI-native SDLC playbook (C6, D2, E3, G8, I3), the Introduction to subagents lesson (C2), the Trust it lesson (D4), the containment post (G1), the SDK security guide (G2), Managed Agents risks, permissions, multiagent, outcomes and agent setup docs (C3, D3, E5, G3, G4), the Zero Trust guide (G5), Trustworthy agents in practice (G6), the human-agent teams course (G7), and the agent automations post (E2, H3).
- **Building effective agents** now opens with a note that much of the tooling it describes has changed since December 2024, pointing to Managed Agents (metadata modified 9 October 2026).
- **Managed Agents multiagent** now uses the `multiagent_20261001` type, with helpers, dynamic "workflow runs" and an optional advisor; the older `coordinator` type is still documented. Delegation is one level deep, with up to 25 child threads (C3).
- The fold-subagents article (22 October 2026) shows no update since it was read on 31 October.
- **Building with the Claude API** is marked as retiring soon (seen 28 December 2026). Its lessons, used in A3, A4, B1, D1 and F1, could still be read that day. (https://academy.claude.com/courses/building-with-the-claude-api)

## Where sources disagree

- **Test-runner helpers.** The Academy subagents lesson says test-runner helpers hide the full output you need and did worst of all configurations in testing (C2). The 9 November model-choice post suggests giving small-model helpers work like test runs and log reading, where errors are cheap to spot (C4). They weigh different things: the lesson cares about losing detail for diagnosis, the post about cost. A helper that runs checks and returns the full failing output fits both. (helper's inference)
- **Specialist agents.** The Managed Agents multiagent page recommends "specialization": routing to agents with focused prompts and tools (C3). The Academy lesson says persona-only "expert" helpers add nothing (C2), and earlier pages say to split by context, not by kind of work (`Subagents.md`, finding 15). The difference seems to be whether the specialist has different tools, permissions or instructions (useful) or only a title (not useful). (helper's inference)
- **Fixed steps first, or one agent first.** The Academy tutorial and API course say start with one request, then a workflow, and use an agent only when needed (A2, A3). Anthropic's patterns article says a single agent loop is often the right start, with fixed steps added only where they measurably help (B5). The fold article and the shopping-agent guide report a single agent with skills beating both one-prompt designs and multi-agent designs in company deployments (C1, C7). The tutorial seems to be about product features with fixed inputs, the fold article about agents that already need many skills; both say decide by measuring. (helper's inference)
- **Human checkpoints.** Building effective agents describes agents pausing for human feedback at checkpoints, and values meaningful human oversight (B2), and the Zero Trust guide wants human approval for high-risk actions (G5). The containment post found people approve about 93% of prompts and tire of them (G1), and the SDLC course moves approvals out of the build to the release gates (G8). Read together: few, well-placed checkpoints with a clear description of what will happen, not approval of every step. (helper's inference)
- **Is an extra reviewer worth it?** Anthropic's data team gained 6% accuracy from a skeptical review of each final answer (D6). Its 8 December harness article found that a reviewer on every action added about 89% to the cost of a toy support-desk test with no gain in accuracy (`Designing AI systems (December 2026).md`, finding 3). One checks the finished answer, the other every step, which fits checking once at the end. (helper's inference)
- **Which model should lead a team.** Anthropic's advice is to use Fable 5.2 for leading other agents (`Model choice for writing (November 2026).md`, M7). In its own test on one large job, Fable 5.2 leading cost 19% more than Opus 5.5 leading and scored about the same (C11). Neither has been tested against Opus 5.6.
- **Whose access a shared agent uses.** Anthropic's Slack data agent uses its own account, so everyone in the channel gets the same reach (G10). Asana caps the agent at the access of the person who triggers it (G7a). Both are choices about design, not test results.
- **Who writes the memory.** The memory research found strong models did well judging for themselves what to save (E1). The shopping-agent guide says a separate note-taker does better in live chats (E6). The settings differ: long tasks in one, quick customer chats in the other.
- **How far to trust a plan the person has approved.** Anthropic describes plan review as moving oversight from single steps to the overall strategy (G6). An outside test found that planning first did cut bad actions, but mostly because the agent then had a plan, not because people's edits caught problems; approved plans also left out safeguards (M20). So plan review helps, and hard-to-undo steps still need their own check. (helper's inference)
- **Should an AI say "I'm not sure"?** Nielsen Norman Group advises against wording that sounds human (M5). One experiment found that first-person doubt helped people more clearly than impersonal doubt (M6). In another, "I" or "this AI" made no difference to how often people followed bad advice (M9). M6 tested doubt attached to particular answers, M9 a standing warning on every answer, so the first is the closer guide for wording a single uncertain answer. (helper's inference)
- **Do citations help people?** They raise trust even when random (M4), yet real sources reduced agreement with wrong answers in another study (`Accuracy, invention and sources.md`, 50). One measured trust, the other decisions.
- **Showing the agent's steps.** Progress updates raised trust in a car assistant (M11), while Nielsen Norman Group warns that shown reasoning can win trust it hasn't earned (M5). They fit if you show what the agent is doing and has found, and don't present it as proof that the answer is right. (helper's inference)
- **Is faster always better?** The old rule is to answer as fast as possible (M10). In one test, 2-second answers were rated slightly less thoughtful than slower ones, and its authors suggest some tools could slow down on purpose (M12). The ratings moved, not the answers.
- **Does an AI label cost trust?** Thirteen experiments found it does (`Creative work, media and games.md`, B3); a wider review of others' studies found no consistent effect (M23). Both say being found out is worse, relying on the same single experiment.
- **Zero Trust tier names.** The guide's PDF names the tiers Foundation, Enterprise and Advanced; the companion article names them Foundation, Advanced and Optimized (G5).
- **Verifying with helpers.** The SDLC feedback-loop lesson and the Trust it lesson recommend a fresh-context verifier at the end (D2, D4). The Opus 5 prompting page's sample line tells Claude not to use helpers to double-check its own work (`Subagents.md`, finding 18). That disagreement is already recorded in `Subagents.md`; the new Academy lessons side with the verifier, and so does Anthropic's December post on Opus 5.6 (`Subagents.md`, finding 48). (helper's inference)

## What first-party sources don't cover

- **Personal, school or non-coding project systems.** No Anthropic page found on designing a multi-step Claude system for an individual's schoolwork, writing or personal projects. Section J is inference. Searches: Academy "agent security prompt injection permissions human in the loop", "when to keep a human in the loop review agent work trust autonomy", "one request, a workflow, or an agent"; web searches on claude.com and anthropic.com for agent design guidance.
- **Systems built inside the Claude app or Cowork without code.** The design material assumes the API, Claude Code or Managed Agents (hooks, permission policies, rubrics, budgets). How to get the same effects in the app with a linked folder is not described, beyond Cowork's folder modes (G1) and per-tool connector settings (G6).
- **Rubric-writing tips for outcomes.** Filled since: on 9 November the Define outcomes page had a heading for tips and only an example under it (D3); by 28 December it had advice (D5).
- **The Zero Trust guide's main web page.** The fetch tool saw only the introduction of https://claude.com/resources/guides/zero-trust-for-ai-agents. Two chapters and the PDF were read instead, and the implementation chapter on 28 December (G12); the chapter "Defensive operations at the speed of autonomous threats" was not read.
- **"Building secure agents for knowledge work."** Found only as a 33-minute video listed on https://claude.com/resources/videos (Katelyn Lesse with Dan Shipper and Willie William of Every, about the AI coworker they built). The listing gives no date and no written summary, so it adds no finding. A guessed claude.com page URL for it returned an error.
- **The Managed Agents Academy tutorial.** "What is Claude Managed Agents?" is mostly video; its page text is two sentences (used in H1).
- **When not to automate.** The agent automations post doesn't say when a task shouldn't be automated (H3); the Academy tutorial's three questions (A2) are the closest.
- **Subscription (app) costs.** Cost guidance (I2) is in API dollars; no page found translates it to app usage limits.

## What section M doesn't cover

Looked for on 28 December 2026 and not found, or not read:

- **Streaming.** No controlled study of showing text as it is written against waiting for the whole answer.
- **Undo.** Apple recommends it (M2), but no study was found of whether undo or checkpoints make people check an agent more or less carefully.
- **Error messages** in AI apps. No test found; M2 and M3 give advice only.
- **Chatbots that say they are AI.** M23 is about labelled content. Studies of how people treat a bot that says it is one were not read.
- **Explanations.** An explanation makes people agree more whether the AI is right or wrong; that finding is in `Accuracy, invention and sources.md`, 50. Designs that make people think first are in `Everyday use, thinking skills and dependence.md`, D3.

## Sources

*This list covers the 9 November research. Later findings name their source in full.*

- Building effective agents, https://www.anthropic.com/engineering/building-effective-agents. 19 December 2024, metadata modified 9 October 2026. Read 9 November 2026.
- One request, a workflow, or an agent (Academy tutorial), https://academy.claude.com/tutorials/one-request-a-workflow-or-an-agent. Undated. Read 9 November 2026.
- Agents and workflows (Building with the Claude API), https://academy.claude.com/courses/building-with-the-claude-api/agents-and-workflows. Undated. Read 9 November 2026 (during the check).
- Workflows vs agents (Building with the Claude API), https://academy.claude.com/courses/building-with-the-claude-api/workflows-vs-agents. Undated. Read 9 November 2026.
- Building with the Claude API (course outline), https://academy.claude.com/courses/building-with-the-claude-api. Undated. Read 9 November 2026.
- Chaining workflows, https://academy.claude.com/courses/building-with-the-claude-api/chaining-workflows. Undated. Read 9 November 2026.
- Agents and tools, https://academy.claude.com/courses/building-with-the-claude-api/agents-and-tools. Undated. Read 9 November 2026.
- Environment inspection, https://academy.claude.com/courses/building-with-the-claude-api/environment-inspection. Undated. Read 9 November 2026.
- The agent loop explained (Claude Platform 101), https://academy.claude.com/courses/claude-platform-101/the-agent-loop-explained. Undated. Seen in search excerpt only, 9 November 2026.
- What are managed agents? (Claude Platform 101), https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents. Undated. Read 9 November 2026.
- What is Claude Managed Agents? (Academy tutorial), https://academy.claude.com/tutorials/what-is-claude-managed-agents. Undated (page text only; mainly video). Read 9 November 2026.
- Using subagents effectively (Introduction to subagents), https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively. Undated. Read 9 November 2026.
- Trust it: Verifying unsupervised runs (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs. Undated. Read 9 November 2026.
- Building effective human-agent teams (beta), course outline, https://academy.claude.com/courses/building-effective-human-agent-teams. Undated. Read 9 November 2026.
- Agents you can coach: how Asana builds human-agent teams with Claude, https://claude.com/resources/articles/agents-you-can-coach-how-asana-builds-human-agent-teams-with-claude. Aleksandra Todorova and Kristen Swanson, 29 September 2026. Read 9 November 2026 (after the first check).
- What a strong human-agent team looks like, https://academy.claude.com/courses/building-effective-human-agent-teams/what-a-strong-team-looks-like. Undated. Read 9 November 2026.
- The AI-native SDLC playbook (course outline), https://academy.claude.com/courses/ai-native-sdlc-playbook. Undated. Read 9 November 2026.
- What changes and where to start, https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction. Undated. Read 9 November 2026.
- Capture as intent.md, https://academy.claude.com/courses/ai-native-sdlc-playbook/capture-intent. Undated. Read 9 November 2026.
- Claude Code plan mode as the default starting point, https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode. Undated. Read 9 November 2026.
- Skills as institutional knowledge, https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge. Undated. Read 9 November 2026.
- Parallel sessions and subagents, https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents. Undated. Read 9 November 2026.
- Give Claude a feedback loop, https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop. Undated. Read 9 November 2026.
- Continuous evals in CI, https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci. Undated. Read 9 November 2026.
- Hooks as approval gates, https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates. Undated. Read 9 November 2026.
- The AI-native SDLC playbook (article), https://claude.com/resources/articles/the-ai-native-sdlc-playbook. Louis Claxton, 21 August 2026. Read 9 November 2026.
- Building agents: When to fold subagents into your main agent loop, https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop. Diane Sarkis, 22 October 2026. Read 9 November 2026.
- claude.dev blog index, https://claude.dev/blog. Read 9 November 2026 (to find posts).
- Building effective agent automations, https://claude.dev/blog/building-effective-agent-automations/. Lance Martin and CJ Avilla, 8 October 2026. Read 9 November 2026.
- Safely scaling multi-agent teams with Claude Fable 5.2, https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/. Barry Zhang, Tianyi Peng, Elle Najt, Keller Scholl, Lance Martin; 9 November 2026. Read 9 November 2026.
- Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku, https://claude.dev/blog/which-claude-model-should-you-build-with/. Addy Osmani, 9 November 2026. Read 9 November 2026.
- Claude Managed Agents overview, https://platform.claude.com/docs/en/managed-agents/overview. Live doc. Read 9 November 2026.
- Agent setup, https://platform.claude.com/docs/en/managed-agents/agent-setup. Live doc. Read 9 November 2026.
- Multiagent orchestration, https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration. Live doc. Read 9 November 2026.
- Define outcomes, https://platform.claude.com/docs/en/managed-agents/define-outcomes. Live doc. Read 9 November 2026.
- Permission policies, https://platform.claude.com/docs/en/managed-agents/permission-policies. Live doc. Read 9 November 2026.
- Risks and boundaries, https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks. Live doc. Read 9 November 2026.
- Using agent memory, https://platform.claude.com/docs/en/managed-agents/memory. Live doc. Read 9 November 2026.
- Models overview, https://platform.claude.com/docs/en/about-claude/models/overview. Live doc. Read 9 November 2026.
- Securely deploying AI agents, https://code.claude.com/docs/en/agent-sdk/secure-deployment (redirected from https://platform.claude.com/docs/en/agent-sdk/secure-deployment). Live doc, undated. Read 9 November 2026.
- The evolution of agentic surfaces: building with Claude Managed Agents, https://claude.com/blog/building-with-claude-managed-agents. Gagan Bhat and Isabella He, 10 June 2026. Read 9 November 2026.
- Agent harness design: 3 patterns for harnessing Claude's intelligence, https://claude.com/blog/harnessing-claudes-intelligence. Lance Martin, 2 April 2026. Read 9 November 2026.
- The new rules of context engineering for Claude 5 generation models, https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models. Thariq Shihipar, 24 July 2026. Read 9 November 2026.
- Writing effective tools for agents — with agents, https://www.anthropic.com/engineering/writing-tools-for-agents. 11 September 2025, modified 13 October 2026. Read 9 November 2026.
- The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. Lance Martin, 6 November 2026. Read 9 November 2026.
- How we contain Claude across products, https://www.anthropic.com/engineering/how-we-contain-claude. Max McGuinness, Mikaela Grace, Jiri De Jonghe, Jake Eaton, Abel Ribbink; 25 May 2026. Read 9 November 2026.
- Trustworthy agents in practice, https://www.anthropic.com/research/trustworthy-agents. 9 April 2026. Read 9 November 2026.
- Engineering index, https://www.anthropic.com/engineering. Read 9 November 2026 (to find newer posts).
- Zero Trust for AI Agents (guide main page), https://claude.com/resources/guides/zero-trust-for-ai-agents. Undated (© 2026). Read 9 November 2026; only the introduction came through.
- The principles behind Zero Trust (guide chapter), https://claude.com/resources/guides/zero-trust-for-ai-agents/the-principles-behind-zero-trust. Undated. Read 9 November 2026.
- From principles to practice (guide chapter), https://claude.com/resources/guides/zero-trust-for-ai-agents/from-principles-to-practice. Undated. Read 9 November 2026.
- Zero Trust for AI Agents (PDF), https://assets.claude.com/4e89a59711a145138bd8edbe7539331abc14ac0b.pdf. Undated. Read 9 November 2026.
- Zero Trust for AI agents (article), https://claude.com/resources/articles/zero-trust-for-ai-agents. 27 May 2026. Read 9 November 2026.
- Guides index, https://claude.com/resources/guides. Read 9 November 2026 (to find guides).
- Videos index, https://claude.com/resources/videos. Read 9 November 2026 (listing for "Building secure agents for knowledge work"; no finding).
- claude.com blog index, https://claude.com/blog. Read 9 November 2026 (to find newer posts).
- Make long-running agents faster with message threads, https://claude.com/resources/articles/message-threads. 2 November 2026, no author listed. Read 9 November 2026 (during the check).
- Known but not re-read: When to use multi-agent systems (and when not to), https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them (23 January 2026), linked from the Managed Agents multiagent page; summarized in `Subagents.md`, finding 15.
