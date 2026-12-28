# AI research

Research on how Claude and other AI models work, and how to build, run and check systems with them. It is reference material, not rules. The newest findings are from 25 December 2026.

**Where to start**
- To understand the big picture: `How AI systems work.html`, a plain-English page.
- To build something: folder 3, then folder 5.
- To look something up: the table below.

## The files

| Folder | File | What it covers |
|---|---|---|
| **1 Models** | `Current models.md` | Each current Claude model: prompting, effort levels, known habits, choosing one. Opus 5.6 is section J |
| | `Model choice for writing (November 2026).md` | Fable, Opus and Sonnet compared on writing, reviewing and judging, mostly third-party tests |
| | `The Claude app - surfaces, models and settings.md` | Chat, Cowork, Code, Chrome and Office; limits, settings and built-in features |
| **2 Prompts, instructions and skills** | `Prompting.md` | Everyday and developer prompting, and where Anthropic's advice lives |
| | `Writing instructions for Claude.md` | Writing CLAUDE.md files, rules and helper prompts; length, emphasis, what to cut |
| | `Skills.md` | What skills are, how they load, writing and testing them |
| | `Feature map - skills, plugins, connectors, artifacts and scheduling.md` | What each feature does and when to use which |
| **3 Designing AI systems and agents** | `Designing AI systems and agents.md` | The how-to: workflows or agents, state, checks, security, permissions |
| | `Designing AI systems (December 2026).md` | The debate: who should design a system and how much structure new models need. Includes outside papers |
| | `Subagents.md` | Helpers: what they see, briefing them, cost, using them as reviewers |
| | `Hooks, permissions and hard rules.md` | Enforcing rules that must never be broken |
| **4 Files, memory and context** | `Files, memory and organization.md` | How CLAUDE.md, memory, progress files and large libraries work |
| | `Organizing files and knowledge.md` | What goes inside a project folder: names, sources, versions, decision logs |
| | `Projects, folders and workspaces.md` | The different kinds of "project" and which to use |
| | `Long chats and context.md` | Context rot, compaction, fresh chats, hand-offs |
| **5 Checking, judging and accuracy** | `Testing changes (evals).md` | Finding out if a change helped: test sets, noise, fair comparisons |
| | `Judging subjective work.md` | AI judges for work that is a matter of taste, and their biases |
| | `Accuracy, invention and sources.md` | Made-up details, misstated sources, and how to prevent them |
| | `Sycophancy and weighing advice.md` | Claude agreeing too easily, and getting candid answers |
| | `Gemini as outside reader.md` | Using Gemini for a second opinion |
| **6 Working with Claude day to day** | `AI Fluency.md` | Anthropic's framework for working well with AI |
| | `Delegating and preparing tasks.md` | Writing a brief, planning, steering, defining done |
| | `Working with the person.md` | When Claude should ask, report back or just proceed |
| | `Learning and schoolwork.md` | Using Claude to learn instead of doing the work for you |
| | `Privacy, data and safety.md` | Training settings, retention, prompt injection |
| **7 Writing and making things** | `Writing quality.md` | Getting strong prose; avoiding generic "AI" writing |
| | `Making things and creative work.md` | Slides, documents, designs, spreadsheets, diagrams |
| **8 Building software** | `Claude Code and coding projects.md` | Setting up and running a coding project |
| | `Building on the Claude Platform.md` | The API: models, tools, caching, evals, cost |
| **9 Earlier notes** | `Anthropic notes (30 October 2026).md` | The first notes; other files refer back to them |
| | `Re-check of the 30 October notes.md` | Each of those points checked against its page a day later |

File names are unique, so files refer to each other by name alone.

## The main findings

Each points to its file. Read the finding and its source there before acting on it.

**Designing a system**
- Start simple: one request, then a workflow, then an agent. Move up only when a test on real examples shows the simpler option falls short. (`Designing AI systems and agents.md`, A1 to A3)
- Newer models need fewer steps spelled out. Anthropic cut Claude Code's own system prompt by over 80% with no measurable loss on its coding tests. (`Writing instructions for Claude.md`, 16 and 29)
- Give the goal, the reason and what counts as done. Prescribe steps only where order or completeness matters. (`Writing instructions for Claude.md`, 29)
- Limit what the AI can reach first, and save approval prompts for the few risky steps. People approved about 93% of prompts. (`Designing AI systems and agents.md`, section G)

**Instructions and files**
- CLAUDE.md is guidance, not enforcement. A rule that must never break belongs in a hook, a permission or a setting. (`Hooks, permissions and hard rules.md`)
- Keep instruction files short and prune them. Capitals and "MUST" mostly make Claude over-apply a rule. (`Writing instructions for Claude.md`; `Organizing files and knowledge.md`, section C)
- One project per stream of work, in the smallest folder that holds everything the task needs. (`Projects, folders and workspaces.md`, H1; `Organizing files and knowledge.md`, H1)

**Checking**
- AI judges are lenient and noisy, and they favor their own family's work. Ask for evidence, swap the order, hide who made what, and check the judge against people. (`Judging subjective work.md`)
- About 10 cases run once can show only large differences. Change one thing at a time and don't adopt a gain that is within the noise. (`Testing changes (evals).md`)
- Common slips are guesses stated as fact and misdescribed sources, more than invented citations. (`Accuracy, invention and sources.md`)
- People take on an AI's lean without noticing: 86% of the time in one Anthropic study of experts. (`Accuracy, invention and sources.md`, 22)
- People check polished-looking output less, so checking has to be a habit. (`AI Fluency.md`, D3 and D4)

**Models**
- Opus 5.6 and Sonnet 5.6 replaced 5.5 on 21 December 2026. Many findings were written for 5.5; notes at the top of the files and dated lines inside say what changed. (`Current models.md`, section J)
- Anthropic's advice is to start most work on Opus and tune effort before switching models. (`Current models.md`, F1 and H8)

**Long chats**
- After two failed corrections, start a fresh chat with a better prompt. Summaries lose exact wording, so save what matters to a file. (`Long chats and context.md`)

## How far to trust it

- **Sources.** Mostly Anthropic's own docs, posts, courses, system cards and papers; Google's for Gemini. Anything from elsewhere is labelled. Anthropic is often describing its own products.
- **Checking.** Nearly every file was checked by a separate Claude that re-opened the cited pages, and corrected. A file's introduction says where that wasn't so.
- **Quotes.** Many pages were read through a tool that summarizes, so search the page before relying on exact words.
- **Age.** This changes fast. Each finding has a source and date, and most have a "Current?" line. Look again before relying on anything about a model, price or setting.
- **Scope.** Most measurements are on code, not writing or design.
- **Wording.** "Helper" means a Claude started by another Claude (a subagent). "This helper" is the one that wrote that file. "Bears on" lines are the researcher's own suggestions, not the source's.

## What nobody has answered yet

- How many features behave in the Claude app with a linked folder, as opposed to the command line.
- How to judge creative writing with current models, and how biased those judges are.
- What to do when human advisers disagree.
- How to set up personal projects that aren't school or code.
