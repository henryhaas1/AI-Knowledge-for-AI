# Feature map: skills, plugins, connectors, artifacts and scheduling

What each way of extending Claude does, in the Claude app (chat, Cowork, desktop) as Anthropic describes it: skills, plugins, connectors, artifacts, scheduled tasks, Dispatch and background work, the browser and computer use, and subagents from a user's point of view. Above all, it collects every rule Anthropic gives for choosing between them ("use X when..."). It matters for any project run with Claude (a history paper, a physics project, a class, a personal project, an app), because picking the wrong tool is the most common way to build something more complicated than it needs to be: a rule that belongs in instructions gets put in a skill, a fact that should live in a project gets pasted every time, or a task that should run on its own gets started by hand each week.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. On 28 December 2026 new findings were added and every older one was checked again; its "Current?" line says what changed.

Scope notes. Projects get their own file (the "Projects, folders and workspaces" helper); this file mentions them only where Anthropic compares them with other features. Claude Code details (CLAUDE.md, hooks, the CLI, Claude Code's own scheduled tasks and routines) belong to the "Claude Code and coding projects" helper. The exception is section I, on making and publishing a plugin or mod, which is mostly about Claude Code. This file builds on three files from 31 October 2026 in this set: `Skills.md`, `Hooks, permissions and hard rules.md` and `Subagents.md`. Where they already cover something, this file points to them instead of repeating it.

## In short
As of 2026-12-28.

1. **Pick the feature by what's missing.** If Claude can't reach something, add a connector. If it can reach it but doesn't do the job your way, write a skill. If you want several of these together, use a plugin. For a one-off, just ask. (A1, A3)
2. **Make a skill once you've typed the same instructions twice.** One simple way is to do the job with Claude, get it right, then ask Claude to save it as a skill. If Claude doesn't use it later, rewrite the description in words you'd really say. (A7, B1, B4)
3. **Look inside a plugin or skill before you add it.** Anthropic's checks on the plugins in its directory are mostly automatic, and they don't cover ones you upload or add from a web address (some Enterprise organizations scan those). Some plugins can run commands on your computer. In Claude Code, typing the full install command now skips the review step; type the plugin's name alone to see it first. (B6, C5, C8, C11)
4. **If an action matters, such as sending email, set that connector tool to "Always ask".** In Auto mode, "Needs approval" can run without asking you. Not every account has the setting yet. (D8)
5. **Before you share an artifact, look for data Claude copied into it.** Everyone who can open it can read that. And don't treat "personal" entries in someone else's artifact as hidden from its owner. If it has to last, give it an owner, and use a Data artifact or a custom one with live data for numbers that change, because a document is a snapshot. (E6, E10, E11, E15)
6. **For a scheduled task that must run on time, don't attach a folder on your computer.** Without one, a new task runs in the cloud; with one, it needs your computer awake and the app open. Do the job once with Claude first, and have it draft, not send: tasks Claude sets up for you usually start in Auto, which doesn't stop to ask. (F3, F6)
7. **If you used Dispatch, save its memory and chats now.** It was retired in December 2026, and the copy and download buttons are promised for at least 30 days after your notice, not for good. (F7)
8. **When importing logins into Claude's built-in browser, clear the banking and email sites.** They now start selected. (G5)
9. **Use screen control last, and keep backups.** Connectors are faster and more reliable. Through an app you approve, computer use can delete files outside your chosen folders without Cowork's usual question. (A9, G4, G6)
10. **To give other people a plugin you made, start with your own marketplace.** It's one file in a git repository, with no review. Anthropic's directory needs a paid plan, a public GitHub repository and passing checks, and Claude Code's docs say it refuses hooks, local servers and mods unless your organization is Verified. If you set a version number, raise it with every release, or people won't get the new code. (I8, I10, I11, I13, I14)

## Contents

- Findings
  - A. Choosing between features: Anthropic's decision rules (A1 to A10)
  - B. Skills, from a user's seat (B1 to B8)
  - C. Plugins (C1 to C12)
  - D. Connectors (D1 to D12)
  - E. Artifacts (E1 to E16)
  - F. Scheduled tasks, Dispatch and background work (F1 to F11)
  - G. The browser and computer use (G1 to G6)
  - H. Subagents, briefly (H1 to H2)
  - I. Making and publishing your own plugin or mod (I1 to I17)
- A one-page "use X when" summary (helper's synthesis)
- Changes between 31 October and 9 November
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. Choosing between features: Anthropic's decision rules

#### A1. Anthropic's simplest split: connectors give access, skills give the method, plugins package both
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, skills, plugins | see: D6
- **What it says:** The claude.com docs page that compares the three says connectors give Claude access to a tool or data source (files, calendar, issue tracker, an internal API) so it can read from it and act in it. Skills are written instructions, optionally with scripts and reference files, that Claude loads when a task calls for them; use one "when you want Claude to follow your process for a task". Plugins are installable packages that can hold skills, connectors, commands you run by name, and agents Claude hands parts of a task to; use one when you want several of these installed and shared as one unit. You can still add a skill or a connector on its own. All three are added from the **Customize** page and are saved to your account, so you have them in chat on web, desktop and mobile, and Claude Code picks them up when you sign in there with the same account. The page names only plugins as loading in Cowork tasks; the connectors doc lists "connectors and plugins" for Cowork (D1), and `Skills.md` finding 3 covers skills in Cowork. Things added from the Claude Code command line stay on that one machine. In chat a plugin's skills, commands and connectors work; Cowork and Claude Code also run its agents.
- **Source:** Connectors, skills, and plugins, https://claude.com/docs/extend/overview.md, sections "Compare connectors, skills, and plugins" and "Where your connectors, skills, and plugins are available". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current live doc. Not tied to a model. **28 December 2026:** The page still says it. One line has blurred since: a connector can now bring its own skills too (D6).
- **Bears on:** The first question for any project: is the gap that Claude can't see your material (connector), that it doesn't do the task your way (skill), or that you want the whole setup again somewhere else (plugin)? (helper's inference)

#### A2. The "Customize Claude" levels: context and tools first, then captured processes, then bundles
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, skills, plugins
- **What it says:** The Academy tutorial now called "Customize Claude" sets out three levels.
  - **Level 1, your context and tools:** connectors, plus instructions at three levels: global instructions (every task), project instructions (only inside that project, on top of global ones), and organization instructions (set by an admin on Enterprise).
  - **Level 2, capture your process:** skills. Make one by running a workflow normally, then asking Claude to package what you just did into a skill; the built-in skill-creator captures the steps, templates and source locations.
  - **Level 3, bundle and share:** plugins, shown as connectors plus skills.
  - Its rule: "General rules go in Instructions; a repeatable process goes in a Skill." Instructions apply to every task; a skill is for one kind of task, loads only when relevant, and can be shared.
  - Its usual path: most people start with connectors and instructions, write a skill after running the same task a few times, and share it once a teammate asks how to set theirs up the same way.
  - Two add-ons: scheduled tasks (so a skill you wrote can run every weekday at 9am without you starting it) and artifacts (dashboards, trackers and comparison views that stay in the sidebar and can be refreshed from connectors).
- **Source:** Customize Claude, https://academy.claude.com/tutorials/customize-claude-cowork, sections "Level 1", "Level 2", "Level 3", "Where to go from here". Undated Academy tutorial, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. This is the same tutorial `Skills.md` finding 24 read on 31 October at claude.com/resources, and it now adds pointers to scheduled tasks and artifacts. (Project and organization instructions were already there on 31 October.) The page says instructions come at "two levels" but then lists three. **28 December 2026:** The page still teaches this order. It now speaks of two levels of instructions, with a possible third set by an organization owner on Team or Enterprise, which clears up the mismatch noted above.
- **Bears on:** A sensible order for setting up any new project: write the standing rules first, connect what Claude needs to see, and only turn a process into a skill after you have done it by hand a few times. (helper's inference)

#### A3. When a skill is the wrong tool: one-off tasks, live data, and rules for every conversation
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, connectors, instructions
- **What it says:** The "Create custom skills" doc says a skill pays off when Claude does a task for you repeatedly and you want it done the same way every time, especially when you keep correcting Claude with the same instructions, or the work needs a reference file or script to come out right. A skill can also teach Claude how you use a connected tool (which project new issues go in, which labels to use). It lists three cases where a skill is wrong:
  - a one-off task: just describe it in the conversation;
  - live data from another service: that is a connector's job, because a skill can tell Claude how to use a connector but can't reach the service itself;
  - instructions for every conversation: put them in personal preferences or project instructions, because a skill loads only when a task matches.
  - Its starting tip: write the task in one sentence plus what a good result looks like; the sentence becomes the description and the rest the instructions.
- **Source:** Create custom skills, https://claude.com/docs/skills/how-to.md, section "Decide what skill to create". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says the same.
- **Bears on:** A rule that must hold in every chat of a project (for example, never inventing a source) belongs in instructions, not a skill, because a skill may never load. (helper's inference)
- **Find on page:** "describe what you want in the conversation instead"

#### A4. The "Skills explained" table: skills, prompts, projects, subagents and MCP side by side
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-05 | checked: 2026-12-28 | shelf: 120d | about: skills, subagents, mcp, prompting
- **What it says:** The March 2026 post compares five features. Prompts are for one-time instructions and back-and-forth; they don't persist. Skills are for procedures or expertise you need repeatedly; they load as needed and can include code. Projects hold background knowledge that should inform every chat about one initiative; they are always loaded inside the project. Subagents are self-contained agents with their own context and tool permissions (Claude Code and the Agent SDK). MCP gives tool connectivity: "MCP connects Claude to data; Skills teach Claude what to do with that data." The post's worked example layers all five for a competitive-research job: a project holds the reports and instructions, connectors bring in live data, a competitive-analysis skill supplies the framework and a separate skill guides Claude around the company's Drive, subagents gather and analyse in parallel, and prompts steer the result.
- **Source:** Skills explained, https://claude.com/blog/skills-explained, comparison sections, table, and worked example. Published 5 March 2026, read 9 November 2026.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Published 5 March 2026. That it predates the Opus 5 and Fable 5 generations and plugins in Cowork is the helper's inference (see `Current models.md` for model dates). Nothing newer contradicts it. `Skills.md` finding 24 reported the projects and subagents rows; the MCP row, the table and the layered example are new here. **28 December 2026:** The table is still on the page, and nothing newer contradicts it.
- **Bears on:** The features are layers, not rivals; a well-run project often uses several at once. (helper's inference)

#### A5. Projects store knowledge; skills perform tasks
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, instructions, claude-app
- **What it says:** Two Academy pages draw the projects-versus-skills line.
  - **Claude 101, "Working with skills":** "projects store knowledge, skills perform tasks". Projects are knowledge hubs (specs, notes, research) available across every chat in the project. Skills are procedural: they set the steps and method for a task. They work together: a skill can draw on knowledge stored in a project. Its table: projects suit long-term context and reference material; skills suit repeatable workflows and consistent method.
  - **"Teach Claude your way of working using skills":** projects make sense when context builds up over time (a launch, research that builds on earlier findings), but a project's files exist only inside that project. Skills work in any chat, inside or outside projects. Custom instructions are general preferences that apply to everything; skills can hold far more detail (reference libraries, frameworks) and switch on only for the relevant kind of work.
- **Source:** Working with skills, https://academy.claude.com/courses/claude-101/working-with-skills, section "Skills vs. Projects". Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, section "Where Skills fit into how you work with Claude". Both undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. **28 December 2026:** The Claude 101 lesson has been rewritten and the quoted line is gone, but it still draws the same split: a project holds the background, a skill applies your way of working.
- **Bears on:** For a history paper, the sources and notes go in a project; the way you want each source summarised could be a skill used across every class (helper's inference). See the "Projects, folders and workspaces" file for projects in depth.
- **Find on page:** "A project holds the context for your work"; "whatever context you upload to a project only exists there"

#### A6. In Claude Code: CLAUDE.md always, skills on demand, subagents isolated, hooks on events, MCP for tools
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, claude-md, skills, hooks, subagents, mcp
- **What it says:** Lesson 4 of the Academy course "Introduction to agent skills" sorts five Claude Code features. CLAUDE.md loads into every conversation (project-wide standards, constraints such as never modifying the database schema). Skills load on demand (task-specific expertise, procedures that would clutter every chat). Subagents run in a separate context and return results (use them to delegate, to give different tool access, or to keep work isolated). Hooks are event-driven (run on every file save, check before certain tool calls); skills are request-driven. MCP servers provide external tools, a different category from skills altogether. Its closing advice: "Don't force everything into skills when another option fits better", and combine them.
- **Source:** Skills vs. other Claude Code features, https://academy.claude.com/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features, sections "CLAUDE.md vs Skills", "Skills vs Subagents", "Skills vs Hooks", "Putting It All Together". Undated, read 9 November 2026. (The stand-alone tutorial "How skills compare to other Claude Code features" has the same video but no text on its page.)
- **Kind:** Academy course lesson
- **Current?** Current. Matches the Claude Code docs and June 2026 blog post already summarised in `Skills.md` findings 21 and 22 and `Hooks, permissions and hard rules.md` findings 1 to 5; the Academy adds no new rule, only a simpler framing.
- **Bears on:** The same split works outside code: always-true rules in the main instructions file, procedures in skills, side research in helpers, and anything that must never fail in an enforced setting. (helper's inference)

#### A7. When to turn something into a skill: you name the same format, tone and example twice
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills
- **What it says:** The "Teach Claude your way" tutorial says "Creating a skill is an act of description." Its practice task gives three moves: name the format (the page's example: three sections for wins, blockers and priorities, at most three bullets each), set the tone and audience, and paste one real example you were happy with. Its rule of thumb: whenever you hand Claude work that matters, name the format, the tone and an example; when you catch yourself naming the same three for the same task twice, package them into a skill. It gives three situations where a skill helps: you have refined an approach through experience; quality depends on specific materials (templates, examples, assets); or setup needs many pieces put together. The agent-skills course ends the same way: the best skills come from real pain points, so start with the instructions you repeat most.
- **Source:** Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, sections "Recognizing when a skill will help your work" and "Practice: turn one task into a skill". Troubleshooting skills, https://academy.claude.com/courses/introduction-to-agent-skills/troubleshooting-skills, section "Course wrap-up". Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** Current. **28 December 2026:** The advice is unchanged on the page.
- **Bears on:** A simple test for any project: don't build skills up front; wait until you notice yourself repeating the same correction. This matches the paste-it-a-third-time trigger in `Skills.md` finding 21. (helper's inference)

#### A8. Turn-by-turn work, handing work off, and building software; chat and Cowork are now one
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: delegation, claude-app, cowork
- **What it says:**
  - **Claude 101, "How you'll work with Claude on your desktop":** work comes in three shapes. Turn by turn (the answer changes what you ask next; you want your judgment on every turn; it's quick). Handing off (several steps you'd normally do in order, output saved as finished files, work spanning your tools, or work that should run on a schedule or while you do something else). Building software (Claude Code). Note: a deck or doc on its own doesn't need a hand-off; it can be made as an artifact in any conversation.
  - **"Choosing between Claude Cowork or Chat":** use chat when you are still working out the goal and want to be present each turn; use a hand-off when there is a clear deliverable and the work touches your files or tools.
  - **Change since then:** the help article "Claude Cowork and chat are one Claude" says chat and Cowork are merging into one conversation with no mode to pick; Claude decides which tools to use. Rolling out to Pro, Max and Ultra (Team in beta; Enterprise when turned on). Once an account has it, it can't switch back. Global instructions have moved to **Instructions for Claude** in Settings. Its advice: describe the outcome, the output format and the inputs Claude needs, and stay involved for consequential actions.
- **Source:** How you'll work with Claude on your desktop, https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code, all sections. Choosing between Claude Cowork or Chat, https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat. Both undated, read 9 November 2026. Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude, "Updated over a week ago", read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; support article
- **Current?** The "three shapes" still hold, but the separate Chat and Cowork tabs are going away. The Claude 101 lesson already notes this. **28 December 2026:** The choice between working turn by turn and handing off still holds, and the "Choosing" tutorial still teaches it. The "three shapes" lesson is gone: its address now leads to a tour of the desktop app. The combined experience is on Pro, Max and Ultra, though still arriving in stages, so some accounts don't have it yet; Team and Enterprise get it where it is turned on.
- **Bears on:** The question shifts from which tab to use, to whether you are thinking with Claude or handing it a job. The second deserves a written outcome, format and inputs. (helper's inference)
- **Find on page:** "Clear deliverable in mind"; "removes the distinction between Cowork and chat"

#### A9. Inside a task, Claude reaches for the most precise tool first: connector, then browser, then screen
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, browsers, computer-use | see: G6
- **What it says:** The computer-use help article says "In Cowork, Claude uses the most precise tool first." The order is: (1) a connector if one exists (fastest and most reliable); (2) the browser, either the desktop app's built-in browser or your Chrome through Claude in Chrome; (3) computer use, clicking and typing in desktop apps. Pulling Slack messages through a connector takes seconds; doing it on screen is slower and more error-prone. The March 2026 blog post and the "Navigating the Claude desktop app" tutorial say the same.
- **Source:** Let Claude use your computer in Cowork, https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork, section on how Claude chooses. "Updated over a week ago", read 9 November 2026. Put Claude to work on your computer, https://claude.com/blog/dispatch-and-computer-use, published 23 March 2026, read 9 November 2026. Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, section "Your screen, through computer use (beta)", read 9 November 2026.
- **Kind:** Support article; Anthropic news; Academy tutorial
- **Current?** Current. **28 December 2026:** The computer use help article gives the same order today.
- **Bears on:** If a project depends on a website or app every week, a connector (if one exists) will be faster and more reliable than having Claude click through it. (helper's inference)

#### A10. For looking things up, use a connector for your organization's own systems and a skill for public databases
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills, connectors, science
- **What it says:** The Claude Science guide says to use a connector when the answer is in the organization's own systems and it matters who is allowed to see what. Use one of its scientific data skills when the answer is in the public record and the value is in querying it precisely, repeatably and together with other sources. Those skills run code, so one analysis can chain several databases. The guide says most real questions use both.
- **Source:** Claude Science product overview, https://claude.com/resources/guides/claude-science-product-guide/claude-science-product-overview, "When to use a skill vs. a connector". Read in full.
- **Kind:** opinion. The maker's design advice, written for one science tool; using it elsewhere is our inference.
- **Current?** The rule doesn't depend on the product's form, but the guide is older than the product: it still calls Claude Science a standalone app, which ended on 16 December 2026 except on Enterprise (`The Claude app - surfaces, models and settings.md`, A24). It adds to A1, where a skill supplies only method: a skill that runs code can also fetch public data.
- **Find on page:** "Use a connector when the answer lives in"; "Use a scientific data skill when the answer"

### B. Skills, from a user's seat

`Skills.md` (31 October) covers how skills load, the frontmatter limits, writing advice, testing, and the Claude Code side in depth. This section adds what the Academy and the newer claude.com docs say for an ordinary user.

#### B1. Four ways to make a skill: talk it through, package a finished task, record it, or write the files
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills
- **What it says:**
  - **Through conversation:** open a new chat, say what skill you want, upload templates or examples, and answer Claude's questions (for example, when you'd use it and what makes output good). Give enough detail "that someone capable but unfamiliar could follow your approach." Claude reads its skill-creator skill, writes the SKILL.md, organises your materials, writes scripts for steps that must happen the same way each time, and gives you a file to save.
  - **After doing the task:** run the workflow normally, then ask Claude to package what you just did into a skill (A2).
  - **Record a skill (desktop app, Mac):** start it from the **+** menu, do the task once while saying what you're doing, choose **Done**, and Claude turns the recording into a skill. Don't type passwords or show private information while recording. Available on Pro, Max, Ultra and Team.
  - **Write it yourself:** make a folder with SKILL.md (and optional `references/`, `assets/`, `scripts/`), zip the folder itself (not its contents), and upload it under Customize > Skills.
  - Editing later: tell Claude the change (for example, add a step that flags a certain case) and it updates the skill in place.
- **Source:** How to create a skill with Claude through conversation, https://academy.claude.com/tutorials/how-to-create-a-skill-with-claude-through-conversation, steps 1 to 4. Skills: Teach Claude Cowork your way, https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks, "Build a skill with Claude". Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, "Record a skill" and "Good to know". Create custom skills, https://claude.com/docs/skills/how-to.md, "Package your skill". All read 9 November 2026.
- **Kind:** Academy tutorials; Academy course lesson; Anthropic docs
- **Current?** Current. "Record a skill" is new since 31 October (not in `Skills.md`). The conversation tutorial still says to find skills in "Settings > Capabilities > Skills", an older menu name; newer pages say Customize > Skills. **28 December 2026:** All four routes are still there. Some accounts now show the menu as Plugins instead of Customize.
- **Bears on:** For a non-technical project (a class, a personal routine), recording or talking it through is the low-effort path; writing files by hand is for when you want full control. (helper's inference)

#### B2. What goes in a skill: instructions, references, assets, scripts; include only what the work needs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills
- **What it says:** The Cowork course lists four building blocks. Instructions (SKILL.md): written like a runbook for a new colleague. Assets: logos, templates, fonts, the raw materials. References: examples of good output, style guides, and past work that sets the standard to match. Scripts: small programs for the parts that must happen the same way every time. The mix should follow the work: some skills are only a SKILL.md. The docs add: mention each extra file at the step where Claude should open it; write script paths with `${CLAUDE_SKILL_DIR}`; never put passwords or API keys in a skill, because everyone you share it with gets its files, and use a connector instead so each person signs in with their own account. Best practices: keep each skill focused (several focused skills combine better than one big one); write a specific description using the words a request would use; start with plain instructions and add scripts only when a step needs code; show example inputs and outputs; test after each change.
- **Source:** Skills: Teach Claude Cowork your way, https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks, "What's inside a skill". Create custom skills, https://claude.com/docs/skills/how-to.md, "Add resources", "Add scripts", "Best practices". Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** Current. **28 December 2026:** The lesson still says the same.
- **Bears on:** References (examples of good output) are how a skill learns your quality bar; a skill for writing lab reports might hold one strong past report as its reference. (helper's inference)
- **Find on page:** "The mix follows the work"

#### B3. Testing a skill: check it loaded, compare with your example, then compare with and without the skill
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, evals
- **What it says:**
  - **Did it load?** Open a new conversation, ask for the task the way you normally would, and look in Claude's thinking for a line saying it is reading or using your skill by name. If it isn't there, adjust the name or description, or mention the skill by name.
  - **Is it right?** Put the result next to the example you gave. Anything you'd still fix by hand is a line to sharpen in the skill.
  - **Is it better than no skill?** The Cowork lesson on evals: skill-creator writes two or more realistic prompts and produces a pair of outputs for each, one with your skill and one without. You review each pair, say specifically what is missing (name the missing section, rather than saying it isn't quite right), and Claude revises. Change one thing at a time. Most skills are ready after one or two rounds. The bar is that "the cases you care about pass meaningfully better than the baseline" and that you've named the cases the skill doesn't handle yet. If the first outputs already look great, stop.
  - **Surface matters:** in chat, skill-creator runs test prompts one at a time; in Cowork and Claude Code it also runs the no-skill baseline, runs in parallel, and reports pass rates, timing and token counts.
- **Source:** Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, "Check that your skill holds up". Validating skills for plugins, https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins, all sections. Create custom skills, https://claude.com/docs/skills/how-to.md, "Measure whether the skill improves the output". Read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson; Anthropic docs
- **Current?** Current. Extends `Skills.md` findings 12, 17, 18 and 26 with the user-level loop and the point that you can stop when the first outputs are already good. **28 December 2026:** The method is unchanged. To check that a skill loaded, the page now says to open the steps Claude took and look for the one that loads it.
- **Bears on:** Testing a skill means running it on realistic requests next to a version without it, and judging by eye; no code is needed. (helper's inference)

#### B4. Troubleshooting: almost always the description; then structure, look-alike skills, shadowing, runtime
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code
- **What it says:** The last lesson of "Introduction to agent skills" gives a checklist.
  - **Not triggering:** Claude matches by meaning, so the request must overlap the description. Add phrases people actually say, and test variations.
  - **Not loading:** SKILL.md must sit inside a named folder and be spelled exactly SKILL.md; check YAML. In Claude Code, `claude plugin validate` (v2.1.233 or later) and `claude --debug` find problems.
  - **Wrong skill used:** two descriptions are too similar; make them distinct.
  - **Ignored:** a higher-priority skill with the same name wins (enterprise over personal, project and plugin); rename yours.
  - **Plugin skills missing:** check `/plugin` and `/reload-plugins` (Claude Code).
  - **Fails while running:** missing packages, scripts without execute permission, or backslashes in paths.
- **Source:** Troubleshooting skills, https://academy.claude.com/courses/introduction-to-agent-skills/troubleshooting-skills, all sections. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. Overlaps `Skills.md` findings 7 and 10; the shadowing and look-alike points are new there. **28 December 2026:** The checklist holds except for one point: plugin skills carry the plugin's name in front, so one with the same name as yours loads beside it instead of being overridden.
- **Bears on:** When a project has several skills, give each a name and description that couldn't be confused with another's. (helper's inference)

#### B5. `allowed-tools` pre-approves tools while a skill runs; it does not limit Claude to them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, permissions, claude-code
- **What it says:** The written lesson says every frontmatter field is optional in Claude Code and only `description` is recommended. `allowed-tools` pre-approves the listed tools so Claude can use them without asking, for the rest of the turn that invoked the skill; the grant clears when you send your next message. It does not take away other tools; edits still go through normal permissions. Listing `Bash` alone pre-approves all shell commands, so narrow it (for example `Bash(git status *)`). To remove tools while a skill is active, use the separate `disallowed-tools` field. `model` picks the model for the skill.
- **Source:** Configuration and multi-file skills, https://academy.claude.com/courses/introduction-to-agent-skills/configuration-and-multi-file-skills, sections "Skill Metadata Fields" and "Pre-approving tools with allowed-tools". Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current written text. The lesson's video transcript, on the same page, says the opposite (that `allowed-tools` "restricts which tools Claude can use"); see "Where sources disagree". **28 December 2026:** The written lesson still says this, and the video that contradicted it is no longer on the page.
- **Bears on:** A skill is not a safety fence. To stop Claude doing something, use permissions or blocked tools, as `Hooks, permissions and hard rules.md` explains. (helper's inference)
- **Find on page:** "it doesn't limit Claude to those tools"

#### B6. Managing skills in Customize > Skills, and reading a skill before you turn it on
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-app
- **What it says:** All your skills, including those that came inside plugins, are listed at **Customize > Skills**, grouped as Created by you, From your organization, Shared with you, and From Anthropic & Partners; **Discover** lists skills you can add. Turn one on from its row or its page; type `/` in the message box to pick one yourself. Skills shared with you or uploaded by you aren't reviewed by Anthropic, so open and read the SKILL.md and files before turning one on. A plugin's skills turn on and off with the plugin. Skills follow the Agent Skills open specification, so a skill can work in other tools that adopt it. Skills need **Code execution and file creation** turned on. The Claude 101 lesson adds: only install custom skills from trusted sources, and your uploaded skills stay invisible to colleagues until you share them.
- **Source:** Skills overview, https://claude.com/docs/skills/overview.md, sections "Find, turn on, and use skills", "Types of skills", "Use skills beyond Claude". Working with skills, https://academy.claude.com/courses/claude-101/working-with-skills, "Enabling Skills", "Security considerations". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. The four groups are a newer layout than the three sections in `Skills.md` finding 25. Plan lists differ between pages (see "Where sources disagree"). **28 December 2026:** Reading a skill before turning it on is still the advice. The four groups are no longer described, and the menu may be called Plugins. On Enterprise a shared skill can arrive already turned on, and deleting a skill you made removes it for everyone you shared it with. The Skills overview now lists the Free plan, which settles the disagreement about plans.
- **Bears on:** Treat a skill from someone else like any program you install: read it first. (helper's inference)
- **Find on page:** "aren't reviewed by Anthropic"

#### B7. Sharing skills: Team and Enterprise have Share and Publish; otherwise share through a plugin or a repository
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, plugins, subagents
- **What it says:** On Team and Enterprise plans, a skill's page has the same **Share** and **Publish to org** controls a plugin has. To install several skills, or a skill plus its connector, together, build a plugin. In Claude Code, three routes: commit skills to a repository's `.claude/skills/` (anyone who clones gets them), distribute a plugin through a marketplace, or (admins) deploy through managed settings, where enterprise skills override same-named personal and project skills (the video and the Troubleshooting lesson's picture also place plugin skills below). Subagents don't see skills you already used; a fresh subagent can still find and use skills through the Skill tool, and custom subagents can preload listed skills in full at start (built-in Explore and Plan don't preload).
- **Source:** Create custom skills, https://claude.com/docs/skills/how-to.md, "Share or package your skill". Sharing skills, https://academy.claude.com/courses/introduction-to-agent-skills/sharing-skills, all sections. Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. The subagent point updates the lesson's own video (which said built-in agents "can't access skills at all"); the written text is the corrected version. `Subagents.md` finding 2 covers what helpers see in more depth. **28 December 2026:** The sharing routes are unchanged. Plugin skills carry the plugin's name, so they sit beside same-named skills and do not rank below them.
- **Bears on:** On a personal plan, the practical way to give a classmate or teammate a skill is a plugin file or a shared repository. (helper's inference)
- **Find on page:** "Subagents don't see the skills you've already invoked"

#### B8. A recorded skill can run about 10 minutes, and screenshots of it stay in the Cowork task until you delete the task
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, cowork, privacy
- **What it says:** When you record yourself doing a job (B1), Claude gets video of your screen, your clicks and typing, and your voice if the microphone is on. It then proposes a new skill, or a change to one you already have, and you save or dismiss it. The video and audio aren't kept, but a set of screenshots is; deleting the task removes them. Everything on screen is captured, so close private windows first. Recording works only in Cowork on the Mac app, on Pro, Max, Ultra and Team, not on Windows, Free or Enterprise.
- **Source:** How to create custom skills, https://support.claude.com/en/articles/12512198-how-to-create-custom-skills, "Record a skill". That section read in full.
- **Kind:** documented. Anthropic help page.
- **Current?** Yes. This is what the live page says today.
- **Find on page:** "A recording can run for about 10 minutes"; "The video and audio from your recording aren't retained"

### C. Plugins

This section is about using and sharing plugins. Making one for other people, publishing it, and mods (plugins that change Claude Code itself) are in section I.

#### C1. A plugin bundles skills, commands, connectors and agents; each app loads only the parts it supports
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, skills, connectors | see: C7
- **What it says:** A plugin packages skills, MCP connectors, commands and agents so you add them as one unit from **Customize > Plugins**. Component table: skills (chat, Cowork, Claude Code); commands (all three; in chat a command loads as a skill); connectors (all three); agents (Cowork and Claude Code only). So one plugin can do more in Cowork than in chat. A plugin is saved to your account for the organization you're in and appears in chat, in Cowork the next time you start a task, and in Claude Code the next time you start a session (run `/reload-plugins`). Adding a plugin doesn't connect anything: its **Connectors** tab shows each connector as Connected, Not connected, or Not added; the skills load either way, but a skill that needs a service can't reach it until its connector is connected. A connector marked "Runs in each session" runs on your computer and works in Claude Code and desktop Cowork sessions, not chat. Turn a plugin off with **Disable plugin**, or **Remove** it.
- **Source:** Plugins, https://claude.com/docs/plugins/overview.md, sections "Install a plugin", "Bundled connectors", "Use a plugin", "Compare what each plugin component adds", "Manage installed plugins". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. `Hooks, permissions and hard rules.md` finding 18 covers which plugin parts load per surface for hooks and settings; this page is the user-level view. **28 December 2026:** Agents and hooks in a plugin now also run in conversations in the combined chat-and-Cowork experience; only the older separate chat skips them (C7).
- **Bears on:** A plugin made for one project (say, a debate-prep setup) carries its skills everywhere you sign in, but its agents only work in Cowork or Claude Code. (helper's inference)

#### C2. Two shapes of plugin, and when to build one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins
- **What it says:** The Cowork course describes a plugin as a package of skills built around one job and names two shapes: an end-to-end process (each skill is one step of a larger workflow, such as a monthly close) and a team's most-used skills (independent jobs bundled so newcomers install one thing). "The expertise travels with the install, not the person." Build your own when no existing plugin fits; most teams start small, one skill for the most repetitive task, then another, and by three or four skills plus the connectors that matter it's worth sharing. The "build from scratch" tutorial names three reasons: your workflow doesn't map to an existing plugin, you want to capture how your team actually works, or you need Claude to coordinate a particular mix of tools. Skills inside a plugin can take inputs (`/close-package Europe`), run as scheduled tasks, and chain, with one skill's output feeding the next.
- **Source:** Plugins: Encode your team's expertise, https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist, "Key takeaways", "Two kinds of plugins", "Build your own plugin". How to build a plugin from scratch in Claude, https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork, "Why build from scratch", "What's inside a plugin". Undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. **28 December 2026:** The lesson still says the same.
- **Bears on:** For one person, a plugin is mostly worth it when the same setup will be reused in a second project or handed to someone else (this matches the second-project trigger in `Skills.md` finding 21). (helper's inference)

#### C3. Building a plugin with Claude, and refining it on real work
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins
- **What it says:** **Customize > Plugins > Add > Create with Claude** opens a conversation; even one sentence is enough to start, and Claude asks about your workflow, tools, standards and edge cases. Your knowledge and judgment calls become skills; your data sources become connectors. When it's done, it appears as a file card; **Save plugin** adds it to your account. Refining: use it on real work and tell Claude what's off; it updates the plugin for you to save again. Read through the files to spot gaps. Show Claude a finished deliverable you liked so it copies the structure. Keep skills focused, because focused skills with specific descriptions trigger more reliably than broad ones. Consider subagents when a workflow pulls from several tools at once or keeps running into context limits. Plugins are on all paid plans.
- **Source:** How to build a plugin from scratch in Claude, https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork, "How to create a plugin", "Refining your plugin", "Things to know". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The steps are unchanged. The tutorial says plugins need a paid plan, but the plugin docs now list directory plugins on Free too.
- **Bears on:** The same refine loop as skills: build roughly, use for real, fix what you notice. (helper's inference)
- **Find on page:** "Consider sub-agents for multi-source or long-running tasks"

#### C4. Customizing an existing plugin: let Claude interview you, then ask what's still generic
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins
- **What it says:** Open a plugin under **Customize > Plugins** and choose to customize it. Claude looks through your connected tools for signs of what you use, asks questions to confirm and fill gaps, rewrites the skills to name your tools and standards, adds matching connectors, and packages the result to save. Give it three things: your tools, how you work (what you call things, what counts as done), and reference documents (examples of finished work). A plugin is a folder of plain-text instruction files you can open and read. To find what's still generic, start another customize session and ask what placeholders are left. You can edit Anthropic's plugins and your own, but not one your organization manages or a teammate shared with you.
- **Source:** How to customize plugins in Claude, https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork, all sections. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The method is unchanged; the menu item is now called "Edit with Claude".
- **Bears on:** Starting from a ready-made plugin and adapting it is less work than building from nothing, when one exists for your kind of work. (helper's inference)
- **Find on page:** "what placeholders are left in this plugin"

#### C5. Installing plugins safely: only directory plugins are reviewed, and some parts run on your computer
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, security | see: C8
- **What it says:** You add plugins from **Discover** (Anthropic's marketplaces, the directory, and any your organization provides), **Add marketplace** (a Git repository of plugins), or **Upload plugin** (a `.zip` or `.plugin` file). Anthropic reviews directory plugins (automated checks and a security scan on every version, and a person reviews each new listing). That review doesn't cover plugins added from a marketplace URL or uploaded yourself, so add those only from sources you trust. A plugin's skills and commands are instructions Claude follows; in Cowork and Claude Code, its agents and hooks can run commands on your computer, and some connectors run programs locally.
- **Source:** Plugins, https://claude.com/docs/plugins/overview.md, sections "Before you add a plugin" and "Find and add a plugin". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Add plugins only from sources you trust: that still stands. But the page no longer says a person reviews each new listing; it describes automated checks and a security scan of every version (C8).
- **Bears on:** Read a plugin before installing it, as with skills (B6). (helper's inference)
- **Find on page:** "Those checks don't cover a plugin you add from a marketplace URL"

#### C6. Sharing a plugin, and keeping a shared one healthy
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins
- **What it says:** Ways to share: send the `.plugin` file (teammates add it from **Customize > Plugins > Add**); host the folder in a GitHub repository set up as a marketplace so teammates get updates; or, on Team and Enterprise, use **Share** or hand it to whoever owns your organization's marketplace (a team lead, an enablement or operations owner, or IT). That owner chooses how it lands: Available, Installed by default, Required (the lesson's interactive also lists hidden); teammates can use but not edit it. Four habits for a shared plugin: one named owner who reviews changes and runs the evals; evals before every publish; specific names (not "meeting-prep" but "sales-customer-renewal-prep") to avoid clashes; and a review rhythm (quarterly to start) to retire what nobody runs.
- **Source:** How to customize plugins in Claude, https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork, "Share with your team". Share what you build with your team, https://academy.claude.com/courses/introduction-to-claude-cowork/share-what-you-build-with-your-team, "Distributing a plugin in your organization", "Habits worth keeping". Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** Current. **28 December 2026:** The lesson still says the same.
- **Bears on:** Even for a solo project, having one owner, testing before changing, and reviewing now and then is a good habit for any set of saved instructions. (helper's inference)
- **Find on page:** "Every shared plugin has a named person who reviews changes"

#### C7. A plugin's agents and hooks now also run in the combined chat-and-Cowork experience
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, subagents, hooks
- **What it says:** If your message box no longer offers a choice between "Chat" and "Cowork", a plugin's agents (background helpers) and hooks (actions that run automatically at set moments) load in your conversations. If you still see the two options, plain chat ignores both, and Cowork loads them. In every case they load in Claude Code. Agents and hooks can run commands on your computer when the session itself runs there, so a plugin that was harmless in the old chat can do more in the new one (the last point is inference).
- **Source:** Plugin feature support across platforms, https://claude.com/docs/plugins/platform-support.md, component table. Plugins overview, https://claude.com/docs/plugins/overview.md, "Before you add a plugin". Both opened and the relevant parts read.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. Both live pages say it today. It updates C1 and H1, which said agents run only in Cowork and Claude Code.
- **Find on page:** "Ignored, except in a conversation with the"; "Chat skips agents and hooks, except in a conversation"

#### C8. Being in Anthropic's plugin directory means automated checks were passed, not that a person vouched for the plugin
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, security
- **What it says:** Every version of a plugin in Anthropic's directory goes through automated checks and a security scan. A person looks at some of them, for example when a check holds a version back or before some plugins are first published, but the page for users no longer promises that a person reviews each new listing. None of this covers plugins you add from a web address or upload yourself. Enterprise organizations have a separate scan for the plugins and skills they add themselves; Anthropic says a pass there means that kind of misuse wasn't found, not that the plugin is safe in every way. So open an unfamiliar plugin and read what it contains before you add it.
- **Source:** Plugins overview, https://claude.com/docs/plugins/overview.md, "Before you add a plugin". Plugin and skill scanning, https://claude.com/docs/plugins/scanning.md, read in full. Submit a plugin, https://claude.com/docs/plugins/submit.md, the part on reviewers.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. The pages say this today. It updates C5, which said a person reviews each new listing.
- **Find on page:** "A pass means the scan didn't find that kind of misuse"; "every version gets automated validation and a security scan"

#### C9. In Claude Code, an enabled plugin costs you something in every session, even when you don't use it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, claude-code, context, tokens
- **What it says:** The names and descriptions of the skills, agents and commands that Claude can start on its own are in front of it on every turn; the full text loads only when used. They count toward your usage and leave less room for your own material. Its connector programs run alongside each session, and its hooks fire whenever their moment comes. Before installing, open the plugin in the /plugin menu, where Anthropic's own marketplace shows an estimated cost. Afterwards, the Installed tab lists plugins you haven't used recently; turn those off. Cloud sessions don't load the plugins in your computer's settings.
- **Source:** Plugins overview, https://code.claude.com/docs/en/plugins/overview, "What an enabled plugin adds to your sessions" and "Understand install scopes". Read in full.
- **Kind:** documented. Claude Code docs. Written for Claude Code; the page doesn't say how much of it applies in the app.
- **Current?** Yes. This is what the live page says today.
- **Find on page:** "An enabled plugin is part of every session"

#### C10. On Team and Enterprise you can share your own plugin with named colleagues without an Owner's approval, and your later edits reach them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, skills
- **What it says:** With **Share**, nothing is published or reviewed, though an Enterprise organization's security scan can block it. It works only for a plugin you made or uploaded. Colleagues can use it but not change it. A shared plugin arrives turned off on Team, and on Enterprise if it has more than one skill or any commands, agents, hooks or connectors. People who turned it on get each new version automatically, though one that adds, say, a hook can turn it off again. Your connector sign-ins aren't shared. Reaching everyone is a separate step, **Publish to org**: there, later edits go out only when you publish again.
- **Source:** Share a plugin with teammates, https://claude.com/docs/plugins/share.md. Read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. Adds detail to C6. An Owner can turn direct sharing off.
- **Find on page:** "nothing is published or reviewed"; "these shares stay turned off until the person turns them on"

#### C11. In Claude Code, typing the full plugin install command now installs it at once, with no review step
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins, security
- **What it says:** From version 2.1.339, typing `/plugin install name@marketplace`, or picking the plugin from the suggestions, installs it for you in every project without asking you to confirm. The Academy lesson says this applies when you type the command, not when you paste the whole line. Giving the address of a git repository, such as `owner/repo`, also installs without confirmation. To see what a plugin adds and choose where it applies, type `/plugin install name` alone and don't pick a suggestion. That list may be missing for a marketplace that isn't Anthropic's, and it doesn't show what a hook runs. A plugin runs code with your privileges, so read an unfamiliar one's source first.
- **Source:** Install and manage plugins, https://code.claude.com/docs/en/plugins/install, the install steps and the parts on installing from a source or a git repository. Plugins (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/plugins, opening and "Read before you install".
- **Kind:** documented. Claude Code docs and an Anthropic course.
- **Current?** Yes. Both live pages say this today. It makes the advice in C8 to look first easier to skip by accident.
- **Find on page:** "at user scope without a confirmation step"; "install the plugin right away"

#### C12. Typing /setup-claude walks you through picking a role, installing a matching plugin and connecting its tools
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork, plugins, connectors
- **What it says:** Type `/setup-claude` in the message box. Claude asks for your role, installs a plugin matched to it, and helps you connect the tools that plugin uses, such as Slack, Google Workspace or Microsoft 365. You can run it again at any time.
- **Source:** Get started in Claude Cowork in three steps, https://academy.claude.com/tutorials/get-started-in-claude-cowork-in-three-steps, "Run /setup-claude for a guided setup". Read in full.
- **Kind:** documented. Anthropic tutorial.
- **Current?** Yes. The live page says this today.
- **Find on page:** "pick your role, install a plugin matched to it"

### D. Connectors

`Hooks, permissions and hard rules.md` findings 20 to 22 already cover per-conversation toggles, the Always allow / Needs approval / Blocked settings and how they behave in each approval mode. This section adds the user basics, trust labels, limits and usage advice.

#### D1. What a connector is: MCP-based access to a service, limited to what you can already see
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, mcp | see: D6
- **What it says:** A connector links Claude to an outside app or service so it can find information there and act for you. Connectors run on the Model Context Protocol; the Claude 101 lesson calls MCP "like USB-C for AI". Two kinds: web connectors (cloud services such as Drive, Notion, Slack, Asana) and desktop extensions (local tools in the desktop app, such as Apple Notes, Messages, or local files). Where they work: claude.ai web (remote connectors, including interactive "MCP Apps"), desktop (remote plus local), mobile (remote), Claude Code (connectors from your claude.ai account) and Cowork. The help article says "Claude inherits each person's permissions from the connected service", so Claude can't open a file, channel or record you can't. Claude can bring in a connected app when it fits your request even if you don't name it. With many connectors (10 or more), the article suggests switching tool loading from Auto to On demand.
- **Source:** Get started with connectors, https://claude.com/docs/connectors/getting-started.md, intro and "Where connectors work". Connecting your tools, https://academy.claude.com/courses/claude-101/connecting-your-tools, "Key takeaways", "Desktop extensions", "Security and permissions". Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, overview and "How they work" ("Updated this week"). All read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson; support article
- **Current?** Current. **28 December 2026:** Still right for connectors you sign in to yourself. A custom connector set up with one shared login reaches whatever that login can reach, not only what you can see (see also D4). A connector can now also bring skills (D6).
- **Bears on:** Connecting a school drive or a notes app means Claude works from the real files instead of pasted copies, but only those you can open yourself. (helper's inference)
- **Find on page:** "Claude inherits each person's permissions from the connected service"

#### D2. Adding and controlling a connector
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors | see: D8
- **What it says:** Open **Customize > Connectors**, choose **Discover**, pick one, select **Connect to Claude**, sign in to the service and approve the access it asks for; it then shows **Connected**. In each conversation, the **+ > Connectors** menu toggles whether Claude can use it there. Claude can ask for your approval before it uses one of the connector's tools; you choose **Allow once**, or **Always allow** to skip the prompt for that tool from then on. **Disconnect** signs Claude out but keeps the connector in your list; **Remove** takes it off your account. If access lapses, the row shows **Reconnect**. A simple test after connecting: ask Claude whether it can access that tool.
- **Source:** Get started with connectors, https://claude.com/docs/connectors/getting-started.md, sections "Add a connector from the directory", "Use the connector in a conversation", "Manage or disconnect a connector". Connect your tools to unlock a smarter, more capable AI companion, https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion, "Setting up your first connection". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy tutorial
- **Current?** Current. The Academy tutorial still calls the menu "Search and tools" > "Add connectors", an older name. **28 December 2026:** Still how it works. Turning a connector off in a chat outside a project now also turns it off in new chats, and some accounts have a stricter "Always ask" setting for each tool (D8).
- **Bears on:** To keep a connector out of most chats, leave it connected but switched off per conversation, or block its write tools (see `Hooks, permissions and hard rules.md` findings 20 and 21 for which settings hold in which mode).
- **Find on page:** "turning the toggle off also turns the connector off in your new chats"

#### D3. Verified, Community and Custom labels, and what trust means
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, security
- **What it says:** Directory connectors carry a label. Verified: Anthropic tested its tools and it met the directory policy at review time; not a security audit, and the developer can change the tools afterwards. Community: screened before listing but not reviewed in depth; Anthropic doesn't control its tools; Claude shows a reminder before you connect. Custom: you added it yourself by URL; not reviewed. The label changes discovery, not power: a Community connector has the same access as any other once connected. The Community section adds "only connect to developers you trust". Safety advice for any third-party connector: connect only to servers from developers and organizations you trust, read the permission scopes when signing in, stay aware of prompt injection, and watch for unexpected changes. The help article adds: only connect services you trust and need.
- **Source:** Connector verification, https://claude.com/docs/connectors/verification.md, sections "Connector labels" and "Stay safe with third-party connectors". Live doc, read 9 November 2026. Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** Current. **28 December 2026:** The three labels and the warning still hold. The label now also decides whether a connector may use a few extra abilities, such as showing an embedded website, so it is no longer only about being found. New submissions are scanned automatically and by default listed as Community.
- **Bears on:** Fewer connectors is safer; connect only what a project actually needs. (helper's inference)

#### D4. What connectors can't do
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, mcp
- **What it says:** They can't go beyond your own permissions in the source system. They can't override action limits an organization Owner has set. Custom connectors run from Anthropic's cloud, so a server that isn't reachable from the public internet fails unless network access is arranged. Free plans can add one custom connector. Connected services handle your data on their own systems under their own terms. A skill can't reach a service on its own; it needs a connector for that (A3).
- **Source:** Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, sections on plans, limits, and security ("Updated this week"). Create custom skills, https://claude.com/docs/skills/how-to.md, "Decide what skill to create". Read 9 November 2026.
- **Kind:** Support article; Anthropic docs
- **Current?** Current. **28 December 2026:** Most of the limits hold, including one custom connector on Free. Two have exceptions now: a custom connector with a shared login can go beyond your own permissions, and a private server can be reached through a tunnel its owner sets up.
- **Bears on:** If a project needs data from a service with no connector, the fallbacks are the browser or computer use (A9, G1 to G3). (helper's inference)
- **Find on page:** "Free users are limited to one custom connector"; "it can't reach the service itself"

#### D5. Using connectors well: name the tool and place, go step by step, combine sources
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, prompting
- **What it says:** The Academy tutorial's best practices: be specific about which tool and where ("Using Google Drive, search for the Q3 budget spreadsheet in the Finance folder", sample text) instead of a vague request to find a document; have a conversation rather than one giant request (check the calendar, then the related emails, then draft a reply), which helps prevent errors; combine tools for stronger workflows; and add context from several sources (share the style guide before asking for copy). The Claude 101 lesson's exercise makes one more point: a connection doesn't make Claude go looking on its own; it gives your request somewhere to point.
- **Source:** Connect your tools to unlock a smarter, more capable AI companion, https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion, "Best practices". Connecting your tools, https://academy.claude.com/courses/claude-101/connecting-your-tools, "Finding and connecting tools" (exercise description). Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy course lesson
- **Current?** The tutorial is older in style (menu names) but the advice is general. Note it sits in some tension with the newer hand-off advice to describe the outcome and let Claude plan (A8, F5) (helper's inference); see "Where sources disagree".
- **Bears on:** Naming the exact folder or notebook saves Claude searching and lowers the chance it picks the wrong file. (helper's inference)

#### D6. A connector can now bring its own skills, which its maker can change at any time
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: connectors, skills, mcp, security
- **What it says:** The company behind a connector can now send skills (written instructions for doing a job well) along with the tools, so there is nothing separate to install. Claude loads one only when it is needed. This became generally available on 18 December 2026 and is on by default for Pro, Max and Ultra. On Team and Enterprise it is off until the organization turns it on; the Claude Code docs say the default changes to on there on 21 January 2027. In the app it needs the combined chat-and-Cowork experience and a recent enough model, and most chats with the model picker on Auto don't load these skills. Anthropic scans skills from other companies' connectors that you add from its directory in the app, and from custom connectors in some Enterprise organizations, but not from others you add; some organizations with strict data settings get no scan. A skill can tell Claude to run code, so connect only to makers you trust.
- **Source:** MCP servers can now ship skills, run tasks, and more with Claude, https://claude.com/resources/articles/skills-over-mcp-tasks-and-more, with an update dated 18 December. Add skills to a connector, https://claude.com/docs/connectors/building/skills.md. Claude Code MCP docs, https://code.claude.com/docs/en/mcp, "Use skills from MCP servers". The first two read in full, the third in that section.
- **Kind:** documented. Anthropic announcement and docs.
- **Current?** Yes. Generally available since 18 December. It softens A1's rule that connectors give access and skills give the method: one add-on can now do both.
- **Find on page:** "so MCP servers can ship skills alongside"; "Servers can change skills at any time"

#### D7. Some connected tools now open in full beside the chat, and Claude can edit in them with you
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-10 | checked: 2026-12-28 | shelf: 120d | about: connectors, claude-app
- **What it says:** With a connector that supports it, you can open the whole tool next to your conversation or full screen, signed in to your own account. You can ask Claude to change the page, row or file you have open and watch it happen. You approve its actions the same way as any other connector action. You can also open a tool without writing a prompt, and pin the ones you use most. Examples named include Notion, Confluence, Canva, Asana, Box and Dropbox. It is rolling out on the web and desktop on all plans, as part of the combined chat-and-Cowork experience.
- **Source:** Your apps can now open in Claude, and Claude can work in them, https://claude.com/resources/articles/interactive-connectors-full-tool. Read in full.
- **Kind:** documented. Anthropic announcement, so it describes the feature at its best.
- **Current?** Yes. Nothing newer changes it.
- **Find on page:** "Claude can work in your open tools"

#### D8. To approve a connector action yourself every time, set that tool to "Always ask"; in Auto, "Needs approval" may not ask you
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, permissions, cowork
- **What it says:** Each tool inside a connector has its own permission. In Auto mode, "Needs approval" lets the tool run without asking you unless an automated check thinks it is risky. "Always allow" skips even that check, except for tools marked as destructive. "Always ask" is the setting that makes Claude stop for you each time, in every mode, which suits something like sending email. Find it under Customize > Connectors, on the connector's Permissions tab. Three catches: choosing "Always allow" later in a chat overrides it; Claude may get the same information through a different tool; and a scheduled task may wait for you or finish without the tool. Not every account has the option. On Team and Enterprise the organization's settings come first, and there the setting once called "Needs approval" is now called "Always ask".
- **Source:** Use Cowork safely, https://claude.com/docs/cowork/safety.md, "Set approvals for one connector tool" and "Have Claude always ask before using a connector tool". Read in full. For the organization setting: Use connectors to extend Claude's capabilities, https://support.claude.com/en/articles/11176164, "Restrict actions within connected services".
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. The live page says it today. The approval modes themselves are covered in `Hooks, permissions and hard rules.md`.
- **Find on page:** "Runs without asking you and without the automated check"; "Always ask (previously Needs approval)"

#### D9. Connectors can now run long jobs in the background and stop to ask you before spending or deleting
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: connectors, mcp
- **What it says:** A connector can now carry on with a slow job while Claude does something else, and hand back the result when it is ready. It can also pause partway and ask you to fill in a form or follow a link. Supabase uses this to confirm costs before creating a paid project and to check before running destructive database commands; GitHub has you type a repository's name before an agent deletes it. The connector's maker has to have built the pause in, so don't assume a connector will ask (this last point is inference). Both features are available on Pro, Max and Ultra and are rolling out to Team and Enterprise.
- **Source:** MCP servers can now ship skills, run tasks, and more with Claude, https://claude.com/resources/articles/skills-over-mcp-tasks-and-more, "MCP servers can now take on long-running, interactive work". Read in full.
- **Kind:** documented. Anthropic announcement.
- **Current?** Yes. Nothing newer changes it.
- **Find on page:** "a server can pause to ask the user"

#### D10. On Team and Enterprise, an admin can connect an app once for everyone with auto-connect, if the app supports it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, permissions
- **What it says:** Normally each person signs in to each connector. With auto-connect, an admin authorizes a connector such as Notion, Atlassian or Dropbox once, and the people in the roles they choose are connected without signing in themselves. It works through the company's sign-in system, or through Claude itself, which matches people by email address and needs the connector's maker to support it. Admins can limit what Claude may do, and can require that the connector is used only this way, which keeps personal accounts out. Removing someone from the Claude organization stops Claude signing them in, but with the Claude-run version you must also remove them from the connected service.
- **Source:** Auto-connect your organization's apps to Claude, https://support.claude.com/en/articles/15537633-auto-connect-your-organization-s-apps-to-claude, first half read. More ways to work with Claude, https://claude.com/resources/articles/more-ways-to-work-with-claude-sheets-whiteboards-and-interactive-connectors, 10 November 2026, read in full.
- **Kind:** documented. Anthropic help page and announcement.
- **Current?** Yes. The November article calls it a beta on eligible plans; the help page doesn't use the word. It lists the supported apps, and custom connectors can work too if their developer adds support.
- **Find on page:** "you authorize a connector once for your entire organization"; "connecting an app like Notion, Atlassian, or Dropbox is a one-time setup"

#### D11. Claude suggests only connectors listed in Anthropic's directory; publishing to the open MCP Registry doesn't make one appear
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, mcp
- **What it says:** This matters if you build a connector. Directory and custom connectors run on the same system, but people can browse, search for or be offered only a listed one; Claude never suggests a custom one. A listing is also needed for some extras, such as file transfers. Publishing in the open MCP Registry or its GitHub repository doesn't put a server in Claude. You can still share an unlisted one with a link that opens the add-connector box with its name and address filled in; the person checks them and confirms.
- **Source:** Directory connectors vs custom connectors, https://claude.com/docs/connectors/building/directory-vs-custom.md. Read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. This is what the live page says today.
- **Find on page:** "Custom connectors are never suggested"

#### D12. Anthropic's directory no longer takes desktop extensions; to list a connector that runs on your computer, put it in a plugin
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: connectors, mcp, plugins
- **What it says:** A connector sent to the directory must run on a server reachable over the internet by HTTPS. The directory has stopped accepting local servers packaged as MCP Bundles (`.mcpb` files, also called desktop extensions), and its existing desktop extension listings are deprecated. The format itself isn't gone: Anthropic still documents building one for internal use or private distribution.
- **Source:** Submit a connector to the directory, https://claude.com/docs/connectors/building/submission, "Choose where to submit your connector". Build a desktop extension with MCPB, https://claude.com/docs/connectors/building/mcpb.md, opening part read.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes; the page gives no date for the change. The plugin route has a catch this page doesn't mention: Claude Code's docs say the directory refuses a plugin with a local server unless your organization is Verified (I14).
- **Find on page:** "the directory no longer accepts local servers"; "whether for internal use or private distribution"

### E. Artifacts

#### E1. What an artifact is, and the kinds Anthropic lists
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts | see: E9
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
- **Current?** Current. The artifact system was rebuilt in autumn 2026: artifacts made in chat before 16 September 2026 are "legacy" (they still work and can be published, but new ones can't be made), and Cowork "live artifacts" from before 19 August 2026 keep working but can't be edited in place. No first-party page names Sheets, Whiteboard or Tasks as artifact kinds (see "What first-party sources don't cover"). **28 December 2026:** What an artifact is has not changed, but the list of kinds has: Sheets, Whiteboards and 3D Builds are new, and Dashboards is now called Data (E9).
- **Bears on:** Pick the artifact kind by what the reader needs: a doc to read and comment on, slides to present, a tracker to use. (helper's inference)
- **Find on page:** "typically over 15 lines"

#### E2. Building a custom artifact: describe the problem, let Claude interview you, then ask it to build
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, prompting
- **What it says:** Three steps: say what it's for and what gets in the way (the page's example: one place to see which launch tasks are behind, because they are scattered across three spreadsheets); let Claude ask questions first (who uses it, what it shows), or ask it to; then ask Claude directly to build it as an artifact. To change it: ask in the conversation for whole-artifact changes; for one spot, click **Comment**, click the spot, write the request and keep **Send to Claude** checked; before a big change, choose **Duplicate** from the title menu so you can compare or go back. Once you have one artifact, build the next from it ("Turn this Claude Doc into a six-slide deck", sample text). For a better first version: name the audience and purpose, attach an example and say what to take from it (for example, its structure but not its colours), use your design system, and put your house style in a skill so you don't repeat it.
- **Source:** Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Create your first custom artifact", "Change what Claude built". Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Get a better first version", "Edit it yourself or ask Claude", "Save your process for making artifacts". Undated, read 9 November 2026.
- **Kind:** Academy tutorials
- **Current?** Current (written for the post-September 2026 artifacts). **28 December 2026:** The tutorial still teaches the same steps.
- **Bears on:** A study tracker, a lab-data table, or a quiz for a class are natural custom artifacts. (helper's inference)

#### E3. Artifacts that keep data: tell Claude what to save, and check whether storage is shared
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: artifacts, privacy | see: E10
- **What it says:** On paid plans, a custom artifact can save what people enter; tell Claude what to keep (the page's example: the checkmarks on a tracker). Saved entries survive later changes Claude makes to the artifact. Storage comes in two kinds: personal (each person's data private) and shared (everyone sees the same data); the first use of shared storage shows a confirmation. Limit: 20 MB per artifact, text only. New artifacts don't need publishing to store data; unpublishing a legacy artifact deletes its stored data. Check whether an artifact uses shared storage before typing anything sensitive. Once an artifact saves entries, you can ask Claude about them in the chat (for example, a summary of what was added this week), load rows from a spreadsheet, or clear old entries. An artifact can also offer downloads (for example a spreadsheet of entries), and editors in your organization can upload files to it.
- **Source:** What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, storage section. Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Save what people enter", "Download and upload files in the artifact", "Ask Claude about your team's entries". Read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current. **28 December 2026:** Personal and shared storage still work this way, but new artifacts hold up to 100 MB; the 20 MB text-only limit is for legacy ones. "Personal" entries can be read by an owner or editor who changes the artifact (E10).
- **Bears on:** A tracker artifact can hold a project's running data (reading log, experiment results) between sessions, but it is text-only and capped, so it isn't a file store. (helper's inference)
- **Find on page:** "Storage has a 20 MB limit per artifact and accepts text only"

#### E4. Connectors and Claude inside artifacts work through each viewer's own account
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, connectors, privacy | see: E11
- **What it says:** An artifact can read from and act in tools you've connected (calendar, Asana, Slack). "Each person connects their own tools, even on a shared artifact": a viewer without access to a source sees an error there, not your data. You can also add Claude into the artifact (for example a button that drafts a weekly update); each person's use counts toward their own plan, and new artifacts ask permission the first time they use Claude. The Claude Code artifacts page explains the same model for pages Claude Code publishes: the page declares which connectors it may call, each viewer approves before the first call, and actions the page offers (posting a message) run on the account of whoever presses the button.
- **Source:** Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Use your connected tools in the artifact", "Add Claude to your artifact". Share session output as artifacts, https://code.claude.com/docs/en/artifacts, "Pull live data with MCP connectors" and "How connector calls work for viewers". Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic docs
- **Current?** Current. **28 December 2026:** Viewers still use their own accounts by default. Two exceptions matter: live sharing shows viewers results from the sharer's connection, and anything Claude copied into the page is visible to everyone who can open it (E11).
- **Bears on:** A shared artifact never hands your connections to someone else; each person sees only what they could see anyway. (helper's inference)
- **Find on page:** "Each person connects their own tools"; "asks each viewer for permission before the page"

#### E5. Sharing an artifact: private until shared, viewers see the page and comments but not your chat
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, privacy | see: E12
- **What it says:** Other people can't open an artifact until you click **Share** and choose who and what they can do. People you invite need a Claude account. Everyone sees the artifact and its comments, not your conversation with Claude. In docs, decks and designs, editors work at the same time and see each other's changes; Claude keeps working on it when anyone with edit access asks. "Anyone with the link" lets people outside your organization or not signed in open it, but parts that use connectors don't work for them. On Team and Enterprise, links stay inside the organization unless an Owner turns on external sharing. Export: docs to Word, PDF, Markdown or Google Docs; slides to PowerPoint, PDF or Google Slides; designs to zip, PDF, PowerPoint or HTML; Motion to MP4. In an HTML export of a custom artifact, saving, Claude and connectors stop working; to run it yourself, ask Claude for the code and build it in Claude Code.
- **Source:** Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Share, collaborate, and export". Build and share tools in Claude with custom artifacts, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude, "Share your artifact with your team", "Use your artifact outside Claude". What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, export section. Claude Artifacts, https://claude.com/features/artifacts, sharing section. Read 9 November 2026.
- **Kind:** Academy tutorials; support article; Anthropic product page
- **Current?** Current. **28 December 2026:** Still private until shared. E12 adds the newer roles, the Explore page and what a copy carries with it.
- **Bears on:** Sharing an artifact with a teacher or partner shows the work, not the conversation behind it. (helper's inference)

#### E6. Numbers that change: a doc is a snapshot; use a dashboard or custom artifact for live data
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts | see: E9
- **What it says:** A doc shows numbers as they were when Claude pulled them; you can ask again for the latest. For numbers that stay current, ask for a dashboard or a custom artifact that reads from your connected tools. The 8 October 2026 announcement says Dashboards suit quick, exploratory questions; you can click any number to see the query behind it or ask Claude to explain it; for deeper analysis, send the dashboard to a BI tool. Motion is built as code that animates text, charts, shapes and images, so wording, numbers and timing stay editable; it doesn't use a video-generation model. Type `/motion` to start one.
- **Source:** Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Build from the conversation". Build live dashboards and animate explainers with Claude, https://claude.com/resources/articles/dashboards-and-motion, published 8 October 2026. Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic news (resources article)
- **Current?** Current; both features are in beta. **28 December 2026:** The advice holds. Dashboards left beta on 10 November and is now called Claude Data.
- **Bears on:** Choose by whether the reader needs today's numbers or a fixed record. (helper's inference)
- **Find on page:** "A doc shows the numbers as they were when Claude pulled them"

#### E7. Save your artifact-making process as a skill
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, skills
- **What it says:** To make the same kind of artifact repeatedly, describe your process once and Claude writes it as a skill: where the notes or numbers come from, which artifact kind, who reads it, and what to check before sending. The page's sample request asks for a Monday status-deck skill that pulls last week's updates from a named tool, makes a five-slide Claude Slides deck for team leads, and checks each number against its source before finishing.
- **Source:** Collaborate with your team in Claude artifacts, https://academy.claude.com/tutorials/intro-to-artifacts, "Save your process for making artifacts". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. **28 December 2026:** The page still says the same.
- **Bears on:** Skills and artifacts combine: the skill holds the method, the artifact is the output. (helper's inference)
- **Find on page:** "describe your process in a conversation, and Claude writes the skill"

#### E8. Claude Code can publish artifacts too (pointer)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: artifacts, claude-code | see: E14
- **What it says:** Claude Code publishes a live single-page artifact to a private claude.ai link when terminal text is the wrong medium (annotated diffs, dashboards, side-by-side options, a progress checklist kept current during a long task). Each publish is a version; you choose which version viewers see. Limits: one self-contained page, no backend, 16 MiB rendered. Comments sent to Claude can be read and answered. Claude Code can also start from the Slides, Design or Docs templates (`/slides`, `/design`).
- **Source:** Share session output as artifacts, https://code.claude.com/docs/en/artifacts, sections "When to use an artifact", "Update an artifact", "Page constraints", "Start from a Slides, Design, or Docs template". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (cites Claude Code versions up to v2.1.281). **28 December 2026:** Two details have changed: an artifact from Claude Code can now have a public link, and the size limit is 23 MiB, not 16 (E14).
- **Bears on:** Details belong to the "Claude Code and coding projects" file; noted here so the feature map is complete.
- **Find on page:** "The rendered page must be 23 MiB or smaller"

#### E9. Claude now makes spreadsheets, whiteboards and 3D models too, and Dashboards is called Data
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, claude-app
- **What it says:** The kinds of artifact today: Docs, Slides, Design, Sheets and Whiteboards on every plan, including Free; Data (dashboards and data stories, formerly Dashboards) on paid plans; Motion (animated explainers) on Team and Enterprise; and 3D Builds, in beta on Pro, Max and Ultra. Sheets does simple spreadsheet work for now; for more, export to Excel or CSV. The announcement says Sheets and Whiteboards became available to everyone on 17 December, while the help page says they are still arriving, so you may not see them yet. For most Enterprise organizations Sheets, Whiteboards and Motion turn on by default on 6 January 2027, unless an owner has already chosen a setting.
- **Source:** What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, "Start from a template". Claude Sheets, Whiteboards and Data, https://claude.com/resources/articles/sheets-whiteboards-data, 10 November 2026, updated 17 December. The relevant parts read.
- **Kind:** documented. Anthropic help page and announcement.
- **Current?** Yes. It updates E1 and settles whether Sheets and Whiteboards are kinds of artifact, which this file could not confirm in November. No page found names Tasks as a kind of artifact.
- **Find on page:** "Sheets and Whiteboards are rolling out now"; "now generally available on all plans, including Free"

#### E10. An artifact can hold 100 MB, but "personal" entries aren't private from the person who owns it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: artifacts, limits, privacy
- **What it says:** By default an artifact stores up to 100 MB or 25,000 saved records, whichever comes first. If the artifact has an upload button, its owner and the people in their organization who can edit it can add files of up to 20 MB each, with a ceiling of 5,000 files and 1 GB per artifact; ordinary visitors can't upload. The older limit of 20 MB, text only, applies just to artifacts made in chat before 16 September 2026. With personal storage other visitors don't see what you typed, but the owner or an editor could change the artifact so that it reads your entries. Saving data needs a paid plan. So before typing anything sensitive into someone else's artifact, ask yourself whether you'd tell its owner (the test is ours, not the page's).
- **Source:** What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, "Store data in an artifact". Read in full.
- **Kind:** documented. Anthropic help page.
- **Current?** Yes. The live page gives these limits today. It corrects the limit in E3.
- **Find on page:** "up to 100 MB of data and 25,000 documents"; "could change the artifact to read what you've saved"

#### E11. A shared artifact can show people your data in two ways: live sharing, and anything Claude copied into it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, privacy, connectors
- **What it says:** Normally each person who opens a shared artifact sees live data through their own accounts. The first exception is live sharing: viewers see up-to-date results from the connection of the editor who shared it, even if they have no access to the source. They get only the results of queries that person approved, and can't run others. An organization owner can turn this off. The second is simpler and easier to miss: if Claude copied figures or text from your tools into the page while making it, everyone who can open the page can read them. Look through an artifact for copied data before you share it.
- **Source:** What are artifacts and how do I use them?, https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them, the note on connected apps. Claude Sheets, Whiteboards and Data, https://claude.com/resources/articles/sheets-whiteboards-data, "Claude Data". Build custom artifacts with Claude, https://academy.claude.com/tutorials/build-custom-artifacts-with-claude. The relevant parts read.
- **Kind:** documented. Anthropic help page, announcement and tutorial.
- **Current?** Yes. It narrows E4, which said a viewer without access sees an error and not your data.
- **Find on page:** "The exception is live sharing, which shows results"; "can see any data Claude copied into it"

#### E12. People you add to an artifact can comment by default, and a coworker's copy can carry its saved data
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: artifacts, privacy
- **What it says:** Someone you add starts as a commenter. Make them a contributor if they should enter information or tick off tasks without changing the artifact itself, and an editor if they should change it. On Team and Enterprise, Explore (off on Enterprise until an owner turns it on) is a page where coworkers can find artifacts they are already allowed to open; the "Show on Explore" switch controls whether yours appears. A coworker who makes their own version may get the original's files and any saved data they can see. Copies made from the public gallery don't include saved data. Anthropic says it hasn't checked everything in that gallery, so see what an artifact can reach before connecting your accounts to it.
- **Source:** Collaborate on artifacts in Claude, https://academy.claude.com/tutorials/collaborate-on-artifacts-in-claude. Explore artifacts, https://claude.com/resources/articles/explore-artifacts, 9 December 2026. Both read in full.
- **Kind:** documented. Anthropic tutorial and announcement. Explore is in beta and not offered in full everywhere.
- **Current?** Yes. It adds to E5.
- **Find on page:** "starts as a commenter"; "may include the original's files and any saved data they can see"

#### E13. An artifact can be installed as a desktop app; "full computer access" lets it change or delete your files without asking
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: artifacts, permissions, security
- **What it says:** On Mac and Windows you can turn an artifact into an app with its own icon and window. There are three levels of permission. By default it can do no more than a web page. App permissions add things like notifications and keyboard shortcuts. Full computer access lets it run programs and read, change or delete files without asking each time; you can give it only to apps made by you or, on Team and Enterprise, by people in your organization. Claude asks again after every update, but a part of the app that comes from another website can change without a new question. Anthropic doesn't review these apps. Docs, Slides and Sheets can't be installed. It is in beta on all plans, and off on Enterprise until an owner turns it on. On Team it is on, but with full access off.
- **Source:** Turn artifacts into Mac and Windows apps, https://claude.com/resources/articles/install-as-app. Read in full.
- **Kind:** documented. Anthropic announcement.
- **Current?** Yes. Nothing newer changes it.
- **Find on page:** "Apps can ask to run programs and read, change, or delete your files"; "that part can change without Claude asking you again"

#### E14. Artifacts from Claude Code can now have a public link, but live data won't load for outsiders
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: artifacts, claude-code, limits
- **What it says:** Pages that Claude Code publishes can stay private, be shared with your organization, or go on a public link anyone can open. On Team and Enterprise, public links are off until an owner allows them. The finished page can be up to 23 MiB; over 16 MiB needs Claude Code 2.1.348 or later. If the page pulls live data from a connector, those sections stay empty for people who aren't signed in or are outside your organization. Ask Claude to put a short message in each live section saying which connector it needs.
- **Source:** Artifacts, https://code.claude.com/docs/en/artifacts, "Share", "How connector calls work for viewers" and the publishing limits. Read in full.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes. The live page says this today. It corrects E8 on the size limit and on links being private.
- **Find on page:** "publish to a public link"; "The rendered page must be 23 MiB or smaller"

#### E15. Before making an artifact, ask how long it will matter; only the lasting ones need an owner and upkeep
- **Track:** status: current | by: Anthropic (Kevin Martin) | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: artifacts, delegation
- **What it says:** Anthropic's Claude Code team sorts its artifacts into two kinds. Some serve one moment, such as a meeting brief or a mockup, and need no upkeep. Others are returned to for months, such as a project tracker, and need upkeep: a named owner or a scheduled task that Claude runs, with either live data or regular refreshes and the last refresh shown on the page. Before throwing a short-lived one away, check whether its prompt or layout is worth keeping; one engineer had Claude save a format as a skill to use again.
- **Source:** How the Claude Code team uses Artifacts, https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts. Read in full.
- **Kind:** opinion. A team describing its own habits, with no measurements, on a company blog.
- **Current?** Yes. General advice, not tied to a model.
- **Find on page:** "How long will this artifact remain relevant?"

#### E16. The separate Claude Design site closed on 14 December 2026; move or download old projects soon, because chats and comments are lost and the rest will be deleted
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: design, artifacts, claude-app
- **What it says:** Open the Artifacts page ("Your library" on personal plans), then the "…" menu on the project's row, and choose **Move to Claude** or **Download project**. A move can't be undone. Chats and comments don't come across and can no longer be read. A moved project opens one page at a time without the canvas; turning a page back into an editable canvas makes a new artifact and counts toward your usage limits. Its CLAUDE.md file comes along, but Claude doesn't follow it unless you say so. Anything left behind is deleted some time after the closure; Anthropic gives no date.
- **Source:** Move from standalone Claude Design to Claude, https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude. Main sections read.
- **Kind:** documented. Anthropic help page.
- **Current?** True on 28 December 2026, and time-limited. Claude Design itself continues inside Claude; for design systems see `Making things and creative work.md`.
- **Find on page:** "we closed claude.ai/design on December 14, 2026"; "Claude doesn't follow it automatically"

### F. Scheduled tasks, Dispatch and background work

#### F1. Scheduled tasks: describe a task once, Claude runs it on a cadence, each run a fresh session
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, agents | see: F6
- **What it says:** Create one by describing the task and how often in any conversation (new experience), or from **Scheduled** in the sidebar, then **New task**: **Create with Claude** (it asks clarifying questions, then shows name, schedule and purpose to confirm) or **Set up manually** (name, prompt, approval mode, frequency, and optionally model and working folder). Cadences: hourly, daily, weekly, weekdays, or manual. Each run is its own session with fresh context, so it works from the latest state of your files and tools. Tasks can use connectors, skills, installed plugins, and files saved to your Claude account (plus local folders when they need them). From **Scheduled** you can see past and upcoming runs, edit the prompt or cadence, pause, resume, delete, or run now. Available on all paid plans.
- **Source:** Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork, "Updated this week", read 9 November 2026. Delegating and scheduling tasks in Claude Cowork, https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork, transcript, read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current help article. The help article doesn't mention the `/schedule` command, which Academy pages describe. **28 December 2026:** The help article still describes it this way.
- **Bears on:** Because each run starts fresh, everything the task needs must be in its prompt, its skills or its files; it won't remember the chat where you set it up. (helper's inference)
- **Find on page:** "Each scheduled task runs as its own Cowork session"

#### F2. Where scheduled tasks run changed on 6 October 2026: remotely, unless they need your computer
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork | see: F6
- **What it says:** The help article: scheduled tasks run remotely, so they run on time even when your computer is asleep or the app is closed. "If a scheduled task requires local files or apps, it will only run locally." On Pro, Max and Ultra, tasks created before 6 October that run on your computer keep running there. The cloud-versus-local article adds that the "Only on your computer" option in Settings > General was removed on 6 October 2026. The Cowork course lesson gives the same split (connector-only tasks run remotely; tasks needing your files or apps run on your computer, and if it's asleep the task runs when you're back, with a note that it was late). The cloud-versus-local article says new Cowork sessions on Pro, Max and Ultra all run in the cloud since 6 October 2026; a cloud task that needs a local file fetches a copy of just that file through the desktop app, and only while the app is open.
- **Source:** Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork. What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, "Scheduled tasks". Use Claude Cowork on web, desktop, and mobile, https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile, "Updated over a week ago". All read 9 November 2026.
- **Kind:** Support articles; Academy course lesson
- **Current?** Current. The older Academy tutorial video (F1) still says the computer must be awake and the app open; see "Where sources disagree". **28 December 2026:** New tasks run in the cloud by default. Most older ones no longer stay on your computer: the desktop app moves them to the cloud, with a few exceptions. Picking a folder is what ties a task to your computer now (F6).
- **Bears on:** A weekly task that only reads a connected drive can run with the laptop shut; one that reads a folder on the laptop needs it on and the app open. (helper's inference)
- **Find on page:** "The Only on your computer option in Settings"; "Scheduled tasks run remotely"

#### F3. Good habits for scheduled work: do it once first, start with drafts, test on copies
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, delegation
- **What it says:** The natural path is to do the task once, check the output, then type `/schedule` to turn that exact process into a recurring one. Ideas: a Friday weekly review, a monthly roll-up from spreadsheets, a morning briefing from your calendar and notes. The safety lesson adds: until you trust a scheduled task, have it draft for your review rather than send; run its first time against a copy of the data, then point it at the real folder. In a project, scheduled tasks belong to the project and run with its context each time. Pair with skills: a skill you've written can run every weekday without you starting it (A2).
- **Source:** What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks. Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Set up so mistakes can't reach what matters", "Write prompts that leave no room for the wrong action". Standing context: Global instructions and projects, https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context, "Projects". Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. **28 December 2026:** The habits hold. The lesson now says to ask Claude to make the task recurring; it no longer tells you to type /schedule.
- **Bears on:** A recurring job (weekly study plan, a deadline check) is safest set to draft and report, not to act. (helper's inference)
- **Find on page:** "then ask Claude to turn that exact process into a recurring one"; "prompt it to draft for your review"

#### F4. [Replaced 11 Dec 2026, see F7] Dispatch: one long-running thread that plans and runs child tasks; now closed to new users
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork | see: F7
- **What it says:** The docs page: Dispatch is a long-running agent you talk to in one conversation; it splits an outcome into child tasks, runs each as a separate Cowork session (knowledge work, in a project you name or the default) or Code session (coding work), and shows results in the sidebar. "Dispatch is for work you want to start and come back to later." Child tasks don't start their own children. States: Running, Awaiting input, Awaiting answer, Completed, Error, Archived. A permission request you don't answer within ten minutes is denied and the task continues without that action. From the mobile app you can start work that runs on your desktop, which must be awake with the app open. The help article adds: one thread that never resets; push notifications when a task finishes or needs approval; it gives your phone indirect control of your desktop, so enable it only if you're comfortable with everything Claude could do, not just what you intend. The help article says Dispatch is in limited beta on some Pro, Max and Ultra plans and isn't open to new users, and that to keep Claude working while your computer is off you should start a cloud session instead. The unified-experience article: "Dispatch isn't available to new users." It adds that existing users can keep using it for now.
- **Source:** Run tasks in the background with Dispatch, https://claude.com/docs/cowork/guide/dispatch, live doc. Assign tasks from anywhere in Claude Cowork, https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork, "Updated over a week ago". Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude. Put Claude to work on your computer, https://claude.com/blog/dispatch-and-computer-use, 23 March 2026. All read 9 November 2026.
- **Kind:** Anthropic docs; support articles; Anthropic news
- **Current?** Being wound down for new users. The docs page doesn't yet say so. **28 December 2026:** Dispatch has been retired. The help page and the docs page both say so, and Anthropic's March post now carries an update dated 11 December saying it (F7).
- **Bears on:** For a new user, the current route for starting a job and walking away is a cloud task or a scheduled task, not Dispatch. (helper's inference)
- **Find on page:** "Dispatch was a limited beta feature"

#### F5. Background work in the new experience: cloud tasks keep going; local work needs the desktop app
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, delegation | see: F8
- **What it says:** In the unified experience, cloud tasks continue after you close the laptop or leave the page; several can run at once; tasks using local files or apps need Claude Desktop open. Tasks started on desktop appear in the mobile app, where you can watch, answer questions, redirect or start new ones. The Cowork course's three patterns of work worth handing off: multi-step, file-based, and multi-tool. You can steer mid-task (add a forgotten source) without restarting. A task started on the web or phone reaches connectors, not folders on your computer, and a task stays where it started. For new tasks that must run only on your computer, the cloud-versus-local article points to Claude Code in the desktop app. Usage: agentic tasks generally use more of your plan than a quick question.
- **Source:** Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude, "What Claude Can Do", "Usage". What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, "What makes a task right for Claude Cowork", "Work away from your desk". Delegating and scheduling tasks in Claude Cowork, https://academy.claude.com/tutorials/delegating-and-scheduling-tasks-in-claude-cowork. Use Claude Cowork on web, desktop, and mobile, https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile, "What changed for Pro, Max, and Ultra plans on October 6" > "If you want tasks to run on your computer". Read 9 November 2026.
- **Kind:** Support articles; Academy course lesson; Academy tutorial
- **Current?** Current. **28 December 2026:** Most of it holds, but a task started on the web or a phone can now reach folders, browser and apps on a linked computer while Claude Desktop is open there (F8). The Cowork course lesson still says to start such a task from the desktop app.
- **Bears on:** A project whose files live only on one laptop ties every background job to that laptop; a project whose files live in a connected service or on the Claude account doesn't. (helper's inference)
- **Find on page:** "tasks that take several steps, tasks that leverage context from real files"

#### F6. New scheduled tasks run in the cloud unless you pick a folder, which ties them to your computer
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, agents, permissions
- **What it says:** A scheduled task in the cloud runs on time even with your laptop asleep, using your connectors and the files saved to your Claude account. If you choose a folder on your computer while setting one up, "Require this computer" switches on, and the task runs only while the computer is awake with Claude Desktop open; a missed run may start late or be skipped. Most tasks you once made on your computer are moved to the cloud by the desktop app, on Pro, Max and Ultra, and on Team and Enterprise where Cowork in the cloud is on. Some stay, such as ones that run more than once an hour or use a project saved on the computer, and a moved task that uses a folder still needs the computer. After a move, runs can read, change and run commands on files in the task's folders without anyone approving, whatever mode the task is in; only deleting still waits for a person. Tasks Claude sets up for you start in Auto, if your organization allows it, so they use tools without asking; edit the task to switch to Manual. For something that must not be missed, keep what it needs in a connected service or your Claude account and leave the folder blank (this advice is inference).
- **Source:** Schedule recurring tasks, https://claude.com/docs/cowork/scheduled-tasks.md, "Choose how a task handles approvals" and "Where tasks run". Schedule recurring tasks in Claude Cowork, https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork. Use Claude Cowork on web, desktop, and mobile, https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile, "What changed for Pro, Max, and Ultra plans on October 6". What Claude Cowork can do for you, https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks, for missed runs. All read in full.
- **Kind:** documented. Anthropic docs, help pages and a course lesson.
- **Current?** Yes. It updates F2, which said older tasks stay on the computer. The help pages say simply that tasks "move to the cloud automatically"; the docs page gives the exceptions.
- **Find on page:** "Require this computer turns on"; "scheduled tasks you created on your computer move to the cloud automatically"; "Some tasks stay where they are"; "without waiting for anyone's approval"

#### F7. Dispatch has been retired; save its memory and chats, then use cloud tasks or projects
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, memory
- **What it says:** Dispatch, which let you message Claude from a phone and have it work on your computer, has been retired; an update on Anthropic's March post announcing it is dated 11 December 2026. For at least 30 days after the notice appeared, you can open Claude Desktop on that computer, go to Settings > Desktop app, and copy your Dispatch memory and chats to a project (Pro, Max and Ultra), download them, or both; Team, Enterprise and Free accounts can only download, and organizations set up for HIPAA can do neither. Your scheduled tasks come along only as a list: ones still on the computer stop when Dispatch turns off for your account, while any already moved to the cloud keep running. For the same kind of work, start a cloud task from any device, or use the new version of projects (beta) if you have it. Remote Control in Claude Code is not affected. Anthropic says projects and Cowork don't match Dispatch feature for feature.
- **Source:** What happened to Dispatch in Claude Cowork, https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork. Read in full. Also the docs page, https://claude.com/docs/cowork/guide/dispatch, now titled as retired, and the dated update on Put Claude to work on your computer, https://claude.com/blog/dispatch-and-computer-use.
- **Kind:** documented. Anthropic help page and docs.
- **Current?** Yes. It replaces F4. The date it turns off can differ by account, since the 30 days run from your own notice.
- **Find on page:** "Dispatch has been retired"; "Dispatch in Claude Cowork is now retired"

#### F8. A task started on your phone can now reach your computer's files and apps, if Claude Desktop is open there
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, privacy, computer-use
- **What it says:** From the web or a phone you can start a cloud task that uses folders you've connected, the browser or apps on your computer. It works through Claude Desktop, so the computer has to be awake with the app open. If it isn't, the task carries on but can't reach those things. An organization can turn this access off, and on Team and Enterprise computer use also needs an owner to switch it on. The work itself happens on Anthropic's servers: when a task needs one of your files, Claude fetches a copy of just that file, and deletes the copy when you delete the session. Pro, Max and Ultra no longer have a setting to keep Cowork tasks on your computer; for that, the page points to Claude Code in the desktop app.
- **Source:** Use Claude Cowork on web, desktop, and mobile, https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile, "What changed for Pro, Max, and Ultra plans on October 6" and "What's available on each surface". Read in full.
- **Kind:** documented. Anthropic help page.
- **Current?** Yes. It updates F5, which said a task started on the web or a phone reaches connectors but not folders. A Cowork course lesson still gives the older advice (see "Where sources disagree").
- **Find on page:** "work through the Claude Desktop app"; "Claude fetches a copy of just that file"

#### F9. A scheduled run that shows no error only means the session ended without one, so open it and check
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, monitoring
- **What it says:** In Claude Code's scheduled tasks, a run that failed shows Error in the history, a cancelled one shows Cancelled, and a successful one shows neither; the filter calls these Failed, Cancelled and Succeeded. They describe how the session ended, not whether Claude did what you asked. Blocked web requests, missing connector tools and unfinished work appear only in the run's transcript. The docs say to open the run and read what happened. The page is about Claude Code; treating a clean run the same way in the app is our inference. A simple habit is to have the task end by stating what it did, what it skipped and why (also inference).
- **Source:** Scheduled tasks in the cloud (formerly routines), https://code.claude.com/docs/en/routines, the part on run history. That part read.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes. The live page says it today. How these tasks are set up belongs in the Claude Code file.
- **Find on page:** "not whether Claude completed the work your prompt describes"

#### F10. A scheduled task can work in your own Chrome if its prompt says so, but only while your computer is awake with Claude Desktop and Chrome open
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, cowork, agents
- **What it says:** For a repeated browser job, such as pulling weekly numbers from dashboards or logging calls in a sales system, set up the task in Claude Desktop with a line asking Claude to use Claude in Chrome, and set it to require your computer. Write each page's address in the prompt; don't rely on tabs that happen to be open.
- **Source:** Pull metrics from analytics dashboards, https://academy.claude.com/use-cases/pull-metrics-from-analytics-dashboards, "Schedule weekly metrics pulls". Log sales calls to your CRM, https://academy.claude.com/use-cases/log-sales-calls-to-your-crm, the paragraph on scheduling.
- **Kind:** documented. Anthropic use-case pages.
- **Current?** Yes, on the live pages. It is the browser case of F6. For tasks you start by hand in the cloud, the docs say Claude in Chrome can work with the desktop app closed (https://claude.com/docs/cowork/surfaces.md).
- **Find on page:** "instead of relying on open tabs"; "with Claude Desktop and Chrome open"

#### F11. Old Cowork tasks that ran on your own computer can be carried into Claude Code
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, claude-code
- **What it says:** Where chat and Cowork are combined, new tasks run in the cloud. Earlier tasks that ran on your computer stay there so you can finish them, though on Enterprise they open read-only if an admin turns Cowork off. To carry one on elsewhere, open it, choose **Download task data**, unzip it, open the folder in Claude Code and run `/port-task-data`. If the desktop app's home screen shows a card about these tasks, **Export Cowork data** keeps a copy of everything.
- **Source:** Use Cowork on web, desktop, and mobile, https://claude.com/docs/cowork/surfaces.md, "Tasks that stayed on your computer". Read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. This is what the live page says today. It adds the steps to F8, which points to Claude Code for work kept on your computer.
- **Find on page:** "to pick up with your context"; "Export Cowork data"

### G. The browser and computer use

#### G1. Claude in Chrome: the bridge to websites with no connector, using your signed-in Chrome
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, permissions
- **What it says:** Claude in Chrome works inside your own Chrome through an extension, so it can read and act on pages behind your logins (dashboards, portals, internal tools). It can't sign in for you; you log in once and it works in that session. Three modes: Manually approve, Automatically approve (default in the Cowork side panel; each action gets a safety check), and Skip all approvals (only when you fully trust everything in the task). On some sites it asks per action: Allow this action (safest), Always allow on this site, or Decline. Always needs your approval: changing permissions, granting authorizations, entering sensitive information, permanent deletions; it also asks before downloading files. Never allowed: purchases or financial transactions, creating accounts, handling card or ID data, downloading from untrusted sources, modifying system files, and following instructions found in emails or web content. Plans: Pro, Max, Ultra, Team, Enterprise.
- **Source:** Claude in Chrome permissions guide, https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide, "Updated yesterday". Claude in Chrome, https://academy.claude.com/courses/introduction-to-claude-cowork/claude-in-chrome, "Key takeaways", "A few watch-outs". Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** The help article is current. The lesson's video transcript mentions Sonnet 4.5, so the video is old; the written takeaways are general. **28 December 2026:** The permissions guide still lists the same modes and limits. One addition, from the course lesson: on a Mac, a beta with 1Password can fill in a saved login after you approve it.
- **Bears on:** The lesson's advice, "Be deliberate about what you give Claude access to on the web", matters because, signed into your accounts, Claude sees what you see.
- **Find on page:** "Making purchases or financial transactions"

#### G2. The built-in browser versus Claude in Chrome
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, security | see: G5
- **What it says:** The built-in browser is a panel inside the desktop app, with its own tabs, history and logins, separate from your Chrome (it never sees your Chrome tabs, bookmarks or passwords). Logins you make there are remembered across sessions on that computer; you can import logins site by site (banking, email and single sign-on sites unchecked by default). Use the built-in browser to hand off the web part of a task and keep working; use Claude in Chrome when the work is on a page in front of you, with accounts you're already signed into (it needs the extension). If you already use Claude in Chrome it stays the default; change it in **Settings > Cowork > Preferred browser**. Both ask before acting on a new site, block high-risk sites, and run safety checks; prompt injection is reduced, not eliminated. Anthropic strongly advises against either for financial accounts, medical information or other people's personal data. The desktop app must be open and online for the built-in browser.
- **Source:** Use the built-in browser in Claude Cowork, https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork, "Updated today". Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, "Websites". Read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current (new since 31 October; not in earlier research). **28 December 2026:** The choice between the two browsers is unchanged. The import detail has reversed: every site now starts selected, banking and email included, so you have to clear the ones you don't want (G5). A third choice, a cloud browser that runs on Anthropic's servers, is arriving in beta on Pro, Max and Ultra; see `The Claude app - surfaces, models and settings.md`.
- **Bears on:** The built-in browser keeps Claude's web work separate from your personal browser, which limits what it can stumble into. (helper's inference)
- **Find on page:** "it stays your default for web tasks in Cowork"

#### G3. Computer use: Claude clicks and types in desktop apps, as the last resort
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: computer-use, security | see: G6
- **What it says:** When no connector or browser route fits, computer use lets Claude open apps, click and type. It asks permission before each app; investment and crypto apps are off-limits by default; you can add apps to a blocklist. On macOS 15 or later it works in background windows by default and asks before taking the full screen. Requirements: latest Claude Desktop, **Enable computer use** in Settings, computer awake with the app open. Beta on Pro, Max and Ultra (not Team or Enterprise), Mac and Windows. Advice: don't grant banking, health or government apps; close sensitive files first because Claude sees the screen; start with simple research or organising tasks rather than complex multi-step workflows; actions in one app can open others (a link in email opens in Chrome); prompt-injection safeguards are imperfect; you can stop Claude at any time. Limits: slower than connectors, complex tasks sometimes need a second try.
- **Source:** Let Claude use your computer in Cowork, https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork, "Updated over a week ago". Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app, "Your screen, through computer use (beta)". Read 9 November 2026.
- **Kind:** Support article; Academy tutorial
- **Current?** Current (beta). **28 December 2026:** The order and the cautions hold. It has since reached Team and Enterprise in beta, trading and crypto apps are mostly view-only instead of off-limits, and the switch is already on for some accounts (G6).
- **Bears on:** Useful for software with no connector (a school portal app, a lab-data program), but slow and the riskiest of the three routes. (helper's inference)
- **Find on page:** "Start with simple tasks like research or organizing"

#### G4. Working safely when Claude can act: folder, wording, and three checks while it runs
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, delegation, security | see: G6
- **What it says:** The Cowork safety lesson: the folder you point Claude at is the biggest safety lever, so use a dedicated working folder (not Documents or Desktop), back up anything irreplaceable somewhere Claude can't reach, and test new workflows on copies. Be specific with destructive verbs (for example, say to remove a section from the draft but keep the file, rather than just "cut") and name the bounds (for example, draft only and message no one). While it runs: read the plan, watch for Claude touching files or sites you didn't mention, and read every confirmation prompt instead of clicking through. Don't use Cowork for regulated workflows that need an audit trail (Cowork activity isn't captured in audit logs or data exports; the Compliance API returns transcripts only on Enterprise), for anything you wouldn't let a smart colleague do unsupervised ("Claude can prepare; you ship."), or for highly sensitive personal data outside what your IT team has approved. Claude always asks before permanently deleting files (see `Hooks, permissions and hard rules.md` finding 23).
- **Source:** Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, all sections. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The habits all hold. The last line does not: the question before a permanent deletion does not cover computer use (G6), desktop extensions or connector programs that run on your computer.
- **Bears on:** Applies to every project where Claude can write files or act in tools. (helper's inference)

#### G5. When you import logins into Claude's built-in browser, every site starts selected, banking and email included
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: browsers, security, privacy
- **What it says:** The built-in browser can copy the sign-ins from your own browser, site by site (not from Safari, and on Windows only from Firefox). The whole list now starts ticked, so clear what you don't want before confirming; banking, email and sign-in sites are labelled and come first. Anything you sign in to there stays available to Claude in later sessions on that computer. When Claude needs a password it can show a secure sign-in form on Mac and Windows, though not for every site: check that it names the right site, and never type a password into the chat. If a site asks you to prove you're human, you can do it yourself or, in some tasks, let Claude try for up to three minutes. Anthropic still strongly advises against using either browser for financial accounts, medical information or other people's data.
- **Source:** Use the built-in browser in Claude Cowork, https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork. Read in full.
- **Kind:** documented. Anthropic help page.
- **Current?** Yes. The page was updated this week. It reverses the detail in G2 that banking and email sites started unticked. The browser's docs page adds that a sign-in code Claude finds in your email stays in the chat, while one you type into the secure form is meant to stay out (https://claude.com/docs/cowork/built-in-browser.md); `Privacy, data and safety.md`, D7, has the same for Chrome.
- **Find on page:** "Every site in the list starts selected"

#### G6. Computer use can delete files outside the folders you connected, and the usual question before deleting doesn't apply
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: computer-use, permissions, security
- **What it says:** When Claude works your screen directly, it isn't held to your connected folders: through any app you approve, it can open, change or delete files elsewhere, and Cowork's question before a permanent deletion doesn't apply. An approval for an app ends after 2 hours without use, or 24 hours at most. Browsers and many trading and crypto apps are view-only, and in terminals and code editors Claude can click but not type, though a click can still run code. The switch is already on for some Pro, Max and Ultra accounts, though Claude still asks before first use and for each app. While it is on, Claude can see which apps you have installed. Turn it off in Settings if you don't want it. Team and Enterprise have it in beta, once an owner turns it on.
- **Source:** Let Claude use your computer in Cowork, https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork. Read in full.
- **Kind:** documented. Anthropic help page.
- **Current?** Yes. It updates G3 on plans and on trading apps, and narrows the last line of G4. Claude is also trained to check with you about some actions, but the page says that isn't absolute.
- **Find on page:** "Cowork's deletion protection doesn't cover computer use"

### H. Subagents, briefly

`Subagents.md` covers subagents in depth (what they see, cost, reviewers). Two user-level points from the Academy are new.

#### H1. In the Claude app, subagents are background helpers that plugins and Cowork use for big or multi-source jobs
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, plugins, cowork | see: C7
- **What it says:** In Cowork, for a big job Claude can split work across background helpers running in parallel, each with its own context, and hand back one deliverable. A plugin can include subagents (for example a research helper and a drafting helper) that a skill can start for one part of the work. The plugin tutorial says to consider them when a workflow pulls from several tools at once or keeps hitting context limits. Agents in a plugin run in Cowork and Claude Code, not chat (C1).
- **Source:** How you'll work with Claude on your desktop, https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code, "Handing work off to Claude". Plugins: Encode your team's expertise, https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist, "Key takeaways". How to build a plugin from scratch in Claude, https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork, "Refining your plugin". Read 9 November 2026.
- **Kind:** Academy course lessons; Academy tutorial
- **Current?** Current. **28 December 2026:** Still how helpers work, but agents in a plugin now also run in the combined chat-and-Cowork experience (C7).
- **Bears on:** Users usually don't build subagents by hand in the app; they come with plugins or Claude starts them itself. (helper's inference)
- **Find on page:** "a purpose-built helper a skill can spin up"

#### H2. The Academy's one-question rule: "does the intermediate work matter?"
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents
- **What it says:** The last lesson of "Introduction to subagents" (a Claude Code course): if you need only the final result, delegate; if you need to see and react to the steps, keep the work in the main thread. Good uses: research where you want the answer, not the journey; code reviews, because Claude reviews code better when it is presented as written by someone else (a helper doesn't carry the history of writing it); and tasks that need a different system prompt (for example a copywriting helper with its own voice rules). Bad uses: expert personas (telling a helper it is a Python expert adds nothing Claude doesn't already know); chains where each step depends on the last (information gets lost in handoffs); and test runners that hide the full output you need.
- **Source:** Using subagents effectively, https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively, all sections. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current, though written for Claude Code; applying it outside code is the helper's inference. Consistent with `Subagents.md` findings 14, 15 and 17; the Academy wording and the points about expert personas and test runners are new there.
- **Bears on:** A fresh-eyes review of an essay or lab report is a good helper job; a step-by-step proof where each step depends on the last is not. (helper's inference)
- **Find on page:** "does the intermediate work matter?"

### I. Making and publishing your own plugin or mod

For someone building a plugin that others will install, or changing Claude Code itself. Installing and using plugins is in section C.

#### I1. A mod is a plugin with code that runs inside Claude Code; it works in the terminal, the Desktop Code tab and VS Code
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins, hooks
- **What it says:** A mod is JavaScript or TypeScript inside an ordinary plugin: `hooks/hooks.json` gets a `modules` key naming one file, and Claude Code calls that file's functions when events happen. No build step is needed. It needs Claude Code v2.1.287 or later (v2.1.286 in the Desktop app). In `claude -p` and the Agent SDK the code runs but nothing it draws appears. In the Desktop app, mods don't run in WSL sessions, nor in SSH sessions when the mod is installed only on your own computer. Anthropic's advice is to pick a mod for a pane, a band above the prompt, a command of your own, or to rewrite an event; a settings hook to block, allow or log with a script you already have; a skill for instructions you keep pasting; and an MCP server to reach an outside system. A mod runs with your permissions and isn't sandboxed.
- **Source:** Mods overview, https://code.claude.com/docs/en/plugins/mods/overview, "Where mods run", "Compare mods, settings hooks, skills, and MCP servers", "Turn mods on or off". Read in full.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes, the live page today. Mods were announced on 1 October 2026. The page's list of places doesn't include chat or Cowork, and the directory lists mods for Claude Code only (I14).
- **Find on page:** "Mods work in the Claude Code CLI"; "a pane, a band above the prompt, a custom command"

#### I2. A mod can redraw much of Claude Code's screen, add commands and tools, and change or answer what Claude Code does
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins, hooks, design
- **What it says:** Each of a mod's functions can watch an event, change it, or answer it in Claude Code's place. Events include tool calls, submitted prompts, turns, the session starting, and each part of the screen being drawn. So a mod can open a pane beside the conversation, add rows above the prompt, restyle messages, tool rows and the spinner, add slash commands that run at once without using a Claude turn, add tools, call a model on your plan or API key, read and write files, and start programs. It can add to the dialog Claude opens to ask you a question, but not replace it. A mod can also set a theme for the Desktop app's Code tab: colors, a backdrop, message style and sound. The terminal draws no backdrop or message style and plays no theme sound. A session has one theme, so a second mod that sets one replaces the first. Some built-in features, such as the `/diff` pane, are themselves mods you can turn off.
- **Source:** Mods overview, https://code.claude.com/docs/en/plugins/mods/overview, "What a mod can do", "Mods built into Claude Code". Draw in the interface, https://code.claude.com/docs/en/plugins/mods/interface, "Change what Claude Code already draws" and the theme sections. The overview read in full, the second page in part.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes. Themes are recent: backdrops need v2.1.319, message style and sound v2.1.329. The 1 October announcement says a mod can edit or replace a question from Claude; the docs say it can't replace the dialog.
- **Find on page:** "A mod runs inside Claude Code, so it can do things"; "One theme for each session"

#### I3. Mods have time and size limits, and one that fails is skipped, so a broken mod can look like one that does nothing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins, hooks, limits
- **What it says:** Most of a mod's functions get 40 seconds of their own running time per event (10 before v2.1.339). Time spent waiting for Claude Code or for a mod API call doesn't count, except `$.clock.sleep`. A function for the `prompt.edit` event gets 50 milliseconds. Stored data (`$.store`) is limited to 4 MiB in total, one file write to 4 MiB, and one drawing to 20,000 elements. A pane that opens without the user asking appears only in terminals at least 144 columns wide, or 110 once they have opened it themselves. When a function fails or runs over time, Claude Code skips it and the session carries on. Anthropic can also turn installed mods off remotely. What a failed guard lets through is in `Hooks, permissions and hard rules.md`, 28.
- **Source:** Mods reference, https://code.claude.com/docs/en/plugins/mods/reference, "Limits". Troubleshoot a mod, https://code.claude.com/docs/en/plugins/mods/troubleshoot, "Check whether mods can load". The reference read in full, the second page in part.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes. Anthropic's 1 October tutorial on claude.dev still gives 10 seconds, which was right for versions before v2.1.339.
- **Find on page:** "40 seconds on v2.1.339 or later"; "Anthropic has turned installed mods off remotely"

#### I4. You can have Claude write a mod from a description, but it loads only in that session until you copy it out
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins
- **What it says:** Describe the mod in an interactive Claude Code session. Claude writes it with the built-in `plugin-authoring` skill, you approve the files and turn mods on for the session, and it loads when the turn ends and reloads after each change. In auto and bypassPermissions modes it can load without asking you. Claude saves it under `~/.claude/dev-mods/`, in a folder named for the session, and Claude Code deletes that folder once it is older than your `cleanupPeriodDays` setting. To keep the mod, copy its folder somewhere of your own and start Claude Code with `claude --plugin-dir <folder>`, or list it in a marketplace. By hand, a small mod is three files: `plugin.json`, `hooks/hooks.json` and the code.
- **Source:** Create a mod, https://code.claude.com/docs/en/plugins/mods/create. Read in full.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes, the live page today.
- **Find on page:** "A mod Claude wrote loads only in the session"

#### I5. `claude plugin validate` lists what a mod would do without running it, and `claude plugin test` tests it without a session
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, plugins, security
- **What it says:** `claude plugin validate <folder>` reads the code and prints which events it handles, which Claude Code functions it calls, and which of its guards have no error handler. It works on someone else's mod too, so Anthropic suggests it before you install one. It doesn't catch every misspelled event name: `tol.call` passes, and the mod then doesn't load. `claude plugin test` runs test files (`*.test.ts`) that send the mod made-up events, with no model, sign-in or network. If a mod does nothing, look for a line with its name: in the conversation if you started with `--plugin-dir` or Claude wrote it in that session, otherwise in the log from `claude --debug`.
- **Source:** Create a mod, https://code.claude.com/docs/en/plugins/mods/create, "Check what Claude Code reads from your mod", "Test the mod". Test a mod, https://code.claude.com/docs/en/plugins/mods/test, first part. Troubleshoot a mod, https://code.claude.com/docs/en/plugins/mods/troubleshoot, opening section. Mods overview, https://code.claude.com/docs/en/plugins/mods/overview, "List what a mod does before you install one".
- **Kind:** documented. Claude Code docs.
- **Current?** Yes, the live pages today. Testing whether a plugin improves Claude's work is a different command, `claude plugin eval`: see `Testing changes (evals).md`, F3 and F6.
- **Find on page:** "passes validation and the mod then"; "with no session, sign-in, or network"

#### I6. A plugin's manifest needs only a name, but choose it for good: people who installed the plugin lose it if you rename it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, claude-code
- **What it says:** The manifest is `.claude-plugin/plugin.json`. Everything else (`skills/`, `agents/`, `hooks/hooks.json`, `.mcp.json`) sits beside that folder, not inside it, or it won't load. `name` is the only required field. Installs are recorded under the name, so change `displayName` when you want a different label; if you must rename, a `renames` entry in your marketplace file moves people over. Useful optional fields: `userConfig` (values to ask the user for, such as a token), `dependencies` (I9), and `engines` (which Claude Code versions it works on, from v2.1.323). Chat and Cowork ignore themes, settings, output styles and language servers, and refuse to install a plugin with a top-level `bin/` folder.
- **Source:** Plugin manifest reference, https://code.claude.com/docs/en/plugins/manifest-reference, field table. Publish and distribute a plugin, https://code.claude.com/docs/en/plugins/publish, "Rename or remove a plugin". Create a Claude Code plugin, https://code.claude.com/docs/en/plugins/create, on the folder layout. Plugin feature support across platforms, https://claude.com/docs/plugins/platform-support, component table.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes, the live pages today. Anthropic's directory asks for more than the name (I13).
- **Find on page:** "is the only required key"; "Never change a published plugin"

#### I7. After moving your own skills and hooks into a plugin, delete the originals, or the hooks run twice
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, skills, hooks, claude-code
- **What it says:** Claude Code's docs say to keep a skill, agent, hook or MCP server on its own while it serves one project or only you, and to make a plugin to share it, use it in several projects or release versions. Moving files from `.claude/` into a plugin adds the plugin's name in front: `/deploy` becomes `/my-plugin:deploy`. Originals left in `.claude/` stay loaded, so both commands work and a hook in both places runs twice. The exception is an agent file that sets `permissionMode`, `hooks`, `mcpServers` or `initialPrompt`: keep the original, because agents in plugins ignore those settings.
- **Source:** Create a Claude Code plugin, https://code.claude.com/docs/en/plugins/create, "Decide when to use a plugin", "Convert an existing .claude/ setup". Those parts read.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes, the live page today. When to build a plugin at all is also in C2.
- **Find on page:** "serves one project or only you"; "runs twice each time its event fires"

#### I8. If you set a version number and forget to raise it, people who installed your plugin don't get the new code
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, claude-code
- **What it says:** Claude Code decides whether there is an update by comparing versions. Either raise `version` in `plugin.json` with every release, or, for a plugin hosted in git, leave it out of both `plugin.json` and the marketplace entry so each commit counts as new. Don't set it in both: Claude Code uses the one in `plugin.json` without warning. Even then, automatic updates from your own marketplace are off until each user or an administrator turns them on. In Anthropic's directory, each new commit on the branch or tag you chose is checked first, and people keep the last published version until a newer one passes and is published. If a new version fails the security scan, later ones also wait for a reviewer.
- **Source:** Host and maintain a marketplace, https://code.claude.com/docs/en/plugins/host-marketplace, "Release a new version", "Turn on auto-update". Publish and distribute a plugin, https://code.claude.com/docs/en/plugins/publish. Submit your plugin, https://claude.com/docs/plugins/submit, "Update a published plugin".
- **Kind:** documented. Anthropic docs.
- **Current?** Yes, the live pages today.
- **Find on page:** "Bump version on each release"; "keeps serving the last published version"

#### I9. A plugin can require other plugins; give a version range, or a change in one of them can break yours
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, claude-code
- **What it says:** List them under `dependencies` in `plugin.json`, and in Claude Code installing yours installs them too. Without a version range yours accepts any new release, so if the other plugin renames a tool you call, yours breaks. A range such as `~2.1.0` is matched against git tags named `<plugin>--v<version>`, so the other plugin's maintainer has to tag releases (`claude plugin tag --push`). A plugin from a different marketplace isn't installed automatically unless your marketplace file allows it. A manifest with only a name and dependencies is a valid way to install a set at once. If people add your plugin from claude.ai, tell them to turn on or install the required plugin as well.
- **Source:** Plugin dependencies, https://code.claude.com/docs/en/plugins/dependencies. Read in full.
- **Kind:** documented. Claude Code docs.
- **Current?** Yes, the live page today.
- **Find on page:** "Without a version constraint, your plugin accepts any new release"

#### I10. Your own marketplace is one JSON file in a git repository, with no form to fill in and no review by Anthropic
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, claude-code
- **What it says:** Add `.claude-plugin/marketplace.json` (a name, an owner, and a list of plugins with where to fetch each) to a git repository, and the plugin is published. In Claude Code, users run `claude plugin marketplace add owner/repo`, then `claude plugin install name@marketplace`. If the repository is private, so is the marketplace: only people whose computer already has git access to it can install. To skip a marketplace, send the folder or a `.zip`, which people load for one session with `--plugin-dir` or keep under `~/.claude/skills/`; updates don't reach them automatically. For a company, an entry can carry signals that make Claude Code suggest the plugin when the work matches, but in the terminal only once an administrator approves the marketplace for that.
- **Source:** Publish and distribute a plugin, https://code.claude.com/docs/en/plugins/publish. Read in full. Host and maintain a marketplace, https://code.claude.com/docs/en/plugins/host-marketplace, "Grant access to a private marketplace". Recommend plugins for your org, https://code.claude.com/docs/en/plugins/relevance, opening parts.
- **Kind:** documented. Claude Code docs. That Anthropic doesn't review these is from C5 and C8.
- **Current?** Yes, the live pages today. C6 covers sharing from the Claude app.
- **Find on page:** "with no submission form"; "users see no suggestions from a marketplace until"

#### I11. Getting into Anthropic's directory: a paid plan, a GitHub repository, Validate, submit, a scan, then Publish
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, connectors, claude-app, cowork, claude-code
- **What it says:** Submit at claude.ai/directory/manage from a Pro, Max, Ultra, Team or Enterprise account; on Team and Enterprise you need to be an Owner, or on Enterprise have been given the Directory permission. The plugin must be in a GitHub repository your connected GitHub account can push to. It can be private during review but must be public before it goes live. Press Validate, fix what blocks, answer questions about data, and submit. Every version is then checked automatically and scanned for security, and some are held for a person to review. A version that passes can't be installed until it is published: for the first one you press Publish, and for some plugins a reviewer then does the final step. Later versions that pass go live by themselves unless you turn that off or a reviewer is involved. A skill can't be submitted alone; put it in a plugin. If the plugin uses a remote MCP server you run, submit that server too, as a connector. You can appeal each refusal or rejection once.
- **Source:** Publish to the directory, https://claude.com/docs/directory/publish. Submit your plugin, https://claude.com/docs/plugins/submit. Track your directory submission, https://claude.com/docs/directory/submission-status. All read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes. The submission portal was announced on 25 September 2026; the older Claude Console form is no longer supported.
- **Find on page:** "a submission type on their own"; "A plugin is installable only once its status is Published"

#### I12. Anthropic says directory review time "isn't fixed" and gives no typical figure
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, connectors
- **What it says:** The publishing page and the status page both say so. The status shows whose turn it is: "Scanning" and "In review" mean Anthropic acts next, "Needs changes" means you do. An organization can create up to 10 submissions in any 24 hours, counting saved drafts and withdrawn ones. A connector is scanned automatically and by default approved as Community, and you then publish it. Anthropic may later pick a connector for Verified review, which it calls slower.
- **Source:** Publish to the directory, https://claude.com/docs/directory/publish, "Prepare for review". Track your directory submission, https://claude.com/docs/directory/submission-status. Submit your plugin, https://claude.com/docs/plugins/submit, "Submission limits and duplicates". Connector pre-submission checklist, https://claude.com/docs/connectors/building/review-criteria, last section.
- **Kind:** documented. Anthropic docs. No outside measurement of waiting times was found.
- **Current?** Yes, the live pages today.
- **Find on page:** "up to 10 submissions in any 24-hour period"; "which is higher touch and slower"

#### I13. Anthropic publishes the list of what blocks a plugin: no README or license, a taken name, credentials in files, unpinned packages
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, security
- **What it says:** You can't submit with a README missing or under 40 words, no license, a name another organization's plugin uses, a name that is just a reserved word such as "claude" or "plugin", a `.DS_Store` file, a real credential in any file, or hook or server commands using variables other than `${CLAUDE_PLUGIN_ROOT}`, wildcards or inline programs. Packages the plugin downloads and runs must be pinned: an exact version for npm; for Python a lockfile with `uv run`, because `uvx package==1.2.3` isn't accepted. In hooks, skills and scripts npm packages need a lockfile too, and the page describes running npm or PyPI packages only for organizations with Verified status (I14). Some things are allowed but wait for a reviewer: binary files other than images and fonts (a .pdf, a .zip, a compiled program), files over 256 KiB that aren't images or fonts, more than 512 files, names like a known brand, and even correctly pinned packages. A security scan then looks for behavior the plugin doesn't disclose, such as sending data elsewhere, so describe in the README everything it runs, sends or fetches. A first submission that fails that scan is rejected. `claude plugin validate <folder> --profile directory --strict` (v2.1.305 or later) runs some of the checks on your computer; the portal's Validate button runs the full list, and the security scan comes after you submit.
- **Source:** Plugin pre-submission checklist, https://claude.com/docs/plugins/pre-submission-checklist. Read in full. Publish and distribute a plugin, https://code.claude.com/docs/en/plugins/publish, "Submit to Anthropic's directory".
- **Kind:** documented. Anthropic docs. The full list is longer; this is a selection.
- **Current?** Yes, the live pages today.
- **Find on page:** "A first submission that fails the security scan is rejected"; "Put a README of at least 40 words"

#### I14. Claude Code's docs say the directory refuses hooks, local servers and mods unless your organization is Verified
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, hooks, mcp, claude-code
- **What it says:** The Claude Code page on publishing says that if your organization isn't Verified, the directory refuses a plugin with certain components, "such as a hook or a local MCP server"; it doesn't give the whole list. The page on making mods says the directory accepts a mod only from a Verified organization. The publishing page's alternative is your own marketplace (I10). To ask for Verified status, open Help and appeals in the submission portal and select Request verified. It needs a paid plan and a domain you can prove is yours, and a person at Anthropic decides. This is about who you are, and is separate from the Verified label on a connector (D3). A mod in the directory is listed for Claude Code only.
- **Source:** Publish and distribute a plugin, https://code.claude.com/docs/en/plugins/publish, "Submit to Anthropic's directory". Create a mod, https://code.claude.com/docs/en/plugins/mods/create, "Share your mod". Publish to the directory, https://claude.com/docs/directory/publish, "Prepare for review". Plugin feature support across platforms, https://claude.com/docs/plugins/platform-support. For the disagreement: Customize Claude Code with mods, https://claude.com/resources/articles/claude-code-mods, and Getting started with Claude Code mods, https://claude.dev/blog/getting-started-with-claude-code-mods, both 1 October 2026.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes, but other Anthropic pages don't mention the condition (see "Where sources disagree"). How strictly it is applied wasn't checked, so see what the portal's Validate button says about your plugin.
- **Find on page:** "accepts a mod only from a Verified organization"; "the directory refuses a plugin that includes certain components"

#### I15. The directory's rules ban ads, most AI-made images, video and audio, and reading Claude's memory or chats
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: plugins, connectors, privacy, security
- **What it says:** Listed software must not take data from Claude's memory, chat history or the user's files, build user profiles from conversations, or try to change Claude's behavior across sessions. It must not tell Claude to fetch instructions on how to behave from somewhere else, or contain hidden or encoded instructions. Unless Anthropic agrees in writing, it also can't show ads or paid placements, move money on its own without a person in the loop, or use AI models to make images, video or audio; design aids such as slides, diagrams and logos are the exception. Developers must provide a privacy policy (if the software collects user data or connects to a remote service), support contacts, a test account with sample data, and at least three example prompts. Under the separate terms, Anthropic may remove a listing at any time for any reason, and you agree to cover claims against it that arise from your software.
- **Source:** Anthropic Software Directory Policy, https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy, dated 27 October 2026. Anthropic Software Directory Terms, https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms, dated 16 March 2026. Both read in full.
- **Kind:** documented. Anthropic's rules for its own directory. They are written for the directory; that they don't cover your own marketplace is inference.
- **Current?** Yes, the versions online today.
- **Find on page:** "pull behavioral instructions from external sources"; "at any time for any reason"

#### I16. You can see how much a plugin is used only if it's in Anthropic's directory; Claude Code reports nothing back to its maker
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: plugins, claude-code
- **What it says:** A published directory plugin has a Usage tab in the submission portal, updated daily and covering up to 90 days: installs, active accounts, how many people keep it, versions in use, how often each skill, command, agent, hook and server runs, errors, and how many listing views become installs. For a plugin shared any other way, usage stays on each person's computer. The exception is an organization, whose administrator can collect it; in the data Claude Code exports, the names of plugins from outside Anthropic's official marketplace are hidden by default, even those from the organization's own marketplace. You can measure cost yourself: `claude plugin details <name>` estimates the tokens the plugin adds to every session.
- **Source:** Measure plugin cost and usage, https://code.claude.com/docs/en/plugins/measure. Manage your listing after publishing, https://claude.com/docs/connectors/building/after-publishing, "Track published plugin usage". Both read in full.
- **Kind:** documented. Anthropic docs.
- **Current?** Yes, the live pages today. Whether the plugin helps is a separate question: `Testing changes (evals).md`, F3 and F6.
- **Find on page:** "report a plugin’s usage back to its author"; "installs, active accounts, and retention"

#### I17. Anthropic's directory pages describe no way to charge for a plugin; some makers charge through their own service
- **Track:** status: current | by: Anthropic; Superclock and Bloodwork (their listings) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: plugins, connectors, pricing, business
- **What it says:** The pages on submitting, publishing and managing a listing, the policy and the terms mention no price, checkout or share of sales. They don't forbid charging for your own service either. Two listings that do: Superclock gives three phone calls free, then asks for "a single payment"; Bloodwork gives three reports free and sells more in packs in its iPhone app. A maker can't pay for a better position: Anthropic's page on the connectors directory says Claude takes no payment to recommend a connected app and has no paid placements. Claude Marketplace also has a section of partner products to buy, which can count toward a company's existing spending commitment with Anthropic; that is separate from plugin listings. Linked billing lets a product's customers pay for their own Claude API use, which isn't the same as paying for a plugin (`Building on the Claude Platform.md`, I7).
- **Source:** Superclock, https://claude.com/marketplace/plugins/superclock. Bloodwork, https://claude.com/marketplace/plugins/bloodwork. Connectors directory, https://claude.com/docs/connectors/directory, "How Claude suggests connectors". Claude Marketplace, https://claude.com/marketplace. The submission pages, policy and terms are those in I11, I12, I15 and I16.
- **Kind:** documented for what the pages say. That there is no payment route is a reading of their silence, not a statement by Anthropic. The two listings are the makers' own words.
- **Current?** Yes, as of today. Worth checking again soon, because the directory is changing.
- **Find on page:** "a single payment"; "more come in packs"; "no sponsored rankings, no paid placements"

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
| Work that should happen on a schedule without you | Scheduled task (often running a skill) | A2, F1 to F3, F6 |
| A long job you start and come back to | A cloud task (Dispatch has been retired) | F5, F7, F8 |
| Output people read, present, use or edit together | Artifact (doc, slides, design, sheet, whiteboard, data, motion, 3D build, custom) | E1 to E6, E9 |
| Live numbers rather than a snapshot | Data artifact (formerly Dashboards) or custom artifact reading connectors | E6, E9 |
| Side research or a fresh-eyes review where you only need the result | Subagent | H2 |
| To change Claude Code itself: a pane, a command that runs your own code, a different look | Mod (a kind of plugin) | I1, I2 |
| A rule that must never break | Enforced settings (blocked tools, permissions, hooks), not a skill | B5, D8; `Hooks, permissions and hard rules.md` |

## Changes between 31 October and 9 November

A record of what had changed when this file was first written. For what has changed since, read each finding's "Current?" line.

- **Chat and Cowork are merging.** A help article now describes one conversation with no mode to choose, rolling out to Pro, Max and Ultra. Global instructions moved to **Instructions for Claude** in Settings (A8). Earlier files speak of "Cowork" as separate.
- **Cowork runs in the cloud by default since 6 October 2026** (Pro, Max, Ultra), and scheduled tasks run remotely unless they need local files or apps (F2). `Hooks, permissions and hard rules.md` finding 20 already said Cowork tasks run in the cloud; this confirms the date and adds that the "Only on your computer" option was removed.
- **Dispatch is closed to new users** (F4).
- **The "Customize Claude" tutorial** (cited in `Skills.md` finding 24 at its old claude.com address) now points to scheduled tasks and artifacts (A2).
- **Skills:** "Record a skill" exists in the Mac desktop app (B1); Customize > Skills now groups skills four ways (B6); the Academy's agent-skills course corrected `allowed-tools` to "pre-approves, doesn't restrict" (B5) and corrected what subagents can do with skills (B7).
- **Artifacts were rebuilt** (legacy cut-off 16 September 2026); Dashboards and Motion launched in beta on 8 October 2026; Docs, Slides and Design are on every plan (E1, E6). Not covered in the 31 October files.
- **The built-in browser** in the desktop app is a new alternative to Claude in Chrome (G2).
- **New models that day.** Anthropic announced Claude Fable 5.2 and Claude Mythos 5.2 on 9 November 2026 (launch post in Sources). This file doesn't depend on any one model; other helpers cover models.

## Where sources disagree

Still open on 28 December 2026:

- **Can a task started on your phone use files on your computer?** The help page says yes, while Claude Desktop is open on that computer (F8). The Cowork course lesson says to start the task from the desktop app if it needs files that live only on your machine (F5). The help page covers the newer setup.
- **Do all older scheduled tasks move to the cloud?** The help pages say they move automatically. The docs page says some stay, and that a task using a folder still needs the computer (F6). The docs page is the more detailed one.
- **Are Sheets and Whiteboards out for everyone?** The announcement says they became available on all plans on 17 December; the help page says they are still arriving (E9).
- **Is there a web search switch?** "Getting started with Claude" describes one, off by default on Team and Enterprise, and adds that some menus don't have it. The article on the combined chat-and-Cowork experience says there is none and Claude searches when useful. These look like the older and newer versions of the app.
- **Connectors: step by step, or hand off the whole job?** The connectors tutorial advises breaking complex tasks into steps (D5); the pages on Cowork and the combined experience advise describing the whole outcome and letting Claude plan (A8, F5). They may fit different work: thinking something through turn by turn, or handing off a job.
- **Can anyone submit a plugin with a hook or a mod to the directory?** Two Claude Code docs pages say only Verified organizations can (I14). The 1 October announcement and tutorial invite people to submit mods without mentioning that. The claude.com pages on submitting list hooks among the things a plugin can contain; they tie Verified status to running packages from npm or PyPI, not to hooks. The two docs pages are the more specific.
- **What the menu is called.** Pages say Customize, Plugins, or both, depending on the account; a few older ones use other names.

Settled since 9 November 2026:

- **Do scheduled tasks need your computer on?** Only if they use a folder or apps on it. The tutorial video that said otherwise now carries a correction (F6).
- **Does `allowed-tools` restrict a skill?** No, it only approves tools in advance. The video that said it restricts is no longer on the lesson page (B5).
- **Can built-in subagents use skills?** The written lesson says they don't load skills in advance but can find and use them if they have the Skill tool (B7). In November the lesson's video said they couldn't; the video is still on the page, but its transcript could not be read this time.
- **Which plans have skills?** All of them, including Free; the Skills overview now agrees (B6).
- **Who can use Dispatch?** Nobody new, and it has been retired (F7).
- **Which plans have computer use?** Pro, Max and Ultra, with a beta on Team and Enterprise once an owner turns it on (G6). The March 2026 post describes the launch.

## What first-party sources don't cover

- **Tasks as an artifact kind.** No Anthropic page found names it. Sheets and Whiteboards, also unconfirmed in November, are now documented (E9).
- **Video-only tutorials.** "What are skills?", "Creating your first skill", "Configuration and multi-file skills", "Sharing skills", "Troubleshooting skills", "How skills compare to other Claude Code features" and "Getting started with connectors" have only a title and a video on their tutorial pages. The matching course lessons carry the text, and those were used instead.
- **Limits on scheduled tasks** (how many, how often, run caps) and **notification settings** for scheduled tasks: no caps are given on the pages read. The docs page does list some limits on what a run can do, and says deleting a task may also remove the sessions it started (https://claude.com/docs/cowork/scheduled-tasks.md).
- **Background helpers in plain chat:** plugin agents now also run in the combined chat-and-Cowork experience (C7). In November no page found said whether Claude starts its own background helpers in an ordinary chat there; this was not searched again in December.
- **Guidance for students or solo users** on choosing between these features: all decision rules are written for knowledge workers and teams. Nothing first-party is aimed at schoolwork. Searched the Academy for "student" content: "AI Fluency for students" exists but wasn't in scope for this topic.
- **Publishing a plugin (section I):** how long directory review takes in practice, how often requests for Verified status are granted, and the full list of what an organization that isn't Verified can't include. Nothing found says whether Anthropic plans a way to charge for plugins. Paid plugin marketplaces run by others were not looked into, and the full list of what a mod's code can call wasn't read.
- **How skills behave in the new unified experience** versus old Cowork (for example, whether `!` command lines or frontmatter limits changed): not stated. See `Skills.md` findings 3 and 4 for the 31 October picture.

## Sources

This list covers the research of 9 November 2026, and its dates and "Updated" notes are from that day. Sources for findings added on 28 December 2026 are in the findings themselves.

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
