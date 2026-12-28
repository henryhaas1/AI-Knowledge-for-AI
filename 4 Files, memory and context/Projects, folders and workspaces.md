# Projects, folders and workspaces

What "containers" Claude offers for ongoing work (claude.ai projects, Cowork projects, plain working folders, the new Claude Code projects, Claude Science projects, Claude Tag channels), what each one holds, how the levels of instructions stack, what memory carries between chats, and what Anthropic says about how many projects to make and how to keep them current. It matters because almost every project run with Claude (a history paper, a physics project, a class, a personal project, an app) starts with the same choice: where does the work live, and where do the standing rules and reference files go? Getting that choice right decides what Claude knows at the start of every chat, and what it silently doesn't.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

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
- **What it says:** Across Anthropic's pages there are now these workspace types:
  - **claude.ai project** (Chat): chats, knowledge files, instructions and memory, kept in your Claude account; shareable on Team and Enterprise.
  - **Cowork project**: local folders, instructions, links, linked chat projects, memory and scheduled tasks. The Cowork docs say it is a different thing from a claude.ai project, stored separately with different abilities. You can link a chat project into a Cowork project; linking does not merge them.
  - **Claude Code project (new, beta)**: one coordinating conversation that starts parallel "threads" (A2 below and section D). The Code docs call the chat and Cowork kind the earlier Projects experience.
  - **Claude Science project**: groups research sessions and the artifacts they produce, with instructions read at the start of every session (E1).
  - **Claude Tag channel**: a Slack channel acts as the workspace, with its own memory and instructions (E2).
  - Unrelated but same word: an **API "workspace"** in the Claude Console separates different projects, environments or teams for developers, each with its own members, service accounts, API keys and resource limits; the page doesn't mention claude.ai projects.
- **Source:** Organize work with projects (Cowork docs), https://claude.com/docs/cowork/guide/projects, section "Cowork projects and claude.ai projects" (live doc, undated); Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, section "How projects relate to other Claude Code features" (live doc, undated); Core concepts (Claude Science), https://claude.com/docs/claude-science/core-concepts.md (live doc); How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md (live doc, public beta); Workspaces, https://platform.claude.com/docs/en/manage-claude/workspaces (live doc). All read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, and moving fast: the support article on projects says the new Code-style project will roll out to chat, Cowork, Team and Enterprise later (D1).
- **Bears on:** When a page, a helper or a person says "the project", it's worth naming which kind. Files in a chat project are not visible to a Cowork session unless the chat project is linked, and a Code project can't be shared at all (D8). An account that already has chat or Cowork projects may first be asked to upgrade or archive them before it can make a new Code project (D1). (helper's inference)

#### A2. Pick the container by the shape of the work: turn by turn, hand-off, or code
- **What it says:** Claude 101 sorts desktop work into three shapes. Turn by turn (you ask, Claude answers, you steer) lives in Chat. Handing work off (describe an outcome; Claude plans, does it and returns files) lives in Cowork. Building software lives in the Code tab. The "Choosing between Cowork or Chat" tutorial gives a table: Chat when your goal is still forming, the work is a few turns, you're present every turn and the output is text; Cowork when there's a clear deliverable, the work is multi-step or multi-source, you describe it once and check back, and the output is a finished file or an action. Under the new unified experience there's no separate Chat or Cowork choice: a conversation starts as a chat and Claude moves into a workspace when the task needs files, code or tools.
- **Source:** Academy course Claude 101, lesson "How you'll work with Claude on your desktop", https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code, sections "Choosing the right shape for the task" and "In the product today" (undated, © 2026); Academy tutorial "Choosing between Claude Cowork or Chat", https://academy.claude.com/tutorials/choosing-between-claude-cowork-or-chat (undated); Academy tutorial "The unified Claude experience: what admins need to know", https://academy.claude.com/tutorials/unified-claude-experience-for-admins, "Overview" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current. The Claude 101 lesson already notes that with "the new Claude experience" both kinds of work happen in any conversation.
- **Bears on:** A physics write-up you're still figuring out is Chat-shaped; "turn this folder of lab data into a formatted report" is Cowork-shaped; an app is Code-shaped. The container choice follows the shape, not the subject. (helper's inference)

#### A3. Team work goes to Claude Tag; personal work goes to Cowork or Claude Code
- **What it says:** The Claude Tag docs compare three surfaces. Claude Tag works in Slack channels with service-account access an admin sets per channel, and everyone in the channel sees and steers the work. Cowork (listed as living in claude.ai chat) uses your personal connectors; Claude Code (your terminal or editor) uses your local credentials and files. In both, only you see the work. The page's summary line: "team work → Claude Tag; personal work → Cowork or Claude Code." The Code projects page adds that a Code project belongs to you alone (only you send it work or see its threads), while a Tag channel is for several people steering Claude together.
- **Source:** How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md, section "How Claude Tag differs from Cowork and Claude Code" (live doc, public beta); Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, "When something else fits better" and "How projects relate…" (live doc). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; Claude Tag is in public beta and on Team and Enterprise plans.
- **Bears on:** For a group project (a lab team, a class group), the shared-workspace option Anthropic describes is Tag, which needs an organization Slack setup; a personal plan's containers are all single-person except shared chat projects on Team or Enterprise (B7). (helper's inference)

### B. claude.ai (chat) projects

#### B1. A chat project is a self-contained space: its own chats, knowledge files, instructions and memory
- **What it says:** Claude 101 calls projects self-contained workspaces with their own memory, chat histories, knowledge bases and instructions, and says they're for storing knowledge Claude should reference, grouping related chats around a topic, and working with teammates on shared context. You create one with "+ New Project", a name and a description. The support article says Claude has no access to either the name or the description (Claude 101 says the same about the description); they're for you and teammates. Free accounts can create up to five projects. You can move an existing chat into a project ("Add to project") or between projects, star a project for quick access, archive it (it drops to the bottom of the list; chats stay reachable) or delete it (archived projects must be unarchived first).
- **Source:** Academy course Claude 101, lesson "Introduction to projects", https://academy.claude.com/courses/claude-101/introduction-to-projects, "Key takeaways", "Step 1: Set up your project" (undated, © 2026); How can I create and manage projects?, https://support.claude.com/en/articles/9519177, sections on creating, moving chats, starring, archiving, deleting ("Updated this week"). Read 9 November 2026.
- **Kind:** Academy course lesson; support article
- **Current?** Current for the "earlier" project type. Some Pro, Max and Ultra users' projects are being moved to the new version (D1).
- **Bears on:** Because Claude never sees the name or description, anything Claude must know about the project's purpose belongs in the instructions, not the description. (helper's inference)

#### B2. Make a project when the work is ongoing and you keep re-explaining or re-uploading
- **What it says:** Claude 101 says projects are worth it for ongoing work, not one-off questions, especially with (1) reference materials you'll use repeatedly, (2) consistent requirements for how Claude should respond, (3) teammates who need the same foundation. The "Getting started with Claude" tutorial gives a simpler test: "Make one when you keep re-uploading the same files or re-explaining the same rules." Its example of what goes in: files Claude should always have on hand and a few lines of instruction (voice, format, things never to forget).
- **Source:** Claude 101, "Introduction to projects", section "When to use Projects" (as B1); Academy tutorial "Getting started with Claude", https://academy.claude.com/tutorials/getting-started-with-claude, section "What Claude remembers" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current.
- **Bears on:** A semester-long class or a long research paper passes this test; a single homework question doesn't. (helper's inference)

#### B3. What good project instructions contain, and that they can automate a routine
- **What it says:** Claude 101 lists four kinds of content: context about the work, process instructions (for example, first plan the structure, then draft), tone and style, and specific requirements (for example, always end with a call to action). It adds that instructions can automate a routine; its sample text tells Claude that whenever a meeting transcript is uploaded, it should write a structured summary from a template (sample text, not the page's own rule). It also advises writing clear, specific instructions, because vague ones give inconsistent results, and says project instructions work alongside your profile preferences.
- **Source:** Claude 101, "Introduction to projects", "Step 2: Add project instructions" and "Best practices for projects" (as B1). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. The lesson's video mentions a selected style; a note on the page says the Styles menu has been deprecated and skills now do that job.
- **Bears on:** The four headings are a usable checklist for any project's instructions; the "when I upload X, do Y" pattern suits recurring inputs like lab data or reading notes. (helper's inference)

#### B4. Knowledge limits: 30 MB per file, no file-count cap, text only except PDFs
- **What it says:** Project files can be up to 30 MB each. There's no fixed number of files, but the total must fit Claude's context window (on paid plans, search mode extends this; B5). Project files are text-extracted only, except multimodal PDFs, so images inside a Word file aren't read. Chat uploads differ: up to 500 MB per file and 20 files per chat. PDFs up to 100 pages are read for text and visuals; 101 to 1,000 pages for text only. Accepted types include PDF, DOCX, CSV, TXT, HTML, ODT, RTF, EPUB, JSON, XLSX (XLSX needs code execution on) and common image types.
- **Source:** Upload files to Claude, https://support.claude.com/en/articles/8241126, sections on chat uploads, project files, file types, other limits (dated 23 July 2026). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Dated July 2026; no newer page found that changes it.
- **Bears on:** Scanned diagrams or charts embedded in a DOCX won't be "seen" in project knowledge; export them as PDF or attach them in the chat. (helper's inference)

#### B5. Search mode (RAG) for large projects: what's new beyond the 31 October notes
- **What it says:** The 31 October notes already cover the switch to search (see `Files, memory and organization.md`, B3). New detail: search mode is for paid plans only; it can expand capacity "by up to 10x"; a visual indicator shows when it's on; it can switch back to loading everything if knowledge shrinks; you can't control when it's used; it works with web search, extended thinking and Research. Claude 101 adds that Claude uses file names to understand and find the right information, so name files descriptively, keep related files in one project, and name the document in your question (its sample question starts by naming a specific report).
- **Source:** Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015 ("Updated over a week ago"); Claude 101, "Introduction to projects", "How projects handle large knowledge bases" and the "Pro tip" (as B1). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current.
- **Bears on:** File names act as an index in large projects: "Chapter 4 notes – Reconstruction.pdf" beats "notes3.pdf". (helper's inference)

#### B6. Chats in one project don't share full context, but project memory and chat search do carry some of it
- **What it says:** The support article and the Claude 101 video say context isn't shared across chats in a project unless it's added to the project knowledge. But each project also has its own memory (G1), and chat search inside a project covers only that project's chats (searches outside projects cover all non-project chats). Memory can be turned off for one chat from the "+" menu before the first message; a chat started that way in a project uses neither account nor project memory.
- **Source:** How can I create and manage projects?, https://support.claude.com/en/articles/9519177, "Project knowledge and instructions" and "Memory"; Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "Chat search" and "Project-specific memory" ("Updated this week"); Claude 101, "Introduction to projects", video transcript (as B1). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current; see "Where sources disagree" for how the two statements fit together.
- **Bears on:** Decisions reached in one chat reliably reach the next chat only if they're written into project knowledge (or a file); memory and search may bring them back, but not word for word or every time. (helper's inference)

#### B7. Sharing (Team and Enterprise): two permission levels; chats stay private
- **What it says:** On Team and Enterprise, a project can be private or visible to the whole organization. Shared members get "Can view" (see contents, knowledge and instructions, and chat, but not edit) or "Can edit" (change instructions and knowledge, manage members). Sharing a project does not share its chats: chats stay private unless shared by link, and a shared link is a snapshot. Admins can turn sharing off; projects already shared stay shared, and people who already have access keep it (public projects become private). Archiving keeps sharing settings and members.
- **Source:** Manage project visibility and sharing, https://support.claude.com/en/articles/9519189 ("Updated this week"); What are projects?, https://support.claude.com/en/articles/9517075 ("Updated over a week ago"); Claude 101, "Collaboration features" (as B1). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current. Not available on personal plans.
- **Bears on:** On a personal plan, sharing a project with a classmate or teacher isn't possible; a shared artifact or exported file is the route. (helper's inference)

#### B8. Project files are cached, so reusing them costs less (and possibly not after a long break)
- **What it says:** "Content in projects is cached and counts less against your limits when reused." Uploading core documents to a project once, then asking many questions, uses less of your limit than re-uploading each time. Caches expire after inactivity, so the first message after a long break counts the project content in full again. The advice: use projects for anything you'll reference more than once.
- **Source:** Usage limit best practices, https://support.claude.com/en/articles/9797557, project section ("Updated over a week ago"). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current, but the page may be changing: two re-fetches on 9 November 2026 (by this helper) returned the "counts less" wording plus two sentences saying caches expire after inactivity and that after a long break the first message counts the content in full again, dated "Updated over a week ago". The separate checker, the same day, saw wording saying cached content doesn't count against limits at all, no expiry sentences, and "Updated over 2 weeks ago". Treat the exact wording and the expiry rule as unsettled (see "Where sources disagree").
- **Bears on:** A project is also the cheaper way to work with the same sources across many chats. (helper's inference)

### C. Cowork projects and plain working folders

#### C1. The working folder is the most important setup choice: pick the smallest one that holds everything
- **What it says:** Pointing Claude at a folder gives it read and write access to everything inside: it can open, edit, create and organize files, and it saves finished work back there. The Academy exercise teaches choosing "the smallest folder that still contains everything the task requires": Desktop, Downloads or a whole Documents folder are too broad (other clients' files, personal files). The safety lesson adds: use a dedicated working folder, not a catch-all; move or copy in what's needed; back up anything irreplaceable somewhere Cowork can't reach; test new workflows (especially scheduled ones) on copies first. Claude always asks before permanently deleting a file.
- **Source:** Academy course Introduction to Claude Cowork, lesson "Setting up Claude Cowork", https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up, "Pointing Claude at a folder" and "The permissions model" (undated); lesson "Best practices for working safely", https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Set up so mistakes can't reach what matters" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current.
- **Bears on:** One folder per piece of work (one paper, one project) is the pattern Anthropic teaches; pointing Claude at a parent folder holding every school subject widens what it can change. (helper's inference)

#### C2. A plain folder without a project: folder instructions give it standing context
- **What it says:** Without a project, a Cowork task can still work in a folder you select. Folder instructions add project-specific context when you select a local folder on desktop, and Claude can update them on its own during a session. The Cowork product guide says they live in the desktop app's Customize panel and that Claude updates them as it learns how you work. The 31 October notes already record the basic point (see `Skills.md`, finding 24). No first-party page found says what file format folder instructions use or where on disk they're stored (see "What first-party sources don't cover"). The Academy lesson says that outside a project, each session starts fresh apart from global instructions (C3).
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190 ("Updated this week"); Claude Cowork product guide, chapter "Getting started", https://claude.com/resources/guides/claude-cowork-product-guide/getting-started (undated, © 2026); Academy, "Standing context: Global instructions and projects", https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context (undated). Read 9 November 2026.
- **Kind:** Support article; Anthropic guide; Academy course lesson
- **Current?** The product guide's "Settings > Claude Cowork" location for global instructions is out of date (they've moved to Instructions for Claude, F1), so its folder-instructions location may be too.
- **Bears on:** Because Claude can edit folder instructions itself, it's worth re-reading them now and then to catch rules you didn't write. (helper's inference)

#### C3. A Cowork project holds instructions, scheduled tasks, context (folders and links) and memory that Claude builds
- **What it says:** The Academy lesson's summary: "Global instructions cover you. Projects cover what you're working on." A project is tied to one stream of work. Inside it are three things you set up (instructions scoped to the project; scheduled tasks that run with the project's context; context, meaning folders or links every conversation can reach) and one Claude builds: memory from conversations inside the project. The lesson calls memory the real difference a project makes: outside a project, each session starts fresh apart from global instructions; inside one, the next task opens with last week's decisions and what's still open. The Cowork docs list the same items plus a description (which Dispatch reads, C7) and "Projects from Chat" (linked chat projects whose knowledge the Cowork project can draw on).
- **Source:** Academy, "Standing context: Global instructions and projects" (as C2), section "Projects: a scoped workspace for a stream of work"; Organize work with projects, https://claude.com/docs/cowork/guide/projects, "What a project holds" (live doc); Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274, "What a project includes" ("Updated over a week ago"). Read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs; support article
- **Current?** Current.
- **Bears on:** The Academy examples (a client account, a recurring deliverable, a launch) map onto school work as a class, a recurring assignment type, or one big project. (helper's inference)

#### C4. Three ways to start a Cowork project, and what each copies
- **What it says:** Start from scratch (an empty project with a new folder), use an existing folder (the folder becomes the project's working directory), or import a claude.ai project (search for one chat project; bulk import isn't supported; its files and instructions are copied over). The Academy lesson says to choose whichever makes setup easiest and that folder, instructions and connectors can all be changed later. Dragging files into a project copies single files into the project's first folder and mounts dragged folders as extra project folders; Claude reads individual files up to 50 MB. On archiving, the two pages differ: the Cowork docs say archiving removes the project from your list and deletes its metadata (name, instructions, links, memory); the support article says the metadata is removed from the app's view but not removed locally. Both say files and folders on your computer aren't touched.
- **Source:** Organize work with projects (Cowork docs), "Create a project", "Work inside a project", "Archive a project" (as C3); support article 14116274, "Creating a project" (as C3); Academy lesson (as C2), "Three ways to start a project". Read 9 November 2026.
- **Kind:** Anthropic docs; support article; Academy course lesson
- **Current?** Current, apart from the archiving difference. The Claude Desktop release notes (Cowork section) for 3 November 2026 record a fix for a bug where adding files while creating a project from an existing folder could empty or replace a file already in that folder.
- **Bears on:** If archiving does delete the project's memory (as the docs say), anything learned there that matters should already be in a file in the folder before you archive. That bug fix is one more reason to back up a folder before turning it into a project. (helper's inference)

#### C5. Where a Cowork project lives is changing: from your computer only to your Claude account
- **What it says:** The Cowork docs page says: "Projects live on your computer." They aren't synced to the cloud or shared, and a comparison table marks Cowork projects as not shareable. The newer support article says Claude Desktop now moves projects created from a computer folder into your Claude account automatically. Name, description, instructions (including Google Drive links) and a copy of memory move; folders, files and earlier sessions stay on the computer, and nothing is uploaded or deleted. If the project was linked to a chat project, its description and instructions go into that chat project instead. On Team and Enterprise this happens once "Chat and Cowork unified" is on; until then, folder-created projects stay on the computer. The support article also says Cowork projects can be shared on Team and Enterprise with "Can view" or "Can edit" access, just as chat projects are.
- **Source:** Organize work with projects (Cowork docs), intro and comparison table (as C3); Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274, sections "Local projects moved to your Claude account", "Sharing", "Current limitations" (as C3). Read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** The two pages conflict; the support article describes the newer behavior (see "Where sources disagree").
- **Bears on:** A project's instructions may end up stored in two places (the account and a linked chat project). After the move, check which copy Claude actually reads. (helper's inference)

#### C6. Cowork now runs in the cloud by default; your folders are reached through the desktop app
- **What it says:** Cowork sessions run on Anthropic's servers in an isolated sandbox, and sessions and files are saved to your account. Local folders, the built-in browser and computer use need the desktop app open and connected; work on local files is processed on Anthropic's servers. On Pro, Max and Ultra, fully local sessions remain only for tasks started before 6 October 2026 (the architecture overview gives the year; the getting-started article says only "before October 6"). Cloud sessions keep running when the app is closed or the computer sleeps. Scheduled tasks run in the cloud; the getting-started article says they don't need your computer awake or the app open, while Claude 101 adds that if a task uses files on your computer, the desktop app must stay open so Claude can reach them. A task started from the web or phone can reach connectors but not local folders.
- **Source:** Get started with Claude Cowork, https://support.claude.com/en/articles/13345190, passages on cloud sessions, local access and scheduled tasks ("Updated this week"); Claude Cowork architecture overview, https://support.claude.com/en/articles/14479288 ("Updated over a week ago"); Academy, "Setting up Claude Cowork" (as C1), "Cloud-based files behave differently"; Claude 101, "How you'll work with Claude on your desktop" (as A2). Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current. The 31 October research touches this (see `Hooks, permissions and hard rules.md`); the 6 October cutoff is the new detail here.
- **Bears on:** A folder-based project is only fully usable from the computer that holds the folder; from a phone, Claude sees the project's instructions and connectors but not the folder. (helper's inference)

#### C7. Dispatch sends background work into a project, choosing by the project's description
- **What it says:** Dispatch is one long-running conversation in Cowork that splits an outcome into child tasks, each run as its own Cowork or Code session. Knowledge work goes to the Cowork project you name, or your default project; if you don't name one, Dispatch lists what's available and chooses, and the project's description is what it reads when choosing. Child tasks pick up the project's folders, instructions and memory. A permission request a child task forwards to you is automatically denied after ten minutes without an answer. You can start Dispatch from the phone; the work runs on your desktop, which must stay awake with the app open.
- **Source:** Run tasks in the background with Dispatch, https://claude.com/docs/cowork/guide/dispatch.md (live doc); Organize work with projects (Cowork docs), "What a project holds" and "Work inside a project" (as C3); Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823, "Current limitations" ("Updated over a week ago"). Read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** Partly in flux: the Dispatch doc requires Pro or Max and the desktop app, while the unified-experience article lists, as a current limitation, that Dispatch isn't available to new users.
- **Bears on:** For Cowork projects the description isn't decoration: it's how a background agent decides where work goes, so a clear one-line description per project helps routing. Contrast chat projects, where Claude never sees the description (B1). (helper's inference)

#### C8. Anthropic's recurring pattern: one folder per kind of work, then save it as a project if it repeats
- **What it says:** The two Academy use cases read here end setup with the same advice (search snippets show more use cases with similar wording, such as account research, design specs and legal research, but those pages weren't read): put the files for the task in one folder, point Cowork at it, and if you do the task regularly, create a Cowork project from that folder so the template, instructions and memory stay with it. The research example puts the discussion guide, participant roster and raw transcripts in one study folder; one of its prompt tips is "Let the folder supply the context. Every transcript is read; nothing depends on memory." The Daily bookends use case has each run write a dated file (`YYYY-MM-DD.md`) into a Daily folder, so the evening run reads what the morning run planned and Monday's run can look back over the week; context builds up without you explaining it again.
- **Source:** Academy use case "Synthesize user interviews into findings", https://academy.claude.com/use-cases/uxr-synthesis, "Set your working folder" and "Why this works"; Academy use case "Daily bookends", https://academy.claude.com/use-cases/morning-evening, "Set your working folder" and "Why this works" (both undated). Read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current.
- **Bears on:** Two habits carry to any project. Keep the sources in the folder rather than trusting memory. Have each session write a dated note the next session reads. Both work the same in a plain folder or a project. (helper's inference)

### D. Claude Code: the new "projects" and plain project directories

#### D1. The redesigned project is one conversation that runs parallel "threads", with a Library of files
- **What it says:** In the new project type, you describe what needs doing in one ongoing conversation; Claude, acting as coordinator, starts a separate session (a "thread") for each task, runs them in parallel (usually in the cloud), and reports back. An Overview pane groups threads by state (Ready for review, Waiting on you, Working, Landing, Idle, Resolved). A Library tab holds the files you add and the files threads produce. It's in public beta on Pro and Max at claude.ai/code, the desktop Code tab and the Claude mobile app (not the terminal CLI, the VS Code extension or the JetBrains plugin), and not on Team or Enterprise yet. The rollout started with accounts that have used cloud sessions and have no existing chat or Cowork projects; if the New project button reads "Get started" instead, you must first upgrade or archive the existing claude.ai projects it lists. The "What are projects?" article says existing chat and Cowork projects for some Pro, Max and Ultra users are being moved to this version, with instructions, files, full chat history and scheduled tasks carried over: "Nothing is lost or deleted in the move." Users active in the last 30 days get an email first. Other chat and Cowork projects stay as they are for now. Anthropic's launch post (17 September 2026) frames the design as "from folder to conversation" for multi-part work that takes more than one reply.
- **Source:** Let Claude coordinate ongoing work with Projects, https://code.claude.com/docs/en/claude-projects, intro note, "How a project is organized", "See what needs you in Overview" (live doc); What are projects?, https://support.claude.com/en/articles/9517075, "The new version of projects (beta)" ("Updated over a week ago"); Projects redesigned: from folder to conversation, https://claude.com/blog/projects-redesigned (17 September 2026). Read 9 November 2026.
- **Kind:** Anthropic docs; support article; news (blog)
- **Current?** Current; beta, with a waitlist. Not in the 31 October notes.
- **Bears on:** If a chat project is migrated, the way it works changes (a coordinator and threads instead of separate chats), so instructions written for the old style may need a second look. (helper's inference)

#### D2. In a Code project: memory for project notes, instructions for the brief, CLAUDE.md for each repository
- **What it says:** Every cloud thread starts with the project's repositories and files, its instructions and its memory, each repository's root `CLAUDE.md` (not subfolder `CLAUDE.md` files, path rules, skills, `.claude/settings.json` or `.mcp.json`), your claude.ai connectors, and a cloud environment. Project memory is a set of files Claude writes (requirements, decisions, pitfalls), with a MEMORY.md index every cloud thread reads at start; you can read, edit and delete them in Project settings > Memory. Project instructions (up to 16,000 characters) go to every new thread and the coordinator. The page's rule: put instructions about a repository in its `CLAUDE.md` and notes about the project in project memory. When you correct a thread, also tell Claude to remember the correction so later threads start with it. A thread run on your own computer gets the instructions but not the memory files.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), sections "How a project is organized", "Give a project standing context", "What threads pick up from your repositories", "Run a thread on your own computer". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** This is the clearest first-party split of three layers: the brief (instructions), what's been learned (memory files), and rules tied to one body of material (`CLAUDE.md`). The same split works by hand in any folder: a short instructions file, a notes or decisions file, and per-folder rules. (helper's inference)

#### D3. When a Code project fits, and when something else fits better
- **What it says:** A project is worth creating when the work has a goal that lasts longer than one session and keeps producing new tasks. Examples: one goal across many repositories; an area you keep feeding (bugs pasted in as they arrive); a build bigger than one session (its sample: build what a spec file describes); and work that isn't code (a folder of documents you keep asking new questions of, with write-ups landing in the Library). Something else fits better for one task that fits in a session (start a single session), work where every task needs your own machine (local sessions), one task on a schedule with no conversation around it (a scheduled task alone), or several people steering together (Claude Tag).
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), sections "When to use a project" and "When something else fits better". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** The test (outlasts one session, keeps producing tasks) is a good general rule for whether any piece of work deserves its own project. (helper's inference)

#### D4. Scope a Code project to one stream of work, and run a small first batch before sending more
- **What it says:** Scope the project to one stream of work you'll keep adding to (the page's advice for the New project dialog). In general, add the repositories most tasks need rather than every one the work might touch. For a project that spans many repositories (one feature across server, web, mobile and desktop code), add the one or two that nearly every task touches and name the others in the instructions, so threads pull them in only when needed. Before sending a batch: (1) write project instructions; (2) send one small piece of real work and read how the thread reports back; (3) check thread model and effort (a new project runs every thread on Opus at high effort, which uses the plan fastest); (4) ask Claude to propose threads before starting them and to run only a few at a time, and drop those limits once threads come back right. When several threads go wrong the same way, the cause is usually one gap in the setup: fix it once in instructions or environment, then resend.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Start a new project from scratch", "Decide which repositories to add", "Your first batch", "Threads guessed or stalled instead of asking". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** "Test one, then scale" applies to any new project setup: run one real task, check it, fix the instructions, then hand over more. (helper's inference)

#### D5. What a project brief should say, and why preferences said in chat aren't hard limits
- **What it says:** A useful brief covers what the project is for; where the work happens; how a thread checks its own work before calling it done; what to do when something it needs is missing; and what needs your go-ahead first. The page's sample brief (sample text, about an API latency project) tells threads that if they can't reach something they need, they should say exactly what's missing and stop, rather than substitute or guess. Preferences you tell Claude in the conversation (for example, run at most two threads) are saved to project memory and followed, but they aren't enforced settings, so a limit given this way isn't a hard cap; put a rule in project instructions when you want it worded exactly and applied from the start.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Write project instructions" and "Tune how Claude runs a project". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** The five headings work as a template for any project's instructions, including non-code ones. The stop-and-say-what's-missing line is directly useful where invented facts would do harm. (helper's inference)

#### D6. Files in a Code project are copies: changes on your computer don't reach the project until you re-upload
- **What it says:** Uploads are copies. A change made on your computer afterward doesn't reach the project until you upload the file again and choose Replace. Limits: up to 100 files and 2 GB per pick on the Library tab (single files up to 480 MB); files over 30 MB are skipped in the New project dialog; an added folder brings only its first 100 files up to 200 MB (no files over 30 MB, no hidden files); a project holds up to 10 folders and Google Drive folders combined.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Add files and folders". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** Copy-based knowledge goes stale silently; a Cowork working folder reads files in place. No cited page says the same about chat project uploads, but they're uploaded files too, so they likely behave as copies, except documents linked from Google Drive, which Claude 101 says can be linked directly. If the files change often, a live folder (or a linked source) keeps Claude current with less effort. (helper's inference)

#### D7. You don't manage context in a Code project; anything that must survive goes in project memory
- **What it says:** Threads compact automatically, and the coordinating conversation works from recent messages, recent threads and project memory rather than its full history, so it can keep going as long as the project runs. The page's advice: "Put anything that must never be dropped in project memory."
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Choose models and let Claude manage context". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** Same principle as the 31 October notes on compaction (`Files, memory and organization.md`, A7 and C6): what must survive has to be written somewhere durable, not left in the conversation. (helper's inference)

#### D8. Limits of Code projects: one owner, no sharing, no merging, and delete is permanent
- **What it says:** A project belongs to one user and can't be shared; thread transcripts can't be shared either. A thread can't be moved to another project; two projects can't be merged. Delete permanently removes the project, its threads, memory and files (GitHub branches and pull requests stay). A cloud thread's sandbox can fail to resume, losing uncommitted changes, so ask Claude to commit and push on long tasks. Usage: each thread is a full session, the coordinator uses tokens too, and there's an enforced cap of 200 new threads per day. A project uses nothing while idle only if it has no running threads, no watched pull requests and no new messages: an idle thread watching a pull request wakes up and uses your plan again when CI fails or a review comment arrives.
- **Source:** Let Claude coordinate ongoing work with Projects (as D1), "Limitations", "Pause, archive, or delete a project", "Usage and cost". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** Since projects can't be merged or split after the fact, the scoping choice at creation matters more than in a chat project. (helper's inference)

#### D9. Plain Claude Code project directories: CLAUDE.md levels, and when to add a rule
- **What it says:** Outside the new projects, a Claude Code "project" is just a folder with `CLAUDE.md` files. They stack from broad to narrow: managed policy (organization), user (~/.claude/CLAUDE.md, all your projects), project (./CLAUDE.md, shared through git), local (./CLAUDE.local.md, just you) and subfolder files that load when Claude reads that subfolder. They're concatenated, not overridden. The 31 October notes cover this in depth (see `Files, memory and organization.md`, A1 to A4). New here: the memory page's triggers for adding a line (Claude makes the same mistake twice; you type the same correction you typed last session; a new teammate would need it), and the support article's upkeep habits: review after `/init`, add a rule when Claude gets something wrong twice, update when conventions change, and a "Quarterly skim — delete anything stale, since outdated instructions are worse than none."
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, scope table and "When to add to CLAUDE.md" (live doc); Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240 (updated 15 April 2026), section "How often to update it". Read 9 November 2026.
- **Kind:** Anthropic docs; support article
- **Current?** Current. Another research helper covers Claude Code in depth.
- **Bears on:** The same-correction-twice trigger works for any instruction layer, not only CLAUDE.md. (helper's inference)

### E. Claude Science projects and Claude Tag channels

#### E1. Claude Science: a project groups research sessions, with instructions, persistent folder permissions and local files
- **What it says:** Claude Science is a separate desktop app (beta, Pro and up) for research and analysis in any field, including physics and engineering. "A project groups related sessions and the artifacts they produce." Projects carry custom instructions read at the start of every session, and folder permissions granted inside a project persist across its sessions. Each session has its own workspace folder. Files stay on your computer and don't follow you to another computer. Folder and network-host grants last until you revoke them; only the cards for running code, using a connector tool, using a saved credential and running a remote job offer the scopes once, this conversation, "This project", or global. Memory saves short facts about you, your projects and files in a local database on your computer (not synced to Anthropic), with a per-session off switch; but facts Claude recalls for a session are sent to Anthropic as part of that session's conversation. Results are saved as versioned artifacts, and a reviewer can check claims against the work that actually ran.
- **Source:** Core concepts, https://claude.com/docs/claude-science/core-concepts.md, "Projects and sessions", "Files stay on your computer", "Permission cards", "Memory" (live doc); Claude Science overview, https://claude.com/docs/claude-science/overview.md (live doc, beta). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (beta).
- **Bears on:** For a data-heavy physics or engineering project, the "This project" scope means you can approve running code once per project rather than per chat; folder grants already last until revoked. (helper's inference)

#### E2. Claude Tag: the channel is the workspace, with channel memory, channel instructions and one thread per task
- **What it says:** In Claude Tag, access and memory are set per channel. Each channel keeps its own notes. Workspace notes saved from public channels are read in every channel; a private channel reads them but can't add to them. Channel instructions (set on the channel's Configure page) rank above channel memory. A thread locks in its skills, plugins and instructions when it starts, so start a new thread after changing configuration. Habits page: start a new thread for each new task; keep follow-ups in the same thread; "One channel per project"; and when more than one surface would work, prefer a channel, because work there compounds and teammates can find it.
- **Source:** How Claude Tag works, https://claude.com/docs/claude-tag/concepts/how-it-works.md, "Channel access" and "Channel and workspace memory" (live doc, public beta); Good habits for working with Claude Tag, https://claude.com/docs/claude-tag/users/good-habits.md, "Start a new thread for a new task", "Pick the right surface", "Configure Claude for a channel", "Keep thread count and review rate matched" (live doc, public beta). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current; public beta, Team and Enterprise only.
- **Bears on:** One container per project and one conversation per task is Anthropic's advice in Tag, and it matches its advice elsewhere (H1). (helper's inference)

#### E3. Tag's table of where a fix should go: memory, CLAUDE.md, channel instructions, skill, or workspace instructions
- **What it says:** When Claude gets something wrong, the Tag habits page says where to put the fix depends on who should benefit. How this channel should behave (format, tone): channel memory. Conventions for one repository: that repository's `CLAUDE.md`. Standing rules for this channel that should outrank memory: channel instructions. A correction for this channel you don't want to raise in the channel itself: managed instructions, written from a private managing channel (an Owner or Tag admin sets this up). How to use a tool or follow a process everywhere: a skill. Rules across many channels: workspace or Slack instructions set by an admin. The same section adds that a `CLAUDE.md` is guidance while a required status check is a gate. Separately, under "How much detail to give", the page says actions Claude must not take should be enforced outside the conversation (repository permissions, branch protection, required checks).
- **Source:** Good habits for working with Claude Tag (as E2), sections "Teach Claude something that sticks" and "How much detail to give". Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (public beta).
- **Bears on:** This is the most complete first-party table of where a rule should go, and it maps onto any setup: memory for preferences, a folder's instructions file for that folder's conventions, project instructions for project-wide rules that must win, skills for processes used everywhere. (helper's inference)

#### E4. A channel of your own as a personal workspace
- **What it says:** The Tag docs suggest a Slack channel with just you and Claude for work that belongs to no team channel. Tell Claude how the channel should behave and ask it to remember (sample text: "remember for this channel: keep replies short, and format digests as tables"). Schedule digests of where open threads stand. Forward commitments there and have a weekly sweep list what isn't done. Before time away, pin a handoff message saying where each piece of work stands. Compared with a one-to-one DM, the channel runs on the connections an admin set for it, bills usage to the organization, builds channel memory that later threads use, and is easy to hand to a teammate. The DM runs on your own claude.ai connectors, bills usage to your seat, and sits outside channel memory. Claude Tag is only on Team and Enterprise plans.
- **Source:** Work from your own channel, https://claude.com/docs/claude-tag/users/use-cases/your-own-channel.md (live doc, public beta). Read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (public beta).
- **Bears on:** The pinned-handoff and weekly-sweep ideas are surface-independent: a pinned status note plus a scheduled review work in a Cowork project too. (helper's inference)

### F. Levels of instructions and how they stack

#### F1. In Chat and Cowork there are four levels: organization, your profile (global), project, folder; skills load on demand
- **What it says:**
  - **Organization instructions** (Team and Enterprise, set by Owners): apply in every conversation across the organization; up to 3,000 characters; up to an hour to take effect.
  - **Instructions for Claude** (your profile; called global instructions in older Cowork): apply to every conversation and task. Under the unified experience, Cowork's "Global instructions" setting is now part of "Instructions for Claude" in Settings > Your Claude.
  - **Project instructions**: apply only inside that project, "on top of your global ones" (Customize Claude tutorial).
  - **Folder instructions**: apply when you select a local folder in Cowork (C2).
  - **Skills**: load only when relevant (see `Skills.md`, finding 24 for the "general rules vs repeatable process" split).
- **Source:** Academy tutorial "Customize Claude", https://academy.claude.com/tutorials/customize-claude-cowork, "Instructions" (undated); Set organization instructions, https://support.claude.com/en/articles/14546867 (dated 31 August 2026); Understanding Claude's personalization features, https://support.claude.com/en/articles/10185728 ("Updated over 2 weeks ago"); Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823, "Instructions" (as C7); Get started with Claude Cowork (as C2). Read 9 November 2026.
- **Kind:** Academy tutorial; support article
- **Current?** Current. The move of Cowork global instructions into Instructions for Claude is the main change.
- **Bears on:** Anything in the profile instructions reaches every project, including unrelated ones. Subject-specific rules (a paper's citation style, a lab's units) belong at project or folder level. (helper's inference)

#### F2. Only one ranking is documented: organization over individual
- **What it says:** "When both are set, organization instructions take precedence." In a direct conflict, Claude favors the organization instruction. Individual instructions still apply to anything the organization's don't cover. The page warns this ranking relies on prompt-level instructions, so behavior may vary in rare direct conflicts. Its tips: keep them short and specific, don't let the organization instructions contradict each other (if they do, Claude may follow neither reliably), test in a new conversation after saving, and remove outdated ones periodically. The personalization article says profile instructions, project instructions and skills can be used "independently or in combination", but gives no ranking among them. In Claude Tag, the only other stated ranking is channel instructions over channel memory (E2).
- **Source:** Set organization instructions (as F1), "How organization and user instructions interact" and best practices; Understanding Claude's personalization features (as F1). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current.
- **Bears on:** Since no page says whether project instructions beat profile instructions, the safe design is to avoid conflicts between levels rather than rely on one winning. (helper's inference)

#### F3. What goes in global instructions versus a project
- **What it says:** Global instructions cover who you are and what you do, your shorthand and acronyms, and how you like output delivered (format, length, tone). They don't have to be complete at the start: corrections you keep giving (the lesson's examples: lead with the bottom line; no Oxford commas) are candidates to add. The lesson's starter template is sample text: role, main streams of work, shorthand, usual deliverables, and a preference for concise updates that lead with the recommendation. Project instructions are like global ones but scoped to one stream of work (sample: what the project is for and what it produces each week).
- **Source:** Academy, "Standing context: Global instructions and projects" (as C2), sections "Global instructions" and "Try it now"; Academy, "Getting started with Claude" (as B2), "What Claude remembers". Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current.
- **Bears on:** A student version maps directly: who you are and how you like answers in global; each class's or project's rules in its project. (helper's inference)

#### F4. Projects store knowledge; skills perform tasks; projects are bounded, skills go everywhere
- **What it says:** Claude 101: "projects store knowledge, skills perform tasks." Projects are knowledge hubs (reference material across all chats in the project); skills encode the steps of a repeatable process and apply when invoked. They combine: a skill can use knowledge stored in a project. The skills tutorial adds: "Projects are bounded, and whatever context you upload to a project only exists there." Skills work in any chat, inside or outside projects. Use projects for work with accumulating context (a research project, a launch), skills for repeatable procedures, both when work needs both. Custom instructions are for general preferences; skills can hold far more detail and load only for their kind of task.
- **Source:** Claude 101, lesson "Working with skills", https://academy.claude.com/courses/claude-101/working-with-skills, "Skills vs. Projects" (undated); Academy tutorial "Teach Claude your way of working using skills", https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills, "Where Skills fit into how you work with Claude" (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Current; complements `Skills.md`, finding 24.
- **Bears on:** A process used across several projects (a way of reviewing an essay, a lab-report format) belongs in a skill, not copied into each project's instructions, where copies drift apart. (helper's inference)

### G. Memory across Chat, Cowork and projects

#### G1. Project memory: new details beyond the 31 October notes
- **What it says:** The 31 October notes cover the basics: each project has its own memory and uses account memory too, unless "Use account memory" is off (`Files, memory and organization.md`, B1). New or newly found details:
  - Memories made in a project are saved to that project, but if you have memory turned on, Claude can reference them in chats outside projects too.
  - Deleting a project deletes its memory (including under a data retention period that covers projects); "Reset memory" deletes all memory, project memories included.
  - Pausing memory keeps existing memory but stops using it and making new entries.
  - Sensitive topics (health, religion, politics and similar) aren't saved by default.
  - In most Team and Enterprise organizations created on or after 31 October 2026 (Pacific Time), memory starts on for each member.
  - While the unified experience is on, an organization's custom retention period for chats also applies to memory, except project memory.
- **Source:** Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "Project-specific memory", "Memory", "Plans", "Data retention" ("Updated this week"); How can I create and manage projects?, https://support.claude.com/en/articles/9519177, "Memory" (as B1). Read 9 November 2026.
- **Kind:** Support article
- **Current?** Current. The earlier research read this article on 31 October ("Updated today"); whether these details were added afterward can't be told from the page. (helper's inference)
- **Bears on:** "Use account memory" off is the way to keep one project's details from leaking into general chats, and vice versa. (helper's inference)

#### G2. Cowork memory: what carries reliably is what you set up deliberately
- **What it says:** The Academy lesson says Claude's own memory applies in Cowork tasks too, but the context that carries reliably is what you set up deliberately: global instructions and projects (already noted in `Files, memory and organization.md`, B2). The memory article says memory is shared between chat and Cowork only when Cowork runs in the cloud; local sessions don't use it; the memory setting is set when a task starts and can't be changed later. The "one Claude" article (under its list of what's in a new place) says memory from Cowork tasks that ran only on your computer stays with those tasks. A Cowork project's memory carries across tasks in that project, not to other projects. The Cowork docs say archiving a project deletes its memory, though the support article says archived metadata isn't removed locally (C4). Moving a local project to your account copies its memory (C5).
- **Source:** Academy, "Standing context: Global instructions and projects" (as C2), "Onboard your new collaborator"; support article 11817273 (as G1), Cowork section; support article 14116274 (as C3), "Memory"; support article 16761823 (as C7), "What's in a new place". Read 9 November 2026.
- **Kind:** Academy course lesson; support article
- **Current?** Current, but the pages describe a product mid-merge (see "Where sources disagree").
- **Bears on:** Anything that must be known at the start of every session should be in instructions or a file in the folder, not left to memory. (helper's inference)

#### G3. Anthropic's new memory research: keep the always-loaded layer small, check notes against the originals, quote key terms word for word
- **What it says:** A research post published 6 November 2026 describes a hierarchy: raw transcripts (searchable log), memory notes, memory representations such as wikis, and injected context loaded every session. Findings:
  - With a persistent memory folder, Opus 5 rose from 0.564 to 0.828 on a database task.
  - In a game test, Sonnet 3.7 wrote 413 memory files across 225 folders, whose detailed records of changing state went stale; Fable 5 wrote nine files in two folders, saving only what it had to work out (strategy, tested rules).
  - One wrong note sent Claude down the same wrong route three times until "dreaming" (an offline review) checked it against the transcript and fixed it.
  - In a contract test, a shared table kept only 41 of the 57 facts (72%). After each contract got its own wiki page, written by a single agent quoting the terms word for word, all 57 facts survived and 100% of the grading criteria could be met, up from 72%.
  - The post's own principles: the top layer of the memory hierarchy "has to stay relatively small"; dreaming lets Claude test notes against the original transcripts, focused on information likely to change; and combining representations such as wikis with search can sometimes work well. The one-page-per-item finding comes only from the contract test.
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory (published 6 November 2026). Read 9 November 2026.
- **Kind:** Research
- **Current?** New since 31 October; tested on Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5. Its main audience seems to be people building agents. (helper's inference)
- **Bears on:** The contract result (one page per item, terms quoted word for word) supports keeping each source's exact words in its own file rather than merging many sources into one summary file. (helper's inference)

#### G4. Each container keeps memory in a different place, so memory doesn't move between them
- **What it says:** Chat and Cowork memory is stored in your account as topics. Code project memory is a set of files with a MEMORY.md index, separate from Claude Code's own auto memory and from `CLAUDE.md`. Claude Science memory is short facts in a local database on your computer, not synced. Claude Tag memory is notes per channel plus workspace notes.
- **Source:** Support article 11817273 (as G1); Let Claude coordinate ongoing work with Projects (as D1), "Give a project standing context"; Core concepts (Claude Science) (as E1), "Memory"; How Claude Tag works (as E2), "Channel and workspace memory". Read 9 November 2026.
- **Kind:** Support article; Anthropic docs
- **Current?** Current.
- **Bears on:** Working on one project across two surfaces (say, Chat and Claude Science) means two memories that never see each other. Files you keep yourself are the only shared layer. (helper's inference)

### H. How many projects, how to scope them, keeping them current, and school or personal use

#### H1. Start focused: one project per stream of work, related files together
- **What it says:** Claude 101's first best practice: "Start focused, then expand": begin with one specific use rather than one project for everything, and add content as you go. Keep related files in the same project so Claude can connect them. The Cowork lesson ties a project to one specific stream of work. The Code docs say to scope a project to one stream of work you'll keep adding to (D4). The Tag habits say "One channel per project" (E2). The financial-services tutorial gives a concrete split: a separate project for each deal or investment thesis, with clear naming conventions.
- **Source:** Claude 101, "Introduction to projects", "Best practices for projects" (as B1); Academy, "Standing context" (as C2); Academy tutorial "Claude for financial services overview", https://academy.claude.com/tutorials/claude-for-financial-services-overview, "Tips for organizing financial projects" (undated); Code projects doc (as D1); Tag good habits (as E2). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; Anthropic docs
- **Current?** Current.
- **Bears on:** One project per class, paper or app, rather than one "school" project, matches every first-party source found. (helper's inference)

#### H2. Reasons to split or keep separate are built into the products
- **What it says:** No page gives a rule for when to split a project. But several product facts act as boundaries. A project's knowledge "only exists there" (F4). Chat search inside a project covers only that project (B6). Project memory isn't shared with other projects, and "Use account memory" can isolate it fully (G1). A Cowork folder is the boundary of what Claude can read and change (C1). Code projects can't be merged later (D8).
- **Source:** As cited in F4, B6, G1, C1, D8. Read 9 November 2026.
- **Kind:** Anthropic docs; support article; Academy
- **Current?** Current.
- **Bears on:** Split when two pieces of work shouldn't see each other's files or memory, or need different rules. Keep together when one needs the other's sources. A process shared between them goes in a skill (F4). (helper's inference)

#### H3. Keeping knowledge current: review periodically, and know which knowledge is a copy
- **What it says:** Claude 101: keep your knowledge base current, because outdated documents lead to outdated responses; review and update it periodically. The CLAUDE.md article: skim quarterly and delete stale rules. Organization instructions: review and remove outdated ones. Code project uploads are copies, so edits on your computer don't reach them until re-uploaded with Replace (D6). A Cowork working folder is read in place (C1). Chat project uploads are probably copies too, except Google Drive documents linked directly; no cited page says so outright (helper's inference, D6). The new memory research recommends checking notes against their sources, prioritizing what's likely to change (G3).
- **Source:** Claude 101, "Best practices for projects" (as B1); support article 14553240 (as D9); Set organization instructions (as F1); sources in D6, C1, G3. Read 9 November 2026.
- **Kind:** Academy course lesson; support article; Anthropic docs; research
- **Current?** Current.
- **Bears on:** A dated "last reviewed" line in each project's instructions or index makes the review habit visible. (helper's inference)

#### H4. What Anthropic says about school, research and personal projects
- **What it says:** Claude 101's example projects include designing an educational course, a personal finance tracker, a home renovation and research support (centralizing sources so Claude helps synthesize and keep recommendations consistent). The 2025 Claude for Education announcement said Learning mode, which guides reasoning rather than giving answers, worked within Projects, where students could organize their Claude work around specific assignments or topics. The current university support article lists Projects as a feature but doesn't mention Learning mode. The AI Fluency for Students course doesn't mention Projects at all: it has students build a "learning context document" (courses, goals, how they want AI to help, boundaries, school AI policy) to share at the start of future sessions, and keep an ongoing conversation as a learning journal. For research in Cowork, the Academy pattern is one study folder holding sources and guide, saved as a project if the work recurs (C8); Claude Science is the dedicated research workbench (E1).
- **Source:** Claude 101, "Introduction to projects", video transcript and "Example projects to inspire you" (as B1); Introducing Claude for Education, https://www.anthropic.com/news/introducing-claude-for-education (2 April 2025); Use Claude for Education at your university, https://support.claude.com/en/articles/11139144 ("Updated over 3 weeks ago"); Academy course AI Fluency for students, lessons "AI Fluency Framework", https://academy.claude.com/courses/ai-fluency-for-students/ai-fluency-framework, and "AI as a learning partner", https://academy.claude.com/courses/ai-fluency-for-students/ai-as-a-learning-partner (undated). Read 9 November 2026.
- **Kind:** Academy course lesson; news; support article
- **Current?** The Learning-mode-in-Projects claim is from April 2025 and isn't repeated in current pages, so treat it as possibly outdated. The student course predates or ignores projects.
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

- **Where Cowork projects live and whether they can be shared.**
  - The Cowork docs say projects live only on your computer: not synced, not shareable (C5).
  - The support article says folder-created projects are moved into your Claude account automatically (on Team and Enterprise, once unified is on), and that Cowork projects share like chat projects.
  - Likely the docs page is older. Not resolved.
- **Are projects available in Claude Code?** The Cowork projects support article lists, as a current limitation, that projects are "only available in Cowork, not in Claude Code" with support planned. The Code docs describe a Projects feature in the Code tab (beta). The two probably mean different project types (the Cowork kind versus the new coordinator kind), but neither page says so.
- **Does context carry between chats in a chat project?**
  - The project article and the Claude 101 video say context isn't shared across chats unless added to project knowledge.
  - The same article and the memory article say each project has its own memory, and chat search covers the project's chats.
  - Reading them together: full chat context doesn't carry, but memory topics and searchable past chats do (B6). (helper's inference)
- **Does Cowork use memory?**
  - The memory article says only cloud Cowork shares memory with chat; local sessions don't use it. Its legacy section says memory isn't available for Cowork at all.
  - Academy says Claude's memory applies in Cowork tasks too, and Cowork projects have their own memory.
  - Partly covered on 31 October; still not fully resolved.
- **Are project instructions free?** The personalization article says all users (including Free, up to five projects) can use projects, but its "Choosing the right feature" section says project instructions are for paid plans only.
- **Starting a Cowork project from an existing folder.**
  - The docs and Academy say you point the project at a folder you already use, which becomes the working directory.
  - The support article says to pick a file to use as context, then choose a save location.
  - Probably a wording slip in the support article.
- **Dispatch availability.** The Dispatch doc lists Pro or Max with the desktop app; the unified-experience article says Dispatch isn't available to new users (C7).
- **Archiving a Cowork project.** The Cowork docs say archiving deletes the project's metadata (name, instructions, links, memory); the support article says the metadata is removed from the app's view but not removed locally. Both say your folders and files aren't affected (C4).
- **Which plans get the new Code projects.** The "What are projects?" article says select Pro, Max and Ultra subscribers who use Claude Code; the Code docs say public beta on Pro and Max; the launch blog says select Pro and Max subscribers (D1).
- **Do project files count against usage when reused?** On 9 November 2026 this helper's two fetches of the usage best-practices article read "counts less" with sentences on cache expiry after a long break; a separate checker's fetch the same day read that cached content doesn't count at all, with no expiry sentences and a different "Updated" line. The page may be changing or served in two versions (B8).
- **Where folder and global instructions are edited.** The Cowork product guide says global instructions are under Settings > Claude Cowork and folder instructions in the Customize panel; newer support pages put global instructions under Settings > Your Claude > Instructions for Claude (F1, C2).

## What first-party sources don't cover

- **Ranking between profile, project and folder instructions.** Only "organization over individual" (F2) and Tag's "channel instructions over channel memory" (E2) are stated. Searched: "project instructions precedence global instructions conflict" (support.claude.com, claude.com); read the personalization, organization-instructions, Cowork projects and Customize pages. None ranks the middle levels.
- **How folder instructions are stored.** No page says whether Cowork folder instructions are a `CLAUDE.md` or another file, where they're kept, or how they interact with a project's instructions when the folder is part of a project. Searched: "Cowork "folder instructions" CLAUDE.md" (claude.com, support.claude.com, code.claude.com, anthropic.com) and Academy "folder instructions CLAUDE.md Cowork". Results were the getting-started article, the Academy lesson and the product guide, none of which say.
- **How many projects is too many.** No numeric guidance beyond Free's five-project cap and the Code projects' 200-threads-a-day cap. Searched Academy "projects knowledge instructions" and claude.com "projects how to organize work best practices". Only "start focused" and "one stream of work" style advice was found (H1).
- **Students using projects for classes.** Beyond the 2025 education announcement (H4) and a course-design example, nothing current. Searched: Academy "students use projects for a class study course materials" and "learning mode student project study guide"; support.claude.com "learning mode Claude support article students projects". The current university article lists Projects but no how-to; the AI Fluency for Students course doesn't mention Projects.
- **Moving material between container types.** Only chat-to-Cowork import or linking (C4, C5) and cloud-session-to-Code-project ("Move to project") are documented. Nothing covers moving a Cowork project into a Code project, or exporting a project's memory. (Memory import and export exists at account level only, per the memory article.)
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
