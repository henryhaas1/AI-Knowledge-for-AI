# Organizing files and knowledge

How to organize what goes inside a project so Claude works well with it: the working folder, file names and formats, size limits, instruction files, reference material and libraries, drafts and old versions, decision records, what belongs in memory versus files, and how to have Claude tidy a messy folder. It also pulls out the patterns Anthropic's own worked examples (Claude Academy use cases and tutorials) share when they describe a folder or project setup. This matters for any project run with Claude (a history paper, a physics project, a class, a personal project, a coding app): Claude starts each chat knowing only what its instructions, memory and files give it, so how those are laid out decides what it finds, what it trusts and what it misses. Which container to use (a claude.ai project, a Cowork project, a folder, Claude Code) is covered by another file in this set; this file is about the inside.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Every "Bears on" line is the helper's own application of the source to running a project, unless it says otherwise.

This file builds on `Files, memory and organization.md` (31 October 2026, sections A to E) and `Long chats and context.md`. It does not repeat them. Where a point is already there, this file adds only what is new and points to it, for example "see `Files, memory and organization.md`, D4".

## Contents

- Findings
  - A. The working space: one folder or project per stream of work
  - B. File names, formats and size limits
  - C. Instruction files: what goes in, what stays out, how to keep them current
  - D. Reference material and libraries
  - E. Drafts, versions, decisions and archives
  - F. Memory versus files
  - G. Having Claude organize a messy folder
  - H. Patterns shared by Anthropic's worked examples
  - I. Personal projects and routines (added after first check)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. The working space: one folder or project per stream of work

#### A1. Pick the smallest folder that still holds everything the task needs
- **What it says:** In Cowork, choosing the folder is called the most important setup choice for each task, because Claude reads every file inside (Word, Excel, PDF, PowerPoint and more) and saves its finished work back there. The lesson says to choose a folder scoped to one project or stream of work, not the whole Documents folder. Its interactive exercise teaches picking the smallest folder that still holds everything the task needs: folders that are too broad expose unrelated or personal files to read and write access. It also says Cowork works best when the folder holds the source materials, the relevant documents and the templates for the job. Cloud connectors differ: many (like the default Google Drive and Microsoft 365 connectors) are read-and-search only, so the local working folder is where documents actually get built and edited. Quote: "the folder is where the work lives".
- **Source:** Setting up Claude Cowork (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up, "Pointing Claude at a folder". Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current Cowork course; no model named.
- **Bears on:** Give each project its own folder (one paper, one lab project, one app), holding its sources, notes, templates and drafts, rather than pointing Claude at a big general folder. (helper's inference: the same reasoning applies to a claude.ai project's knowledge and to a Claude Code repo.)

#### A2. Use a dedicated working folder, back up what can't be replaced, and test new routines on copies
- **What it says:** The safety lesson calls the choice of folder the single most useful protective step, because it bounds what Claude can read, write and (with confirmation) delete. Three set-up habits: make a folder for the work and move or copy in only what is needed; keep a copy of anything irreplaceable somewhere Cowork can't reach; and run a new workflow (for example a weekly scheduled task) against a copy of the data first. Quote: "Use a dedicated working folder, not a catch-all."
- **Source:** Best practices for working safely (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Set up so mistakes can't reach what matters". Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current.
- **Bears on:** Keep originals (a teacher's rubric, primary sources, a finished essay) backed up outside the folder Claude edits; try a new automated routine on a copy first.

#### A3. Start focused, keep one topic per project, and keep reference files, discussion and outputs in their own places
- **What it says:** Claude 101's projects lesson says to start with one specific use case rather than one project for everything, and to add content as you go. Make a project when the work is ongoing and has reference material you'd otherwise re-upload, standing requirements, or teammates. The support article of example projects describes six example projects, each with the same three parts: a knowledge base of reference files (papers, style guides, textbooks), chats for the discussion, and artifacts for the outputs. Several examples (Product Development, Research, Home Renovation) list keeping or centralizing all of a project's information in one place as a benefit; the article's only general advice is that you can customize each project to fit your workflow. The "Getting started with Claude" tutorial gives a simple trigger. Quote: "Make one when you keep re-uploading the same files or re-explaining the same rules."
- **Source:** Introduction to projects (Claude 101), https://academy.claude.com/courses/claude-101/introduction-to-projects, "When to use Projects" and "Best practices for projects" (undated). Examples of projects you can create, https://support.claude.com/en/articles/9529781-examples-of-projects-you-can-create ("Updated this week"). Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude, "What Claude remembers" (undated). All read 9 November 2026.
- **Kind:** Academy course lesson; support article; Academy tutorial
- **Current?** Current. The Claude 101 lesson notes that its video's style menu has since been deprecated.
- **Bears on:** A clean split inside any project: a sources or reference area, a working area for drafts, and finished outputs, with one project per subject or assignment. (helper's inference: the three-way split is the support article's; mapping it onto folders is mine.)

#### A4. Knowledge, instructions and procedures live in different places
- **What it says:** Claude 101 says "projects store knowledge, skills perform tasks": a project holds the reference material (the what), a skill holds a repeatable process (the how), and a skill can draw on a project's files. The Cowork "Customize Claude" tutorial draws the same line for instructions: instructions are background rules that apply to every task (tone, formatting, which sources to check first), while a skill is for one kind of task and loads only when relevant. Quote: "General rules go in Instructions; a repeatable process goes in a Skill." The "Customize Claude" tutorial adds a further layer, plugins, which bundle skills and connectors so teammates have what they need.
- **Source:** Working with skills (Claude 101), https://academy.claude.com/courses/claude-101/working-with-skills, "Skills vs. Projects". Customize Claude, https://academy.claude.com/tutorials/customize-claude-cowork, "Instructions". Get better results faster (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/research-analysis-at-scale. All undated, read 9 November 2026.
- **Kind:** Academy course lessons; Academy tutorial
- **Current?** Current.
- **Bears on:** Don't put step-by-step procedures in the always-on instructions file; keep them as separate files or skills read when that task comes up. See `Skills.md` for skills in depth.

#### A5. Build the layers up over time, from real friction, not all on day one
- **What it says:** The Cowork course says you won't start with all four building blocks: you'll see which global instructions apply to every conversation, which recurring streams of work deserve a project, which workflows you explain often enough to become skills, and plugins come once a process is worth sharing. The "Standing context" lesson adds that corrections you keep giving are candidates for global instructions. Claude Code 101 goes further for instruction files: start a project without a CLAUDE.md so you can see where you keep correcting Claude, which keeps the file small, and run `/init` to generate one when you're ready. Quote (the tip's heading): "Start without one."
- **Source:** Get better results faster (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/research-analysis-at-scale. Standing context: Global instructions and projects (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. The CLAUDE.md file (Claude Code 101), https://academy.claude.com/courses/claude-code-101/the-claude-md-file, "Tips". All undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. Other first-party pages start from `/init` right away and then cut; the difference is timing (see "Where sources disagree").
- **Bears on:** For a new project, begin with a short brief and the source files; add rules only after the same correction comes up again.

### B. File names, formats and size limits

#### B1. Descriptive file names help Claude find and retrieve the right file
- **What it says:** Claude 101's pro tip: name files descriptively, because Claude uses file names to understand and retrieve the right information; its example is `Q4-2024-Brand-Guidelines.pdf` over `document1.pdf`. The best-practices list repeats it (`Q4-2025-Sales-Report.pdf` over `report.pdf`), says to keep related files in the same project so Claude can connect them, and to name a document in your question to focus the search. The RAG support article says the same. Quote (RAG article): "Well-named files help Claude understand and retrieve the right information more effectively." The skill authoring page gives the same rule for reference files (form_validation_rules.md, not doc2.md; reference/finance.md, not docs/file1.md).
- **Source:** Introduction to projects (Claude 101), https://academy.claude.com/courses/claude-101/introduction-to-projects, "Pro tip" and "Best practices for projects" (undated). Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects ("Updated over a week ago"). Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Runtime environment" (live doc). All read 9 November 2026.
- **Kind:** Academy course lesson; support article; Anthropic docs
- **Current?** Current. Extends `Files, memory and organization.md`, B3 and D4, with the Academy wording.
- **Bears on:** Name files for what is in them and when ("2026-11 Lab 3 data.csv", "Smith 2019 - gut-brain review.pdf"), not "notes2" or "scan0042"; mention a file by name when asking about it.

#### B2. Anthropic's examples rename files to show type, date and topic, using each file's contents
- **What it says:** The compliance-audit use case's sample prompt (sample text, not the page's own advice) asks Claude to rename 100+ files named like `policy_v2_final.docx` and `scan0042.pdf` with clear titles showing document type, effective date and the area each covers, then group them by category. The page's own point is that Claude reads each file to learn what it is, so no renaming or sorting is needed beforehand. The Google Drive use case's follow-up prompt asks Claude to replace names like "Document (3)" or "Screenshot 2023-04-12" with names based on contents, because descriptive names are easier to search later.
- **Source:** Prep scattered documents for a compliance audit, https://academy.claude.com/use-cases/prep-scattered-documents-for-a-compliance-audit, "Describe the task". Organize files in Google Drive, https://academy.claude.com/use-cases/organize-files-in-google-drive, "Rename files consistently". Both undated, read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** A naming pattern of kind + date + subject is the one Anthropic's examples use; Claude can do the renaming itself from contents. No first-party page prescribes an exact date format (see "What first-party sources don't cover").

#### B3. Upload limits in the Claude apps, and which parts of a file Claude actually sees
- **What it says:** Supported uploads: PDF, DOCX, CSV, TXT, HTML, ODT, RTF, EPUB, JSON and XLSX (XLSX needs code execution and file creation turned on), plus JPEG, PNG, GIF and WebP images. Chat uploads: up to 500 MB per file and 20 files per chat. Project files: 30 MB per file, no file-count limit, but the total must fit the context window (beyond that, RAG takes over; see D6). PDFs in chat can run to 1,000 pages. Only PDFs of 100 pages or fewer are read for both text and visuals (charts, images); PDFs of 101 to 1,000 pages are read as text only. Non-PDF documents have only their text extracted: images embedded in a Word file are not read. Tips: split large files, and refer to pages by the PDF viewer's page number, not the number printed on the page. The article also notes that extra token limits may apply to project files depending on the length of their extracted text.
- **Source:** Upload files to Claude, https://support.claude.com/en/articles/8241126-upload-files-to-claude. Dated 23 July 2026, read 9 November 2026.
- **Kind:** Support article
- **Current?** Dated July 2026; nothing newer found.
- **Bears on:** If a chart, diagram or handwritten page matters, keep it as an image or a PDF under 100 pages, not buried in a Word file or a 300-page PDF; split long readings into chapters. (helper's inference)

#### B4. In Cowork, Claude reads files up to 50 MB, and dragged-in files are copied into the project's first folder
- **What it says:** When you drag files or folders into a Cowork project, single files are copied into the project's first folder and folders are mounted as extra project folders. Quote: "Claude reads individual files up to 50 MB." Files Claude creates land in the project's folders.
- **Source:** Organize work with projects (Cowork), https://claude.com/docs/cowork/guide/projects, "Work inside a project". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs (product docs)
- **Current?** Current, but see "Where sources disagree" on where Cowork projects are stored.
- **Bears on:** Very large files (long videos, big datasets) may need splitting or summarizing before Claude can use them in Cowork; dragging a file in makes a copy, so the original and the copy can drift apart. (helper's inference on the drift risk)

#### B5. In Chat, Claude makes a new version of an uploaded file; in a Cowork folder it edits the file itself
- **What it says:** Claude 101 notes that when you upload a file in Chat, Claude creates a new version rather than editing your original in place; you download the result. A Cowork working folder is different: Claude has read and write access and edits, creates and organizes files there directly (A1).
- **Source:** Working with skills (Claude 101), https://academy.claude.com/courses/claude-101/working-with-skills, "File execution". Setting up Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up. Both undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current.
- **Bears on:** In Chat, you are the one who decides which returned version replaces the old one, so name versions clearly; in a folder, Claude's edits land on the real file, so keep a copy of anything important first (A2).

#### B6. For the API: Word and Excel must be converted, scanned PDFs can't be cited, and uploaded files can't be renamed
- **What it says:** The Files API lets a file be uploaded once and referenced by ID. PDFs and plain text go in a document block; images in an image block; datasets go to code execution. The document block does not take .docx or .xlsx. The docs say to convert Word and Excel files to plain text and to convert a .docx with images to PDF so its images are parsed; files already in plain text, such as .csv and .md, can be read that way or uploaded with an explicit `text/plain` type. The citations docs add that a scanned PDF with no extractable text can't be cited, and that a document's `title` and `context` fields are passed to Claude but never cited. For sentence-level citations from retrieved chunks, put each chunk in its own plain-text document. Files API: 500 MB per file, 1 TB per organization, now out of beta. Quote: "Files cannot be modified or renamed after upload."
- **Source:** Files API, https://platform.claude.com/docs/en/build-with-claude/files, "Working with other file formats", "File lifecycle", limits (live doc). Citations, https://platform.claude.com/docs/en/build-with-claude/citations, chunking and document preparation (live doc). Both read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current (examples use `claude-opus-5-5`).
- **Bears on:** Mostly for people building apps, but it suggests (helper's inference) what Claude handles best when material is fed in directly: text-based PDFs and plain text, with a title and a line of context about each document. Scans should be run through text recognition first if exact quotes will matter. (helper's inference on scans)

### C. Instruction files: what goes in, what stays out, how to keep them current

#### C1. Every line competes for attention, so keep the file lean
- **What it says:** The "Claude Code in action" lesson says an instruction file is guidance, not enforced configuration, and each line competes with every other line; as the file grows, Claude follows any single rule less reliably. Quote: "The leaner the file, the more of it Claude actually follows." The AI-native SDLC lesson says keep it under a page, because Claude reads all of it every session and stale lines take up room for nothing. The Help Center article says under roughly 200 lines, because every line is loaded on every request.
- **Source:** A CLAUDE.md that follows (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows (undated). The CLAUDE.md (The AI-native SDLC playbook), https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md (undated). Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts (15 April 2026). All read 9 November 2026.
- **Kind:** Academy course lessons; support article
- **Current?** Current. The 200-line figure is in `Files, memory and organization.md`, A4; the Academy reasoning and the "under a page" figure are new here.
- **Bears on:** Any project's standing instructions (CLAUDE.md, project instructions, global instructions) should hold only what matters in every chat; everything else goes in files read when needed.

#### C2. What to put in and what to leave out
- **What it says:** The Help Center article's list of what to include: commands Claude will run (they must be accurate), conventions (naming, file layout, which pattern the team chose), a roughly three-sentence architecture summary, hard constraints, and known gotchas. Its list of what's not worth including: full reference documentation Claude can read itself, changelogs or project history, anything obvious from the file tree, and aspirational rules nobody actually follows. Personal preferences go in the user-level file, not the project one. The AI-native SDLC lesson's example file has four headings: Commands, Conventions, Architecture, and Things Claude gets wrong.
- **Source:** Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts (15 April 2026). The CLAUDE.md (The AI-native SDLC playbook), https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md, "What it looks like" (undated). Both read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** Current. Written for code; the claude.com article in "Where sources disagree" still recommends a directory map.
- **Bears on:** For a non-code project the same shape works: what the project is, the conventions (file naming, citation style, formats), the hard limits, and the mistakes Claude keeps making. History of why rules changed belongs in a separate log, not the instruction file. (helper's inference on the non-code mapping)

#### C3. The always-on personal brief: who you are, your shorthand, how you want output
- **What it says:** For Cowork global instructions (read in every session and scheduled task), the lesson lists three things: who you are and what you do; the shorthand and acronyms you use, so Claude doesn't have to ask; and how you like output delivered (format, length, tone). They needn't be complete on day one; corrections you keep giving become candidates. Project instructions are the same idea scoped to one stream of work. Quote: "Global instructions cover you. Projects cover what you're working on." Claude 101 lists four parts of good project instructions: context about the work, process (what to do first, then next), tone and style, and specific requirements; instructions can also automate a routine (the lesson's sample has Claude summarize every uploaded meeting transcript with a set template). The project description is for people: the lesson says Claude doesn't see it.
- **Source:** Standing context: Global instructions and projects (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context (undated). Introduction to projects (Claude 101), https://academy.claude.com/courses/claude-101/introduction-to-projects, "Step 1" and "Step 2" (undated). Both read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Current. `Files, memory and organization.md`, B2, already notes that deliberate context carries more reliably than memory; the "what to put in" list is new here. One wrinkle: in a Cowork project, the description is read by Dispatch when it picks a project for a background task (Cowork projects doc), so there it isn't only for people.
- **Bears on:** Put your general preferences once in global instructions, and per-project specifics (the assignment, the teacher's requirements, the citation style) in that project's instructions.

#### C4. Write each rule so it can be checked, say what to do instead, and spend emphasis on very few rules
- **What it says:** The lesson's three phrasing rules: make each rule specific enough that you could check it (a named folder for a named kind of file, not a general call to follow best practices); when banning something, name the replacement; and treat words like "IMPORTANT" as a budget, spent on the two or three rules that really hurt when broken, because if everything shouts nothing stands out. It also says hard lines that must never be crossed don't belong in an instruction file at all: put them in a hook that can actually block the action.
- **Source:** A CLAUDE.md that follows (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows, "Phrasing is what makes rules stick" and "First, ask if CLAUDE.md is even the right tool". Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current. Overlaps with `Writing instructions for Claude.md` and `Hooks, permissions and hard rules.md`; the framing of emphasis as a budget is the new piece.
- **Bears on:** Rules like "use the teacher's MLA format: author, title in italics…" work better than "cite properly"; reserve capital letters for one or two rules.

#### C5. Treat the file as a living document: add after repeated mistakes, prune stale lines on a schedule
- **What it says:** The Help Center article calls CLAUDE.md a living onboarding document rather than a fixed spec: review what `/init` generates and delete what's wrong, add a rule when Claude gets something wrong twice, update it when conventions change, and skim it quarterly. Quote: "outdated instructions are worse than none." The "Claude Code in action" lesson says to treat each wrong action as a bug report against the file, and Claude can write the rule itself when asked. The AI-native SDLC lesson's measure of a good file: how often Claude repeats a mistake the file should have caught.
- **Source:** Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts (15 April 2026). A CLAUDE.md that follows, https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows, "Keep the file under revision". The CLAUDE.md (AI-native SDLC), https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md, "How to measure it". All read 9 November 2026.
- **Kind:** Support article; Academy course lessons
- **Current?** Current. The "twice" trigger is in `Long chats and context.md`, finding 14; the quarterly prune and "worse than none" are new here.
- **Bears on:** Put a review date on standing instructions and re-read them each term or after a model change; delete lines that no longer apply rather than adding exceptions on top.

#### C6. A pointer written in words is followed only if Claude chooses to open the file; an import always loads
- **What it says:** The current Claude Code memory page explains this while describing older ways of pointing Claude at an AGENTS.md file: a CLAUDE.md that tells Claude in words to read another file means Claude sees that file only if it decides to open it, while an `@path` import loads the file every time (and costs its full context every time; see `Files, memory and organization.md`, A2). Quote: "Claude sees AGENTS.md only if it decides to open the file." The same page says CLAUDE.md content is delivered as a user message after the system prompt, with no guarantee of strict compliance, and that Claude Code skips an instruction file over 4 MiB entirely.
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/claude-md, "Remove an earlier AGENTS.md workaround", "Claude isn't following my CLAUDE.md", "My CLAUDE.md is too large". Live doc (mentions v2.1.281), read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current, and new since 31 October (AGENTS.md support needs v2.1.277+). The older URL serves different text (see "Where sources disagree").
- **Bears on:** A system that routes Claude to playbooks or reference files by name ("for X, read Y") depends on Claude choosing to open Y. Pointers should say plainly when to read the file, and the most important rules should sit in the always-loaded file itself. (helper's inference)

#### C7. Pair a full reference guide in the knowledge base with short instructions that point to it, then calibrate on real past work
- **What it says:** The legal-workflows use case has Claude read a team's playbook, template and list of unacceptable terms, then produce two things (as shown in the page's example output): a 7-page standards guide for the project knowledge, and short ready-to-paste project instructions telling Claude to use that guide, apply a fixed three-part comment structure and run a quality checklist before delivering. Tips: start with your best-documented process (if the knowledge is informal, write it down first); when standards change, update the knowledge base once; and before relying on it, run 3 to 5 already-finished examples through the project and compare Claude's output with what people actually did, then refine the instructions. Quote: "When standards change, update the knowledge base once". The page says the pattern extends to any field with established practices (research teams codifying methodology, for example).
- **Source:** Organize your legal workflows using Projects, https://academy.claude.com/use-cases/organize-your-legal-workflows-using-projects, "What Claude creates" and "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current.
- **Bears on:** For a class: put the full rubric and style guide in the project as a file, keep the instructions to "check every draft against the rubric file", and test by running a past graded essay through it to see whether Claude's comments match the teacher's. (helper's inference)

### D. Reference material and libraries

#### D1. Put the reference list, templates and an example in the folder; Claude treats them as its starting map
- **What it says:** Across the Cowork use cases the set-up step is the same: drag the files the task needs into one folder and point Cowork at it. The "Ask the Company" case puts the service catalog, team directory, glossary and an onboarding doc on where to find things in the folder. Quote: "These become the routing table the agent consults before searching anywhere else." The pattern-audit case says to put your reference list (the component inventory) in the folder, and Cowork starts from it before checking what has drifted. The compliance case says to include your existing framework or checklist so Claude categorizes against it. Many of the Cowork use cases (those with a "Get a better draft" section, such as Ask the Company, Design spec, Thread to decision, Write in my voice, M&A diligence and Legal research) repeat the same tip, add an example to match: drop an example you like into the folder and Cowork matches its structure and voice.
- **Source:** Build an 'Ask the Company' agent, https://academy.claude.com/use-cases/ask-the-company, "Set your working folder". Pattern consistency audit, https://academy.claude.com/use-cases/pattern-consistency-audit, "Why this works". Prep scattered documents for a compliance audit, https://academy.claude.com/use-cases/prep-scattered-documents-for-a-compliance-audit, "Use your existing framework as a guide". Design spec from scattered threads, https://academy.claude.com/use-cases/design-spec-from-threads, "Get a better draft". All undated, read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** Give each project a short "what's here and where" file, the requirements or rubric, a template, and one good example of the finished thing.

#### D2. A map of where things live, built by Claude asking you, checked before it is saved
- **What it says:** The nonprofit fundraising tutorial's first set-up step is a map of where each kind of record is kept (donor database, shared drive, budgets elsewhere). The skill asks you about each kind of record a few at a time, saves only the name of the tool or place, not details from the records, shows the whole map in the chat, says nothing is saved yet, and saves to memory only after you confirm. If you aren't sure where something is, say so; Claude offers to look in connected tools and you update the map later. From then on, the other skills check the map first. Quote: "check the map before they ask you where a record is kept". A companion video tutorial ("Teach Claude where your nonprofit keeps everything") shows the same idea: tell Claude where things live once.
- **Source:** Find funders and report on grants with Claude for Nonprofits, https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits, "Set up once" and "1. A map of where your data lives". Teach Claude where your nonprofit keeps everything, https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-getting-started (page text is a short summary of a video). Both undated, read 9 November 2026.
- **Kind:** Academy tutorials
- **Current?** Current. The tutorial notes that memory saving works only in tasks that run in the cloud.
- **Bears on:** A short index of locations (which folder holds sources, drafts, feedback, grades) is worth having, and having Claude interview you to build it, then showing it before saving, avoids a wrong map. Storing locations rather than contents keeps the map from going stale. (helper's inference on staleness)

#### D3. A reusable library of modules: several lengths per item, tagged with date and use, kept fresh
- **What it says:** The grant use case turns past proposals into a content library saved in a folder with clear naming conventions. In the page's example output, each program gets three versions (one paragraph, one page, three pages), and every module is tagged with metadata: last updated, which funder types it suits, word count. A module-selection guide says which blocks fit which funder, and each assembled proposal has margin notes naming which modules it used. Upkeep tips: after a win, pull the improved wording back into the library and mark the version date; give modules IDs so you can see which ones appear in winning proposals; and quarterly, flag modules older than 6 months and refresh their statistics. Quote: "Version control prevents content drift."
- **Source:** Grant proposal assembly line, https://academy.claude.com/use-cases/grant-proposal-assembly-line, "What Claude creates" and "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Undated; the sample prompt saves to Google Drive (not required for the pattern).
- **Bears on:** Reusable writing (a bio, a description of a project, a summary of a lab method) can live as short/medium/long versions with a "last updated" line, so a new piece pulls the current one instead of copying an old draft. (helper's inference)

#### D4. Ask for a separate sources file and a citation for every claim, so outputs can be checked against the library
- **What it says:** Several use cases make sourcing part of the output's structure. The market-sizing case's sample prompt asks for three files, including a Markdown source document with every citation. The design-spec case asks Claude to quote the source for any decision already made. The M&A data-room case requires a citation to the source document and section for every entry, so each finding can be clicked through and checked. The nonprofit grant-report skill takes each figure from the documents, cites it, shows its arithmetic for computed figures, and leaves a bracketed placeholder where a number is missing rather than guessing. Its review habit asks three questions of any draft: is each claim sourced, is each gap marked, is any fact stated that you didn't provide?
- **Source:** Size a market using your research, https://academy.claude.com/use-cases/size-a-market-using-your-research. Design spec from scattered threads, https://academy.claude.com/use-cases/design-spec-from-threads. M&A diligence, https://academy.claude.com/use-cases/data-room-diligence, "Why this works". Find funders and report on grants with Claude for Nonprofits, https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits, "Show funders what their grant made possible" and "Keep the review habit". All undated, read 9 November 2026.
- **Kind:** Academy use cases; Academy tutorial
- **Current?** Current. Complements `Accuracy, invention and sources.md`.
- **Bears on:** For a research paper, keep a running sources file alongside the draft, and ask Claude to tie each claim to a source in the folder and to leave visible brackets where something is missing.

#### D5. Flag conflicts between sources as open questions instead of letting Claude settle them silently
- **What it says:** The design-spec case asks Claude to flag anything contradictory; in the demo Claude checks with the user before treating a disputed point as settled, and lists conflicts as open questions. The page's reasons: citing sources means "Nobody re-litigates what was already settled in Slack.", and flagged conflicts surface before the review instead of during it. The literature-review case has a follow-up prompt for two papers that disagree: analyze why and search for others that might resolve it. The use cases with a "Get a better draft" section also suggest asking Claude to flag anything it isn't confident about.
- **Source:** Design spec from scattered threads, https://academy.claude.com/use-cases/design-spec-from-threads, film description and "Why this works". Plan your literature review, https://academy.claude.com/use-cases/plan-your-literature-review, "Understand contradicting sources". Both undated, read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** When notes, sources or old drafts in a folder disagree, the useful instruction is "list the conflict and where each side comes from", not "use the right one".

#### D6. Large knowledge bases in claude.ai projects switch to search on their own; help it with names and by naming files in questions
- **What it says:** When project knowledge nears the context limit, Claude stops loading everything and searches the project's files, pulling in only what's relevant; Claude 101 and the RAG article say this expands capacity by up to 10 times. A visual indicator shows when a project is in this mode; activation happens automatically, based on how much project knowledge there is, with no setup; if knowledge drops back below the threshold, Claude can return to loading everything. Tips: upload comprehensive content, use descriptive names, group related documents in one project, and name specific documents when asking. Chats inside a project don't share context with each other unless the information is in the knowledge base. A file uploaded in a single chat stays out of the knowledge base, which Claude 101 suggests for one-off material that would clutter it.
- **Source:** Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects ("Updated over a week ago"). Introduction to projects (Claude 101), https://academy.claude.com/courses/claude-101/introduction-to-projects, "How projects handle large knowledge bases" and video transcript (undated). How can I create and manage projects?, https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects ("Updated this week"). All read 9 November 2026.
- **Kind:** Support articles; Academy course lesson
- **Current?** Current. Adds detail to `Files, memory and organization.md`, B3 (switching back, no manual control, one-off uploads).
- **Bears on:** In search mode Claude sees pieces, not whole files, so a file that states its subject and date near the top, and a question that names the file, likely help it pull the right piece (helper's inference; the article supports only the naming tips). For local folders, Claude searches with its own tools instead (see `Files, memory and organization.md`, D1 to D3).

#### D7. Long documents, XML tags and quote-first: unchanged, now inside the main prompting guide
- **What it says:** The long-context tips (long documents near the top and the question at the end, which the page says can improve response quality by up to 30 percent in tests, especially with complex multi-document inputs; wrap each document in `<document>` tags with `<source>` and `<document_content>`; ask Claude to quote the relevant passages before answering) are now part of the single "Prompting best practices" page, which on 9 November covers models up to Fable 5.2 and Mythos 5.2.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (requested at the old long-context-tips URL; the fetch returned this page). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The advice itself is already in `Long chats and context.md`, finding 24; only the model list is new.
- **Bears on:** When pasting several sources into one message, put them first, label each with its source, and ask the question last.

#### D8. Reference files a skill reads: separate folders, a short main file, and scripts that run without being read
- **What it says:** The Academy skills lesson puts the progressive-disclosure layout in simple terms: essential instructions in the main SKILL.md (under 500 lines), detailed material in separate files read only when needed, with a suggested `scripts/`, `references/` and `assets/` split, so the main file works like a table of contents. Scripts run without their contents entering the context; quote: "Tell Claude to run the script, not read it." The platform page still says keep references one level deep, add a table of contents to reference files over 100 lines, and organize by domain (for example reference/finance.md, reference/sales.md).
- **Source:** Configuration and multi-file skills (Introduction to agent skills), https://academy.claude.com/courses/introduction-to-agent-skills/configuration-and-multi-file-skills, "Progressive Disclosure" and "Using Scripts Efficiently" (undated). Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (live doc). Both read 9 November 2026.
- **Kind:** Academy course lesson; Anthropic docs
- **Current?** Current; the platform page is unchanged on these points since `Files, memory and organization.md`, D4, and names no current model.
- **Bears on:** (helper's inference) The same layout suits any project's reference area: one short index file, topic files one level below it, and checks done by scripts rather than by Claude re-reading long files.

### E. Drafts, versions, decisions and archives

#### E1. A decision log: what was decided, who owns each next step and by when, what's still open, and a link to the source
- **What it says:** The "Thread to decision doc" use case keeps a Decisions folder with a running decision log. Its sample prompt (sample text) asks Claude to state what was actually decided, each next step with an owner and the date they committed to, and what is still open or contested, then append that to the log with links back to the source messages and no commentary. The page's reasons: asking only for the decision skips the back-and-forth; owners and dates make vague agreement checkable; listing what's open stops the entry from hiding disagreement; and links put each line one click from where it was decided. Claude matches the format of the existing log file. Quote: "Decisions get buried the moment a thread crosses fifty replies."
- **Source:** Thread to decision doc, https://academy.claude.com/use-cases/thread-to-decision, "Set your working folder", "The prompt", "Why this works". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current. Fills a gap: `Files, memory and organization.md` ("What first-party sources don't cover") found no first-party decision-log format on 31 October.
- **Bears on:** A project-wide `Decisions` file with dated, append-only entries (decision, next step, open questions, where it was decided) keeps later chats from re-opening settled choices.

#### E2. Living documents keep a "what changed since last time" note at the top
- **What it says:** Two use cases that re-run on a schedule include follow-up sample prompts (sample text) that ask for a change note at the top of the output: the design spec keeps a section listing decisions changed since the last version, and the data-room index keeps a short note of what is new since the last run. The design-spec page's own text says a spec is out of date the moment someone replies in the channel, and suggests re-running it each morning to list decisions that changed overnight.
- **Source:** Design spec from scattered threads, https://academy.claude.com/use-cases/design-spec-from-threads, "Share it as an artifact" and "Run it the morning before every review". M&A diligence, https://academy.claude.com/use-cases/data-room-diligence, "Share it as an artifact". Both undated, read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** A plan or status file that changes often is easier to pick up in a new chat if its top says what changed and when. (helper's inference)

#### E3. Archive, don't delete; Claude flags duplicates and old files and asks before deleting
- **What it says:** In the Google Drive use case's example output, Claude creates an empty Archive folder and lists duplicates (for example four copies of a résumé), files not opened since 2021, and outdated versions of current documents, then deletes nothing until told; the follow-up prompt moves anything unopened for a year to Archive instead of deleting it. Quote: "nothing disappears without your explicit confirmation." In Cowork, Claude always asks before permanently deleting a file, in both permission modes. Archiving a claude.ai project keeps its knowledge and members and can be undone. Archiving a Cowork project removes it from the list and deletes its metadata (name, instructions, links, memory), but doesn't touch the attached folders on disk.
- **Source:** Organize files in Google Drive, https://academy.claude.com/use-cases/organize-files-in-google-drive (undated). Setting up Claude Cowork, https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up, "The permissions model" (undated). How can I create and manage projects?, https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects ("Updated this week"). Organize work with projects (Cowork), https://claude.com/docs/cowork/guide/projects, "Archive a project" (live doc). All read 9 November 2026.
- **Kind:** Academy use case; Academy course lesson; support article; Anthropic docs
- **Current?** Current.
- **Bears on:** Old drafts and superseded notes are safest moved to an archive folder, out of the main view, so Claude stops treating them as current. Archiving a Cowork project loses its instructions and memory, so copy the instructions into a file first. (helper's inference)

#### E4. Temporary files: Claude Code's scratchpad is temporary, so move anything worth keeping into the project
- **What it says:** Claude Code gives each session a scratchpad folder for intermediate results, helper scripts and drafts that don't belong in the project. It lives in the system temp folder, lasts only as long as the session's transcript (30 days by default), and the operating system may clear it on restart. A session has one only when you're signed in with a claude.ai account (not an API key), on Anthropic's API (not Amazon Bedrock, Google Cloud's Agent Platform or Microsoft Foundry), and `enableArtifact` isn't set to false. Quote: "To keep something Claude wrote there, ask Claude to move it into your project." The prompting guide offers cleanup as an option: if you'd rather not have new files left behind, it gives a sample instruction asking Claude to clean up after itself.
- **Source:** Explore the .claude directory, https://code.claude.com/docs/en/claude-directory, "Session scratchpad directory" (live doc). Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, agentic section (live doc). Both read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Current.
- **Bears on:** Decide where helper work and rough notes go (a dated scratch folder in the project, or the temporary scratchpad) and what happens to them at the end of a task, so they don't pile up next to real drafts.

#### E5. Corrections become rules, and corrected drafts become examples
- **What it says:** The "Write in my voice" case builds a voice profile from real sent messages (each habit backed by examples, uncertain points flagged), then keeps improving it: every time you rewrite one of Claude's drafts, tell Claude to add the change as a rule and add the edited draft as a reference example. Quote: "Save tweaks as you go." A monthly refresh re-reads recent writing and merges what's new while keeping every rule you added by hand. The nonprofit voice guide marks which guidelines are Claude's own suggestions and saves only after you approve a sample.
- **Source:** Write in my voice, https://academy.claude.com/use-cases/my-voice, "Make Cowork work for you" and "Refresh the profile monthly" (undated). Find funders and report on grants with Claude for Nonprofits, https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits, "2. A voice guide" (undated). Both read 9 November 2026.
- **Kind:** Academy use case; Academy tutorial
- **Current?** Current.
- **Bears on:** Keep a short "how I want it written" file with rules and a few approved examples; mark which rules came from you and which were Claude's suggestions.

### F. Memory versus files

#### F1. Memory is for durable facts; details that change should be looked up fresh each time
- **What it says:** The Academy tutorial on context walks through five days of an assistant's memory file: the project, the person's preferences and working relationships were written down; changeable specifics (an RSVP count, a catering quote) were not. Quote: "rather than writing them down and hoping they haven't changed." The same tutorial explains that compaction is a lossy summary within one chat, while written memory is notes added back at the start of the next chat, and that the whole conversation is re-sent every turn, so a new chat can be the cheapest way to ask something unrelated.
- **Source:** How context affects Claude's performance and cost, https://academy.claude.com/tutorials/parametric-memory-and-context, "Written memory" and "A week of memory". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current; says flagship models hold up to a million tokens. Agrees with `Files, memory and organization.md`, B6 (Claude Tag: memory holds stable facts).
- **Bears on:** Deadlines, scores, word counts and current drafts belong in files that are read each time; memory is for who you are, how you like to work, and which projects exist.

#### F2. Store where things are, not what they say; show the map before saving; memory needs cloud tasks
- **What it says:** The nonprofit data-map skill saves the location of each kind of record, not its contents (D2). The tutorial lists three ways Claude reaches your material: connected tools, memory, and attached files (when no connector reaches the data, download and attach it). Memory must be on in Settings, and saving works in tasks that run in the cloud; the skill still runs without memory, but the map isn't kept.
- **Source:** Find funders and report on grants with Claude for Nonprofits, https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits, "Where Claude finds your documents". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current; matches `Files, memory and organization.md`, B2 (local-only Cowork sessions don't use account memory).
- **Bears on:** A memory entry that says "the history paper's sources are in folder X" ages well; a memory entry copying a source's argument doesn't.

#### F3. In Chat projects, what one chat learned reaches the next chat only through project knowledge or memory
- **What it says:** Claude 101 notes that context isn't shared across chats in a project unless it is added to the knowledge base, and the Help Center article says the same. In a Cowork project, what Claude learns in a session is saved to that project's memory, and memory doesn't carry over to other projects; a project shares memory with non-project chats unless "Use account memory" is turned off.
- **Source:** Introduction to projects (Claude 101), https://academy.claude.com/courses/claude-101/introduction-to-projects, video transcript (undated). How can I create and manage projects?, https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects ("Updated this week"). Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork ("Updated over a week ago"). All read 9 November 2026.
- **Kind:** Academy course lesson; support articles
- **Current?** Current. Memory detail is in `Files, memory and organization.md`, B1 and B2.
- **Bears on:** When a chat reaches a decision or produces something reusable, save it as a file in the project; don't count on the next chat having it.

### G. Having Claude organize a messy folder

#### G1. Say what not to touch, say what counts as junk, then check the summary in proportion to the stakes
- **What it says:** The desktop-organizing use case lets Cowork read every file, sort by contents and report a before/after (its example: 180+ items into 5 folders, plus a "Cleaned up" list). Before starting, mention anything Cowork shouldn't touch, such as a folder for a project in progress, and file types that are always junk. If full access feels like too much, start with one folder. Afterwards, check that the cleaned-up list only removed real junk and open a file or two to confirm they landed where you'd look. Quote: "Match the check to the stakes". Follow-ups: re-sort by your own logic (by client, date or phase), ask where a file went, and ask Claude to set up a simple system for where new files go so the mess doesn't return.
- **Source:** Organize files across your desktop, https://academy.claude.com/use-cases/organize-files-by-whats-in-them, "Give Claude context", "Follow up prompts", "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current.
- **Bears on:** A cleanup is a good moment to ask Claude to write down the folder rules it used, so later chats keep to them. (helper's inference)

#### G2. Ask for the proposed structure and the uncertain files before anything moves
- **What it says:** The Google Drive use case's sample prompt (sample text) has Claude scan everything, propose folders, flag anything it's unsure about or thinks should be deleted, and show the proposed folder structure for review before finalizing. Its example result groups what's left into duplicates, old files to consider archiving, and files it couldn't categorize (a blank document, an unreadable scan). Tips: start with one section of a large drive; save your preferred folder names and categories as a shortcut so later cleanups match; and schedule a monthly pass for new unsorted files and duplicates.
- **Source:** Organize files in Google Drive, https://academy.claude.com/use-cases/organize-files-in-google-drive. Undated, read 9 November 2026.
- **Kind:** Academy use case (Claude in Chrome)
- **Current?** Current.
- **Bears on:** (helper's inference) The same plan-review-then-move order fits any local folder.

#### G3. For a folder that has to meet a standard, give Claude the standard and ask it to report gaps
- **What it says:** The compliance-audit case gives Claude the framework and scope (which areas, which time period), and Claude returns an inventory by document type, coverage by area, a rename mapping, and a list of gaps (areas with no evidence at all), then asks before reorganizing. The page says Claude may first ask questions about scope and then build a plan you can review in the sidebar. Quote: "Point Cowork at the mess, not just the polished files". It suggests writing the results to a file in the folder (for example a spreadsheet mapping each requirement to its supporting documents) rather than copying from the chat.
- **Source:** Prep scattered documents for a compliance audit, https://academy.claude.com/use-cases/prep-scattered-documents-for-a-compliance-audit. Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current.
- **Bears on:** For schoolwork, the "framework" can be the assignment sheet or rubric: ask Claude to map each requirement to the notes and sources that cover it, and to list requirements nothing covers yet. (helper's inference)

#### G4. Use exact verbs and stated limits when Claude moves or changes files, and read its plan before it runs
- **What it says:** The safety lesson says to be specific about destructive verbs: asking Claude to cut a section or update a file can each be read two ways (remove from view or delete; rewrite or add to), so say exactly which you mean, for example keep the file and remove only the section. Name the bounds, such as only the three most recently updated files in a folder. Read the plan Claude lays out before it works, watch for it touching files you didn't mention, and read confirmation prompts rather than clicking through.
- **Source:** Best practices for working safely (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model, "Write prompts that leave no room for the wrong action" and "In the moment". Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Current.
- **Bears on:** "Move old drafts to the archive folder; don't delete or rename anything" is safer than "clean up the drafts".

### H. Patterns shared by Anthropic's worked examples

#### H1. The common set-up across Anthropic's use cases
- **What it says:** Reading the use cases and tutorials listed in Sources, the same steps recur:
  1. One working folder (or project) per stream of work, holding the sources, the reference list or rules, a template and an example of a good result (A1, D1).
  2. The task's standard named in the prompt or the folder: a framework, a request list, brand guidelines, a rubric (G3, C7).
  3. A required structure for the output, with section names given in advance (design spec: problem, goals, constraints, solution, open questions, out of scope; legal memo: question presented, short answer, discussion, open issues).
  4. A citation for every claim, and gaps or uncertainty flagged instead of filled (D4, D5).
  5. Claude asks questions and shows a plan or proposal before acting on files (G2, G3).
  6. Results written as files in the folder (index, log, sources file, summary), not left in the chat.
  7. Once it works, the approach is saved as a skill or project and re-run on a schedule, with a "what changed" note on top (E2).
- **Source:** Synthesis of the use cases and tutorials in this file, especially Design spec from scattered threads, Pattern consistency audit, M&A diligence, Legal research (https://academy.claude.com/use-cases/legal-research-memo), Thread to decision doc, Build an 'Ask the Company' agent, Prep scattered documents for a compliance audit, Grant proposal assembly line, and Find funders and report on grants. All undated, read 9 November 2026.
- **Kind:** Academy use cases and tutorials (helper's synthesis)
- **Current?** Current; most are business examples (legal, design, finance, nonprofit). The few school-shaped ones (Plan your literature review, Create custom course materials) are chat-based and say little about folder layout.
- **Bears on:** (helper's inference) For any project: a folder with sources, rules, a template and an example; a fixed output structure; sources cited and gaps marked; a plan approved before files change; and results saved as files.

#### H2. Check outputs at the source, and open the real file, not the preview
- **What it says:** The literature-review case says to check any quote central to your argument against the original paper yourself, using Claude to find the passage quickly. It also says Claude's in-chat previews show only basic structure, so download and open the actual file. Quote (a tip heading): "Open the actual file, not just the preview". The battle-card case says to double-check specific facts (prices, dates, names) and to ask Claude to include citations and links for checking.
- **Source:** Plan your literature review, https://academy.claude.com/use-cases/plan-your-literature-review, "Tricks, tips, and troubleshooting". Build a battle card library, https://academy.claude.com/use-cases/build-a-battle-card-library, "Always verify specific facts before sharing". Both undated, read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** Keep the original sources in the folder so a quote can always be checked against the file it came from.

#### H3. When checking many files against rules, say which rules are strict and how to group the findings
- **What it says:** The visual-assets audit (Opus 5.5 checking about 200 image files against a brand-guidelines PDF and a legal-copy sheet in one Cowork folder) says to name the grouping and the fields for each finding (filename, issue, guideline value, actual value, confidence) and to say which rules are mandatory and which allow some slack, in the prompt or the project instructions. Quote: "Tell Claude which rules are mandatory and which are tolerable". The result ends with a count of files that passed and a short list of less certain items worth opening by hand.
- **Source:** Audit a folder of visual assets against your guidelines, https://academy.claude.com/use-cases/audit-a-folder-of-visual-assets-against-your-guidelines, "Tricks, tips, and troubleshooting". Undated (written for Opus 5.5), read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Current (names Opus 5.5).
- **Bears on:** Checking a set of files against a rubric or requirement list works best when the rules file says which items are must-haves.

### I. Personal projects and routines

#### I1. A weekly planning routine: name the dates, the sources and the shape of the result (added after first check)
- **What it says:** The week-prep use case has Claude read a calendar and inbox together and produce one overview document. Its sample prompt (sample text) names the dates, the tools to search, what to look for (meetings that need prep, overbooking, real focus time, emails that turn urgent if ignored, people waiting on a reply), and the sections of the output (must-dos, daily structure, prep still needed, deep-work blocks, email triage of high-priority versus can-wait). The page's own tips: give clear timeframes and priorities, because "plan my week" searches everything while naming the focus tells Claude which entries matter. Quote (a tip heading): "Be specific about timeframes and priorities". The plan can also be saved where you already look each day (a spreadsheet, a notes tool, a message to yourself) instead of only a file. Once refined, save the routine as a skill so it runs the same way each time.
- **Source:** Quickly prep for your week, https://academy.claude.com/use-cases/quickly-prep-for-your-week, "Describe the task" and "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Undated; the sample uses Microsoft 365 connectors and work meetings.
- **Bears on:** (helper's inference) A personal weekly plan works best as a fixed template (same sections every week) with the sources and the week's focus named each time, and the result saved in one place you actually open.

#### I2. A nightly prep routine that sorts items into needs prep, missing logistics and ready to go (added after first check)
- **What it says:** The calendar-prep use case (Claude in Chrome) has Claude review tomorrow's meetings, check related email threads, and flag missing logistics (a room or a video link). In the page's example output, the summary is grouped as Needs Prep (External Meetings), Missing Logistics (each with a suggested fix), Ready to Go (No Action Needed), and a short prep list; Claude then asks before making the fixes. The page suggests saving the prompt as a shortcut and running it every evening. Quote (a section heading): "Make this a nightly routine". Claude asks for approval before sending, posting, submitting or messaging anyone, and before visiting new sites; you can grant site-level permission for websites you trust.
- **Source:** Prepare and plan from your calendar, https://academy.claude.com/use-cases/prepare-and-plan-from-your-calendar, "What Claude creates", "Follow up prompts", "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case (Claude in Chrome)
- **Current?** Undated.
- **Bears on:** (helper's inference) For a personal routine (homework, practice, appointments), the three-way grouping makes a short daily check easy to read: what needs work, what is missing, what is fine. Propose fixes, approve them, then let Claude act. This page reads a calendar and email through the browser; a project that keeps a no-connector rule can apply the same grouping to its own files.

#### I3. Before organizing or automating a routine, write down how it works now, with numbers and real samples (added after first check)
- **What it says:** The workflow-improvement planner has Claude build a fill-in template (sample prompt asks for sections on the current workflow, pain points, inputs and outputs, what success looks like, and constraints). You fill it in, then give the finished file back to Claude to design a solution. Tips from the page: give frequency and volume rather than "monthly reports" (its example: a 15-page report due by the 5th, about 8 hours, from 3 spreadsheets); upload real samples (anonymized), templates or example data alongside; be candid about what's broken. Quote: "Don't self-censor workflow problems". Look past time saved: note where errors creep in, where knowledge sits with one person, where things break at larger scale, and where stress peaks. A follow-up prompt adjusts the plan to real limits (free tools only, little technical skill).
- **Source:** Workflow improvement planner, https://academy.claude.com/use-cases/workflow-improvement-planner, "Describe the task" and "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Undated; written for nonprofits.
- **Bears on:** (helper's inference) Before asking Claude to set up a system for a personal routine, a one-page "how this works now" file (how often, how long, what files, what goes wrong) gives it something specific to design from, and that file can stay in the project as reference.

#### I4. Turn scattered messages into one tracker file that recalculates itself (added after first check)
- **What it says:** The event-tracker use case has Claude find replies scattered across differently titled email threads and pull named fields (name, topic, time preference, needs, whether materials were sent) into a spreadsheet. In the page's example output the tracker has tabs for a directory, an overview, a vendor sheet and a list of who still owes materials, sorted by presentation date so the earliest presenters get followed up first. Tips: tell Claude what kind of message to look for rather than "find important emails"; ask for working formulas instead of typed-in totals, so the tracker updates when rows are added. Quote (a follow-up heading): "Ensure spreadsheets are dynamic". Open the real file, since the chat preview lacks formulas and formatting (see H2).
- **Source:** Turn emails into an event tracker, https://academy.claude.com/use-cases/turn-emails-into-an-event-tracker. Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Undated; the sample uses a Gmail connector.
- **Bears on:** (helper's inference) For a personal project with many loose pieces (a trip, an event, a club), one tracker file with fixed columns and formula totals is easier to keep current than notes spread across chats.

#### I5. A status tracker: fixed status words, an owner, how long something has been stuck, and gaps stated plainly (added after first check)
- **What it says:** The status-report use case's sample prompt (sample text) has Claude gather updates from several sources and build a tracker with, for each task, the owner, a status from a fixed list (not started, in progress, blocked, done), any blocker and how long it has lasted, and notes from updates, with source context in cell comments. In the page's example output, Claude reconciles a conflicting update (a teammate's chat message claiming 80 percent done, against meeting notes that mentioned complexity) by setting its own estimate of 45 percent, which no source gave, and stating why. (helper's note: that estimate cuts against the same page's advice to say plainly when information is missing.) The page's tip: tell Claude how to handle missing information, so a workstream with no updates says so rather than being quietly smoothed over. Quote: "no progress documented" (the page's suggested wording for a gap). A follow-up turns the tracker into a one-page summary; another tip saves the routine as a skill.
- **Source:** Generate project status reports, https://academy.claude.com/use-cases/generate-project-status-reports, "Describe the task", "What Claude creates", "Specify how to handle missing information". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Undated; team-project example.
- **Bears on:** (helper's inference) A personal to-do or project-status file works better with a small fixed set of status words, a "since when" date on anything stuck, and explicit "no update" entries, which matches D4 and D5 (mark gaps, show conflicts).

#### I6. Personal records: hand Claude the messy file as it is, then keep one running file and update it with each new batch (added after first check)
- **What it says:** The finances use case (a freelancer's invoices) says to upload records as they are, with inconsistent dates, blank rows and notes in cells, and to focus on having all the records rather than formatting them first. Quote (a tip heading): "Upload data as-is". To update, upload last month's dashboard together with the new records and ask Claude to add them while keeping the same formatting and features. The sample prompt (sample text) also asks Claude to leave cell comments where it notices nuance in the data, for more context. As elsewhere, open the downloaded file, since the preview shows only basic structure.
- **Source:** Organize your business finances, https://academy.claude.com/use-cases/organize-your-business-finances, "Follow up prompts" and "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy use case
- **Current?** Undated; only the record-keeping points are used here.
- **Bears on:** (helper's inference) For any personal records (expenses, practice logs, training data, collection lists), keep one master file per kind of record, add each new batch to it rather than starting a new file, and let Claude note nuances in comments rather than silently changing the data.

## Changes since the 31 October research

- **Newer model listed.** The models overview now lists Claude Fable 5.2 (1M tokens) alongside Opus 5.5, Sonnet 5.5 and Haiku 5.5, as the choice for demanding reasoning and long-horizon agentic work; for most workloads the page says to start with Opus 5.5 if unsure. The prompting best-practices page now covers Fable 5.2 and Mythos 5.2. The long-context advice there is unchanged (D7).
- **AGENTS.md (new).** Claude Code can now read an AGENTS.md file as project instructions when there is no CLAUDE.md (v2.1.277+); the ".claude directory" page says the same. The page explaining this also says a written pointer to another file is followed only if Claude decides to open it (C6).
- **`/doctor prompt-audit` moved, not gone.** `Files, memory and organization.md`, A4, cited `/doctor prompt-audit` and an "Audit your instruction files" section on the memory page. On 9 November neither memory URL mentions it, but the commands page still lists `/doctor [prompt-audit [path]]` (prompt-audit needs v2.1.283 or later; alias `/checkup`) and points to the skills page for how to audit your instructions. The `/claude-md` page still describes `/doctor` proposing trims (v2.1.206+).
- **New size detail.** Claude Code skips a CLAUDE.md over 4 MiB entirely (C6).
- **Decision-log format (gap filled).** The 31 October research found no first-party decision-log format. The Academy use case "Thread to decision doc" now gives one (E1).
- **Cowork projects saved to the account.** The Cowork support article says new Cowork projects are saved to your Claude account and reachable from other devices, with folders and files staying on your computer; the Cowork product doc still says projects live on your computer only (see "Where sources disagree").
- **Files API out of beta.** No beta header is needed now (B6).

## Where sources disagree

- **Should the instruction file describe the folder layout?**
  - Yes: the claude.com article "Using CLAUDE.MD files" (25 November 2025) recommends a tree of key directories and what each holds. The `/claude-md` page says to keep facts Claude needs every session, including project layout. The Help Center article (15 April 2026) lists file layout among the conventions worth including, and says `/init` drafts a structure overview.
  - No: the same Help Center article lists anything obvious from the file tree as not worth including, and the same `/claude-md` page says `/doctor` cuts content Claude can derive, such as directory layouts, dependency lists and architecture overviews. So both pages hold both sides. More on this split in `Files, memory and organization.md`, "Where sources disagree".
  - All of these were written for code repos, where the file tree explains itself more than a folder of notes and drafts does. (helper's inference)
- **When to create the instruction file?** Claude Code 101 says start without a CLAUDE.md, see where you keep correcting Claude, and run `/init` when you're ready. The AI-native SDLC lesson and the Help Center article say run `/init` first, then cut and fix what it wrote. Both use `/init`; the difference is timing.
- **How long?** "Keep it under a page" (AI-native SDLC lesson), under about 200 lines (Help Center, memory page), and 500 lines for a skill's main file (skills lesson and platform page). Different files, but all point the same way: short.
- **Upload everything, or start focused?** The RAG article says upload comprehensive content, since more context generally helps. Claude 101 says start with one focused use case and add as you go. These may fit together (one focused project, fully stocked), but they read differently.
- **Where Cowork projects live.** The Cowork product doc says projects live on your computer only and aren't synced or shared. The support article "Organize your tasks with projects in Claude Cowork" says new projects are saved to your Claude account (folders stay local), except on some Team and Enterprise setups. The pages may reflect a product change mid-rollout.
- **Does Claude Code read AGENTS.md?** The page at `https://code.claude.com/docs/en/claude-md` says yes, directly, from v2.1.277. The page served at `https://code.claude.com/docs/en/memory` on the same day said Claude Code reads CLAUDE.md, not AGENTS.md, and suggested an import. One of them is likely an older copy; the `/claude-md` page has more recent version numbers in its AGENTS.md section.

## What first-party sources don't cover

- **An exact naming convention.** Anthropic's examples show descriptive names with type, date and topic (B1, B2), but no page prescribes a date format (for example YYYY-MM-DD at the front) or a version-numbering scheme. Searched Academy for "folder structure naming conventions organize files for Claude", read the naming-related use cases and the skill authoring page (whose "Naming conventions" section covers skill names only).
- **Which file format Claude reads best in the apps.** The upload article lists supported types and what gets extracted (B3), and the API docs prefer PDF and plain text (B6), but no page ranks Markdown against Word or PDF for a working folder. Searched Academy for "markdown file format Claude reads best convert PDF to text"; results were API lessons on PDF support and an MCP conversion example.
- **How to lay out drafts and versions for a writing project.** Only the grant library's dated modules (D3), Chat's new-version behavior (B5) and the archive patterns (E3) touch it. Nothing first-party describes a drafts/versions folder layout or how to stop Claude treating an old draft as current. Searched Academy for "outdated documents archive old versions keep knowledge current contradictory" (one unrelated result) and support/claude.com for "project knowledge" with "outdated" or "conflicting".
- **Avoiding contradictory files in a knowledge base.** Beyond keeping the knowledge base current (Claude 101) and flagging contradictions in outputs (D5), no page describes how to prevent or detect contradictions between reference files. (Instruction-file contradictions are covered in `Files, memory and organization.md`, E2.)
- **School-shaped examples with a folder setup.** The Academy has school examples (Plan your literature review, Create custom course materials, Plan your syllabus, Map your lit review mid-conversation), but they are chat-based and don't describe a folder or project layout. The folder patterns in this file come from business use cases and are applied to school work by inference.
- **When a local folder needs an index versus plain search.** Still not covered (as on 31 October; see `Files, memory and organization.md`).

## Sources

- Setting up Claude Cowork (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up. Undated, read 9 November 2026.
- Best practices for working safely (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model. Undated, read 9 November 2026.
- Standing context: Global instructions and projects (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. Undated, read 9 November 2026.
- Get better results faster (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/research-analysis-at-scale. Undated, read 9 November 2026.
- Introduction to projects (Claude 101), https://academy.claude.com/courses/claude-101/introduction-to-projects. Undated, read 9 November 2026.
- Working with skills (Claude 101), https://academy.claude.com/courses/claude-101/working-with-skills. Undated, read 9 November 2026.
- The CLAUDE.md file (Claude Code 101), https://academy.claude.com/courses/claude-code-101/the-claude-md-file. Undated, read 9 November 2026.
- A CLAUDE.md that follows (Claude Code in action), https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows. Undated, read 9 November 2026.
- The CLAUDE.md (The AI-native SDLC playbook), https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md. Undated, read 9 November 2026.
- Configuration and multi-file skills (Introduction to agent skills), https://academy.claude.com/courses/introduction-to-agent-skills/configuration-and-multi-file-skills. Undated, read 9 November 2026.
- Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude. Undated, read 9 November 2026.
- Customize Claude, https://academy.claude.com/tutorials/customize-claude-cowork. Undated, read 9 November 2026.
- How context affects Claude's performance and cost, https://academy.claude.com/tutorials/parametric-memory-and-context. Undated, read 9 November 2026.
- Teach Claude where your nonprofit keeps everything, https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-getting-started. Undated (page text is a short video summary), read 9 November 2026.
- Find funders and report on grants with Claude for Nonprofits, https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits. Undated, read 9 November 2026.
- Organize files across your desktop, https://academy.claude.com/use-cases/organize-files-by-whats-in-them. Undated, read 9 November 2026.
- Prep scattered documents for a compliance audit, https://academy.claude.com/use-cases/prep-scattered-documents-for-a-compliance-audit. Undated, read 9 November 2026.
- Design spec from scattered threads, https://academy.claude.com/use-cases/design-spec-from-threads. Undated, read 9 November 2026.
- Pattern consistency audit, https://academy.claude.com/use-cases/pattern-consistency-audit. Undated, read 9 November 2026.
- Organize your legal workflows using Projects, https://academy.claude.com/use-cases/organize-your-legal-workflows-using-projects. Undated, read 9 November 2026.
- Plan your literature review, https://academy.claude.com/use-cases/plan-your-literature-review. Undated, read 9 November 2026.
- Grant proposal assembly line, https://academy.claude.com/use-cases/grant-proposal-assembly-line. Undated, read 9 November 2026.
- Turn text threads to researched notes, https://academy.claude.com/use-cases/turn-text-threads-to-researched-notes. Undated, read 9 November 2026 (read in full; it is about connectors writing to a Notes app and has no folder-organization guidance beyond keeping notes short, so no finding cites it).
- Organize files in Google Drive, https://academy.claude.com/use-cases/organize-files-in-google-drive. Undated, read 9 November 2026.
- M&A diligence, https://academy.claude.com/use-cases/data-room-diligence. Undated, read 9 November 2026.
- Build an 'Ask the Company' agent, https://academy.claude.com/use-cases/ask-the-company. Undated, read 9 November 2026.
- Thread to decision doc, https://academy.claude.com/use-cases/thread-to-decision. Undated, read 9 November 2026.
- Write in my voice, https://academy.claude.com/use-cases/my-voice. Undated, read 9 November 2026.
- Legal research, https://academy.claude.com/use-cases/legal-research-memo. Undated, read 9 November 2026.
- Size a market using your research, https://academy.claude.com/use-cases/size-a-market-using-your-research. Undated, read 9 November 2026.
- Build a battle card library, https://academy.claude.com/use-cases/build-a-battle-card-library. Undated, read 9 November 2026.
- Audit a folder of visual assets against your guidelines, https://academy.claude.com/use-cases/audit-a-folder-of-visual-assets-against-your-guidelines. Undated, read 9 November 2026.
- Quickly prep for your week, https://academy.claude.com/use-cases/quickly-prep-for-your-week. Undated, read 9 November 2026.
- Prepare and plan from your calendar, https://academy.claude.com/use-cases/prepare-and-plan-from-your-calendar. Undated, read 9 November 2026.
- Workflow improvement planner, https://academy.claude.com/use-cases/workflow-improvement-planner. Undated, read 9 November 2026.
- Turn emails into an event tracker, https://academy.claude.com/use-cases/turn-emails-into-an-event-tracker. Undated, read 9 November 2026.
- Generate project status reports, https://academy.claude.com/use-cases/generate-project-status-reports. Undated, read 9 November 2026.
- Organize your business finances, https://academy.claude.com/use-cases/organize-your-business-finances. Undated, read 9 November 2026.
- Upload files to Claude, https://support.claude.com/en/articles/8241126-upload-files-to-claude. 23 July 2026, read 9 November 2026.
- Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects. "Updated over a week ago", read 9 November 2026.
- How can I create and manage projects?, https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects. "Updated this week", read 9 November 2026.
- Examples of projects you can create, https://support.claude.com/en/articles/9529781-examples-of-projects-you-can-create. "Updated this week", read 9 November 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts. 15 April 2026, read 9 November 2026.
- Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork. "Updated over a week ago", read 9 November 2026.
- Organize work with projects (Cowork), https://claude.com/docs/cowork/guide/projects. Live doc, read 9 November 2026.
- Cowork changelog, https://claude.com/docs/cowork/changelog. Live doc, read 9 November 2026 (first 100,000 of about 128,700 characters; October 2026 entries checked; nothing changed the findings).
- Using CLAUDE.MD files: Customizing Claude Code for your codebase, https://claude.com/resources/articles/using-claude-md-files. 25 November 2025, read 9 November 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/claude-md. Live doc (mentions v2.1.281), read 9 November 2026.
- How Claude remembers your project (older URL), https://code.claude.com/docs/en/memory. Live doc, read 9 November 2026 (checked only for AGENTS.md and the audit section).
- Explore the .claude directory, https://code.claude.com/docs/en/claude-directory. Live doc, read 9 November 2026.
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (fetched via the long-context-tips URL). Live doc, read 9 November 2026.
- Files API, https://platform.claude.com/docs/en/build-with-claude/files. Live doc, read 9 November 2026.
- Citations, https://platform.claude.com/docs/en/build-with-claude/citations. Live doc, read 9 November 2026.
- Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Live doc, read 9 November 2026 (checked for changes to the reference-file guidance).
- Models overview, https://platform.claude.com/docs/en/about-claude/models/overview. Live doc, read 9 November 2026 (model list only).
- Commands (Claude Code), https://code.claude.com/docs/en/commands. Live doc, read 9 November 2026 (the `/doctor` row only).
