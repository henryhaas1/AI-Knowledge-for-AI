# Files, memory and organization

How Claude's instruction files, memory features, notes, indexes and logs work, and what Anthropic says about keeping a large file library usable, current and non-contradictory across many chats. It matters for any folder that holds far more than one chat can read.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

## In short
As of 2026-12-28.

- Write down only what Claude couldn't find by reading your files, or wouldn't think to look for: decisions and their reasons, places where the files mislead, how to check the work, and anything you have corrected twice. (A4, A5, E1)
- Keep the instruction file Claude reads every time under about 200 lines, and put detail in files it opens only when needed. Splitting one long file into imported pieces saves nothing, because they all load together. (A2, A3, A4, A9)
- Don't let two instructions contradict each other. Claude may follow either one, and nothing tells you which. In Claude Code, `/doctor prompt-audit` looks for contradictions and outdated lines. (A4, A10, E2)
- Put anything that must last into a file. When a long chat is compacted (replaced by a summary), rules given only in the chat can be lost, and so can exact details. Claude Code brings back the files it was working on only as names, not contents. (A7, A11, B12, C6)
- For work that spans several sessions, keep a progress log and a checklist. Have Claude read them first, update them at the end, and mark a step done only after checking that it works. (B4, C1, C2)
- Use memory for lasting facts, not for long instructions or a running diary. Clear out old notes regularly: a wrong one can be carried into every new session. (B6, B7, B8)
- To make Claude forget something, delete the memory and also the chats where it came up. Removing one leaves the other. (B1, B11)
- If your school or employer has a Team or Enterprise account created before 31 October 2026, memory is set to turn on by itself on 19 January 2027 for members who haven't chosen a setting, with a few exceptions such as Claude for Teachers. Choose yours before then. (B9)
- In a big library, give files clear names and let Claude search them. If many questions draw on several files at once, overview pages that link to the sources may help too, alongside search and not in place of it. The evidence for that is one small Anthropic test on a very large library. (D1, D2, D6)
- After a major new model comes out, reread your standing instructions and remove workarounds it no longer needs. For the move to Opus 5.6, Anthropic says to leave alone what still works. (A9, E3)

## Findings

### A. The CLAUDE.md system (Claude Code, which Cowork is built on)

#### A1. CLAUDE.md files stack from the root down; files in subfolders load only when Claude touches that subfolder
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code, context
- **What it says:** Claude Code loads `CLAUDE.md` (and CLAUDE.local.md) from the working directory and every directory above it at launch. They are concatenated, not overridden: broader files first, the file nearest the working directory last. A `CLAUDE.md` inside a subfolder is not loaded at launch; it loads the first time Claude reads, writes or edits a file in that subfolder (a single-file `cat` or `head` counts as a read). Block-level HTML comments (`<!-- ... -->`) are stripped before injection, so they can hold notes for humans at no context cost.
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, sections "How CLAUDE.md files load" and "Choose where to put CLAUDE.md files". Live doc, undated (mentions Claude Code v2.1.309), read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current Claude Code docs; nothing newer found. **28 December 2026:** The page still says all of this. It adds that a CLAUDE.md in the very top folder of the disk is skipped, and that an AGENTS.md file can now take the place of a missing CLAUDE.md (A12).
- **Find on page:** "loads each one once Claude reads, writes, or edits another file"

#### A2. Imports (`@path`) organize but do not save context; paths in backticks are not imported
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code, cowork
- **What it says:** `@path/to/file` in a CLAUDE.md expands that file into context together with the CLAUDE.md, up to four hops of nested imports. Relative paths resolve from the importing file. A path with spaces needs a backslash before each space; a path in quotes is not imported. Import parsing skips Markdown code spans and code blocks, so a path written in backticks stays plain text. Imports from outside the working directory trigger a one-time approval dialog; in Cowork desktop sessions, imports in user-level files that point outside the working directory are skipped. "Imports help you organize a long file but don't reduce its context cost"
- **Source:** https://code.claude.com/docs/en/memory, sections "Import additional files" and "Write effective instructions" (Size bullet). Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; nothing newer found. **28 December 2026:** The page still says this, except that it no longer spells out what happens in Cowork on the desktop: it says only that imports in your personal files load without asking everywhere but there.

#### A3. Path-scoped rules in `.claude/rules/` load only when Claude works on matching files
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code, limits, context
- **What it says:** Markdown files in `.claude/rules/` without frontmatter load at launch like CLAUDE.md. A rule with a `paths:` list of globs loads only when Claude reads, writes or edits a matching file. `paths` is the only frontmatter field read. Rules that load on demand (and subfolder CLAUDE.md files) have a per-file size cap: 40,000 characters on a 200K-token window; on a 1M window, 200,000 characters for Opus 4.6 and Sonnet 4.6 and 150,000 for later models (so 150,000 for Opus 5.5 and Sonnet 5.5); past the cap Claude gets only the start plus a note to read the rest. After compaction, path-scoped rules and subfolder CLAUDE.md files are summarized away and reload only when a matching file is touched again.
- **Source:** https://code.claude.com/docs/en/memory, sections "Organize rules with `.claude/rules/`", "Path-specific rules", "Claude ignores the end of my subdirectory CLAUDE.md", "Instructions seem lost after `/compact`". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; the per-file cap applies from v2.1.309. **28 December 2026:** The size caps are unchanged, and the 150,000-character one covers Opus 5.6 and Sonnet 5.6 too. New on the page: a rule does not load when Claude changes a matching file through a shell command such as sed.
- **Find on page:** "200,000 characters on Claude Opus 4.6 and Claude Sonnet 4.6, and 150,000"

#### A4. Size: under 200 lines per CLAUDE.md; only say what Claude can't find; a built-in audit checks for stale and contradictory lines
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code, instructions
- **What it says:** Target under 200 lines per file (startup warnings appear past the recommended length, and also when several files together pass a combined limit). Write concrete, checkable lines; group them under headers. Review periodically to remove outdated or conflicting lines. `/doctor prompt-audit` (v2.1.283+) reports instructions written for older models, references to files or commands that don't exist, and files that contradict each other, and proposes edits without applying them. `/doctor` also proposes cuts of content Claude can derive itself, and keeps "pitfalls, rationale, and conventions". When to add a line: the same mistake twice, the same correction typed again, or something a new teammate would need.
- **Source:** https://code.claude.com/docs/en/memory, sections "When to add to CLAUDE.md", "Write effective instructions", "Audit your instruction files", "My CLAUDE.md is too large". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Extends the 30 October notes (which had the 200-line figure) with the audit tool and the file-count limit. **28 December 2026:** The 200-line target and the /doctor prompt-audit command are both still on the page. The warning about files that are too large is now described as appearing in `/status`, not at startup.

#### A5. "Describe your architecture and file layout in CLAUDE.md" is now listed as advice to stop following
- **Track:** status: disputed | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code, instructions | see: D2
- **What it says:** The Claude Code best-practices page lists this under "What you can stop doing": Claude reads the repo itself, so only write down what isn't there. The test before writing anything down: could Claude find it by reading, and would it actually go and look? If both are yes, leave it out. Items that do belong: how to check work, places where the files are misleading, decisions that were never written into the files, and anything corrected twice.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, sections "Tell Claude what it can't see", "Keep CLAUDE.md short", "What you can stop doing". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Written for coding repos; the "Where sources disagree" section notes two first-party pages that still recommend a folder map in some cases. **28 December 2026:** The advice is still on the page, and /doctor still cuts directory layouts, but Anthropic's memory page still lists project layout among the facts to keep and its large-codebase article recommends a folder list when the structure doesn't explain itself (D2). The two-question test works for both: write it down only if Claude couldn't find it, or wouldn't look.
- **Added 18 November 2026:** the TIP that opens "Tell Claude what it can't see", exact words: "Only write down what Claude can't find by reading the repo, or what it would otherwise spend time rediscovering every session." The two-question test later in the same section reads, exactly: "Could it find this by reading the code?" and "Would it actually go and look?" Source: Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Tell Claude what it can't see" (TIP box, and the numbered list later in the section). Live doc, undated; checked 18 November 2026 by exact match against the page's raw Markdown in the built-in browser and its rendered page text (which uses curly apostrophes).

#### A6. Built-in Explore and Plan helpers skip CLAUDE.md; other helpers load every level; custom helpers can opt out
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, claude-md, claude-code, memory | see: Subagents 1
- **What it says:** A non-fork helper starts with a fresh context: its own system prompt, the delegation message, every level of CLAUDE.md the main chat loads, and a git-status snapshot. "The built-in Explore and Plan agents skip this." (Both also skip git status.) The main chat's Claude Code auto memory "isn't loaded" into helpers; a fork inherits the parent conversation instead. A custom helper can set `omitClaudeMd: true` to start without user, project and local CLAUDE.md files, and can have its own persistent memory via a `memory:` field (`user`, `project` or `local` scope; first 200 lines or 25 KB of its own MEMORY.md).
- **Source:** Create custom subagents, https://code.claude.com/docs/en/sub-agents, sections "What loads at startup", "Built-in subagents", "Frontmatter reference", "Enable persistent memory". Live doc, undated (mentions v2.1.304, and v2.1.271 for `omitClaudeMd`), read 31 October 2026. Only the first 100,000 of about 113,600 characters were read.
- **Kind:** Anthropic docs
- **Current?** Current. Confirms and sharpens the 30 October notes (see "Changes"). **28 December 2026:** The skip now covers a third built-in helper, web-fetch, and it has a gap: when one of these helpers works in a subfolder, that subfolder's CLAUDE.md and matching rules still load. A helper with omitClaudeMd still gets the organization's managed file. The page no longer says in words that the main chat's auto memory isn't loaded; it just leaves it off the list of what is.

#### A7. What survives compaction: the root CLAUDE.md and plan files come back; scoped rules, subfolder files and chat-only instructions don't
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, claude-code, claude-md, skills | see: A11
- **What it says:** After compaction, the project-root CLAUDE.md, unscoped rules and auto memory are re-read from disk; a plan written in plan mode is re-injected; up to five recently edited files are re-read (files over 5,000 tokens come back only as a path); invoked skill bodies come back capped at 5,000 tokens each and 25,000 total, oldest dropped first, with truncation keeping the start of the file. Anything given only in conversation is summarized away.
- **Source:** Explore the context window, https://code.claude.com/docs/en/context-window, section "What survives compaction". Live doc, read 31 October 2026. Plan-file point also in https://code.claude.com/docs/en/large-codebases, section "Scope and plan changes that span packages".
- **Kind:** Anthropic docs
- **Current?** Current (cites v2.1.198 and v2.1.304). **28 December 2026:** What reloads from disk is unchanged. Recently used files no longer come back with their contents, only as names (A11), and the page no longer gives the token caps for skills, just that there are some.
- **Find on page:** "Project-root CLAUDE.md and unscoped rules | Reloaded from disk"

#### A8. Auto memory (Claude Code): an index file loaded every session, topic files read on demand, stale entries pruned
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, claude-code
- **What it says:** Claude writes its own notes (types: `user`, `feedback`, `project`, `reference`), skipping anything derivable from the files or already in CLAUDE.md. The directory has a MEMORY.md index (one line per memory) plus topic files. Only the first 200 lines or 25 KB of MEMORY.md load at session start; topic files are read on demand. Near the limit, Claude is told to keep one line per entry, move detail to topic files, and "merge or drop stale entries". When a memory file begins with YAML frontmatter, Claude Code records the write time in a `modified` field, which shows Claude how current the fact is. Auto memory is machine-local and not shared across machines or cloud environments.
- **Source:** https://code.claude.com/docs/en/memory, sections "Auto memory", "Storage location", "How it works". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still says this. It adds that if the index goes over its limit Claude is told to rewrite it, because everything past the limit is dropped at the next start.

#### A9. Large repos: lean root file, per-folder files, on-demand mechanisms, and review after model releases
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code, skills
- **What it says:** In a big codebase a single root CLAUDE.md either grows to cover everything or stays too generic. The doc recommends a root file for rules that apply everywhere plus per-folder files, moving reference content into skills (loaded on demand) or a search tool exposed through MCP. To keep files current: review edits like other docs, "Revisit after major model releases" (workarounds for an older model's limits become overhead), and optionally a Stop hook that proposes CLAUDE.md updates from the session transcript.
- **Source:** Set up Claude Code in a monorepo or large codebase, https://code.claude.com/docs/en/large-codebases, sections "Layer CLAUDE.md files by directory", "Centralize conventions when layering stops scaling". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still gives this advice, including the review after a major model release.

#### A10. How features load and conflict: CLAUDE.md is additive, and conflicts are left to judgment
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, skills, instructions, claude-code | see: E2
- **What it says:** CLAUDE.md files at all levels add together; "When instructions conflict, Claude uses judgment to reconcile them." Skills load only their name and description each session and full content on use; vague or overlapping descriptions make Claude load the wrong skill or miss one. Build the setup from triggers: a mistake made twice goes into CLAUDE.md; a procedure pasted a third time becomes a skill; a side task that floods the chat goes to a helper.
- **Source:** Extend Claude Code, https://code.claude.com/docs/en/features-overview, sections "Understand how features layer", "Build your setup over time", "Context cost by feature". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** Additive loading, skill descriptions and the triggers still stand. The sentence about judgment is gone: the page now says that when CLAUDE.md instructions conflict, Claude "may follow either one", so keep them consistent. For two skills or helpers with the same name it now gives a fixed order.

#### A11. After compaction, Claude Code now gives Claude only the paths of recently changed files, not their contents
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, claude-code, context
- **What it says:** When a long session is compacted (its history replaced by a summary), Claude gets the paths of up to five files it had read or edited, the most recently modified ones, so it can open them again. This applies from Claude Code v2.1.345. So after a compaction, Claude knows what a file said only as far as the summary recorded it, until it opens the file again. Commands and helpers running in the background keep going, and Claude is reminded of them.
- **Source:** Explore the context window, https://code.claude.com/docs/en/context-window, "What survives compaction". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. It overtakes the part of A7 that says up to five files are re-read; the page said that on 31 October 2026.
- **Find on page:** "Claude gets the paths of up to five"

#### A12. Claude Code now reads an AGENTS.md file on its own, but only when there is no CLAUDE.md
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, claude-code, coding-agents
- **What it says:** AGENTS.md is the instruction file other coding tools use. Claude Code reads it as the project's instructions if there is no CLAUDE.md or CLAUDE.local.md in the working folder or above it; your personal `~/.claude/CLAUDE.md`, an organization's managed file and `.claude/rules/` files don't count, and keep loading alongside it. The trap: adding either of those files, even a private CLAUDE.local.md, makes Claude stop reading AGENTS.md. To have both, put `@AGENTS.md` in the CLAUDE.md, or change "Project instructions" in `/config`.
- **Source:** How Claude remembers your project, https://code.claude.com/docs/en/memory, "AGENTS.md". Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes, from Claude Code v2.1.277. Adds to A1.
- **Find on page:** "stops Claude from reading AGENTS.md for you"

### B. Claude's memory in the Claude app, Cowork, and the API

#### B1. Claude app memory now saves individual topics as you chat; projects have their own memory plus account memory
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, claude-app, cowork, privacy
- **What it says:** The current memory experience saves topics during chats (not a 24-hour summary, which is now legacy). It focuses on role, projects, people and places, communication and technical preferences, and ongoing project details. Sensitive topics are not stored by default. Topics can be viewed and edited under Settings > Your Claude > Your memory, or changed by telling Claude; changes apply from the next conversation. Each project has its own memory; inside a project Claude uses that project's memory plus account memory from non-project chats (not other projects' memory), unless "Use account memory" is turned off for the project. Deleting a chat does not delete memories made from it. The article does not discuss how memory interacts with project instructions or files.
- **Source:** Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, sections on current vs legacy memory, "Project-specific memory", "Viewing and editing". Page says "Updated today" (31 October 2026).
- **Kind:** Anthropic docs (support)
- **Current?** Current; replaces the September 2025 announcement's "separate memory for each project" model (see "Changes"). **28 December 2026:** The help page still says this. It adds that what is saved in a project can also be used in chats outside it, unless "Use account memory" is off for that project.
- **Find on page:** "memory as a set of individual topics as you chat"

#### B2. Cowork: memory behavior depends on local vs cloud, and each Cowork project has its own memory store
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, cowork, claude-app | see: Projects, folders and workspaces C5
- **What it says:** Memory is shared between Chat and Cowork when Cowork runs in the cloud; Cowork sessions that run only on the computer do not use account memory, and memory from such tasks stays with those tasks. The memory setting is fixed when a task starts. A Cowork project bundles folders, standing instructions, links and a project-scoped memory store; what Claude learns in a session is saved to that project's memory. Per support article 14116274, a project also shares memory with non-project chats unless "Use account memory" is turned off on the project's page. Cowork loads skills and connectors from the claude.ai account, not from `~/.claude`. Anthropic Academy adds that the context that carries reliably is the context set up deliberately (instructions, folders), not memory Claude builds on its own (paraphrase).
- **Source:** support article 11817273 (as B1), Cowork section; Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823, "Memory" ("Updated today"); Organize work with projects, https://claude.com/docs/cowork/guide/projects, "What a project holds" and "Work inside a project" (live doc); Cowork overview, https://claude.com/docs/cowork/overview.md (live doc); Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274 ("Updated today"); Anthropic Academy, Standing context: Global instructions and projects, https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context, "Memory" (undated, © 2026). All read 31 October 2026.
- **Kind:** Anthropic docs (support, product docs, Academy)
- **Current?** Current but in flux: the pages describe a recent merge of Chat and Cowork and differ in detail (see "Where sources disagree"). **28 December 2026:** The memory rules hold, and the Academy lesson now agrees that account memory reaches Cowork tasks only when they run in the cloud, which settles that disagreement. What changed is where a project lives: new ones are saved to your Claude account and older local ones are moved there with a copy of their memory, though the product docs still say they stay on your computer.
- **Find on page:** "Memory from Cowork tasks that ran only on your computer stays"

#### B3. claude.ai projects switch to search (RAG) when project knowledge nears the context limit
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-30 | checked: 2026-12-28 | shelf: 120d | about: rag, claude-app, context
- **What it says:** When a project's knowledge approaches the context window limit, Claude automatically uses a project-knowledge search tool to retrieve relevant passages instead of loading everything. Tips: clear descriptive file names, group related documents, name specific documents when asking.
- **Source:** Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015. Page says "Updated yesterday", read 31 October 2026.
- **Kind:** Anthropic docs (support)
- **Current?** Current. **28 December 2026:** The article, now dated 30 October 2026, says the same.
- **Find on page:** "approaches the context window limit, Claude will automatically enable RAG mode"

#### B4. The API memory tool: a client-side `/memories` folder, checked first, with an "assume interruption" protocol
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, api, agents, compaction
- **What it says:** Claude asks for file operations (view, create, str_replace, insert, delete, rename) under `/memories`; the application stores them. When the tool is on, the API adds a system-prompt protocol: view the memory directory before anything else, record progress as you go, and "ASSUME INTERRUPTION: Your context window might be reset at any moment". For when Claude creates cluttered memory files, the page offers a sample prompt: keep content up to date, coherent and organized, rename or delete files that are no longer relevant, and do not create new files unless necessary. It also suggests scoping what gets written to the topic. (The delete instruction matters for a system with a never-delete rule.) Suggested multi-session pattern: a first session writes a progress log and a checklist of the work; later sessions read them first and update them at the end; mark an item done only after end-to-end checking. Security: validate paths, cap file sizes, expire old files.
- **Source:** Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool, sections "How it works", "Prompting guidance", "Multi-session software development", "Security considerations". Live doc (examples use `claude-opus-5-5`), read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current (the page itself says both "all models" and "all Claude 4 and later models"). **28 December 2026:** The built-in instruction, the clean-up prompt and the multi-session pattern are all still there, and the examples now use Opus 5.6.

#### B5. Managed Agents memory stores: many small focused files, versioned, read-only where possible, consolidated by "dreaming"
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, managed-agents, prompt-injection, agents
- **What it says:** Memory stores mount as folders under `/mnt/memory/` and are read and written with ordinary file tools. Store memory as "many small focused files, not a few large ones" (cap 100 kB per memory), grouped by path. Every change creates an immutable version for audit and rollback; versions are kept 30 days, though the recent versions of a live memory are always kept. Attach reference material `read_only`, because a prompt injection could write bad content that later sessions trust. A separate "dreams" job reads a store plus up to 100 past session transcripts and writes a separate output store with duplicates merged and stale or contradicted entries replaced with the latest value; it never modifies the input store. You review the output store, then use it or discard it. The dreams page notes that "over many sessions a memory store accumulates duplicates, contradictions, and stale entries".
- **Source:** Using agent memory, https://platform.claude.com/docs/en/managed-agents/memory, sections on mounting, organization, versions, access, "Best practices" (live doc; beta header `agent-memory-2026-07-22`). Dreams, https://platform.claude.com/docs/en/managed-agents/dreams, "What dreaming is", "How it is reviewed" (live doc; research preview, header `dreaming-2026-04-21`). Memory for Claude Managed Agents, https://claude.com/blog/claude-managed-agents-memory (23 April 2026), for the file-based design rationale. All read 31 October 2026.
- **Kind:** Anthropic docs; Anthropic news (blog)
- **Current?** Current (2026 betas; the dreams example uses `claude-opus-5-5`; the memory page names no model). **28 December 2026:** The size cap, the small-files advice, the read-only warning and the dreaming process are all still on the pages, still in beta or preview, and dreams now run on Opus 5.6 and Sonnet 5.6. On your own machines, syncing adds ways to lose a change (B15).

#### B6. Memory holds stable facts; long playbooks belong in files
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, instructions
- **What it says:** In Claude Tag (Slack), Anthropic's guidance is that memory is a curated note, not a transcript: keep saved instructions short, because "memory works best holding stable facts, not a running log of events". Longer playbooks belong in documents Claude can read. After correcting an entry, have Claude record the fix; periodically prune entries the work has outgrown (a weekly review works well).
- **Source:** What Claude Tag remembers, https://claude.com/docs/claude-tag/users/memory, sections "Make an instruction stick", "Check and correct what Claude Tag remembers". Live doc (public beta), read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; written for a different product (Claude Tag), but it is Anthropic's most explicit statement on memory hygiene. **28 December 2026:** Every point is still on the page. Claude Tag's channel instructions now give a firmer home to a rule that has settled (B14).

#### B7. Fable 5: one lesson per note, update rather than duplicate, delete notes that prove wrong
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, fable-5, skills | see: Current models H5
- **What it says:** Fable 5 does well when it can record lessons from earlier runs and refer back to them. Suggested instruction: one lesson per file with a one-line summary at the top; don't save what the files or chat history already record; update an existing note rather than creating a duplicate; "delete notes that turn out to be wrong". The page also says older skills are often too prescriptive for Fable 5 and the model "does a good job of updating skills as it works".
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, sections "Construct a memory system" and "Recommended scaffolding changes". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5. The Fable 5.1 page doesn't repeat or contradict it. **28 December 2026:** The advice is still on the Fable 5 page, but that model has been overtaken. The part that carries over is deleting notes that are wrong or out of date: the Fable 5.2 page asks for it more strongly, because old cautions pile up and it follows them closely. The fixed note format has not been repeated for newer models.

#### B8. Memory loaded into every session costs tokens, can spread a wrong note, and isn't guaranteed to be followed
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-11-06 | checked: 2026-12-28 | shelf: 365d | about: memory, context, claude-md, instructions
- **What it says:** A research post on agent memory says promoting memories into a new session must be done carefully. Exact words: "Injected memories use up valuable tokens, and an incorrect note can be carried into every session." It adds that "Loading a note also doesn’t guarantee that Claude acts on it", citing Claude Code's documentation that longer instruction files reduce adherence. So the top layer of the memory hierarchy has to stay relatively small, and much of "dreaming" (an offline review) is moving detail down the hierarchy and leaving links behind.
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory, section "Dreaming can promote notes up the memory hierarchy". Lance Martin, published 6 November 2026. Read 18 November 2026; quotes confirmed by separate targeted fetches (the page uses curly apostrophes).
- **Kind:** Anthropic research post
- **Current?** New since this file's 31 October research. The same post is summarized in `Projects, folders and workspaces.md` and `Designing AI systems and agents.md` for other points. **28 December 2026:** Nothing newer from Anthropic's research was found, and the quoted words are on the page.

#### B9. On 19 January 2027, memory turns on for members of older Team and Enterprise organizations who never chose a setting
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: memory, claude-app, cowork, privacy
- **What it says:** Memory is on by default on Free, Pro, Max and Ultra. In most Team and Enterprise organizations created on or after 31 October 2026 it also starts on for each member. In older ones it is off until a member turns it on, but on 19 January 2027 it turns on for everyone who hasn't chosen. An owner who wants it off for all has to switch it off in Organization settings > Capabilities before then. It may not apply where an organization sets its own data retention, and memory doesn't start on in HIPAA-enabled, government or Claude for Teachers organizations.
- **Source:** Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "What is Claude's memory?" and "Controls for Team and Enterprise plan owners". Read except the section on the older memory system.
- **Kind:** documented. Anthropic announcing a change that has not happened yet.
- **Current?** Yes on 28 December 2026. Adds to B1. The update note on Anthropic's 25 August 2026 announcement (https://claude.com/resources/articles/claudes-memory-works-everywhere-and-you-decide-whats-in-it) still says nothing changes for older organizations; the help page, updated this week, gives the newer and more exact rule.
- **Find on page:** "members who haven't chosen a setting"

#### B10. On Pro, Max and Ultra, Claude now tidies its own app memory: it merges duplicates and moves outdated lines under a History heading
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, claude-app
- **What it says:** On Pro, Max and Ultra, Claude reviews your memory in the background from time to time. It links related notes, merges duplicates and moves outdated lines under a History heading in the same note. Lines it removes are kept for up to 30 days, and support may be able to restore them if asked within 14. Pausing or resetting memory stops this, and the kept lines are then usually deleted within a week. Also rolling out on these plans: Claude finds the saved memory that fits your message by itself, though not in projects or Cowork tasks.
- **Source:** Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "How Claude reviews your memory" and "How Claude finds relevant memory". Read except the section on the older memory system.
- **Kind:** documented. Anthropic on its own product, with no figures on how well it judges what is outdated.
- **Current?** Yes. New here. It is also an Anthropic example of marking what has been overtaken inside one note, which this file's October research had barely found.
- **Find on page:** "moves outdated lines under a History heading"

#### B11. Deleting a memory doesn't remove it from chats where Claude already used it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: memory, claude-app, privacy
- **What it says:** Once Claude uses something from memory in a chat, that text is part of the chat. Editing, deleting or resetting memory clears it from memory and from future chats only; to remove it from an old chat you have to delete that chat. "Reset memory" wipes everything, project memories included, and can't be undone. "Pause memory" keeps what is saved but neither uses it nor adds to it.
- **Source:** Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273, "Turn memory on or off for your account" and "Data retention and privacy". Read except the section on the older memory system.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. The other half of B1, which says deleting a chat doesn't delete the memories made from it: to remove something from both places, delete both. Stored copies can last longer: up to 30 more days for deleted data, and up to five years for replies in chats you rated.
- **Find on page:** "but not from chats where it was already used"

#### B12. Memory only brings back what was saved, so tell an agent which kinds of detail to write down
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 120d | about: memory, compaction, api, agents, prompting
- **What it says:** When a long run is compacted, the summary can drop something needed later, such as a rule set at the start. If the summary leaves the rule out and the agent never saved it as a note, it is lost. The course's fix is to name what to save in the system prompt, for example: "Save each rule and decision for this task in memory." The reminder to look at the notes first is part of the system prompt, which compaction leaves alone, so it still works afterwards.
- **Source:** Use the memory tool to save details your AI agent needs later, https://academy.claude.com/courses/give-claude-the-right-context/add-the-memory-tool-to-a-long-running-agent, "Tell Claude which details to save". Read in full.
- **Kind:** documented. An Anthropic course on its own tool; the examples are made up, not measured.
- **Current?** Yes. Adds the practical step to B4 and C6. Naming what matters is different from a rule that limits what to save: "record only failures" cut the benefit of memory in Anthropic's tests (`Designing AI systems and agents.md`, E1).
- **Find on page:** "tell Claude which details to save"

#### B13. For builders: check where every memory path really ends up before touching a file
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 365d | about: memory, api, security, agents
- **What it says:** With the memory tool, your code runs whatever file path Claude sends, and `/memories/../../secrets.env` starts correctly but leads out of the folder. Refuse a command if the path doesn't start with `/memories`, contains `..` or a backslash, really ends up outside the folder (a symbolic link can point anywhere), or would delete or rename the memory folder itself. Check both paths of a rename. In the error, name only the path Claude sent, so real file locations stay out of the chat.
- **Source:** Use the memory tool to save details your AI agent needs later, https://academy.claude.com/courses/give-claude-the-right-context/add-the-memory-tool-to-a-long-running-agent, "Protect your other files from Claude's memory commands". Read in full.
- **Kind:** documented. An Anthropic course on its own tool.
- **Current?** Yes. Spells out the "validate paths" line in B4.
- **Find on page:** "A symbolic link inside the folder can"

#### B14. In Claude Tag, try a rule as a memory note first, then move it into the channel's instructions once it has settled
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: unknown | checked: 2026-12-28 | shelf: 120d | about: memory, instructions
- **What it says:** Claude Tag (Claude in Slack) keeps two lasting things: notes Claude writes, or that you ask it to write, and channel instructions a person types into the settings page. If the two disagree, Claude follows the instruction. So test a rule by saying "remember for this channel", and promote it once it has proved itself. Even instructions are guidance: anything that must never happen needs a setting or an access control. Changes to instructions apply to new threads.
- **Source:** Refine Claude's work through memory and instructions, https://academy.claude.com/courses/introduction-to-claude-tag/refine-claudes-learning-through-feedback, "How Claude learns", "Channel instructions", "To recap". Read in full.
- **Kind:** documented. An Anthropic course on its own product.
- **Current?** Yes. Adds to B6, and is an exception to E2: here Anthropic does say which source wins.
- **Find on page:** "If a note and an instruction disagree"

#### B15. For builders: when agents run on your own machines, a memory change can be lost even though the tool reported success
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: managed-agents, memory, multi-agent
- **What it says:** In a self-hosted sandbox, the memory folder is a copy that a worker program syncs with the store (B5). It syncs after a tool call, at most every 15 seconds by default, not on a timer. If a memory changed in both places since the last sync, the store's version wins, and the agent's edit or deletion is lost. The agent isn't told; the only sign is a warning in the worker's log. If the store's copy was deleted while the agent edited its own, the memory comes back. A last sync, when the session ends or has been idle too long, can take up to 60 seconds, and anything not uploaded by then is lost. Two running sessions see each other's changes only after both have synced.
- **Source:** Memory stores in self-hosted sandboxes, https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-memory, "How the worker handles memory", "Configure sync" and "Conflicts". Page text read, not the code.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Current, in beta. It covers stores attached for reading and writing; from a read-only store nothing is ever uploaded.
- **Find on page:** "change or deletion is lost, even though the tool call succeeded"; "Changes not uploaded by then are lost"

### C. Progress files, plans and logs for long work

#### C1. Long-running harness: initializer writes a progress file, a feature checklist and git history; each new session reads them first
- **Track:** status: current | by: Anthropic (Justin Young) | from: anthropic | published: 2025-11-26 | checked: 2026-12-28 | shelf: 365d | about: harness, agents, memory, opus-4.5
- **What it says:** Each session starts with no memory, like engineers on shifts without a handoff. Two failures: trying to do too much and leaving half-done, undocumented work; and a later session seeing progress and declaring the whole job finished. Fix: a first session writes a progress log, a full feature list with every item marked failing, and an initial commit; each later session confirms its directory, reads the git log and progress file, picks one unfinished item, checks nothing is broken, works, then commits and updates the log. The checklist was JSON because the model is "less likely to inappropriately change or overwrite JSON files compared to Markdown files", and agents were prompted to edit only each item's pass status (an instruction, not an enforced limit).
- **Source:** Effective harnesses for long-running agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents, sections "Environment management" > "Feature list", and the failure-modes table. 26 November 2025.
- **Kind:** Anthropic engineering post
- **Current?** Uses Opus 4.5 as its example model (the post names no target model; metadata shows modification 18 October 2026). The March 2026 harness post (C3) dropped context resets for Opus 4.5+ but kept a planner and file-based hand-offs; nothing newer contradicts the progress-file pattern. **28 December 2026:** Tested on an old model, but Anthropic's live page on the memory tool still teaches the same routine: a progress log and a checklist set up first, read at the start of every session and updated at the end.

#### C2. Structured formats for status, free text for progress notes, git as the log
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, agents, context, compaction
- **What it says:** Across several context windows, use a different prompt for the first window, keep tests in a structured file, and decide between a fresh window and compaction (latest models are very good at rediscovering state from files, so a fresh window can beat compaction). State management: "use JSON or other structured formats to make schema requirements explicit to Claude" for test results and task status; unstructured text for general progress notes; git for history and checkpoints. For complex research, the page's sample research prompt asks Claude to persist a hypothesis tree or research-notes file and track confidence.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, sections "Workflows across multiple context windows", "State management best practices", "Research and information gathering". Live doc covering current models including Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The advice is still on the page, which now covers Opus 5.6 and Sonnet 5.6 as well.

#### C3. Plans stay high-level; agents hand off through files; parts are removed as models improve
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: harness, agents, opus-4.5, opus-4.6 | see: Designing AI systems (December 2026) 3
- **What it says:** A planner turned a short prompt into a product spec but kept it high-level on purpose, because detailed decisions written up front that turned out wrong cascaded into the build. Before each work chunk, the builder and the judge agreed in writing what "done" meant. Agents communicated through files: "one agent would write a file, another agent would read it". With Opus 4.6 the sprint structure was removed; the planner and a single end-of-run judge were kept. Parts were removed one at a time to see which were load-bearing.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, sections "Why naive implementations fall short", "The architecture", "Removing the sprint construct". 24 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Opus 4.5/4.6; the newest Anthropic harness post found. **28 December 2026:** High-level plans and hand-offs through files still make sense, but which parts were needed was only shown on Opus 4.5 and 4.6. It is also no longer Anthropic's newest post on harnesses: one from 8 December 2026 pushes further on removing parts that newer models don't need.

#### C4. A shared repo kept continuity: frequently updated READMEs, progress files, and a log of failed approaches
- **Track:** status: partly | by: Anthropic (Nicholas Carlini) | from: anthropic | published: 2026-02-05 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, agents, harness, opus-4.6 | see: C2
- **What it says:** In the parallel-Claude C compiler project, each session started in a fresh container, so the author told agents to "maintain extensive READMEs and progress files" updated with current status; a stuck agent kept a running document of failed approaches and remaining tasks. Logging was designed for Claude: few console lines, details in log files, errors written as "ERROR" on the same line as the reason so grep finds them, and precomputed summary statistics.
- **Source:** Building a C compiler with a team of parallel Claudes, https://www.anthropic.com/engineering/building-c-compiler, sections on the harness, writing tests for Claude, and parallelism. 5 February 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written for Opus 4.6; nothing newer found. **28 December 2026:** One project on Opus 4.6; no repeat on newer models was found. Progress files are still advised in the live docs (C2); the log of failed approaches was something Claude did when stuck, not a tested rule.

#### C5. A written spec, then a fresh session to build from it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, prompting, delegation
- **What it says:** When the goal is unclear, have Claude interview you (multiple-choice questions) until it can write a spec file; then start a fresh session from it, so work begins with clean context and a written definition of done, and point the reviewer at the same spec.
- **Source:** https://code.claude.com/docs/en/best-practices, section "Brainstorm with Claude first". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Already noted briefly in the 30 October notes; included for the reviewer link. **28 December 2026:** The page still says this, including starting a fresh session from the spec.
- **Find on page:** "start a fresh session to build from it, so the build begins"

#### C6. What a compaction summary should keep, and what memory and compaction each preserve
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, memory, fable-5.1, sonnet-4.6 | see: B12
- **What it says:** For client-side compaction on Fable 5.1, give an explicit summary instruction listing what to keep, including what was "decided, agreed, ruled out, or established as a preference, constraint, or boundary", options "raised, tried, or set aside", current status, open items, and exact details. A March 2026 cookbook measured that compaction keeps high-level facts but often loses verbatim specifics (obscure values survived 0 of 3 probes; one notebook run with three probes of each kind; illustrative, not a general rate), while memory is lossless for what was saved; a second session with saved notes made half the file reads. Its rule of thumb: compaction compresses the window, clearing drops re-fetchable data, and "memory moves information out of the window so it survives across sessions".
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, compaction guidance (live doc); Context engineering: memory, compaction, and tool clearing, https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools, section "Mapped to the research agent" and the probe results (20 March 2026, Sonnet 4.6). Both read 31 October 2026; only the first 100,000 of about 106,000 characters of the cookbook were read.
- **Kind:** Anthropic docs; Anthropic GitHub/cookbook
- **Current?** Fable 5.1 guidance is current; the cookbook was run on Sonnet 4.6. **28 December 2026:** The general point holds: a summary keeps the gist and drops odd details, so save what must survive (B12). The summary prompt was written for Fable 5.1, which has been replaced, and the Fable 5.2 page has no version of it; the Sonnet 5.6 page has two prompts of its own, one to keep file paths and one to keep early details.

### D. Searching a large library instead of reading it all

#### D1. Just-in-time retrieval: keep light references, load on demand; names, folders and timestamps are signals
- **Track:** status: current | by: Anthropic (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield) | from: anthropic | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: context, search, agents
- **What it says:** Instead of loading all data up front, agents keep references (file paths, queries, links) and load content with tools when needed; Claude Code inspects large files with `head`, `tail` and targeted searches. A hybrid works well: some context up front (CLAUDE.md), the rest found with glob and grep. Metadata guides the search: "Folder hierarchies, naming conventions, and timestamps all provide important signals" for both humans and agents. Structured note-taking (e.g. a NOTES.md, to-do lists) keeps progress across many steps; helpers return condensed summaries (often 1,000 to 2,000 tokens).
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, sections on just-in-time context, structured note-taking, sub-agent architectures. 29 September 2025.
- **Kind:** Anthropic engineering post
- **Current?** Written for Sonnet 4.5 era; nothing newer contradicts it (the May 2026 blog in D2 repeats the approach). **28 December 2026:** The post is old, but Anthropic's live memory-tool page still teaches loading on demand and points to it.

#### D2. Claude Code chose agentic search over an embedding index, partly because indexes go stale
- **Track:** status: disputed | by: Anthropic | from: anthropic | published: 2026-05-14 | checked: 2026-12-28 | shelf: 365d | about: search, claude-code, claude-md, embeddings | see: A5
- **What it says:** Claude navigates by walking folders, reading files, grepping and following references, with no index. Embedding indexes can lag behind changes and return renamed or deleted material without warning; with agentic search "There's no embedding pipeline or centralized index to maintain". The trade-off: it needs good starting context (CLAUDE.md, skills), and very broad searches can exhaust context. When folder structure doesn't explain itself, add a root Markdown file listing each top-level folder with a one-line description; in huge trees, layer it (root describes top level, subfolder files add detail). Keep the root CLAUDE.md to pointers and critical gotchas; expect a meaningful configuration review every three to six months, and another whenever performance feels plateaued after major model releases.
- **Source:** How Claude Code works in large codebases: best practices and where to start, https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start. 14 May 2026.
- **Kind:** Anthropic news (Claude blog)
- **Current?** Current. **28 December 2026:** Only the folder-list advice is disputed (A5). Searching the live files instead of keeping a prebuilt index has not been overtaken by anything found, and a November 2026 test found that linked overview pages add something on top of search (D6).

#### D3. Contextual retrieval: if the library fits in context, skip retrieval; otherwise add context to each chunk
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2024-09-19 | checked: 2026-12-28 | shelf: 365d | about: rag, embeddings, context, claude-3 | see: D2
- **What it says:** Chunks lose meaning when split from their document (e.g. a sentence that doesn't name the company or period). Prepending a short, document-aware context to each chunk before indexing cut failed retrievals by 35% (embeddings), 49% (embeddings plus BM25 keyword search) and 67% (plus reranking). "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)," just put it all in the prompt.
- **Source:** Introducing Contextual Retrieval, https://www.anthropic.com/engineering/contextual-retrieval, sections on the problem, results, and the note on smaller knowledge bases. 19 September 2024.
- **Kind:** Anthropic engineering post
- **Current?** Written for Claude 3 models (Claude 3 Haiku generated the context); the 200,000-token threshold predates 1M-token windows. Nothing newer replaces it; the newer posts favor agentic search for local files. **28 December 2026:** Adding context to each piece is still a sound method, but the percentages come from 2024 models, and the 200,000-token line was set when that was the whole window; current models take 1 million. Anthropic's newer advice for files on a computer is search on demand (D2).

#### D4. Reference files: one level deep, a table of contents past 100 lines, descriptive names, consistent terms, an "old patterns" section
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: skills, instructions, context
- **What it says:** In skills, keep references one level deep from the main file, because "Claude might partially read files when they're referenced from other referenced files" (e.g. previewing with `head -100`). Give reference files over 100 lines a table of contents at the top so a partial read still shows the scope. Name files for their content and organize folders by domain. Use one term for one thing throughout. Avoid time-sensitive statements; put superseded material under a clearly marked "old patterns" section. Keep the main SKILL.md under 500 lines. Show grep commands for finding things in reference files.
- **Source:** Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, sections "Avoid deeply nested references", "Structure longer reference files with table of contents", "Avoid time-sensitive information", "Use consistent terminology", "Progressive disclosure patterns". Live doc, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current; the Fable 5 page adds that older skills may be too prescriptive for Fable. **28 December 2026:** All of these are still on the page.

#### D5. Search tools beat list-everything tools; return readable names; truncate with helpful messages
- **Track:** status: current | by: Anthropic (Ken Aizawa) | from: anthropic | published: 2025-09-11 | checked: 2026-12-28 | shelf: 365d | about: mcp, agents, context, search
- **What it says:** Returning every record wastes an agent's limited context; build targeted search tools (search, not list). Return human-readable fields rather than opaque IDs (this improved retrieval precision); offer concise and detailed response modes; paginate or truncate with defaults, and make truncation and error messages say how to narrow the search. Claude Code caps tool responses at 25,000 tokens by default.
- **Source:** Writing effective tools for agents, https://www.anthropic.com/engineering/writing-tools-for-agents, sections "Choosing the right tools for agents", "Returning meaningful context from your tools", "Optimizing tool responses for token efficiency". 11 September 2025 (page metadata shows a 13 October 2026 modification).
- **Kind:** Anthropic engineering post
- **Current?** Written in the Claude 4 era; nothing newer contradicts it. **28 December 2026:** The principles stand, and Claude Code's docs still give 25,000 tokens as the default limit for results from connected tools.
- **Find on page:** "we restrict tool responses to 25,000 tokens by default"

#### D6. In one small test on a very large library, linked overview pages plus search beat search alone; overview pages alone did worse
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-11-06 | checked: 2026-12-28 | shelf: 365d | about: search, memory, context, agents, opus-5
- **What it says:** Anthropic had Claude build a wiki (linked summary pages, checked against the sources) over a company's 350,000 or so files, then asked 25 questions. Search alone met 53% of the grading criteria, the wiki alone 48% at best, and both together 61%, saving about 20,000 tokens per question (not counting the work of building the wiki). In a second test, 24 questions on merger documents, the items that drew on several documents scored 87% with the wiki and 73% with search alone. On a legal-brief task where most answers sat in one document the wiki gave no clear gain, and on another the wiki grew larger than its sources.
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory, "Dreaming can build new memory representations". Read in full.
- **Kind:** measured. Anthropic on its own model (Opus 5 built the wiki over 128 sessions); small question sets, no margin of error given, and the text doesn't say which model answered the questions.
- **Current?** Yes, the newest test found; not repeated on Opus 5.6. It adds to D2, and is the closest thing found to evidence on whether a big folder of notes needs an index. It gives no size at which one starts to pay off. The post's other results are in `Designing AI systems and agents.md`, E1.
- **Find on page:** "rose from 54% to 61%"

### E. Decision records and stale or contradictory files

#### E1. Decisions that were never written into the files are among the few things worth writing down
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, memory, instructions, compaction
- **What it says:** The information Claude can't find by reading includes "a decision your team made in a meeting"; CLAUDE.md should hold decisions that aren't in the files. Auto memory's `project` type is for ongoing work, deadlines and decisions that can't be derived from the files. Fable 5.1 compaction summaries should keep what was "decided, agreed, ruled out, or established as a preference, constraint, or boundary" and options "raised, tried, or set aside". Claude Tag saves "decisions the channel made" as notes.
- **Source:** https://code.claude.com/docs/en/best-practices, "Tell Claude what it can't see" and "Keep CLAUDE.md short"; https://code.claude.com/docs/en/memory, "Auto memory"; Fable 5.1 page (C6); Claude Tag memory page (B6). All read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. No first-party page describes a dedicated decision-log format (see "What first-party sources don't cover"). **28 December 2026:** All four pages still say this, though the summary list comes from the page for Fable 5.1, now replaced by Fable 5.2.

#### E2. Contradictions are resolved arbitrarily or by judgment, not by a rule
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-md, instructions, claude-code
- **What it says:** If two instructions contradict, "Claude may pick one arbitrarily" (memory page, already in the 30 October notes); user-level and project-level rules don't override each other, so Claude may follow either. The features page says Claude "uses judgment to reconcile them". The steering blog says, of instructions appended to the system prompt, that adherence weakens as more are added, particularly if any contradict; separately, it says every extra CLAUDE.md line "dilutes adherence to the instructions that actually matter". Remedy offered: review all instruction files periodically, or run `/doctor prompt-audit`.
- **Source:** https://code.claude.com/docs/en/memory, "Write effective instructions", "User-level rules", "Claude isn't following my CLAUDE.md"; https://code.claude.com/docs/en/features-overview, "Understand how features layer"; Steering Claude Code, https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more, "Appending the system prompt" (18 June 2026). All read 31 October 2026.
- **Kind:** Anthropic docs; Anthropic news (blog)
- **Current?** Current. **28 December 2026:** The features page has dropped the line about judgment and now says Claude may follow either instruction, so the live Claude Code pages agree that no rule decides between CLAUDE.md files, and "by judgment" in the title no longer has a source. Claude Tag is an exception: there a written channel instruction beats a memory note (B14).

#### E3. Workarounds and instructions go stale as models improve; re-check them after each model release
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, harness, claude-md, opus-5.6
- **What it says:** Harness parts encode assumptions about what the model can't do, and "they can go stale as models improve" (the Sonnet 4.5 to Opus 4.5 change made context resets unnecessary). Claude Code docs: revisit CLAUDE.md after major model releases; the prompt audit flags instructions written for older models. The Fable 5 page says its capability improvements are "a good prompt to re-evaluate which instructions, tools, and guardrails are still needed", and older skills can degrade output.
- **Source:** Scaling Managed Agents: Decoupling the brain from the hands, https://www.anthropic.com/engineering/managed-agents (8 April 2026), intro and "The session is not Claude's context window"; https://code.claude.com/docs/en/large-codebases, "Layer CLAUDE.md files by directory"; Fable 5 page (B7). All read 31 October 2026.
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** Current. **28 December 2026:** Both the post and the docs still say this. For the move from Opus 5.5 to 5.6 Anthropic adds a limit: keep what works and change only what misbehaves (`Current models.md`, J1).

#### E4. Keep a full record outside the context; let the reader pull slices
- **Track:** status: current | by: Anthropic (Lance Martin, Gabe Cemaj, Michael Cohen; Jeremy Hadfield and others on the research system) | from: anthropic | published: 2026-04-08 | checked: 2026-12-28 | shelf: 365d | about: managed-agents, compaction, memory, multi-agent
- **What it says:** In Managed Agents, the session is an append-only log stored outside Claude's context; compaction and trimming discard information irreversibly, so anything that may be needed later must be stored elsewhere, and the harness chooses which slices to load (rewind, reread before acting). The multi-agent research system had the lead agent save its plan to memory because context past 200,000 tokens would be truncated, and had helpers write outputs to files and pass back lightweight references, avoiding a "game of telephone".
- **Source:** https://www.anthropic.com/engineering/managed-agents, "The session is not Claude's context window" (8 April 2026); How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system, "Architecture overview for Research" and Appendix (13 June 2025). Both read 31 October 2026.
- **Kind:** Anthropic engineering posts
- **Current?** Managed Agents post is current (Opus 4.5 era and later); the research-system post was written for Claude 4 models and nothing newer contradicts it. **28 December 2026:** The principle is unchanged. The 200,000-token cut-off belonged to the 2025 research system; current models have windows of 1 million tokens.
- **Find on page:** "context object that lives outside Claude’s context window"; "context window exceeds 200,000 tokens it will be truncated"

## Changes since the 30 October notes

- **Helpers (sharpened).** The 30 October notes said a non-fork helper loads CLAUDE.md and that Explore and Plan are the exception. Confirmed. New details: Explore and Plan also skip the git-status snapshot; Claude Code's auto memory is not loaded into any non-fork helper; custom helpers can set `omitClaudeMd: true` and can have their own `memory:` store (A6). A local test on 30 October found that a general helper saw the user's memory and an Explore helper saw only the memory profile. That memory is the Claude app's memory, delivered by the harness, which the sub-agents page does not describe; the docs neither confirm nor contradict the test.
- **CLAUDE.md size (extended).** Still "under 200 lines". New: imports don't reduce context cost (A2); a combined-size warning across several instruction files; per-file caps for on-demand files (A3); `/doctor prompt-audit` for stale, missing-file and contradictory instructions (A4).
- **Folder layout in CLAUDE.md (new).** The best-practices page now lists "Describe your architecture and file layout in `CLAUDE.md`" under "What you can stop doing" (A5). Other first-party pages differ (see "Where sources disagree").
- **Fresh window vs compaction (nuanced).** The 30 October notes quoted "consider starting with a brand new context window rather than using compaction". The prompting page still says a fresh window can beat compaction because models rediscover state from files well (C2). But the Claude Code best-practices page says running out of context is now rare (1M windows, automatic compaction), and the March 2026 harness post dropped context resets for Opus 4.5+ (C3). The "after two failed corrections, `/clear`" advice is unchanged.
- **Claude app memory (updated).** The September 2025 announcement described "a separate memory for each project". The current support article says a project uses its own memory plus account memory by default, unless "Use account memory" is turned off, and memory is saved as topics during chats rather than as a daily summary (B1).
- **"Skills for prior models are too prescriptive" (confirmed).** The Fable 5 page still says this (B7); the Fable 5.1 page doesn't contradict it.

## Where sources disagree

- **Should CLAUDE.md describe the folder layout?**
  - No: Claude Code best practices list "Describe your architecture and file layout in `CLAUDE.md`" as advice to stop following, since Claude reads the files itself (A5).
  - Yes, sometimes: the Claude blog on large codebases (14 May 2026) recommends a root file listing each top-level folder with a one-line description when the structure doesn't explain itself (D2). The Steering Claude Code blog (18 June 2026) says "directory layout, monorepo structure, coding conventions, and team norms all fit naturally here" in the root CLAUDE.md. All three were written for code repos.
  - Within Anthropic's own Claude Code docs: the memory page's "When to add to CLAUDE.md" lists "project layout" among facts to keep, while best practices (A5) lists file layout as advice to stop following, and `/doctor` cuts "directory layouts" as derivable (A4).
- **Fresh window or compaction for long work?**
  - Fresh window: the prompting best-practices page says a fresh window can work better than compaction because latest models rediscover state from files well (C2); the best-practices page says to `/clear` after two failed corrections.
  - Compaction is fine: the March 2026 harness post ran Opus 4.5+ as one continuous session with automatic compaction (C3); the Claude Code best-practices page says running out of context is rare now.
  - Both agree that what must survive should be in files (A7, C6).
- **Does Cowork use account memory?** Settled by 28 December 2026: yes when the task runs in the cloud, no when it runs only on your computer (B2). What was found on 31 October:
  - The memory support article says memory is shared with Cowork when Cowork runs in the cloud, and local-only Cowork sessions don't use memory (B2).
  - The Cowork projects doc describes local projects with their own project memory store, and Anthropic Academy says Claude's general memory "also applies to Cowork tasks" (paraphrase). The pages describe a product mid-merge (the "one Claude" article), so the difference may be local vs account vs project memory rather than a true contradiction. The Academy lesson now says this applies to tasks that "run remotely", which matches the support article.
- **Where does a Cowork project live, with its memory?** The product docs say only on your computer. The newer help article says new projects are saved to your Claude account and older local ones are moved there with a copy of their memory. Go by the help article (B2; `Projects, folders and workspaces.md`, C5).
- **Memory tool model support.** The memory tool page says both "available on every model" and "available on all Claude 4 and later models" (B4). Minor.

## What first-party sources don't cover

- **How Claude app memory and a linked folder's CLAUDE.md interact** (which wins when they disagree, whether app memory is passed to helpers in Cowork). Searched: "Cowork memory folder instructions CLAUDE.md", "Cowork projects instructions memory local folder" (support.claude.com, claude.com, anthropic.com); read the memory support article, the "one Claude" article, the Cowork projects doc and support article, the Cowork overview, and the Academy lesson. None mentions CLAUDE.md. The only first-party evidence that Cowork desktop sessions read CLAUDE.md files is the memory page's note on how Cowork treats imports (A2).
- **A decision-log or "settled decisions" format.** No first-party page describes an architecture-decision-record pattern or how to stop later sessions from re-opening settled choices. Closest: "decisions not in the repo" belong in CLAUDE.md (E1), auto memory's `project` type, Fable 5.1's compaction list, and the "old patterns" section for superseded material (D4). Searched: "Claude Code record decisions rationale so future sessions don't redo decision log CLAUDE.md" (first-party domains plus github.com). Results were community repos and issues, not Anthropic guidance; none were read.
- **Size thresholds for a local Markdown library.** Nothing first-party says at what size a folder of notes needs an index, generated summaries or a search tool, beyond the 200,000-token "just put it in the prompt" line from 2024 (D3) and the general preference for agentic search (D2). A November 2026 test shows overview pages helping at about 350,000 files, but gives no threshold (D6).
- **Supersession conventions inside one file** (e.g. "newest entry wins", strikethrough vs moving old lines). Only the skills page's "old patterns" section (D4) and dreams' "replaced with the latest value" (B5) touched it in October. Since then the Claude app has begun moving outdated lines under a History heading in the same note (B10).
- **Whether Claude over-trusts its own earlier notes in files.** Found guidance that self-review is lenient (30 October notes) and that wrong notes should be deleted (B7), but no measurement of how Claude weighs its own past written conclusions when reading them in a later session. The November 2026 memory post says a wrong note can be read and trusted later, and shows one example, in a Pokémon game (source as B8).

## Sources

- The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. 6 November 2026, Lance Martin; read 18 November 2026 (targeted fetches).

- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, read 31 October 2026.
- Create custom subagents, https://code.claude.com/docs/en/sub-agents. Live doc, read 31 October 2026 (first 100,000 characters).
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 31 October 2026.
- Explore the context window, https://code.claude.com/docs/en/context-window. Live doc, read 31 October 2026.
- Set up Claude Code in a monorepo or large codebase, https://code.claude.com/docs/en/large-codebases. Live doc, read 31 October 2026.
- Extend Claude Code, https://code.claude.com/docs/en/features-overview. Live doc, read 31 October 2026.
- Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool. Live doc, read 31 October 2026.
- Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing. Live doc, read 31 October 2026 (background only).
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc, read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 31 October 2026 (checked; covers none of this topic beyond a checklist "such as a to-do tool or a file").
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc, read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc, read 31 October 2026.
- Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Live doc, read 31 October 2026.
- Using agent memory, https://platform.claude.com/docs/en/managed-agents/memory. Live doc, read 31 October 2026.
- Dreams, https://platform.claude.com/docs/en/managed-agents/dreams. Live doc, read 31 October 2026.
- Context engineering: memory, compaction, and tool clearing (cookbook), https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools. 20 March 2026, read 31 October 2026 (first 100,000 characters).
- Use Claude's chat search and memory to build on previous context, https://support.claude.com/en/articles/11817273. "Updated today", read 31 October 2026.
- Claude Cowork and chat are one Claude, https://support.claude.com/en/articles/16761823. "Updated today", read 31 October 2026.
- Organize your tasks with projects in Claude Cowork, https://support.claude.com/en/articles/14116274. "Updated today", read 31 October 2026.
- Retrieval augmented generation (RAG) for projects, https://support.claude.com/en/articles/11473015. "Updated yesterday", read 31 October 2026.
- Organize work with projects (Cowork), https://claude.com/docs/cowork/guide/projects. Live doc, read 31 October 2026.
- Cowork overview, https://claude.com/docs/cowork/overview.md. Live doc, read 31 October 2026.
- What Claude Tag remembers, https://claude.com/docs/claude-tag/users/memory. Live doc, read 31 October 2026.
- Anthropic Academy, Standing context: Global instructions and projects, https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context. Undated (© 2026), read 31 October 2026.
- Memory (announcement), https://claude.com/resources/articles/memory (redirected from https://www.anthropic.com/news/memory). 11 September 2025, updated 23 October 2025; read 31 October 2026.
- Memory for Claude Managed Agents, https://claude.com/blog/claude-managed-agents-memory. 23 April 2026, read 31 October 2026.
- How Claude Code works in large codebases: best practices and where to start, https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start. 14 May 2026, read 31 October 2026.
- Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents, https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more. 18 June 2026, read 31 October 2026.
- Effective harnesses for long-running agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents. 26 November 2025, read 31 October 2026.
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025, read 31 October 2026.
- Introducing Contextual Retrieval, https://www.anthropic.com/engineering/contextual-retrieval. 19 September 2024, read 31 October 2026.
- Building a C compiler with a team of parallel Claudes, https://www.anthropic.com/engineering/building-c-compiler. 5 February 2026, read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps. 24 March 2026, read 31 October 2026.
- Scaling Managed Agents: Decoupling the brain from the hands, https://www.anthropic.com/engineering/managed-agents. 8 April 2026, read 31 October 2026.
- Writing effective tools for agents, https://www.anthropic.com/engineering/writing-tools-for-agents. 11 September 2025 (metadata: modified 13 October 2026), read 31 October 2026.
- How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system. 13 June 2025, read 31 October 2026.
