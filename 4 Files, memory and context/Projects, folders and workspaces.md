# Projects, folders and workspaces

What "containers" Claude offers for ongoing work (claude.ai projects, Cowork projects, plain working folders, the new Claude Code projects, Claude Science projects, Claude Tag channels), what each one holds, how the levels of instructions stack, what memory carries between chats, and what Anthropic says about how many projects to make and how to keep them current. It matters because almost every project run with Claude (a history paper, a physics project, a class, a personal project, an app) starts with the same choice: where does the work live, and where do the standing rules and reference files go? Getting that choice right decides what Claude knows at the start of every chat, and what it silently doesn't.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

## In short
As of 2027-01-01.

- Make a project when you keep uploading the same files or explaining the same rules. Give each class, paper or app its own, not one for everything. (B2, H1)
- When you create one, look for the Project coordinator switch. On, Claude splits the work into parallel threads and reports back in one conversation. Off, you get a classic project, where you start each chat yourself. Only the classic kind can be shared, and only on Team and Enterprise. (D10, D11)
- In the project's instructions, say what the work is for, where it happens, how Claude should check it, what to do when something is missing, and what needs your OK first. (D5)
- If you or Anthropic move a project to the new kind, keep the original. Deleting it also deletes its chats from the new one. (D12)
- Don't count on one chat knowing what was decided in another. Ask Claude to remember the decision, or write it into the instructions or a file. (B6, D7, G2)
- Uploaded files are copies. When one changes, upload the new version and replace the old. If your files change often, give Claude the folder on your computer instead. (D6, H3)
- For work on your computer, use one folder that holds only what the task needs, and keep a backup of anything you can't replace. Threads that work in your folder may not ask before each edit. (C1, C8, D15)
- New projects use up your limits faster than a single chat. Try one small task first, then run only a few threads at a time. (D4, D16)
- For one thing you build and judge by eye, such as a website, use ordinary local sessions in one folder. A project earns its place when a goal outlasts one session and keeps producing tasks that can run from GitHub or uploaded files. (D3, D19, D21)
- Before moving a desktop session into a project, push its code to GitHub. Only the conversation moves. (D18)
- To keep a classic project's memory out of your other chats, turn off "Use account memory" on its page. In a new project, check in its settings whether your other projects can message it (on by default, though Claude asks before the first message) or read it (off by default). (G1, D13)
- Dispatch has closed, and so has the separate Claude Science app, except on Enterprise, where it ends on 8 January 2027. If you used either, save or move your old work now; your chats and memory don't move on their own. (Feature map - skills, plugins, connectors, artifacts and scheduling, F7; E5)

## Contents

- Findings
  - A. The containers at a glance, and choosing between them
  - B. claude.ai (chat) projects
  - C. Cowork projects and plain working folders
  - D. Claude Code: the new "projects" and plain project directories
  - E. Claude Science projects and Claude Tag channels
  - F. Levels of instructions and how they stack
  - G. Memory across Chat, Cowork and projects
  - H. How many projects, how to scope them, keeping them current, and school or personal use
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

Earlier research this file builds on (not repeated here): `Files, memory and organization.md` (section B on memory, A1 on CLAUDE.md stacking, B3 on project RAG) and `Skills.md` (finding 24 on instructions, skills and plugins in the Claude app and Cowork).

## Findings

### A. The containers at a glance, and choosing between them

#### A1. "Project" now means at least five different things, stored separately, and they don't merge on their own
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork, claude-code | see: D10
- **What it says:** Across Anthropic's pages there are now these workspace types:
  - **claude.ai project** (Chat): chats, knowledge files, instructions and memory, kept in your Claude account; shareable on Team and Enterprise.
  - **Cowork project**: local folders, instructions, links, linked chat projects, memory and scheduled tasks. The Cowork docs say it is a different thing from a claude.ai project, stored separately with different abilities. You can link a chat project into a Cowork project; linking does not merge them.
  - **Claude Code project (new, beta)**: one coordinating conversation that starts parallel "threads" (A2 below and section D). The Code docs call the chat and Cowork kind the earlier Projects experience.
  - **Claude Science project**: groups research sessions and the artifacts they produce, with instructions read at the start of every session (E1).
  - **Claude Tag channel**: a Slack channel acts as the workspace, with its own memory and instructions (E2).
  - Unrelated but same word: an **API "workspace"** in the Claude Console separates different projects, environments or teams for developers, each with its own members, service accounts, API keys and resource limits; the page doesn't mention claude.ai projects.
- **Source:** Organize work with projects (Cowork docs), https://claude.com/docs/cowork/guide/projects, section "Cowork projects and claude.ai projects" (live doc, undated); Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, section "How projects relate to other Claude Code features" (live doc, undated); Core concepts (Claude Science), https://claude.com/docs/claude-science/core-concepts.md (live doc); How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md (live doc, public beta); Workspaces, https://platform.claude.com/docs/en/manage-claude/workspaces (live doc). All read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, and moving fast: the support article on projects says the new Code-style project will roll out to chat, Cowork, Team and Enterprise later (D1). **28 December 2026:** The word still covers several things, but the main split is now new projects (one conversation that runs threads, offered in chat, Cowork and Code) against classic ones (the old chat and Cowork folders), see D10. The help pages now say projects work the same way in Cowork and in Claude, Claude Science has moved into Claude (E5), and only the Cowork docs page still calls chat and Cowork projects separate things.
- **Find on page:** "They’re stored separately and have different capabilities"
- **Bears on:** When a page, a helper or a person says "the project", it's worth naming which kind. Files in a chat project are not visible to a Cowork session unless the chat project is linked, and a Code project can't be shared at all (D8). An account that already has chat or Cowork projects may first be asked to upgrade or archive them before it can make a new Code project (D1). (helper's inference)

#### A2. Pick the container by the shape of the work: turn by turn, hand-off, or code
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork
- **What it says:** Claude 101 sorts desktop work into three shapes. Turn by turn (you ask, Claude answers, you steer) lives in Chat. Handing work off (describe an outcome; Claude plans, does it and returns files) lives in Cowork. Building software lives in the Code tab. The "Choosing between Cowork or Chat" tutorial gives a table: Chat when your goal is still forming, the work is a few turns, you're present every turn and the output is text; Cowork when there's a clear deliverable, the work is multi-step or multi-source, you describe it once and check back, and the output is a finished file or an action. Under the new unified experience there's no separate Chat or Cowork choice: a conversation starts as a chat and Claude moves into a workspace when the task needs files, code or tools.
- **Source:** Academy course Claude 101, lesson "How you'll work with Claude on your desktop", https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code, sections "Choosing the right shape for the task" and "In the product today" (undated, © 2026); Academy tutorial "Choosing between Claude Cowork or Chat", https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat (undated); Academy tutorial "The unified Claude experience: what admins need to know", https://academy.claude.com/tutorials/unified-claude-experience-for-admins, "Overview" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. The Claude 101 lesson already notes that with "the new Claude experience" both kinds of work happen in any conversation. **28 December 2026:** The Chat-or-Cowork table is still in the tutorial, but the Claude 101 lesson with the three shapes has been replaced by a guide to the desktop app. Where chat and Cowork are merged, now possible on every paid plan, there is nothing to pick between those two: you describe the task and Claude decides.
- **Bears on:** A physics write-up you're still figuring out is Chat-shaped; "turn this folder of lab data into a formatted report" is Cowork-shaped; an app is Code-shaped. The container choice follows the shape, not the subject. (helper's inference)

#### A3. Team work goes to Claude Tag; personal work goes to Cowork or Claude Code
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork, claude-code
- **What it says:** The Claude Tag docs compare three surfaces. Claude Tag works in Slack channels with service-account access an admin sets per channel, and everyone in the channel sees and steers the work. Cowork (listed as living in claude.ai chat) uses your personal connectors; Claude Code (your terminal or editor) uses your local credentials and files. In both, only you see the work. The page's summary line: "team work → Claude Tag; personal work → Cowork or Claude Code." The Code projects page adds that a Code project belongs to you alone (only you send it work or see its threads), while a Tag channel is for several people steering Claude together.
- **Source:** How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md, section "How Claude Tag differs from Cowork and Claude Code" (live doc, public beta); Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "When something else fits better" and "How projects relate…" (live doc). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; Claude Tag is in public beta and on Team and Enterprise plans. **28 December 2026:** The one-line summary is gone, but the comparison table says the same, and new projects are still private to one person on every plan (D11). Two details changed: Claude Tag left beta on 8 December 2026, and it can now use your own connectors in a channel for your own tasks, once you allow it.
- **Bears on:** For a group project (a lab team, a class group), the shared-workspace option Anthropic describes is Tag, which needs an organization Slack setup; a personal plan's containers are all single-person except shared chat projects on Team or Enterprise (B7). (helper's inference)

### B. claude.ai (chat) projects

#### B1. A chat project is a self-contained space: its own chats, knowledge files, instructions and memory
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app | see: D10
- **What it says:** Claude 101 calls projects self-contained workspaces with their own memory, chat histories, knowledge bases and instructions, and says they're for storing knowledge Claude should reference, grouping related chats around a topic, and working with teammates on shared context. You create one with "+ New Project", a name and a description. The support article says Claude has no access to either the name or the description (Claude 101 says the same about the description); they're for you and teammates. Free accounts can create up to five projects. You can move an existing chat into a project ("Add to project") or between projects, star a project for quick access, archive it (it drops to the bottom of the list; chats stay reachable) or delete it (archived projects must be unarchived first).
- **Source:** Academy course Claude 101, lesson "Introduction to projects", https://academy.claude.com/courses/claude-101/introduction-to-projects, "Key takeaways", "Step 1: Set up your project" (undated, © 2026); How can I create and manage projects?, https://support.claude.com/en/articles/9519177, sections on creating, moving chats, starring, archiving, deleting ("Updated this week"). Read 9 November 2026.
- **Kind:** Academy course lesson; support article
- **Current?** Current for the "earlier" project type. Some Pro, Max and Ultra users' projects are being moved to the new version (D1). **28 December 2026:** This now describes classic projects only; whether you get one depends on the Project coordinator switch (D10). The Claude 101 lesson has been rewritten around the new kind. Small changes: starring is now called pinning, and archived projects have their own tab.
- **Find on page:** "Free users can create a maximum of five projects"
- **Bears on:** Because Claude never sees the name or description, anything Claude must know about the project's purpose belongs in the instructions, not the description. (helper's inference)

#### B2. Make a project when the work is ongoing and you keep re-explaining or re-uploading
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app
- **What it says:** Claude 101 says projects are worth it for ongoing work, not one-off questions, especially with (1) reference materials you'll use repeatedly, (2) consistent requirements for how Claude should respond, (3) teammates who need the same foundation. The "Getting started with Claude" tutorial gives a simpler test: "Make one when you keep re-uploading the same files or re-explaining the same rules." Its example of what goes in: files Claude should always have on hand and a few lines of instruction (voice, format, things never to forget).
- **Source:** Claude 101, "Introduction to projects", section "When to use Projects" (as B1); Academy tutorial "Getting started with Claude", https://academy.claude.com/tutorials/getting-started-with-claude, section "What Claude remembers" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. **28 December 2026:** The quoted test is still on the page. The rewritten Claude 101 lesson gives a similar one: work that comes up every week, takes more than one conversation, or builds on the same notes and files.
- **Bears on:** A semester-long class or a long research paper passes this test; a single homework question doesn't. (helper's inference)

#### B3. What good project instructions contain, and that they can automate a routine
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, claude-app | see: D5
- **What it says:** Claude 101 lists four kinds of content: context about the work, process instructions (for example, first plan the structure, then draft), tone and style, and specific requirements (for example, always end with a call to action). It adds that instructions can automate a routine; its sample text tells Claude that whenever a meeting transcript is uploaded, it should write a structured summary from a template (sample text, not the page's own rule). It also advises writing clear, specific instructions, because vague ones give inconsistent results, and says project instructions work alongside your profile preferences.
- **Source:** Claude 101, "Introduction to projects", "Step 2: Add project instructions" and "Best practices for projects" (as B1). Read 9 November 2026. Use Claude's personalization features, https://support.claude.com/en/articles/10185728, "Project instructions". Read 28 December 2026.
- **Kind:** documented. Academy course lesson (since rewritten); support article
- **Current?** Partly. **28 December 2026:** Claude 101 has been rewritten as "Reach your goals with projects" (https://academy.claude.com/courses/claude-101/introduction-to-projects). It no longer has the four kinds of content, the meeting-transcript example, the warning about vague instructions or the note about styles, and says nothing about writing project instructions. Most of the advice survives in the Help Center: use project instructions for context, guidelines for a workflow, requirements for a set of tasks, and a role for Claude, on their own or together with your account-wide instructions (https://support.claude.com/en/articles/10185728). On tone, one article still suggests project instructions (https://support.claude.com/en/articles/9517075), while the first now points to skills for tone and format. No current page checked has the transcript example or the vague-instructions warning. For new projects, use the checklist in D5.
- **Find on page:** "Set guidelines for a particular workflow"
- **Bears on:** The four headings are a usable checklist for any project's instructions; the "when I upload X, do Y" pattern suits recurring inputs like lab data or reading notes. (helper's inference)

#### B4. Knowledge limits: 30 MB per file, no file-count cap, text only except PDFs
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: limits, claude-app | see: Organizing files and knowledge B7
- **What it says:** Project files can be up to 30 MB each. There's no fixed number of files, but the total must fit Claude's context window (on paid plans, search mode extends this; B5). Project files are text-extracted only, except multimodal PDFs, so images inside a Word file aren't read. Chat uploads differ: up to 500 MB per file and 20 files per chat. PDFs up to 100 pages are read for text and visuals; 101 to 1,000 pages for text only. Accepted types include PDF, DOCX, CSV, TXT, HTML, ODT, RTF, EPUB, JSON, XLSX (XLSX needs code execution on) and common image types.
- **Source:** Upload files to Claude, https://support.claude.com/en/articles/8241126, sections on chat uploads, project files, file types, other limits (dated 23 July 2026). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Dated July 2026; no newer page found that changes it. **28 December 2026:** The 30 MB limit, text-only reading and the PDF rules still hold, but there is now a file cap: 2,000 stored files and 10 GB per classic project. New projects have different limits (D6).
- **Find on page:** "Up to 2000 files stored in their original format"
- **Bears on:** Scanned diagrams or charts embedded in a DOCX won't be "seen" in project knowledge; export them as PDF or attach them in the chat. (helper's inference)

#### B5. Search mode (RAG) for large projects: what's new beyond the 31 October notes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: rag, claude-app
- **What it says:** The 31 October notes already cover the switch to search (see `Files, memory and organization.md`, B3). New detail: search mode is for paid plans only; it can expand capacity "by up to 10x"; a visual indicator shows when it's on; it can switch back to loading everything if knowledge shrinks; you can't control when it's used; it works with web search, extended thinking and Research. Claude 101 adds that Claude uses file names to understand and find the right information, so name files descriptively, keep related files in one project, and name the document in your question (its sample question starts by naming a specific report).
- **Source:** Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015 ("Updated over a week ago"); Claude 101, "Introduction to projects", "How projects handle large knowledge bases" and the "Pro tip" (as B1). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current. **28 December 2026:** The help article still says all of this, including the advice on file names. The Claude 101 passages quoted here were removed in a rewrite.
- **Bears on:** File names act as an index in large projects: "Chapter 4 notes – Reconstruction.pdf" beats "notes3.pdf". (helper's inference)

#### B6. Chats in one project don't share full context, but project memory and chat search do carry some of it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, memory, claude-app
- **What it says:** The support article and the Claude 101 video say context isn't shared across chats in a project unless it's added to the project knowledge. But each project also has its own memory (G1), and chat search inside a project covers only that project's chats (searches outside projects cover all non-project chats). Memory can be turned off for one chat from the "+" menu before the first message; a chat started that way in a project uses neither account nor project memory.
- **Source:** How can I create and manage projects?, https://support.claude.com/en/articles/9519177, "Project knowledge and instructions" and "Memory"; Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "Chat search" and "Project-specific memory" ("Updated this week"); Claude 101, "Introduction to projects", video transcript (as B1). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current; see "Where sources disagree" for how the two statements fit together. **28 December 2026:** Both help articles still say this about classic projects. In the new kind, threads draw on shared project memory instead (D2, D7).
- **Find on page:** "Context is not shared across chats within a project"
- **Bears on:** Decisions reached in one chat reliably reach the next chat only if they're written into project knowledge (or a file); memory and search may bring them back, but not word for word or every time. (helper's inference)

#### B7. Sharing (Team and Enterprise): two permission levels; chats stay private
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, privacy | see: D11
- **What it says:** On Team and Enterprise, a project can be private or visible to the whole organization. Shared members get "Can view" (see contents, knowledge and instructions, and chat, but not edit) or "Can edit" (change instructions and knowledge, manage members). Sharing a project does not share its chats: chats stay private unless shared by link, and a shared link is a snapshot. Admins can turn sharing off; projects already shared stay shared, and people who already have access keep it (public projects become private). Archiving keeps sharing settings and members.
- **Source:** Manage project visibility and sharing, https://support.claude.com/en/articles/9519189 ("Updated this week"); What are projects?, https://support.claude.com/en/articles/9517075 ("Updated over a week ago"); Claude 101, "Collaboration features" (as B1). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current. Not available on personal plans. **28 December 2026:** This holds for classic projects only: the new kind can't be shared at all (D11). Classic projects can also be shared with named people, and on Enterprise with a group (beta).
- **Find on page:** "your chats will remain private unless you choose to share them"
- **Bears on:** On a personal plan, sharing a project with a classmate or teacher isn't possible; a shared artifact or exported file is the route. (helper's inference)

#### B8. Project files are cached, so reusing them costs less (and possibly not after a long break)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: caching, limits, claude-app
- **What it says:** "Content in projects is cached and counts less against your limits when reused." Uploading core documents to a project once, then asking many questions, uses less of your limit than re-uploading each time. Caches expire after inactivity, so the first message after a long break counts the project content in full again. The advice: use projects for anything you'll reference more than once.
- **Source:** Usage limit best practices, https://support.claude.com/en/articles/9797557, project section ("Updated over a week ago"). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current, but the page may be changing: two re-fetches on 9 November 2026 (by this helper) returned the "counts less" wording plus two sentences saying caches expire after inactivity and that after a long break the first message counts the content in full again, dated "Updated over a week ago". The separate checker, the same day, saw wording saying cached content doesn't count against limits at all, no expiry sentences, and "Updated over 2 weeks ago". Treat the exact wording and the expiry rule as unsettled (see "Where sources disagree"). **28 December 2026:** This settles the doubt above: the page today says cached project content counts less, not zero, and that after a long break the first message counts it in full again.
- **Bears on:** A project is also the cheaper way to work with the same sources across many chats. (helper's inference)

#### B9. Projects began in June 2024 as a place to keep files and instructions for a group of chats
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2024-06-25 | checked: 2026-12-28 | shelf: never | about: history, claude-app
- **What it says:** Anthropic launched Projects on 25 June 2024 for Pro and Team, usable with its newest model then, Claude 3.5 Sonnet. A project grouped chats with uploaded files and its own instructions, and could hold about 500 pages (a 200,000-token context window). Team members could post snapshots of chats to a shared feed. This is the design Anthropic now calls a classic project.
- **Source:** Collaborate with Claude on Projects, https://www.anthropic.com/news/projects. Read in full.
- **Kind:** documented. Anthropic's launch post.
- **Current?** A record of the start. Free accounts can now have five projects (B1), and the redesign of September 2026 changed what a new project is (D1, D10).
- **Find on page:** "organize their chats into Projects"; "Each project includes a 200K context window"

### C. Cowork projects and plain working folders

#### C1. The working folder is the most important setup choice: pick the smallest one that holds everything
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, permissions | see: Organizing files and knowledge E6
- **What it says:** Pointing Claude at a folder gives it read and write access to everything inside: it can open, edit, create and organize files, and it saves finished work back there. The Academy exercise teaches choosing "the smallest folder that still contains everything the task requires": Desktop, Downloads or a whole Documents folder are too broad (other clients' files, personal files). The safety lesson adds: use a dedicated working folder, not a catch-all; move or copy in what's needed; back up anything irreplaceable somewhere Cowork can't reach; test new workflows (especially scheduled ones) on copies first. Claude always asks before permanently deleting a file.
- **Source:** Academy course Introduction to Claude Cowork, lesson "Setting up Claude Cowork", https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up, "Pointing Claude at a folder" and "The permissions model" (undated); lesson "Best practices for working safely", https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Set up so mistakes can't reach what matters" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. **28 December 2026:** Choosing one dedicated folder, backing up and testing on copies are all still taught. What no longer holds is that Claude always asks before each deletion: one yes covers the whole folder for the rest of the task, and some files aren't covered at all.
- **Bears on:** One folder per piece of work (one paper, one project) is the pattern Anthropic teaches; pointing Claude at a parent folder holding every school subject widens what it can change. (helper's inference)

#### C2. A plain folder without a project: folder instructions give it standing context
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, instructions
- **What it says:** Without a project, a Cowork task can still work in a folder you select. Folder instructions add project-specific context when you select a local folder on desktop, and Claude can update them on its own during a session. The Cowork product guide says they live in the desktop app's Customize panel and that Claude updates them as it learns how you work. The 31 October notes already record the basic point (see `Skills.md`, finding 24). No first-party page found says what file format folder instructions use or where on disk they're stored (see "What first-party sources don't cover"). The Academy lesson says that outside a project, each session starts fresh apart from global instructions (C3).
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190 ("Updated this week"); Claude Cowork product guide, chapter "Getting started", https://claude.com/resources/guides/claude-cowork-product-guide/getting-started (undated, © 2026); Academy, "Standing context: Global instructions and projects", https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context (undated). Read 9 November 2026.
- **Kind:** Support article; Anthropic guide; Academy course lesson
- **Current?** The product guide's "Settings > Claude Cowork" location for global instructions is out of date (they've moved to Instructions for Claude, F1), so its folder-instructions location may be too. **28 December 2026:** The Help Center still describes folder instructions this way, and still doesn't say where they are stored. One change: with memory on, tasks that run in the cloud also start with what Claude remembers about you, so a session outside a project is not completely fresh.
- **Bears on:** Because Claude can edit folder instructions itself, it's worth re-reading them now and then to catch rules you didn't write. (helper's inference)

#### C3. A Cowork project holds instructions, scheduled tasks, context (folders and links) and memory that Claude builds
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, memory, instructions
- **What it says:** The Academy lesson's summary: "Global instructions cover you. Projects cover what you're working on." A project is tied to one stream of work. Inside it are three things you set up (instructions scoped to the project; scheduled tasks that run with the project's context; context, meaning folders or links every conversation can reach) and one Claude builds: memory from conversations inside the project. The lesson calls memory the real difference a project makes: outside a project, each session starts fresh apart from global instructions; inside one, the next task opens with last week's decisions and what's still open. The Cowork docs list the same items plus a description (which Dispatch reads, C7) and "Projects from Chat" (linked chat projects whose knowledge the Cowork project can draw on).
- **Source:** Academy, "Standing context: Global instructions and projects" (as C2), section "Projects: a scoped workspace for a stream of work"; Organize work with projects, https://claude.com/docs/cowork/guide/projects, "What a project holds" (live doc); Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274, "What a project includes" ("Updated over a week ago"). Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs; support article
- **Current?** Current. **28 December 2026:** The lesson and both help pages still list these parts. The description no longer steers Dispatch, which has been retired (C7).
- **Bears on:** The Academy examples (a client account, a recurring deliverable, a launch) map onto school work as a class, a recurring assignment type, or one big project. (helper's inference)

#### C4. Three ways to start a Cowork project, and what each copies
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork
- **What it says:** Start from scratch (an empty project with a new folder), use an existing folder (the folder becomes the project's working directory), or import a claude.ai project (search for one chat project; bulk import isn't supported; its files and instructions are copied over). The Academy lesson says to choose whichever makes setup easiest and that folder, instructions and connectors can all be changed later. Dragging files into a project copies single files into the project's first folder and mounts dragged folders as extra project folders; Claude reads individual files up to 50 MB. On archiving, the two pages differ: the Cowork docs say archiving removes the project from your list and deletes its metadata (name, instructions, links, memory); the support article says the metadata is removed from the app's view but not removed locally. Both say files and folders on your computer aren't touched.
- **Source:** Organize work with projects (Cowork docs), "Create a project", "Work inside a project", "Archive a project" (as C3); support article 14116274, "Creating a project" (as C3); Academy lesson (as C2), "Three ways to start a project". Read 9 November 2026.
- **Kind:** Anthropic docs; support article; Academy course lesson
- **Current?** Current, apart from the archiving difference. The Claude Desktop release notes (Cowork section) for 3 November 2026 record a fix for a bug where adding files while creating a project from an existing folder could empty or replace a file already in that folder. **28 December 2026:** All three ways are still offered, and the two pages still differ on what archiving deletes. This is the classic kind of project; the new kind is started from the same New project button (D10).
- **Find on page:** "There are three ways to create a project"
- **Bears on:** If archiving does delete the project's memory (as the docs say), anything learned there that matters should already be in a file in the folder before you archive. That bug fix is one more reason to back up a folder before turning it into a project. (helper's inference)

#### C5. Where a Cowork project lives is changing: from your computer only to your Claude account
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, claude-app, privacy
- **What it says:** The Cowork docs page says: "Projects live on your computer." They aren't synced to the cloud or shared, and a comparison table marks Cowork projects as not shareable. The newer support article says Claude Desktop now moves projects created from a computer folder into your Claude account automatically. Name, description, instructions (including Google Drive links) and a copy of memory move; folders, files and earlier sessions stay on the computer, and nothing is uploaded or deleted. If the project was linked to a chat project, its description and instructions go into that chat project instead. On Team and Enterprise this happens once "Chat and Cowork unified" is on; until then, folder-created projects stay on the computer. The support article also says Cowork projects can be shared on Team and Enterprise with "Can view" or "Can edit" access, just as chat projects are.
- **Source:** Organize work with projects (Cowork docs), intro and comparison table (as C3); Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274, sections "Local projects moved to your Claude account", "Sharing", "Current limitations" (as C3). Read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** The two pages conflict; the support article describes the newer behavior (see "Where sources disagree"). **28 December 2026:** The pages still conflict, and the help article has gone further: new projects you create in Cowork are now saved to your Claude account and open on your other devices, while folders and files stay on your computer. Go by the help article. Sharing applies to classic projects only (D11).
- **Bears on:** A project's instructions may end up stored in two places (the account and a linked chat project). After the move, check which copy Claude actually reads. (helper's inference)

#### C6. Cowork now runs in the cloud by default; your folders are reached through the desktop app
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, privacy | see: Feature map - skills, plugins, connectors, artifacts and scheduling F8
- **What it says:** Cowork sessions run on Anthropic's servers in an isolated sandbox, and sessions and files are saved to your account. Local folders, the built-in browser and computer use need the desktop app open and connected; work on local files is processed on Anthropic's servers. On Pro, Max and Ultra, fully local sessions remain only for tasks started before 6 October 2026 (the architecture overview gives the year; the getting-started article says only "before October 6"). Cloud sessions keep running when the app is closed or the computer sleeps. Scheduled tasks run in the cloud; the getting-started article says they don't need your computer awake or the app open, while Claude 101 adds that if a task uses files on your computer, the desktop app must stay open so Claude can reach them. A task started from the web or phone can reach connectors but not local folders.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190, passages on cloud sessions, local access and scheduled tasks ("Updated this week"); Claude Cowork architecture overview, https://support.claude.com/en/articles/14479288 ("Updated over a week ago"); Academy, "Setting up Claude Cowork" (as C1), "Cloud-based files behave differently"; Claude 101, "How you'll work with Claude on your desktop" (as A2). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current. The 31 October research touches this (see `Hooks, permissions and hard rules.md`); the 6 October cutoff is the new detail here. **28 December 2026:** Running in the cloud by default still holds. What changed is the last point: a task started from the web or a phone can now use folders on your computer, if it is awake with Claude Desktop open. The architecture overview could not be opened today, so the year of the 6 October cutoff rests on the November reading.
- **Find on page:** "Cowork runs your sessions remotely in the cloud"
- **Bears on:** A folder-based project is only fully usable from the computer that holds the folder; from a phone, Claude sees the project's instructions and connectors but not the folder. (helper's inference)

#### C7. [Replaced 11 Dec 2026, see Feature map - skills, plugins, connectors, artifacts and scheduling F7] Dispatch sends background work into a project, choosing by the project's description
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, agents | see: Feature map - skills, plugins, connectors, artifacts and scheduling F7
- **What it says:** Dispatch is one long-running conversation in Cowork that splits an outcome into child tasks, each run as its own Cowork or Code session. Knowledge work goes to the Cowork project you name, or your default project; if you don't name one, Dispatch lists what's available and chooses, and the project's description is what it reads when choosing. Child tasks pick up the project's folders, instructions and memory. A permission request a child task forwards to you is automatically denied after ten minutes without an answer. You can start Dispatch from the phone; the work runs on your desktop, which must stay awake with the app open.
- **Source:** Run tasks in the background with Dispatch, https://claude.com/docs/cowork/guide/dispatch.md (live doc); Organize work with projects (Cowork docs), "What a project holds" and "Work inside a project" (as C3); Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823, "Current limitations" ("Updated over a week ago"). Read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** Partly in flux: the Dispatch doc requires Pro or Max and the desktop app, while the unified-experience article lists, as a current limitation, that Dispatch isn't available to new users. **28 December 2026:** Anthropic retired Dispatch for everyone on 11 December 2026 (https://claude.com/changelog/dispatch-is-now-retired) and points people to cloud tasks or new projects (D10) instead.
- **Bears on:** For Cowork projects the description isn't decoration: it's how a background agent decides where work goes, so a clear one-line description per project helps routing. Contrast chat projects, where Claude never sees the description (B1). (helper's inference)

#### C8. Anthropic's recurring pattern: one folder per kind of work, then save it as a project if it repeats
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: cowork, memory
- **What it says:** The two Academy use cases read here end setup with the same advice (search snippets show more use cases with similar wording, such as account research, design specs and legal research, but those pages weren't read): put the files for the task in one folder, point Cowork at it, and if you do the task regularly, create a Cowork project from that folder so the template, instructions and memory stay with it. The research example puts the discussion guide, participant roster and raw transcripts in one study folder; one of its prompt tips is "Let the folder supply the context. Every transcript is read; nothing depends on memory." The Daily bookends use case has each run write a dated file (`YYYY-MM-DD.md`) into a Daily folder, so the evening run reads what the morning run planned and Monday's run can look back over the week; context builds up without you explaining it again.
- **Source:** Academy use case "Synthesize user interviews into findings", https://academy.claude.com/use-cases/uxr-synthesis, "Set your working folder" and "Why this works"; Academy use case "Daily bookends", https://academy.claude.com/use-cases/morning-evening, "Set your working folder" and "Why this works" (both undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. **28 December 2026:** Both use cases still give this advice, including the dated daily file.
- **Bears on:** Two habits carry to any project. Keep the sources in the folder rather than trusting memory. Have each session write a dated note the next session reads. Both work the same in a plain folder or a project. (helper's inference)

### D. Claude Code: the new "projects" and plain project directories

#### D1. The redesigned project is one conversation that runs parallel "threads", with files kept in a Context tab
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app, cowork | see: D10
- **What it says:** In the new project type, you describe what needs doing in one ongoing conversation; Claude, acting as coordinator, starts a separate session (a "thread") for each task, runs them in parallel (usually in the cloud), and reports back. An Overview pane groups threads by state (Ready for review, Waiting on you, Working, Landing, Idle, Resolved). A Context tab (called Library until December 2026) holds the files you add and the files threads produce. It's in public beta on Pro, Max, Ultra, Team and Enterprise at claude.ai/code, the desktop Code tab and the Claude mobile app (not the terminal CLI, the VS Code extension or the JetBrains plugin). The "What are projects?" article says existing chat and Cowork projects for some Pro, Max and Ultra users are being moved to this version, with instructions, files, full chat history and scheduled tasks carried over: "Nothing is lost or deleted in the move." Users active in the last 30 days get an email first. Other chat and Cowork projects stay as they are for now. Anthropic's launch post (17 September 2026) frames the design as "from folder to conversation" for multi-part work that takes more than one reply.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, intro note, "How a project is organized", "See what needs you in Overview" (live doc); What are projects?, https://support.claude.com/en/articles/9517075, "The new version of projects (beta)" ("Updated over a week ago"); Projects redesigned: from folder to conversation, https://claude.com/blog/projects-redesigned (17 September 2026). Read 9 November 2026.
- **Kind:** Anthropic docs; support article; news (blog)
- **Current?** Current; beta, with a waitlist. Not in the 31 October notes. **28 December 2026:** How the project works is unchanged, apart from the Library now being called Context. Who can have it is out of date: the beta now covers Pro, Max, Ultra, Team and Enterprise, and chat and Cowork as well as Code (D10). The page no longer mentions having to upgrade or archive old projects first. **1 January 2027:** Read again in full. The tab is called Context, and the plan list is as D10 says. The text above is corrected; status is now current.
- **Bears on:** If a chat project is migrated, the way it works changes (a coordinator and threads instead of separate chats), so instructions written for the old style may need a second look. (helper's inference)

#### D2. In a Code project: memory for project notes, instructions for the brief, CLAUDE.md for each repository
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, memory, claude-md, instructions
- **What it says:** Every cloud thread starts with the project's repositories and files, its instructions and its memory, each repository's root `CLAUDE.md` with its `.claude/rules/`, skills, agents and commands (not `.mcp.json`, nor the hooks and permission rules in `.claude/settings.json`; rules tied to certain paths don't load at the start), your claude.ai connectors, and a cloud environment. Project memory is a set of files Claude writes (requirements, decisions, pitfalls), with a MEMORY.md index every cloud thread reads at start; you can read, edit and delete them in Project settings > Memory. Project instructions (up to 16,000 characters) go to every new thread and the coordinator. The page's rule: put instructions about a repository in its `CLAUDE.md` and notes about the project in project memory. When you correct a thread, also tell Claude to remember the correction so later threads start with it. A thread run on your own computer gets the instructions but not the memory files.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), sections "How a project is organized", "Give a project standing context", "What threads pick up from your repositories", "Run a thread on your own computer". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** The three-layer split still holds. What changed is that cloud threads now do load a repository's skills, agents, commands and general rules files; they still skip its hooks, permission settings and .mcp.json, and rules tied to certain paths don't load at the start. **1 January 2027:** Corrected above to match the live page; status is now current.
- **Find on page:** "Claude in the project conversation, up to 16,000 characters"
- **Bears on:** This is the clearest first-party split of three layers: the brief (instructions), what's been learned (memory files), and rules tied to one body of material (`CLAUDE.md`). The same split works by hand in any folder: a short instructions file, a notes or decisions file, and per-folder rules. (helper's inference)

#### D3. When a Code project fits, and when something else fits better
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app
- **What it says:** A project is worth creating when the work has a goal that lasts longer than one session and keeps producing new tasks. Examples: one goal across many repositories; an area you keep feeding (bugs pasted in as they arrive); a build bigger than one session (its sample: build what a spec file describes); and work that isn't code (a folder of documents you keep asking new questions of, with write-ups landing in the Context tab). Something else fits better for one task that fits in a session (start a single session), work where every task needs your own machine (local sessions), one task on a schedule with no conversation around it (a scheduled task alone), or several people steering together (Claude Tag).
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), sections "When to use a project" and "When something else fits better". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** The page gives the same test and the same exceptions. If only some tasks need your own computer, a project still fits, because single threads can run there (D15).
- **Find on page:** "Something other than a project fits better in these cases"
- **Bears on:** The test (outlasts one session, keeps producing tasks) is a good general rule for whether any piece of work deserves its own project. (helper's inference)

#### D4. Scope a Code project to one stream of work, and run a small first batch before sending more
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, effort, limits
- **What it says:** Scope the project to one stream of work you'll keep adding to (the page's advice for the New project dialog). In general, add the repositories most tasks need rather than every one the work might touch. For a project that spans many repositories (one feature across server, web, mobile and desktop code), add the one or two that nearly every task touches and name the others in the instructions, so threads pull them in only when needed. Before sending a batch: (1) write project instructions; (2) send one small piece of real work and read how the thread reports back; (3) check thread model and effort (a new project runs every thread on Opus at high effort, which uses the plan fastest); (4) ask Claude to propose threads before starting them and to run only a few at a time, and drop those limits once threads come back right. When several threads go wrong the same way, the cause is usually one gap in the setup: fix it once in instructions or environment, then resend.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Start a new project from scratch", "Decide which repositories to add", "Your first batch", "Threads guessed or stalled instead of asking". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** The advice to keep to one stream of work and try one small task first is unchanged. The page no longer says that new projects run every thread on Opus at high effort; it only tells you to check the model and effort in Project settings.
- **Find on page:** "Scope the project to one stream of work you’ll keep adding to"
- **Bears on:** "Test one, then scale" applies to any new project setup: run one real task, check it, fix the instructions, then hand over more. (helper's inference)

#### D5. What a project brief should say, and why preferences said in chat aren't hard limits
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, instructions
- **What it says:** A useful brief covers what the project is for; where the work happens; how a thread checks its own work before calling it done; what to do when something it needs is missing; and what needs your go-ahead first. The page's sample brief (sample text, about an API latency project) tells threads that if they can't reach something they need, they should say exactly what's missing and stop, rather than substitute or guess. Preferences you tell Claude in the conversation (for example, run at most two threads) are saved to project memory and followed, but they aren't enforced settings, so a limit given this way isn't a hard cap; put a rule in project instructions when you want it worded exactly and applied from the start.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Write project instructions" and "Tune how Claude runs a project". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** The same five points, the sample brief and the warning about preferences given in chat are all still on the page.
- **Find on page:** "so a thread limit you give this way isn’t a hard cap"
- **Bears on:** The five headings work as a template for any project's instructions, including non-code ones. The stop-and-say-what's-missing line is directly useful where invented facts would do harm. (helper's inference)

#### D6. Files in a Code project are copies: changes on your computer don't reach the project until you re-upload
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 30d | about: claude-code, limits
- **What it says:** Uploads are copies. A change made on your computer afterward doesn't reach the project until you upload the file again and choose Replace. Limits: up to 1,000 files and 2 GB at a time (single files up to 480 MB); uploaded folders leave out hidden files and `node_modules`; a project holds up to 10 folders and Google Drive folders combined.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Add files and folders". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** Uploads are still copies you have to replace yourself. The limits are higher: up to 1,000 files and 2 GB at a time, with single files up to 480 MB. The page no longer lists the 100-file folder limit or the 30 MB limit in the New project dialog. **1 January 2027:** Limits corrected above; status is now current.
- **Find on page:** "up to 1,000 files and 2 GB at a time"
- **Bears on:** Copy-based knowledge goes stale silently; a Cowork working folder reads files in place. No cited page says the same about chat project uploads, but they're uploaded files too, so they likely behave as copies, except documents linked from Google Drive, which Claude 101 says can be linked directly. If the files change often, a live folder (or a linked source) keeps Claude current with less effort. (helper's inference)

#### D7. You don't manage context in a Code project; anything that must survive goes in project memory
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, memory, compaction
- **What it says:** Threads compact automatically, and the coordinating conversation works from recent messages, recent threads and project memory rather than its full history, so it can keep going as long as the project runs. The page's advice is to put anything Claude should remember in project memory.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Choose models and let Claude manage context". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** The wording is softer, telling you to put anything Claude should remember in project memory, but the mechanism is the same.
- **Find on page:** "the conversation works from recent messages"
- **Bears on:** Same principle as the 31 October notes on compaction (`Files, memory and organization.md`, A7 and C6): what must survive has to be written somewhere durable, not left in the conversation. (helper's inference)

#### D8. Limits of Code projects: one owner, no sharing, no merging, and delete is permanent
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, limits, privacy | see: D13
- **What it says:** A project belongs to one user and can't be shared. A thread can't be moved to another project; two projects can't be merged. Delete permanently removes the project, its threads, memory and files (GitHub branches and pull requests stay). A cloud thread's sandbox can fail to resume, losing uncommitted changes, so ask Claude to commit and push on long tasks. Usage: each thread is a full session, and the coordinator uses tokens too. A project uses nothing while idle only if it has no running threads, no watched pull requests and no new messages: an idle thread watching a pull request wakes up and uses your plan again when CI fails or a review comment arrives.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Limitations", "Pause, archive, or delete a project", "Usage and cost". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** One owner, no sharing, no merging and permanent deletion all still hold, now on every plan (D11). The 200-threads-a-day cap is no longer on the page, projects can now message each other (D13), and chats can be moved in, though a thread can't be moved out (D14). **1 January 2027:** The sentences on transcripts and the daily cap are gone from the page and from the text above. An idle project now uses your plan only when something wakes it, such as a scheduled task or a watched pull request.
- **Find on page:** "You can’t merge two projects into one"
- **Bears on:** Since projects can't be merged or split after the fact, the scoping choice at creation matters more than in a chat project. (helper's inference)

#### D9. Plain Claude Code project directories: CLAUDE.md levels, and when to add a rule
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code
- **What it says:** Outside the new projects, a Claude Code "project" is just a folder with `CLAUDE.md` files. They stack from broad to narrow: managed policy (organization), user (~/.claude/CLAUDE.md, all your projects), project (./CLAUDE.md, shared through git), local (./CLAUDE.local.md, just you) and subfolder files that load when Claude reads that subfolder. They're concatenated, not overridden. The 31 October notes cover this in depth (see `Files, memory and organization.md`, A1 to A4). New here: the memory page's triggers for adding a line (Claude makes the same mistake twice; you type the same correction you typed last session; a new teammate would need it), and the support article's upkeep habits: review after `/init`, add a rule when Claude gets something wrong twice, update when conventions change, and a "Quarterly skim — delete anything stale, since outdated instructions are worse than none."
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, scope table and "When to add to CLAUDE.md" (live doc); Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240 (updated 15 April 2026), section "How often to update it". Read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** Current. Another research helper covers Claude Code in depth. **28 December 2026:** Both pages still say this. Claude Code now also reads a project's AGENTS.md when there is no CLAUDE.md (`Files, memory and organization.md`, A12).
- **Bears on:** The same-correction-twice trigger works for any instruction layer, not only CLAUDE.md. (helper's inference)

#### D10. The new projects now cover every paid plan and all of Claude, and one switch decides which kind you create
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, claude-code, cowork
- **What it says:** When you create a project you may see a switch called Project coordinator. Left on, you get the new kind: one conversation in which Claude splits the work into threads that run side by side. Turned off, you get a classic project: a folder of chats, files and instructions where you start each chat yourself. The new kind is in beta in chat, Cowork and Code, on web, desktop and mobile. On Pro, Max and Ultra it is still reaching accounts in stages. For Team organizations that qualify, Anthropic said it would start turning on by default on 17 December 2026 unless an owner kept it off; on Enterprise an owner has to turn it on.
- **Source:** What are projects?, https://support.claude.com/en/articles/9517075, "The new version of projects (beta)"; Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Start a new project from scratch"; Turn on the new version of projects for your Team or Enterprise organization, https://support.claude.com/en/articles/18672918. All read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Updates D1, which had the beta on Pro and Max only. The Team date comes from a page written before it, so the switch-on itself wasn't confirmed. Anthropic advises leaving the switch on; classic still makes sense if you need to share the project (D11) or want to run each chat yourself (helper's inference).
- **Find on page:** "rolling out in beta on Pro, Max, and Ultra plans in chat, Cowork, and Claude Code"; "If you turn it off, you create a classic project"; "starts turning on by default December 17, 2026"

#### D11. New projects are private to the person who made them on every plan; to share one, create a classic project
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork, claude-code, privacy
- **What it says:** Projects of the new kind can't be shared with anyone, even on Team and Enterprise. Classic projects on those two plans still can, with view or edit access. So for a group project, turn off Project coordinator when you create it. Decide this early, because a project that is already shared can't be upgraded to the new kind.
- **Source:** What are projects?, https://support.claude.com/en/articles/9517075, "Collaboration and sharing"; Turn on the new version of projects for your Team or Enterprise organization, https://support.claude.com/en/articles/18672918, "What happens to classic projects". Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; a limit of the beta that may change. Narrows B7 to classic projects and extends the one-owner rule in D8 to all plans.
- **Find on page:** "can't be shared with other members"; "Users can still create classic projects by turning off Project coordinator"

#### D12. If your project is moved to the new kind, keep the original: deleting it also deletes its chats from the new one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork, privacy
- **What it says:** On Pro, Max and Ultra, Anthropic has started moving some people's existing projects over itself, with instructions, files, chat history and scheduled tasks; the rest will follow. It emails you first if you used one in the last 30 days. On Team and Enterprise nothing moves unless the person who made the project upgrades it, and shared projects and some others can't be upgraded. Upgrading makes a new project with copies of the instructions, files and memory, plus a file called UPGRADE-NOTES.md listing anything skipped, and archives the original. You can restore the original, but work done in the new project isn't copied back. Don't delete the original, even if you only use the new one: its chats are then gone for good from both.
- **Source:** What are projects?, https://support.claude.com/en/articles/9517075, "Your existing projects"; Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Members keep classic projects"; Turn on the new version of projects for your Team or Enterprise organization, https://support.claude.com/en/articles/18672918, "What happens to classic projects". All read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Adds the deletion warning and the Team and Enterprise route to D1.
- **Find on page:** "its chats are permanently deleted and disappear from the new project too"; "UPGRADE-NOTES.md file lists anything that was skipped"; "work done in the new project doesn't move back"

#### D13. New projects can now message each other, and you can let your other projects read one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, claude-code, privacy, memory
- **What it says:** Since 22 December 2026, on Pro, Max and Ultra, you can ask Claude in one project to tell or ask another project something. This is on by default, but Claude shows you the first message to a project and asks before sending; choose Always allow and those two projects can message each other freely from then on. Reading is a separate setting, off by default: turned on for a project, it lets Claude in all your other projects read its conversation, threads, files and instructions, sometimes its memory, and stop or archive its threads. Two easy ways to turn it on without meaning to: choosing Always allow when Claude in one project asks to read another opens that project to all your others, not just the one asking; and Claude Duet's Access all my projects setting opens all your projects to each other, except any you had turned off yourself, and they stay open if you later switch it off. Both controls are in Project settings > General. On Team and Enterprise an owner must turn messages on; reading isn't offered there.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Message another project" and "Let Claude read another project". Read in full. The date is from the changelog, https://claude.com/changelog, entry "Projects can now message each other".
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; a few days old and in beta. Changes D8 and H2, which treated projects as sealed off from each other. If two pieces of work must stay apart, check both settings (helper's inference).
- **Find on page:** "Claude in one project can message Claude in another of your projects"; "the projects it opened stay open"

#### D14. Moving a chat into a new project makes a copy, and the original is usually deleted, 14 days later at the earliest
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, claude-code, privacy
- **What it says:** Move to project, in a chat's menu, continues the chat as a thread with its messages and files. The original goes to your archive, where you can delete it but not bring it back, and it is usually deleted automatically, 14 days after the move at the earliest. You can't stop that for a chat. Some originals are not deleted automatically, including anything moved before you first saw a 14-day notice in the move window. For a cloud coding session you can, by unarchiving it within 14 days; files Claude made in that session aren't copied to the thread. A thread can't be moved out again or into another project, so be sure of the project first. If you later delete the thread, the archived original is usually deleted too, but the project keeps what Claude already read from it. Not available on Enterprise.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Move a chat or cloud session into a project" and "Limitations". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Applies to the new kind of project; in classic projects chats can still be moved in and out (B1).
- **Find on page:** "The archived original is deleted automatically, 14 days after the move at the earliest"; "stop the 14-day deletion for a chat"

#### D15. A thread can work in a folder on your computer, but it edits without asking each time and starts without the project's memory
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, permissions, memory
- **What it says:** Threads normally run in the cloud, on uploaded files or a copy of your code from GitHub. For a task that needs your own files or tools, connect the folder through Remote Control (in the desktop app's settings or from a terminal), then choose Work locally from the + menu in the project conversation (Work in a local folder in the desktop app). The thread gets the project's instructions but not its memory files, pauses while the computer sleeps, and stops if the app quits. Claude asks before using a folder you haven't already allowed, but then runs in auto mode where available, changing files without asking about each one. Two threads in the same folder can overwrite each other's work, so run one at a time there, or give each its own copy (the Worktree option, for folders tracked with git). On Team and Enterprise an owner must turn Remote Control on first.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Run a thread on your own computer". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Adds the risks to D2 and D3. Backing up the folder first, as in C1, makes sense here too (helper's inference).
- **Find on page:** "Two threads working in one folder at the same time can overwrite each other’s changes"; "but not with its memory files loaded"

#### D16. A new project uses up your limits faster than one chat; fewer threads, a smaller model and fresh threads bring it down
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: limits, claude-app, claude-code, cowork
- **What it says:** Every running thread is a full session, and the main conversation uses tokens as well. Anthropic gives no figure for how much faster this is, but says you will notice it most on Pro. To use less, ask Claude to run fewer threads at a time or to answer small questions itself, pick a smaller model or lower effort for threads, and start a fresh thread when an old one has sat idle, because a follow-up makes it reread its whole conversation. Usage in Project settings shows the count for each thread. A thread that hits your limit carries on by itself after the reset unless you turn that off.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Usage and cost" and "A thread hit the usage limit"; Claude projects are now in beta on Team and Enterprise plans, https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise, "What admins control". Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Adds to D8. On Team and Enterprise, use counts as Cowork if the project was made in the Chat tab and as Claude Code if it was made in the Code tab.
- **Find on page:** "You reach your usage limits sooner with a project than with a single session"; "A project uses plan limits faster than a single chat does"

#### D17. Some organizations can't use new projects at all, and exports leave them out
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, claude-code, privacy
- **What it says:** The new kind is not available to organizations set up for HIPAA (US health privacy rules), with zero data retention, with their own encryption keys, with some custom retention periods, or that get Claude through another company such as Amazon Bedrock. Enterprise members on a Lite seat can't use it either. An organization's data export doesn't include new projects yet, so keep your own copies of anything that has to be on record (helper's inference).
- **Source:** Turn on the new version of projects for your Team or Enterprise organization, https://support.claude.com/en/articles/18672918, opening, "Who can use it" and "Before you start"; Claude projects are now in beta on Team and Enterprise plans, https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise, "What admins control". Both read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current; limits of the beta that may be lifted.
- **Find on page:** "Data exports don't include the new version of projects yet"; "customer-managed encryption keys, some custom data retention settings"

#### D18. Moving a desktop session into a project brings the conversation, not the code, so push the branch first
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app, privacy
- **What it says:** **Move to project** on a local session copies your messages (with anything pasted), Claude's replies, and details such as the title and folder path, then archives the original. Tool output and the folder's code and text files don't move. To bring the code, push the branch to GitHub, add the repository to the project and tell Claude the branch name. Deleting the thread or the project later doesn't delete the original session.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Move a local session from the desktop app". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta. D14 covers chats and cloud sessions.
- **Find on page:** "the app copies part of it and archives"

#### D19. A cloud thread's code comes back as a branch and a pull request, which the thread then watches and fixes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, coding-agents, limits
- **What it says:** Unless told otherwise, a cloud thread works on a new branch. It opens a pull request when asked, and can open one on its own for a bug fix or another concrete change. It then watches that pull request and pushes fixes for failed checks and review comments, even if you turned auto-fix off elsewhere, and that uses your plan. The code must be on github.com, with the Claude GitHub App installed on the repository. To change any of this, write a rule in the project's instructions, such as no pull request until you ask.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Review a thread's pull request", "Prerequisites", "What draws on your plan". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta. For work that was never pushed, see `Claude Code and coding projects.md`, G3.
- **Find on page:** "whether or not auto-fix is on"

#### D20. To steer a thread or approve what it asks, open the thread; telling the main conversation to go ahead leaves it waiting
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-app, claude-code, permissions
- **What it says:** Open a thread to read its messages, write to it, answer its permission request or stop it. A follow-up in the main conversation reaches a thread only if Claude matches it to that thread. Changes to the project's instructions, repositories or environment reach new threads, not ones already running.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "Open a thread when you need control", "Unblock a thread waiting on approval", "Project settings reference". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, in beta. Adds to D1.
- **Find on page:** "the prompt is inside that thread"

#### D21. The projects guide doesn't mention previewing a website; the live preview it could be confused with belongs to desktop sessions
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2027-01-01 | shelf: 120d | about: claude-code, claude-app, design
- **What it says:** The guide says where a thread's results show up: in the thread, in the Context tab, and as a pull request. It says nothing of watching a site run. The desktop guide does: in a local session Claude starts the site, opens it in the Browser pane, takes screenshots, clicks and fixes. So for work you judge by eye, a local session is the documented route. A project can still run single threads on your own computer (D15).
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, read in full; Desktop application, https://code.claude.com/docs/en/desktop, on previewing your app.
- **Kind:** documented for the desktop pane. That projects lack a preview is this library's reading of a page that is silent, not something Anthropic says.
- **Current?** Yes, on 1 January 2027. Look again if projects gain a preview. More on the pane in `Claude Code and coding projects.md`, C6.
- **Find on page:** "uses your plan faster than a single session"

### E. Claude Science projects and Claude Tag channels

#### E1. [Replaced 16 Dec 2026, see E5] Claude Science: a project groups research sessions, with instructions, persistent folder permissions and local files
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, privacy, memory | see: E5
- **What it says:** Claude Science is a separate desktop app (beta, Pro and up) for research and analysis in any field, including physics and engineering. "A project groups related sessions and the artifacts they produce." Projects carry custom instructions read at the start of every session, and folder permissions granted inside a project persist across its sessions. Each session has its own workspace folder. Files stay on your computer and don't follow you to another computer. Folder and network-host grants last until you revoke them; only the cards for running code, using a connector tool, using a saved credential and running a remote job offer the scopes once, this conversation, "This project", or global. Memory saves short facts about you, your projects and files in a local database on your computer (not synced to Anthropic), with a per-session off switch; but facts Claude recalls for a session are sent to Anthropic as part of that session's conversation. Results are saved as versioned artifacts, and a reviewer can check claims against the work that actually ran.
- **Source:** Core concepts, https://claude.com/docs/claude-science/core-concepts.md, "Projects and sessions", "Files stay on your computer", "Permission cards", "Memory" (live doc); Claude Science overview, https://claude.com/docs/claude-science/overview.md (live doc, beta). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta). **28 December 2026:** The separate app closed on 16 December 2026 for everyone except Enterprise, where it ends on 8 January 2027. For people still using it, folder permissions now apply to all projects, not one.
- **Bears on:** For a data-heavy physics or engineering project, the "This project" scope means you can approve running code once per project rather than per chat; folder grants already last until revoked. (helper's inference)

#### E2. Claude Tag: the channel is the workspace, with channel memory, channel instructions and one thread per task
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, memory, instructions
- **What it says:** In Claude Tag, access and memory are set per channel. Each channel keeps its own notes. Workspace notes saved from public channels are read in every channel; a private channel reads them but can't add to them. Channel instructions (set on the channel's Configure page) rank above channel memory. A thread locks in its skills, plugins and instructions when it starts, so start a new thread after changing configuration. Habits page: start a new thread for each new task; keep follow-ups in the same thread; "One channel per project"; and when more than one surface would work, prefer a channel, because work there compounds and teammates can find it.
- **Source:** How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md, "Channel access" and "Channel and workspace memory" (live doc, public beta); Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits.md, "Start a new thread for a new task", "Pick the right surface", "Configure Claude for a channel", "Keep thread count and review rate matched" (live doc, public beta). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; public beta, Team and Enterprise only. **28 December 2026:** The pages still say all of this. Claude Tag left beta on 8 December 2026 and is still for Team and Enterprise only.
- **Bears on:** One container per project and one conversation per task is Anthropic's advice in Tag, and it matches its advice elsewhere (H1). (helper's inference)

#### E3. Tag's table of where a fix should go: memory, CLAUDE.md, channel instructions, skill, or workspace instructions
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, instructions, memory, claude-md
- **What it says:** When Claude gets something wrong, the Tag habits page says where to put the fix depends on who should benefit. How this channel should behave (format, tone): channel memory. Conventions for one repository: that repository's `CLAUDE.md`. Standing rules for this channel that should outrank memory: channel instructions. A correction for this channel you don't want to raise in the channel itself: managed instructions, written from a private managing channel (an Owner or Tag admin sets this up). How to use a tool or follow a process everywhere: a skill. Rules across many channels: workspace or Slack instructions set by an admin. The same section adds that a `CLAUDE.md` is guidance while a required status check is a gate. Separately, under "How much detail to give", the page says actions Claude must not take should be enforced outside the conversation (repository permissions, branch protection, required checks).
- **Source:** Good habits for working with Claude Tag (as E2), sections "Teach Claude something that sticks" and "How much detail to give". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (public beta). **28 December 2026:** The table is still there, except that the row on managed instructions from a private channel has been removed. Claude Tag is no longer in beta.
- **Bears on:** This is the most complete first-party table of where a rule should go, and it maps onto any setup: memory for preferences, a folder's instructions file for that folder's conventions, project instructions for project-wide rules that must win, skills for processes used everywhere. (helper's inference)

#### E4. A channel of your own as a personal workspace
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, memory
- **What it says:** The Tag docs suggest a Slack channel with just you and Claude for work that belongs to no team channel. Tell Claude how the channel should behave and ask it to remember (sample text: "remember for this channel: keep replies short, and format digests as tables"). Schedule digests of where open threads stand. Forward commitments there and have a weekly sweep list what isn't done. Before time away, pin a handoff message saying where each piece of work stands. Compared with a one-to-one DM, the channel runs on the connections an admin set for it, bills usage to the organization, builds channel memory that later threads use, and is easy to hand to a teammate. The DM runs on your own claude.ai connectors, bills usage to your seat, and sits outside channel memory. Claude Tag is only on Team and Enterprise plans.
- **Source:** Work from your own channel, https://claude.com/docs/claude-tag/users/use-cases/your-own-channel.md (live doc, public beta). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (public beta). **28 December 2026:** The page still says this, and Claude Tag is no longer in beta.
- **Bears on:** The pinned-handoff and weekly-sweep ideas are surface-independent: a pinned status note plus a scheduled review work in a Cowork project too. (helper's inference)

#### E5. Claude Science projects now live in your Claude account; old ones come over only if you upload them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: science, claude-app, privacy, memory
- **What it says:** The separate app has closed, except on Enterprise, where it ends on 8 January 2027. In its replacement inside Claude, files you attach and results Claude makes are stored on Anthropic's servers with your chat, not only on your computer. For old work, open claude.ai/move-claude-science on the computer you used and choose the projects to add; they become classic projects. Their chats, saved files, instructions and project memory come along as copies; memories about you come only if you tick them. Some things are left behind, including older versions of files, files over 250 MB (30 MB for most images and on the Free plan) and files that look like passwords or keys. Organizations with HIPAA (US health privacy) settings can't bring memory. The originals stay on your computer, and until you move them the .claude-science folder may be the only copy, so don't delete it. On Team and Enterprise a Claude Science project can be shared, but only if Project coordinator was off when it was created.
- **Source:** Claude Science migration FAQ, https://claude.com/docs/claude-science/migration-faq.md, first part, through "What's changing?"; Core concepts in Claude Science in Claude, https://claude.com/docs/claude-science-in-claude/core-concepts.md, "How your files are stored"; Work with your team, https://claude.com/docs/claude-science-in-claude/work-with-your-team.md, "Share a project" only.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current. Replaces E1. The dates, and what the tool does, are in `The Claude app - surfaces, models and settings.md`, A24.
- **Find on page:** "It may have the only copy of your app work"; "Anthropic stores these files on its servers with your chat"; "work with it in shared projects yet"

### F. Levels of instructions and how they stack

#### F1. In Chat and Cowork there are four levels: organization, your profile (global), project, folder; skills load on demand
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, claude-app, cowork
- **What it says:**
  - **Organization instructions** (Team and Enterprise, set by Owners): apply in every conversation across the organization; up to 3,000 characters; up to an hour to take effect.
  - **Instructions for Claude** (your profile; called global instructions in older Cowork): apply to every conversation and task. Under the unified experience, Cowork's "Global instructions" setting is now part of "Instructions for Claude" in Settings > Your Claude.
  - **Project instructions**: apply only inside that project, "on top of your global ones" (Customize Claude tutorial).
  - **Folder instructions**: apply when you select a local folder in Cowork (C2).
  - **Skills**: load only when relevant (see `Skills.md`, finding 24 for the "general rules vs repeatable process" split).
- **Source:** Academy tutorial "Customize Claude", https://academy.claude.com/tutorials/customize-claude-cowork, "Instructions" (undated); Set organization instructions, https://support.claude.com/en/articles/14546867 (dated 31 August 2026); Understanding Claude's personalization features, https://support.claude.com/en/articles/10185728 ("Updated over 2 weeks ago"); Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823, "Instructions" (as C7); Get started with Claude Cowork (as C2). Read 9 November 2026.
- **Kind:** Academy tutorial; support article
- **Current?** Current. The move of Cowork global instructions into Instructions for Claude is the main change. **28 December 2026:** The tutorial was reworded and now names three levels (yours, the project's, the organization's); folder instructions are still described in the Help Center. Organization instructions also reach Claude Code.
- **Bears on:** Anything in the profile instructions reaches every project, including unrelated ones. Subject-specific rules (a paper's citation style, a lab's units) belong at project or folder level. (helper's inference)

#### F2. Only one ranking is documented: organization over individual
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, claude-app
- **What it says:** "When both are set, organization instructions take precedence." In a direct conflict, Claude favors the organization instruction. Individual instructions still apply to anything the organization's don't cover. The page warns this ranking relies on prompt-level instructions, so behavior may vary in rare direct conflicts. Its tips: keep them short and specific, don't let the organization instructions contradict each other (if they do, Claude may follow neither reliably), test in a new conversation after saving, and remove outdated ones periodically. The personalization article says profile instructions, project instructions and skills can be used "independently or in combination", but gives no ranking among them. In Claude Tag, the only other stated ranking is channel instructions over channel memory (E2).
- **Source:** Set organization instructions (as F1), "How organization and user instructions interact" and best practices; Understanding Claude's personalization features (as F1). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current. **28 December 2026:** The quoted ranking is still on the page, and the pages reopened today still give no order between profile, project and folder instructions.
- **Bears on:** Since no page says whether project instructions beat profile instructions, the safe design is to avoid conflicts between levels rather than rely on one winning. (helper's inference)

#### F3. What goes in global instructions versus a project
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, cowork
- **What it says:** Global instructions cover who you are and what you do, your shorthand and acronyms, and how you like output delivered (format, length, tone). They don't have to be complete at the start: corrections you keep giving (the lesson's examples: lead with the bottom line; no Oxford commas) are candidates to add. The lesson's starter template is sample text: role, main streams of work, shorthand, usual deliverables, and a preference for concise updates that lead with the recommendation. Project instructions are like global ones but scoped to one stream of work (sample: what the project is for and what it produces each week).
- **Source:** Academy, "Standing context: Global instructions and projects" (as C2), sections "Global instructions" and "Try it now"; Academy, "Getting started with Claude" (as B2), "What Claude remembers". Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. **28 December 2026:** The lesson still gives this split and the same starter text.
- **Find on page:** "who you are, what to assume and how to talk to you"
- **Bears on:** A student version maps directly: who you are and how you like answers in global; each class's or project's rules in its project. (helper's inference)

#### F4. Projects store knowledge; skills perform tasks; projects are bounded, skills go everywhere
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, claude-app
- **What it says:** Claude 101: "projects store knowledge, skills perform tasks." Projects are knowledge hubs (reference material across all chats in the project); skills encode the steps of a repeatable process and apply when invoked. They combine: a skill can use knowledge stored in a project. The skills tutorial adds: "Projects are bounded, and whatever context you upload to a project only exists there." Skills work in any chat, inside or outside projects. Use projects for work with accumulating context (a research project, a launch), skills for repeatable procedures, both when work needs both. Custom instructions are for general preferences; skills can hold far more detail and load only for their kind of task.
- **Source:** Claude 101, lesson "Working with skills", https://academy.claude.com/courses/claude-101/working-with-skills, "Skills vs. Projects" (undated); Academy tutorial "Teach Claude your way of working using skills", https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, "Where Skills fit into how you work with Claude" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current; complements `Skills.md`, finding 24. **28 December 2026:** The quoted Claude 101 line was lost in a rewrite, but the lesson says the same: a project holds the context for your work and a skill applies your approach to a task. The skills tutorial still says projects are bounded. In the new kind of project you can choose to let your other projects read one (D13).
- **Bears on:** A process used across several projects (a way of reviewing an essay, a lab-report format) belongs in a skill, not copied into each project's instructions, where copies drift apart. (helper's inference)

### G. Memory across Chat, Cowork and projects

#### G1. Project memory: new details beyond the 31 October notes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, claude-app, privacy
- **What it says:** The 31 October notes cover the basics: each project has its own memory and uses account memory too, unless "Use account memory" is off (`Files, memory and organization.md`, B1). New or newly found details:
  - Memories made in a project are saved to that project, but if you have memory turned on, Claude can reference them in chats outside projects too.
  - Deleting a project deletes its memory (including under a data retention period that covers projects); "Reset memory" deletes all memory, project memories included.
  - Pausing memory keeps existing memory but stops using it and making new entries.
  - Sensitive topics (health, religion, politics and similar) aren't saved by default.
  - In most Team and Enterprise organizations created on or after 31 October 2026 (Pacific Time), memory starts on for each member.
  - While the unified experience is on, an organization's custom retention period for chats also applies to memory, except project memory.
- **Source:** Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "Project-specific memory", "Memory", "Plans", "Data retention" ("Updated this week"); How can I create and manage projects?, https://support.claude.com/en/articles/9519177, "Memory" (as B1). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current. The earlier research read this article on 31 October ("Updated today"); whether these details were added afterward can't be told from the page. (helper's inference) **28 December 2026:** Every detail is still in the article. For older Team and Enterprise organizations, see the 19 January 2027 change in `Files, memory and organization.md`, B9.
- **Find on page:** "Project memory is deleted when the project is deleted"
- **Bears on:** "Use account memory" off is the way to keep one project's details from leaking into general chats, and vice versa. (helper's inference)

#### G2. Cowork memory: what carries reliably is what you set up deliberately
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, cowork
- **What it says:** The Academy lesson says Claude's own memory applies in Cowork tasks too, but the context that carries reliably is what you set up deliberately: global instructions and projects (already noted in `Files, memory and organization.md`, B2). The memory article says memory is shared between chat and Cowork only when Cowork runs in the cloud; local sessions don't use it; the memory setting is set when a task starts and can't be changed later. The "one Claude" article (under its list of what's in a new place) says memory from Cowork tasks that ran only on your computer stays with those tasks. A Cowork project's memory carries across tasks in that project, not to other projects. The Cowork docs say archiving a project deletes its memory, though the support article says archived metadata isn't removed locally (C4). Moving a local project to your account copies its memory (C5).
- **Source:** Academy, "Standing context: Global instructions and projects" (as C2), "Onboard your new collaborator"; support article 11817273 (as G1), Cowork section; support article 14116274 (as C3), "Memory"; support article 16761823 (as C7), "What's in a new place". Read 9 November 2026.
- **Kind:** Academy course lesson; support article
- **Current?** Current, but the pages describe a product mid-merge (see "Where sources disagree"). **28 December 2026:** The lesson now also says that Claude's own memory reaches Cowork tasks only when they run in the cloud, so it agrees with the memory article.
- **Find on page:** "Memory from Cowork tasks that ran only on your computer stays"
- **Bears on:** Anything that must be known at the start of every session should be in instructions or a file in the folder, not left to memory. (helper's inference)

#### G3. Anthropic's new memory research: keep the always-loaded layer small, check notes against the originals, quote key terms word for word
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-11-06 | checked: 2026-12-28 | shelf: 365d | about: memory, agents
- **What it says:** A research post published 6 November 2026 describes a hierarchy: raw transcripts (searchable log), memory notes, memory representations such as wikis, and injected context loaded every session. Findings:
  - With a persistent memory folder, Opus 5 rose from 0.564 to 0.828 on a database task.
  - In a game test, Sonnet 3.7 wrote 413 memory files across 225 folders, whose detailed records of changing state went stale; Fable 5 wrote nine files in two folders, saving only what it had to work out (strategy, tested rules).
  - One wrong note sent Claude down the same wrong route three times until "dreaming" (an offline review) checked it against the transcript and fixed it.
  - In a contract test, a shared table kept only 41 of the 57 facts (72%). After each contract got its own wiki page, written by a single agent quoting the terms word for word, all 57 facts survived and 100% of the grading criteria could be met, up from 72%.
  - The post's own principles: the top layer of the memory hierarchy "has to stay relatively small"; dreaming lets Claude test notes against the original transcripts, focused on information likely to change; and combining representations such as wikis with search can sometimes work well. The one-page-per-item finding comes only from the contract test.
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory (published 6 November 2026). Read 9 November 2026.
- **Kind:** Research
- **Current?** New since 31 October; tested on Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5. Its main audience seems to be people building agents. (helper's inference) **28 December 2026:** Nothing newer from Anthropic on this was found, and the lessons don't hang on one model. One correction: the wrong note was compared across two runs. With it, Claude went wrong three times and never reached the next city; with the note fixed by dreaming, it got there. The 0.564 and 0.828 scores are not in the page's text, so they were not re-checked.
- **Bears on:** The contract result (one page per item, terms quoted word for word) supports keeping each source's exact words in its own file rather than merging many sources into one summary file. (helper's inference)

#### G4. Each container keeps memory in a different place, so memory doesn't move between them
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, claude-app, cowork, claude-code | see: E5
- **What it says:** Chat and Cowork memory is stored in your account as topics. Code project memory is a set of files with a MEMORY.md index, separate from Claude Code's own auto memory and from `CLAUDE.md`. Claude Science memory is short facts in a local database on your computer, not synced. Claude Tag memory is notes per channel plus workspace notes.
- **Source:** Support article 11817273 (as G1); Let Claude coordinate ongoing work with Projects (as D1), "Give a project standing context"; Core concepts (Claude Science) (as E1), "Memory"; How Claude Tag works (as E2), "Channel and workspace memory". Read 9 November 2026.
- **Kind:** Support article; Anthropic docs
- **Current?** Current. **28 December 2026:** Separate memories are still the rule, but two parts changed: Claude Science now lives inside Claude and can bring its project memory with it (E5), and the new kind of project keeps its own memory files wherever you open it, not only in Code.
- **Find on page:** "memory kept per channel, work in progress per thread"
- **Bears on:** Working on one project across two surfaces (say, Chat and Claude Science) means two memories that never see each other. Files you keep yourself are the only shared layer. (helper's inference)

### H. How many projects, how to scope them, keeping them current, and school or personal use

#### H1. Start focused: one project per stream of work, related files together
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, cowork, claude-code
- **What it says:** Claude 101's first best practice: "Start focused, then expand": begin with one specific use rather than one project for everything, and add content as you go. Keep related files in the same project so Claude can connect them. The Cowork lesson ties a project to one specific stream of work. The Code docs say to scope a project to one stream of work you'll keep adding to (D4). The Tag habits say "One channel per project" (E2). The financial-services tutorial gives a concrete split: a separate project for each deal or investment thesis, with clear naming conventions.
- **Source:** Claude 101, "Introduction to projects", "Best practices for projects" (as B1); Academy, "Standing context" (as C2); Academy tutorial "Claude for financial services overview", https://academy.claude.com/tutorials/claude-for-financial-services-overview, "Tips for organizing financial projects" (undated); Code projects doc (as D1); Tag good habits (as E2). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; Anthropic docs
- **Current?** Current. **28 December 2026:** Claude 101 lost its best-practices list in a rewrite, but the Cowork course, the Code docs, the Claude Tag habits page and the finance tutorial all still say it.
- **Bears on:** One project per class, paper or app, rather than one "school" project, matches every first-party source found. (helper's inference)

#### H2. Reasons to split or keep separate are built into the products
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, memory, privacy | see: D13
- **What it says:** No page gives a rule for when to split a project. But several product facts act as boundaries. A project's knowledge "only exists there" (F4). Chat search inside a project covers only that project (B6). Project memory isn't shared with other projects, and "Use account memory" can isolate it fully (G1). A Cowork folder is the boundary of what Claude can read and change (C1). Code projects can't be merged later (D8).
- **Source:** As cited in F4, B6, G1, C1, D8. Read 9 November 2026.
- **Kind:** Anthropic docs; support article; Academy
- **Current?** Current. **28 December 2026:** These limits still hold for classic projects. New projects can message each other, and you can let your others read one, so splitting work no longer guarantees that it stays apart (D13).
- **Find on page:** "You can’t merge two projects into one"
- **Bears on:** Split when two pieces of work shouldn't see each other's files or memory, or need different rules. Keep together when one needs the other's sources. A process shared between them goes in a skill (F4). (helper's inference)

#### H3. Keeping knowledge current: review periodically, and know which knowledge is a copy
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-app, instructions, memory
- **What it says:** Claude 101: keep your knowledge base current, because outdated documents lead to outdated responses; review and update it periodically. The CLAUDE.md article: skim quarterly and delete stale rules. Organization instructions: review and remove outdated ones. Code project uploads are copies, so edits on your computer don't reach them until re-uploaded with Replace (D6). A Cowork working folder is read in place (C1). Chat project uploads are probably copies too, except Google Drive documents linked directly; no cited page says so outright (helper's inference, D6). The new memory research recommends checking notes against their sources, prioritizing what's likely to change (G3).
- **Source:** Claude 101, "Best practices for projects" (as B1); support article 14553240 (as D9); Set organization instructions (as F1); sources in D6, C1, G3. Read 9 November 2026.
- **Kind:** Academy course lesson; support article; Anthropic docs; research
- **Current?** Current. **28 December 2026:** Claude 101 now says outright what this only guessed: if a file you uploaded changes, replace it with the new version.
- **Find on page:** "focus dreaming on information that’s likely to change"
- **Bears on:** A dated "last reviewed" line in each project's instructions or index makes the review habit visible. (helper's inference)

#### H4. What Anthropic says about school, research and personal projects
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: education, learning-with-ai, claude-app | see: E5
- **What it says:** Claude 101's example projects include designing an educational course, a personal finance tracker, a home renovation and research support (centralizing sources so Claude helps synthesize and keep recommendations consistent). The 2025 Claude for Education announcement said Learning mode, which guides reasoning rather than giving answers, worked within Projects, where students could organize their Claude work around specific assignments or topics. The current university support article lists Projects as a feature but doesn't mention Learning mode. The AI Fluency for Students course doesn't mention Projects at all: it has students build a "learning context document" (courses, goals, how they want AI to help, boundaries, school AI policy) to share at the start of future sessions, and keep an ongoing conversation as a learning journal. For research in Cowork, the Academy pattern is one study folder holding sources and guide, saved as a project if the work recurs (C8); Claude Science is the dedicated research workbench (E1).
- **Source:** Claude 101, "Introduction to projects", video transcript and "Example projects to inspire you" (as B1); Introducing Claude for Education, https://www.anthropic.com/news/introducing-claude-for-education (2 April 2025); Use Claude for Education at your university, https://support.claude.com/en/articles/11139144 ("Updated over 3 weeks ago"); Academy course AI Fluency for students, lessons "AI Fluency Framework", https://academy.claude.com/courses/ai-fluency-for-students/ai-fluency-framework, and "AI as a learning partner", https://academy.claude.com/courses/ai-fluency-for-students/ai-as-a-learning-partner (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; news; support article
- **Current?** The Learning-mode-in-Projects claim is from April 2025 and isn't repeated in current pages, so treat it as possibly outdated. The student course predates or ignores projects. **28 December 2026:** The student course and the 2025 announcement still say this. The Claude 101 examples have changed to a client, your first 90 days in a job and a product strategy, and Claude Science is now part of Claude (E5).
- **Find on page:** "Learning mode, a feature that works within Projects"
- **Bears on:** The student course's "learning context document" is exactly what project instructions or global instructions hold; putting it there saves pasting it into every chat. That's an inference: Anthropic's student course doesn't say so. (helper's inference)

## Changes since the 31 October research

- **New project type (not in the 31 October notes).** Claude Code's redesigned projects (one coordinating conversation, parallel threads, Library, project memory as MEMORY.md files, 16,000-character instructions) are documented and in beta, and the "What are projects?" article now says some existing chat and Cowork projects are being moved to this version (D1 to D8). The launch post is dated 17 September 2026, so it existed before 31 October but wasn't covered; the migration wording couldn't be dated.
- **Cowork projects moving into your account (new detail).** The 31 October notes described Cowork projects as having their own memory store. The support article now says Claude Desktop automatically moves folder-created projects into your Claude account and that Cowork projects can be shared on Team and Enterprise (C5). The Cowork docs page still says projects live only on your computer.
- **Global instructions merged (updated).** Cowork "Global instructions" are now part of "Instructions for Claude" under the unified experience (F1); the Cowork product guide still shows the old location.
- **Memory article (details not in the 31 October notes).** Memory starts on in most Team and Enterprise organizations created on or after 31 October 2026; project memory is excluded from organization chat retention; with memory on, project memory can be referenced in non-project chats (G1). Whether the page itself changed after 31 October can't be told. (helper's inference)
- **Cloud by default (clarified).** Fully local Cowork sessions remain only for Pro, Max and Ultra tasks started before 6 October 2026 (C6).
- **New memory research (new).** "The components of agent memory", published 6 November 2026 (G3).
- **Claude Desktop release notes, Cowork section (minor).** 3 November 2026: fixed files being emptied or replaced when creating a project from an existing folder (C4); 20 October 2026: fixed global instructions sometimes reverting to an earlier version.

## Where sources disagree

Rechecked 28 December 2026.

- **Where Cowork projects live and whether they can be shared.** The Cowork docs still say they live only on your computer and can't be shared. The help article says new ones are saved to your Claude account and folder-made ones are moved there (on Team and Enterprise, once chat and Cowork are merged), and that classic ones can be shared on those two plans. Go by the help article: it describes the merged product people now have. (C5, D11)
- **What archiving a Cowork project deletes.** The Cowork docs say its name, instructions, links and memory are deleted. The help article says they only disappear from the app and stay on the computer. Both say your own folders and files are untouched. Copy out anything you need first. (C4)
- **Do chats in a classic project share context?** The project help article says no, unless it is in the project's knowledge. The same article says each project has its own memory, and chat search covers the project's chats. Together: full conversations don't carry over, but remembered points and searchable past chats can. (B6; helper's inference)
- **Does Claude ask before every deletion?** The Cowork safety lesson says it always asks. Other Anthropic pages say it asks by default, that one yes covers the whole folder for the rest of the task, and that some files aren't covered. Assume the weaker protection. (C1; `Organizing files and knowledge.md`, E6)
- **Where to edit global instructions.** The Cowork product guide still says Settings > Claude Cowork. Newer help pages say Settings > Your Claude > Instructions for Claude. Look there first. (F1, C2)

Settled since November:

- **Which plans have the new projects:** all paid plans, in beta, though not every account has them yet. (D10)
- **Projects in Claude Code:** the help article now says classic projects don't work there and new ones do.
- **Whether reused project files count against your limits:** they count, but less, and in full again after a long break. (B8)
- **Cowork and memory:** the memory article and the Cowork lesson now agree that Claude's own memory reaches only tasks that run in the cloud. (G2)
- **Project instructions on the Free plan:** the personalization article no longer calls them a paid feature.
- **Dispatch:** retired for everyone. (C7)

## What first-party sources don't cover

- **Ranking between profile, project and folder instructions.** Only "organization over individual" (F2) and Tag's "channel instructions over channel memory" (E2) are stated. Searched: "project instructions precedence global instructions conflict" (support.claude.com, claude.com); read the personalization, organization-instructions, Cowork projects and Customize pages. None ranks the middle levels.
- **How folder instructions are stored.** No page says whether Cowork folder instructions are a `CLAUDE.md` or another file, where they're kept, or how they interact with a project's instructions when the folder is part of a project. Searched: "Cowork "folder instructions" CLAUDE.md" (claude.com, support.claude.com, code.claude.com, anthropic.com) and Academy "folder instructions CLAUDE.md Cowork". Results were the getting-started article, the Academy lesson and the product guide, none of which say.
- **How many projects is too many.** No numeric guidance beyond Free's five-project cap (the Code projects' 200-threads-a-day cap has since left the page, D8). Searched Academy "projects knowledge instructions" and claude.com "projects how to organize work best practices". Only "start focused" and "one stream of work" style advice was found (H1).
- **Students using projects for classes.** Beyond the 2025 education announcement (H4) and a course-design example, nothing current. Searched: Academy "students use projects for a class study course materials" and "learning mode student project study guide"; support.claude.com "learning mode Claude support article students projects". The current university article lists Projects but no how-to; the AI Fluency for Students course doesn't mention Projects.
- **Moving material between container types.** Only chat-to-Cowork import or linking (C4, C5) and cloud-session-to-Code-project ("Move to project") are documented. **28 December 2026:** classic chat and Cowork projects can now be upgraded or moved to the new kind (D12), and chats moved into one (D14). In November nothing covered moving a Cowork project into a Code project, or exporting a project's memory. (Memory import and export exists at account level only, per the memory article.)
- **The Cowork product guide's later chapters** (setup, plugins, six workflows, best practices) couldn't be read: the main page returned only its introduction, and https://claude.com/resources/guides/claude-cowork-product-guide/best-practices failed to load. Only the "Getting started" and "Product overview" chapters were read.
- **The Intro to Projects tutorial** (https://academy.claude.com/tutorials/intro-to-projects) is video-only; the page has no text beyond its title, so it wasn't used.

## Sources

- Claude 101 (course page), https://academy.claude.com/courses/claude-101. Undated (© 2026), read 9 November 2026.
- Claude 101, Introduction to projects, https://academy.claude.com/courses/claude-101/introduction-to-projects. Undated, read 9 November 2026.
- Claude 101, How you'll work with Claude on your desktop, https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code. Undated, read 9 November 2026.
- Claude 101, Working with skills, https://academy.claude.com/courses/claude-101/working-with-skills. Undated, read 9 November 2026.
- Introduction to Claude Cowork (course page), https://academy.claude.com/courses/introduction-to-claude-cowork. Undated, read 9 November 2026.
- Introduction to Claude Cowork, Standing context: Global instructions and projects, https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. Undated, read 9 November 2026.
- Introduction to Claude Cowork, Setting up Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up. Undated, read 9 November 2026.
- Introduction to Claude Cowork, Best practices for working safely, https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model. Undated, read 9 November 2026.
- Academy tutorial, Intro to Projects, https://academy.claude.com/tutorials/intro-to-projects. Video only, no text; read 9 November 2026.
- Academy tutorial, Customize Claude, https://academy.claude.com/tutorials/customize-claude-cowork. Undated, read 9 November 2026.
- Academy tutorial, Get started in Claude Cowork in three steps, https://academy.claude.com/tutorials/get-started-in-claude-cowork-in-three-steps. Undated, read 9 November 2026.
- Academy tutorial, Choosing between Claude Cowork or Chat, https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat. Undated, read 9 November 2026.
- Academy tutorial, Navigating the Claude desktop app, https://academy.claude.com/tutorials/navigating-the-claude-desktop-app. Undated, read 9 November 2026 (background; says projects and memory work the same on web, phone and desktop).
- Academy tutorial, Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude. Undated, read 9 November 2026.
- Academy tutorial, The unified Claude experience: what admins need to know, https://academy.claude.com/tutorials/unified-claude-experience-for-admins. Undated, read 9 November 2026.
- Academy tutorial, Teach Claude your way of working using skills, https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills. Undated, read 9 November 2026.
- Academy tutorial, Claude for financial services overview, https://academy.claude.com/tutorials/claude-for-financial-services-overview. Undated, read 9 November 2026.
- Academy use case, Daily bookends, https://academy.claude.com/use-cases/morning-evening. Undated, read 9 November 2026.
- Academy use case, Synthesize user interviews into findings, https://academy.claude.com/use-cases/uxr-synthesis. Undated, read 9 November 2026.
- AI Fluency for students, AI Fluency Framework, https://academy.claude.com/courses/ai-fluency-for-students/ai-fluency-framework. Undated, read 9 November 2026.
- AI Fluency for students, AI as a learning partner, https://academy.claude.com/courses/ai-fluency-for-students/ai-as-a-learning-partner. Undated, read 9 November 2026.
- Organize work with projects (Cowork docs), https://claude.com/docs/cowork/guide/projects. Live doc, read 9 November 2026.
- Cowork overview, https://claude.com/docs/cowork/overview.md. Live doc, read 9 November 2026 (background).
- Run tasks in the background with Dispatch, https://claude.com/docs/cowork/guide/dispatch.md. Live doc, read 9 November 2026.
- Claude Desktop release notes (Cowork section), listed in the docs index as the Cowork "Changelog", https://claude.com/docs/cowork/changelog.md. Live doc, read 9 November 2026 (first 100,000 of 128,158 characters; entries from 15 October to 3 November 2026 checked).
- claude.com docs index, https://claude.com/docs/llms.txt. Live, read 9 November 2026 (to find pages).
- Claude Cowork product guide, https://claude.com/resources/guides/claude-cowork-product-guide. Undated (© 2026), read 9 November 2026 (introduction only).
- Claude Cowork product guide, Getting started, https://claude.com/resources/guides/claude-cowork-product-guide/getting-started. Undated, read 9 November 2026.
- Claude Cowork product guide, Product overview, https://claude.com/resources/guides/claude-cowork-product-guide/product-overview. Undated, read 9 November 2026.
- Claude Cowork and chat are now one Claude, https://claude.com/resources/articles/cowork-is-now-claude. 16 September 2026 (updated 23 October 2026), read 9 November 2026 (background).
- Core concepts (Claude Science), https://claude.com/docs/claude-science/core-concepts.md. Live doc, read 9 November 2026.
- Claude Science overview, https://claude.com/docs/claude-science/overview.md. Live doc, read 9 November 2026.
- How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md. Live doc (public beta), read 9 November 2026.
- Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits.md. Live doc (public beta), read 9 November 2026.
- Work from your own channel (Claude Tag), https://claude.com/docs/claude-tag/users/use-cases/your-own-channel.md. Live doc (public beta), read 9 November 2026.
- Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects. Live doc, read 9 November 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, read 9 November 2026.
- Projects redesigned: from folder to conversation, https://claude.com/blog/projects-redesigned. 17 September 2026, read 9 November 2026.
- Workspaces (Claude Platform), https://platform.claude.com/docs/en/manage-claude/workspaces. Live doc, read 9 November 2026.
- What are projects?, https://support.claude.com/en/articles/9517075. "Updated over a week ago", read 9 November 2026.
- How can I create and manage projects?, https://support.claude.com/en/articles/9519177. "Updated this week", read 9 November 2026.
- Manage project visibility and sharing, https://support.claude.com/en/articles/9519189. "Updated this week", read 9 November 2026.
- Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274. "Updated over a week ago", read 9 November 2026.
- Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823. "Updated over a week ago", read 9 November 2026.
- Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273. "Updated this week", read 9 November 2026.
- Understanding Claude's personalization features, https://support.claude.com/en/articles/10185728. "Updated over 2 weeks ago", read 9 November 2026.
- Get started with Claude Cowork, https://support.claude.com/en/articles/13345190. "Updated this week", read 9 November 2026.
- Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015. "Updated over a week ago", read 9 November 2026.
- Upload files to Claude, https://support.claude.com/en/articles/8241126. 23 July 2026, read 9 November 2026.
- Usage limit best practices, https://support.claude.com/en/articles/9797557. "Updated over a week ago", read 9 November 2026.
- Set organization instructions, https://support.claude.com/en/articles/14546867. 31 August 2026, read 9 November 2026.
- Claude Cowork architecture overview, https://support.claude.com/en/articles/14479288. "Updated over a week ago", read 9 November 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240. 15 April 2026, read 9 November 2026.
- Use Claude for Education at your university, https://support.claude.com/en/articles/11139144. "Updated over 3 weeks ago", read 9 November 2026.
- Release notes, https://support.claude.com/en/articles/12138966. Live, read 9 November 2026 (entries from 15 October 2026 on checked; only project tags and Claude Duet matched, neither used).
- The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. 6 November 2026, read 9 November 2026.
- Introducing Claude for Education, https://www.anthropic.com/news/introducing-claude-for-education. 2 April 2025, read 9 November 2026.
