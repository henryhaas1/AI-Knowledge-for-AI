# Feature map: skills, plugins, connectors, artifacts and scheduling

What each way of extending Claude does, in the Claude app (chat, Cowork, desktop) as Anthropic describes it on 9 November 2026: skills, plugins, connectors, artifacts, scheduled tasks, Dispatch and background work, the browser and computer use, and subagents from a user's point of view. Above all, it collects every rule Anthropic gives for choosing between them ("use X when..."). It matters for any project run with Claude (a history paper, a physics project, a class, a personal project, an app), because picking the wrong tool is the most common way to build something more complicated than it needs to be: a rule that belongs in instructions gets put in a skill, a fact that should live in a project gets pasted every time, or a task that should run on its own gets started by hand each week.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Scope notes. Projects get their own file (the "Projects, folders and workspaces" helper); this file mentions them only where Anthropic compares them with other features. Claude Code details (CLAUDE.md, hooks, the CLI, Claude Code's own scheduled tasks and routines) belong to the "Claude Code and coding projects" helper. This file builds on three files from 31 October 2026 in this set: `Skills.md`, `Hooks, permissions and hard rules.md` and `Subagents.md`. Where they already cover something, this file points to them instead of repeating it.

## Contents

- Findings
  - A. Choosing between features: Anthropic's decision rules (A1 to A9)
  - B. Skills, from a user's seat (B1 to B7)
  - C. Plugins (C1 to C6)
  - D. Connectors (D1 to D5)
  - E. Artifacts (E1 to E8)
  - F. Scheduled tasks, Dispatch and background work (F1 to F5)
  - G. The browser and computer use (G1 to G4)
  - H. Subagents, briefly (H1 to H2)
- A one-page "use X when" summary (helper's synthesis)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. Choosing between features: Anthropic's decision rules

#### A1. Anthropic's simplest split: connectors give access, skills give the method, plugins package both
- **What it says:** The claude.com docs page that compares the three says connectors give Claude access to a tool or data source (files, calendar, issue tracker, an internal API) so it can read from it and act in it. Skills are written instructions, optionally with scripts and reference files, that Claude loads when a task calls for them; use one "when you want Claude to follow your process for a task". Plugins are installable packages that can hold skills, connectors, commands you run by name, and agents Claude hands parts of a task to; use one when you want several of these installed and shared as one unit. You can still add a skill or a connector on its own. All three are added from the **Customize** page and are saved to your account, so you have them in chat on web, desktop and mobile, and Claude Code picks them up when you sign in there with the same account. The page names only plugins as loading in Cowork tasks; the connectors doc lists "connectors and plugins" for Cowork (D1), and `Skills.md` finding 3 covers skills in Cowork. Things added from the Claude Code command line stay on that one machine. In chat a plugin's skills, commands and connectors work; Cowork and Claude Code also run its agents.
- **Source:** Connectors, skills, and plugins, https://claude.com/docs/extend/overview.md, sections "Compare connectors, skills, and plugins" and "Where your connectors, skills, and plugins are available". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current live doc. Not tied to a model.
- **Bears on:** The first question for any project: is the gap that Claude can't see your material (connector), that it doesn't do the task your way (skill), or that you want the whole setup again somewhere else (plugin)? (helper's inference)

#### A2. The "Customize Claude" levels: context and tools first, then captured processes, then bundles
- **What it says:** The Academy tutorial now called "Customize Claude" sets out three levels.
  - **Level 1, your context and tools:** connectors, plus instructions at three levels: global instructions (every task), project instructions (only inside that project, on top of global ones), and organization instructions (set by an admin on Enterprise).
  - **Level 2, capture your process:** skills. Make one by running a workflow normally, then asking Claude to package what you just did into a skill; the built-in skill-creator captures the steps, templates and source locations.
  - **Level 3, bundle and share:** plugins, shown as connectors plus skills.
  - Its rule: "General rules go in Instructions; a repeatable process goes in a Skill." Instructions apply to every task; a skill is for one kind of task, loads only when relevant, and can be shared.
  - Its usual path: most people start with connectors and instructions, write a skill after running the same task a few times, and share it once a teammate asks how to set theirs up the same way.
  - Two add-ons: scheduled tasks (so a skill you wrote can run every weekday at 9am without you starting it) and artifacts (dashboards, trackers and comparison views that stay in the sidebar and can be refreshed from connectors).
- **Source:** Customize Claude, https://academy.claude.com/tutorials/customize-claude-cowork, sections "Level 1", "Level 2", "Level 3", "Where to go from here". Undated Academy tutorial, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. This is the same tutorial `Skills.md` finding 24 read on 31 October at claude.com/resources, and it now adds pointers to scheduled tasks and artifacts. (Project and organization instructions were already there on 31 October.) The page says instructions come at "two levels" but then lists three.
- **Bears on:** A sensible order for setting up any new project: write the standing rules first, connect what Claude needs to see, and only turn a process into a skill after you have done it by hand a few times. (helper's inference)

#### A3. When a skill is the wrong tool: one-off tasks, live data, and rules for every conversation
- **What it says:** The "Create custom skills" doc says a skill pays off when Claude does a task for you repeatedly and you want it done the same way every time, especially when you keep correcting Claude with the same instructions, or the work needs a reference file or script to come out right. A skill can also teach Claude how you use a connected tool (which project new issues go in, which labels to use). It lists three cases where a skill is wrong:
  - a one-off task: just describe it in the conversation;
  - live data from another service: that is a connector's job, because a skill can tell Claude how to use a connector but can't reach the service itself;
  - instructions for every conversation: put them in personal preferences or project instructions, because a skill loads only when a task matches.
  - Its starting tip: write the task in one sentence plus what a good result looks like; the sentence becomes the description and the rest the instructions.
- **Source:** Create custom skills, https://claude.com/docs/skills/how-to.md, section "Decide what skill to create". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** A rule that must hold in every chat of a project (for example, never inventing a source) belongs in instructions, not a skill, because a skill may never load. (helper's inference)

#### A4. The "Skills explained" table: skills, prompts, projects, subagents and MCP side by side
- **What it says:** The March 2026 post compares five features. Prompts are for one-time instructions and back-and-forth; they don't persist. Skills are for procedures or expertise you need repeatedly; they load as needed and can include code. Projects hold background knowledge that should inform every chat about one initiative; they are always loaded inside the project. Subagents are self-contained agents with their own context and tool permissions (Claude Code and the Agent SDK). MCP gives tool connectivity: "MCP connects Claude to data; Skills teach Claude what to do with that data." The post's worked example layers all five for a competitive-research job: a project holds the reports and instructions, connectors bring in live data, a competitive-analysis skill supplies the framework and a separate skill guides Claude around the company's Drive, subagents gather and analyse in parallel, and prompts steer the result.
- **Source:** Skills explained, https://claude.com/blog/skills-explained, comparison sections, table, and worked example. Published 5 March 2026, read 9 November 2026.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Published 5 March 2026. That it predates the Opus 5 and Fable 5 generations and plugins in Cowork is the helper's inference (see `Current models.md` for model dates). Nothing newer contradicts it. `Skills.md` finding 24 reported the projects and subagents rows; the MCP row, the table and the layered example are new here.
- **Bears on:** The features are layers, not rivals; a well-run project often uses several at once. (helper's inference)

#### A5. Projects store knowledge; skills perform tasks
- **What it says:** Two Academy pages draw the projects-versus-skills line.
  - **Claude 101, "Working with skills":** "projects store knowledge, skills perform tasks". Projects are knowledge hubs (specs, notes, research) available across every chat in the project. Skills are procedural: they set the steps and method for a task. They work together: a skill can draw on knowledge stored in a project. Its table: projects suit long-term context and reference material; skills suit repeatable workflows and consistent method.
  - **"Teach Claude your way of working using skills":** projects make sense when context builds up over time (a launch, research that builds on earlier findings), but a project's files exist only inside that project. Skills work in any chat, inside or outside projects. Custom instructions are general preferences that apply to everything; skills can hold far more detail (reference libraries, frameworks) and switch on only for the relevant kind of work.
- **Source:** Working with skills, https://academy.claude.com/courses/claude-101/working-with-skills, section "Skills vs. Projects". Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, section "Where Skills fit into how you work with Claude". Both undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current.
- **Bears on:** For a history paper, the sources and notes go in a project; the way you want each source summarised could be a skill used across every class (helper's inference). See the "Projects, folders and workspaces" file for projects in depth.

#### A6. In Claude Code: CLAUDE.md always, skills on demand, subagents isolated, hooks on events, MCP for tools
- **What it says:** Lesson 4 of the Academy course "Introduction to agent skills" sorts five Claude Code features. CLAUDE.md loads into every conversation (project-wide standards, constraints such as never modifying the database schema). Skills load on demand (task-specific expertise, procedures that would clutter every chat). Subagents run in a separate context and return results (use them to delegate, to give different tool access, or to keep work isolated). Hooks are event-driven (run on every file save, check before certain tool calls); skills are request-driven. MCP servers provide external tools, a different category from skills altogether. Its closing advice: "Don't force everything into skills when another option fits better", and combine them.
- **Source:** Skills vs. other Claude Code features, https://academy.claude.com/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features, sections "CLAUDE.md vs Skills", "Skills vs Subagents", "Skills vs Hooks", "Putting It All Together". Undated, read 9 November 2026. (The stand-alone tutorial "How skills compare to other Claude Code features" has the same video but no text on its page.)
- **Kind:** Academy course lesson
- **Current?** Current. Matches the Claude Code docs and June 2026 blog post already summarised in `Skills.md` findings 21 and 22 and `Hooks, permissions and hard rules.md` findings 1 to 5; the Academy adds no new rule, only a simpler framing.
- **Bears on:** The same split works outside code: always-true rules in the main instructions file, procedures in skills, side research in helpers, and anything that must never fail in an enforced setting. (helper's inference)

#### A7. When to turn something into a skill: you name the same format, tone and example twice
- **What it says:** The "Teach Claude your way" tutorial says "Creating a skill is an act of description." Its practice task gives three moves: name the format (the page's example: three sections for wins, blockers and priorities, at most three bullets each), set the tone and audience, and paste one real example you were happy with. Its rule of thumb: whenever you hand Claude work that matters, name the format, the tone and an example; when you catch yourself naming the same three for the same task twice, package them into a skill. It gives three situations where a skill helps: you have refined an approach through experience; quality depends on specific materials (templates, examples, assets); or setup needs many pieces put together. The agent-skills course ends the same way: the best skills come from real pain points, so start with the instructions you repeat most.
- **Source:** Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, sections "Recognizing when a skill will help your work" and "Practice: turn one task into a skill". Troubleshooting skills, https://academy.claude.com/courses/introduction-to-agent-skills/troubleshooting-skills, section "Course wrap-up". Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** Current.
- **Bears on:** A simple test for any project: don't build skills up front; wait until you notice yourself repeating the same correction. This matches the paste-it-a-third-time trigger in `Skills.md` finding 21. (helper's inference)

#### A8. Turn-by-turn work, handing work off, and building software; chat and Cowork are now one
- **What it says:**
  - **Claude 101, "How you'll work with Claude on your desktop":** work comes in three shapes. Turn by turn (the answer changes what you ask next; you want your judgment on every turn; it's quick). Handing off (several steps you'd normally do in order, output saved as finished files, work spanning your tools, or work that should run on a schedule or while you do something else). Building software (Claude Code). Note: a deck or doc on its own doesn't need a hand-off; it can be made as an artifact in any conversation.
  - **"Choosing between Claude Cowork or Chat":** use chat when you are still working out the goal and want to be present each turn; use a hand-off when there is a clear deliverable and the work touches your files or tools.
  - **Change since then:** the help article "Claude Cowork and chat are one Claude" says chat and Cowork are merging into one conversation with no mode to pick; Claude decides which tools to use. Rolling out to Pro, Max and Ultra (Team in beta; Enterprise when turned on). Once an account has it, it can't switch back. Global instructions have moved to **Instructions for Claude** in Settings. Its advice: describe the outcome, the output format and the inputs Claude needs, and stay involved for consequential actions.
- **Source:** How you'll work with Claude on your desktop, https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code, all sections. Choosing between Claude Cowork or Chat, https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat. Both undated, read 9 November 2026. Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude, "Updated over a week ago", read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; support article
- **Current?** The "three shapes" still hold, but the separate Chat and Cowork tabs are going away. The Claude 101 lesson already notes this.
- **Bears on:** The question shifts from which tab to use, to whether you are thinking with Claude or handing it a job. The second deserves a written outcome, format and inputs. (helper's inference)

#### A9. Inside a task, Claude reaches for the most precise tool first: connector, then browser, then screen
- **What it says:** The computer-use help article says "In Cowork, Claude uses the most precise tool first." The order is: (1) a connector if one exists (fastest and most reliable); (2) the browser, either the desktop app's built-in browser or your Chrome through Claude in Chrome; (3) computer use, clicking and typing in desktop apps. Pulling Slack messages through a connector takes seconds; doing it on screen is slower and more error-prone. The March 2026 blog post and the "Navigating the Claude desktop app" tutorial say the same.
- **Source:** Let Claude use your computer in Cowork, https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork, section on how Claude chooses. "Updated over a week ago", read 9 November 2026. Put Claude to work on your computer, https://claude.com/blog/dispatch-and-computer-use, published 23 March 2026, read 9 November 2026. Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, section "Your screen, through computer use (beta)", read 9 November 2026.
- **Kind:** Support article; Anthropic news; Academy tutorial
- **Current?** Current.
- **Bears on:** If a project depends on a website or app every week, a connector (if one exists) will be faster and more reliable than having Claude click through it. (helper's inference)

### B. Skills, from a user's seat

`Skills.md` (31 October) covers how skills load, the frontmatter limits, writing advice, testing, and the Claude Code side in depth. This section adds what the Academy and the newer claude.com docs say for an ordinary user.

#### B1. Four ways to make a skill: talk it through, package a finished task, record it, or write the files
- **What it says:**
  - **Through conversation:** open a new chat, say what skill you want, upload templates or examples, and answer Claude's questions (for example, when you'd use it and what makes output good). Give enough detail "that someone capable but unfamiliar could follow your approach." Claude reads its skill-creator skill, writes the SKILL.md, organises your materials, writes scripts for steps that must happen the same way each time, and gives you a file to save.
  - **After doing the task:** run the workflow normally, then ask Claude to package what you just did into a skill (A2).
  - **Record a skill (desktop app, Mac):** start it from the **+** menu, do the task once while saying what you're doing, choose **Done**, and Claude turns the recording into a skill. Don't type passwords or show private information while recording. Available on Pro, Max, Ultra and Team.
  - **Write it yourself:** make a folder with SKILL.md (and optional `references/`, `assets/`, `scripts/`), zip the folder itself (not its contents), and upload it under Customize > Skills.
  - Editing later: tell Claude the change (for example, add a step that flags a certain case) and it updates the skill in place.
- **Source:** How to create a skill with Claude through conversation, https://academy.claude.com/tutorials/how-to-create-a-skill-with-claude-through-conversation, steps 1 to 4. Skills: Teach Claude Cowork your way, https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks, "Build a skill with Claude". Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, "Record a skill" and "Good to know". Create custom skills, https://claude.com/docs/skills/how-to.md, "Package your skill". All read 9 November 2026.
- **Kind:** Academy tutorials; Academy course lesson; Anthropic docs
- **Current?** Current. "Record a skill" is new since 31 October (not in `Skills.md`). The conversation tutorial still says to find skills in "Settings > Capabilities > Skills", an older menu name; newer pages say Customize > Skills.
- **Bears on:** For a non-technical project (a class, a personal routine), recording or talking it through is the low-effort path; writing files by hand is for when you want full control. (helper's inference)

#### B2. What goes in a skill: instructions, references, assets, scripts; include only what the work needs
- **What it says:** The Cowork course lists four building blocks. Instructions (SKILL.md): written like a runbook for a new colleague. Assets: logos, templates, fonts, the raw materials. References: examples of good output, style guides, and past work that sets the standard to match. Scripts: small programs for the parts that must happen the same way every time. The mix should follow the work: some skills are only a SKILL.md. The docs add: mention each extra file at the step where Claude should open it; write script paths with `${CLAUDE_SKILL_DIR}`; never put passwords or API keys in a skill, because everyone you share it with gets its files, and use a connector instead so each person signs in with their own account. Best practices: keep each skill focused (several focused skills combine better than one big one); write a specific description using the words a request would use; start with plain instructions and add scripts only when a step needs code; show example inputs and outputs; test after each change.
- **Source:** Skills: Teach Claude Cowork your way, https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks, "What's inside a skill". Create custom skills, https://claude.com/docs/skills/how-to.md, "Add resources", "Add scripts", "Best practices". Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** Current.
- **Bears on:** References (examples of good output) are how a skill learns your quality bar; a skill for writing lab reports might hold one strong past report as its reference. (helper's inference)

#### B3. Testing a skill: check it loaded, compare with your example, then compare with and without the skill
- **What it says:**
  - **Did it load?** Open a new conversation, ask for the task the way you normally would, and look in Claude's thinking for a line saying it is reading or using your skill by name. If it isn't there, adjust the name or description, or mention the skill by name.
  - **Is it right?** Put the result next to the example you gave. Anything you'd still fix by hand is a line to sharpen in the skill.
  - **Is it better than no skill?** The Cowork lesson on evals: skill-creator writes two or more realistic prompts and produces a pair of outputs for each, one with your skill and one without. You review each pair, say specifically what is missing (name the missing section, rather than saying it isn't quite right), and Claude revises. Change one thing at a time. Most skills are ready after one or two rounds. The bar is that "the cases you care about pass meaningfully better than the baseline" and that you've named the cases the skill doesn't handle yet. If the first outputs already look great, stop.
  - **Surface matters:** in chat, skill-creator runs test prompts one at a time; in Cowork and Claude Code it also runs the no-skill baseline, runs in parallel, and reports pass rates, timing and token counts.
- **Source:** Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, "Check that your skill holds up". Validating skills for plugins, https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins, all sections. Create custom skills, https://claude.com/docs/skills/how-to.md, "Measure whether the skill improves the output". Read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson; Anthropic docs
- **Current?** Current. Extends `Skills.md` findings 12, 17, 18 and 26 with the user-level loop and the point that you can stop when the first outputs are already good.
- **Bears on:** Testing a skill means running it on realistic requests next to a version without it, and judging by eye; no code is needed. (helper's inference)

#### B4. Troubleshooting: almost always the description; then structure, look-alike skills, shadowing, runtime
- **What it says:** The last lesson of "Introduction to agent skills" gives a checklist.
  - **Not triggering:** Claude matches by meaning, so the request must overlap the description. Add phrases people actually say, and test variations.
  - **Not loading:** SKILL.md must sit inside a named folder and be spelled exactly SKILL.md; check YAML. In Claude Code, `claude plugin validate` (v2.1.233 or later) and `claude --debug` find problems.
  - **Wrong skill used:** two descriptions are too similar; make them distinct.
  - **Ignored:** a higher-priority skill with the same name wins (enterprise over personal, project and plugin); rename yours.
  - **Plugin skills missing:** check `/plugin` and `/reload-plugins` (Claude Code).
  - **Fails while running:** missing packages, scripts without execute permission, or backslashes in paths.
- **Source:** Troubleshooting skills, https://academy.claude.com/courses/introduction-to-agent-skills/troubleshooting-skills, all sections. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. Overlaps `Skills.md` findings 7 and 10; the shadowing and look-alike points are new there.
- **Bears on:** When a project has several skills, give each a name and description that couldn't be confused with another's. (helper's inference)

#### B5. `allowed-tools` pre-approves tools while a skill runs; it does not limit Claude to them
- **What it says:** The written lesson says every frontmatter field is optional in Claude Code and only `description` is recommended. `allowed-tools` pre-approves the listed tools so Claude can use them without asking, for the rest of the turn that invoked the skill; the grant clears when you send your next message. It does not take away other tools; edits still go through normal permissions. Listing `Bash` alone pre-approves all shell commands, so narrow it (for example `Bash(git status *)`). To remove tools while a skill is active, use the separate `disallowed-tools` field. `model` picks the model for the skill.
- **Source:** Configuration and multi-file skills, https://academy.claude.com/courses/introduction-to-agent-skills/configuration-and-multi-file-skills, sections "Skill Metadata Fields" and "Pre-approving tools with allowed-tools". Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current written text. The lesson's video transcript, on the same page, says the opposite (that `allowed-tools` "restricts which tools Claude can use"); see "Where sources disagree".
- **Bears on:** A skill is not a safety fence. To stop Claude doing something, use permissions or blocked tools, as `Hooks, permissions and hard rules.md` explains. (helper's inference)

#### B6. Managing skills in Customize > Skills, and reading a skill before you turn it on
- **What it says:** All your skills, including those that came inside plugins, are listed at **Customize > Skills**, grouped as Created by you, From your organization, Shared with you, and From Anthropic & Partners; **Discover** lists skills you can add. Turn one on from its row or its page; type `/` in the message box to pick one yourself. Skills shared with you or uploaded by you aren't reviewed by Anthropic, so open and read the SKILL.md and files before turning one on. A plugin's skills turn on and off with the plugin. Skills follow the Agent Skills open specification, so a skill can work in other tools that adopt it. Skills need **Code execution and file creation** turned on. The Claude 101 lesson adds: only install custom skills from trusted sources, and your uploaded skills stay invisible to colleagues until you share them.
- **Source:** Skills overview, https://claude.com/docs/skills/overview.md, sections "Find, turn on, and use skills", "Types of skills", "Use skills beyond Claude". Working with skills, https://academy.claude.com/courses/claude-101/working-with-skills, "Enabling Skills", "Security considerations". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. The four groups are a newer layout than the three sections in `Skills.md` finding 25. Plan lists differ between pages (see "Where sources disagree").
- **Bears on:** Treat a skill from someone else like any program you install: read it first. (helper's inference)

#### B7. Sharing skills: Team and Enterprise have Share and Publish; otherwise share through a plugin or a repository
- **What it says:** On Team and Enterprise plans, a skill's page has the same **Share** and **Publish to org** controls a plugin has. To install several skills, or a skill plus its connector, together, build a plugin. In Claude Code, three routes: commit skills to a repository's `.claude/skills/` (anyone who clones gets them), distribute a plugin through a marketplace, or (admins) deploy through managed settings, where enterprise skills override same-named personal and project skills (the video and the Troubleshooting lesson's picture also place plugin skills below). Subagents don't see skills you already used; a fresh subagent can still find and use skills through the Skill tool, and custom subagents can preload listed skills in full at start (built-in Explore and Plan don't preload).
- **Source:** Create custom skills, https://claude.com/docs/skills/how-to.md, "Share or package your skill". Sharing skills, https://academy.claude.com/courses/introduction-to-agent-skills/sharing-skills, all sections. Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. The subagent point updates the lesson's own video (which said built-in agents "can't access skills at all"); the written text is the corrected version. `Subagents.md` finding 2 covers what helpers see in more depth.
- **Bears on:** On a personal plan, the practical way to give a classmate or teammate a skill is a plugin file or a shared repository. (helper's inference)

### C. Plugins

#### C1. A plugin bundles skills, commands, connectors and agents; each app loads only the parts it supports
- **What it says:** A plugin packages skills, MCP connectors, commands and agents so you add them as one unit from **Customize > Plugins**. Component table: skills (chat, Cowork, Claude Code); commands (all three; in chat a command loads as a skill); connectors (all three); agents (Cowork and Claude Code only). So one plugin can do more in Cowork than in chat. A plugin is saved to your account for the organization you're in and appears in chat, in Cowork the next time you start a task, and in Claude Code the next time you start a session (run `/reload-plugins`). Adding a plugin doesn't connect anything: its **Connectors** tab shows each connector as Connected, Not connected, or Not added; the skills load either way, but a skill that needs a service can't reach it until its connector is connected. A connector marked "Runs in each session" runs on your computer and works in Claude Code and desktop Cowork sessions, not chat. Turn a plugin off with **Disable plugin**, or **Remove** it.
- **Source:** Plugins, https://claude.com/docs/plugins/overview.md, sections "Install a plugin", "Bundled connectors", "Use a plugin", "Compare what each plugin component adds", "Manage installed plugins". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. `Hooks, permissions and hard rules.md` finding 18 covers which plugin parts load per surface for hooks and settings; this page is the user-level view.
- **Bears on:** A plugin made for one project (say, a debate-prep setup) carries its skills everywhere you sign in, but its agents only work in Cowork or Claude Code. (helper's inference)

#### C2. Two shapes of plugin, and when to build one
- **What it says:** The Cowork course describes a plugin as a package of skills built around one job and names two shapes: an end-to-end process (each skill is one step of a larger workflow, such as a monthly close) and a team's most-used skills (independent jobs bundled so newcomers install one thing). "The expertise travels with the install, not the person." Build your own when no existing plugin fits; most teams start small, one skill for the most repetitive task, then another, and by three or four skills plus the connectors that matter it's worth sharing. The "build from scratch" tutorial names three reasons: your workflow doesn't map to an existing plugin, you want to capture how your team actually works, or you need Claude to coordinate a particular mix of tools. Skills inside a plugin can take inputs (`/close-package Europe`), run as scheduled tasks, and chain, with one skill's output feeding the next.
- **Source:** Plugins: Encode your team's expertise, https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist, "Key takeaways", "Two kinds of plugins", "Build your own plugin". How to build a plugin from scratch in Claude, https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork, "Why build from scratch", "What's inside a plugin". Undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current.
- **Bears on:** For one person, a plugin is mostly worth it when the same setup will be reused in a second project or handed to someone else (this matches the second-project trigger in `Skills.md` finding 21). (helper's inference)

#### C3. Building a plugin with Claude, and refining it on real work
- **What it says:** **Customize > Plugins > Add > Create with Claude** opens a conversation; even one sentence is enough to start, and Claude asks about your workflow, tools, standards and edge cases. Your knowledge and judgment calls become skills; your data sources become connectors. When it's done, it appears as a file card; **Save plugin** adds it to your account. Refining: use it on real work and tell Claude what's off; it updates the plugin for you to save again. Read through the files to spot gaps. Show Claude a finished deliverable you liked so it copies the structure. Keep skills focused, because focused skills with specific descriptions trigger more reliably than broad ones. Consider subagents when a workflow pulls from several tools at once or keeps running into context limits. Plugins are on all paid plans.
- **Source:** How to build a plugin from scratch in Claude, https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork, "How to create a plugin", "Refining your plugin", "Things to know". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current.
- **Bears on:** The same refine loop as skills: build roughly, use for real, fix what you notice. (helper's inference)

#### C4. Customizing an existing plugin: let Claude interview you, then ask what's still generic
- **What it says:** Open a plugin under **Customize > Plugins** and choose to customize it. Claude looks through your connected tools for signs of what you use, asks questions to confirm and fill gaps, rewrites the skills to name your tools and standards, adds matching connectors, and packages the result to save. Give it three things: your tools, how you work (what you call things, what counts as done), and reference documents (examples of finished work). A plugin is a folder of plain-text instruction files you can open and read. To find what's still generic, start another customize session and ask what placeholders are left. You can edit Anthropic's plugins and your own, but not one your organization manages or a teammate shared with you.
- **Source:** How to customize plugins in Claude, https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork, all sections. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current.
- **Bears on:** Starting from a ready-made plugin and adapting it is less work than building from nothing, when one exists for your kind of work. (helper's inference)

#### C5. Installing plugins safely: only directory plugins are reviewed, and some parts run on your computer
- **What it says:** You add plugins from **Discover** (Anthropic's marketplaces, the directory, and any your organization provides), **Add marketplace** (a Git repository of plugins), or **Upload plugin** (a `.zip` or `.plugin` file). Anthropic reviews directory plugins (automated checks and a security scan on every version, and a person reviews each new listing). That review doesn't cover plugins added from a marketplace URL or uploaded yourself, so add those only from sources you trust. A plugin's skills and commands are instructions Claude follows; in Cowork and Claude Code, its agents and hooks can run commands on your computer, and some connectors run programs locally.
- **Source:** Plugins, https://claude.com/docs/plugins/overview.md, sections "Before you add a plugin" and "Find and add a plugin". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Read a plugin before installing it, as with skills (B6). (helper's inference)

#### C6. Sharing a plugin, and keeping a shared one healthy
- **What it says:** Ways to share: send the `.plugin` file (teammates add it from **Customize > Plugins > Add**); host the folder in a GitHub repository set up as a marketplace so teammates get updates; or, on Team and Enterprise, use **Share** or hand it to whoever owns your organization's marketplace (a team lead, an enablement or operations owner, or IT). That owner chooses how it lands: Available, Installed by default, Required (the lesson's interactive also lists hidden); teammates can use but not edit it. Four habits for a shared plugin: one named owner who reviews changes and runs the evals; evals before every publish; specific names (not "meeting-prep" but "sales-customer-renewal-prep") to avoid clashes; and a review rhythm (quarterly to start) to retire what nobody runs.
- **Source:** How to customize plugins in Claude, https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork, "Share with your team". Share what you build with your team, https://academy.claude.com/courses/introduction-to-claude-cowork/share-what-you-build-with-your-team, "Distributing a plugin in your organization", "Habits worth keeping". Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** Current.
- **Bears on:** Even for a solo project, having one owner, testing before changing, and reviewing now and then is a good habit for any set of saved instructions. (helper's inference)

### D. Connectors

`Hooks, permissions and hard rules.md` findings 20 to 22 already cover per-conversation toggles, the Always allow / Needs approval / Blocked settings and how they behave in each approval mode. This section adds the user basics, trust labels, limits and usage advice.

#### D1. What a connector is: MCP-based access to a service, limited to what you can already see
- **What it says:** A connector links Claude to an outside app or service so it can find information there and act for you. Connectors run on the Model Context Protocol; the Claude 101 lesson calls MCP "like USB-C for AI". Two kinds: web connectors (cloud services such as Drive, Notion, Slack, Asana) and desktop extensions (local tools in the desktop app, such as Apple Notes, Messages, or local files). Where they work: claude.ai web (remote connectors, including interactive "MCP Apps"), desktop (remote plus local), mobile (remote), Claude Code (connectors from your claude.ai account) and Cowork. The help article says "Claude inherits each person's permissions from the connected service", so Claude can't open a file, channel or record you can't. Claude can bring in a connected app when it fits your request even if you don't name it. With many connectors (10 or more), the article suggests switching tool loading from Auto to On demand.
- **Source:** Get started with connectors, https://claude.com/docs/connectors/getting-started.md, intro and "Where connectors work". Connecting your tools, https://academy.claude.com/courses/claude-101/connecting-your-tools, "Key takeaways", "Desktop extensions", "Security and permissions". Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, overview and "How they work" ("Updated this week"). All read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson; support article
- **Current?** Current.
- **Bears on:** Connecting a school drive or a notes app means Claude works from the real files instead of pasted copies, but only those you can open yourself. (helper's inference)

#### D2. Adding and controlling a connector
- **What it says:** Open **Customize > Connectors**, choose **Discover**, pick one, select **Connect to Claude**, sign in to the service and approve the access it asks for; it then shows **Connected**. In each conversation, the **+ > Connectors** menu toggles whether Claude can use it there. Claude can ask for your approval before it uses one of the connector's tools; you choose **Allow once**, or **Always allow** to skip the prompt for that tool from then on. **Disconnect** signs Claude out but keeps the connector in your list; **Remove** takes it off your account. If access lapses, the row shows **Reconnect**. A simple test after connecting: ask Claude whether it can access that tool.
- **Source:** Get started with connectors, https://claude.com/docs/connectors/getting-started.md, sections "Add a connector from the directory", "Use the connector in a conversation", "Manage or disconnect a connector". Connect your tools to unlock a smarter, more capable AI companion, https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion, "Setting up your first connection". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy tutorial
- **Current?** Current. The Academy tutorial still calls the menu "Search and tools" > "Add connectors", an older name.
- **Bears on:** To keep a connector out of most chats, leave it connected but switched off per conversation, or block its write tools (see `Hooks, permissions and hard rules.md` findings 20 and 21 for which settings hold in which mode).

#### D3. Verified, Community and Custom labels, and what trust means
- **What it says:** Directory connectors carry a label. Verified: Anthropic tested its tools and it met the directory policy at review time; not a security audit, and the developer can change the tools afterwards. Community: screened before listing but not reviewed in depth; Anthropic doesn't control its tools; Claude shows a reminder before you connect. Custom: you added it yourself by URL; not reviewed. The label changes discovery, not power: a Community connector has the same access as any other once connected. The Community section adds "only connect to developers you trust". Safety advice for any third-party connector: connect only to servers from developers and organizations you trust, read the permission scopes when signing in, stay aware of prompt injection, and watch for unexpected changes. The help article adds: only connect services you trust and need.
- **Source:** Connector verification, https://claude.com/docs/connectors/verification.md, sections "Connector labels" and "Stay safe with third-party connectors". Live doc, read 9 November 2026. Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** Current.
- **Bears on:** Fewer connectors is safer; connect only what a project actually needs. (helper's inference)

#### D4. What connectors can't do
- **What it says:** They can't go beyond your own permissions in the source system. They can't override action limits an organization Owner has set. Custom connectors run from Anthropic's cloud, so a server that isn't reachable from the public internet fails unless network access is arranged. Free plans can add one custom connector. Connected services handle your data on their own systems under their own terms. A skill can't reach a service on its own; it needs a connector for that (A3).
- **Source:** Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, sections on plans, limits, and security ("Updated this week"). Create custom skills, https://claude.com/docs/skills/how-to.md, "Decide what skill to create". Read 9 November 2026.
- **Kind:** Support article; Anthropic docs
- **Current?** Current.
- **Bears on:** If a project needs data from a service with no connector, the fallbacks are the browser or computer use (A9, G1 to G3). (helper's inference)

#### D5. Using connectors well: name the tool and place, go step by step, combine sources
- **What it says:** The Academy tutorial's best practices: be specific about which tool and where ("Using Google Drive, search for the Q3 budget spreadsheet in the Finance folder", sample text) instead of a vague request to find a document; have a conversation rather than one giant request (check the calendar, then the related emails, then draft a reply), which helps prevent errors; combine tools for stronger workflows; and add context from several sources (share the style guide before asking for copy). The Claude 101 lesson's exercise makes one more point: a connection doesn't make Claude go looking on its own; it gives your request somewhere to point.
- **Source:** Connect your tools to unlock a smarter, more capable AI companion, https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion, "Best practices". Connecting your tools, https://academy.claude.com/courses/claude-101/connecting-your-tools, "Finding and connecting tools" (exercise description). Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** The tutorial is older in style (menu names) but the advice is general. Note it sits in some tension with the newer hand-off advice to describe the outcome and let Claude plan (A8, F5) (helper's inference); see "Where sources disagree".
- **Bears on:** Naming the exact folder or notebook saves Claude searching and lowers the chance it picks the wrong file. (helper's inference)

### E. Artifacts

#### E1. What an artifact is, and the kinds Anthropic lists
- **What it says:** An artifact is work Claude makes that opens beside the conversation, has its own page and link, can be edited by you and Claude, and can be shared. It is different from a downloadable file, an inline chart in the reply, or a "card" (weather, recipe, map). Kinds named on the help article and Academy:
  - **Claude Docs:** a document you, teammates and Claude write in at the same time (all plans).
  - **Claude Slides:** a deck to edit and present inside Claude (all plans).
  - **Claude Design:** designs, mockups, clickable prototypes, in your design system (all plans).
  - **Claude Dashboards (beta, paid plans):** charts and numbers from your data; each chart shows its query and when its data was last refreshed.
  - **Claude Motion (beta, Team and Enterprise):** an animated explainer, chart or walkthrough, downloadable as MP4.
  - **Custom (interactive) artifact:** a page built for your request, such as a tracker, quiz, planner or intake form.
  - A **design system** is something you set up so decks and designs come out in your colours, fonts and components; the help article doesn't list it as an artifact kind.
  - Artifacts need the **Cloud code execution and file creation** setting on (called **Create and edit files** in the updated Settings layout). On Enterprise, Docs, Slides and Design turn on by default on 15 October 2026, Dashboards stay off until an owner turns them on, and Motion is on by default for Team but off for Enterprise. Claude makes one when content is substantial and self-contained (typically over 15 lines), likely to be edited or reused, and understandable without the chat. Everything is saved on the **Artifacts** page in the sidebar.
- **Source:** What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, "Updated over a week ago". Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "What artifacts are", "Ask Claude for an artifact", "What your plan includes". Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude, "What a Claude response can look like". Claude Artifacts, https://claude.com/features/artifacts. All read 9 November 2026.
- **Kind:** Support article; Academy tutorials; Anthropic product page
- **Current?** Current. The artifact system was rebuilt in autumn 2026: artifacts made in chat before 16 September 2026 are "legacy" (they still work and can be published, but new ones can't be made), and Cowork "live artifacts" from before 19 August 2026 keep working but can't be edited in place. No first-party page names Sheets, Whiteboard or Tasks as artifact kinds (see "What first-party sources don't cover").
- **Bears on:** Pick the artifact kind by what the reader needs: a doc to read and comment on, slides to present, a tracker to use. (helper's inference)

#### E2. Building a custom artifact: describe the problem, let Claude interview you, then ask it to build
- **What it says:** Three steps: say what it's for and what gets in the way (the page's example: one place to see which launch tasks are behind, because they are scattered across three spreadsheets); let Claude ask questions first (who uses it, what it shows), or ask it to; then ask Claude directly to build it as an artifact. To change it: ask in the conversation for whole-artifact changes; for one spot, click **Comment**, click the spot, write the request and keep **Send to Claude** checked; before a big change, choose **Duplicate** from the title menu so you can compare or go back. Once you have one artifact, build the next from it ("Turn this Claude Doc into a six-slide deck", sample text). For a better first version: name the audience and purpose, attach an example and say what to take from it (for example, its structure but not its colours), use your design system, and put your house style in a skill so you don't repeat it.
- **Source:** Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Create your first custom artifact", "Change what Claude built". Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Get a better first version", "Edit it yourself or ask Claude", "Save your process for making artifacts". Undated, read 9 November 2026.
- **Kind:** Academy tutorials
- **Current?** Current (written for the post-September 2026 artifacts).
- **Bears on:** A study tracker, a lab-data table, or a quiz for a class are natural custom artifacts. (helper's inference)

#### E3. Artifacts that keep data: tell Claude what to save, and check whether storage is shared
- **What it says:** On paid plans, a custom artifact can save what people enter; tell Claude what to keep (the page's example: the checkmarks on a tracker). Saved entries survive later changes Claude makes to the artifact. Storage comes in two kinds: personal (each person's data private) and shared (everyone sees the same data); the first use of shared storage shows a confirmation. Limit: 20 MB per artifact, text only. New artifacts don't need publishing to store data; unpublishing a legacy artifact deletes its stored data. Check whether an artifact uses shared storage before typing anything sensitive. Once an artifact saves entries, you can ask Claude about them in the chat (for example, a summary of what was added this week), load rows from a spreadsheet, or clear old entries. An artifact can also offer downloads (for example a spreadsheet of entries), and editors in your organization can upload files to it.
- **Source:** What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, storage section. Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Save what people enter", "Download and upload files in the artifact", "Ask Claude about your team's entries". Read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current.
- **Bears on:** A tracker artifact can hold a project's running data (reading log, experiment results) between sessions, but it is text-only and capped, so it isn't a file store. (helper's inference)

#### E4. Connectors and Claude inside artifacts work through each viewer's own account
- **What it says:** An artifact can read from and act in tools you've connected (calendar, Asana, Slack). "Each person connects their own tools, even on a shared artifact": a viewer without access to a source sees an error there, not your data. You can also add Claude into the artifact (for example a button that drafts a weekly update); each person's use counts toward their own plan, and new artifacts ask permission the first time they use Claude. The Claude Code artifacts page explains the same model for pages Claude Code publishes: the page declares which connectors it may call, each viewer approves before the first call, and actions the page offers (posting a message) run on the account of whoever presses the button.
- **Source:** Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Use your connected tools in the artifact", "Add Claude to your artifact". Share session output as artifacts, https://code.claude.com/docs/en/artifacts, "Pull live data with MCP connectors" and "How connector calls work for viewers". Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic docs
- **Current?** Current.
- **Bears on:** A shared artifact never hands your connections to someone else; each person sees only what they could see anyway. (helper's inference)

#### E5. Sharing an artifact: private until shared, viewers see the page and comments but not your chat
- **What it says:** Other people can't open an artifact until you click **Share** and choose who and what they can do. People you invite need a Claude account. Everyone sees the artifact and its comments, not your conversation with Claude. In docs, decks and designs, editors work at the same time and see each other's changes; Claude keeps working on it when anyone with edit access asks. "Anyone with the link" lets people outside your organization or not signed in open it, but parts that use connectors don't work for them. On Team and Enterprise, links stay inside the organization unless an Owner turns on external sharing. Export: docs to Word, PDF, Markdown or Google Docs; slides to PowerPoint, PDF or Google Slides; designs to zip, PDF, PowerPoint or HTML; Motion to MP4. In an HTML export of a custom artifact, saving, Claude and connectors stop working; to run it yourself, ask Claude for the code and build it in Claude Code.
- **Source:** Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Share, collaborate, and export". Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Share your artifact with your team", "Use your artifact outside Claude". What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, export section. Claude Artifacts, https://claude.com/features/artifacts, sharing section. Read 9 November 2026.
- **Kind:** Academy tutorials; support article; Anthropic product page
- **Current?** Current.
- **Bears on:** Sharing an artifact with a teacher or partner shows the work, not the conversation behind it. (helper's inference)

#### E6. Numbers that change: a doc is a snapshot; use a dashboard or custom artifact for live data
- **What it says:** A doc shows numbers as they were when Claude pulled them; you can ask again for the latest. For numbers that stay current, ask for a dashboard or a custom artifact that reads from your connected tools. The 8 October 2026 announcement says Dashboards suit quick, exploratory questions; you can click any number to see the query behind it or ask Claude to explain it; for deeper analysis, send the dashboard to a BI tool. Motion is built as code that animates text, charts, shapes and images, so wording, numbers and timing stay editable; it doesn't use a video-generation model. Type `/motion` to start one.
- **Source:** Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Build from the conversation". Build live dashboards and animate explainers with Claude, https://claude.com/resources/articles/dashboards-and-motion, published 8 October 2026. Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic news (resources article)
- **Current?** Current; both features are in beta.
- **Bears on:** Choose by whether the reader needs today's numbers or a fixed record. (helper's inference)

#### E7. Save your artifact-making process as a skill
- **What it says:** To make the same kind of artifact repeatedly, describe your process once and Claude writes it as a skill: where the notes or numbers come from, which artifact kind, who reads it, and what to check before sending. The page's sample request asks for a Monday status-deck skill that pulls last week's updates from a named tool, makes a five-slide Claude Slides deck for team leads, and checks each number against its source before finishing.
- **Source:** Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Save your process for making artifacts". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current.
- **Bears on:** Skills and artifacts combine: the skill holds the method, the artifact is the output. (helper's inference)

#### E8. Claude Code can publish artifacts too (pointer)
- **What it says:** Claude Code publishes a live single-page artifact to a private claude.ai link when terminal text is the wrong medium (annotated diffs, dashboards, side-by-side options, a progress checklist kept current during a long task). Each publish is a version; you choose which version viewers see. Limits: one self-contained page, no backend, 16 MiB rendered. Comments sent to Claude can be read and answered. Claude Code can also start from the Slides, Design or Docs templates (`/slides`, `/design`).
- **Source:** Share session output as artifacts, https://code.claude.com/docs/en/artifacts, sections "When to use an artifact", "Update an artifact", "Page constraints", "Start from a Slides, Design, or Docs template". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (cites Claude Code versions up to v2.1.281).
- **Bears on:** Details belong to the "Claude Code and coding projects" file; noted here so the feature map is complete.

### F. Scheduled tasks, Dispatch and background work

#### F1. Scheduled tasks: describe a task once, Claude runs it on a cadence, each run a fresh session
- **What it says:** Create one by describing the task and how often in any conversation (new experience), or from **Scheduled** in the sidebar, then **New task**: **Create with Claude** (it asks clarifying questions, then shows name, schedule and purpose to confirm) or **Set up manually** (name, prompt, approval mode, frequency, and optionally model and working folder). Cadences: hourly, daily, weekly, weekdays, or manual. Each run is its own session with fresh context, so it works from the latest state of your files and tools. Tasks can use connectors, skills, installed plugins, and files saved to your Claude account (plus local folders when they need them). From **Scheduled** you can see past and upcoming runs, edit the prompt or cadence, pause, resume, delete, or run now. Available on all paid plans.
- **Source:** Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork, "Updated this week", read 9 November 2026. Delegating and scheduling tasks in Claude Cowork, https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork, transcript, read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current help article. The help article doesn't mention the `/schedule` command, which Academy pages describe.
- **Bears on:** Because each run starts fresh, everything the task needs must be in its prompt, its skills or its files; it won't remember the chat where you set it up. (helper's inference)

#### F2. Where scheduled tasks run changed on 6 October 2026: remotely, unless they need your computer
- **What it says:** The help article: scheduled tasks run remotely, so they run on time even when your computer is asleep or the app is closed. "If a scheduled task requires local files or apps, it will only run locally." On Pro, Max and Ultra, tasks created before 6 October that run on your computer keep running there. The cloud-versus-local article adds that the "Only on your computer" option in Settings > General was removed on 6 October 2026. The Cowork course lesson gives the same split (connector-only tasks run remotely; tasks needing your files or apps run on your computer, and if it's asleep the task runs when you're back, with a note that it was late). The cloud-versus-local article says new Cowork sessions on Pro, Max and Ultra all run in the cloud since 6 October 2026; a cloud task that needs a local file fetches a copy of just that file through the desktop app, and only while the app is open.
- **Source:** Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork. What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, "Scheduled tasks". Use Claude Cowork on web, desktop, and mobile, https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile, "Updated over a week ago". All read 9 November 2026.
- **Kind:** Support articles; Academy course lesson
- **Current?** Current. The older Academy tutorial video (F1) still says the computer must be awake and the app open; see "Where sources disagree".
- **Bears on:** A weekly task that only reads a connected drive can run with the laptop shut; one that reads a folder on the laptop needs it on and the app open. (helper's inference)

#### F3. Good habits for scheduled work: do it once first, start with drafts, test on copies
- **What it says:** The natural path is to do the task once, check the output, then type `/schedule` to turn that exact process into a recurring one. Ideas: a Friday weekly review, a monthly roll-up from spreadsheets, a morning briefing from your calendar and notes. The safety lesson adds: until you trust a scheduled task, have it draft for your review rather than send; run its first time against a copy of the data, then point it at the real folder. In a project, scheduled tasks belong to the project and run with its context each time. Pair with skills: a skill you've written can run every weekday without you starting it (A2).
- **Source:** What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks. Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Set up so mistakes can't reach what matters", "Write prompts that leave no room for the wrong action". Standing context: Global instructions and projects, https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context, "Projects". Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current.
- **Bears on:** A recurring job (weekly study plan, a deadline check) is safest set to draft and report, not to act. (helper's inference)

#### F4. Dispatch: one long-running thread that plans and runs child tasks; now closed to new users
- **What it says:** The docs page: Dispatch is a long-running agent you talk to in one conversation; it splits an outcome into child tasks, runs each as a separate Cowork session (knowledge work, in a project you name or the default) or Code session (coding work), and shows results in the sidebar. "Dispatch is for work you want to start and come back to later." Child tasks don't start their own children. States: Running, Awaiting input, Awaiting answer, Completed, Error, Archived. A permission request you don't answer within ten minutes is denied and the task continues without that action. From the mobile app you can start work that runs on your desktop, which must be awake with the app open. The help article adds: one thread that never resets; push notifications when a task finishes or needs approval; it gives your phone indirect control of your desktop, so enable it only if you're comfortable with everything Claude could do, not just what you intend. The help article says Dispatch is in limited beta on some Pro, Max and Ultra plans and isn't open to new users, and that to keep Claude working while your computer is off you should start a cloud session instead. The unified-experience article: "Dispatch isn't available to new users." It adds that existing users can keep using it for now.
- **Source:** Run tasks in the background with Dispatch, https://claude.com/docs/cowork/guide/dispatch, live doc. Assign tasks from anywhere in Claude Cowork, https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork, "Updated over a week ago". Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude. Put Claude to work on your computer, https://claude.com/blog/dispatch-and-computer-use, 23 March 2026. All read 9 November 2026.
- **Kind:** Anthropic docs; support articles; Anthropic news
- **Current?** Being wound down for new users. The docs page doesn't yet say so.
- **Bears on:** For a new user, the current route for starting a job and walking away is a cloud task or a scheduled task, not Dispatch. (helper's inference)

#### F5. Background work in the new experience: cloud tasks keep going; local work needs the desktop app
- **What it says:** In the unified experience, cloud tasks continue after you close the laptop or leave the page; several can run at once; tasks using local files or apps need Claude Desktop open. Tasks started on desktop appear in the mobile app, where you can watch, answer questions, redirect or start new ones. The Cowork course's three patterns of work worth handing off: multi-step, file-based, and multi-tool. You can steer mid-task (add a forgotten source) without restarting. A task started on the web or phone reaches connectors, not folders on your computer, and a task stays where it started. For new tasks that must run only on your computer, the cloud-versus-local article points to Claude Code in the desktop app. Usage: agentic tasks generally use more of your plan than a quick question.
- **Source:** Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude, "What Claude Can Do", "Usage". What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, "What makes a task right for Claude Cowork", "Work away from your desk". Delegating and scheduling tasks in Claude Cowork, https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork. Use Claude Cowork on web, desktop, and mobile, https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile, "What changed for Pro, Max, and Ultra plans on October 6" > "If you want tasks to run on your computer". Read 9 November 2026.
- **Kind:** Support articles; Academy course lesson; Academy tutorial
- **Current?** Current.
- **Bears on:** A project whose files live only on one laptop ties every background job to that laptop; a project whose files live in a connected service or on the Claude account doesn't. (helper's inference)

### G. The browser and computer use

#### G1. Claude in Chrome: the bridge to websites with no connector, using your signed-in Chrome
- **What it says:** Claude in Chrome works inside your own Chrome through an extension, so it can read and act on pages behind your logins (dashboards, portals, internal tools). It can't sign in for you; you log in once and it works in that session. Three modes: Manually approve, Automatically approve (default in the Cowork side panel; each action gets a safety check), and Skip all approvals (only when you fully trust everything in the task). On some sites it asks per action: Allow this action (safest), Always allow on this site, or Decline. Always needs your approval: changing permissions, granting authorizations, entering sensitive information, permanent deletions; it also asks before downloading files. Never allowed: purchases or financial transactions, creating accounts, handling card or ID data, downloading from untrusted sources, modifying system files, and following instructions found in emails or web content. Plans: Pro, Max, Ultra, Team, Enterprise.
- **Source:** Claude in Chrome permissions guide, https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide, "Updated yesterday". Claude in Chrome, https://academy.claude.com/courses/introduction-to-claude-cowork/claude-in-chrome, "Key takeaways", "A few watch-outs". Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** The help article is current. The lesson's video transcript mentions Sonnet 4.5, so the video is old; the written takeaways are general.
- **Bears on:** The lesson's advice, "Be deliberate about what you give Claude access to on the web", matters because, signed into your accounts, Claude sees what you see.

#### G2. The built-in browser versus Claude in Chrome
- **What it says:** The built-in browser is a panel inside the desktop app, with its own tabs, history and logins, separate from your Chrome (it never sees your Chrome tabs, bookmarks or passwords). Logins you make there are remembered across sessions on that computer; you can import logins site by site (banking, email and single sign-on sites unchecked by default). Use the built-in browser to hand off the web part of a task and keep working; use Claude in Chrome when the work is on a page in front of you, with accounts you're already signed into (it needs the extension). If you already use Claude in Chrome it stays the default; change it in **Settings > Cowork > Preferred browser**. Both ask before acting on a new site, block high-risk sites, and run safety checks; prompt injection is reduced, not eliminated. Anthropic strongly advises against either for financial accounts, medical information or other people's personal data. The desktop app must be open and online for the built-in browser.
- **Source:** Use the built-in browser in Claude Cowork, https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork, "Updated today". Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, "Websites". Read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current (new since 31 October; not in earlier research).
- **Bears on:** The built-in browser keeps Claude's web work separate from your personal browser, which limits what it can stumble into. (helper's inference)

#### G3. Computer use: Claude clicks and types in desktop apps, as the last resort
- **What it says:** When no connector or browser route fits, computer use lets Claude open apps, click and type. It asks permission before each app; investment and crypto apps are off-limits by default; you can add apps to a blocklist. On macOS 15 or later it works in background windows by default and asks before taking the full screen. Requirements: latest Claude Desktop, **Enable computer use** in Settings, computer awake with the app open. Beta on Pro, Max and Ultra (not Team or Enterprise), Mac and Windows. Advice: don't grant banking, health or government apps; close sensitive files first because Claude sees the screen; start with simple research or organising tasks rather than complex multi-step workflows; actions in one app can open others (a link in email opens in Chrome); prompt-injection safeguards are imperfect; you can stop Claude at any time. Limits: slower than connectors, complex tasks sometimes need a second try.
- **Source:** Let Claude use your computer in Cowork, https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork, "Updated over a week ago". Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, "Your screen, through computer use (beta)". Read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current (beta).
- **Bears on:** Useful for software with no connector (a school portal app, a lab-data program), but slow and the riskiest of the three routes. (helper's inference)

#### G4. Working safely when Claude can act: folder, wording, and three checks while it runs
- **What it says:** The Cowork safety lesson: the folder you point Claude at is the biggest safety lever, so use a dedicated working folder (not Documents or Desktop), back up anything irreplaceable somewhere Claude can't reach, and test new workflows on copies. Be specific with destructive verbs (for example, say to remove a section from the draft but keep the file, rather than just "cut") and name the bounds (for example, draft only and message no one). While it runs: read the plan, watch for Claude touching files or sites you didn't mention, and read every confirmation prompt instead of clicking through. Don't use Cowork for regulated workflows that need an audit trail (Cowork activity isn't captured in audit logs or data exports; the Compliance API returns transcripts only on Enterprise), for anything you wouldn't let a smart colleague do unsupervised ("Claude can prepare; you ship."), or for highly sensitive personal data outside what your IT team has approved. Claude always asks before permanently deleting files (see `Hooks, permissions and hard rules.md` finding 23).
- **Source:** Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, all sections. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current.
- **Bears on:** Applies to every project where Claude can write files or act in tools. (helper's inference)

### H. Subagents, briefly

`Subagents.md` covers subagents in depth (what they see, cost, reviewers). Two user-level points from the Academy are new.

#### H1. In the Claude app, subagents are background helpers that plugins and Cowork use for big or multi-source jobs
- **What it says:** In Cowork, for a big job Claude can split work across background helpers running in parallel, each with its own context, and hand back one deliverable. A plugin can include subagents (for example a research helper and a drafting helper) that a skill can start for one part of the work. The plugin tutorial says to consider them when a workflow pulls from several tools at once or keeps hitting context limits. Agents in a plugin run in Cowork and Claude Code, not chat (C1).
- **Source:** How you'll work with Claude on your desktop, https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code, "Handing work off to Claude". Plugins: Encode your team's expertise, https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist, "Key takeaways". How to build a plugin from scratch in Claude, https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork, "Refining your plugin". Read 9 November 2026.
- **Kind:** Academy course lessons; Academy tutorial
- **Current?** Current.
- **Bears on:** Users usually don't build subagents by hand in the app; they come with plugins or Claude starts them itself. (helper's inference)

#### H2. The Academy's one-question rule: "does the intermediate work matter?"
- **What it says:** The last lesson of "Introduction to subagents" (a Claude Code course): if you need only the final result, delegate; if you need to see and react to the steps, keep the work in the main thread. Good uses: research where you want the answer, not the journey; code reviews, because Claude reviews code better when it is presented as written by someone else (a helper doesn't carry the history of writing it); and tasks that need a different system prompt (for example a copywriting helper with its own voice rules). Bad uses: expert personas (telling a helper it is a Python expert adds nothing Claude doesn't already know); chains where each step depends on the last (information gets lost in handoffs); and test runners that hide the full output you need.
- **Source:** Using subagents effectively, https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively, all sections. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current, though written for Claude Code; applying it outside code is the helper's inference. Consistent with `Subagents.md` findings 14, 15 and 17; the Academy wording and the points about expert personas and test runners are new there.
- **Bears on:** A fresh-eyes review of an essay or lab report is a good helper job; a step-by-step proof where each step depends on the last is not. (helper's inference)

## A one-page "use X when" summary (helper's synthesis)

This table is the helper's own summary of the findings above, in Anthropic's terms. It is a reading aid, not a rule.

| You want... | Use | Anthropic's words or source |
|---|---|---|
| A one-time request, or to think something through turn by turn | Just prompt in the conversation | A3, A4, A8 |
| A rule or preference that applies to everything you do | Instructions for Claude (global) | A2, A3, A5 |
| A rule or background that applies to one stream of work, plus its files | Project (instructions and knowledge) | A2, A4, A5; see the projects file |
| Claude to do a repeated task your way (format, tone, steps, checks) | Skill | A2, A3, A7; "a repeatable process goes in a Skill" |
| Claude to see or act in another service | Connector | A1, A3, D1; "MCP connects Claude to data" |
| A website or app with no connector | Built-in browser or Claude in Chrome, then computer use | A9, G1 to G3 |
| Several skills and connectors installed and shared as one | Plugin | A1, C1, C2 |
| Work that should happen on a schedule without you | Scheduled task (often running a skill) | A2, F1 to F3 |
| A long job you start and come back to | A cloud task (Dispatch for existing users only) | F4, F5 |
| Output people read, present, use or edit together | Artifact (doc, slides, design, dashboard, motion, custom) | E1 to E6 |
| Live numbers rather than a snapshot | Dashboard or custom artifact reading connectors | E6 |
| Side research or a fresh-eyes review where you only need the result | Subagent | H2 |
| A rule that must never break | Enforced settings (blocked tools, permissions, hooks), not a skill | B5; `Hooks, permissions and hard rules.md` |

## Changes since the 31 October research

- **Chat and Cowork are merging.** A help article now describes one conversation with no mode to choose, rolling out to Pro, Max and Ultra. Global instructions moved to **Instructions for Claude** in Settings (A8). Earlier files speak of "Cowork" as separate.
- **Cowork runs in the cloud by default since 6 October 2026** (Pro, Max, Ultra), and scheduled tasks run remotely unless they need local files or apps (F2). `Hooks, permissions and hard rules.md` finding 20 already said Cowork tasks run in the cloud; this confirms the date and adds that the "Only on your computer" option was removed.
- **Dispatch is closed to new users** (F4).
- **The "Customize Claude" tutorial** (cited in `Skills.md` finding 24 at its old claude.com address) now points to scheduled tasks and artifacts (A2).
- **Skills:** "Record a skill" exists in the Mac desktop app (B1); Customize > Skills now groups skills four ways (B6); the Academy's agent-skills course corrected `allowed-tools` to "pre-approves, doesn't restrict" (B5) and corrected what subagents can do with skills (B7).
- **Artifacts were rebuilt** (legacy cut-off 16 September 2026); Dashboards and Motion launched in beta on 8 October 2026; Docs, Slides and Design are on every plan (E1, E6). Not covered in the 31 October files.
- **The built-in browser** in the desktop app is a new alternative to Claude in Chrome (G2).
- **New models released today.** Anthropic announced Claude Fable 5.2 and Claude Mythos 5.2 on 9 November 2026 (launch post in Sources). This file doesn't depend on any one model; other helpers cover models.

## Where sources disagree

- **Do scheduled tasks need your computer on?** The Academy tutorial "Delegating and scheduling tasks in Claude Cowork" (video transcript) says the computer must be awake and the app open. The help article, the Cowork course lesson and Claude 101 say tasks run remotely unless they need local files or apps (F2). The tutorial is older; the help article is current.
- **`allowed-tools`: restrict or pre-approve?** In "Configuration and multi-file skills", the video transcript says the field "restricts which tools Claude can use"; the written lesson on the same page says it pre-approves without limiting, and points to `disallowed-tools` for removing tools (B5). The written text is the correction.
- **Can built-in subagents use skills?** The "Sharing skills" video says Explore, Plan and Verify "can't access skills at all"; the written lesson says built-in agents don't preload skills but a fresh subagent can still invoke skills through the Skill tool (B7).
- **Which plans have skills?** "Teach Claude your way" lists Free, Pro, Max, Ultra, Team and Enterprise, and Claude 101 says skills are on all plans. The claude.com Skills overview says Pro, Max, Team and Enterprise. ("Skills.md" finding 25 noted a similar split.)
- **Dispatch requirements.** The docs page says Pro or Max, macOS or Windows, and doesn't mention the closure. The help article says Pro, Max or Ultra, adds Linux, and says it's closed to new users (F4).
- **Computer use plans.** Claude 101 says "research preview on Pro and Max"; the help article says beta on Pro, Max and Ultra. The March 2026 blog says computer use is a research preview for Pro and Max subscribers, supported on macOS and Windows.
- **Web search toggle.** "Getting started with Claude" says web search is on by default for Free, Pro, Max and Ultra, off by default on Team and Enterprise until an admin turns it on, and can be turned off; the unified-experience article says there is no toggle and Claude searches when useful. Likely the old and new experiences.
- **Connector advice: step by step or hand off the whole job?** The connectors tutorial advises breaking complex tasks into steps (D5); the Cowork pages advise describing the whole outcome and letting Claude plan (A8, F5). They fit different modes: turn-by-turn chat versus hand-off.
- **Older menu names** linger in some Academy pages ("Settings > Capabilities > Skills", "Search and tools > Add connectors", "Settings > Extensions") while newer pages use Customize.

## What first-party sources don't cover

- **Sheets, Whiteboard and Tasks as artifact kinds.** The main chat's brief listed them, but no Anthropic page found names them. Searched: "Claude artifacts Sheets Whiteboard Tasks artifact type" (claude.com, anthropic.com, support.claude.com); the artifacts help article; claude.com/features/artifacts; the claude.com docs index (llms.txt), which has no general artifacts pages; Academy search for dashboards and Motion. Observation, not a source: in this helper's session, the artifacts server's catalog of artifact types listed Data, Design, Design System, Docs and Slides. A "sheet" is mentioned there only as something the Claude Docs service can hold. Treat as unconfirmed.
- **Video-only tutorials.** "What are skills?", "Creating your first skill", "Configuration and multi-file skills", "Sharing skills", "Troubleshooting skills", "How skills compare to other Claude Code features" and "Getting started with connectors" have only a title and a video on their tutorial pages. The matching course lessons carry the text, and those were used instead.
- **Limits on scheduled tasks** (how many, how often, run caps) and **notification settings** for scheduled tasks: the help article gives none.
- **Background helpers in plain chat:** the plugin pages say plugin agents run only in Cowork and Claude Code. No page found says whether Claude starts its own background helpers in an ordinary chat in the new unified experience.
- **Guidance for students or solo users** on choosing between these features: all decision rules are written for knowledge workers and teams. Nothing first-party is aimed at schoolwork. Searched the Academy for "student" content: "AI Fluency for students" exists but wasn't in scope for this topic.
- **How skills behave in the new unified experience** versus old Cowork (for example, whether `!` command lines or frontmatter limits changed): not stated. See `Skills.md` findings 3 and 4 for the 31 October picture.

## Sources

All read 9 November 2026.

- Customize Claude (Academy tutorial): https://academy.claude.com/tutorials/customize-claude-cowork. Undated.
- Teach Claude your way of working using skills (Academy tutorial): https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills. Undated.
- How to create a skill with Claude through conversation (Academy tutorial): https://academy.claude.com/tutorials/how-to-create-a-skill-with-claude-through-conversation. Undated.
- What are skills? (Academy tutorial, video only): https://academy.claude.com/tutorials/what-are-skills. Undated.
- Configuration and multi-file skills (Academy tutorial, video only): https://academy.claude.com/tutorials/configuration-and-multi-file-skills. Undated.
- Sharing skills (Academy tutorial, video only): https://academy.claude.com/tutorials/sharing-skills. Undated.
- Troubleshooting skills (Academy tutorial, video only): https://academy.claude.com/tutorials/troubleshooting-skills. Undated.
- How skills compare to other Claude Code features (Academy tutorial, video only): https://academy.claude.com/tutorials/how-skills-compare-to-other-claude-code-features. Undated.
- Introduction to agent skills (Academy course page): https://academy.claude.com/courses/introduction-to-agent-skills. Undated.
- Configuration and multi-file skills (course lesson): https://academy.claude.com/courses/introduction-to-agent-skills/configuration-and-multi-file-skills. Undated.
- Skills vs. other Claude Code features (course lesson): https://academy.claude.com/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features. Undated.
- Sharing skills (course lesson): https://academy.claude.com/courses/introduction-to-agent-skills/sharing-skills. Undated.
- Troubleshooting skills (course lesson): https://academy.claude.com/courses/introduction-to-agent-skills/troubleshooting-skills. Undated.
- How to build a plugin from scratch in Claude (Academy tutorial): https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork. Undated.
- How to customize plugins in Claude (Academy tutorial): https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork. Undated.
- Getting started with connectors (Academy tutorial, video only): https://academy.claude.com/tutorials/getting-started-with-connectors. Undated.
- Connect your tools to unlock a smarter, more capable AI companion (Academy tutorial): https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion. Undated.
- Build and share tools in Claude with custom artifacts (Academy tutorial): https://academy.claude.com/tutorials/build-custom-artifacts-with-claude. Undated (refers to artifacts made before 16 September 2026).
- Collaborate with your team in Claude artifacts (Academy tutorial): https://academy.claude.com/tutorials/intro-to-artifacts. Undated.
- Getting started with Claude (Academy tutorial): https://academy.claude.com/tutorials/getting-started-with-claude. Undated.
- Delegating and scheduling tasks in Claude Cowork (Academy tutorial): https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork. Undated.
- Choosing between Claude Cowork or Chat (Academy tutorial): https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat. Undated.
- Navigating the Claude desktop app (Academy tutorial): https://academy.claude.com/tutorials/navigating-the-claude-desktop-app. Undated.
- Introduction to Claude Cowork (Academy course page): https://academy.claude.com/courses/introduction-to-claude-cowork. Undated.
- What Claude Cowork can do for you (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks. Undated.
- Standing context: Global instructions and projects (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. Undated.
- Skills: Teach Claude Cowork your way (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks. Undated.
- Plugins: Encode your team's expertise (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist. Undated.
- Claude in Chrome (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/claude-in-chrome. Undated (video names Sonnet 4.5).
- Best practices for working safely (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model. Undated.
- Validating skills for plugins (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins. Undated.
- Share what you build with your team (course lesson): https://academy.claude.com/courses/introduction-to-claude-cowork/share-what-you-build-with-your-team. Undated.
- Claude 101 (Academy course page): https://academy.claude.com/courses/claude-101. Undated.
- Working with skills (Claude 101 lesson): https://academy.claude.com/courses/claude-101/working-with-skills. Undated.
- Connecting your tools (Claude 101 lesson): https://academy.claude.com/courses/claude-101/connecting-your-tools. Undated.
- How you'll work with Claude on your desktop (Claude 101 lesson): https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code. Undated.
- Introduction to subagents (Academy course page): https://academy.claude.com/courses/introduction-to-subagents. Undated.
- Using subagents effectively (course lesson): https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively. Undated.
- Connectors, skills, and plugins: https://claude.com/docs/extend/overview.md. Live doc, undated.
- Plugins: https://claude.com/docs/plugins/overview.md. Live doc, undated.
- Skills overview: https://claude.com/docs/skills/overview.md. Live doc, undated.
- Create custom skills: https://claude.com/docs/skills/how-to.md. Live doc, undated.
- Get started with connectors: https://claude.com/docs/connectors/getting-started.md. Live doc, undated.
- Connector verification: https://claude.com/docs/connectors/verification.md. Live doc, undated.
- Run tasks in the background with Dispatch: https://claude.com/docs/cowork/guide/dispatch. Live doc, undated.
- claude.com docs index: https://claude.com/docs/llms.txt. Live, undated (used to find pages).
- Use connectors to extend Claude's capabilities (help center): https://support.claude.com/en/articles/11176164. "Updated this week".
- Schedule recurring tasks in Claude Cowork (help center): https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork. "Updated this week".
- Claude Cowork and chat are one Claude (help center): https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude. "Updated over a week ago".
- Assign tasks from anywhere in Claude Cowork (help center): https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork. "Updated over a week ago".
- Use Claude Cowork on web, desktop, and mobile (help center): https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile. "Updated over a week ago".
- What are artifacts and how do I use them? (help center): https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them. "Updated over a week ago".
- Claude in Chrome permissions guide (help center): https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide. "Updated yesterday".
- Let Claude use your computer in Cowork (help center): https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork. "Updated over a week ago".
- Use the built-in browser in Claude Cowork (help center): https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork. "Updated today".
- Skills explained (Claude blog): https://claude.com/blog/skills-explained. 5 March 2026.
- Put Claude to work on your computer (Claude blog): https://claude.com/blog/dispatch-and-computer-use. 23 March 2026.
- Build live dashboards and animate explainers with Claude (resources article): https://claude.com/resources/articles/dashboards-and-motion. 8 October 2026.
- Claude Artifacts (product page): https://claude.com/features/artifacts. Undated.
- Introducing Claude Fable 5.2 and Claude Mythos 5.2 (Anthropic news): https://www.anthropic.com/claude-fable-and-mythos-5-2. 9 November 2026 (used only for the release date).
- Share session output as artifacts (Claude Code docs): https://code.claude.com/docs/en/artifacts. Live doc, undated (mentions Claude Code up to v2.1.281).
