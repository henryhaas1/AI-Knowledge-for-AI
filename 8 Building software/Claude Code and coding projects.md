# Claude Code and coding projects

How to set up and run a coding project (an iOS app, a web tool, a script, a class project) with Claude Code, from Anthropic's own courses, docs and posts: which surface to use, what goes in the repository for Claude, the explore-plan-code-commit loop, giving Claude a check it can run, reviewing what it did, keeping sessions focused, effort and model, permissions, running work in parallel or while you're away, and Claude on GitHub and GitLab. It matters because most of what makes a coding session go well or badly is not the prompt's wording but whether Claude knows what "done" means, can check its own work, and is working in a focused session on a repository that holds what it can't work out on its own. The earlier research files (`Files, memory and organization.md`, `Skills.md`, `Subagents.md`, `Hooks, permissions and hard rules.md`, `Long chats and context.md`, all 31 October 2026) cover the Claude Code features themselves for a non-coding folder; this file adds what is specific to coding projects and what is new, and points back to them rather than repeating them.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. On 28 December 2026 new findings were added and the older ones judged again; dated notes in the "Current?" lines say what changed.

## In short
As of 2027-01-01.

- Start coding work on Opus 5.6 at medium effort. Use low effort for quick back-and-forth, raise it where hidden problems are likely, and choose Fable 5.2 for days of unattended work. (E4, E7, E8)
- Give Claude a check it can run by itself, and say what "done" means. For anything important, have it write the tests first, read them yourself, then stop it from changing them. (C1, C2, C8, C9)
- Keep the project's CLAUDE.md file short: the command that runs the tests, what the code can't show, and mistakes you have corrected twice, each with its reason. Leave out folder lists, your stack and capitals. In a very large repository, give each part its own CLAUDE.md and settings, and start Claude there. (A3, A4, A9, H5)
- For one careful change, ask for a plan, question it, then let Claude build. For a big open problem, give the goal and a score to beat, and leave the method to Claude. (B1, B3, B8)
- Read the changes themselves, not Claude's summary. Then get a second review with /code-review. In the desktop app or on the web, commit and run /clear first so the reviewer starts fresh. (D1, D2, D5)
- Save the project in git before you start and commit often. It is your way back when Claude goes wrong, and undoing inside Claude Code doesn't cover everything. Before using /ship, look at what is waiting to be committed: in a private repository it can include every changed file, and it notices secrets only by file name. (A2, D6, D7, E2, G8)
- Auto mode judges whether an action is dangerous, not whether the code works. Add deny rules for anything you couldn't undo. On a Mac or Linux, turn on the sandbox too, because without it a script can open files a rule was meant to protect. Before using `claude -p` on code you didn't write, read its `.mcp.json` and `.claude/settings.json`: that command starts what they list without asking. (F1, F2, F6, F10)
- Before a long run without you, settle what "done" is, what Claude may touch, what stops it and who checks the result. In a Project, cloud threads ignore your repository's deny rules and hooks, so protect the main branch on GitHub. (G3, G5, G6)
- Putting Claude to work on GitHub? By default only people with write access can set it off; leave it that way. A passing check can mean that nothing was reviewed, or that bugs were found, so require a person's approval with a branch rule. Code Review and PR Steward, for organizations, bill on top of the plan: set a spending limit first. (I3, I4, I7, I8, I9, I10)
- Working alone from your own computer, you need only Git and GitHub's command-line tool, and the repository can stay private. Look at what is being committed before it is pushed, because deleting it later doesn't remove it, and keep video out. (I15, I17, I19, I20)
- In the desktop app, a side job can run as its own session, listed under the one that suggested it. Commit before you archive a session that has its own worktree. (G19, G20)
- Building an iPhone app on a Mac? The Claude desktop app can now run it in the simulator and tap through it (a public beta). Don't sign in to real accounts there. (C6, C12)

## Contents

- Findings
  - A. Setting up a project and its instruction files
  - B. The core loop: explore, plan, code, commit
  - C. Giving Claude a way to check its own work
  - D. Reviewing what Claude did
  - E. Keeping sessions focused: steering, rewinding, clearing, effort and model (E7 added after the first check)
  - F. Permissions and secrets in a coding project (F3 added after the first check)
  - G. Working in parallel and while you're away
  - H. How to organize a repository for Claude
  - I. Claude on GitHub and GitLab: workflows you run and services Anthropic runs
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. Setting up a project and its instruction files

#### A1. Pick the surface by how you want to work: terminal gets features first, Desktop for visual review and parallel sessions, web for GitHub repos and work that runs while your laptop is closed
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, claude-app
- **What it says:** Claude Code runs in the terminal, VS Code (and Cursor), JetBrains, the Claude desktop app (the "Code" tab) and the web (claude.ai/code, also in the Claude mobile app). The Academy's install lesson says the terminal is "your best bet" if you want new features first, the IDE plugins are nearly identical, Desktop is good for letting Claude run in the background, and the web is good for working remotely on a project through a GitHub repository (running several sessions in parallel is mentioned only in the video transcript; the overview page says the web can run multiple tasks in parallel). Whatever folder you start `claude` in, Claude can reach that folder and everything under it. The native installer (curl on macOS, Linux and WSL; a PowerShell or CMD command on Windows) updates itself; Homebrew and WinGet installs don't. The overview page adds that all surfaces share one engine, so a repo's `CLAUDE.md`, settings and MCP servers work in all of them; that the desktop app includes Claude Code (no separate install) and needs a paid plan; and that `/desktop` moves a terminal session into the desktop app, and `claude --teleport` pulls a web session into the terminal.
- **Source:** Claude Code 101, lesson "Installing Claude Code", https://academy.claude.com/courses/claude-code-101/installing-claude-code, section "Which One Should I Use?" (live, undated). Overview, https://code.claude.com/docs/en/overview, sections "Get started", "Work from anywhere", "Use Claude Code everywhere" (live doc, undated). Both read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** Current. The Academy lesson's video transcript lists Pro, Max and Enterprise logins; its written text adds Ultra and Team, so the text is newer than the video. **28 December 2026:** The lesson and the overview page still say this. New since: Claude Code Projects, where one conversation starts and follows several cloud sessions at once (G6).
- **Find on page:** "the terminal is your best bet — features ship there first"; "Each surface connects to the same underlying Claude Code engine"
- **Bears on:** For a solo project, starting in the terminal or Desktop on your own machine and using the web once the code is on GitHub follows from these descriptions (helper's inference).

#### A2. Put the project in git, with at least one commit, before the first real task
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents | see: E2, G3
- **What it says:** `/diff` and `/code-review` both read git's record of what changed, so they show nothing in a folder that isn't a git repository. The Academy's code-review lesson says: if the project isn't in git yet, ask Claude to set it up and make a first commit before the next task. Worktrees (`claude --worktree`) need at least one commit and fail in an empty repository. Cloud sessions clone from GitHub. `/rewind` still works without git because Claude Code tracks its own edits, but it does not undo files changed by shell commands.
- **Source:** Claude Code 101, lesson "Code review", https://academy.claude.com/courses/claude-code-101/code-review, box "Nothing shows up in /diff?" (live, undated). Common workflows, https://code.claude.com/docs/en/common-workflows, "Run parallel sessions with worktrees" (live doc). Both read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** The advice in the title holds; some details under it have changed. **28 December 2026:** Still true: a worktree needs at least one commit (https://code.claude.com/docs/en/common-workflows), and `/code-review` with no target compares your commits and your uncommitted changes to tracked files (https://code.claude.com/docs/en/code-review-local). The Academy lesson (https://academy.claude.com/courses/claude-code-101/code-review) still has its box about an empty `/diff`, with the advice to have Claude set up git and make a first commit before the next task. It adds that a new file not yet added to git shows in `/diff` without its lines. Changed: the `/diff` panel needs a git repository, but its view of each turn comes from Claude's own edits, not git (https://code.claude.com/docs/en/interactive-mode). `claude --cloud` can upload a local repository that isn't on GitHub, if it has at least one commit (https://code.claude.com/docs/en/claude-code-on-the-web). `/rewind` does undo shell changes made to a file after Claude edited it; files changed only by shell commands stay as they are (https://code.claude.com/docs/en/checkpointing).
- **Find on page:** "so the repository needs at least one commit first"; "ask Claude to set it up and make a first commit"
- **Bears on:** Any coding project, however small, benefits from `git init` and a first commit before the first task, because review, worktrees and cloud work all assume git (helper's inference).

#### A3. Writing the first CLAUDE.md: generate it with `/init`, then cut; keep commands, misleading spots, unwritten decisions and repeated corrections
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, claude-code | see: A9
- **What it says:** Four first-party pages agree on the content and differ a little on timing.
  - Claude Code 101 recommends starting a new project with no `CLAUDE.md` at all, so you see where you keep correcting Claude, then running `/init` when ready. Its example file has three short sections: Project (the stack), Commands (dev server, tests, lint) and Code Style. It says to start with "your stack, your preferences, and your commands" and build from there.
  - The AI-native SDLC playbook says run `/init`, then cut the result to what a new teammate needs on day one: build, test and lint commands, the conventions that matter, and "Things Claude gets wrong". Keep it under a page and check it into git. Working rule: when Claude makes the same mistake twice, the correction goes in.
  - The best-practices page says `/init` gives a starting version and the remaining work is mostly removing lines. What belongs: the exact test, typecheck and lint commands, including how to run a single test file; places where the code misleads (an old pattern that must not be copied, a folder that looks unused but isn't); decisions not in the repo; anything corrected twice.
  - The memory page adds that `/init` improves an existing file rather than overwriting it, reads an existing AGENTS.md, `.cursorrules` or `.windsurfrules`, and that setting `CLAUDE_CODE_NEW_INIT=1` turns on an interactive flow that asks whether to set up `CLAUDE.md` files, skills and hooks, explores with a subagent, asks follow-up questions, and shows a proposal before writing files.
- **Source:** Claude Code 101, "The CLAUDE.md file", https://academy.claude.com/courses/claude-code-101/the-claude-md-file, "Tips" and "Recap" (live, undated). The AI-native SDLC playbook, "The CLAUDE.md", https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md, "How to execute it" (live, undated). Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Keep CLAUDE.md short" (live doc). How Claude remembers your project, https://code.claude.com/docs/en/memory (as summarized by the fetch tool; the page is over 100,000 characters). All read 9 November 2026.
- **Kind:** Academy course lessons; Anthropic docs
- **Current?** Current. Size limits (under 200 lines) and `/doctor` audits are already in `Files, memory and organization.md`, A4 and A5; not repeated here. **28 December 2026:** The commands, misleading spots, unwritten decisions and repeated corrections still belong in the file. Listing your stack does not, according to Anthropic's 16 December post: Claude can read it from the code (A9). The beginner course still shows a stack line.
- **Bears on:** Taken together, the pages point to a `CLAUDE.md` that is mostly commands Claude can run to check itself, plus the few things that trip it up (helper's inference). Describing the folder layout is now listed as advice to stop following (see `Files, memory and organization.md`, A5).

#### A4. Phrasing rules that make CLAUDE.md lines stick: checkable, name the replacement, spend emphasis sparingly, treat each miss as a bug report
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, prompting | see: A9
- **What it says:** The "Claude Code in action" lesson on `CLAUDE.md`:
  - The file is guidance, not enforced configuration; every line competes with the others, so a longer file is followed less reliably. "The leaner the file, the more of it Claude actually follows."
  - Before writing a rule, ask whether it is a hard line (it belongs in a hook) or a convention (it belongs here).
  - Four locations load together: managed policy, user, project, and local (gitignored, just you, this repo). Local suits notes for your own branch.
  - Imports (`@path`) tidy a file but everything still loads up front.
  - Be specific and checkable: not "follow best practices for API routes" but "put new API routes in src/api/handlers, one per file" (sample text).
  - Name the replacement: not "don't use default exports" but "use named exports, not default exports" (sample text).
  - Emphasis is a budget: words like IMPORTANT raise a rule only relative to quieter lines, so spend it on the two or three rules that hurt most when broken.
  - Keep the file under revision: when Claude does the wrong thing, treat it as a bug report against the file and ask Claude to add the rule.
- **Source:** Claude Code in action, "A CLAUDE.md that follows", https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows (live, undated), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. Consistent with the best-practices page, whose "What you can stop doing" table says current models follow a plainly worded line and that piling on emphasis mostly makes Claude over-apply the rule. **28 December 2026:** The lesson has been rewritten and renamed. Checkable lines, naming the replacement and treating each miss as a bug report are still there; spending emphasis sparingly has become wording the rule plainly instead of shouting, and Anthropic's December post says capitals make Claude apply a rule too widely (A9).
- **Bears on:** How to word any project's instruction file, not just a coding one (helper's inference).

#### A5. [Partly replaced, see Files, memory and organization A12] Personal notes go in CLAUDE.local.md; a repo that already has AGENTS.md gets a CLAUDE.md that imports it
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, claude-code | see: Files, memory and organization A12
- **What it says:** CLAUDE.local.md at the project root loads alongside `CLAUDE.md` (after it, at the same level), holds private per-project notes such as sandbox URLs or test data, and should be gitignored (`/init`'s personal option does this). A gitignored CLAUDE.local.md exists only in the worktree where you made it; to share personal notes across worktrees, import a file from your home folder instead. If the repo already uses AGENTS.md for other coding agents, the memory page says to make a `CLAUDE.md` that imports it (@AGENTS.md), or symlink it (on Windows, use the import).
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory (fetch-tool summary quoting the page), read 9 November 2026. Best practices, "Keep CLAUDE.md short" (last paragraph).
- **Kind:** Anthropic docs
- **Current?** The first half holds; the AGENTS.md half is replaced. **28 December 2026:** CLAUDE.local.md still works as described. But from version 2.1.277 Claude Code reads an AGENTS.md by itself when there is no CLAUDE.md or CLAUDE.local.md in the working folder or above it, so a repo with only AGENTS.md needs no import (https://code.claude.com/docs/en/memory, "AGENTS.md"). The import, or the symlink, is now for a project that also has a CLAUDE.md, or a session that can't load AGENTS.md. The trap: a private CLAUDE.local.md counts as a CLAUDE.md here, so adding one stops Claude from reading AGENTS.md. To keep both, set "Project instructions" in `/config` to `claude-md-and-agents-md`, or import AGENTS.md from a CLAUDE.md.
- **Find on page:** "create a CLAUDE.local.md at the project root"; "Claude reads AGENTS.md only when you have no CLAUDE.md"
- **Bears on:** If a project was started with another AI coding tool, one import line keeps both tools reading the same rules.

#### A6. Which instruction surface owns which rule, as the coding courses put it
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, skills, hooks, claude-code
- **What it says:** Several Academy lessons draw roughly the same split: `CLAUDE.md` for project-wide standards and conventions that always apply (naming, where files go, always using TypeScript strict mode; the skills course also lists constraints like never modifying the database schema here); a skill for a procedure or reference needed only for one kind of task (a PR review checklist, a release procedure); a hook for anything that must never be skipped (never pushing to main, in "A CLAUDE.md that follows"; always formatting after an edit, in Claude Code 101's hooks lesson); a subagent for isolated work or different tool access; MCP for outside tools. Skills are request-driven, hooks are event-driven. "If you've typed the same multi-step instruction twice, that's a skill." The SDLC playbook adds that a skill is an advisory control: it makes violations rare, and a hook behind it (plus the same check in CI) makes them close to impossible.
- **Source:** Introduction to agent skills, "Skills vs. other Claude Code features", https://academy.claude.com/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features. Claude Code in action, "Verification skills", https://academy.claude.com/courses/claude-code-in-action/verification-skills, "Which instruction surface owns which rule". The AI-native SDLC playbook, "Skills as institutional knowledge", https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge, "Governance considerations". Claude Code in action, "A CLAUDE.md that follows", https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows, "First, ask if CLAUDE.md is even the right tool". Claude Code 101, "Hooks", https://academy.claude.com/courses/claude-code-101/hooks, "Why Use Hooks". All live, undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current; matches the docs' comparison already summarized in `Skills.md`, finding 21, and `Hooks, permissions and hard rules.md`, findings 1 to 4. Listed here only to give the coding examples. **28 December 2026:** The lessons still divide it this way. The missing words were only the old title of one lesson.
- **Bears on:** Deciding where a new rule for a coding project goes.

#### A7. Connect tools Claude can't see: a CLI first, MCP when there's no CLI, and a code-intelligence plugin for typed languages
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: mcp, claude-code, apple, connectors
- **What it says:** With `gh` installed and signed in, Claude opens pull requests and reads review comments with no explanation; for an unfamiliar CLI, pointing it at `--help` is enough. CLIs cost less context than MCP servers because they add no per-tool listing. MCP servers come in three scopes: local (this project, you), user (all your projects) and project (a `.mcp.json` committed to the repo so everyone gets the same servers); turn off unused ones under `/mcp`. Tool search is on by default, so full MCP tool definitions stay out of context until needed. A code-intelligence (LSP) plugin for a typed language lets Claude jump to a definition instead of reading many files, and reports type errors after edits. Apple's Xcode 26.3 exposes Xcode over MCP, so Claude Code can capture SwiftUI Previews from the command line (Anthropic news, 3 February 2026).
- **Source:** Best practices, "Connect the tools Claude needs" (live doc). Claude Code 101, "MCP", https://academy.claude.com/courses/claude-code-101/mcp, "Scoping Servers" and "Context Costs" (live, undated). Manage costs effectively, https://code.claude.com/docs/en/costs, "Reduce MCP server overhead", "Install code intelligence plugins for typed languages" (live doc). Apple's Xcode now supports the Claude Agent SDK, https://www.anthropic.com/news/apple-xcode-claude-agent-sdk, 3 February 2026. All read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson; news
- **Current?** Docs current. The Academy MCP lesson's video transcript still describes switching to tool search past 10% of context, while its written text says tool search is on by default: the text is the newer statement. The Xcode post was written at the Xcode 26.3 release candidate and names no model for the agent integration. **28 December 2026:** The advice is still on the pages. The Xcode announcement is from 3 February 2026, and Claude can now also run an app in Apple's simulator (C12).
- **Find on page:** "the CLI is more context-efficient because it doesn’t add a listing"; "can integrate with Xcode over MCP and capture visual Previews"
- **Bears on:** For a SwiftUI app, the Xcode MCP connection is the first-party route for Claude Code to see the UI it builds (helper's inference; the post does not say whether Claude can run builds or tests through it).

#### A8. Output styles: Learning and Explanatory make Claude teach while it codes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, learning-with-ai
- **What it says:** Claude Code has four built-in styles besides Default. Proactive starts work right away and makes routine assumptions instead of asking. Concise leads with the result and drops narration. Explanatory adds short "Insight" blocks explaining the choices behind the code. Learning adds the same Insight blocks and, at a real design decision (error handling, a data structure, business logic with more than one valid approach), leaves a `TODO(human)` comment, tells you what to write and what to weigh, and waits for you to write it before continuing. Switch with `/output-style <style>` (or `/config`); the choice saves to `.claude/settings.local.json`. A style is an instruction, not a guarantee. Explanatory and Learning produce longer replies, which costs more output tokens.
- **Source:** Output styles, https://code.claude.com/docs/en/output-styles, "Built-in output styles", "Change your output style", "How output styles work" (live doc, undated; mentions v2.1.269 for `/output-style` in non-interactive mode), read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still describes both styles this way.
- **Find on page:** "Claude marks the spot with a TODO(human) comment in the file"
- **Bears on:** For anyone who wants to learn the code while a real project gets built, the Learning style keeps them writing the parts with real design decisions (helper's inference).

#### A9. Cut from CLAUDE.md what Claude can see for itself, and give the reason for each rule you keep
- **Track:** status: current | by: Anthropic (Lydia Hallie) | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, claude-code, prompting
- **What it says:** Newer models need less in the project's instruction file. Take out descriptions of the code (folders, the stack), "think hard", capitals such as IMPORTANT, step-by-step instructions, fixes for months-old mistakes, and anything a tool can check, such as formatting. Keep what the code can't show, such as a hidden link to an old service, and the exact command that runs the tests. Say why a rule exists: telling Claude to use the login helper in certain routes because it renews expired sessions also tells it where the helper isn't needed. The command `/doctor prompt-audit` lists lines the current model no longer needs and changes nothing until you agree; run it again after each change of model.
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, "Remove unnecessary instructions". Read in full.
- **Kind:** opinion. Anthropic on its own product; no measurements given.
- **Current?** Yes. It overtakes the part of A3 that says to list your stack, and agrees with the reworded lesson behind A4.
- **Find on page:** "Descriptions of your code, like the folder structure"; "it helps to tell Claude why"

#### A10. When Claude ignores a setting, check what loaded with /context, then try again with claude --safe-mode
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, instructions, hooks, mcp, skills
- **What it says:** `/context` shows which instruction files, skills and tools are in the session. `claude --safe-mode` starts without your customizations; if the problem goes away, one of them caused it. Common quiet failures: a hook set for `bash` instead of `Bash`, the connections file `.mcp.json` saved inside `.claude/` instead of the project's top folder, and the built-in Explore and Plan helpers, which don't read CLAUDE.md, so a rule for them has to go in the request.
- **Source:** Debug your configuration, https://code.claude.com/docs/en/debug-your-config, "See what loaded into context", "Test against a clean configuration", "Check common causes". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. New to this file.
- **Find on page:** "which launches a session with your customizations disabled"; "built-in Explore and Plan agents skip CLAUDE.md"

#### A11. If Claude Code won't install or start, run claude doctor from your shell, then match the exact error to the docs' table
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code
- **What it says:** `claude doctor`, typed in the ordinary terminal, works when `claude` itself won't start; `/doctor` is the version inside a session. Four errors and their usual causes: `command not found: claude` right after installing means the install folder isn't on your PATH, the list of places the terminal looks for programs (fix it, then open a new terminal). An error quoting `<` or HTML means the installer address returned a web page, often a passing fault or an unsupported country. A bare 403 can also be a company proxy or firewall. `Killed` on a small Linux server means it ran out of memory: installing needs about 512 MB free, and running needs a machine with at least 4 GB.
- **Source:** Troubleshoot installation and login, https://code.claude.com/docs/en/troubleshoot-install, "Find your error", "Common installation issues"; Troubleshooting, https://code.claude.com/docs/en/troubleshooting. The error table and those sections read.
- **Kind:** documented. Anthropic on its own product. It doesn't say which errors are most common.
- **Current?** Yes. Live pages. For settings, hooks or connections that don't take effect, use A10.
- **Find on page:** "run claude doctor from your shell instead"; "Install script returns HTML"

#### A12. If login misbehaves, run /status: a leftover ANTHROPIC_API_KEY can take the place of your subscription
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code
- **What it says:** `/status` shows which credential Claude Code is using. An API key set in your terminal beats a subscription login, and tools such as direnv or an editor's terminal can load an old one from a project's `.env` file without you noticing. That can show up as "Invalid API key" or "This organization has been disabled". Unset the key and run `/login`. Over SSH, in WSL or in a container, press `c` to copy the login address, sign in on your own machine's browser and paste back the code. If you are logged out again and again, check the computer's clock, and don't copy the saved login file between machines.
- **Source:** Error reference, https://code.claude.com/docs/en/errors, "Invalid API key"; Troubleshoot installation and login, https://code.claude.com/docs/en/troubleshoot-install, "Login and authentication". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Live pages that follow the current release.
- **Find on page:** "can load a stale key from a .env file"; "OAuth login fails in WSL2, SSH, or containers"

#### A13. /import brings your setup over from OpenAI Codex, Gemini CLI or Cursor
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, instructions, mcp, skills
- **What it says:** `/import` copies instruction files, MCP servers, commands, subagents and skills from those three tools, on the same computer, into Claude Code. `/import --dry-run` shows what it would do without writing anything. `/init` offers it when it finds a Codex or Gemini setup. It isn't available through Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry or Claude Platform on AWS.
- **Source:** Commands, https://code.claude.com/docs/en/commands, the `/import` and `/init` rows. Those rows read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. For a repository that only has an AGENTS.md file, no import is needed (A5).
- **Find on page:** "Bring configuration from OpenAI Codex, Google Gemini CLI, or Cursor"

#### A14. Cloud sessions, the hosted reviewers and much else in Claude Code need a claude.ai sign-in; an API key or a cloud provider isn't enough
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, pricing, api, amazon, google, microsoft
- **What it says:** The command line, editor extensions, subagents, hooks, skills, plugins and MCP servers work however you sign in. These need a claude.ai account: cloud sessions and the phone app, cloud scheduled tasks, Remote Control, computer use, the Chrome extension, artifacts, voice dictation, ultrareview and `/eval-builder`. Code Review, PR Steward and Claude Approvals also need a Team or Enterprise plan. Of the cloud providers, Amazon Bedrock lacks web search and fast mode, and Microsoft Foundry lacks fast mode. The desktop app is a partial exception: a separate setup runs it with an API key or some cloud providers.
- **Source:** Feature availability, https://code.claude.com/docs/en/feature-availability, "Availability by model provider" and "Availability by subscription plan". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes; the list changes often.
- **Find on page:** "These require signing in with a claude.ai account"

#### A15. In Claude Code, an MCP resource that fails to load is dropped with no error, and a prompt's argument is cut at the first space
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: claude-code, mcp
- **What it says:** A resource is data you attach to a message from an MCP server. If fetching it fails, for example because a service is down, Claude Code sends your message without it and shows no error; a terminal line starting "Read MCP resource" means Claude got it. A server can also offer ready-made prompts. Claude Code splits what you type after one at each space, so in the lesson's example "next Monday" arrives as "next", with no warning, unless you put it in quotes. If you write the server, choose values without spaces, such as 2027-03-01, and say so in the description.
- **Source:** Add a resource to your MCP server, https://academy.claude.com/courses/build-an-mcp-server/add-a-resource; Add a prompt to your MCP server, https://academy.claude.com/courses/build-an-mcp-server/add-a-prompt, "Keep spaces out of argument values". Both read.
- **Kind:** documented. Anthropic course on its own product.
- **Current?** Yes, though a later version could change it.
- **Find on page:** "without the resource and doesn't show an error"; "drops Monday without a warning"

### B. The core loop: explore, plan, code, commit

#### B1. The Academy's main lesson: explore, plan, code, commit, with plan mode doing the first two steps
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, prompting, delegation | see: B7
- **What it says:** "If you take one thing away from this course, let it be this workflow" (Claude Code 101). Without it, people jump straight to asking for code and spend longer course-correcting. Explore and plan are fastest in plan mode (Shift+Tab until the status bar says plan mode), where Claude reads and runs commands to explore but can't edit files. The plan is the best place to course-correct, because no code has been written yet. During coding: state success criteria explicitly, add tools that let Claude check its work (for web UIs, the Claude in Chrome extension so it can test the page), and give it a test suite you trust as the source of truth. Before committing: test it yourself, run a code-reviewer subagent (fresh eyes without the session's bias), then ask Claude for a commit message in your style. If Claude keeps hitting the same issue, ask it to save the fix to `CLAUDE.md`.
- **Source:** Claude Code 101, "The explore → plan → code → commit workflow", https://academy.claude.com/courses/claude-code-101/the-explore-plan-code-commit-workflow (live, undated); "Your first prompt", https://academy.claude.com/courses/claude-code-101/your-first-prompt. Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current Academy course (mentions auto mode). The best-practices page no longer frames the work as this loop (see "Where sources disagree"). **28 December 2026:** The course still teaches this, and it is still a good way to stay in control of one change. Anthropic's December post says the weight has moved from steering each step to setting up rules and checks before a long run (B7).
- **Bears on:** The default rhythm for any feature or fix in a coding project.

#### B2. Plan mode mechanics: how to enter, what Claude can do, the approval choices, and editing the plan yourself
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions
- **What it says:** Enter plan mode with Shift+Tab, by starting a single prompt with `/plan`, or with `claude --permission-mode plan`. Claude reads files, runs shell commands to explore, asks clarifying questions and writes a plan, but doesn't edit your source until you approve. When the plan is ready you choose: approve and continue in auto mode (or auto-accept edits if auto isn't available), approve and approve each edit by hand, or keep planning and say what to change. Ctrl+G opens the plan in your text editor so you can change it before Claude proceeds. Plans are kept in `~/.claude/plans/` (or a `plansDirectory` you set). A plan made in plan mode is re-injected after compaction (see `Files, memory and organization.md`, A7).
- **Source:** Choose a permission mode, https://code.claude.com/docs/en/permission-modes (fetch-tool summary quoting the page; page about 109,000 characters, first 100,000 read). Common workflows, "Plan before editing". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Still on the page. New: where auto mode is available, its checker reviews the commands Claude runs while planning, and a command can still change files during planning.
- **Find on page:** "Press Ctrl+G to open the proposed plan in your default text editor"
- **Bears on:** The Academy calls the plan the best place to course-correct because no code exists yet; Ctrl+G makes small plan edits quick (helper's inference on the second part).

#### B3. Interrogate the plan until a stranger could build from it, then commit it as plan.md
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, delegation, oversight
- **What it says:** The SDLC playbook's plan-mode play: give Claude the spec and ask for a plan that names the files that change, the order of the work, and the tests that prove it. Then question the plan: what could this break, which step is riskiest, what options did you decide against. Iterate until "an engineer who has never seen the conversation could implement the change" from the plan alone. Commit the approved plan as plan.md; with a solid plan, implementation is often one pass. When the build departs from the plan, update plan.md in the same commit. The plan's sample cites numbered requirements (R1 to R4) from the spec, so the plan and later review can be checked line by line. Auto mode becomes the default for routine work (a tight spec, a small blast radius, and code the tests already cover) once the guardrails (lean `CLAUDE.md`, skills, hooks, a test suite Claude can run) exist.
- **Source:** The AI-native SDLC playbook, "Claude Code plan mode as the default starting point", https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode, "How to execute it", "What it looks like", "Claude Code in auto mode" (live, undated), read 9 November 2026.
- **Kind:** Academy course lesson (written for engineering organizations)
- **Current?** Current. **28 December 2026:** The lesson still says this in the same words.
- **Bears on:** Scaled down to one person: a short intent.md (what you want and why), then spec.md, then plan.md, kept in the repo, gives a later session (or a reviewer) a record of what was asked and what was decided, without the chat (helper's inference; the playbook is written for teams).

#### B4. A specific prompt names the file, the symptom or pattern, and what "fixed" looks like; "be ambitious" tells Claude the scope you want
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-code
- **What it says:** The best-practices page gives two before-and-after pairs (sample text): instead of "fix the login bug", say users report login fails after the session times out, look at token refresh in `src/auth/`, write a failing test that reproduces it, then fix it; instead of "add a calendar widget", say follow the pattern in an existing widget file, list the features, and say "no new libraries". If you care which of two reasonable approaches Claude picks, say so. Hand over what you have instead of describing it: `@path` for a file, a pasted screenshot for a design or error, piped command output. "think step by step" and "be thorough" are ordinary text, not switches; effort is the real control. "be ambitious" still helps, because Claude tends to build the smallest thing that satisfies a request. A vague prompt is fine when you're exploring. The Platform 101 lesson gives the same shape for stubbed code: a good prompt names the file, the pattern and the end state; then review the diff. The Academy's context lesson adds that a vague prompt costs more context, because Claude has to explore more.
- **Source:** Best practices, "Write a specific prompt" (live doc). Claude Platform 101, "Building with Claude Code", https://academy.claude.com/courses/claude-platform-101/building-with-claude-code, "One prompt, working code". Claude Code 101, "Context management", "Tips for Saving Context Space". All read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lessons
- **Current?** Current. Writing a spec by being interviewed first is in `Files, memory and organization.md`, C5. **28 December 2026:** The example pair is still on the best-practices page. For a large open problem, Anthropic now also advises giving a score to beat and leaving the method open (B8).
- **Bears on:** A specific prompt is a change that costs nothing to set up (helper's inference); the best-practices page says it usually saves a round of corrections.

#### B5. Anthropic's usage research: people decide what to build, Claude decides how, and task expertise roughly doubles verified success
- **Track:** status: partly | by: Anthropic (Zoe Hitzig and others) | from: anthropic | published: 2026-06-16 | checked: 2026-12-28 | shelf: 365d | about: claude-code, delegation, adoption
- **What it says:** Anthropic's Economics team studied about 400,000 interactive Claude Code sessions from about 235,000 people (October 2025 to April 2026). Users made about 70% of planning decisions (what to build, what counts as done) and about 20% of execution decisions: "people decide what to build, and the agent decides how to build it." A typical session had about four user turns and about ten Claude actions per prompt. Claude rated each user's task-specific expertise from how precisely they framed requests, what they asked Claude to verify, and how often corrections went each way. Novice-rated sessions reached verified success (hard evidence such as passing tests or commits) 15% of the time; intermediate and above, 28 to 33%. Most of the gain came between novice and intermediate. 19% of novice-rated sessions ended abandoned, against 5 to 7% for everyone else. Occupation mattered less than expertise in the task.
- **Source:** How Claude Code is used in practice, https://www.anthropic.com/research/claude-code-expertise, 16 June 2026, by Zoe Hitzig and others (exact sentences re-fetched 9 November 2026).
- **Kind:** research
- **Current?** Sessions from October 2025 to April 2026 (published 16 June 2026). The page names Claude Sonnet 4.6 as the classifier model; it doesn't say which models the users ran, so how far the figures carry to current models is unknown (helper's note). **28 December 2026:** The page introduces the abandoned figures (19% against 5 to 7%) while discussing sessions that hit trouble, so don't read them as shares of all sessions. The link between expertise and success is a correlation, and Claude did the rating.
- **Bears on:** The parts of a session that matter most are the ones only the person can supply: a precise goal, what "done" means, what to verify, and steering when things go wrong instead of giving up (helper's inference from the measures used).

#### B6. The commit step: test it yourself, get a fresh review, let Claude write the message and the PR
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents
- **What it says:** Claude Code stages changes, writes commit messages, creates branches and opens PRs ("create a pr"; it uses `gh`). Review Claude's PR before submitting and ask it to point out risks. Claude Code links a session to the PR it creates, so `claude --from-pr <number>` finds the session later. The Academy's commit step: once you've tested it and are happy, run a reviewer subagent, then ask for a commit message in your style, and repeat for the next feature.
- **Source:** Common workflows, "Create pull requests" (live doc). Overview, "Create commits and pull requests". Claude Code 101, "The explore → plan → code → commit workflow", "Commit". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. **28 December 2026:** The steps are still in the docs. The newer /ship command does them for you and keeps going until the change is merged, with limits worth knowing (D6).
- **Bears on:** Small, frequent commits give both a history and restore points that `/rewind` doesn't cover (helper's inference from E2).

#### B7. Anthropic says its best practices for Claude Code are now more about your setup than about the prompt
- **Track:** status: current | by: Anthropic (Lydia Hallie) | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight, permissions, hooks, delegation
- **What it says:** When Claude works for hours, nobody is there to steer, approve, refuse and check, so something else must take over each job. The model does most of the steering. Auto mode, which has a second model review commands, does most of the approving. Fixed deny rules, plus a sandbox or a cloud computer, do the refusing. Tests, hooks (scripts that run at set moments), the same checks on every pull request and a fresh reviewer do the checking. Files that decide what passes should need a person's approval to change. The post warns that rules in CLAUDE.md are only requests: if one must never be broken, make it a deny rule, a hook or an automatic check. It ends with a prompt you can paste in to set this up.
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, opening and parts 1 to 4. Read in full.
- **Kind:** opinion. Anthropic's Claude Code team on its own way of working; no comparison with other ways.
- **Current?** Yes. It moves the emphasis of B1, which is about steering one change, without withdrawing it.
- **Find on page:** "about your setup"; "has to take over"

#### B8. For a big open problem, give Opus 5.6 the goal and a way to score itself, and leave the method to it
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: prompting, delegation, claude-code, opus-5.6
- **What it says:** State the outcome, give a score, a failing test or a number to beat, and say what must stay the same, but don't write out the steps. In Anthropic's demonstrations each model had an hour to build a chess engine. Opus 5.6 trained its own small neural network, which nobody had suggested, and its engines won 98 of 100 games against Opus 5.5's. It had some practice at building chess engines in training, though it also won at shogi and Go. Asked why one open-source library was slow, it found the main cause in 5 runs of 5, against 2 of 5 for Opus 5.5, both at medium effort. Plan to send a second, specific message: some of the best results came after one.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, opening and the sections on open problems and follow-ups. Read in full.
- **Kind:** reported. Anthropic showing off its own model on examples it chose, with few runs each.
- **Current?** Yes, for Opus 5.6. The post says the same approach works on smaller tasks that can be scored. Where you care how something is done, name the file and pattern as in B4.
- **Find on page:** "beat the engines Opus 5.5 built 98 times out of 100"; "keep the rest open-ended"

#### B9. When a feature costs only an afternoon, write down first what the product won't do, and what evidence from users would change that
- **Track:** status: current | by: Anthropic | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 365d | about: startups, claude-code, delegation
- **What it says:** Anthropic's playbook for founders says the cost of engineering time used to hold back extra features; now each addition looks reasonable by itself and the product sprawls. Its remedy is a short scope document written before building: what the product does, what it deliberately leaves out, and what evidence from real users would justify adding something. Reread it, with CLAUDE.md, at the start of each session. At the end, log what was built, decided and assumed.
- **Source:** MVP stage, The founder's playbook, https://claude.com/resources/guides/the-founders-playbook-building-an-ai-native-startup/mvp-stage, "Zero-friction scope creep" and "Build your MVP with Claude Code". Those sections read.
- **Kind:** opinion. Anthropic's advice on using its own product; no data.
- **Current?** The scope advice depends on no model. Put the log in a separate file rather than in CLAUDE.md, where the playbook puts it: newer advice is to keep that file short (A3, A9; the helper's reading).
- **Find on page:** "scope definition created before building begins"; "Five minutes of documentation per session"

#### B10. To bring agents into a team's process, find the stage where work waits longest and fix that one first, watching one number for speed and one for quality
- **Track:** status: current | by: Anthropic (Louis Claxton, Reshmi Krishna, Bernard Park) | from: anthropic | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, claude-code, agents
- **What it says:** Faster coding alone moves the queue to review and release. The guide says to time every stage, from request to live, over the last one to three months, then take the longest wait that has a willing owner. One speed number finds the bottleneck; one quality number, such as the share of changes undone, shows whether speed is costing quality. Put safeguards such as AI review in place before you reduce human approvals. If the test command takes more than about two minutes, find a faster subset for the part you are changing.
- **Source:** The path to an AI-native SDLC: where and how to start, https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start. Read in full.
- **Kind:** opinion. Anthropic staff advising on adopting Anthropic's products; not compared with other ways of starting.
- **Current?** Yes. Results from Anthropic's own team are in Coding agents and how software is made now E2.
- **Find on page:** "Pick one number for speed and one for quality"; "If yours takes more than about two minutes"

### C. Giving Claude a way to check its own work

#### C1. Give Claude something that comes back pass or fail; the most useful CLAUDE.md line is the command that runs it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, claude-md, coding-agents
- **What it says:** Claude stops when work looks done; without a check, "looks done" is all it has and you become the test suite. "Give Claude something it can run that comes back pass or fail." A check can be a test file, a build's exit code, a linter, a script that diffs output against a fixture, or a browser screenshot next to a mockup. Ways to require it, from Claude deciding to the harness enforcing: say it in the prompt ("run the auth tests after, and keep going until they pass", sample text); set `/goal`; add a `Stop` hook; or get a review from someone who didn't write the code (`/code-review`). Whatever you use, ask for evidence: the command and its output, or the screenshot. After Claude says it's done, the bundled `/verify` skill builds and runs the app and looks at the result, which catches what tests and typechecks miss.
- **Source:** Best practices, "Give Claude a check to run" (live doc; also its opening list of failure causes), read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The Stop-hook mechanics are in `Hooks, permissions and hard rules.md`, finding 11; not repeated. **28 December 2026:** The page still says this, and Anthropic's November and December 2026 posts put even more weight on it.
- **Bears on:** The page calls the command that runs a check the single most useful line in `CLAUDE.md`; making that command the first thing set up in a project follows from this (helper's inference).

#### C2. The SDLC feedback-loop recipe: one command per check, a measurable target, the failing test first, and a guard against weakening tests
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, evals
- **What it says:** "Always give Claude a way to verify its own work" (SDLC playbook). Steps for the person running the session:
  1. Wrap each check in one command that exits non-zero on failure (`make test`, `npm test`).
  2. In `CLAUDE.md`'s commands section, list each command with an example of healthy output.
  3. Give a measurable target ("All tests in test_status.py pass", "the screenshot matches the attached mock", sample text).
  4. For a bug: have Claude write a test that reproduces it, run it, confirm it fails for the expected reason, commit the test, and only then ask for a fix that makes it pass without editing the test.
  5. For UI: give Claude a browser or screenshot tool and the mock; implement, screenshot, compare, adjust; two or three rounds is normal.
  6. Make verification part of "done" in `CLAUDE.md` (the sample block says to run build, test and lint before reporting complete, paste the output, and fix the code, not the test).
  7. Protect the loop: a hook that blocks edits to test files during a fix task, or reject test changes in review.
  The playbook separates this loop (runs throughout the task) from a verifier subagent (one fresh-context check at the end).
- **Source:** The AI-native SDLC playbook, "Give Claude a feedback loop", https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop (live, undated), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The lesson still says this. The December post adds locking the tests so Claude can't edit them (C8).
- **Bears on:** The failing-test-first step turns "I think it's fixed" into proof, and nothing in it depends on having a team (helper's inference).

#### C3. A verification skill is the one to build first; checks can run on their own, inside another skill, chained, or on every PR
- **Track:** status: current | by: Anthropic (Claude Academy; Delba de Oliveira) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-code, coding-agents
- **What it says:** The "Claude Code in action" lesson: checking depends on you remembering to ask, so package it. A verification skill fires after a change (its description matches), runs the tests, reads the diff, checks that no test was weakened to pass, and reports pass or fail with evidence. Keep SKILL.md lean and put detail in a side file and the gates in a script (for example `check.sh`) that Claude runs rather than reads. Commit it to `.claude/skills`. The July 2026 article by Delba de Oliveira (the fetch summary describes her as a member of the Claude Code team; not re-confirmed) adds: first try the built-in `/verify`; list exact build and test commands in `CLAUDE.md`; write down the corrections you keep making, describe the procedure in plain English as you would for a new teammate, and turn it into a skill (the skill-creator plugin interviews you). Four placements: standalone (you run it, for cross-cutting checks like a pre-commit security scan), embedded (appended to the skill that makes the thing), chained (one skill calls another; Anthropic's Claude Code team chains `/code-review`, `/simplify`, `/verify` and a design-check skill), and on every PR once stable. Pitfalls: embedded checks may not fire; chains cost more tokens; don't make team-wide PR gates while the chain still changes.
- **Source:** Claude Code in action, "Verification skills", https://academy.claude.com/courses/claude-code-in-action/verification-skills (live, undated). Building verification loops in Claude Code with skills, https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills, 22 July 2026, by Delba de Oliveira (fetch-tool summary). Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic article
- **Current?** Current. The article calls Code Review a research preview; it became generally available on 15 October 2026 (see D4). **28 December 2026:** The lesson still says this. Claude Code now reminds Claude to use a skill named verify before it commits.
- **Bears on:** Turning "remember to check" into something that happens by itself.

#### C4. `/goal`: let Claude keep going until a condition its own output can show is true
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents
- **What it says:** `/goal <condition>` starts work at once and, after every turn, a small fast model reads the conversation and judges the condition met, not yet met (Claude keeps going, using the reason as guidance) or impossible. The evaluator doesn't run commands or read files, so "write the condition as something Claude's own output can demonstrate", for example that tests pass, because the test output appears in the transcript. A good condition has one measurable end state, a stated check ("`npm test` exits 0"), and constraints ("no other test file is modified"). Up to 4,000 characters. Bound it with a clause like "or stop after 20 turns". One goal per session; `/goal` shows status, turns and tokens; `/goal clear` ends it; `/clear` removes it. It doesn't change the permission mode, so pair it with auto mode for unattended turns. It is a wrapper around a session-scoped prompt-based Stop hook; evaluator tokens are usually negligible. Use it for substantial work with a verifiable end state.
- **Source:** Keep Claude working toward a goal, https://code.claude.com/docs/en/goal (live doc, undated; mentions v2.1.234 to v2.1.269), read 9 November 2026. Also Claude Code in action, "Steering long sessions", "Goal".
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. **28 December 2026:** The goal page still says this.
- **Bears on:** Long runs where Claude might stop with a progress summary while items are still open.

#### C5. Hooks for a coding loop: lint after each edit, tests before the turn ends, and the exit-code trap
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: hooks, claude-code
- **What it says:** The Academy hook lessons, coding specifics: a `PostToolUse` hook on `Edit|Write` runs the formatter or linter after every edit (Prettier, gofmt, Ruff); a `Stop` hook runs the tests and refuses to end the turn on failure. Exit code 2 blocks and feeds stderr back to Claude; exit code 1 does not block, so a hook meant to stop something must exit 2. `PostToolUse` runs after the tool, so it can't prevent the edit but can send the failure back. To put context back after compaction, use a `SessionStart` hook with the `compact` matcher (not `PostCompact`), for example printing the files you've been working on. A `PreToolUse` hook can rewrite a command with `updatedInput` (for example, redact a secret) instead of blocking it; `updatedInput` replaces the whole input, so echo back unchanged fields. The SDLC playbook adds that an `Edit|Write` hook doesn't fire when a shell command rewrites a file, so run the same check in CI too; and that build-time hooks should be fast and scoped to the changed file, with full test suites at commit or PR.
- **Source:** Claude Code in action, "Hooks", https://academy.claude.com/courses/claude-code-in-action/hooks, and "Trust it: Verifying unsupervised runs", https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs. Claude Code 101, "Hooks", https://academy.claude.com/courses/claude-code-101/hooks. The AI-native SDLC playbook, "Skills as institutional knowledge", "Hooks as build-time guardrails". All live, undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. Hook events, deny precedence and the block cap are in `Hooks, permissions and hard rules.md`, findings 7 to 11. **28 December 2026:** Still right that exit code 1 blocks nothing. The lesson now adds a gap: a test-running Stop hook that exits with 2 can still let Claude finish if the error text looks like a missing file, so it advises answering with JSON for that hook.
- **Find on page:** "To block an action, exit 2. Exit 1 feels like an error"; "exit 2 can let Claude stop when a test reports a missing file"
- **Bears on:** Which two or three hooks a small coding project actually needs: format or lint after edit, tests at Stop (helper's inference from the lessons).

#### C6. Let Claude see the UI: Claude in Chrome, the desktop app's preview pane, and Xcode Previews
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, browsers, claude-app, apple
- **What it says:** For web UIs, the Academy recommends the Claude in Chrome extension so Claude Code can control a tab and test the page before calling it finished. The desktop app can start your dev server and open it in a Browser pane (Cmd/Ctrl+Shift+B), where Claude screenshots, inspects, clicks and fixes issues; servers are configured in `.claude/launch.json`, and auto-verify is on by default (not in SSH sessions). For SwiftUI, Xcode 26.3 lets Claude capture Previews to see the interface, and Claude Code can reach this over MCP (A7). The SDLC playbook calls a way for Claude to see the result crucial for UI work.
- **Source:** Claude Code 101, "The explore → plan → code → commit workflow", "Code" tips. Desktop application, https://code.claude.com/docs/en/desktop (fetch-tool summary; first 100,000 of about 117,000 characters). Apple's Xcode now supports the Claude Agent SDK (3 February 2026). SDLC playbook, "Give Claude a feedback loop", "Infrastructure". Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs; news
- **Current?** Current, except the Xcode post's details date from February 2026. **28 December 2026:** The desktop preview and Xcode Previews are still documented. For an iPhone app Claude can now also run and tap through the simulator itself (C12).
- **Find on page:** "takes screenshots, inspects the DOM, clicks elements, fills forms"
- **Bears on:** Visual apps need a visual check, or "done" means only "it compiles" (helper's inference).

#### C7. Tests must be close to perfect when Claude works unattended, and test output should be short and greppable
- **Track:** status: partly | by: Anthropic (Nicholas Carlini) | from: anthropic | published: 2026-02-05 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, harness, evals
- **What it says:** In Anthropic's parallel-Claude C compiler project (16 agents on Opus 4.6, nearly 2,000 sessions), the author found Claude will solve whatever problem the tests describe, so the verifier must be nearly perfect or Claude solves the wrong problem. Late features kept breaking earlier ones until a CI step blocked commits that broke existing tests. Because Claude has poor time sense and could spend hours on full test runs, the harness had a default fast mode that ran a random 1% or 10% sample (fixed per agent, different across agents so all files got covered).
- **Source:** Building a C compiler with a team of parallel Claudes, https://www.anthropic.com/engineering/building-c-compiler, 5 February 2026, by Nicholas Carlini (fetch-tool summary), read 9 November 2026.
- **Kind:** engineering post
- **Current?** Written for Opus 4.6. The logging advice (few lines, details in log files, ERROR on one line) and progress files from the same post are already in `Files, memory and organization.md`, C4; only the test-quality and sampled-run lessons are new here. **28 December 2026:** The account is of Opus 4.6 and wasn't repeated on newer models. The lesson that weak tests let an agent solve the wrong problem still stands, and Anthropic's November 2026 post on checking work says much the same (C9).
- **Find on page:** "the task verifier is nearly perfect, otherwise Claude will solve"; "runs a 1% or 10% random sample"
- **Bears on:** A project with a slow test suite can give Claude a quick sampled mode for the inner loop and keep the full suite for the end (helper's inference).

#### C8. Have Claude write the tests for "done" first, read them yourself, then lock them
- **Track:** status: current | by: Anthropic (Lydia Hallie) | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: claude-code, evals, oversight, coding-agents
- **What it says:** Before any code changes, ask for a small set of tests that check the result as a user would, aimed at what could look fine and still be wrong. Reading them is much quicker than reading the finished change. Once you agree, save them and add a rule that stops Claude from editing that folder, so it can't pass by weakening a test. A script can still get around the rule, so compare the folder with your saved version just before you accept the work.
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, "Write the tests first". Read in full.
- **Kind:** opinion. Anthropic on its own product; no measurements given.
- **Current?** Yes. Goes further than C2, which asks for a failing test first and a guard against weakened tests.
- **Find on page:** "a lot shorter to review than the whole change"; "so Claude can't just edit the tests"

#### C9. If you test only one way, test the whole path a user takes; small tests can pass while the feature is broken
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-11-16 | checked: 2026-12-28 | shelf: 365d | about: evals, coding-agents, claude-code
- **What it says:** The author picks three kinds of test as most worth having. End-to-end tests, which he calls hard to fool, go through a real task, such as adding an item to a cart and paying. Property tests throw thousands of generated inputs at a statement that must always be true, such as "the balance is never negative". Differential tests send the same input to the old and new versions and compare, which suits rewrites. The team also lets a failed check decide when a person is needed: after three rounds that still fail, Claude stops and asks. Unreliable tests teach the agent to run them again instead of fixing the code.
- **Source:** How the Claude Code team thinks about verification, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification, the sections on test types and "Failing tests require human attention". Read in full.
- **Kind:** opinion. Anthropic engineers on their own practice.
- **Current?** Yes. Adds the choice of test to C1 and C2.
- **Find on page:** "pick end-to-end"; "to pass them and still break the feature"

#### C10. Opus 5.6 checks its work more, so some jobs take longer; a few lines in CLAUDE.md can limit it
- **Track:** status: current | by: Anthropic (Addy Osmani) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: claude-code, opus-5.6, claude-md, effort
- **What it says:** Anthropic's suggested lines: test what you changed once, run every test once at the end, don't repeat passing tests or benchmarks unless asked, and list other work you notice instead of doing it. For risky changes and bugs that are hard to reproduce, let it check as much as it needs. Giving a time such as "about 60 minutes" sped up long tasks in their testing, but a few runs stopped before they were finished.
- **Source:** Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, "Tell it how closely to review". Read in full.
- **Kind:** opinion. Anthropic on its own model; no figures given.
- **Current?** Yes, for Opus 5.6. Its other habits are in Current models J1.
- **Find on page:** "Run the full suite once at the end"; "a few of them stopped before they were finished"

#### C11. To make a program faster, give Claude a count that never varies, and let each gain become the new limit
- **Track:** status: current | by: Anthropic (Raymond Wang, Sam Attard, Issac G.) | from: anthropic | published: 2026-09-23 | checked: 2026-12-28 | shelf: 365d | about: claude-code, coding-agents, evals, harness
- **What it says:** Timings jump around too much to use as an automatic check. The claude.ai team had Claude count things that come out the same every run, such as processor instructions, and kept only counts that followed what users feel. On two pieces of code, cutting instructions by 48% and 31% cut the time that code took to run by 78% and 44%. Those are not the time a user waits for a page. Each gain then became a ceiling: a change that raised the count failed, and the ceiling dropped whenever the count did.
- **Source:** How we made claude.ai 3x faster in two weeks, https://claude.dev/blog/how-we-made-claude-ai-faster, "Anything can be hill climbed". Read in full.
- **Kind:** measured. Anthropic on its own code, two examples, with an internal research model it calls roughly comparable to Opus 5.5.
- **Current?** Yes, as a method. Adds to C2.
- **Find on page:** "cut instructions on both paths by 48% and 31%"

#### C12. On a Mac, Claude can now run your iPhone app in the simulator, tap through it and check its own changes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, apple, claude-app, privacy, computer-use
- **What it says:** In the desktop app's Code tab, ask Claude to build and run the app. A pane shows the simulated phone while Claude taps and reads the screen, and you can use it too. It needs macOS 15 or later, Xcode and a session on your own computer, on any paid plan, and it is a public beta. It can't control a real iPhone. Claude asks once for each simulated device; its screenshots go to Anthropic and are kept like the rest of your conversation, so don't sign in to real accounts there. In the terminal, Claude reaches the simulator by controlling your screen instead.
- **Source:** Test iOS apps in the simulator, https://code.claude.com/docs/en/desktop-ios-simulator, "Requirements", "Run your app in the simulator", "Grant Claude access to a device". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta. It fills part of a gap noted in November; Swift tests and how to organize an Xcode project are still not covered.
- **Find on page:** "pane is in public beta in Claude Code"; "control a physical iPhone or iPad"

#### C13. Claude can find real bugs by working out what code should always do, then writing tests that search for a case where it doesn't
- **Track:** status: current | by: Anthropic, MATS and Northeastern University (Muhammad Maaz, Liam DeVoe, Zac Hatfield-Dodds, Nicholas Carlini) | from: anthropic | published: 2026-01-14 | checked: 2026-12-28 | shelf: 365d | about: claude-code, coding-agents, evals, opus-4.1, sonnet-4.5
- **What it says:** This is called property-based testing: instead of one example, a test states a rule (sorting never leaves a larger number before a smaller one) and a tool, here Python's Hypothesis, tries many inputs. The authors' custom Claude Code command reads the code and its documentation, proposes rules, writes and runs the tests, then asks whether each failure is a real bug or a bad test. Run on over 100 popular Python packages, it found hundreds of possible bugs. Of five picked out and reported to maintainers with fixes, three fixes had been merged, including one in NumPy, and one report was rejected because the behavior was intended. That is its weak spot: when a rule rests on something the code never says, only the maintainers can settle it.
- **Source:** Finding bugs across the Python ecosystem with Claude and property-based testing, https://www.anthropic.com/research/property-based-testing. Read in full.
- **Kind:** measured. Researchers, three of the four at Anthropic, testing their own tool.
- **Current?** The method doesn't depend on one model. The models tested have been overtaken. How many reports were wrong is in C14.
- **Find on page:** "custom Claude Code command"; "deriving properties from code with subtle or complex semantics remains difficult"

#### C14. In one test, 56% of the sampled bug reports from an agent were real bugs; among those a model then ranked highest, 86% were
- **Track:** status: partly | by: Anthropic, MATS and Northeastern University (Muhammad Maaz, Liam DeVoe, Zac Hatfield-Dodds, Nicholas Carlini) | from: anthropic | published: 2026-01-14 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, evals, judges, accuracy, opus-4.1
- **What it says:** Opus 4.1 wrote 984 reports with the method in C13. The authors chose 50 and checked them by hand: 56% were real bugs, and 32% were real and worth reporting. From that review they wrote a 15-point scoring guide and had Opus 4.1 score every report. Among the top-scoring ones, 86% were real and 81% were real and worth reporting. So have a second pass rank an agent's bug list before you read it (the helper's conclusion).
- **Source:** Finding bugs across the Python ecosystem with Claude and property-based testing, https://www.anthropic.com/research/property-based-testing, "Evaluating the agent". Read in full.
- **Kind:** measured. The authors graded their own tool. The 50 were selected by hand, and the page doesn't say how, or how many reports counted as top-scoring.
- **Current?** The rates belong to a 2025 model; the page gives no such rates for a newer one.
- **Find on page:** "56% of those reports were valid bugs"; "86% were valid, and 81% were both valid"

### D. Reviewing what Claude did

#### D1. Read the diff, not the summary: three things to look for every time
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight
- **What it says:** The session that wrote the change and explained it is not the best judge of it. "Read the actual diff of the file changes before you trust the summary alone." `/diff` opens an interactive view of uncommitted changes, also per turn. Always give a second look to: changes you didn't ask for (a config value edited while Claude was in the file, a helper rewritten); tests that got weaker (skipped, deleted or loosened until they passed); new packages and hard-coded values (a dependency for one function, a URL or key in the code). If the whole change is wrong, `/rewind` (or Esc twice on an empty prompt) and choose "Restore code and conversation"; files changed by shell commands, such as a package install, aren't rolled back. A one-line change needs only a glance; use both a human and a Claude review when the change is bigger than you can hold in your head, touches something sensitive or destructive, or goes to someone else.
- **Source:** Claude Code 101, "Code review", https://academy.claude.com/courses/claude-code-101/code-review, "Review the actual changes", "When it pays off to review things more closely", "Recap" (live, undated), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The lesson has been reworded, so the quoted sentence is gone, but it still says to read the diff yourself first. It now warns that rewinding also undoes later changes you made to files Claude edited.
- **Bears on:** A tidy, honest summary can still leave out a change that matters; the diff is the record.

#### D2. A clean-context second opinion, and what to do with each finding: fix now, ask why, or leave it
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight, subagents | see: D5
- **What it says:** `/code-review` reviews the change in a clean context with none of your session's history, edits nothing unless asked, runs in the background and counts against usage. `/code-review low` reports only its most confident findings; `/code-review high` casts a wider net; the level is remembered. Sort each finding: fix now (real and matters), ask why (can't verify or looks off; cold reviewers can be wrong), or leave it (real but small; batch for later). To ask why, quote the finding back and ask Claude to check again. When asking for a fix, ask for evidence ("then run the tests and show me the output", sample text). If a fix grows large, review again. When the reviewer flags the same issue a few times, write a `CLAUDE.md` rule. The Academy subagents course adds the reason it works: Claude reviews better when the code is presented as someone else's.
- **Source:** Claude Code 101, "Code review", "Ask for a second opinion", "Decide what to do with each finding". Introduction to subagents, "Using subagents effectively", https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively, "Code Reviews". Both live, undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. The warning that a reviewer always finds something, so say what to skip, is in `Subagents.md`, finding 21. **28 December 2026:** True in the terminal. In the desktop app and on the web, /code-review runs inside your conversation and sees its history, so run /clear first (D5).
- **Bears on:** Not every finding deserves a fix; fixing all of them adds needless layers.

#### D3. Verify in proportion to how little you watched
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight, hooks
- **What it says:** "The less you watched, the more you verify." A short session you watched needs a glance; an unattended or CI run needs a real check. Keep unattended runs in auto mode rather than bypass permissions, because the classifier still screens dangerous actions, but it never judges correctness. Start with the diff (run `/code-review`, then read `git diff`): read the planned files first, then look for anything outside the plan. Make tests a gate with a Stop hook and a lint/typecheck `PostToolUse` hook. Verify headless runs by their JSON result and exit code. Get a cold second opinion from a fresh session or subagent on anything that matters.
- **Source:** Claude Code in action, "Trust it: Verifying unsupervised runs", https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs (live, undated), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The lesson still says this. One addition: a run that failed can still look like a success in its JSON result, so check the is_error field (G9).
- **Bears on:** How much checking an overnight or cloud run needs before merging.

#### D4. How the Claude Code team reviews code, and its advice for individual developers
- **Track:** status: current | by: Anthropic (Addy Osmani, Morgan Westlee Lunt, Qing Wang) | from: anthropic | published: 2026-10-15 | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, oversight
- **What it says:** Claude writes about 90% of Claude Code's own code. Review runs all the way through development, like a spellchecker running as you type: before a PR, Claude runs tests, build and linter and shows the output, then a subagent reviews the diff in a fresh context. On every PR: required CI, parallel bug-hunting agents whose findings are voted on by verifier agents, a separate security pass, risk-tiered human approval (none for low-risk changes once checks are green, one person for ordinary changes, two for the highest-risk paths), and a merge queue. A short `CLAUDE.md` (stack, conventions, goals, non-goals) loads in every review; a REVIEW.md written by code owners says what failure looks like in that area, caps nits, lists paths to skip, requires file and line as evidence, and starts the summary with a count. Author and reviewer agents can loop forever (one PR went through more than fifty overnight rounds), so they capped rounds at three, re-reviewed only the new diff after early passes, and flagged whole classes of issue; mean reviews to pass fell from 2.08 to 1.32. Repeated findings get fixed at the source (a skill, lint rule or instruction file). Advice for individuals: give the agent runnable checks listed in a short `CLAUDE.md`; run `/code-review` and `/security-review` before a PR; add a REVIEW.md; use a PR template with Testing, Risk and How to revert; cap review rounds; keep changes small and reversible. Code Review for Claude Code (on PRs) left research preview and became available to Team and Enterprise organizations on 15 October 2026 (GA post). The Academy lesson adds that it never approves or blocks a PR on its own and doesn't push fixes.
- **Source:** How the Claude Code team does code review, https://claude.dev/blog/solving-code-review-at-anthropic/, 15 October 2026 (listed 16 October on the blog index), by Addy Osmani, Morgan Westlee Lunt and Qing Wang (fetch-tool summary). Claude Code in action, "GitHub Actions and Code Review", https://academy.claude.com/courses/claude-code-in-action/github-actions-and-code-review. Code Review is now generally available, https://claude.com/resources/articles/code-review-is-now-generally-available, 15 October 2026. Read 9 November 2026.
- **Kind:** engineering post; Academy course lesson
- **Current?** Current (October 2026). Names no model. **28 December 2026:** The team's practice and the advice still hold, and Code Review by itself still doesn't approve anything. Claude can now approve some changes where an organization sets up Claude Approvals, a separate feature (D8).
- **Find on page:** "After three rounds, the reviewer asks the author to step back"; "It doesn’t approve or block a PR"
- **Bears on:** A single developer can copy the local half of this (checks, `/code-review`, a short REVIEW.md, a round cap) without the team machinery, as the post's own advice for individuals suggests (helper's inference).

#### D5. In the desktop app and on the web, run /clear before /code-review, or the reviewer sees the whole conversation
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight, claude-app, context
- **What it says:** In the terminal, `/code-review` starts with none of your session's history, which is what makes it a second opinion. In the desktop app and on the web it runs inside your conversation. Run `/clear` first for a fresh view. Your files stay as they are, but Claude forgets the conversation and you may not be able to rewind the changes, so commit before you clear (the advice to commit is the helper's).
- **Source:** Claude Code 101, "Code review", https://academy.claude.com/courses/claude-code-101/code-review. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Corrects D2, which describes the terminal only.
- **Find on page:** "the review runs inside your conversation and sees that history"

#### D6. /ship opens a pull request, reviews it, and keeps fixing problems for up to seven days; you do the merging
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, permissions, security
- **What it says:** `/ship` can commit and push your work, open the request, run a review, then watch it: Claude fixes failed checks, conflicts and comments. `/steward` does only the watching. It works from your own session, so the session must stay open and the computer awake, and it uses your own allowance. While Claude works on its own, Claude Code blocks its direct merge and force-push commands, but that isn't a full barrier: if auto-merge is on, the request can still merge, and code from the branch runs with your sign-ins. Use it only where you trust everyone who can change the code.
- **Source:** Get a pull request ready with /ship and /steward, https://code.claude.com/docs/en/ship-command, "Decide where to run a watch". Read in full. Also A practical guide to shipping with Claude Code, https://claude.dev/blog/the-work-after-you-open-a-pr, 24 November 2026.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Continues where B6 stops.
- **Find on page:** "Filtering by author isn't a security boundary"; "seven days pass"

#### D7. Before /ship, look at git status: it can commit every changed file, and spots secrets only by file name
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, privacy
- **What it says:** In a private repository `/ship` can commit all your pending changes, new files included, and push them. It looks for secrets only by name, such as `.env`, so a password inside `notes.txt` goes through, and a rule that stops Claude reading a file doesn't keep it out of the commit. If a changed file has a name like that, `/ship` commits and pushes nothing itself. In a public repository it doesn't commit your changes, but it can still push commits you already made. Files that git ignores are left out. Set aside anything you don't want to share first.
- **Source:** Get a pull request ready with /ship and /steward, https://code.claude.com/docs/en/ship-command, "What /ship commits and pushes". Read in full. Also A practical guide to shipping with Claude Code, https://claude.dev/blog/the-work-after-you-open-a-pr, on `git add -A`.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds a limit to F2.
- **Find on page:** "because /ship checks only file names"

#### D8. On Team and Enterprise, Claude can now approve some changes itself, but only under a policy file you write
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, oversight, permissions, coding-agents
- **What it says:** Claude Approvals, a beta feature, reads a file in the repository that says how many people must approve each kind of change and where Claude may approve instead. Start in observe mode, which shows what it would decide; that still costs money. Two traps: "one seat" can be filled by the author alone, and an author's own text can sway the model that rates the risk. Add a rule that always needs one person who isn't an author.
- **Source:** Claude Approvals, https://code.claude.com/docs/en/approvals. Claude Approvals and your GitHub rules, https://code.claude.com/docs/en/approvals-github-rules, "Merges without human review", "Classifier answers that a pull request can steer". Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta. Adds to D4. The safety side is also in Hooks, permissions and hard rules 48, and how Anthropic's own team uses it is in Coding agents and how software is made now E1 and E2.
- **Find on page:** "where Claude may approve"; "seats: 1, which the author can fill"

#### D9. A deeper review, /code-review ultra, checks every bug it reports and costs about $5 to $25 after three free tries
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, pricing, limits, oversight
- **What it says:** It runs several reviewers on Anthropic's computers for 5 to 15 minutes and reports only findings a second agent could reproduce. Pro, Max and Ultra accounts get three free runs in all; stopping one early still uses it up. After that it is billed as extra usage credits, not from your plan. The docs suggest plain `/code-review` while you work and this one before merging a large change.
- **Source:** Find bugs with ultrareview, https://code.claude.com/docs/en/ultrareview, "Pricing and free runs", "How ultrareview compares to /code-review". Read in full.
- **Kind:** documented. Anthropic on its own product; it gives no figures for how many bugs it finds or misses.
- **Current?** Yes, as a research preview, so price and limits may change. Adds a deeper level to D2.
- **Find on page:** "typically $5 to $25 depending on the size"

#### D10. To limit nitpicks in reviews, keep a short REVIEW.md on a protected main branch
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, instructions, oversight
- **What it says:** REVIEW.md tells the reviewer what counts as important, how many small remarks to allow (the example says five) and which files to skip. The hosted Code Review reads the merged copy, never the one in the change under review, so nobody can loosen the rules in the same step. Without a protected main branch on GitHub, it doesn't obey the lines that cap small remarks, lower severity or skip files. The local `/code-review` command follows the file too, from version 2.1.333. Cap the small remarks: Claude goes and fixes each one, which starts another round of review.
- **Source:** Customize Code Review, https://code.claude.com/docs/en/code-review-customize, "Use REVIEW.md for review-only rules", "Which branch REVIEW.md is read from". Read in full. The last point is from Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, 16 December 2026.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds the conditions to D4. A 24 November post says the local command doesn't read REVIEW.md; the docs and the 16 December post say it does.
- **Find on page:** "never from the pull request's own changes"; "The local /code-review command also follows your root REVIEW.md"

#### D11. Let a new AI reviewer work in the shadows first: grade it on your past bugs, let it judge live changes without acting, and compare it with your team
- **Track:** status: current | by: Anthropic (Louis Claxton, Reshmi Krishna, Bernard Park) | from: anthropic | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: coding-agents, evals, oversight, agents
- **What it says:** Build the test set from your own history: changes that caused incidents, the fixes that followed, bugs that review missed, and review comments that found real problems. Have engineers who know the code confirm each bug. A small sample is enough to start. Run it again whenever you change a rule, a skill or the model. The authors say new AI reviewers at Anthropic start this way, with people approving their comments until they trust the reviewer.
- **Source:** The path to an AI-native SDLC: where and how to start, https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start, "Build a small eval set" and "Run the change". Read in full.
- **Kind:** opinion. Anthropic staff describing their practice; no measured effect.
- **Current?** Yes. Claude Code's tool for building such a set is in Testing changes (evals) F7. Claude Approvals (D8) has an observe-only mode for the same purpose.
- **Find on page:** "Run a new agent in shadow mode first"; "Let it assess live changes without taking action"

#### D12. /security-review checks the changes on your branch, not the whole project; its GitHub version should only be used on pull requests you trust
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-08-06 | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, cyber, coding-agents
- **What it says:** The command compares your branch with the main one on GitHub (or wherever `origin` is) and looks for problems such as injection, broken sign-in checks and exposed data. A free, open-source GitHub Action does the same when a pull request opens and comments on the lines concerned; it needs an API key. Its own page warns that it isn't hardened against prompt injection, meaning text hidden in a change that tries to steer Claude, so require approval before it runs on outsiders' pull requests. Anthropic says the Action caught two flaws in its internal tools before they shipped.
- **Source:** Automate security reviews with Claude Code, https://claude.com/resources/articles/automate-security-reviews-with-claude-code, read in full. Commands, https://code.claude.com/docs/en/commands, the `/security-review` row. The Action's page, https://github.com/anthropics/claude-code-security-review, read.
- **Kind:** documented. Anthropic on its own product; the two catches are its own anecdotes, and no miss rate is given.
- **Current?** Yes. The August 2025 launch post says the command searches your codebase; today's docs say it reviews the branch's changes. For a whole project, use the Claude Security plugin (F4). Neither replaces other checks: in an outside test, AI reviewers missed many real flaws (Coding agents and how software is made now G3).
- **Find on page:** "a new /security-review command"; "Reviews the diff between your branch and origin"; "not hardened against prompt injection attacks"

### E. Keeping sessions focused: steering, rewinding, clearing, effort and model

#### E1. Compact to continue the same feature, clear to start a new one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context, compaction
- **What it says:** Claude Code 101's rule of thumb: use `/compact` when you're on one feature, near the limit and need to continue; use `/clear` when starting a new feature, so the old conversation doesn't bias the new work; put anything Claude should remember across sessions in `CLAUDE.md`. `/context` shows what fills the window. The "in action" course adds: don't run `/compact` bare; write what the summary should keep after the command. The best-practices page adds `/clear <name>` to name the session you're leaving, and `/btw` for a quick side question that adds nothing to the history.
- **Source:** Claude Code 101, "Context management", "When to Use Which". Claude Code in action, "Steering long sessions", "Compact". Best practices, "Keep cost and context down", "Steer the session". Read 9 November 2026.
- **Kind:** Academy course lessons; Anthropic docs
- **Current?** Current. The general evidence on long contexts, compaction loss and the advice to `/clear` after two failed corrections is in `Long chats and context.md`, findings 6 to 13. **28 December 2026:** The lesson and the best-practices page still say this.
- **Bears on:** One feature per session is the simple habit that follows (helper's inference).

#### E2. Rewind details that matter in a code project: what it restores and what it doesn't
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context
- **What it says:** Every prompt that starts a turn makes a checkpoint; Claude Code keeps file snapshots for the 100 most recent checkpoints in a session, saved with the conversation (so `/rewind` works after resuming), and deletes them about 30 days after the session last saved one (`cleanupPeriodDays`). The menu offers: restore code and conversation, restore conversation, restore code, summarize from here, summarize up to here. You can type instructions to guide a summary. Not restored: files only shell commands changed; edits by most subagents (including background forked skills and `/code-review --fix`); changes made outside Claude Code or by other sessions; symlinked or hard-linked files. "Checkpoints are designed for quick, session-level recovery"; keep using git for history. Because rewinding is cheap, it's low-risk to try the bolder approach first.
- **Source:** Checkpointing, https://code.claude.com/docs/en/checkpointing (live doc, undated), read 9 November 2026. Best practices, "Steer the session" (warning box).
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this. A rewind also undoes changes you made yourself, after the checkpoint, to files Claude edited, so commit first.
- **Bears on:** Commit before letting Claude run installs, migrations or subagent edits, because rewind won't undo those (helper's inference).

#### E3. Work that spans days: name sessions and resume them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context
- **What it says:** Claude Code saves every conversation locally. `claude --continue` resumes the most recent one in the folder; `claude --resume` picks from a list; `/rename oauth-migration` names a session so `claude --resume oauth-migration` finds it later with its checkpoints. `/branch` or `claude --continue --fork-session` tries a different approach while keeping the original session intact.
- **Source:** Common workflows, "Resume previous conversations". Best practices, "Steer the session". Checkpointing, "Guide a summary" note. Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The docs still describe naming and resuming sessions this way.
- **Bears on:** Any project worked on over several separate sittings can keep one named session per piece of work (helper's inference).

#### E4. Effort: start at the default, move one level at a time, and change model only if effort doesn't fix it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: effort, claude-code, model-choice
- **What it says:** "Effort sets how hard the model works, not how much it knows." Too low: Claude stops early with unfinished work. Too high: more tokens, slower replies, overthinking and extra work nobody asked for. The default is tuned per model (the tutorial's diagram places it at high or xhigh, depending on the model); the model-config and best-practices pages say Opus 5.5, Sonnet 5.5 and Haiku 5.5 default to medium, other models to high, and Opus 4.7 to xhigh. Lower it one level at a time for simple tasks until quality drops; raise it for long, many-step work or work you can't quickly check yourself. If Claude knew enough but didn't try hard enough, it's an effort problem; if more effort doesn't help, try a more capable model, and start that model at its default again (the same level name means different amounts of work on different models). After a new model release, re-test your tasks at lower effort. Set it with `--effort` (one session), `/effort` (persists), `effortLevel` in settings, `CLAUDE_CODE_EFFORT_LEVEL`, or `effort` in a skill or subagent's frontmatter. `max` is session-only unless set by environment variable. The best-practices page: raise to high or xhigh for a bug in code you didn't write, a flaky test, or a schema change; lower for brainstorming or a quick rename; save max for hard problems you leave Claude to work through alone; put `ultrathink` in one prompt for one tricky turn.
- **Source:** Choosing the right effort level in Claude Code, https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code (live, undated). Best practices, "Change the model and effort". Model configuration, https://code.claude.com/docs/en/model-config (fetch-tool summary). Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic docs
- **Current?** Current. Effort in general is in `Current models.md`; this adds the Claude Code tutorial's diagnosis method. See also E7. **28 December 2026:** The method is unchanged. Medium is now the default for Fable 5.2, Opus 5.5 and later, Sonnet 5.5 and later, and Haiku 5.5; Opus 4.7 starts at xhigh and other models at high. Much-copied advice says "think", "think hard", "think harder" and "ultrathink" buy rising amounts of thinking. That comes from Anthropic's April 2025 guide (https://www.anthropic.com/research/claude-code-best-practices), which now says it is no longer maintained. Only `ultrathink` still has a special effect (Current models B4).
- **Bears on:** When a result disappoints, decide first whether it was effort or knowledge.
- **Added 18 November 2026:** the exact words behind the paraphrase above. The tutorial, "When to change the effort": "The other time to turn the effort up is when the task is something you cannot quickly check yourself, and you want more self-checking from the model as it works." Same section, on effort set too high: "you will notice a pattern of overthinking, or of identifying more tasks than you actually assigned." Its section "Which dial to turn: effort or model?" opens: "Change the model only if more effort did not fix the problem." The best-practices page, "Change a default" > "Change the model and effort": "Raise it with `/effort high` or `/effort xhigh` when getting it right depends on cases that are quick to overlook." and "Claude then checks more edge cases and verifies more of its work before answering, which is where the extra time and tokens go." Sources as above (the tutorial is undated; the best-practices page is a live doc, undated). All five quotes checked 18 November 2026 by exact match: the tutorial against its page text in the built-in browser, the best-practices lines against the page's raw Markdown (backticks as there) and its rendered page text.

#### E5. [Replaced 21 Dec 2026, see E8] Which model for coding, as of 9 November 2026
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2026-11-09 | checked: 2026-12-28 | shelf: 30d | about: model-choice, claude-lineup, claude-code | see: E8
- **What it says:** Claude Code defaults to Opus 5.5 at medium effort on Pro, Max, Team, Enterprise and the API. The best-practices page: Opus 5.5 handles most coding well, Sonnet costs less on routine work, Haiku suits subagents doing simple jobs, and Fable is there when chosen with `/model fable`. The model-config page still names Fable 5.1 as the newer Fable release. Anthropic released Claude Fable 5.2 on 9 November 2026; its launch post suggests starting most coding work on Opus 5.5, moving up to Fable for ambitious, open-ended tasks and down to Sonnet 5.5 or Haiku 5.5 when the scope allows, and reports benchmark results against Opus 5.5: on FrontierCode 2.0, 49.1% vs 45.5% at xhigh effort, and 45.3% vs 45.5% (about level, at roughly half the cost per task) at high effort; on FrontierSWE v2, 69.9% vs 62.3% (no effort level stated). It gives medium as Fable 5.2's default effort in Claude Code.
- **Source:** Best practices, "Change a default", "Change the model and effort". Model configuration, https://code.claude.com/docs/en/model-config (fetch-tool summary). Introducing Claude Fable 5.2 and Claude Mythos 5.2, https://www.anthropic.com/claude-fable-and-mythos-5-2, 9 November 2026 (fetch-tool summary). Read 9 November 2026.
- **Kind:** Anthropic docs; news
- **Current?** Changing today: the Claude Code docs had not caught up with Fable 5.2 when read. The costs page gives older-sounding advice (see "Where sources disagree"). **28 December 2026:** Opus 5.6 and Sonnet 5.6 took over as the models to start with on 21 December 2026 (E8).
- **Bears on:** Starting coding work on Opus 5.5 and moving to Fable for the hardest open-ended work is what the launch post itself recommends; the benchmark gap depends on effort level.

#### E6. Cost habits for a coding project: `/usage`, clear between tasks, and know what keeps spending while idle
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, pricing, tokens
- **What it says:** On Pro, Max, Team and Enterprise, `/usage` breaks usage down by skill, subagent, plugin and MCP server and lists recommendations for anything behind 10% or more of recent usage (for example "Trim CLAUDE.md"); pressing `f` applies the ones it can (v2.1.305+). `/insights` writes an HTML report on how you work, including friction points such as misunderstood requests or buggy code. Ways to spend less: `/clear` between unrelated tasks (`/rename` first to find it later); compact with a focus; prefer CLIs to MCP; a code-intelligence plugin; a hook that filters test output to failures; move workflow instructions from `CLAUDE.md` into skills; lower effort for simple tasks; plan mode for complex ones; test incrementally (write one file, test it, continue). Long sessions climb because each request re-sends the whole conversation; a `/loop`, goal check-ins, subagents and cross-session messages keep sending requests while you're idle.
- **Source:** Manage costs effectively, https://code.claude.com/docs/en/costs, "Track your costs", "Analyze your usage patterns", "Reduce token usage", "Why usage climbs in a long session" (live doc, undated), read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The idle-compaction and cache-lifetime points are in `Long chats and context.md`, finding 18. **28 December 2026:** The costs page still says this. One more saving is keeping test output short (E9).
- **Find on page:** "a share of your recent usage, at least 10%"
- **Bears on:** `/insights` is a cheap way to see one's own habits after a few weeks of use (helper's inference).

#### E7. Effort as a dial for judgment and checking: interview for a spec, build on low, verify on high (added after first check)
- **Track:** status: partly | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-09-25 | checked: 2026-12-28 | shelf: 120d | about: effort, claude-code, model-choice | see: E8
- **What it says:** A Claude Code engineer's post describes effort as roughly how much compute you want spent. Claude always tries to do the task sensibly; higher effort mainly means more independent judgment and checking (testing edge cases, reviewing its own work, deciding more on your behalf), while lower effort gives a quicker starting point and keeps you more in the loop. His rule of thumb: low for brainstorming, sketches and easy changes; medium for most regular feature work; high where verification matters or edge cases are likely (for example a bug in an existing codebase); max for fully autonomous hard work such as building and verifying an app end to end or hunting security bugs. His suggested loop: give Claude a spec and ask it to interview you about missing details; implement on low effort; check it got the gist and iterate on low; then verify and test on high (`/effort` changes the level mid-conversation). In his internal tests, build times grew steeply with effort (an underspecified app took about 1.5 minutes at low and 67 at max), and with a highly specified version of the same app the results looked more alike across levels, though runs still took 16 minutes at low to 79 at max. On an internal Terminal-Bench 3.0 run with Fable 5.1, passes rose from 140 to 214 of 370 attempts from low to top effort, with the largest gains in security and hardware tasks. "higher effort is best for tasks with lots of hidden edge cases." Higher effort cut failures from missed edge cases but did not fix a wrong overall approach.
- **Source:** Using Claude Code: Spending your effort, https://claude.dev/blog/spending-your-effort/, 25 September 2026, by Thariq Shihipar (fetch-tool summary; the quote and the loop re-fetched word for word), read 9 November 2026.
- **Kind:** engineering post
- **Current?** Written for the 5.x models (Opus 5.5, Fable 5.1). The footnote says results are internal runs of 5 attempts per task, with production safety interventions off for Fable 5.1 (in Claude products its safeguards hand some security requests to Opus), security tasks run without internet access, and worked examples from individual runs, some at intermediate effort; so the numbers won't match the public leaderboard, and the security gains may not carry over to Claude products (helper's inference for the last part). Consistent with E4; it adds the build-low, verify-high loop. **28 December 2026:** The numbers are from Fable 5.1 and earlier. The loop still fits how the docs describe the levels, but Anthropic says to test your levels again on Opus 5.6, which checks its own work more.
- **Bears on:** A wrong approach needs a better plan or spec, not more effort; effort pays off where hidden edge cases are the risk (helper's inference from the post's last finding).

#### E8. Which model for coding now: start with Opus 5.6 at medium effort, and choose Fable 5.2 for days of unattended work
- **Track:** status: current | by: Anthropic (docs; Addy Osmani) | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 30d | about: model-choice, claude-lineup, claude-code, effort, opus-5.6, sonnet-5.6, fable-5.2
- **What it says:** Claude Code starts on Opus 5.6 at medium effort on Pro, Max, Ultra, Team and the API, from version 2.1.354. Enterprise accounts start on Opus 5.5 until the organization allows 5.6, and Microsoft Foundry on Sonnet 5.6. Anthropic's guide suggests Opus 5.6 for everyday features and fixes, for anything with drawings, screenshots or 3D, and for open problems with a score to beat; Opus 5.6 or Sonnet 5.6 at low effort for quick back-and-forth where you read every reply; and Fable 5.2 for leading many agents or for days of unattended work. No plan starts on Fable; choose it with `/model fable`. An effort level doesn't mean the same on a new model, so test yours again.
- **Source:** Model configuration, https://code.claude.com/docs/en/model-config, "Model aliases", "Work with Fable" and the table of defaults. Getting the most out of Opus 5.6, https://claude.dev/blog/getting-the-most-out-of-opus-5-6, the table of where to start. Both read; the guide in full.
- **Kind:** documented for the defaults; opinion for the advice, from the company that sells the models.
- **Current?** Yes. Replaces E5. The older "Which model for routine coding" disagreement is settled too: the costs page now also says to start with Opus.
- **Find on page:** "Still the one we'd choose to lead other agents"; "No Fable model is the account-type default"

#### E9. Everything a command prints is sent again with every later message, so make test runs quiet
- **Track:** status: current | by: Anthropic (Lydia Hallie) | from: anthropic | published: 2026-08-14 | checked: 2026-12-28 | shelf: 120d | about: claude-code, context, tokens, pricing
- **What it says:** The resent text is cached, so each repeat is cheap, but it adds up and takes room. Very long output, over 30,000 characters, is saved to a file and only a preview enters the conversation. The expensive case is output just below that, such as a test run listing 400 passes line by line. Put the quiet version of the commands you run all day in CLAUDE.md, or have a helper (subagent) run the noisy ones, knowing you get back only what it chooses to report. Start a repeating `/loop` from a fresh session, because each repeat carries the whole conversation with it.
- **Source:** Maximizing the value of your Claude Code sessions, https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions, "What ends up in the context", "How many turns it stays there". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds the size limit and the quiet commands to E6.
- **Find on page:** "after 30,000 characters Claude Code writes the output"; "400 passing tests one line at a time"

#### E10. A used-up session or weekly limit isn't fixed by changing model; a used-up Opus or Sonnet limit is
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, limits, context, compaction
- **What it says:** Session and weekly limits are shared by all models, so you wait for the reset or buy extra usage. An Opus or Sonnet limit covers only that family, so `/model` to a model outside it keeps you working, though the new model has to reread the whole conversation. A full context is a different problem: use `/compact` or `/clear`, and `/context` to see what fills it. "Autocompact is thrashing" means the context refilled several times straight after being shortened, one cause being a very large file or output: have Claude read it in pieces or in a subagent.
- **Source:** Error reference, https://code.claude.com/docs/en/errors, "You've hit your session limit", "Prompt is too long"; Troubleshooting, https://code.claude.com/docs/en/troubleshooting, "Auto-compaction stops with a thrashing error". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. How the plan limits themselves work is in The Claude app - surfaces, models and settings D5; compact or clear is E1.
- **Find on page:** "switching models doesn't restore access"; "the context immediately refilled to the limit"

#### E11. Code Mode, an experiment, has Claude write a small program that makes many tool calls in one step
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, harness, opus-5.5, sonnet-5.5, haiku-5.5, fable-5.2
- **What it says:** Normally Claude asks for one action, reads the result, then decides on the next. In Code Mode it writes JavaScript that can run commands side by side, feed one result into the next and return only the part Claude needs to read. The docs suggest it for the same change across many files, searches that need filtering, and independent commands. Start it with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`. It works only in a terminal session you type into, with Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 or later. You can't use Remote Control, Claude in Chrome or computer use with it, and a session started in it can be resumed only in it.
- **Source:** Run tool calls from code with Code Mode, https://code.claude.com/docs/en/code-mode, opening, "Code Mode limitations" and "Requirements". Those sections read.
- **Kind:** documented. Anthropic on its own product. The page gives no figures for time or tokens saved.
- **Current?** Yes, as an experiment that may change or disappear in any release. What it does to your safety checks is in F9.
- **Find on page:** "Claude writes a piece of JavaScript that makes the tool calls"; "Code Mode is experimental and off by default"

#### E12. Turning on fast mode partway through a conversation charges you for the whole conversation so far, and Opus 5.6 mostly doesn't have it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: claude-code, pricing, caching, opus-5.6, opus-5.5, fable-5.2
- **What it says:** Fast and standard speed keep separate caches (stored copies of the conversation), so the first `/fast` stores everything so far again at fast prices, and each later switch bills part or all of it again. So turn it on at the start. On a subscription it is paid only from usage credits, even if plan allowance is left, and on Team and Enterprise an Owner must allow it first. On Anthropic's own service, Opus 5.6 generally has no fast mode. With fast mode on, new sessions that would have started on Opus 5.6 start on Opus 5.5 instead; if you then choose 5.6 it runs at standard speed, although `/fast` still shows ON.
- **Source:** Speed up responses with fast mode, https://code.claude.com/docs/en/fast-mode, "Opus 5.6 and fast mode", "Understand the cost tradeoff" and "Requirements". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Google Cloud does offer it for Opus 5.6. Prices are in Making models cheaper, smaller and faster A4.
- **Find on page:** "the conversation so far is billed as a cache write at fast mode pricing"; "even though /fast shows ON"

#### E13. If you run Claude Code through a cloud provider, name the exact model versions, or a short name like opus may give you an older model
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, model-choice, amazon, google, microsoft
- **What it says:** This applies to Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry and Claude Platform on AWS. There, a short name means Claude Code's built-in default for that provider, which can lag the newest release or not be switched on in your account yet. Anthropic advises organizations to fix the version with settings such as `ANTHROPIC_DEFAULT_OPUS_MODEL`; Fable, Sonnet and Haiku have their own. It also lets the organization choose when people move to a new model.
- **Source:** Enterprise deployment overview, https://code.claude.com/docs/en/third-party-integrations, "Pin model versions for cloud providers". That section read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. It doesn't concern people who sign in with a claude.ai account.
- **Find on page:** "which can lag the newest release"

### F. Permissions and secrets in a coding project

#### F1. Six permission modes; auto is the default, checks intent but not correctness
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: permissions, claude-code
- **What it says:** Manual (reads only without asking), Accept edits (reads, file edits and common filesystem commands like `mkdir`, `mv`, `rm`, `cp`, `sed` inside the project), Plan, Auto (a separate classifier reviews most actions before they run), Don't ask (only reads and pre-approved tools; anything else is denied, for unattended pipelines), and Bypass permissions (no checks; only in an isolated container or VM). Shift+Tab cycles manual, accept edits, plan and auto. Interactive terminal and VS Code sessions start in auto with Claude Code v2.1.283 or later. Auto blocks things like production deploys and migrations, force pushes, piping downloaded code into a shell, sending sensitive data out, and destroying files that existed before the session; the Academy lesson says it allows local edits, installs from the lock file, read-only requests and pushing to your own branch. The permission-modes docs go further: by default auto allows pushing to any branch of the repository you're working in, including the default branch, except a branch whose name marks it as a deploy or publication target (such as `production` or `gh-pages`). It doesn't check whether code works, so pair it with a Stop hook that runs the tests. After three blocks in a row (or twenty total) it goes back to asking.
- **Source:** Claude Code in action, "Permission modes", https://academy.claude.com/courses/claude-code-in-action/permission-modes (live, undated). Best practices, "Change the permission mode". Choose a permission mode, https://code.claude.com/docs/en/permission-modes (fetch-tool summary). Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** Current. Classifier limits and deny-rule precedence are in `Hooks, permissions and hard rules.md`, findings 6, 9, 13. **28 December 2026:** Still right for sessions you type into. The lesson now agrees that auto mode allows a push to the main branch. Scripts run with claude -p start in Manual mode instead, unless you set another.
- **Find on page:** "An interactive terminal session starts in auto by default"; "blocks an action 3 times in a row or 20 times total"
- **Bears on:** Auto mode plus a test gate is the documented hands-off setup (the Academy lesson pairs them).

#### F2. Keep secrets out: deny rules for `.env`, the sandbox, and a gap with `@` references
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: permissions, security, privacy, claude-code
- **What it says:** Put "never read" rules in `permissions.deny` in `.claude/settings.json` (for example `Read(./.env)`, `Read(./secrets/**)`); deny rules hold in every mode and also catch `cat .env`, but not a script that opens the file; `/sandbox` adds an OS-level limit. New: when you type `@path` in a message, Claude Code includes the file without a tool call, so `PreToolUse` hooks don't run on it; a `Read` deny rule does stop it, or set `CLAUDE_CODE_DISABLE_FILE_MENTIONS=1` (v2.1.299+, user or managed settings only). Worktrees are fresh checkouts, so gitignored `.env` files aren't there unless listed in `.worktreeinclude`. A `claude --cloud` upload from a repo without a GitHub remote leaves out uncommitted changes to files named like credentials on macOS, Linux and WSL, but not on native Windows.
- **Source:** Best practices, "Limit access with permission rules and the sandbox". Common workflows, "Reference files and directories". Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web, "Send local repositories without GitHub". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Still right. Two limits to add: a deny rule stops reading but doesn't keep a file out of a /ship commit (D7), and only the sandbox stops a script from opening a denied file (F6).
- **Find on page:** "leaves uncommitted changes to files named like credentials or keys out"
- **Bears on:** Any app with an API key needs a deny rule, not a `CLAUDE.md` line (helper's inference, consistent with `Hooks, permissions and hard rules.md`, finding 4).

#### F3. Claude Security is an Enterprise beta; the idea that carries over is telling the reviewer what the code can't show (added after first check)
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: security, claude-code, cyber | see: F4
- **What it says:** Claude Security, built into claude.ai, continuously scans connected repositories for vulnerabilities, tracks each finding until fixed, and suggests patches. It is a beta for Claude Enterprise accounts only; each user needs a seat that includes Claude Code. Scans are billed at direct token cost with no extra platform fee. GitHub repositories need the Claude GitHub App (the same one cloud sessions use); GitHub Enterprise Server is supported; other Git hosts (GitLab, Bitbucket) need the repository address and an auth token. The tutorial says it is powered by Anthropic's full family of models, including Claude Mythos. A Project holds up to eight repositories; Claude writes a threat model and runs a baseline scan, then checks new commits. Each finding gives type, severity, file and line, evidence and a suggested fix; you can start a fix in Claude Code, or mark it fixed or dismiss it (false positive, accepted risk, duplicate), and a fixed finding reopens if the issue returns. The tutorial's tips: put repositories that work together (a backend and its client app) in one Project so issues can be traced across them; scope large repos to the folders that matter; tell Claude how the code is deployed, who can reach it and which risks you've accepted, which it keeps in the threat model; add a reason and note when you dismiss a finding, because Claude reads those notes too; start with the highest-severity findings.
- **Source:** Getting started with Claude Security (tutorial), https://academy.claude.com/tutorials/getting-started-with-claude-security (live, undated), read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current; beta. **28 December 2026:** The hosted product is still an Enterprise beta, but the takeaway that a Pro or Max user can't use Claude Security is out of date: there is now a plugin for any paid plan (F4).
- **Find on page:** "It is a beta feature available to Claude Enterprise accounts"
- **Bears on:** An individual on Pro or Max can't use it. The local tools named elsewhere in this file are `/security-review` before a PR (D4) and deny rules and the sandbox (F2). Giving any security review the deployment facts, who can reach the code and the accepted risks, and writing down why a finding was dismissed, are habits that carry over to those tools (helper's inference).

#### F4. Anyone on a paid plan can now scan a project for security holes with the Claude Security plugin
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: security, claude-code, plugins, cyber
- **What it says:** Install it with `/plugin install claude-security@claude-plugins-official` and run `/claude-security`. Several agents study the code, look for weaknesses and check each other's findings; if you ask, they write suggested fixes to a folder for you to review and apply. It uses your own allowance; on Pro, turn on dynamic workflows in `/config` first. Two scans of the same code can find different things, so run it more than once. What you tell it about your system matters: a wrong statement can hide a real hole. It doesn't replace other security checks.
- **Source:** Scan your codebase for vulnerabilities, https://code.claude.com/docs/en/claude-security, "Prerequisites", "Tell a scan about your system", "Read the scan results". Read in full.
- **Kind:** documented. Anthropic on its own product; no figures for what it finds or misses.
- **Current?** Yes. Corrects the takeaway of F3; only the hosted service that watches your code all the time is limited to Enterprise.
- **Find on page:** "runs a multi-agent vulnerability scan of your codebase"; "two scans of the same code can surface different findings"

#### F5. A plugin has Claude check its own code for security mistakes as it writes, but it never blocks anything
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: security, claude-code, plugins, hooks
- **What it says:** The security-guidance plugin, on all plans, looks for risky patterns at each edit, has a separate Claude review the changes after each turn, and does a deeper review whenever Claude commits or pushes. The two reviews work only in a git repository. Problems go back to Claude to fix. It doesn't stop a write or a commit, can miss things, and doesn't look at commits you make yourself. The two reviews count toward your usage and use an Opus model unless you change it. You can list your own risks in `.claude/claude-security-guidance.md`.
- **Source:** Catch security issues as Claude writes code, https://code.claude.com/docs/en/security-guidance, "What the plugin checks", "Review independence and limits". Read in full.
- **Kind:** documented. Anthropic on its own product; no figures for what it finds or misses.
- **Current?** Yes. Pairs with F4: this one works while you write, that one scans the whole project.
- **Find on page:** "None of the layers block writes or commits"; "The plugin is available on all plans"

#### F6. Write a deny rule for anything you couldn't undo, and turn on the sandbox for what a script might open
- **Track:** status: current | by: Anthropic (Lydia Hallie) | from: anthropic | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: permissions, security, claude-code
- **What it says:** The test for a rule: if Claude gets this wrong once, can you take it back? Bad code can be reverted. Thrown-away work, a published package or a password it has read can't. A rule for a shell command matches only its text, so the same action written differently slips past. And `npm test` never mentions your password file, yet code it runs could open that file. With the sandbox on and a deny rule for the file, the computer's own system blocks it. Native Windows has no sandbox. The sandbox catches mistakes and isn't a wall against attackers, and a downloaded project's settings can switch it off, so read those first. Start Claude in the project's top folder, or its rules don't load.
- **Source:** Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, "Set deny rules for what you can't undo", "Run commands in a sandbox". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds the test and the script example to F2. How deny rules and the sandbox work is in Hooks, permissions and hard rules 14 and 34; old "don't ask again" rules that skip auto mode's check are in 44 there. In a very large repository there is a case for starting lower down, with the rules copied into that folder (H5).
- **Find on page:** "can you take it back"; "it isn't a security boundary"

#### F7. A dev container keeps commands off your own machine, but with permission prompts skipped a hostile project can still steal what is inside, your Claude login included
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, permissions, prompt-injection
- **What it says:** A dev container is a ready-made isolated environment, described in the repository, that everyone on a project opens in the same way. Add Anthropic's `claude-code` feature to `devcontainer.json`. It allows unattended runs with `--dangerously-skip-permissions` (refused if you are root), but edits to the project still land on your computer, and Claude can reach whatever the container's network allows. So the docs say to use dev containers only with repositories you trust, not to mount `~/.ssh` or cloud credential files, and to limit outgoing traffic when you skip prompts; the example container has a firewall script to copy. A policy file copied in by the Dockerfile can be changed or removed by anyone who can write to the repository.
- **Source:** Development containers, https://code.claude.com/docs/en/devcontainer. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. When to use a container or virtual machine at all is in Hooks, permissions and hard rules 35. Auto mode is the docs' alternative if you only want fewer prompts.
- **Find on page:** "dev containers do not prevent a malicious project from exfiltrating"; "Only use dev containers when developing with trusted repositories"

#### F8. A list of allowed websites can't tell your account from an attacker's: allow github.com, and a tricked agent can push your code to someone else's repository
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-11-23 | checked: 2026-12-28 | shelf: 365d | about: security, prompt-injection, claude-code, permissions
- **What it says:** Anthropic's security guide names this as a limit of blocking by web address. Two more: looking up a site's name (DNS) can itself carry data out, and a leaked token can be used from anywhere, so the filter never sees it. Its answer is several layers, with credentials that are short-lived and cover one task, not a developer's full access. It says cloud sessions suit work that reads untrusted content or runs unattended, because each runs in its own virtual machine with the GitHub credentials kept outside. A cloud environment's network setting doesn't limit GitHub traffic either.
- **Source:** The enterprise guide to securing coding agents, https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents, "Risk 3: Data exfiltration", "Cloud sessions", "Central settings at a glance". Read in full.
- **Kind:** opinion. Anthropic security guidance in an article that also promotes its product; nothing measured on this point.
- **Current?** Yes. Published 23 November 2026. It applies to the firewall in F7 and the sandbox in F6.
- **Find on page:** "can't tell your account from an attacker's account"; "DNS is a second possible exfiltration route"

#### F9. In Code Mode, auto mode judges the program Claude wrote, not each action, and the sandbox covers only its shell commands
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, security, hooks
- **What it says:** Deny rules, ask rules and PreToolUse hooks (your own checks before an action) still apply to each action. But auto mode's check reads the program before it runs, so it can't see values worked out along the way, such as a file path taken from a search. Use a rule or hook for anything you must control. The program itself, and its file, web and MCP actions, run outside the sandbox; only a container or virtual machine holds those. It can also search files without a shell command, so a check written only for Bash misses that: cover Grep and Glob too, or block the path with a Read deny rule.
- **Source:** Run tool calls from code with Code Mode, https://code.claude.com/docs/en/code-mode, "Permission checks", "Check file searches from code" and "Limit shell commands with the sandbox". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, for an experimental feature that is off unless you turn it on (E11). A project's own settings can't turn it on for you.
- **Find on page:** "not each tool call"; "tool calls run outside the sandbox"

#### F10. claude -p runs a repository's hooks and MCP servers without asking, even in a folder you have never trusted
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, mcp, hooks, permissions, security
- **What it says:** A repository can carry commands that run on your computer: MCP servers in `.mcp.json` and hooks in `.claude/settings.json`. A session you type into asks before starting those servers. `claude -p`, the one-shot form used in scripts, can't show the question, so it starts the servers and runs the hooks. Read both files before using `claude -p` on code you didn't write, and review changes to them like code. Adding `--bare` skips both, but with Anthropic's API it needs an API key instead of your subscription. `--strict-mcp-config` loads only the servers you name with `--mcp-config`, but doesn't stop the hooks.
- **Source:** Run Claude Code programmatically, https://code.claude.com/docs/en/headless, "Start faster with bare mode". Connect Claude Code to tools via MCP, https://code.claude.com/docs/en/mcp, project scope. Add an MCP server to Claude Code, https://academy.claude.com/courses/build-an-mcp-server/add-a-server-to-claude-code, "Approve the MCP server". Those sections read.
- **Kind:** documented. Anthropic docs and course on its own product.
- **Current?** Yes. The docs say `--bare` will become the default for `claude -p` in a future release. Most cloud sessions also load a repository's servers without asking.
- **Find on page:** "even in a folder you've never trusted"; "it loads project-scoped servers without asking"; "skips this approval and starts project MCP servers"

### G. Working in parallel and while you're away

#### G1. Parallel sessions need worktrees; split work along file boundaries and add sessions only while your review keeps up
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, coding-agents
- **What it says:** `claude --worktree <name>` (or `-w`) creates `.claude/worktrees/<name>/` on a new branch `worktree-<name>` and starts Claude there; add `.claude/worktrees/` to `.gitignore`. A worktree is a fresh checkout: install dependencies there, and list small gitignored files (like `.env`) in `.worktreeinclude`. On exit, a clean unnamed worktree is removed; one with work in it asks whether to keep it. While isolated, Claude Code blocks edits and git commands aimed at the main checkout. Subagents can get their own worktree (`isolation: worktree`). The SDLC playbook: split the plan into tasks that touch different files (tasks that share files run one after another in one session), give each its own worktree, start with two or three sessions, and add more only while review keeps up. `/batch` splits one large mechanical change into 5 to 30 units, each in its own worktree with its own PR. A second session is also an easy independent reviewer.
- **Source:** Run parallel sessions with worktrees, https://code.claude.com/docs/en/worktrees (live doc, undated). The AI-native SDLC playbook, "Parallel sessions and subagents", https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents. Claude Code in action, "Steering long sessions", "Run parallel work with worktrees". Best practices, "Run sessions in parallel". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lessons
- **Current?** Current. **28 December 2026:** The pages still say this. Files that git ignores can be deleted along with a worktree, so copy out any you need. In the desktop app you have to switch Worktree on yourself.
- **Find on page:** "add sessions only while review is keeping up"
- **Bears on:** Parallel sessions pay off only when the tasks really are independent and someone has time to review each (helper's inference from the playbook's review ceiling).

#### G2. Subagents in coding: research and review help; "expert" personas, step-by-step pipelines and test runners hurt
- **Track:** status: disputed | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, claude-code | see: E9
- **What it says:** The Academy subagents course's decision rule: does the intermediate work matter? If you only need the answer ("where is the JWT validated?"), delegate. Good uses: research, code review (a reviewer judges better when the code looks like someone else's), and tasks needing a different system prompt (a copywriting subagent for landing-page text; a styling subagent told to read the design-system files first). Anti-patterns: "you are a Python expert" personas add nothing; reproduce-then-debug-then-fix pipelines lose information at each hand-off; and test-runner subagents hide the failure details you need ("the test runner pattern performed worst among all configurations"). Designing one: the description shapes both when it runs and what the main agent tells it ("You must tell the agent precisely which files you want it to review", sample text); define an output format (gives it a stopping point); add an "Obstacles encountered" section so workarounds aren't rediscovered; limit tools (Glob, Grep, Read for research; Bash but no Edit for a reviewer).
- **Source:** Introduction to subagents, "Designing effective subagents", https://academy.claude.com/courses/introduction-to-subagents/designing-effective-subagents, and "Using subagents effectively", https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively (live, undated), read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current course. The test-runner result conflicts with other first-party advice (see "Where sources disagree"). General helper mechanics and costs are in `Subagents.md`. **28 December 2026:** The course still says a subagent that only runs tests did worst, while Anthropic's best-practices and costs pages still recommend a subagent for noisy test runs. Both fit if the helper returns the failing output, not just a verdict.
- **Bears on:** On this course's evidence, test runs during debugging belong in the main session where failures are visible, and helpers suit look-ups and review; other first-party pages differ (see "Where sources disagree") (helper's inference).

#### G3. Cloud sessions: a fresh clone of what's on GitHub, so push first and write the task as a self-contained ticket with proof
- **Track:** status: partly | by: Anthropic (docs; Addy Osmani) | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, delegation, coding-agents
- **What it says:** A cloud session runs in an Anthropic-managed VM that clones your GitHub repo (not your local checkout), keeps running after you close the laptop, and counts against plan limits with no extra charge. Start one at claude.ai/code, in the mobile app's Code tab, from Desktop, or with `claude --cloud "<task>"`. Push local commits first. Your `~/.claude` settings, local MCP servers and uncommitted files don't travel; put test commands in `CLAUDE.md` and shared skills under `.claude/`. A setup script runs as root before Claude starts and is cached if it finishes in about five minutes. The October 2026 field guide: write each task as a self-contained ticket saying what's wrong, what done looks like and how to prove it (its sample asks Claude to fix a flaky test's root cause in the code rather than the test, and prove it by running the suite 30 times); split parallel sessions along file boundaries; read the summary, then the diff; commit as you go because idle VMs are reclaimed (the conversation comes back, running work doesn't). The cloud docs page's tip "Plan locally, execute in the cloud": plan in plan mode, commit and push the plan file, then `claude --cloud "Execute the plan in docs/…"`. `claude --teleport` pulls a cloud session and its branch into your terminal (one-way). Auto-fix (Claude GitHub App) watches a PR and pushes fixes for CI failures and review comments, asking about ambiguous ones; it can't see merge conflicts.
- **Source:** Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web (live doc, undated). Claude Code in the cloud: a field guide to cloud sessions, https://claude.dev/blog/claude-code-in-the-cloud/, 6 October 2026, by Addy Osmani (fetch-tool summary). Read 9 November 2026.
- **Kind:** Anthropic docs; engineering post
- **Current?** Current. The docs list Pro, Max and Team plans, and Enterprise users with premium seats or Chat + Claude Code seats; the Academy tutorial also lists Ultra. Not available with an API key or third-party provider. **28 December 2026:** The docs and the guide still say this, and auto-fix still isn't told about merge conflicts. Your own settings never travel, and a thread started by a Project also ignores the deny rules and hooks in the repository (G6). **1 January 2027:** There is now an exception. `claude --cloud` uploads your local repository instead of cloning in some cases, such as a repository with no GitHub address or one without the Claude GitHub App. That includes uncommitted changes to tracked files, but not new files Git isn't tracking. Pushing first is still the safe habit. (The live page: "plus uncommitted changes to tracked files".)
- **Bears on:** Long, well-specified tasks whose checks run in the repo suit the cloud; anything needing a local database, a simulator or hardware does not (helper's inference, consistent with the field guide's "stay local" list).

#### G4. Remote Control or a cloud session for a long task: four questions decide it
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, delegation
- **What it says:** Remote Control keeps the session running on your machine and lets you steer it from a phone or browser (`/remote-control` in a session, or `claude remote-control`); your files, MCP servers and tools stay available, but the computer has to stay on and the `claude` process has to keep running. A cloud session runs from a fresh clone and keeps going with the laptop closed. The Academy tutorial's questions: Is the work already under way in a terminal? (Remote Control; you can't push a terminal session to the cloud.) Does it need something only on your machine? (Remote Control.) Will you have to shut the computer down? (Cloud.) Do you want several tasks at once, or a repo you haven't cloned? (Cloud.) If it needs your machine and your machine can't stay on, neither fits: push code and config and use the cloud, or leave the computer on. "Before you leave any long task running, list what Claude will need for it" and check where each thing lives.
- **Source:** Choose between a cloud session and Remote Control for a long task, https://academy.claude.com/tutorials/cloud-session-or-remote-control (live, undated). Continue local sessions from any device with Remote Control, https://code.claude.com/docs/en/remote-control, "Requirements", "Remote Control vs cloud sessions", "Limitations" (live doc). Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic docs
- **Current?** Current. The docs say Remote Control is available on Pro, Max, Team and Enterprise plans, not with API keys, and that on Team and Enterprise an Owner must first turn on the Remote Control toggle in Claude Code admin settings. The Academy tutorial also lists Ultra; the docs page doesn't. **28 December 2026:** The tutorial still asks these questions, and the docs page now lists Ultra as well. **1 January 2027:** A third route now exists: a cloud session can use a folder on your computer while the desktop app stays open (G24).
- **Bears on:** Remote Control fits when the machine that holds the work can stay on; a cloud session fits when everything the task needs is on GitHub (helper's inference, restating the tutorial's questions).

#### G5. Before any unattended run, answer five questions; then pick the lightest way to start it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, oversight, permissions
- **What it says:** The best-practices page's checklist for a run nobody watches: (1) does it know what done looks like (a goal, a spec file, a failing test to turn green)? (2) can it check its own work? (3) what may it touch (permission rules, `dontAsk`, the sandbox, a worktree, the one branch it may push to)? (4) what stops it (`--max-turns`, `--max-budget-usd`, a spend limit)? (5) where does the result go and who signs off? Ways to start runs: `/loop 15m <prompt>` repeats a prompt in an open session; `/schedule` creates a cloud scheduled task (needs a claude.ai login rather than an API key; a prompt, a repo, connectors, a trigger: cron, an HTTP call or a GitHub event; research preview; at most hourly; starts from a fresh clone of the default branch and pushes to a `claude/` branch unless told otherwise; protect `main` with a GitHub rule); Desktop scheduled tasks run on your machine; GitHub Actions run in CI; `claude -p` runs once from a script, with `--bare` for the same setup everywhere. Prompts for scheduled tasks must say what success looks like and what to do with results, since they can't ask questions. Try a scripted batch on three files first, fix the prompt, then run the rest.
- **Source:** Best practices, "Let Claude run without you", "Run Claude from a script", "Start runs on a schedule or an event". Claude Code in action, "Scheduled tasks and headless", https://academy.claude.com/courses/claude-code-in-action/routines-and-headless. Common workflows, "Run Claude on a schedule". Read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lesson
- **Current?** Current. Cloud scheduled tasks were formerly called routines. **28 December 2026:** The five questions are still on the best-practices page.
- **Find on page:** "A recurring schedule runs at most hourly"
- **Bears on:** Watch the first few runs of anything new before trusting it unattended (the best-practices page says the same).

#### G6. Cloud threads in a Project read your CLAUDE.md but ignore your repository's deny rules and hooks
- **Track:** status: current | by: Anthropic (docs; Lydia Hallie) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, hooks, multi-agent, oversight
- **What it says:** In a Project, one conversation starts a separate cloud session, called a thread, for each task. An ordinary cloud session on one repository follows the deny rules and hooks saved there; a thread doesn't, and runs in auto mode. So protection has to come from elsewhere: GitHub's branch protection, checks that run on every pull request, and few passwords and connectors within reach. A request such as "three threads at most" is an instruction, not a limit. To have your rules and hooks apply, ask for the thread to run on your own computer. Projects also use up a plan faster than a single session.
- **Source:** Projects, https://code.claude.com/docs/en/projects, sections on repositories, threads and permissions; read in part. Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices, "Check what a thread gets from your repo", 16 December 2026; read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta. Sharpens G3. What projects are and who has them is in Projects, folders and workspaces D10 to D16.
- **Find on page:** "Cloud threads don't read permission rules"; "isn't a hard cap"

#### G7. Give a cloud session a password as a network secret, not as an environment variable
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, api, privacy
- **What it says:** A network secret is kept outside the cloud computer and added to requests only for the sites you list, so Claude can use a key without normally seeing it. Anyone who can use the environment can read its environment variables. Give the key the narrowest rights you can, because a site might repeat it in a reply. Since the week of 14 December 2026, a cloud session with limited or no network access also can't call the Claude API with your own Console key, so test an app that does that on your own computer.
- **Source:** Configure cloud environments, https://code.claude.com/docs/en/cloud-environments, "Add network secrets", "Fix blocked Claude API calls". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds to F2 and G3.
- **Find on page:** "The key is stored outside the session"; "Starting the week of December 14, 2026"

#### G8. You can run many sessions from one screen with claude agents, but deleting one there can erase work it hasn't committed
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, multi-agent, limits
- **What it says:** `claude --bg "task"` starts a session in the background, and `claude agents` lists them all: working, waiting for you or done. They keep going when you close the terminal or the computer sleeps, and stop when it shuts down. New ones move to their own copy of the project before editing; one you send to the background with `/bg` does not. Pressing Ctrl+X twice deletes a session together with changes it hasn't committed, while `claude rm` keeps them. Ten at once use your allowance about ten times as fast. In the desktop app, separate copies are off until you switch on Worktree.
- **Source:** Manage multiple agents with agent view, https://code.claude.com/docs/en/agent-view, "Monitor sessions with agent view", "How file edits are isolated", "What deleting a session removes"; main sections read. Desktop application, https://code.claude.com/docs/en/desktop, "Run a session in its own worktree".
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, as a research preview. Adds to G1.
- **Find on page:** "Agent view removes it, including uncommitted changes"; "By default, Worktree is off"

#### G9. In a scripted run, check is_error: a failed run can still say "success"
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, harness
- **What it says:** When `claude -p` returns its result as JSON and the run was ended by a failure such as a usage limit or a bad sign-in, the field `is_error` is true but `subtype` still says success. By default, helpers still working in the background are stopped 10 minutes after Claude's last turn, and what they had is thrown away. Read `is_error` before using the answer.
- **Source:** Run Claude Code programmatically, https://code.claude.com/docs/en/headless, "Get structured output", "Background tasks at exit". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Qualifies D3's advice to trust the JSON result and exit code. The same trap in the Agent SDK is in Designing AI systems and agents L6.
- **Find on page:** "The subtype field is still"; "stops background work 10 minutes after"

#### G10. A cloud scheduled task can start on a GitHub event, with no workflow file; it acts as you, on your allowance, and events over an hourly cap are lost
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, limits, connectors
- **What it says:** Cloud scheduled tasks (once called routines, in research preview) can start when a pull request, release or issue changes; pull request events can be filtered by author, label, branch or draft state. The repository needs the Claude GitHub App. Each event opens a separate session, normally in auto mode, and events beyond the hourly caps per task and per account are dropped, not queued. Commits and messages carry your name. Every connector you have is included unless you remove it. "Succeeded" means only that the session ended without an error, so open the run to see what it did.
- **Source:** Automate work with scheduled tasks, https://code.claude.com/docs/en/routines, "Add a GitHub trigger", "Create a scheduled task", "View and interact with runs", "Usage and limits". Read in full.
- **Kind:** documented. Anthropic on its own product. The page gives no number for the GitHub caps.
- **Current?** Yes, as a research preview. Adds to G5. For a team, the GitHub Action (I1) can use a credential that isn't one person's and checks who triggered it (the comparison is the helper's, from the two pages).
- **Find on page:** "Events beyond the limit are dropped until the window resets"; "appears as you"

#### G11. Channels let you message a session already open on your computer from Telegram, Discord or iMessage; where a channel passes on permission prompts, anyone who can reply can approve them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, security, permissions
- **What it says:** A channel is a plugin that pushes messages into a running session: `claude --channels plugin:telegram@claude-plugins-official`. Those three are ready-made and need Bun, a program that runs them; iMessage also needs a Mac and Full Disk Access for the app that runs it. Alerts from your own tests or servers need a channel you build. Messages arrive only while the session is open. Direct messages are accepted only from senders on your list. If Claude needs permission while you are away, the session waits, unless the channel forwards the question to you, so list only people you'd trust to approve commands.
- **Source:** Push events into a running session with channels, https://code.claude.com/docs/en/channels. Read in full. On building one, Channels reference, https://code.claude.com/docs/en/channels-reference; the part on permission relay read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, as a research preview, so the flag may change. On Team and Enterprise an Owner must switch channels on. To steer your own session from a phone, Remote Control (G4) is the simpler route (the helper's reading).
- **Find on page:** "can approve or deny tool use in your session"; "Events only arrive while the session is open"

#### G12. /loop runs only while its session is running, usually starts late, and stops after 30 days
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, limits
- **What it says:** A `/loop` prompt fires only when Claude Code is running and idle; runs missed while Claude was busy become one run, not several. A repeating task starts late by up to half its interval and at most 30 minutes, except every five minutes, which isn't delayed. It ends 30 days after you create it (7 days if created before version 2.1.330). Resuming a session brings back repeating tasks on a fixed schedule, but a loop where Claude picks the interval has to be started again. A bare `/loop` continues unfinished work and looks after the current branch's pull request, or follows your `.claude/loop.md`. For runs that must happen, use a cloud or desktop scheduled task.
- **Source:** Run prompts on a schedule, https://code.claude.com/docs/en/scheduled-tasks, "Jitter", "When a recurring task expires", "Limitations". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds the limits to G5.
- **Find on page:** "A recurring task expires 30 days after you create it"; "No catch-up for missed fires"

#### G13. A way to choose how much to hand over: the checking, the decision to stop, the start, or the prompt itself
- **Track:** status: current | by: Anthropic (Delba de Oliveira, Michael Segner) | from: anthropic | published: 2026-06-30 | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, harness, delegation
- **What it says:** The Claude Code team calls a loop an agent repeating work until a stop condition is met, and sorts loops by what you give up. In an ordinary conversation, hand over the check by writing it as a skill. With `/goal`, hand over the decision to stop, with a cap on tries. With `/loop` or `/schedule`, hand over the start. In a fully automatic loop, an event or a schedule supplies the prompt too. Start with the simplest that works, try a small slice before a large run, use scripts for fixed steps, and send routine work to smaller models.
- **Source:** Loop engineering: Getting started with loops, https://claude.com/resources/articles/getting-started-with-loops. Read in full.
- **Kind:** opinion. Anthropic staff advising on their own tool; nothing measured.
- **Current?** Yes as a way of thinking. The commands' details are in C4, G5 and G12. Others' versions of the idea are in Agent harnesses and long-running agents G2.
- **Find on page:** "agents repeating cycles of work until a stop condition is met"

#### G14. A scheduled task on your own computer is skipped while it sleeps, then caught up once, possibly at an odd hour
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents
- **What it says:** This is about local tasks in the desktop app's Code tab. They run only while the app is open and the computer is awake. When it wakes, each task gets one catch-up run for the latest time it missed in the past seven days; older ones are dropped. So a 9 a.m. task can run at 11 p.m.: write the limit into the prompt, for example to skip the job after 5 p.m. A run that needs permission waits until you answer, so press Run now once after creating the task and choose "always allow" where you're happy to. It works on the folder as it is, unfinished changes included, unless you select Worktree, which gives each run its own copy.
- **Source:** Schedule recurring tasks in Claude Code Desktop, https://code.claude.com/docs/en/desktop-scheduled-tasks. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Cloud scheduled tasks don't need your computer (G10). Cowork's scheduled tasks are in Feature map - skills, plugins, connectors, artifacts and scheduling F6.
- **Find on page:** "starts exactly one catch-up run for the most recently missed time"; "A task scheduled for 9am might run at 11pm"

#### G15. A link can open Claude Code in the right project with the prompt already typed; nothing is sent until you press Enter
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code
- **What it says:** `claude-cli://open?repo=owner/name&q=...` opens a terminal session on the computer of whoever clicks, with up to 5,000 characters of prompt waiting and a warning that it came from a link. It suits runbooks, alerts and dashboards. Two conditions: the person must have used Claude Code on that computer before, and in that repository, or the session opens in their home folder. GitHub pages don't make such links clickable. For the phone app, `https://claude.ai/code/new` takes `q`, `repo`, `branch`, `mode` and `model`.
- **Source:** Launch sessions from links, https://code.claude.com/docs/en/deep-links. Claude Code on mobile, https://code.claude.com/docs/en/mobile, "Start a session from a link". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Read a prompt that came from a link before sending it, since anyone can write one (the helper's advice).
- **Find on page:** "The prompt is populated but not sent until you press Enter"; "Maximum 5,000 characters"

#### G16. A company can run Claude Code's cloud sessions on its own machines, but the conversation still goes to Anthropic
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, privacy, security, business
- **What it says:** Self-hosted environments are for Team and Enterprise plans and are off until an Owner turns them on. The company's own machines copy the code and run the session inside its network, so Claude can reach internal services, and the code copies, built files and changed files stay there. Prompts, replies and tool results, which can include code Claude reads, still go to Anthropic, which stores the transcript, even if the model itself runs on Amazon Bedrock or Google Cloud. It isn't available with zero data retention or the HIPAA (US health privacy) setup. Anthropic says most teams are better off with its hosted version, because here you maintain the machines yourself.
- **Source:** Self-hosted environments, https://code.claude.com/docs/en/self-hosted-environments, read in part. Run Claude Code sessions on your own compute, https://claude.com/resources/articles/run-claude-code-sessions-on-your-own-compute, 6 August 2026, read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, as a public beta. The similar choices for Managed Agents, a separate product, are in Building on the Claude Platform F11.
- **Find on page:** "Most teams are better served by Anthropic-hosted environments"; "Session content goes to Anthropic in both cases"; "is sent to Anthropic for inference"

#### G17. Connecting GitHub with /web-setup gives Anthropic your GitHub token, and your cloud sessions can then reach every repository it can
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, privacy, permissions
- **What it says:** There are two ways to connect GitHub for cloud sessions. In the browser, you authorize GitHub and install the Claude GitHub App for private repositories. In the terminal, `/web-setup` sends Anthropic the token your `gh` command uses. Anthropic stores it encrypted, and sessions you start can use any repository the token reaches, without the app. Disconnecting GitHub on claude.ai removes Anthropic's copy, but the token still works until you revoke it on GitHub. On Team and Enterprise the command is hidden until an Owner turns on Quick setup.
- **Source:** Get started with Claude Code in the cloud, https://code.claude.com/docs/en/web-quickstart, "Connect from your terminal" and "Remove the /web-setup token". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds to G3. The app's own wide permissions are in I2.
- **Find on page:** "can then access any repository that token can access"; "the token remains valid on GitHub"

#### G18. Before adding more agents, make the checks reliable: Anthropic's guide to going from one watched agent to many unattended ones
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, agents, delegation
- **What it says:** The Champion Kit describes four steps and what holds you back at each. With one agent, it is your attention: give Claude tests it can run. With several, each in its own worktree, it is review: hold human and agent code to one standard. When Claude writes nearly all the code, it is trust, and the common mistake is adding agents before the checks are reliable. When Claude starts most agents itself, it is choosing which work is worth automating. After a bad result, ask Claude what context it was missing and save the answer in CLAUDE.md or a skill. If a fresh try still misses, give it a check it can run, not more instructions.
- **Source:** Claude Code Champion Kit, https://claude.dev/champion-kit, "From one agent to many" and its four steps. Read in part.
- **Kind:** opinion. Anthropic's advice for people promoting its product at work. The demos are illustrations, and the customer figures on the page are the companies' own.
- **Current?** Yes. The kit says the steps aren't a ranking or a benchmark.
- **Find on page:** "The common mistake is adding agents before the checks are reliable"; "What context were you missing"

#### G19. "Nested sessions" is not a Claude feature by name; the nearest thing is a session started from another, listed under it in the sidebar
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app, multi-agent
- **What it says:** When Claude notices work outside the current task, it suggests it in the chat. **Start session** runs it on its own, **Start all** gives each of several suggestions its own session, and **Do it here** keeps it in this one. Started from a local session, the new one uses the same environment and sits under the first in the sidebar. **Options** changes its environment, model, worktree or permissions first. The page doesn't say what the new session knows of the old one, or how its result comes back. A side chat (Cmd+;) is different: it answers a question about the session and adds nothing to it.
- **Source:** Desktop application, https://code.claude.com/docs/en/desktop, "Start a task that Claude suggests" and "Ask a side question without derailing the session". Read 1 January 2027.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, on the current layout; the earlier layout shows a card instead. No page read uses the words "nested sessions" for this.
- **Find on page:** "appears under this session in the"

#### G20. Archiving a desktop session can delete work left in its worktree, so commit first
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app
- **What it says:** Files Git ignores, such as `.env`, don't count as changes, so the app can delete them with the worktree. **Archive anyway** throws away uncommitted changes. New files can go without a question once a pull request Claude opened in that session is merged. Otherwise a worktree with changes stays, and for a local session the app removes it about 30 days after the session was archived or last opened.
- **Source:** Desktop application, https://code.claude.com/docs/en/desktop, "Keep uncommitted changes when a session is archived". Read 1 January 2027.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. G8 covers deletion from the `claude agents` screen.
- **Find on page:** "Desktop removes both about 30 days after"

#### G21. The desktop app can take a change from looking at it to a merged pull request, but needs the GitHub command-line tool to follow one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app
- **What it says:** The diff view shows changes file by file; you can comment on several lines and send the comments together for Claude to fix. Once a pull request is open, the **Changes** card shows its checks, with **Auto-fix** and **Merge when ready** (which the repository must allow). Following a pull request needs `gh` installed and signed in.
- **Source:** Desktop application, https://code.claude.com/docs/en/desktop, "Review changes with diff view", "Monitor pull request status". Read 1 January 2027.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes: read on the live guide on 1 January 2027, which describes the app's current layout.
- **Find on page:** "Merge when ready"

#### G22. A local desktop session can carry on in the cloud, taking a summary of the conversation with it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app, context
- **What it says:** **Continue in cloud**, in the session's menu, starts a cloud session from a summary of the conversation. The dialog says first whether your files move too and whether the local session will be archived. Sessions over SSH can't move this way, and the terminal version has no equivalent.
- **Source:** Desktop application, https://code.claude.com/docs/en/desktop, "Continue in another surface". Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web, "Move tasks between terminal and cloud". Read 1 January 2027.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes: read on the live guide on 1 January 2027. The terminal still can't send a session to the cloud (G4).
- **Find on page:** "with your conversation carried over as a summary"

#### G23. A session on your computer reaches your phone only once Remote Control connects it, and the computer has to stay awake
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app
- **What it says:** Turn on **Remote Control** in the session, type `/remote-control`, or choose in Settings to connect new sessions automatically. That setting also decides whether your phone can start new sessions in your folders. The app must stay open.
- **Source:** Desktop application, https://code.claude.com/docs/en/desktop, "Control which sessions appear on your other devices". Remote Control, https://code.claude.com/docs/en/remote-control. Read 1 January 2027.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds the desktop switches to G4.
- **Find on page:** "A local session shows up on your other"

#### G24. A cloud session can now use a folder on your computer, if the desktop app stays open
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, permissions, security
- **What it says:** On Pro, Max, Ultra and Team, a cloud session you start yourself, outside a project, can connect to your computer. Claude asks before using a folder. That folder is separate from the session's own copy of the repository. Commands start there but can reach files outside it, and in auto mode they run without asking. Such a session can't be shared.
- **Source:** Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web, "Use a folder on your computer from a cloud session". That section read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The page lists the app versions it needs.
- **Find on page:** "Claude can reach files outside it"

### H. How to organize a repository for Claude

#### H1. The first-party pieces of a Claude-ready repository
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 365d | about: claude-code, claude-md, skills, hooks
- **What it says:** Pulling the sources together, these are the files and folders Anthropic's material puts in a repository for Claude:
  - `CLAUDE.md` at the root (commands, gotchas, decisions); optional `CLAUDE.md` files in subfolders for local conventions; CLAUDE.local.md gitignored for personal notes (A3 to A5).
  - `.claude/settings.json` (committed: deny rules, hooks), `.claude/settings.local.json` (yours), `.claude/rules/` (path-scoped rules), `.claude/skills/<name>/SKILL.md`, `.claude/agents/<name>.md`, `.claude/launch.json` (Desktop preview servers), `.mcp.json` (project MCP servers), `.worktreeinclude`.
  - A test suite and build that each run with one command and exit non-zero on failure (C2).
  - Planning files committed next to the code: the SDLC playbook's advice is to commit intent.md, spec.md and the approved plan.md (B3), and its sample insurer `CLAUDE.md` keeps them for each change in an `intent/` folder (sample, not a stated rule); the best-practices page uses a SPEC.md written after an interview.
  - Optionally a REVIEW.md for review rules (D4).
  - The best-practices page's test for any line: could Claude find it by reading the code, and would it go and look? If both yes, leave it out.
- **Source:** Assembled from the pages cited in A3 to A7, B3, C2, D4 and G1, all read 9 November 2026.
- **Kind:** Anthropic docs; Academy course lessons (assembly is the helper's)
- **Current?** Current. **28 December 2026:** The pieces are the same. Anthropic's December post adds a list of code owners for the files that decide what passes (B7).
- **Find on page:** "add a .worktreeinclude file to your project root"
- **Bears on:** A starting layout for a new project; most of it is optional until a need appears (helper's inference).

#### H2. One source of truth per artifact
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: live | checked: 2026-12-28 | shelf: 365d | about: claude-code, coding-agents, business
- **What it says:** When work items, requirements or designs also live in another tool (an issue tracker, Figma), the SDLC playbook says to name one system the source of truth for each artifact and have the others hold a copy or a link: the repo's Markdown files as the record, or the other tool as the record with Markdown as working copies (Claude reads the record at the start and writes back through MCP), or at minimum a link both ways (record ID in the file, commit in the record).
- **Source:** The AI-native SDLC playbook, "Claude Code plan mode as the default starting point", "Legacy systems and the source of truth", https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode (live, undated), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** The lesson still says this.
- **Find on page:** "one system should be named the source of truth"
- **Bears on:** A project whose tasks live both in a separate to-do or issue tool and in the repo needs one of the two named as the real list (helper's inference).

#### H3. What startups learned: structure before autonomy, fix the principle not the example, build checks first, delete the old path
- **Track:** status: current | by: Anthropic (Michael Segner), quoting startups | from: anthropic | published: 2026-08-20 | checked: 2026-12-28 | shelf: 365d | about: startups, claude-code, coding-agents
- **What it says:** The August 2026 startup guide is mostly an organizational playbook. Its setup points: a root `CLAUDE.md` for non-negotiables (architecture rules, security boundaries, invariants) and subfolder files for local conventions; connect tools by MCP or CLI; plan mode for non-trivial rewrites; loops with clear stop conditions; hooks as hard gates (block a write that fails lint, require passing tests before commit, strip secrets); `/goal` for long tasks; worktrees to build a new version beside the old and merge only when it wins. Mistakes from founders: full autonomy without structure (one team's agent shipped plausible code that drifted from the architecture until they wrote down their invariants, 567 lines of guidance); overfitting (patching specific cases piled up; their rule became to fix the principle, not the example); changes not checked by evals; assuming agents are deterministic; and leaving legacy code behind (a rebuild isn't finished until the old path is removed). One team's view: slightly outdated context files are acceptable if the agent can verify and correct them.
- **Source:** The Claude Code guide for startups, https://claude.com/resources/articles/claude-code-guide-for-startups, 20 August 2026, by Michael Segner (fetch-tool summary), read 9 November 2026.
- **Kind:** Anthropic article (with customer anecdotes)
- **Current?** August 2026. It calls Code Review a research preview, since superseded (D4). **28 December 2026:** The guide still says all four. They are customers' own accounts, published by Anthropic, with no measurements.
- **Find on page:** "fix the principle, not the example"; "It's done when the old path is gone"
- **Bears on:** The 567-line figure is one company's anecdote, not a recommendation; it sits against the 200-line guidance (see "Where sources disagree").

#### H4. To move a project to a new language or framework, build the judge first, then fix the instructions instead of the code
- **Track:** status: current | by: Anthropic (including Jonah Ezekiel and Lexie Tonelli) | from: anthropic | published: 2026-09-23 | checked: 2026-12-28 | shelf: 365d | about: claude-code, coding-agents, evals, multi-agent
- **What it says:** Start with something that can compare old and new and says pass or fail without a person, and prove it fails on code you broke on purpose. No test suite? One developer had Claude run seven real situations through both versions and compare. Try the whole process on a small part, throw that code away if need be, and use it to guess the cost, which will be a minimum. When the same mistake comes back, correct the rulebook and redo the batch instead of patching each file. Agree beforehand how closely people will check which parts.
- **Source:** How Anthropic runs large-scale code migrations with Claude Code, https://claude.com/resources/articles/ai-code-migration, 16 July 2026. How to prepare for AI-driven code modernization projects, https://claude.com/resources/articles/how-to-prepare-for-ai-driven-code-modernization-projects, 23 September 2026. Both read in full.
- **Kind:** reported. Anthropic on two of its own staff's projects and on customer work; no comparison with other methods.
- **Current?** Yes. The models used have been replaced since, but the method doesn't depend on them. Adds to H3.
- **Find on page:** "a judge that doesn't catch breakage isn't a judge"; "You should modify the workflow, not each change"

#### H5. In a very large repository, start Claude in the part you are working on, and give that folder its own settings file, because settings don't carry down from the top folder
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, claude-md, context, permissions
- **What it says:** Claude loads the CLAUDE.md files of the folder you start in and of every folder above it; others load when it reaches them. So keep the top file to what applies everywhere and put each area's conventions, test and lint commands in its own. But `.claude/settings.json` isn't inherited that way: rules shared in the top folder's copy don't apply when you start lower down (your personal `settings.local.json` there usually does). Starting low also limits Claude to that folder until you add others with `--add-dir` or `additionalDirectories`. For work across several areas, start at the top. `claudeMdExcludes` skips instruction files of parts you never touch.
- **Source:** Set up Claude Code in a monorepo or large codebase, https://code.claude.com/docs/en/large-codebases, "Choose where to start Claude", "Layer CLAUDE.md files by directory". How Claude Code works in large codebases, https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start, 14 May 2026. Both read in full.
- **Kind:** documented. Anthropic on its own product; the article adds what it saw at customers, with no measurements.
- **Current?** Yes. F6 says to start in the top folder; see "Where sources disagree". Keeping these files short and current is in Files, memory and organization A9, and a list of folders is in D2 there.
- **Find on page:** "aren't inherited from parent directories the way CLAUDE.md files are"; "Initializing in subdirectories, not at the repo root"

#### H6. To stop Claude reading a huge codebase blindly, add a code-intelligence plugin and block generated files; a plain grep in the shell still shows the blocked files
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, search, context, permissions
- **What it says:** Claude finds things by searching text and opening files, with no prebuilt index, so a vague search over a very large codebase can fill its context before work starts. A code-intelligence plugin, plus the language server program it needs on each computer, lets it jump to the exact function instead. Claude's own searches already skip what git ignores. For generated or copied-in code that is checked in, commit `Read` deny rules, but a shell command such as `grep -r` over a folder that holds those files still prints them. If your organization already has a code search index, the docs suggest connecting it as an MCP tool.
- **Source:** Set up Claude Code in a monorepo or large codebase, https://code.claude.com/docs/en/large-codebases, "Reduce what Claude reads", "Centralize conventions when layering stops scaling". How Claude Code works in large codebases, https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start, "How Claude Code navigates large codebases". Both read in full.
- **Kind:** documented. Anthropic on its own product; no comparison with an indexed tool is given.
- **Current?** Yes. Adds to A7. Why Claude Code has no index is in Files, memory and organization D2.
- **Find on page:** "doesn't require a codebase index to be built"; "includes them in its output"

#### H7. For a big change, have a read-only helper map the area into a file first, and give each worktree only the folders it needs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, subagents, context, multi-agent
- **What it says:** Anthropic says some teams send a read-only subagent to study one part of the system and write its findings to a file, then let the main session do the editing, so the exploring doesn't fill its context. For a change that crosses several packages, the docs say to give one session the whole change and to plan first, because the plan file is put back after each compaction. For parallel worktrees, `worktree.sparsePaths` checks out only the folders you list (include `.claude`), and `symlinkDirectories` shares large ones such as `node_modules`.
- **Source:** How Claude Code works in large codebases, https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start, on subagents. Set up Claude Code in a monorepo or large codebase, https://code.claude.com/docs/en/large-codebases, "Check out only the directories you need", "Scope and plan changes that span packages". Both read in full.
- **Kind:** documented. Anthropic on its own product; the helper pattern is what it saw some teams do, not a measured result.
- **Current?** Yes. Adds to G1 and G2.
- **Find on page:** "map a subsystem and write findings to a file"; "so worktrees start faster and use less space"

#### H8. One lab keeps its instructions for Claude in a separate repository, so they apply to every branch of a 700,000-line program
- **Track:** status: current | by: Anthropic, on Brendan MacLean (MacCoss Lab, University of Washington) | from: anthropic | published: 2026-04-28 | checked: 2026-12-28 | shelf: 365d | about: claude-code, claude-md, skills, context
- **What it says:** MacLean is the main developer of Skyline, protein analysis software in development since 2008. He introduced Claude as he would a new developer: a small project first, then writing down what it had needed. CLAUDE.md covers setup and points to the documentation; the expertise is in skills, which refer to central documents instead of copying them. His debugging skill makes Claude look for the root cause before trying a fix. He keeps all this apart from the code because it changes at a different pace. The article says he finished, in two weeks, a feature left unfinished after a year-long effort.
- **Source:** Onboarding Claude Code like a new developer, https://claude.com/resources/articles/onboarding-claude-code-like-a-new-developer-lessons-from-17-years-of-development. Read in full.
- **Kind:** reported. One developer's account, published by Anthropic; he is one of its Developer Ambassadors, and nothing was measured against a comparison.
- **Current?** The method depends on no model. The article says keeping the instructions in the code's own repository is also fine, and that is what the other guides here assume (H1).
- **Find on page:** "because it grows at a different speed than the code"; "reference do not embed"

### I. Claude on GitHub and GitLab: workflows you run and services Anthropic runs

#### I1. /install-github-app sets up Claude in GitHub Actions; it answers @claude mentions, or runs on any event if the workflow holds a prompt
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, agents
- **What it says:** The Action (`anthropics/claude-code-action@v1`) runs Claude Code, normally on GitHub's computers, when something happens in your repository. The command works for github.com repositories you administer: it has you install the Claude GitHub App, saves an API key or a subscription token as a secret, and prepares a pull request with the workflow files, which you create and merge. With no `prompt`, Claude waits for `@claude`; with one, it runs on whatever event you choose, including a schedule. When answering a mention it doesn't open pull requests itself by default; it gives you a link to create one. You pay in Actions minutes and tokens, so set `--max-turns` and a time limit. For a whole organization, Anthropic advises a service-account key or sign-in with no stored key, not one person's token.
- **Source:** Claude Code GitHub Actions, https://code.claude.com/docs/en/github-actions, "Setup", "Interactive and automation modes", "Manage costs". claude-code-action, Security, https://raw.githubusercontent.com/anthropics/claude-code-action/main/docs/security.md, "Pull Request Creation". Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Live pages. GitHub turns off schedules in public repositories after 60 days without activity.
- **Find on page:** "Claude waits for the trigger phrase"; "disables the schedule in public repositories after 60 days"; "Claude does not create pull requests automatically"

#### I2. The Claude GitHub App asks for far more access than the Action uses, and you can't accept only part of it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, security
- **What it says:** One app serves the Action, Code Review and auto-fix, so installing it grants everything on its list, including write access to code, workflow files, repository hooks and repository creation. The Action relies on three: contents, issues and pull requests. If you need to grant only those, make your own GitHub App with them. Code Review and auto-fix on the web still need the official one.
- **Source:** Claude Code GitHub Actions, https://code.claude.com/docs/en/github-actions, "GitHub App permissions". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The list can grow before the features that use it; GitHub then asks the owner to approve. The Action's own security file gives a shorter list with less access; see "Where sources disagree".
- **Find on page:** "GitHub doesn't let you accept a subset"; "Repository creation"

#### I3. By default only people with write access can set off the Action; opening it to others is where the danger lies, and their text reaches Claude either way
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, prompt-injection, permissions
- **What it says:** Two settings loosen the check. `allowed_non_write_users` is called a significant security risk, meant for narrow jobs such as labelling issues, with the job's own short-lived `GITHUB_TOKEN` and never a personal access token. `allowed_bots: '*'` on a public repository can let any GitHub App that is able to open an issue or comment run Claude with its own prompt. Even without them, Claude reads an outsider's issue once a maintainer labels or assigns it, so read it first. The Action runs in auto mode by default (not when either setting is used), which its security file calls a review, not a boundary. For a strict list of what Claude may run, set `--permission-mode` to `acceptEdits` or `default`.
- **Source:** claude-code-action, Security, https://raw.githubusercontent.com/anthropics/claude-code-action/main/docs/security.md, "Access Control", "Prompt Injection Risks". Read in full. The exception to auto mode is also in usage.md in the same folder, "When auto mode doesn't apply".
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The file is on the main branch and changes with the Action.
- **Find on page:** "external parties — including GitHub Apps created by anyone"; "This is a significant security risk"; "Auto mode is a review, not a boundary"

#### I4. The Action now skips pull requests from forks, and the skipped step still succeeds, so a required check can pass with no review
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, coding-agents, oversight
- **What it says:** A fork is someone else's copy of your repository. `allow_fork_prs` used to be on by default and is now off, including for workflows that follow `@v1`. A skipped run logs a warning and passes, so a required check that does nothing but run the Action goes green. If you turn forks on, a mention can make Claude push to a branch named `pr-N` in your own repository that holds the stranger's commits. Keep `pr-*` away from any automation that has secrets, and never deploy from it. To test a fork's code, use a separate `pull_request` workflow with read-only access and no secrets, approve each outsider's run yourself, and let Claude read the result.
- **Source:** claude-code-action, Security, https://raw.githubusercontent.com/anthropics/claude-code-action/main/docs/security.md, "Pull requests from forks", "Running code from pull requests". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The file doesn't date the change. The main docs page doesn't mention it.
- **Find on page:** "used to default to true"; "passes without a review"; "Don't deploy or release from"

#### I5. In workflows triggered by pull_request_target or workflow_run, never check out the pull request's code into the main folder before Claude runs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, permissions
- **What it says:** Both triggers run with your repository's secrets, so a stranger's code in the working folder is dangerous. Check out your own branch (the default), and if Claude needs the pull request's files, put them in a subfolder and pass it with `--add-dir`. On pull requests from people without write access, the Action also takes `CLAUDE.md`, `.claude/`, `.mcp.json` and similar files from your default branch, and refuses common commands that run project code. That refusal is a list, not a sandbox: your own rule such as `Bash(./scripts/test.sh)` still works, most of the other files stay the contributor's, and it doesn't cover `workflow_run`. The lower-level `claude-code-base-action` has none of these protections.
- **Source:** claude-code-action, Security, https://raw.githubusercontent.com/anthropics/claude-code-action/main/docs/security.md, "Using this action with pull_request_target or workflow_run", "Running code from pull requests". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The Action's own current security file.
- **Find on page:** "Do not check out an untrusted ref into the workspace root"; "This is a list of common commands, not a sandbox"

#### I6. On GitLab, Claude runs as one job in your pipeline; the version is a beta that GitLab maintains, and @claude mentions need a listener you set up
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, security
- **What it says:** You add a job to `.gitlab-ci.yml` and store the API key as a masked variable. The job runs `claude -p` on your runners and sends changes as merge requests under your usual approvals. Out of the box it starts by hand or on merge request events; to answer `@claude` in a comment, something of yours has to catch the comment and start the pipeline. Anthropic advises limiting the job's permissions and network access, setting `--max-turns` and a time limit, and reviewing its merge requests like anyone's. The sample job allows every shell command, so narrow that before outside text can start it (the last point is the helper's).
- **Source:** Claude Code GitLab CI/CD, https://code.claude.com/docs/en/gitlab-ci-cd. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta.
- **Find on page:** "This integration is maintained by GitLab"; "Limit job permissions and network egress"

#### I7. The hosted Code Review bills your organization per token on top of the plan, starts at a review on every push, and has no spending limit until you set one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, pricing, limits, coding-agents
- **What it says:** It is for Team and Enterprise plans with code on GitHub, and isn't available with zero data retention, the HIPAA setup or your own encryption keys. Several agents read the change and the code around it, check their findings and post them as comments; they don't build or run the code. There is no flat price: cost grows with the level (Quick, Standard or Deep), the size of the change and the number of reviews. A repository you add normally starts at a review after every push, the setting that runs the most. The docs suggest setting a monthly limit, then a pilot on a few repositories with one review per pull request or only on request, and reading the average cost there.
- **Source:** Code Review, https://code.claude.com/docs/en/code-review; Set up Code Review, https://code.claude.com/docs/en/code-review-setup; Code Review costs and usage, https://code.claude.com/docs/en/code-review-costs. All read in full.
- **Kind:** documented. Anthropic on its own product. The pages give no typical price.
- **Current?** Yes. Adds cost to D4. The commands you run yourself, on any plan, are in D2 and D9.
- **Find on page:** "has no flat per-review price"; "has no monthly spend limit of its own"; "without building or running your code"

#### I8. Making Code Review a required check doesn't block bad changes: its result counts as a pass even when it finds serious bugs
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, oversight
- **What it says:** The check ends as neutral or skipped, and GitHub counts both as passing. To hold a merge on its findings, use a Claude Approvals policy (D8), require every comment thread to be resolved, or have your own script read the count of Important findings and fail. Automatic reviews skip drafts and forks; someone with write access has to comment `@claude review`, on a fork each time. If the repository also runs the GitHub Action with its usual trigger, that comment starts the Action too, so give the Action a different phrase.
- **Source:** Read and request reviews on a pull request, https://code.claude.com/docs/en/code-review-pull-requests, "Check run output", "Read the result from a script", "Review drafts and pull requests from forks". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Explains D4's point that it never blocks. The Action has a similar trap (I4).
- **Find on page:** "GitHub counts both as passing for a required check"; "Automatic reviews skip both of these"

#### I9. Three things can watch a pull request and fix it: PR Steward for an organization, auto-fix from the cloud, and /steward from your own session
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, pricing, coding-agents
- **What it says:** PR Steward (public beta, Team and Enterprise) runs without anyone's session, acts as the Claude GitHub App and bills the organization per token, with no spending limit of its own until an Owner sets one. Set to On, it starts on new pull requests and pushes commits and replies without asking first; it skips drafts, forks and authors without write access. It tries failing checks caused by code the pull request touches, merge conflicts and small requests from people. Auto-fix and `/steward` (D6) act as you, on your usage. Auto-fix can't react to merge conflicts by itself, and its replies can set off any automation that listens for comments, so the docs suggest considering turning it off where a comment can deploy something. To stop PR Steward, comment `@claude stop`.
- **Source:** PR Steward, https://code.claude.com/docs/en/pr-steward; read in full. Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web, "Auto-fix pull requests"; that section read.
- **Kind:** documented. Anthropic on its own product. No figures for how often its fixes are right.
- **Current?** Yes. The setup page advises starting in Manual, where it works only when someone comments `@claude steward`.
- **Find on page:** "pushes commits and replies to comments without asking first"; "act as you and count against your own usage"; "auto-fix can't react to conflicts on its own"

#### I10. PR Steward can't approve a change, but only GitHub's branch rules reliably stop it from merging or force-pushing
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, security, permissions, oversight
- **What it says:** Anthropic's service refuses its requests to approve, to change branch protection, to delete branches or to push tags. Merging, auto-merge and force-pushing are not refused there. Two checks stand in the way, deny rules that match a command's text and auto mode's judgment, and the docs say a command written another way can pass both. It can also push to any other branch GitHub lets the app push to, and dismiss reviews unless a rule limits that. So before turning it on, require an approval by branch rule, ask for a new one after each push, and keep the Claude app off the list of those who may bypass the rule.
- **Source:** What PR Steward can access, https://code.claude.com/docs/en/pr-steward-security; read in full. Set up PR Steward, https://code.claude.com/docs/en/pr-steward-setup, "Require reviews with branch rules"; that section read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, for sessions on Anthropic's computers; a self-hosted setup has different limits.
- **Find on page:** "a command that's written another way can pass both"; "dismiss stale approvals when new commits are pushed"

#### I11. An Anthropic engineer uses Claude as first responder when the company's build system fails: fixed rules raise alerts, Claude investigates, and a lessons file grows after each incident
- **Track:** status: current | by: Anthropic (Sachin Malhotra) | from: anthropic | published: 2026-08-18 | checked: 2026-12-28 | shelf: 365d | about: agents, coding-agents, harness, memory
- **What it says:** Claude Tag, in the team's Slack channel with its own account and access to the monitoring tools, has done this for several months. Its instructions live as files in a repository: criteria for when to wake someone, an investigation skill with notes for each type of bug, and a `lessons.md` it adds to after each incident and reads before the next. The author reports a median of 14 minutes from an incident opening to its first analysis, says it isn't always right the first time, and says people steer it. When it offers a fix, it is most often a pull request that the person on call reviews and merges; a separate agent, using his permissions, turns new features up or down. The published starter kit gives a read-only version.
- **Source:** How Claude Tag serves as Anthropic's first responder for CI/CD failures, https://claude.com/resources/articles/ai-ci-cd-on-call. Read in full.
- **Kind:** reported. One Anthropic engineer on his own system and his employer's product; no accuracy rate and no comparison with people's response times.
- **Current?** Yes. It needs a Team or Enterprise plan. What Claude Tag is and costs is in The Claude app - surfaces, models and settings A9 and A23.
- **Find on page:** "a median of 14 minutes after an incident opens"; "doesn't always get it right the first time"

#### I12. When it launched Code Review in March 2026, Anthropic put it at $15 to $25 a review, and said it raised the share of its own pull requests with substantive comments from 16% to 54%
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-03-09 | checked: 2026-12-28 | shelf: 120d | about: claude-code, coding-agents, pricing, oversight | see: I7
- **What it says:** On Anthropic's own code, 84% of large changes (over 1,000 lines) got findings, 7.5 on average; for small ones (under 50 lines) it was 31%, and 0.5 on average. Engineers marked under 1% of findings as wrong. An average review took about 20 minutes. The price was a general average that grows with a change's size and complexity, and it is per review, so reviewing after every push multiplies it.
- **Source:** Bringing Code Review to Claude Code, https://claude.com/resources/articles/code-review, "Managing the review bottleneck", "Code Review in action" and "Cost and control". Read in full.
- **Kind:** measured. Anthropic testing its own product on its own code, with no method given. Not being marked wrong isn't the same as being checked and right, and missed bugs aren't counted.
- **Current?** The product still exists, but the numbers date from March, before today's models and review levels. Current docs give no typical price and tell you to measure your own (I7).
- **Find on page:** "84% get findings, averaging 7.5 issues"; "Before, 16% of PRs got substantive review comments"; "generally average $15–25"

#### I13. To have Claude react when a live system misbehaves, let a plain script decide when to wake it, and expect false alarms from chance alone
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: agents, monitoring, claude-code, oversight
- **What it says:** In the course's design no AI does the watching: a tested script compares each hourly reading with the last 30 days. One standard deviation (the usual spread) above average is only logged. Two starts Claude with read-only tools to diagnose. Three lets it trigger a repair procedure approved in advance or propose a change for review. Even for a steady measure whose readings follow a bell curve, chance alone gives about four readings a day above the first line, 16 a month above the second and one a month above the third. That is why even the top level can only take those two routes.
- **Source:** Closing the loop on metrics, https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics, "What a control band is" and "How to execute it". Read in full.
- **Kind:** opinion. An Anthropic course proposing a design, with an invented insurer as the example and no results from using it. The false-alarm figures are standard statistics.
- **Current?** Yes. A real system that follows the same principle, with fixed rules raising the alert, is in I11.
- **Find on page:** "chance alone puts about four a day"; "detection stays entirely deterministic"

#### I14. To undo something PR Steward pushed, stop it first, then revert, or it can make the same fix again
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, agents, coding-agents, instructions
- **What it says:** When there is more than one way to fix something, PR Steward picks one itself. By default it re-runs a flaky check once, makes small requested changes, and only replies to requests about design unless the reviewer says what to change. Its commits are authored by Claude, and the comment after each push names what to revert. Start a comment with `@claude` to steer it on one pull request that you opened. A file at `.claude/skills/steward/SKILL.md` on the default branch sets rules for the whole repository, and wins over your personal settings.
- **Source:** Work with PR Steward on a pull request, https://code.claude.com/docs/en/pr-steward-pull-requests. Read in full.
- **Kind:** documented. Anthropic on its own product. The page says the defaults are instructions to Claude, so they describe what it aims to do.
- **Current?** Yes, in public beta. What it is and costs is in I9, and what it can reach in I10.
- **Find on page:** "Picks one itself"; "PR Steward can make the same fix again"; "they describe what PR Steward aims to do"

#### I15. To work with GitHub from your own computer, Claude needs only Git and the GitHub command-line tool; the Claude GitHub App is for cloud work
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, permissions
- **What it says:** In a local session Claude commits, pushes and opens pull requests with the `git` and `gh` already signed in on your machine. Cloud sessions on private repositories, auto-fix, projects and GitHub Actions need the Claude GitHub App, which you can limit to chosen repositories. `/web-setup` is the other way in, but hands over a token that reaches every repository you can (G17).
- **Source:** Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web, "GitHub authentication options"; Desktop application, https://code.claude.com/docs/en/desktop, "Monitor pull request status". Read in the GitHub parts, 1 January 2027.
- **Kind:** documented for what each route does. That a person working alone needs only the first is this library's reading.
- **Current?** Yes. The App's wide permissions are in I2.
- **Find on page:** "GitHub authentication options"

#### I16. The GitHub connector in chat only reads files from one branch: no history, pull requests or issues, and no edits
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-app, connectors, privacy
- **What it says:** On every plan, including Free, you can add a repository to a chat, or chosen files to a project. Claude gets file names and contents only. A project's copy updates when you click "Sync now". Only a project you haven't shared can hold GitHub files. To change code, Anthropic points you to Claude Code.
- **Source:** GitHub integration, https://claude.com/docs/connectors/github ; Use the GitHub integration, https://support.claude.com/en/articles/10167454-use-the-github-integration. Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes: the help article was updated on 1 December 2026, and the connector guide says the same.
- **Find on page:** "see commit history, pull requests, or issues"; "We do not retrieve commit history"

#### I17. On a free GitHub account, a private repository gets no branch protection and no GitHub Pages site
- **Track:** status: current | by: GitHub | from: outside | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, security, permissions
- **What it says:** Protected branches, rulesets and Pages work only in public repositories on GitHub Free; private ones need Pro or higher. Verified students aged 13 and up can get Pro free through GitHub Education. A Pages site published from a private repository is still public. So advice to protect the main branch from agents can't be followed on a free private repository.
- **Source:** https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches ; https://docs.github.com/en/get-started/learning-about-github/githubs-plans ; https://education.github.com/pack. Relevant parts read.
- **Kind:** documented. GitHub on its own service.
- **Current?** Yes. It limits the advice in G6 and I10.
- **Find on page:** "Protected branches are available in public repositories"; "Free GitHub Pro while you are a student"

#### I18. A cloud session can't delete a branch or push a tag on GitHub, but it can push to main unless GitHub stops it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, security, permissions
- **What it says:** In Anthropic's cloud, GitHub credentials stay outside the machine Claude works on, and a go-between adds them. It refuses branch deletions and pushes of anything but a branch. It doesn't limit which branch gets pushed to; that takes branch protection on GitHub.
- **Source:** Configure cloud environments, https://code.claude.com/docs/en/cloud-environments, "GitHub proxy". That section read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. On a free private repository that protection isn't available (I17).
- **Find on page:** "limit which branches a push can update"

#### I19. GitHub refuses files over 100 MB, so keep video out of a repository an agent commits to
- **Track:** status: current | by: GitHub | from: outside | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code
- **What it says:** Git warns above 50 MiB and GitHub blocks files above 100 MiB. GitHub recommends keeping a repository under 1 GB. Its add-on for large files, Git LFS, doesn't work with GitHub Pages.
- **Source:** https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github ; https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage. Read in full.
- **Kind:** documented. GitHub on its own limits. Keeping video out is this library's advice.
- **Current?** Yes: GitHub's live pages gave these limits on 1 January 2027.
- **Find on page:** "GitHub blocks files larger than 100 MiB"; "Git LFS cannot be used with GitHub Pages"

#### I20. Deleting a file doesn't take it off GitHub: old versions stay in the history, so check what an agent commits before it is pushed
- **Track:** status: current | by: GitHub | from: outside | published: live | checked: 2027-01-01 | shelf: 365d | about: claude-code, privacy, security
- **What it says:** Removing something from history takes a special tool and a forced push. Even then, old versions can still be reached through their ID, pull requests and other people's copies, until GitHub Support helps. If a password or key leaked, cancel it first.
- **Source:** Removing sensitive data from a repository, https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository. Main sections read.
- **Kind:** documented. GitHub on its own service.
- **Current?** Yes: GitHub's live page still gives this procedure and the same warning about old copies.
- **Find on page:** "reachable to users who know the commit SHA"

#### I21. GitHub sells its own Claude coding agent, billed through Copilot, not your Claude plan
- **Track:** status: current | by: GitHub | from: outside | published: live | checked: 2027-01-01 | shelf: 30d | about: coding-agents, pricing
- **What it says:** On paid Copilot plans you can give Claude an issue or a prompt on github.com, in GitHub's phone app or in VS Code, and it opens a pull request. It is in public preview, is built on Anthropic's Agent SDK, uses Copilot credits and Actions minutes, and must be switched on in settings.
- **Source:** Third-party coding agents, https://docs.github.com/en/copilot/concepts/agents/anthropic-claude. Read in full.
- **Kind:** documented. GitHub on its own product.
- **Current?** Yes, in preview. Plans and models change often.
- **Find on page:** "Available for all paid Copilot plans"

## Changes since the 31 October research

Written on 9 November 2026 and kept as a record; "today" below means that day.

- **Fable 5.2 (9 November 2026).** Anthropic released Claude Fable 5.2 today, available on all platforms, with medium as its default effort in Claude Code and fast mode available there (E5). The Claude Code best-practices and model-config pages read today still name Fable 5.1, so the docs lag the launch. `Current models.md` will need updating for this.
- **Code Review is generally available** (15 October 2026, before the 31 October research but not covered by it). The July and August 2026 articles still call it a research preview (C3, H3).
- **Nothing else contradicting the 31 October files was found.** The best-practices page's "What you can stop doing" table, the advice to `/clear` after two failed corrections and the CLAUDE.md test read the same as quoted on 31 October. This file adds coding-specific material the earlier files did not cover (the Academy Claude Code courses, the SDLC playbook, worktrees, cloud sessions, Remote Control, `/goal`, output styles, checkpoints, the usage research and the code-review post).

## Where sources disagree

- **Is "explore, plan, code, commit" still the frame?** Claude Code 101 calls it the one thing to take away, and the SDLC playbook makes plan mode the default start. The best-practices page no longer presents that loop; it opens by saying a first plain prompt in a fresh session usually does the right thing, and frames the work as telling Claude what it can't see, giving it a check, and enforcing hard rules. In the helper's reading they don't contradict each other, since plan mode is still documented as the way to review changes before they touch disk (helper's inference). Anthropic's December post goes further and puts the weight on setup and checks for long runs. (B1, B7)
- **Test runs in a subagent.** The Academy subagents course says test-runner subagents hide the details you need and "performed worst among all configurations". The best-practices page lists keeping a full test run out of the main conversation as a good reason for a subagent, the costs page says to delegate running tests to subagents, and the SDLC playbook recommends a verifier subagent that runs the app and reports. A way to read them together (helper's inference): a final fresh-context verifier that reports is fine; a subagent that runs tests during debugging and returns only "tests failed" is not. (G2)
- **When to write CLAUDE.md.** Claude Code 101 says start a new project without one and add it once you see what you keep correcting; the SDLC playbook says run `/init` first and cut it down; the best-practices page says only that `/init` generates a starting version and the remaining work is mostly removing lines. Length: "under a page" (SDLC), under 200 lines (memory page), and one startup's 567 lines of invariants (anecdote). (A3, H3)
- **Architecture in CLAUDE.md.** The best-practices page lists describing architecture as advice to stop following; the SDLC playbook's sample `CLAUDE.md` has an "Architecture" section. Its lines are facts the code doesn't show (only one service may call the old system; that system's rate limit), which fits the best-practices test. Anthropic's December post also says to take out descriptions of the code and the stack, while the memory page still lists project architecture among the things a `CLAUDE.md` is for, and the beginner course still shows a stack line. (A3, A9) The broader folder-map disagreement is in `Files, memory and organization.md`, "Where sources disagree".
- **Which folder should you start Claude in?** Anthropic's December post says the top folder, because deny rules saved in the project's settings don't apply if you start lower. Its article on large codebases says to start in the subfolder you are working on, to keep context small. The docs explain both: instruction files are picked up from the folders above, settings files aren't. For an ordinary project, start at the top; in a very large one, start low and copy the rules into that folder's own settings (the last sentence is the helper's reading). (F6, H5)
- **How much access does the Claude GitHub App ask for?** The docs list Actions and Checks as read and write and include repository creation. The Action's own security file lists both as read only and leaves out repository creation. Read GitHub's own list before you accept it (the helper's advice). (I2)
- **Does the local /code-review read REVIEW.md?** Anthropic's 24 November post says no. The docs say yes from version 2.1.333, and the 16 December post agrees. Go with the docs. (D10)
- **What does /security-review look at?** The August 2025 launch post says it searches your codebase. Today's docs say it reviews only the changes on your branch. Go with the docs, and use the Claude Security plugin for a whole project. (D12, F4)

Settled since 9 November, when these pages still disagreed (checked 28 December 2026):

- **Which model for routine coding.** The costs page used to say Sonnet. It now says to start with Opus for most coding and switch to Sonnet for lighter, well-scoped tasks, as the other pages do. (E8)
- **What ultracode does.** The effort tutorial now agrees with the docs: it is a setting that has Claude organize many helpers, not an effort level, and it runs at whatever level the session is on. Starting with `--effort ultracode` also sets xhigh.
- **AGENTS.md.** The memory page now agrees that Claude Code reads it when there is no `CLAUDE.md` or CLAUDE.local.md. (A5)
- **What auto mode allows when pushing.** The lesson now agrees with the docs: any branch of the repository, the default one included, except others named like a deploy target. Protecting `main` therefore still needs a rule of your own. (F1)
- **Default effort level.** The tutorial's text no longer names a level. The docs say medium for the current Opus, Sonnet, Haiku and Fable models. (E4)
- **Starting permission mode.** The lesson and the docs both say auto for terminal sessions you type into. Scripts run with `claude -p` start in Manual. (F1)

## What first-party sources don't cover

- **iOS and Swift workflows in Claude Code.** **28 December 2026:** Running an app in the simulator is now documented (C12). Swift tests and organizing an Xcode project are still not. As written in November: beyond the February 2026 Xcode news post (Previews over MCP), no Anthropic page found on running an iOS simulator, Xcode builds or Swift tests from Claude Code, or on organizing an Xcode project for Claude. The common-workflows page uses a `.swift` file name in one example only. Searches: "Claude Xcode Swift iOS app Claude Agent SDK Xcode" (Anthropic domains); Academy search "build an app with Claude Code beginner project setup tests git".
- **README and docs-folder conventions.** No first-party page says what a README or a `docs/` folder should contain for Claude, or how it should relate to `CLAUDE.md`, beyond importing docs with `@` and keeping planning files (SPEC.md, `intent/`) in the repo. Searches: Academy "build an app with Claude Code beginner project setup tests git"; "Claude Code best practices blog 2026" on claude.com.
- **Branching and commit habits for one person.** Nothing beyond using git alongside checkpoints, worktree branches, and cloud runs pushing to `claude/` branches. No guidance on commit frequency.
- **Learning to code with Claude Code.** Apart from the Learning and Explanatory output styles, nothing on how a learner should use Claude Code so they still build their own skill (no Academy course for it found in the code catalog).
- **What Claude's GitHub services cost and how often they are right.** No current typical price for a Code Review (only a figure from its launch in March 2026) and none for a PR Steward run, no share of real bugs they find or miss, and no number for the hourly cap on GitHub events. The docs tell you to run a pilot and read your own average. (I7, I9, I12, G10)
- **Outside tests of any of this.** Everything on GitHub, GitLab, dev containers and large codebases here comes from Anthropic describing its own product. No independent source was looked for in this round.
- **Remote Control tutorial text.** The Academy tutorial "Using Claude Code Remote Control" has only a title and a video; its content could not be read as text, so the docs page was used instead.

## Sources

- Claude Code 101 (course page), https://academy.claude.com/courses/claude-code-101. Live, undated, read 9 November 2026.
- Claude Code 101, "What is Claude Code?", https://academy.claude.com/courses/claude-code-101/what-is-claude-code. Live, undated, read 9 November 2026.
- Claude Code 101, "How Claude Code works", https://academy.claude.com/courses/claude-code-101/how-claude-code-works. Live, undated, read 9 November 2026.
- Claude Code 101, "Installing Claude Code", https://academy.claude.com/courses/claude-code-101/installing-claude-code. Live, undated, read 9 November 2026.
- Claude Code 101, "Your first prompt", https://academy.claude.com/courses/claude-code-101/your-first-prompt. Live, undated, read 9 November 2026.
- Claude Code 101, "The explore → plan → code → commit workflow", https://academy.claude.com/courses/claude-code-101/the-explore-plan-code-commit-workflow. Live, undated, read 9 November 2026.
- Claude Code 101, "Context management", https://academy.claude.com/courses/claude-code-101/context-management. Live, undated, read 9 November 2026.
- Claude Code 101, "Code review", https://academy.claude.com/courses/claude-code-101/code-review. Live, undated, read 9 November 2026.
- Claude Code 101, "The CLAUDE.md file", https://academy.claude.com/courses/claude-code-101/the-claude-md-file. Live, undated, read 9 November 2026.
- Claude Code 101, "Subagents", https://academy.claude.com/courses/claude-code-101/subagents. Live, undated, read 9 November 2026.
- Claude Code 101, "Skills", https://academy.claude.com/courses/claude-code-101/skills. Live, undated, read 9 November 2026.
- Claude Code 101, "MCP", https://academy.claude.com/courses/claude-code-101/mcp. Live, undated, read 9 November 2026.
- Claude Code 101, "Hooks", https://academy.claude.com/courses/claude-code-101/hooks. Live, undated, read 9 November 2026.
- Claude Code in action (course page), https://academy.claude.com/courses/claude-code-in-action. Live, undated, read 9 November 2026.
- Claude Code in action, "Steering long sessions", https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions. Live, undated, read 9 November 2026.
- Claude Code in action, "A CLAUDE.md that follows", https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows. Live, undated, read 9 November 2026.
- Claude Code in action, "Verification skills", https://academy.claude.com/courses/claude-code-in-action/verification-skills. Live, undated, read 9 November 2026.
- Claude Code in action, "Permission modes", https://academy.claude.com/courses/claude-code-in-action/permission-modes. Live, undated, read 9 November 2026.
- Claude Code in action, "Hooks", https://academy.claude.com/courses/claude-code-in-action/hooks. Live, undated, read 9 November 2026.
- Claude Code in action, "Scheduled tasks and headless", https://academy.claude.com/courses/claude-code-in-action/routines-and-headless. Live, undated, read 9 November 2026.
- Claude Code in action, "GitHub Actions and Code Review", https://academy.claude.com/courses/claude-code-in-action/github-actions-and-code-review. Live, undated, read 9 November 2026.
- Claude Code in action, "Trust it: Verifying unsupervised runs", https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs. Live, undated, read 9 November 2026.
- Claude Code in action, "Plugins", https://academy.claude.com/courses/claude-code-in-action/plugins. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook (course page), https://academy.claude.com/courses/ai-native-sdlc-playbook. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "What changes and where to start", https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Capture as intent.md", https://academy.claude.com/courses/ai-native-sdlc-playbook/capture-intent. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Requirements and design", https://academy.claude.com/courses/ai-native-sdlc-playbook/requirements-and-design. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Claude Code plan mode as the default starting point", https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "The CLAUDE.md", https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Skills as institutional knowledge", https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Parallel sessions and subagents", https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Give Claude a feedback loop", https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "AI in the PR review loop", https://academy.claude.com/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop. Live, undated, read 9 November 2026.
- The AI-native SDLC playbook, "Closing thoughts and resources", https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-thoughts-and-resources. Live, undated, read 9 November 2026.
- Introduction to subagents (course page), https://academy.claude.com/courses/introduction-to-subagents. Live, undated, read 9 November 2026.
- Introduction to subagents, "Designing effective subagents", https://academy.claude.com/courses/introduction-to-subagents/designing-effective-subagents. Live, undated, read 9 November 2026.
- Introduction to subagents, "Using subagents effectively", https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively. Live, undated, read 9 November 2026.
- Introduction to agent skills (course page), https://academy.claude.com/courses/introduction-to-agent-skills. Live, undated, read 9 November 2026.
- Introduction to agent skills, "Skills vs. other Claude Code features", https://academy.claude.com/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features. Live, undated, read 9 November 2026.
- Claude Platform 101, "Building with Claude Code", https://academy.claude.com/courses/claude-platform-101/building-with-claude-code. Live, undated, read 9 November 2026.
- Choosing the right effort level in Claude Code (tutorial), https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code. Live, undated, read 9 November 2026.
- Choose between a cloud session and Remote Control for a long task (tutorial), https://academy.claude.com/tutorials/cloud-session-or-remote-control. Live, undated, read 9 November 2026.
- Using Claude Code Remote Control (tutorial), https://academy.claude.com/tutorials/using-claude-code-remote-control. Live, undated; title and video only, no text, read 9 November 2026.
- Using Claude for prototypes and UX (tutorial), https://academy.claude.com/tutorials/using-claude-design-for-prototypes-and-ux. Live, undated, read 9 November 2026 (read for context; not cited in a finding).
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, undated, read 9 November 2026.
- Common workflows, https://code.claude.com/docs/en/common-workflows. Live doc, undated, read 9 November 2026.
- Overview, https://code.claude.com/docs/en/overview. Live doc, undated, read 9 November 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, undated, read 9 November 2026 (fetch-tool summary of a page over 100,000 characters).
- Choose a permission mode, https://code.claude.com/docs/en/permission-modes. Live doc, undated, read 9 November 2026 (first 100,000 of about 109,000 characters, fetch-tool summary).
- Extend Claude with skills, https://code.claude.com/docs/en/skills. Live doc, undated, read 9 November 2026 (first 100,000 of about 114,000 characters, fetch-tool summary; used only for the bundled-skills list).
- Checkpointing, https://code.claude.com/docs/en/checkpointing. Live doc, undated, read 9 November 2026.
- Run parallel sessions with worktrees, https://code.claude.com/docs/en/worktrees. Live doc, undated, read 9 November 2026.
- Use Claude Code in the cloud, https://code.claude.com/docs/en/claude-code-on-the-web. Live doc, undated, read 9 November 2026.
- Desktop application, https://code.claude.com/docs/en/desktop. Live doc, undated, read 9 November 2026 (first 100,000 of about 117,000 characters, fetch-tool summary).
- Continue local sessions from any device with Remote Control, https://code.claude.com/docs/en/remote-control. Live doc, undated, read 9 November 2026.
- Keep Claude working toward a goal, https://code.claude.com/docs/en/goal. Live doc, undated, read 9 November 2026.
- Manage costs effectively, https://code.claude.com/docs/en/costs. Live doc, undated, read 9 November 2026.
- Model configuration, https://code.claude.com/docs/en/model-config. Live doc, undated, read 9 November 2026 (first 100,000 of about 112,000 characters, fetch-tool summary).
- Output styles, https://code.claude.com/docs/en/output-styles. Live doc, undated, read 9 November 2026.
- The Claude Code guide for startups, https://claude.com/resources/articles/claude-code-guide-for-startups. 20 August 2026, read 9 November 2026.
- How Claude Code works in large codebases: best practices and where to start, https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start. 14 May 2026, read 9 November 2026 (re-read for new parts; nothing beyond `Files, memory and organization.md`, A9 and D2, was used).
- Building verification loops in Claude Code with skills, https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills. 22 July 2026, read 9 November 2026.
- How the Claude Code team does code review, https://claude.dev/blog/solving-code-review-at-anthropic/. 15 October 2026, read 9 November 2026.
- Claude Code in the cloud: a field guide to cloud sessions, https://claude.dev/blog/claude-code-in-the-cloud/. 6 October 2026, read 9 November 2026.
- Using Claude Code: Spending your effort, https://claude.dev/blog/spending-your-effort/. 25 September 2026, read 9 November 2026.
- Getting started with Claude Security (tutorial), https://academy.claude.com/tutorials/getting-started-with-claude-security. Live, undated, read 9 November 2026.
- Code Review is now generally available, https://claude.com/resources/articles/code-review-is-now-generally-available. 15 October 2026, read 9 November 2026.
- Claude Code blog category index, https://claude.com/blog/category/claude-code. Read 9 November 2026 (for post titles and dates).
- How Claude Code is used in practice, https://www.anthropic.com/research/claude-code-expertise. 16 June 2026, read 9 November 2026.
- Building a C compiler with a team of parallel Claudes, https://www.anthropic.com/engineering/building-c-compiler. 5 February 2026, read 9 November 2026.
- Apple's Xcode now supports the Claude Agent SDK, https://www.anthropic.com/news/apple-xcode-claude-agent-sdk. 3 February 2026, read 9 November 2026.
- Introducing Claude Fable 5.2 and Claude Mythos 5.2, https://www.anthropic.com/claude-fable-and-mythos-5-2. 9 November 2026, read 9 November 2026.
- How Anthropic teams use Claude Code, https://claude.com/resources/articles/how-anthropic-teams-use-claude-code. 24 July 2025, read 9 November 2026 (read for context; older than the current docs and not cited in a finding).
