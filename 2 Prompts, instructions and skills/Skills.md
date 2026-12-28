# Agent Skills and other ways to package procedures for Claude

What skills are, how they load, where they work (Claude app, Cowork with a linked folder, Claude Code, API), Anthropic's advice on writing and testing them, and how Anthropic says to choose between a skill, CLAUDE.md, a subagent, a slash command, a plugin, or a plain file Claude is told to read.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

## Findings

### A. What skills are and how they load

#### 1. A skill is a folder whose name and description are always loaded; the body loads only when the skill is used
- **What it says:** A skill is a directory with a SKILL.md file (YAML frontmatter plus Markdown instructions) and optional extra files and scripts. Loading happens in three levels. (1) The `name` and `description`, about 100 tokens per skill, sit in the system prompt from the start. (2) The SKILL.md body, which the page sizes at under 5k tokens, is read only when a request matches the description. (3) Bundled reference files are read only when needed. Scripts are run, and only their output enters context. The description is what Claude matches requests against, so it has to say both what the skill does and when to use it. Limits: `name` up to 64 characters (lowercase, numbers, hyphens; cannot contain "anthropic" or "claude"); `description` up to 1,024 characters; no XML tags. The page says skills are available on every model.
- **Source:** Agent Skills overview, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, sections "How Skills work" (Levels 1 to 3 and the summary table), "Skill structure", "Availability". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Not tied to a model. The page mentions the Ultra plan and Managed Agents, so it is recent. The same three-level design appears in the engineering post of 16 October 2025 (finding 20).

#### 2. Custom skills don't sync between surfaces, and each surface runs them differently
- **What it says:**
  - **Claude app (claude.ai):** custom skills are uploaded as a ZIP and need code execution. Network access depends on user or admin settings.
  - **Claude Code:** reads skills from `~/.claude/skills/` (personal) and `.claude/skills/` (project), with full network access. The pre-built document skills are not included there.
  - **API:** custom skills are uploaded through `/v1/skills` and run inside the code execution container, with no network access and no installing packages at runtime.
  - The page states plainly: "Custom Skills do not sync across surfaces". Skills are not covered by Zero Data Retention.
  - Security: use only skills you wrote or got from Anthropic, and audit any others like installed software.
- **Source:** Agent Skills overview (as above), sections "Where Skills work", "Limitations and constraints > Cross-surface availability", "Runtime environment constraints", "Security considerations". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The surface details are current. The page's claim that the Claude app has no organization sharing is contradicted by newer help pages (see "Where sources disagree").

#### 3. Cowork, the Claude app's agent mode, loads the skills enabled on the claude.ai account, not skills from the computer's skill folder
- **What it says:**
  - Cowork sessions (interactive and scheduled) and cloud sessions don't read `~/.claude/skills/` on the computer. They load the skills enabled for the claude.ai account, synced at the start of the session.
  - Skills are managed from **Customize** in the Desktop app sidebar or in the claude.ai skills settings. To make a personal skill available in Cowork, turn it on for the claude.ai account.
  - The Desktop app page says the same: Cowork takes its skills, plugins and connectors from the Customize configuration, which syncs through the claude.ai account.
  - Desktop scheduled tasks (not Cowork) run locally on the computer and do load `~/.claude/skills/`.
  - In a project's cloud thread, skills committed to a repository's `.claude/skills/` aren't available.
  - Neither page says whether Cowork reads a `.claude/skills/` folder inside the linked folder (see "What first-party sources don't cover").
- **Source:** Extend Claude with skills, https://code.claude.com/docs/en/skills, section "Use skills in Cowork and cloud sessions". Desktop application, https://code.claude.com/docs/en/desktop, sections "Extend Claude Code" and "Use skills". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The pages cite Claude Code versions up to v2.1.309.

#### 4. Skills uploaded to claude.ai (and so used in Cowork) accept only six frontmatter fields, and some Claude Code features don't run there
- **What it says:**
  - Claude Code accepts many frontmatter fields: `disable-model-invocation`, `user-invocable`, `context: fork`, `agent`, `model`, `effort`, `paths`, `hooks`, and more.
  - claude.ai uploads, the Skills API, and `package_skill.py` from anthropics/skills accept only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`. Any other key fails the upload with a hard error. Enabling a personal skill for Cowork means uploading it to claude.ai, so the same limit applies.
  - In a Cowork session on the desktop, every `!` command line in a skill (which runs a shell command when the skill loads) is replaced with a placeholder, as it is for every skill supplied there.
  - Dynamic context injection doesn't work in claude.ai chat or through the API.
- **Source:** Extend Claude with skills (as above), sections "Frontmatter reference > Using skill frontmatter outside Claude Code" and "Skills synced from claude.ai > How Claude Code handles the body of a synced skill". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 5. In Claude Code, slash commands are now skills; a skill can be started by the user, by Claude, or both
- **What it says:**
  - Custom commands have been merged into skills: .claude/commands/x.md and .claude/skills/x/SKILL.md both create `/x`, and the page recommends skills for new work.
  - By default both the user and Claude can invoke a skill. `disable-model-invocation: true` makes it user-only and removes its description from Claude's context. `user-invocable: false` makes it Claude-only.
  - The page sorts skill content into reference content (conventions and knowledge applied alongside the work) and task content (step-by-step instructions for one action, often user-invoked).
  - When to create one: when you keep pasting the same instructions into chat, or when a CLAUDE.md section has become a procedure.
- **Source:** Extend Claude with skills (as above), sections "Skills and custom commands" (intro area), "Control who invokes a skill" (invocation table), "Types of skill content". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 6. Once loaded, a skill stays in the chat as one message and isn't re-read; after compaction only its start may survive
- **What it says:**
  - The loaded SKILL.md stays in the conversation across turns, and Claude Code doesn't re-read the file. The page's advice is to "write guidance that should apply throughout a task as standing instructions" rather than one-time steps.
  - After auto-compaction, the most recent use of each skill is re-attached, keeping only its first 5,000 tokens, within a shared budget of 25,000 tokens. Older skills can be dropped entirely.
  - Troubleshooting adds three points:
    - Put the most important instructions near the top.
    - Invoke the skill again after compaction.
    - Move a rule that must hold every time into a hook.
- **Source:** Extend Claude with skills (as above), sections "Skill content lifecycle" and "Troubleshooting > Claude stops following a skill". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Claude Code harness behaviour; Cowork is built on it).

#### 7. When many skills are installed, descriptions can be cut short
- **What it says:**
  - The skill listing always shows every name. Descriptions share a character budget of 1% of the model's context window, and when the listing overflows some descriptions are dropped, along with the keywords Claude needs for matching.
  - The combined `description` and `when_to_use` text is cut at 1,536 characters, so the page says to put the key use case first.
  - `/skill-doctor` reports what each skill costs in context and how often it is used.
- **Source:** Extend Claude with skills (as above), sections "Frontmatter reference" (description row), "Troubleshooting > Skill descriptions are cut short", "Find unused skills". Live doc, read 31 October 2026. (The end of the "cut short" section was truncated in the fetch.)
- **Kind:** Anthropic docs
- **Current?** Current.

### B. Writing skills: Anthropic's best practices

#### 8. Be concise and assume Claude is already very smart
- **What it says:**
  - The context window is shared, so for every line ask whether Claude really needs that explanation. The page's default assumption is that Claude is already very smart.
  - Its iteration example has the author tell Claude to cut an explanation of something Claude already knows.
  - Keep the SKILL.md body "under 500 lines for optimal performance". Move detail into separate files linked straight from SKILL.md, one level deep, because Claude may only partly read files reached through nested links.
  - Give reference files over 100 lines a table of contents at the top.
- **Source:** Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, sections "Core principles > Concise is key", "Skill structure > Progressive disclosure patterns", "Avoid deeply nested references", "Structure longer reference files with table of contents", "Evaluation and iteration > Develop Skills iteratively with Claude". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Undated and not tied to a model version. Its examples mention August 2025, so it was written in the Claude 4 era or later. Nothing newer contradicts it, and the Claude Code skills page repeats the 500-line figure.

#### 9. "Degrees of freedom": match how specific a skill is to how fragile the task is
- **What it says:** High freedom (plain text guidance) suits tasks where several approaches are valid and context decides, such as a code review. Medium freedom (pseudocode or a script with parameters) suits a preferred pattern with some room to vary. Low freedom (exact scripts, with an instruction not to change the command) suits fragile, error-prone operations. The page's analogy is a narrow bridge with cliffs on both sides (needs exact guardrails) against an open field (needs only a general direction).
- **Source:** Skill authoring best practices (as above), section "Core principles > Set appropriate degrees of freedom". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Undated and not tied to a model. Consistent with the newer Fable 5 remark that older skills are too prescriptive (finding 15).

#### 10. Descriptions decide triggering: third person, specific, with the words a user would say
- **What it says:**
  - Best practices: write the description in the third person, because it is injected into the system prompt and a mixed point of view can cause discovery problems. Name what the skill does and when to use it, with key terms. Vague descriptions (for example, one that only says it helps with documents) are listed as bad. Prefer gerund names (`processing-pdfs`) and avoid vague ones (`helper`, `utils`).
  - skill-creator adds that Claude currently tends to undertrigger skills, so descriptions should be made a little pushy.
  - The Claude Code troubleshooting section says: if a skill doesn't trigger, check its keywords and invoke it by name; if it triggers too often, make the description more specific or make the skill user-only.
- **Source:** Skill authoring best practices (as above), sections "Skill structure > Naming conventions" and "Writing effective descriptions". skill-creator SKILL.md (finding 18), section "Write the SKILL.md". Extend Claude with skills, "Troubleshooting > Skill not triggering / Skill triggers too often". Read 31 October 2026.
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Undated, current live docs. The undertriggering note is in the current skill-creator file.

#### 11. Workflows, checklists and validation loops for multi-step tasks; scripts for the fragile parts
- **What it says:**
  - For complex tasks, give sequential steps and a checklist Claude can copy and tick off. Build in a feedback loop (run the validator, fix, repeat) and a plan-validate-execute pattern for batch or high-stakes changes.
  - Pre-written utility scripts are more reliable than code Claude generates, and save tokens. Say whether Claude should run a script or read it.
  - Scripts should handle errors themselves rather than leaving them to Claude.
  - Avoid time-sensitive wording (put old ways in a collapsed "old patterns" section). Use one term for each concept throughout. Give a default with an escape hatch rather than many equal options.
- **Source:** Skill authoring best practices (as above), sections "Workflows and feedback loops", "Content guidelines", "Common patterns", "Advanced: Skills with executable code", "Anti-patterns to avoid". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Undated. Nothing newer contradicts it. Note the tension with finding 13 and with the Opus 5 advice against explicit verification steps (30 October notes).

#### 12. Test skills: build evaluations first, compare against a run without the skill, use a fresh Claude to test
- **What it says:**
  - **Best practices:** write evaluations before long documentation. Run Claude without the skill on representative tasks, write three scenarios that test the gaps, measure a baseline, then write minimal instructions and iterate. The page notes there is not yet a built-in way to run these evaluations.
  - **"Claude A / Claude B":** one Claude helps write and refine the skill; a fresh Claude with the skill loaded does real tasks; observed failures feed back into the skill.
  - **What to watch for:** unexpected paths through the files, missed references, over-reliance on one section, and ignored bundled files.
  - **Claude Code page:** seeing a skill trigger only shows Claude found it, not that it worked. Run realistic prompts in fresh sessions with and without the skill, because leftover context from writing the skill will hide gaps in the written instructions.
- **Source:** Skill authoring best practices (as above), sections "Evaluation and iteration > Build evaluations first", "Develop Skills iteratively with Claude", "Observe how Claude navigates Skills". Extend Claude with skills, section "Evaluate and iterate on a skill". Read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The Claude Code page now points to automated tools (skill-creator, `claude plugin eval`).

#### 13. Claude Code's skills page says to state what to do, not narrate why; the CLAUDE.md test applies to skills too
- **What it says:**
  - Keep the skill body concise, because once loaded every line is a cost on every later turn. The page says to state what to do rather than narrate how or why, and to apply the same conciseness test as for CLAUDE.md.
  - The Claude Code best-practices page adds that skills should hold team procedures and knowledge a more capable model still can't know. Its note: "only write down what Claude can't find on its own".
- **Source:** Extend Claude with skills (as above), section "Types of skill content" (final paragraph). Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, section "Put team procedures in skills". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. See "Where sources disagree" on "don't narrate why" against "explain the why".

#### 14. Skills are instructions, not guarantees; anything that must happen every time belongs in a hook or permission
- **What it says:**
  - The best-practices page sorts instructions into kinds. Prompts, CLAUDE.md and skills Claude picks up itself are non-deterministic: Claude decides. Hooks, deny rules, managed settings, and skills only the user can start are enforced by the harness.
  - Most of the time it advises letting Claude decide, since most guidelines have exceptions.
  - The features overview says a "never do X" instruction in CLAUDE.md or a skill "is a request, not a guarantee".
- **Source:** Best practices for Claude Code (as above), section "Deterministic and non-deterministic instructions". Extend Claude Code (features overview), https://code.claude.com/docs/en/features-overview, tab "Hook vs Skill". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

### C. Older skills and newer models

#### 15. "Skills written for older models are too prescriptive": stated once, on the Fable 5 page, for Fable 5 and Mythos 5
- **What it says:**
  - In the Fable 5 page's "Recommended scaffolding changes" section, the bullet on refactoring existing prompts and skills says: "Skills developed for prior models are often too prescriptive for Claude Fable 5". It adds that such skills can degrade output quality, that older instructions should be removed if default performance is better, and that Fable 5 does a good job of updating skills as it works.
  - The same page's "Strong instruction following" section says most behaviours can be steered with a brief instruction rather than a list.
  - It also says to audit existing skills and system prompts for "reflection or show-your-thinking instructions", because instructions to echo or explain internal reasoning as response text might trigger a `reasoning_extraction` refusal.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, sections "Recommended scaffolding changes" and "Strong instruction following". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Claude Fable 5 and Mythos 5 (the page doesn't cover Fable 5.1). See finding 16 for what the newer pages say.

#### 16. The pages for the current models don't repeat the claim
- **What it says:**
  - **Prompting Claude Opus 5.5:** never mentions skills. It says Opus 5 prompts should work without changes and that the Opus 5 patterns remain a reasonable starting point.
  - **Prompting Claude Fable 5.1:** mentions skills only once, saying skills that ask the model to write out its reasoning may be declined with the `reasoning_extraction` category. It says Fable 5 prompts should work on Fable 5.1 without changes. Separately, it says to remove leftover lines that suppress narration or formatting, written for earlier models.
  - **Prompting Claude Opus 5:** mentions skills only in the same reasoning-extraction warning. It says to remove explicit verification instructions and legacy verification scaffolding.
  - So the "too prescriptive" claim is first-party and not withdrawn, but the only explicit statement is for Fable 5 and Mythos 5. For Opus 5.5 it applies only by inference.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, intro. Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, intro note and sections "Ask for user-facing progress updates", "Formatting in chat". Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, sections "Reasoning in the response" and "Task scope and over-verification". Live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** These are the newest model pages (Opus 5.5, Fable 5.1).

#### 17. Some skills become unnecessary as models improve; evals show when
- **What it says:**
  - The post separates two kinds of skill. "Capability uplift" skills give Claude something it can't do, or can't do consistently. "Encoded preference" skills sequence steps Claude can already do to match a team's process.
  - Uplift skills may become less necessary as models improve. If the base model passes the evals without the skill, "The skill isn't broken; it's just no longer necessary." Preference skills last longer, but are only as valuable as their fit with the real workflow.
  - It suggests the line between a skill (how) and a specification (what) may blur as models improve.
  - Benchmark mode is meant to be rerun after model updates.
- **Source:** Improving skill-creator: Test, measure, and refine Agent Skills, https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills, sections on the two kinds of skills, evals, benchmark mode and "Looking ahead". Published 3 March 2026.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Written before Opus 5 and Fable 5 (names no model). Nothing newer contradicts it.

### D. Anthropic's public skills repo and skill-creator

#### 18. skill-creator: explain the reasons instead of rigid MUSTs, keep it lean, generalise rather than overfit, test against a baseline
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
- **Current?** Current file (485 lines). The commit date couldn't be read, but the Claude Code docs and the 3 March 2026 post point to it as the current tool.

#### 19. The anthropics/skills repo: examples, a template and the spec, offered as demonstrations
- **What it says:**
  - **Contents:** example skills (creative and design, development, enterprise communication, and the document skills docx, pdf, pptx, xlsx), a `template` skill, and `spec` (the Agent Skills specification).
  - **Installing:** it can be added to Claude Code as a plugin marketplace. The examples are already available to paid claude.ai plans.
  - **Caveat:** "These skills are provided for demonstration and educational purposes only". Claude's behaviour may differ from what the skills show, so test them in your own environment.
- **Source:** anthropics/skills README, https://github.com/anthropics/skills, README sections on the skill sets, "Try in Claude Code, Claude.ai, and the API", disclaimer. Commit dates not visible; read 31 October 2026.
- **Kind:** Anthropic GitHub
- **Current?** Live repo.

#### 20. Anthropic's engineering post: start from evaluation, structure for scale, think from Claude's view, iterate with Claude
- **What it says:** Introduces skills and progressive disclosure. It lists four practices for building skills:
  1. Start with evaluation: find gaps on representative tasks first.
  2. Structure for scale: split large files and keep paths that are rarely used together apart.
  3. Think from Claude's perspective: watch real use, especially the name and description.
  4. Iterate with Claude: ask Claude to write its successful approaches and mistakes into the skill, and to reflect when it goes off track.

  Its long-term aim is agents that write and evaluate their own skills.
- **Source:** Equipping agents for the real world with Agent Skills, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills, sections "Developing and evaluating skills" and "The future of Skills" (headings as reported by the fetch). Published 16 October 2025; updated 18 December 2025 (open standard); page metadata shows a later modification on 18 October 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written in the Claude 4.x era. Later pages (best practices, skill-creator) extend it without contradicting it.

### E. Choosing between skills, CLAUDE.md, subagents, commands, plugins and plain files

#### 21. Anthropic's comparison: CLAUDE.md for "always" facts, skills for procedures and reference needed sometimes, subagents for isolated work, plugins for packaging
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
- **Current?** Current.

#### 22. Anthropic's 18 June 2026 post: procedures belong in skills, not CLAUDE.md
- **What it says:**
  - The post compares seven ways to steer Claude Code: CLAUDE.md, rules, skills, subagents, hooks, output styles, and an appended system prompt. It compares them by when they load, whether they survive compaction, context cost, and authority.
  - Under "When to use each method" it flags a 30-line procedure in CLAUDE.md as a misplacement and says "Procedures belong in skills."
  - It says a real guardrail must be deterministic (hooks and permissions).
  - Subagents suit work whose intermediate output you won't reuse. Skills suit procedures you want to watch and steer step by step.
- **Source:** Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents, https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more, sections "The seven methods for delivering instructions", "When to use each method". Published 18 June 2026; author shown as Michael Segner.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Recent (June 2026). Names no model in the body.

#### 23. A line in CLAUDE.md telling Claude to read another file works only if Claude decides to open it; imports load at start and don't save context
- **What it says:**
  - The memory page, on an older workaround: with a CLAUDE.md that tells Claude in words to read AGENTS.md, "Claude sees AGENTS.md only if it decides to open the file". It recommends an `@` import instead.
  - `@path` imports load in full at start with the CLAUDE.md that imports them, so they help organisation but don't cut context cost.
  - The page also says to move a multi-step procedure out of CLAUDE.md into a skill or a path-scoped rule.
  - Auto-memory topic files are an example of plain files Claude reads on demand with its normal file tools.
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, sections "When to add to CLAUDE.md", "Write effective instructions", "Import additional files", "AGENTS.md > Remove an earlier AGENTS.md workaround", "Auto memory > How it works". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current.

#### 24. In the Claude app and Cowork: instructions for general rules, skills for repeatable processes, plugins to bundle; Projects are always-on background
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
- **Current?** Current help pages. The "Skills explained" post is from March 2026.

### F. Sharing and saving skills in the Claude app

#### 25. Personal skills are private until shared; Team and Enterprise add sharing, an organization library and admin provisioning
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
- **Current?** Current (help pages updated this week).

#### 26. The building-skills guide's testing advice: trigger tests, function tests, comparison with a baseline; iterate on one hard task first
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
- **Current?** January 2026, before Opus 5 and Fable 5. It says the skill-creator does not run automated test suites, which the 3 March 2026 update changed (finding 17).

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
  - The prompting best practices (30 October notes) and the Fable 5 page (its section "Give the reason, not only the request") also favour giving reasons.
  - The Claude Code page's concern is recurring token cost; the others' concern is generalisation.
- **Pushy descriptions or precise ones?** skill-creator says to make descriptions a little pushy because Claude undertriggers. The best-practices page and the Claude Code troubleshooting section stress specificity, and making a description more specific when a skill triggers too often. Not a direct contradiction, but the two point in different directions.
- **Organization sharing in the Claude app.**
  - The platform overview says claude.ai custom skills belong to each user alone, cannot be centrally managed by admins, and have no org-wide distribution.
  - The help article (updated this week), "What are skills?" and the guide's distribution chapter describe owner provisioning, an organization library, and person-to-person sharing on Team and Enterprise (since 18 December 2025).
  - The help pages are newer and more specific; the overview appears out of date on this point.
- **"Be specific and actionable" against "too prescriptive".** The building-skills guide (January 2026) says to be specific and actionable, with exact commands. The Fable 5 page says older skills are often too prescriptive. The best-practices "degrees of freedom" section reconciles them: be exact where the task is fragile, loose where judgment matters.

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
