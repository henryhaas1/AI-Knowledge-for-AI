# Agent Skills and other ways to package procedures for Claude

What skills are, how they load, where they work (Claude app, Cowork with a linked folder, Claude Code, API), Anthropic's advice on writing and testing them, and how Anthropic says to choose between a skill, CLAUDE.md, a subagent, a slash command, a plugin, or a plain file Claude is told to read.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Findings 27 to 46 were added on 28 December 2026, when the older ones were checked again.

## In short
As of 2026-12-28.

- Make a skill when you have pasted the same steps into chat for the third time. Put rules that apply to everything in your instructions, and a process you repeat in a skill. (21, 24)
- One good way to make one is to do the job with Claude, or do it yourself and show Claude the before and after, then ask it to turn the rules you followed into a skill. (24, 33)
- Spend the most care on the description, because the description and the name are all Claude sees when deciding whether to use the skill. Say what the skill does and when to use it, in words you would really type. If it doesn't load, ask Claude when it would use it. (1, 10, 34)
- Keep a skill short and give it one job. Leave out what Claude already knows, put the most important lines first, and add a line each time Claude gets something wrong. (6, 8, 30, 31)
- Be exact where a mistake would be costly, and loose where judgment matters. (9)
- Test it in a new chat on real tasks, with the skill and without it. If the results are just as good without it, turn it off. Test again when the model changes. (12, 17, 43)
- With Fable 5.2, check older skills for cautions whose reason has gone, "never" rules with no stated scope or reason, and requests to write out its reasoning. If it starts too many helpers, take out lines telling it to delegate. In Claude Code, `/doctor prompt-audit` looks for instructions written for older models. (37)
- A skill is a request, not a guarantee. In Claude Code, if something must happen, or must never happen, use a hook or a permission rule. (14)
- To use a skill in Cowork, add it to your claude.ai account; Cowork doesn't read the skill folder on your computer. Skills on your account also load in Claude Code when you sign in with it, but not the other way round. (2, 3, 4, 25)
- Read every file in a skill from someone else before turning it on, and add only connectors you trust, since they can now bring skills of their own to Claude Code. A plain skill loads in Claude Code without asking you. Turn off skills you don't use. (28, 29, 39, 44)

## Findings

### A. What skills are and how they load

#### 1. A skill is a folder whose name and description are always loaded; the body loads only when the skill is used
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, context, api
- **What it says:** A skill is a directory with a SKILL.md file (YAML frontmatter plus Markdown instructions) and optional extra files and scripts. Loading happens in three levels. (1) The `name` and `description`, about 100 tokens per skill, sit in the system prompt from the start. (2) The SKILL.md body, which the page sizes at under 5k tokens, is read only when a request matches the description. (3) Bundled reference files are read only when needed. Scripts are run, and only their output enters context. The description is what Claude matches requests against, so it has to say both what the skill does and when to use it. Limits: `name` up to 64 characters (lowercase, numbers, hyphens; cannot contain "anthropic" or "claude"); `description` up to 1,024 characters; no XML tags. The page says skills are available on every model.
- **Source:** Agent Skills overview, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, sections "How Skills work" (Levels 1 to 3 and the summary table), "Skill structure", "Availability". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Not tied to a model. The page mentions the Ultra plan and Managed Agents, so it is recent. The same three-level design appears in the engineering post of 16 October 2025 (finding 20). **28 December 2026:** The page still gives the same three levels, sizes and limits, and lists skills for all models.
- **Find on page:** "~100 tokens per Skill"

#### 2. Custom skills don't sync between surfaces, and each surface runs them differently
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-app, claude-code, api | see: 25
- **What it says:**
  - **Claude app (claude.ai):** custom skills are uploaded as a ZIP and need code execution. Network access depends on user or admin settings.
  - **Claude Code:** reads skills from `~/.claude/skills/` (personal) and `.claude/skills/` (project), with full network access. The pre-built document skills are not included there.
  - **API:** custom skills are uploaded through `/v1/skills` and run inside the code execution container, with no network access and no installing packages at runtime.
  - The page states plainly: "Custom Skills do not sync across surfaces". Skills are not covered by Zero Data Retention.
  - Security: use only skills you wrote or got from Anthropic, and audit any others like installed software.
- **Source:** Agent Skills overview (as above), sections "Where Skills work", "Limitations and constraints > Cross-surface availability", "Runtime environment constraints", "Security considerations". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The surface details are current. The page's claim that the Claude app has no organization sharing was contradicted by newer help pages. **28 December 2026:** The overview page still says skills don't sync, but Claude Code's own page is more exact: skills turned on in a claude.ai account, including Anthropic's pdf and xlsx, now load in Claude Code when you sign in with that account. Nothing syncs the other way, and the API stays separate. The overview also no longer says the Claude app lacks organization sharing.

#### 3. Cowork, the Claude app's agent mode, loads the skills enabled on the claude.ai account, not skills from the computer's skill folder
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, cowork, claude-code
- **What it says:**
  - Cowork sessions (interactive and scheduled) and cloud sessions don't read `~/.claude/skills/` on the computer. They load the skills enabled for the claude.ai account, synced at the start of the session.
  - Skills are managed from **Customize** in the Desktop app sidebar or in the claude.ai skills settings. To make a personal skill available in Cowork, turn it on for the claude.ai account.
  - The Desktop app page says the same: Cowork takes its skills, plugins and connectors from the Customize configuration, which syncs through the claude.ai account.
  - Desktop scheduled tasks (not Cowork) run locally on the computer and do load `~/.claude/skills/`.
  - In a project's cloud thread, skills committed to a repository's `.claude/skills/` aren't available.
  - Neither page says whether Cowork reads a `.claude/skills/` folder inside the linked folder (see "What first-party sources don't cover").
- **Source:** Extend Claude with skills, https://code.claude.com/docs/en/skills, section "Use skills in Cowork and cloud sessions". Desktop application, https://code.claude.com/docs/en/desktop, sections "Extend Claude Code" and "Use skills". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The pages cite Claude Code versions up to v2.1.309. **28 December 2026:** The main point holds: Cowork loads the skills on the claude.ai account, not those in the computer's skill folder. The line on project cloud threads is out of date, since the projects page now says they load skills from a repository's .claude/skills/, except in cases such as threads started before 1 October 2026.
- **Find on page:** "synced at session start"

#### 4. Skills uploaded to claude.ai (and so used in Cowork) accept only six frontmatter fields, and some Claude Code features don't run there
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-app, cowork, api
- **What it says:**
  - Claude Code accepts many frontmatter fields: `disable-model-invocation`, `user-invocable`, `context: fork`, `agent`, `model`, `effort`, `paths`, `hooks`, and more.
  - claude.ai uploads, the Skills API, and `package_skill.py` from anthropics/skills accept only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Any other key fails the upload with a hard error. Enabling a personal skill for Cowork means uploading it to claude.ai, so the same limit applies.
  - In a Cowork session on the desktop, every `!` command line in a skill (which runs a shell command when the skill loads) is replaced with a placeholder, as it is for every skill supplied there.
  - Dynamic context injection doesn't work in claude.ai chat or through the API.
- **Source:** Extend Claude with skills (as above), sections "Frontmatter reference > Using skill frontmatter outside Claude Code" and "Skills synced from claude.ai > How Claude Code handles the body of a synced skill". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still lists the same six fields and still says any other field makes the upload fail.
- **Find on page:** "fails with a hard error"

#### 5. In Claude Code, slash commands are now skills; a skill can be started by the user, by Claude, or both
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code
- **What it says:**
  - Custom commands have been merged into skills: .claude/commands/x.md and .claude/skills/x/SKILL.md both create `/x`, and the page recommends skills for new work.
  - By default both the user and Claude can invoke a skill. `disable-model-invocation: true` makes it user-only and removes its description from Claude's context. `user-invocable: false` makes it Claude-only.
  - The page sorts skill content into reference content (conventions and knowledge applied alongside the work) and task content (step-by-step instructions for one action, often user-invoked).
  - When to create one: when you keep pasting the same instructions into chat, or when a CLAUDE.md section has become a procedure.
- **Source:** Extend Claude with skills (as above), sections "Skills and custom commands" (intro area), "Control who invokes a skill" (invocation table), "Types of skill content". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says all of this; old command files keep working.
- **Find on page:** "merged into skills"

#### 6. Once loaded, a skill stays in the chat as one message and isn't re-read; after compaction only its start may survive
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, context, compaction, claude-code
- **What it says:**
  - The loaded SKILL.md stays in the conversation across turns, and Claude Code doesn't re-read the file. The page's advice is to "write guidance that should apply throughout a task as standing instructions" rather than one-time steps.
  - After auto-compaction, the most recent use of each skill is re-attached, keeping only its first 5,000 tokens, within a shared budget of 25,000 tokens. Older skills can be dropped entirely.
  - Troubleshooting adds three points:
    - Put the most important instructions near the top.
    - Invoke the skill again after compaction.
    - Move a rule that must hold every time into a hook.
- **Source:** Extend Claude with skills (as above), sections "Skill content lifecycle" and "Troubleshooting > Claude stops following a skill". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Claude Code harness behaviour; Cowork is built on it). **28 December 2026:** The 5,000 and 25,000 token figures are still on the page.

#### 7. When many skills are installed, descriptions can be cut short
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, context, claude-code, limits
- **What it says:**
  - The skill listing always shows every name. Descriptions share a character budget of 1% of the model's context window, and when the listing overflows some descriptions are dropped, along with the keywords Claude needs for matching.
  - The combined `description` and `when_to_use` text is cut at 1,536 characters, so the page says to put the key use case first.
  - `/skill-doctor` reports what each skill costs in context and how often it is used.
- **Source:** Extend Claude with skills (as above), sections "Frontmatter reference" (description row), "Troubleshooting > Skill descriptions are cut short", "Find unused skills". Live doc, read 31 October 2026. (The end of the "cut short" section was truncated in the fetch.)
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still gives both limits, and says the skills you use least lose their descriptions first.
- **Find on page:** "starting with the skills you invoke least"

#### 27. Agent Skills is no longer Anthropic's own format: the Linux Foundation's Agentic AI Foundation has held it since 22 October 2026
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-22 | checked: 2026-12-28 | shelf: 365d | about: skills, protocols, adoption
- **What it says:** Anthropic published the format as an open standard in December 2025, then gave the name, logo, GitHub organization and agentskills.io to the foundation that also holds MCP, the standard for connecting tools. Anthropic co-founded that foundation, and two people lead the upkeep, with engineers from Anthropic, Google, OpenAI and others. More than 70 agent products have added support for the format, including ChatGPT, Cursor, GitHub Copilot and VS Code, so a plain skill folder can move between them. Anthropic counts 1 million skills published and nearly 280 million installed. Numbered versions, a proposal process and security guidance were proposed, not delivered.
- **Source:** Donating Agent Skills to the Agentic AI Foundation, https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation. Read in full.
- **Kind:** reported. Anthropic's own announcement; it doesn't say how the counts were made.
- **Current?** Two months old, and nothing newer was found. Fields that only Claude Code understands don't travel (4).
- **Find on page:** "nearly 280 million installed"

#### 28. Connectors and other MCP servers can now bring their own skills into Claude Code, and can change them at any time
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: skills, mcp, claude-code, connectors, security
- **What it says:** A connector or server you add can supply skills alongside its tools, named `<server>:<skill>`, so skills are no longer only folders you installed. This is already on for people signed in with Pro, Max or Ultra, and turns on by default for Team and Enterprise on 21 January 2027, except in organizations with certain compliance settings. It needs Claude Code v2.1.331 (v2.1.347 for connectors) and a Fable model, or Opus 4.8, Sonnet 5, Haiku 5.5 or later. When Claude wants to load one, you are usually asked first, or in auto mode a classifier decides without reading the skill. Anthropic scans skills from some connectors but not from servers added with `claude mcp add`. The page's advice is to add only servers you trust. A deny rule such as `Skill(mcp__docs__*)` blocks one server's skills.
- **Source:** Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp, "Use skills from MCP servers". That section only.
- **Kind:** documented. Anthropic docs.
- **Current?** On the page today, with a dated change still ahead; look again after 21 January 2027.
- **Find on page:** "Servers can change skills at any time"

#### 29. With too many skills on at once, Claude can pick the wrong one or miss the right one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, context, limits
- **What it says:** Every skill's name and description competes for Claude's attention. The enterprise guide says to add skills only while tests show Claude still finds the right one. The building guide, on a different symptom (Claude seeming slow or its answers getting worse), suggests a review once more than 20 to 50 are on. Neither page gives measurements. An API request takes at most 20 skills. This is separate from descriptions being cut short to save space (7).
- **Source:** Skills for enterprise, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise, "Recall limits". The complete guide to building Skills for Claude, "Patterns and troubleshooting", https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/patterns-and-troubleshooting, "Large context issues". Both read in full.
- **Kind:** documented. Anthropic docs and guide; the 20 to 50 figure is a rule of thumb.
- **Current?** Both pages say this today; the guide is undated and dates from about January 2026.
- **Find on page:** "maximum of 20 Skills for each request", "50 skills enabled simultaneously"

#### 44. Claude Code may ask before loading a skill that pre-approves tools or adds hooks; a skill with only instructions loads without asking
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code, permissions, hooks, security
- **What it says:** When a request matches a skill that has only a name, a description and instructions, Claude Code reads it and follows it without asking you. If the skill lets Claude use certain tools without permission, or adds hooks (commands that run automatically), Claude Code may ask first, depending on your permission mode. So a missing prompt doesn't mean anyone checked the skill. Claude Code also notices when a skill is added, edited or deleted during a session; if a new one doesn't show up, run `/reload-skills`.
- **Source:** Creating your first skill (Introduction to agent skills, lesson 2), https://academy.claude.com/courses/introduction-to-agent-skills/creating-your-first-skill, "How Skill Matching Works" and "Updating and Removing Skills", read in full; Extend Claude with skills, https://code.claude.com/docs/en/skills, for the part on edits.
- **Kind:** documented. Anthropic's course and docs on its own product. The sentence on a missing prompt is this library's inference.
- **Current?** Yes. The lesson's video and one image still show an approval step that version 2.1.19 removed for plain skills. Skills from MCP servers follow other rules (28).
- **Find on page:** "may ask you to approve it first" "picks up the change within the current session"

#### 45. In Managed Agents, connecting a GitHub repository also loads the skills in its main .claude/skills folder
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, skills, security
- **What it says:** Managed Agents is Anthropic's hosted service for running agents. When a session includes a repository, the agent is told the name, description and location of each skill in `.claude/skills/<name>/SKILL.md` at the top level, with no upload or setting needed. Skills elsewhere in the repository aren't listed at the start, though they can turn up when the agent reads files near them. The scan runs once, so changes pushed later need a new session. An agent whose read tool is off loads none. Anyone who can change the repository can therefore change what the agent is told to do, so connect only ones you trust.
- **Source:** Skills, https://platform.claude.com/docs/en/managed-agents/skills, "Load skills from a GitHub repository"; Choosing an agent environment, https://platform.claude.com/docs/en/managed-agents/choosing-an-environment, for sandboxes you host yourself.
- **Kind:** documented. Anthropic on its own product; the last sentence is this library's inference.
- **Current?** On the page today. It doesn't work in sandboxes you host yourself.
- **Find on page:** "one directory level deep at the repository root" "Commits pushed mid-session are not picked up" "Repository skill discovery"

### B. Writing skills: Anthropic's best practices

#### 8. Be concise and assume Claude is already very smart
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, context, instructions
- **What it says:**
  - The context window is shared, so for every line ask whether Claude really needs that explanation. The page's default assumption is that Claude is already very smart.
  - Its iteration example has the author tell Claude to cut an explanation of something Claude already knows.
  - Keep the SKILL.md body "under 500 lines for optimal performance". Move detail into separate files linked straight from SKILL.md, one level deep, because Claude may only partly read files reached through nested links.
  - Give reference files over 100 lines a table of contents at the top.
- **Source:** Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, sections "Core principles > Concise is key", "Skill structure > Progressive disclosure patterns", "Avoid deeply nested references", "Structure longer reference files with table of contents", "Evaluation and iteration > Develop Skills iteratively with Claude". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Undated and not tied to a model version. Its examples mention August 2025, so it was written in the Claude 4 era or later. Nothing newer contradicts it, and the Claude Code skills page repeats the 500-line figure. **28 December 2026:** The page is unchanged on every point here.

#### 9. "Degrees of freedom": match how specific a skill is to how fragile the task is
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, instructions
- **What it says:** High freedom (plain text guidance) suits tasks where several approaches are valid and context decides, such as a code review. Medium freedom (pseudocode or a script with parameters) suits a preferred pattern with some room to vary. Low freedom (exact scripts, with an instruction not to change the command) suits fragile, error-prone operations. The page's analogy is a narrow bridge with cliffs on both sides (needs exact guardrails) against an open field (needs only a general direction).
- **Source:** Skill authoring best practices (as above), section "Core principles > Set appropriate degrees of freedom". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Undated and not tied to a model. Consistent with the newer Fable 5 remark that older skills are too prescriptive (finding 15). **28 December 2026:** Still on the page, and it fits the newest model page, which warns against piled-up absolute rules (37).
- **Find on page:** "narrow bridge"

#### 10. Descriptions decide triggering: third person, specific, with the words a user would say
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, prompting
- **What it says:**
  - Best practices: write the description in the third person, because it is injected into the system prompt and a mixed point of view can cause discovery problems. Name what the skill does and when to use it, with key terms. Vague descriptions (for example, one that only says it helps with documents) are listed as bad. Prefer gerund names (`processing-pdfs`) and avoid vague ones (`helper`, `utils`).
  - skill-creator adds that Claude currently tends to undertrigger skills, so descriptions should be made a little pushy.
  - The Claude Code troubleshooting section says: if a skill doesn't trigger, check its keywords and invoke it by name; if it triggers too often, make the description more specific or make the skill user-only.
- **Source:** Skill authoring best practices (as above), sections "Skill structure > Naming conventions" and "Writing effective descriptions". skill-creator SKILL.md (finding 18), section "Write the SKILL.md". Extend Claude with skills, "Troubleshooting > Skill not triggering / Skill triggers too often". Read 31 October 2026.
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Undated, current live docs. The undertriggering note is in the current skill-creator file. **28 December 2026:** All three pages still say this, including the third-person rule and the note that Claude undertriggers skills.
- **Find on page:** "processing-pdfs"

#### 11. Workflows, checklists and validation loops for multi-step tasks; scripts for the fragile parts
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, harness
- **What it says:**
  - For complex tasks, give sequential steps and a checklist Claude can copy and tick off. Build in a feedback loop (run the validator, fix, repeat) and a plan-validate-execute pattern for batch or high-stakes changes.
  - Pre-written utility scripts are more reliable than code Claude generates, and save tokens. Say whether Claude should run a script or read it.
  - Scripts should handle errors themselves rather than leaving them to Claude.
  - Avoid time-sensitive wording (put old ways in a collapsed "old patterns" section). Use one term for each concept throughout. Give a default with an escape hatch rather than many equal options.
- **Source:** Skill authoring best practices (as above), sections "Workflows and feedback loops", "Content guidelines", "Common patterns", "Advanced: Skills with executable code", "Anti-patterns to avoid". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Undated. Nothing newer contradicts it. Note the tension with finding 13 and with the Opus 5 advice against explicit verification steps (30 October notes). **28 December 2026:** Still on the page. The Opus 5 advice against extra checking steps was for a model since replaced, and neither 5.6 prompting page repeats it.
- **Find on page:** "utility scripts"

#### 12. Test skills: build evaluations first, compare against a run without the skill, use a fresh Claude to test
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, evals
- **What it says:**
  - **Best practices:** write evaluations before long documentation. Run Claude without the skill on representative tasks, write three scenarios that test the gaps, measure a baseline, then write minimal instructions and iterate. The page notes there is not yet a built-in way to run these evaluations.
  - **"Claude A / Claude B":** one Claude helps write and refine the skill; a fresh Claude with the skill loaded does real tasks; observed failures feed back into the skill.
  - **What to watch for:** unexpected paths through the files, missed references, over-reliance on one section, and ignored bundled files.
  - **Claude Code page:** seeing a skill trigger only shows Claude found it, not that it worked. Run realistic prompts in fresh sessions with and without the skill, because leftover context from writing the skill will hide gaps in the written instructions.
- **Source:** Skill authoring best practices (as above), sections "Evaluation and iteration > Build evaluations first", "Develop Skills iteratively with Claude", "Observe how Claude navigates Skills". Extend Claude with skills, section "Evaluate and iterate on a skill". Read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The Claude Code page now points to automated tools (skill-creator, `claude plugin eval`). **28 December 2026:** Both pages still say this. The best-practices page still says there is no built-in way to run the tests, which the Claude Code page contradicts: skill-creator and claude plugin eval do it.
- **Find on page:** "Build evaluations first"

#### 13. Claude Code's skills page says to state what to do, not narrate why; the CLAUDE.md test applies to skills too
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code, claude-md, context
- **What it says:**
  - Keep the skill body concise, because once loaded every line is a cost on every later turn. The page says to state what to do rather than narrate how or why, and to apply the same conciseness test as for CLAUDE.md.
  - The Claude Code best-practices page adds that skills should hold team procedures and knowledge a more capable model still can't know. Its note: "only write down what Claude can't find on its own".
- **Source:** Extend Claude with skills (as above), section "Types of skill content" (final paragraph). Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, section "Put team procedures in skills". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. See "Where sources disagree" on "don't narrate why" against "explain the why". **28 December 2026:** Both pages still say this.

#### 14. Skills are instructions, not guarantees; anything that must happen every time belongs in a hook or permission
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, hooks, permissions, claude-code
- **What it says:**
  - The best-practices page sorts instructions into kinds. Prompts, CLAUDE.md and skills Claude picks up itself are non-deterministic: Claude decides. Hooks, deny rules, managed settings, and skills only the user can start are enforced by the harness.
  - Most of the time it advises letting Claude decide, since most guidelines have exceptions.
  - The features overview says a "never do X" instruction in CLAUDE.md or a skill "is a request, not a guarantee".
- **Source:** Best practices for Claude Code (as above), section "Deterministic and non-deterministic instructions". Extend Claude Code (features overview), https://code.claude.com/docs/en/features-overview, tab "Hook vs Skill". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Both pages still say this.

#### 30. Give each skill one job: skills that try to cover several confuse Claude
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code
- **What it says:** The Claude Code team sorted Anthropic's internal skills into nine kinds, such as reference for a library, checking that work is right, pulling data, code review and step-by-step runbooks. The best skills fit one kind; those that straddle several confuse Claude. The Help Center and the enterprise guide agree: make separate skills for separate purposes, start narrow, and merge only when tests show the merged one does as well.
- **Source:** Lessons from building Claude Code: how we use skills, https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills, "Types of skills". Read in full. Also Use skills in Claude, https://support.claude.com/en/articles/12512180-use-skills-in-claude, "Best practices".
- **Kind:** reported. Anthropic describing its own engineering skills, with no figures.
- **Current?** An outside benchmark points the same way: skills of at most three modules beat bigger bundles (`Designing AI systems (December 2026).md`, 8).
- **Find on page:** "cluster into nine categories", "Create separate skills for different purposes"

#### 31. The Claude Code team finds the most useful part of a skill is its list of traps Claude has actually fallen into
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code
- **What it says:** The Claude Code team calls this the "gotchas" section: facts Claude would otherwise get wrong, such as two systems using different names for the same value. Most of the team's best skills began as a few lines and one trap, and grew each time Claude hit a new one. The same post says to leave out what Claude would do anyway, and to state the goal and the limits rather than every step.
- **Source:** Lessons from building Claude Code: how we use skills, https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills, "Don't state the obvious", "Build a gotchas section", "Avoid railroading Claude", "Get started". Read in full.
- **Kind:** opinion. Anthropic staff, from internal experience.
- **Current?** Fits the newer advice to write down only what Claude can't find on its own (13).
- **Find on page:** "highest-signal content in any skill"

#### 32. Inside Anthropic, skills that check the work improved results more measurably than any other kind
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code, evals
- **What it says:** These skills tell Claude how to test that something works, for example by going through a checkout with a test card and confirming the invoice came out right. They often include scripts that check the result at each step, or have Claude record a video of what it tested. The post says a week of an engineer's time on them can be worth it. No numbers are given.
- **Source:** Lessons from building Claude Code: how we use skills, https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills, "Product verification". Read in full.
- **Kind:** reported. A company describing its own use of its own product, on software work.
- **Current?** Written in June 2026, before the present models; nothing read since contradicts it.
- **Find on page:** "had the most measurable impact"

#### 33. To turn your own way of working into a skill, do the job once and have Claude work out the rules you followed
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: skills, claude-app, learning-with-ai
- **What it says:** Do a piece yourself, such as rewriting a paragraph. Give Claude the before and after and ask which unstated rules you followed. Correct the list, then ask for a skill. Test it on new material in a new chat with memory turned off, so that only the skill carries over. The gain is that your work shows Claude things you wouldn't have thought to write down.
- **Source:** Do the work, then ask for the skill, https://academy.claude.com/courses/ai-fluency-for-scientists/do-the-work-then-ask-for-the-skill. Read in full.
- **Kind:** opinion. Anthropic course material, marked beta.
- **Current?** Adds the work-out-the-rules step and the memory-off test to findings 12 and 24.
- **Find on page:** "extrapolate the implicit rules"

#### 34. If a skill doesn't load when it should, ask Claude when it would use it
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills
- **What it says:** Ask "When would you use the [name] skill?" Claude quotes the description back, which shows what is missing. If the skill loads too often, add a line to the description such as "Do NOT use for simple data exploration" and name the skill to use instead. If a skill that uses a connector fails, ask Claude to use the connector without the skill; if that fails too, the skill isn't the problem.
- **Source:** The complete guide to building Skills for Claude, "Patterns and troubleshooting", https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/patterns-and-troubleshooting, "Troubleshooting". Read in full.
- **Kind:** documented. Anthropic guide.
- **Current?** The guide is from about January 2026, but the method doesn't depend on a model. Adds to findings 10 and 26.
- **Find on page:** "When would you use the"

#### 35. In Claude Code a skill can keep its own log and settings, and switch on safety blocks for the rest of the session
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-06-03 | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code, memory, hooks, plugins
- **What it says:** A skill can store setup answers in a `config.json` in its folder, with Claude asking when they are missing. It can keep a log of past runs, so a status-update skill reads its earlier posts and reports only what changed. A skill can also carry hooks that start when it is called and last for that session, such as `/careful`, which blocks commands like `rm -rf` (deleting whole folders) and force-pushing. For data that must survive updates, a plugin's skill has a fixed folder, `${CLAUDE_PLUGIN_DATA}`.
- **Source:** Lessons from building Claude Code: how we use skills, https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills, "Think through the setup", "Help Claude remember", "Use on-demand hooks". Read in full.
- **Kind:** documented. Anthropic staff describing Claude Code; uploads to the Claude app don't accept the `hooks` field (4).
- **Current?** The skills page still lists the hooks field and the plugin data folder.
- **Find on page:** "only last for the duration of the session"

#### 36. To get past generic-looking output, a skill should name Claude's usual defaults and offer alternatives
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran, Justin Wei, Alexander Bricken and others) | from: anthropic | published: 2025-11-12 | checked: 2026-12-28 | shelf: 120d | about: skills, design, prompting
- **What it says:** Left alone, Claude's web pages tended to the Inter font, purple gradients on white and little animation. A prompt of about 400 tokens on type, colour, motion and backgrounds, loaded as a skill only for that work, gave better pages in the authors' own side-by-side examples. Banning one default moved Claude to another (the Space Grotesk font), so the prompt also asks for variety. The authors suggest the same method for any bland output: find the defaults, give concrete alternatives, and stay between exact values and vague advice.
- **Source:** Improving frontend design through Skills, https://claude.com/resources/articles/improving-frontend-design-through-skills. Read in full.
- **Kind:** opinion. Anthropic staff showing their own examples, with no scores or blind comparison.
- **Current?** The method should carry over, but it was shown on models of late 2025 and today's models may have different defaults.
- **Find on page:** "~400 token prompt"

#### 43. Test a new skill next to your other skills and on every model you use, not only by itself
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, evals, model-choice
- **What it says:** A new skill with a broad description can take requests meant for another. The enterprise guide asks for 3 to 5 test requests per skill: some that should start it, some that shouldn't, and some unclear ones, run with the skill alone and again beside the others. Results also vary by model: what works on Opus may need more detail for Haiku, and Opus may need less explaining. Repeat the tests now and then, since skills drift as work and models change.
- **Source:** Skills for enterprise, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise, "Evaluating Skills before deployment". Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Test with all models you plan to use".
- **Kind:** documented. Anthropic docs.
- **Current?** Both pages say this today. Adds to findings 12 and 26.
- **Find on page:** "Does adding this Skill degrade other Skills?", "might need more detail for Haiku"

#### 46. To keep a skill in step with the documents it came from, schedule a task that redrafts it and lists what changed
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills, cowork
- **What it says:** Two sample workflows for Cowork build a skill from a folder of source documents, then set a task for every Monday. The brand-guidelines one re-reads the folder and the Figma design library, drafts an update to the skill, and gives a short list of what it now enforces differently. The performance-review one acts only if new files have arrived. Its first prompt also tells the skill to quote rating definitions word for word and never invent criteria. To use a folder on your computer, the task needs the computer awake and the desktop app open.
- **Source:** Encode the brand as a skill, https://academy.claude.com/use-cases/brand-guidelines-skill; Performance review administrator, https://academy.claude.com/use-cases/performance-review-admin. Both read in full.
- **Kind:** opinion. Anthropic's sample workflows; no test of them is given.
- **Current?** On both pages today. Read the list of changes before using the new version, since a redraft can also drop fixes you made by hand (this library's advice, not the pages').
- **Find on page:** "short changelog of what the skill now enforces" "never invent criteria"

### C. Older skills and newer models

#### 15. "Skills written for older models are too prescriptive": stated once, on the Fable 5 page, for Fable 5 and Mythos 5
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, prompting, fable-5, mythos-5 | see: 37
- **What it says:**
  - In the Fable 5 page's "Recommended scaffolding changes" section, the bullet on refactoring existing prompts and skills says: "Skills developed for prior models are often too prescriptive for Claude Fable 5". It adds that such skills can degrade output quality, that older instructions should be removed if default performance is better, and that Fable 5 does a good job of updating skills as it works.
  - The same page's "Strong instruction following" section says most behaviours can be steered with a brief instruction rather than a list.
  - It also says to audit existing skills and system prompts for "reflection or show-your-thinking instructions", because instructions to echo or explain internal reasoning as response text might trigger a `reasoning_extraction` refusal.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, sections "Recommended scaffolding changes" and "Strong instruction following". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Claude Fable 5 and Mythos 5 (the page doesn't cover Fable 5.1). See finding 16 for what the newer pages say. **28 December 2026:** The page is still up but covers a model since overtaken. The Fable 5.2 page doesn't repeat the general claim; it names which kinds of old instruction to clear out. The warning about asking for written-out reasoning carries over.

#### 16. [Replaced 9 Nov 2026, see 37] The pages for the current models don't repeat the claim
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: never | about: skills, prompting, opus-5.5, fable-5.1, opus-5 | see: 37
- **What it says:**
  - **Prompting Claude Opus 5.5:** never mentions skills. It says Opus 5 prompts should work without changes and that the Opus 5 patterns remain a reasonable starting point.
  - **Prompting Claude Fable 5.1:** mentions skills only once, saying skills that ask the model to write out its reasoning may be declined with the `reasoning_extraction` category. It says Fable 5 prompts should work on Fable 5.1 without changes. Separately, it says to remove leftover lines that suppress narration or formatting, written for earlier models.
  - **Prompting Claude Opus 5:** mentions skills only in the same reasoning-extraction warning. It says to remove explicit verification instructions and legacy verification scaffolding.
  - So the "too prescriptive" claim is first-party and not withdrawn, but the only explicit statement is for Fable 5 and Mythos 5. For Opus 5.5 it applies only by inference.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, intro. Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, intro note and sections "Ask for user-facing progress updates", "Formatting in chat". Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, sections "Reasoning in the response" and "Task scope and over-verification". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** These are the newest model pages (Opus 5.5, Fable 5.1). **28 December 2026:** These are no longer the current models. The Fable 5.2 page, out since 9 November, does tell people to review skills written for earlier models. The Fable 5.1 page still mentions skills once, in the same warning that asking the model to write out its reasoning may be declined.
- **Find on page:** "should perform well without changes"

#### 17. Some skills become unnecessary as models improve; evals show when
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-03 | checked: 2026-12-28 | shelf: 120d | about: skills, evals
- **What it says:**
  - The post separates two kinds of skill. "Capability uplift" skills give Claude something it can't do, or can't do consistently. "Encoded preference" skills sequence steps Claude can already do to match a team's process.
  - Uplift skills may become less necessary as models improve. If the base model passes the evals without the skill, "The skill isn't broken; it's just no longer necessary." Preference skills last longer, but are only as valuable as their fit with the real workflow.
  - It suggests the line between a skill (how) and a specification (what) may blur as models improve.
  - Benchmark mode is meant to be rerun after model updates.
- **Source:** Improving skill-creator: Test, measure, and refine Agent Skills, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, sections on the two kinds of skills, evals, benchmark mode and "Looking ahead". Published 3 March 2026.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Written before Opus 5 and Fable 5 (names no model). Nothing newer contradicts it. **28 December 2026:** The advice doesn't depend on one model, and each new release is a reason to run the comparison again.

#### 37. For Fable 5.2, go through older skills and take out delegation orders, stale cautions and requests to write out reasoning
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, prompting, instructions, fable-5.2, opus-5.6, sonnet-5.6
- **What it says:** The Fable 5.2 page says some instructions written for earlier models raised cost, caused side effects or stopped working. It names what to look for in skills and other instruction files. Remove lines telling it to delegate if it delegates too much in your tests. Delete cautions whose reason has gone, and give absolute rules a scope and a reason, because it treats "never" as absolute. Remove requests to write out its reasoning, which can be refused. The Opus 5.6 page says to keep Opus 5.5 prompts and change only what misbehaves, and to read the Opus 5.5 page first if your prompts are older than that. The Sonnet 5.6 page says to run existing prompts first. Neither mentions skills. In Claude Code, `/doctor prompt-audit` with a skill's path looks for instructions written for older models and proposes edits without making them.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Keep caution from piling up", "Review prompts and harnesses designed for earlier models", "Where to start". Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, opening. Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, opening. How Claude remembers your project, https://code.claude.com/docs/en/memory, "Audit your instruction files".
- **Kind:** documented. Anthropic docs; the page cites its own testing without figures for most of these points.
- **Current?** Replaces finding 16 and narrows finding 15. More on these habits in `Current models.md`, H5 to H7.
- **Find on page:** "delete cautions whose reason no longer holds", "Keep the prompts you run on Claude Opus 5.5", "instructions written for older models"

### D. Anthropic's public skills repo and skill-creator

#### 18. skill-creator: explain the reasons instead of rigid MUSTs, keep it lean, generalise rather than overfit, test against a baseline
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, evals, instructions
- **What it says:**
  - **Writing style:** explain to the model why things matter rather than using heavy-handed MUSTs. "If you find yourself writing ALWAYS or NEVER in all caps", or using very rigid structures, treat it as a yellow flag and explain the reasoning instead.
  - **Improving a skill:**
    - Generalise from feedback instead of making small changes that overfit the test cases.
    - Keep the prompt lean by removing what isn't pulling its weight (judged by reading transcripts).
    - Explain the why: give the model reasoning it can act on, not rote instructions.
    - Move a helper script that every test run rewrites into `scripts/`.
  - **Structure:** SKILL.md plus optional `scripts/`, `references/` and `assets/`. Keep it under 500 lines, adding a level of hierarchy near the limit. Give reference files over 300 lines a table of contents.
  - **Process:** capture intent and interview the user, then write 2 or 3 realistic test prompts. Run each with the skill and with a baseline (no skill, or the old version), grade against assertions, and show a viewer for the human's review. Repeat until the user is happy, the feedback is all empty, or progress stalls. Subjective skills (writing style) often don't suit fixed assertions and are judged by the human.
  - **Trigger tuning:** 20 queries, half that should trigger and half that shouldn't, with near-miss negatives the most useful.
  - **Surfaces:** there is separate guidance for claude.ai (no subagents, so baselines and benchmarks are skipped) and for Cowork (subagents work; a static HTML viewer is used).
- **Source:** skills/skill-creator/SKILL.md, https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md, sections "Creating a skill > Write the SKILL.md / Writing Style / Skill Writing Guide", "Running and evaluating test cases", "Improving the skill > How to think about improvements", "Description Optimization", "Claude.ai-specific instructions", "Cowork-Specific Instructions". Last-commit date not visible on the page; read 31 October 2026.
- **Kind:** Anthropic GitHub
- **Current?** Current file (485 lines). The commit date couldn't be read, but the Claude Code docs and the 3 March 2026 post point to it as the current tool. **28 December 2026:** The file was opened again and still says this.

#### 19. The anthropics/skills repo: examples, a template and the spec, offered as demonstrations
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, plugins
- **What it says:**
  - **Contents:** example skills (creative and design, development, enterprise communication, and the document skills docx, pdf, pptx, xlsx), a `template` skill, and `spec` (the Agent Skills specification).
  - **Installing:** it can be added to Claude Code as a plugin marketplace. The examples are already available to paid claude.ai plans.
  - **Caveat:** "These skills are provided for demonstration and educational purposes only". Claude's behaviour may differ from what the skills show, so test them in your own environment.
- **Source:** anthropics/skills README, https://github.com/anthropics/skills, README sections on the skill sets, "Try in Claude Code, Claude.ai, and the API", disclaimer. Commit dates not visible; read 31 October 2026.
- **Kind:** Anthropic GitHub
- **Current?** Live repo. **28 December 2026:** The README still says all of this.

#### 20. Anthropic's engineering post: start from evaluation, structure for scale, think from Claude's view, iterate with Claude
- **Track:** status: current | by: Anthropic (Barry Zhang, Keith Lazuka, Mahesh Murag) | from: anthropic | published: 2025-10-16 | checked: 2026-12-28 | shelf: 365d | about: skills, evals
- **What it says:** Introduces skills and progressive disclosure. It lists four practices for building skills:
  1. Start with evaluation: find gaps on representative tasks first.
  2. Structure for scale: split large files and keep paths that are rarely used together apart.
  3. Think from Claude's perspective: watch real use, especially the name and description.
  4. Iterate with Claude: ask Claude to write its successful approaches and mistakes into the skill, and to reflect when it goes off track.

  Its long-term aim is agents that write and evaluate their own skills.
- **Source:** Equipping agents for the real world with Agent Skills, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills, sections "Developing and evaluating skills" and "The future of Skills" (headings as reported by the fetch). Published 16 October 2025; updated 18 December 2025 (open standard); page metadata shows a later modification on 18 October 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written in the Claude 4.x era. Later pages (best practices, skill-creator) extend it without contradicting it.
- **Find on page:** "Start with evaluation"

### E. Choosing between skills, CLAUDE.md, subagents, commands, plugins and plain files

#### 21. Anthropic's comparison: CLAUDE.md for "always" facts, skills for procedures and reference needed sometimes, subagents for isolated work, plugins for packaging
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-md, subagents, plugins, hooks, claude-code
- **What it says:**
  - **CLAUDE.md:** loads every session, so use it for "always do X" rules and keep it under 200 lines.
  - **Skills:** load on demand, for reference material needed sometimes or workflows started with `/name`.
  - **Rules (`.claude/rules/`):** load every session, or only when matching files are opened.
  - **Subagent:** a separate context window that returns a summary. Use it for work that reads a lot or runs in parallel. Skills can be preloaded into a subagent (`skills:` field, full content at start), and a skill can run as a subagent (`context: fork`).
  - **Hook:** for anything that must happen every time.
  - **Plugin:** packages skills, hooks, subagents and MCP servers to reuse or share.
  - **When to add each (the overview's trigger table):**
    - a mistake made twice goes into CLAUDE.md;
    - a playbook or procedure pasted in for the third time becomes a skill;
    - noisy side work goes to a subagent;
    - a second project that needs the same setup gets a plugin.
- **Source:** Extend Claude Code, https://code.claude.com/docs/en/features-overview, sections "Match features to your goal", "Build your setup over time", "Compare similar features" (tabs "Skill vs Subagent", "CLAUDE.md vs Skill", "CLAUDE.md vs Rules vs Skills"), "Understand context costs". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still gives the same comparison and the same triggers.
- **Find on page:** "for the third time"

#### 22. Anthropic's 18 June 2026 post: procedures belong in skills, not CLAUDE.md
- **Track:** status: current | by: Anthropic (Michael Segner) | from: anthropic | published: 2026-06-18 | checked: 2026-12-28 | shelf: 120d | about: skills, claude-md, hooks, claude-code
- **What it says:**
  - The post compares seven ways to steer Claude Code: CLAUDE.md, rules, skills, subagents, hooks, output styles, and an appended system prompt. It compares them by when they load, whether they survive compaction, context cost, and authority.
  - Under "When to use each method" it flags a 30-line procedure in CLAUDE.md as a misplacement and says "Procedures belong in skills."
  - It says a real guardrail must be deterministic (hooks and permissions).
  - Subagents suit work whose intermediate output you won't reuse. Skills suit procedures you want to watch and steer step by step.
- **Source:** Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents, https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more, sections "The seven methods for delivering instructions", "When to use each method". Published 18 June 2026; author shown as Michael Segner.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Recent (June 2026). Names no model in the body.

#### 23. A line in CLAUDE.md telling Claude to read another file works only if Claude decides to open it; imports load at start and don't save context
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, skills, memory, claude-code
- **What it says:**
  - The memory page, on an older workaround: with a CLAUDE.md that tells Claude in words to read AGENTS.md, "Claude sees AGENTS.md only if it decides to open the file". It recommends an `@` import instead.
  - `@path` imports load in full at start with the CLAUDE.md that imports them, so they help organisation but don't cut context cost.
  - The page also says to move a multi-step procedure out of CLAUDE.md into a skill or a path-scoped rule.
  - Auto-memory topic files are an example of plain files Claude reads on demand with its normal file tools.
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, sections "When to add to CLAUDE.md", "Write effective instructions", "Import additional files", "AGENTS.md > Remove an earlier AGENTS.md workaround", "Auto memory > How it works". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this, for the older workaround and for imports.

#### 24. In the Claude app and Cowork: instructions for general rules, skills for repeatable processes, plugins to bundle; Projects are always-on background
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills, plugins, claude-app, cowork, instructions
- **What it says:**
  - **Cowork tutorial:** gives three levels.
    1. Context and tools: connectors, plus global, Project and organization instructions.
    2. Captured processes: skills.
    3. Bundles for sharing: plugins.
  - Its rule: "General rules go in Instructions; a repeatable process goes in a Skill." To make a skill, finish a workflow in Cowork and then ask Claude to package what was just done into a skill (the built-in skill-creator does this).
  - **Cowork help page:** describes global instructions and folder instructions (project-specific context when a local folder is selected; Claude can update them during a session). It says plugins package skills, connectors and sub-agents.
  - **"Skills explained" post:** Projects give static background knowledge that is always loaded. Skills are procedures that load when needed and work across Claude. A prompt typed repeatedly should become a skill. Subagents are for self-contained tasks needing their own context (Claude Code and Agent SDK).
- **Source:**
  - Customize Claude Cowork, https://claude.com/resources/tutorials/customize-claude-cowork, sections "Level 1: Your context and tools", "Level 2: Capture your process", "Level 3: Bundle and share", plus its guidance line on Instructions against Skills. Undated, read 31 October 2026.
  - Get started with Claude Cowork, https://support.claude.com/en/articles/13345190-getting-started-with-cowork. "Updated this week", read 31 October 2026.
  - Skills explained, https://claude.com/blog/skills-explained. Published 5 March 2026.
- **Kind:** Anthropic docs; Anthropic news
- **Current?** Current help pages. The "Skills explained" post is from March 2026. **28 December 2026:** The tutorial is now called Customize Claude, and says your own instructions apply to every task you run; its rule for instructions against skills is unchanged.

#### 38. When a skill uses a connector, let the connector explain its tools and the skill explain your process
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-12-19 | checked: 2026-12-28 | shelf: 120d | about: skills, mcp, connectors
- **What it says:** A connector gives Claude access to a system; a skill says how you want that access used, such as what to check first, in what order and how to lay out the result. One skill can use several connectors. If the two give conflicting instructions, such as one asking for JSON and the other for tables, Claude has to guess which is right.
- **Source:** Extending Claude's capabilities with skills and MCP servers, https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers. Read in full.
- **Kind:** opinion. Anthropic's design advice; no test reported.
- **Current?** The split still holds, though a server can now supply skills itself (28). The article's remark that all tool descriptions load at the start is out of date for Claude Code.
- **Find on page:** "watch for conflicting instructions"

### F. Sharing and saving skills in the Claude app

#### 25. Personal skills are private until shared; Team and Enterprise add sharing, an organization library and admin provisioning
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-app, cowork, claude-code | see: 40
- **What it says:**
  - **Plans:** skills are on Free, Pro, Max, Ultra, Team and Enterprise, and need code execution.
  - **Individual plans:** turn on code execution, then manage skills under Customize > Skills. Upload a ZIP via "+" > "Create skill".
  - **Privacy:** custom skills stay private until shared.
  - **Team and Enterprise:**
    - The list has three sections: Personal skills, Shared with you, and Organization skills.
    - Members can share a skill with people (or groups, on Enterprise only). "Shared skills are view-only"; recipients get updates automatically.
    - Members can submit a skill to the organization library, with optional review, and owners can provision skills for everyone.
    - Skill sharing works in both chat and Cowork.
  - **Syncing:** enabled skills sync one way to Claude Code (v2.1.273+) when signed in with the same account.
  - **Organization deployment:** the guide's distribution chapter says it shipped on 18 December 2025.
  - **Plan differences between pages:** the platform overview lists custom-skill upload on Pro and above only; the help pages list Free. Older pages also use older menu names ("Settings > Features" in the platform overview, "Settings > Capabilities > Skills" in the guide's distribution chapter).
- **Source:** Use skills in Claude, https://support.claude.com/en/articles/12512180-use-skills-in-claude, sections on enabling skills, uploading custom skills, personal vs. organization skills, sharing, and Claude Code sync (exact headings not captured). "Updated today", read 31 October 2026. What are skills?, https://support.claude.com/en/articles/12512176-what-are-skills, read 31 October 2026. The Complete Guide to Building Skills for Claude, chapter "Distribution and sharing", https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/distribution-and-sharing, undated (describes January 2026).
- **Kind:** Anthropic docs
- **Current?** Current (help pages updated this week). **28 December 2026:** Plans, view-only sharing and the one-way sync still hold. Two things changed or were missing: uploading is now under Plugins > Add > Upload plugin (the old route stays for people who still see Customize), and admins can see the names of skills you haven't shared.

#### 26. The building-skills guide's testing advice: trigger tests, function tests, comparison with a baseline; iterate on one hard task first
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-01-29 | checked: 2026-12-28 | shelf: 120d | about: skills, evals
- **What it says:**
  - **Three levels of testing rigour:** manual in Claude.ai, scripted in Claude Code, and programmatic through the API.
  - **Three areas to test:** whether the skill triggers (including on paraphrases, and not on unrelated requests), whether it produces correct results, and whether it beats a no-skill baseline.
  - **Signals:**
    - Undertriggering: add detail and keywords to the description.
    - Overtriggering: add negative triggers and be more specific.
    - Execution issues: improve the instructions and the error handling.
  - **Tip:** "Iterate on a single task before expanding."
  - **Planning chapter:**
    - Define 2 or 3 concrete use cases first.
    - Aspirational targets: about 90% triggering on relevant queries, and workflows finishing without the user correcting them over 3 to 5 runs.
    - No README inside the skill folder.
    - Put error handling in a troubleshooting section.
- **Source:** The Complete Guide to Building Skills for Claude, chapters "Testing and iteration", https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/testing-and-iteration, and "Planning and design", https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/planning-and-design. Chapters undated; the guide's announcement post, https://claude.com/blog/complete-guide-to-building-skills-for-claude, is dated 29 January 2026.
- **Kind:** Anthropic docs (guide)
- **Current?** January 2026, before Opus 5 and Fable 5. It says the skill-creator does not run automated test suites, which the 3 March 2026 update changed (finding 17). **28 December 2026:** The chapters still say this. The 90% figure is a target the guide itself calls aspirational, not a measured result.

#### 39. Check a skill from someone else as you would software: its scripts can do anything Claude's workspace allows
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, security, prompt-injection
- **What it says:** The guide's high-risk signs are scripts, instructions to hide actions or ignore safety rules, use of connectors, web addresses or network calls, and passwords or keys in the files. Before using any skill, including one from a colleague, read every file, run the scripts somewhere isolated to see that they do what the description says, check where links lead, and look for anything that reads private data and sends it out, including through Claude's replies. In an organization, the person who wrote a skill shouldn't be the one who reviews it.
- **Source:** Skills for enterprise, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise, "Security review and vetting". Read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** On the page today. Spells out the one-line warning in finding 2.
- **Find on page:** "scripts run with full environment access"

#### 40. In an organization, admins can see that your private skills exist, and a published skill can be made required
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-app, privacy
- **What it says:** Colleagues can't see a skill you upload until you share it, but admins can see its name and sharing status, and an Enterprise organization can download its files. Sharing leaves you in control. Publishing hands the skill to the organization, which can offer it as available, installed by default or required; where no review is needed, it is simply available to install. Skills an owner adds directly are on for everyone, and each person can turn them off. Your skills don't move when a personal account becomes part of an organization, so download them first.
- **Source:** Use skills in Claude, https://support.claude.com/en/articles/12512180-use-skills-in-claude, "Add and use custom skills", "Publish a skill to your organization", "Download custom skills". Provision and manage skills for your organization, https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization, "Manage published skills and plugins". First read in full, second in part.
- **Kind:** documented. Anthropic Help Center.
- **Current?** Both pages say this today; the first was updated this week. Updates finding 25.
- **Find on page:** "Admins can see the skills' names and sharing status", "users can toggle individual skills off"

#### 41. Of the Claude plans, only Enterprise can have uploaded skills scanned for malicious content; on other plans the checking is yours
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, security, claude-app, cowork, api
- **What it says:** The scan looks for hidden code, data sent outside and instructions that tamper with Claude's safeguards. A skill that fails, or whose scan hasn't finished, is blocked, though owners can allow some that failed; one that passes with a warning still works, with a notice. The Help Center says scanning is on by default, where available, for Enterprise organizations that haven't chosen a setting. It doesn't cover skills uploaded through the API, or skills already there when it was turned on, and it isn't available to organizations with zero data retention, their own encryption keys or HIPAA settings. Anthropic says it adds to reading the skill yourself and doesn't replace it. Skills that come through some connectors are scanned separately (28).
- **Source:** Skills for enterprise, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise, "Skill content scanning". Provision and manage skills for your organization, https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization, "Scan skills and plugins for malicious content".
- **Kind:** documented. Anthropic docs; no detection rate is given.
- **Current?** Both pages say this today. They differ slightly: the platform guide describes scanning as something an organization turns on.
- **Find on page:** "hidden code execution", "Scanning is on by default, where available"

#### 42. In an app built on the API, fix the skill's version, or anyone in the workspace can change what the app does
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, api, security
- **What it says:** Skills uploaded through the API are shared with the whole workspace, and a request that names no version runs the newest upload. The guide says to name the version in anything people rely on, test and review each new version before switching, and keep the old one to go back to. The API gives no usage figures, so the app has to log which skills it uses. Sharing works differently on Claude Models on Google Cloud.
- **Source:** Skills for enterprise, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise, "Versioning strategy", "Skill lifecycle management". Read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** On the page today.
- **Find on page:** "immediately changes what production agents run"

## Changes since the 30 October notes

- **Confirmed:** the best-practices default assumption that Claude is already very smart, and matching specificity to fragility (now with the "degrees of freedom" detail, finding 9).
- **Confirmed and narrowed:** the Fable 5 quote on skills being too prescriptive is still on the page. It is stated only on the Fable 5 page (which covers Fable 5 and Mythos 5). The Opus 5.5 and Fable 5.1 pages don't repeat it, and the Opus 5.5 page doesn't mention skills at all (findings 15 and 16).
- **Corrected detail:** the 30 October notes say a procedure belongs "in a skill or a separate file". The memory page actually says a skill or a path-scoped rule. It also adds that a CLAUDE.md line telling Claude to read a file works only if Claude decides to open it (finding 23).
- **New:** Cowork loads skills from the claude.ai account, not from the computer's skill folder. Uploaded skills accept only six frontmatter fields (findings 3 and 4).
- **New:** loaded skills persist as one message and aren't re-read; compaction keeps only the first 5,000 tokens of each (finding 6).
- **New:** the "capability uplift" and "encoded preference" split, and evals as the test for when a skill is outgrown (finding 17).
- **Confirmed:** "evals before long documentation" now has tools behind it (skill-creator benchmarks and blind A/B; `claude plugin eval`).

## Where sources disagree

- **Explain the why, or don't narrate it?**
  - The Claude Code skills page says a skill body should state what to do rather than narrate how or why (finding 13).
  - skill-creator says to explain why things matter instead of rigid MUSTs (finding 18).
  - The prompting best practices (30 October notes) and the Fable 5 page (its section "Give the reason, not only the request") also favour giving reasons. So does the Fable 5.2 page, which says to rewrite absolute rules with their scope and reason (finding 37).
  - The Claude Code page's concern is recurring token cost; the others' concern is generalisation.
- **Pushy descriptions or precise ones?** skill-creator says to make descriptions a little pushy because Claude undertriggers. The best-practices page and the Claude Code troubleshooting section stress specificity, and making a description more specific when a skill triggers too often. Not a direct contradiction, but the two point in different directions. (10)
- **Do skills move between the Claude app and Claude Code?** The platform overview says no: skills don't sync, and Claude Code's are separate from claude.ai's (2). Claude Code's skills page and the Help Center say skills turned on in your claude.ai account load in Claude Code when you sign in with it, one way only (3, 25). Those two are more specific and describe the feature by version number, so go by them.
- **Can Free accounts upload skills?** The platform overview lists uploads for Pro and above. The Help Center includes Free (25).
- **Is scanning of uploaded skills on already?** The platform's enterprise guide says Enterprise organizations can turn it on. The Help Center says it is on by default, where available, for those that haven't chosen (41). Check the setting.
- **Settled since October: sharing in the Claude app.** The platform overview used to say claude.ai skills couldn't be shared or managed across an organization. It no longer says so, and the help pages describe sharing, publishing and admin control on Team and Enterprise (25, 40).
- **"Be specific and actionable" against "too prescriptive".** The building-skills guide (January 2026) says to be specific and actionable, with exact commands. The Fable 5 page says older skills are often too prescriptive (15), and the Claude Code team says to state the goal and the limits rather than every step (31). The best-practices "degrees of freedom" section reconciles them: be exact where the task is fragile, loose where judgment matters (9).

## What first-party sources don't cover

- **Does Cowork with a linked folder read `.claude/skills/` inside that folder?** The skills page and the Desktop page say only that Cowork loads claude.ai account skills and doesn't read `~/.claude/skills/`. Searches tried:
  - "Cowork desktop session .claude/skills folder project skills selected folder Claude Code docs" (extended);
  - "Claude Cowork skills linked folder SKILL.md support.claude.com";
  - the Cowork help page and the Customize Cowork tutorial.

  One observation, not a source: in this helper's own session, the available skills include some under the `anthropic-skills:` prefix. The docs say that prefix marks skills synced from a claude.ai account, so account skills do reach this kind of harness.
- **Direct comparison of adherence:** no measurement of a skill against a plain Markdown file named in CLAUDE.md. The only first-party point is finding 23 (a file named in words is opened only if Claude decides to), plus the general "procedures belong in skills" advice. Searched within the skills, memory, features-overview, best-practices and steering pages.
- **Guidance for writing-quality skills:** nothing on skills for creative writing, where output is subjective. skill-creator notes that subjective skills suit human review more than assertions; the best-practices page's examples are code and data.
- **"Too prescriptive" for Opus 5.5:** no first-party statement either way (finding 16).
- **Upload limits:** the help page mentions ZIP size limits but gives no number.
- **Dates:** the skill-creator file's last-commit date and the anthropics/skills commit dates couldn't be read. The GitHub page didn't show them, the GitHub API isn't enabled for this session, and raw.githubusercontent.com was refused by the proxy.

## Not first-party (optional)

None used. The Claude Code docs point to agentskills.io (the open Agent Skills standard) for the eval file format. That site is outside the first-party list in the brief and wasn't read.

## Sources

- Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview. Live doc, read 31 October 2026.
- Skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Live doc, read 31 October 2026.
- Extend Claude with skills (Claude Code): https://code.claude.com/docs/en/skills. Live doc, read 31 October 2026.
- Extend Claude Code (features overview): https://code.claude.com/docs/en/features-overview. Live doc, read 31 October 2026.
- Best practices for Claude Code: https://code.claude.com/docs/en/best-practices. Live doc, read 31 October 2026.
- How Claude remembers your project: https://code.claude.com/docs/en/memory. Live doc, read 31 October 2026.
- Desktop application (Claude Code): https://code.claude.com/docs/en/desktop. Live doc, read 31 October 2026 (first 100,000 characters).
- Prompting Claude Fable 5: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc, read 31 October 2026.
- Prompting Claude Fable 5.1: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc, read 31 October 2026.
- Prompting Claude Opus 5.5: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 31 October 2026.
- Prompting Claude Opus 5: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc, read 31 October 2026.
- Equipping agents for the real world with Agent Skills: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. 16 October 2025 (updated 18 December 2025; page metadata shows a modification on 18 October 2026), read 31 October 2026.
- Improving skill-creator: Test, measure, and refine Agent Skills: https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills. 3 March 2026, read 31 October 2026.
- Skills explained: https://claude.com/blog/skills-explained. 5 March 2026, read 31 October 2026.
- Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents: https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more. 18 June 2026, read 31 October 2026.
- A complete guide to building skills for Claude (announcement): https://claude.com/blog/complete-guide-to-building-skills-for-claude. 29 January 2026, read 31 October 2026.
- The Complete Guide to Building Skills for Claude, landing page: https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude. Undated; only the intro is on the page, the rest is in chapters and a PDF. Read 31 October 2026.
- Same guide, chapter "Testing and iteration": https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/testing-and-iteration. Undated, read 31 October 2026.
- Same guide, chapter "Planning and design": https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/planning-and-design. Undated, read 31 October 2026.
- Same guide, chapter "Distribution and sharing": https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude/distribution-and-sharing. Undated, read 31 October 2026.
- Customize Claude Cowork: https://claude.com/resources/tutorials/customize-claude-cowork. Undated, read 31 October 2026.
- Use skills in Claude (help center): https://support.claude.com/en/articles/12512180-use-skills-in-claude. "Updated today", read 31 October 2026.
- What are skills? (help center): https://support.claude.com/en/articles/12512176-what-are-skills. "Updated today", read 31 October 2026.
- Get started with Claude Cowork (help center): https://support.claude.com/en/articles/13345190-getting-started-with-cowork. "Updated this week", read 31 October 2026.
- anthropics/skills README: https://github.com/anthropics/skills. Live repo, read 31 October 2026.
- skill-creator SKILL.md: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md. Live file, read 31 October 2026.
