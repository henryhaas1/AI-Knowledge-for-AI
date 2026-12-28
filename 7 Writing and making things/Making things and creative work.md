# Making things and creative work

This file covers what Anthropic teaches about getting good finished work out of Claude: decks, documents, designs and prototypes, web pages and print pieces, spreadsheets, diagrams and interactive tools, dashboards and animations, and creative work where the result has to stay yours. It covers how to brief Claude, what to expect while it builds, when to edit by hand and when to ask, how to check facts, figures and placeholders before anything leaves your hands, how to export, and how to keep work consistent over time. It also covers the parts of Anthropic's "AI Fluency for creative work" course that the "AI Fluency" file does not (lessons 1 to 4 and 8): the creative value lens, the production lens and the personal AI use policy. It matters for any project (a class presentation, a lab report, a portfolio site, a personal essay, a club flyer, a coding app's screens) because Anthropic's own walkthroughs show the same pattern again and again: the first version is a draft, and the quality of the finished piece comes from the brief, the rounds of specific feedback, and the check at the end.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Notes on method:
- Academy pages were read through the Claude Academy tool, which returns full lesson and tutorial text word for word. Quotes from them are copied from that text. Two tutorials ("Claude for Word: Turn a draft into a finished document" and "Getting started with Claude in Excel") are videos whose pages carry only a title and one-line summary, so the Claude for Word, Excel and PowerPoint findings rely on Anthropic's add-in documentation pages instead.
- claude.com, support.claude.com and anthropic.com pages were read with a web-fetch tool that summarizes. Every quote from those pages was re-fetched word for word. The Office add-in pages at claude.com/docs/office-agents came back as their raw text.
- Anthropic's public skills (pptx, xlsx, docx, theme-factory, canvas-design) were read from a shallow clone of https://github.com/anthropics/skills (newest commit 6 November 2026). These are instructions written for Claude, not advice written for users; they are cited because they show what Claude is told to check, which tells a user what to ask for and what to look at.
- Most Academy pages are undated (only "© 2026"). Dates are given where a page states one.
- Things already covered elsewhere are pointed to, not repeated: what each artifact kind is, sharing, storage and export basics ("Feature map - skills, plugins, connectors, artifacts and scheduling.md", section E); the Office add-ins and file creation at a glance ("The Claude app - surfaces, models and settings.md", A7, A8, E3); creative-course lessons 5 to 7, the "No AI first" outcomes and the "artifact effect" ("AI Fluency.md", B5, B6, C5, D3); student presentations, charting your own data and re-running a paper's statistics ("Learning and schoolwork.md", F6, F9, G6); voice profiles ("Organizing files and knowledge.md", E5; 31 October "Writing quality.md", finding 28); the frontend-design and doc-coauthoring skills ("Writing quality.md", findings on those skills).

## Contents

- Findings
  - A. Before you ask: the brief
  - B. While Claude builds: questions, outlines and placeholders
  - C. Iterating: by hand, by comment, or by asking
  - D. Checking before it leaves your hands
  - E. Staying consistent: design systems, skills and saved instructions
  - F. Kind by kind: decks, documents, prototypes, pages, print, diagrams, spreadsheets, motion
  - G. Creative work and keeping it yours
  - H. The habits, gathered (helper's synthesis)
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. Before you ask: the brief

#### A1. Say what the piece is for and who will read it, then hand Claude the information and the look

- **What it says:** The Slides tutorial says the more context Claude has, the better the deck. Before asking, say what the deck is for and who will read it, then give Claude two kinds of material: information (attach the memo or notes, or name the project or connected tool they're in) and design (attach a past deck you like, or name your design system). The Claude Docs help article gives the same three-part tip for documents: say what the doc is for, who will read it and what it should cover, and name the file or connected app to use. The Claude Design help article asks for the goal, layout, content and audience, and whether the design must work on mobile, tablet or desktop. Claude 101 adds: describe the end user, because a flowchart meant for new employees comes out differently from one meant for the engineering team (its example).
- **Source:** Making slides and presentations with Claude, https://academy.claude.com/tutorials/using-claude-design-for-presentations-and-slide-decks, "1. Ask for a deck". Get started with Claude Docs, https://support.claude.com/en/articles/16923645-get-started-with-claude-docs, "Starting a doc" and tips ("Updated over 3 weeks ago"). Get started with Claude Design, https://support.claude.com/en/articles/14604416-get-started-with-claude-design ("Updated over a week ago"). Creating with artifacts, Claude 101, https://academy.claude.com/courses/claude-101/creating-with-artifacts, "Tips for getting the most from artifacts". All read 9 November 2026.
- **Kind:** Academy tutorial; Help Center articles; Academy course lesson
- **Current?** Current (written for the post-September 2026 artifacts).
- **Bears on:** For a class talk, "who will read it" means the teacher, the class and the rubric; the "Learning and schoolwork" file (F9) has the student version. (helper's inference)

#### A2. You don't need files to start: talk it through, get an outline, correct it, then ask for the piece

- **What it says:** The Slides tutorial says you can start with no files: paste rough notes, or use dictation or voice mode to talk through what you want to say, ask Claude for an outline, correct it, then ask for the deck. Anthropic's Claude Design designer, Nate Parrott, writes his prompts away from the computer (dictating or typing notes on his phone) and says to settle what you want before opening the tool. The creative-work course makes the same point more strongly: by the time you write a prompt, "the important decisions have already been made" (what you are making, your standards, whether AI fits at all).
- **Source:** Making slides and presentations with Claude (URL above), "1. Ask for a deck". How the product designer who built Claude Design uses it to explore ideas before building them, https://claude.com/resources/articles/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them, by Nate Parrott, 24 July 2026, "Best practices for using Claude Design". Welcome to AI Fluency for creative work, https://academy.claude.com/courses/ai-fluency-for-creative-work/welcome-to-ai-fluency-for-creative-work. All read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic article (practitioner, an Anthropic designer); Academy course lesson
- **Current?** Current.
- **Bears on:** The outline step is the cheapest place to fix structure; changing a finished deck's order costs more rounds. (helper's inference)

#### A3. Name the decision the piece must support, and name every part you want back

- **What it says:** The board-deck use case says to state the decision the deck has to support, lay out where Claude should look, and name the deliverables. Its sample prompt ends by asking for a 12 to 15 slide deck with speaker notes, an Excel data appendix and a two-page Word brief, and adds "Make an argument, not a summary" (sample text). The variance-slides use case names each slide (headline, drivers, outlook) and says that saying the structure out loud means no fourth slide of filler. It also says to anticipate the audience's first question (there, separating one-time items) and to keep recurring values such as a threshold in project instructions so the same words mean the same number every time. The on-brand content use case asks for every piece in one prompt so all of them pull from the same brief.
- **Source:** Source insights from your tools to build a deck, https://academy.claude.com/use-cases/source-insights-from-your-tools-to-build-a-deck, "1. Describe the task". Variance to exec slides, https://academy.claude.com/use-cases/variance-exec-slides, "Why this works". Create on-brand content, https://academy.claude.com/use-cases/on-brand-content, "Why this works". All read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** The board-deck page is written around Opus 4.6, an older model; the advice does not depend on the model.
- **Bears on:** For a lab report or a history presentation, the "decision" is the claim the piece must convince a reader of; naming it keeps Claude from producing a tour of the material. (helper's inference)

#### A4. Show, don't describe: examples, templates and raw data beat long descriptions

- **What it says:** Several pages agree that an example does more than words. The sales-proposal use case says to share a past deck with the look you want, because "showing works better than describing". The brand-assets use case says to upload style documents and screenshots and tell Claude to match that visual approach, because pictures capture qualities hard to put in words. The design-system tutorial says files that show the brand in use (finished decks, product screenshots) give Claude more than a guidelines PDF alone. The variance-slides page says the template is the example, not a description of one. For data, the impact-report use case says to upload raw data, not pre-summarized reports, so Claude can find patterns across the full set; the interactive-diagram page says to paste a whole textbook chapter or lecture notes rather than your own condensed version.
- **Source:** Create a sales proposal presentation, https://academy.claude.com/use-cases/create-a-sales-proposal-presentation, "2. Give Claude context". Create brand assets, https://academy.claude.com/use-cases/create-brand-assets, "Use reference files to bypass lengthy prompts". Setting up a design system in Claude, https://academy.claude.com/tutorials/create-a-design-system-with-claude, "Upload brand files". Variance to exec slides (URL above). Write an impact report, https://academy.claude.com/use-cases/write-an-impact-report, "Upload raw data, not pre-summarized reports". Build interactive diagram tools, https://academy.claude.com/use-cases/build-interactive-diagram-tools, "Add sources to make it yours". All read 9 November 2026.
- **Kind:** Academy use cases; Academy tutorial
- **Current?** Current; the diagram page names Opus 4.5 (see "Where sources disagree").
- **Bears on:** A teacher's exemplar, a past graded report or last year's poster is often the best brief there is. (helper's inference)

#### A5. Ask for design quality explicitly, or you may get safe defaults

- **What it says:** Anthropic's use cases say that without direction Claude may lean to functional defaults. The custom-webpage page says Claude can sometimes opt for standard fonts, default colours and adequate spacing; to push past that, name a quality benchmark, frame Claude as a domain expert (for example a senior designer), ask it to grade and refine its own output against high standards, and say what not to do (its examples: avoid generic corporate blue, don't use default typography). The design-plans page says a plain request to create a spreadsheet might default to basic formatting, and that Claude can do much more if you say design matters (typography, palette, colour-coded priorities, clear section headers). Parrott says that left undirected, Claude picks one of its own favourite looks, so name fonts and colours, give a moodboard, or ask Claude to propose font-and-colour pairings. Anthropic's pptx skill tells Claude the same thing from the other side: pick a palette that fits this topic, and if your colours would still work in an unrelated deck, the choice isn't specific enough.
- **Source:** Create a custom webpage, https://academy.claude.com/use-cases/create-a-custom-webpage, "Improve the design of your outputs". Turn inspiration into design plans, https://academy.claude.com/use-cases/turn-inspiration-to-design-plans, "Specify design quality expectations". Parrott article (URL in A2). anthropics/skills, skills/pptx/SKILL.md, "Design Ideas", "Before Starting" (repo commit of 6 November 2026). All read 9 November 2026.
- **Kind:** Academy use cases; Anthropic article; Anthropic GitHub (skill written for Claude)
- **Current?** Current. Note the caution in "Where sources disagree" about benchmark words pulling every design toward one look.
- **Bears on:** "Make it look good" gives Claude nothing to aim at; a named feel, a reference and a short "avoid" list do. (helper's inference)

#### A6. Put the checks and known pitfalls in the first prompt

- **What it says:** The brand-assets page says to include audit instructions up front (no overlapping elements, nothing past the bleed, text inside safe margins, clear space around the QR code), which prompts Claude to review its own work on the first attempt and cuts revisions. Its sample prompt ends by asking Claude to grade its work against the stated standards and iterate until they are met (sample text). The sales-proposal prompt asks for conservatively sized text and a check that no elements overlap (sample text). The interactive-diagram page says to mention quirks you've already hit (there, image files that render invisible by default); without them, Claude writes working code that shows a blank screen and spends rounds diagnosing it.
- **Source:** Create brand assets (URL in A4), "Prevent layout issues upfront" and the sample prompt. Create a sales proposal presentation (URL in A4), sample prompt. Build interactive diagram tools (URL in A4), "Include known troubleshooting upfront". All read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** Any hard requirement a reader will check (page limit, word count, rubric items, print size) belongs in the first message as a check Claude must run, not as a hope. (helper's inference)

### B. While Claude builds: questions, outlines and placeholders

#### B1. Expect questions or an outline first on short requests, and you can ask for them

- **What it says:** The Slides tutorial says that with a lot of information Claude may start straight away, but with a short request it may ask a few questions first or share a short outline for you to respond to. The Docs help article says Claude asks a few questions first, then drafts the doc on screen, and leaves its own comments while drafting to explain choices or ask questions. In the Refining a PowerPoint video, adding a line asking Claude to ask questions as needed made it read the deck, consider what was missing, and ask clarifying questions (which examples to feature, how technical to be) before building the new slide. The design-system tutorial says the first draft of a design system is deliberately small, and Claude then asks whether to take it further.
- **Source:** Making slides and presentations with Claude (URL in A1), "2. What to expect while Claude builds". Get started with Claude Docs (URL in A1). Refining a PowerPoint with Claude, https://academy.claude.com/tutorials/refining-a-powerpoint-with-claude (video transcript). Setting up a design system in Claude (URL in A4), "Upload brand files". All read 9 November 2026.
- **Kind:** Academy tutorials; Help Center article
- **Current?** Current.
- **Bears on:** When you know what you want, a full brief saves the question round; when you don't, asking Claude to ask first is cheaper than correcting a guess. (helper's inference)

#### B2. Missing facts should come back as questions or visible placeholders; make Claude list them

- **What it says:** The Slides tutorial says that if a fact or figure isn't in your material, Claude is designed to ask you, or to leave a visible placeholder on the slide and mention it in its reply; its illustration shows a bracketed blank. The prototypes tutorial says Claude may not have every fact (its example: real pricing), so it may ask or assume. The design-system tutorial says Claude is designed to ask before filling in a value your files don't show (section 4), and that when a value or component is missing, Claude says so and its reply usually says what it assumed (section 6). The on-brand content use case adds a line to the prompt asking Claude to note anywhere the brief was thin, which turns gaps into a list instead of invented copy. Claude for PowerPoint tells you where it pulled data from.
- **Source:** Making slides and presentations with Claude (URL in A1), "2. What to expect while Claude builds". Using Claude for prototypes and UX, https://academy.claude.com/tutorials/using-claude-design-for-prototypes-and-ux, "2. Prototype the feature". Setting up a design system in Claude (URL in A4), "Upload brand files" (section 4) and "6. How Claude uses it when it builds". Create on-brand content (URL in A3), "Ask it to flag what's missing". Building a PowerPoint with Claude, https://academy.claude.com/tutorials/building-a-powerpoint-with-claude (video transcript). All read 9 November 2026.
- **Kind:** Academy tutorials; Academy use case
- **Current?** Current.
- **Bears on:** The assumptions Claude names in its reply are the first things to check. A placeholder left in a finished piece is a common, avoidable mistake (see D3 for how to search for them). (helper's inference)

#### B3. Treat the first version as a draft, and build big pieces in stages

- **What it says:** The sales-proposal page says to treat the first version as a draft rather than the deliverable and plan to revise it a few times. The board-deck page calls the first deck a draft for you to direct. The impact-report page says to build a long report in stages (analysis and executive summary first, review; then the outcome sections; then finances and goals), because stages give checkpoints where you can redirect before investing in the whole thing. The Claude Design help article says to start simple and add complexity in layers. The interactive-diagram page says you don't need to specify everything up front: start with the experience you want and fold in technical constraints as you find what trips the build up.
- **Source:** Create a sales proposal presentation (URL in A4), "1. Describe the task". Source insights from your tools to build a deck (URL in A3), "4. Follow up prompts". Write an impact report (URL in A4), "Build incrementally for complex reports". Get started with Claude Design (URL in A1), tips. Build interactive diagram tools (URL in A4), "1. Describe the task". All read 9 November 2026.
- **Kind:** Academy use cases; Help Center article
- **Current?** Current.
- **Bears on:** Plan the rounds, not just the first prompt. (helper's inference)

### C. Iterating: by hand, by comment, or by asking

#### C1. Three ways to change an artifact, and which suits which change

- **What it says:** Anthropic's pages give the same three channels for Slides, Design and Docs:
  - **By hand:** retype text, drag, resize, use the toolbar. Best for small fixes. Parrott: "Make the last mile manual." Direct edits use no tokens, and he says small calls like sizing and alignment are better eyeballed anyway. Claude 101: fixing a typo yourself means you don't describe it and wait for a rewrite.
  - **By comment:** turn on comments, click the exact chart, element or passage, write the request, keep "Send to Claude" checked. Claude changes that spot and replies in the thread. Sending a comment to Claude needs edit access. In Docs, @-mention Claude in a comment.
  - **By asking in the conversation:** for several slides, the order, the whole look, a new state or another alternative. Say which slides by number or title, and Claude is designed to change only those.
  The Design help article adds: if comments seem to vanish, paste the feedback into the chat instead. The Slides and prototypes tutorials (section 4 of each) say changes save as you make them, so there is no Save button.
- **Source:** Making slides and presentations with Claude (URL in A1), "4. Change the deck". Using Claude for prototypes and UX (URL in B2), "4. Refine on the artboards". Creating with artifacts (URL in A1), "Working on an artifact". Get started with Claude Docs and Get started with Claude Design (URLs in A1). Parrott article (URL in A2), "Best practices for using Claude Design". All read 9 November 2026.
- **Kind:** Academy tutorials and course lesson; Help Center articles; Anthropic article
- **Current?** Current. The Feature map (E2) covers the same three channels for custom artifacts.
- **Bears on:** Asking Claude to fix one word costs a round and may touch more than you meant; asking by hand to restructure ten slides costs an afternoon. Match the channel to the size of the change. (helper's inference)

#### C2. In Word and PowerPoint, select the exact thing; in Word, use tracked changes

- **What it says:** Claude for PowerPoint and Claude for Word know which slide, object or passage you've selected. In the Refining video, selecting one section of a dense slide and asking to condense it changed only that section; selecting the title and asking for one more specific to the story changed only the title. Claude for Word edits only the selection and keeps surrounding styles, numbering and formatting. In tracked-changes mode every edit lands as a revision you accept or reject in Word's review pane. Claude can also work through your comment threads one by one, editing the anchored text and replying with what it changed. The Word page's best practices begin: "Always review tracked changes before accepting them."
- **Source:** Refining a PowerPoint with Claude (URL in B1). Use Claude for Word, https://claude.com/docs/office-agents/word (redirected from https://support.claude.com/en/articles/14465370-use-claude-for-word), "Edit selected text", "Tracked changes mode", "Comment-driven editing", "Best practices". Use Claude for PowerPoint, https://claude.com/docs/office-agents/powerpoint, "Edit existing slides". All read 9 November 2026.
- **Kind:** Academy tutorial (video transcript); Anthropic product documentation
- **Current?** Current (the pages carry a warning about missing chat history after the September and October 2026 Microsoft 365 updates on Windows).
- **Bears on:** Tracked changes make every Claude edit visible and reversible, which suits a draft that must stay the writer's own: you decide each change. (helper's inference)

#### C3. Make a copy before a big change, because some kinds have no version history

- **What it says:** The Slides and prototypes tutorials both say to choose Duplicate from the title menu before a big change and experiment on the copy. The Claude Design help article says "Claude Design doesn't have version history yet.", so ask Claude to save the current state before exploring another direction. The Docs help article says deleting a doc is permanent and there is no trash. For files Claude edits in Excel, the add-in page says to start from a trusted copy of the workbook before asking for wide edits (a known-good file; the same page's warning about untrusted files is in D5); the add-in warns before overwriting data.
- **Source:** Making slides and presentations with Claude (URL in A1), "Duplicate before a big change". Using Claude for prototypes and UX (URL in B2), same heading. Get started with Claude Design (URL in A1), "Known limitations". Get started with Claude Docs (URL in A1). Use Claude for Excel, https://claude.com/docs/office-agents/excel, "Context and session management" and "Best practices". All read 9 November 2026.
- **Kind:** Academy tutorials; Help Center articles; Anthropic product documentation
- **Current?** Current; version history may arrive later (the article says "yet").
- **Bears on:** Keep the version you'd be happy to hand in before trying something bolder. (helper's inference)

#### C4. When the direction is unclear, ask for several options side by side, then combine

- **What it says:** The prototypes tutorial says to ask for each approach on its own artboard so reviewers compare them side by side (its sample asks for three profile-page layouts). Parrott's advice is to ask for ten options, then remix: most will miss, but one or two usually work, and you can ask for riffs that merge the strongest parts. He also suggests wireframes first when polish doesn't matter yet, and photographing a paper sketch when a layout is hard to describe. The Design help article suggests 2 to 3 options when unsure, since comparing beats refining one guess. The June 2026 Claude Design post suggests three directions for a landing page, then developing the strongest. For writing, the content use cases suggest asking for three versions with different angles and picking one or mixing the best lines.
- **Source:** Using Claude for prototypes and UX (URL in B2), "Alternatives for a design review". Parrott article (URL in A2). Get started with Claude Design (URL in A1), variations. Claude Design now stays on brand for daily work, https://claude.com/blog/claude-design-stays-on-brand-for-daily-work, 17 June 2026. Create on-brand content (URL in A3) and Repurpose content across channels, https://academy.claude.com/use-cases/repurpose-content, "Get a better draft". All read 9 November 2026.
- **Kind:** Academy tutorial and use cases; Help Center article; Anthropic articles
- **Current?** Current.
- **Bears on:** For creative or personal pieces, the creative course's warning applies: lifting phrasings from many AI options can drift you from consultant to co-creator ("AI Fluency.md", B5). Options help most for layout and structure. (helper's inference)

#### C5. Specific feedback gets specific fixes

- **What it says:** Anthropic's sample follow-ups name the problem and the fix together: "Slide 4 is a wall of text. Turn it into a chart and one takeaway line." (Slides tutorial, sample); "The badge padding is too tight." (design system, sample); and, on the Word page, a sample that calls one point too generic and names the figure to use instead. The Design help article says a stated spacing value works better than "this doesn't look right". The nonprofit writing lesson says to replace a vague request to make a section more compelling with a request to add named specific details. The Excel and PowerPoint add-in pages list being specific about what you want changed among their best practices.
- **Source:** Making slides and presentations with Claude (URL in A1), "By asking". Setting up a design system in Claude (URL in A4), "Review the draft before anyone else uses it". Use Claude for Word (URL in C2), "Finance memo drafting". Get started with Claude Design (URL in A1). Writing with AI, AI Fluency for nonprofits, https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai, key takeaways. Use Claude for Excel and Use Claude for PowerPoint (URLs in C3, C2), "Best practices". All read 9 November 2026.
- **Kind:** Academy tutorials and lesson; Help Center article; Anthropic product documentation
- **Current?** Current.
- **Bears on:** "Better" is not feedback; "what's wrong, where, and what it should do instead" is. (helper's inference)

#### C6. The common upgrades for a deck: fewer bullets, real visuals, merged overlaps, an argument that builds

- **What it says:** The two PowerPoint videos and the board-deck use case show the same moves:
  - Cut a six-bullet summary to three takeaways, each a bold headline and one sentence.
  - Merge two slides that overlap, keeping the numbers from one and the growth figures from the other (Claude asks before deleting the extra slide).
  - Reorder so the argument builds (there, moving regulation right after market size because it drives the growth numbers).
  - Turn a bullet-heavy slide into a block layout (name, key number, one sentence on why it matters), as native shapes you can still edit.
  - Turn a table into a 2x2 matrix, and replace a chart that hides its main point (there, a bar chart showing share while growth sat in the legend) with one that shows both dimensions. Say what the audience should see at once.
  - Cut a 14-slide deck to 10 by moving detail into the appendix and keeping the key slide intact; put supporting detail in the notes pane, not on the slide.
  - Ask for speaker notes written as a script, so slides can carry less text.
- **Source:** Building a PowerPoint with Claude and Refining a PowerPoint with Claude (URLs in B2, B1), video transcripts. Source insights from your tools to build a deck (URL in A3), "Tighten the deck before you rehearse". Variance to exec slides (URL in A3), "Get a better draft". Making slides and presentations with Claude (URL in A1), "6. Add notes and present". All read 9 November 2026.
- **Kind:** Academy tutorials; Academy use cases
- **Current?** Current.
- **Bears on:** These are useful review questions for any deck: is each slide one point, does the order build, does each chart show the thing you want seen? (helper's inference)

#### C7. Before presenting, ask Claude to attack the argument

- **What it says:** The board-deck use case's follow-up asks Claude to play devil's advocate: name the three toughest questions the audience could ask and where the narrative is weakest, then update the speaker notes with how to handle each, citing specific data points (sample text). It also suggests separate pre-reads written for each audience member's concerns rather than the same deck cut three ways. The impact-report use case's tip is to tell Claude who will read the report and what matters to them, since the same data tells different stories depending on who needs convincing; its follow-up sample prompt asks for separate foundation, donor and board versions (sample text).
- **Source:** Source insights from your tools to build a deck (URL in A3), "Stress-test the narrative before you present it" and "Pre-brief each board member". Write an impact report (URL in A4), "Specify your audience's priorities" and the follow-up "Add specific stakeholder versions". Read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** The "Learning and schoolwork" file (F7, F9) has the student version: prepare for questions and counter-arguments, and rehearse aloud.

### D. Checking before it leaves your hands

#### D1. Check every figure against its source, especially where Claude had to choose between sources

- **What it says:** The Slides tutorial says to look at the places where Claude made an assumption and check figures against your source material before you present. The sales-proposal page warns that because Claude pulls from several documents at once, a price or a quoted result can come from an older version of a file. The board-deck page shows Claude finding two sources that disagreed on revenue, choosing one and noting the gap in the appendix; its tip is to open that reconciliation, confirm the chosen figure matches the system you treat as the truth, and spot-check the slide that cites it. The impact-report page says to cross-check critical metrics before sending, since correct numbers keep trust. The Office pages say the add-ins are not recommended for final deliverables without human review.
- **Source:** Making slides and presentations with Claude (URL in A1), "2. What to expect while Claude builds". Create a sales proposal presentation (URL in A4), "Check the numbers before you present". Source insights from your tools to build a deck (URL in A3), "Check the reconciled numbers before the board does". Write an impact report (URL in A4), "Verify information before sharing with funders". Use Claude for Word, Excel and PowerPoint (URLs in C2, C3), "Current limitations". All read 9 November 2026.
- **Kind:** Academy tutorial and use cases; Anthropic product documentation
- **Current?** Current. Why this matters more for polished outputs is in "AI Fluency.md", D3 (people check less when the work looks finished).
- **Bears on:** Make a short list of every number, name, date and quote in the piece and tick each against its source. (helper's inference)

#### D2. Accurate pieces can carry inaccurate words: check the text Claude wrote around good data

- **What it says:** The interactive-diagram page notes that the anatomy illustrations came from an accurate published package, but Claude wrote the text in the information panels (functions, clinical relevance, quick facts). Before studying from it, click through several structures and compare the panels with your textbook or notes, then ask Claude to fix mismatches. Its sample prompt told Claude not to draw the diagrams itself and to use the accurate files instead (sample text). Claude for PowerPoint's page lists "Replacing your judgment on design and narrative flow" among things it is not recommended for.
- **Source:** Build interactive diagram tools (URL in A4), "Spot-check the panels before you study from them" and the sample prompt. Use Claude for PowerPoint (URL in C2), "Current limitations". Read 9 November 2026.
- **Kind:** Academy use case; Anthropic product documentation
- **Current?** Current; the page names Opus 4.5.
- **Bears on:** When accuracy matters (a science diagram, a map, a timeline), give Claude the authoritative source to build from, and still check the explanatory text it writes. (helper's inference)

#### D3. Look at the rendered result with fresh eyes: overflow, overlap, contrast, leftover placeholders

- **What it says:** Anthropic's pptx skill makes visual checking required: render the slides as images and inspect every one, because "After staring at the generating code you tend to see what you expect" (it suggests a separate subagent for this). Its checklist puts text overflow first (the most common defect), then overlaps, citations colliding with content, cramped or uneven gaps, margins under half an inch, misaligned columns, low-contrast text and icons, and leftover placeholder text; for templates it searches the text for placeholder markers such as lorem ipsum, TODO and [insert. The docx skill likewise says to render a new document to images and look at it. The design-plans use case says to download and open the real Excel file, because formulas, formatting, colour-coded cells and typography may not show in the chat preview. (The June 2026 Claude Design post mentions export to PDF, PowerPoint or HTML but gives no advice on checking an export; opening the exported file is the helper's inference.)
- **Source:** anthropics/skills, skills/pptx/SKILL.md, "QA (Required)", "Content QA", "Visual QA"; skills/docx/SKILL.md, "Verify the output" (repo commit of 6 November 2026). Turn inspiration into design plans (URL in A5), "Open the actual Excel file, not just the preview". All read 9 November 2026.
- **Kind:** Anthropic GitHub (skills written for Claude); Academy use case
- **Current?** Current.
- **Bears on:** A user can ask Claude to run exactly these checks ("render each slide and check for overflow, overlap and placeholder text"), and should still flip through the exported file once. (helper's inference)

#### D4. Spreadsheets: real formulas, documented assumptions, and the file's own conventions

- **What it says:** Anthropic's xlsx skill sets these requirements for Claude's spreadsheets: use formulas, never pasted results, so the sheet recalculates when inputs change; ship with zero formula errors; follow the user's spec literally (exact tab names, headers and formulas); write every assumption and hard-coded number where the reader will see it, with a real source where one exists; give a sheet built for someone to fill in a short legend and one example row; and when editing an existing file, match its conventions exactly and write only in its input cells. It warns that "A green recalc proves your formulas evaluate, not that they are right": a wrong row reference gives a clean file with wrong numbers, so test two or three formulas before building a grid. The inherited-spreadsheet use case shows the user's side: ask Claude to explain how the tabs connect, what the hard formulas do and what isn't documented, to add cell comments (they travel with the file), to extend the model following the original patterns, and to write a changelog of every change. It suggests Opus for models where one assumption cascades across tabs. The Excel add-in answers with cell-level citations and keeps formula links when you change an input.
- **Source:** anthropics/skills, skills/xlsx/SKILL.md, "Requirements for every output", "Recalculate", "Financial models" (repo commit of 6 November 2026). Understand and extend an inherited spreadsheet, https://academy.claude.com/use-cases/understand-and-extend-an-inherited-spreadsheet, sections 1, 4 and 5. Use Claude for Excel (URL in C3), "Understand complex models", "Update values safely". All read 9 November 2026.
- **Kind:** Anthropic GitHub (skill written for Claude); Academy use case; Anthropic product documentation
- **Current?** Current.
- **Bears on:** For a lab-data sheet or a budget: ask for formulas, a labelled assumptions block and comments on anything not obvious, then change one input and watch the totals move. (helper's inference)

#### D5. Only hand Claude files you trust when it can edit them

- **What it says:** The Word, Excel and PowerPoint add-in pages each warn that files from outside (downloaded templates, files shared by email, vendor or counterparty files) can contain hidden instructions that try to make Claude leak data, change figures or take destructive steps. The Word page names where they hide: text, comments, tracked changes, headers and footers. Claude asks you to confirm risky operations; review those prompts carefully.
- **Source:** Use Claude for Word, Excel and PowerPoint (URLs in C2, C3), "Prompt injection risk". Read 9 November 2026.
- **Kind:** Anthropic product documentation
- **Current?** Current.
- **Bears on:** A downloaded template is content to judge, not a set of orders. (helper's inference)

### E. Staying consistent: design systems, skills and saved instructions

#### E1. A design system makes decks and designs start on brand; keep its overview short and put one-off rules in usage notes

- **What it says:** A design system in Claude has an overview (the brand in words and the few rules that always apply), tokens (named colours, type styles, spacing), components (real buttons, badges) and usage notes (how and when to use each). You fill it from code on GitHub, from connected tools, or by uploading brand files. Claude reads the overview first every time, then only what the task needs, and reads the first sentence of a component's note before using it; so keep the overview short and put a rule for one colour or component in its note, with the rule first. Re-asking changes only the current design; editing the note changes what Claude makes later. Test it by asking for an ordinary deck without mentioning the brand. Troubleshooting: if close but not right, add more examples of the brand in use; if a font was swapped, upload the font file (Claude can't use a font named on the page with no file). Each finished deck keeps its own copy of the design system from when it was made; ask Claude to update it. Design systems are in beta on paid plans, not Free.
- **Source:** Setting up a design system in Claude (URL in A4), sections 1, 4, 5, 6, 7, 8 and "Troubleshooting". Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current. Standalone claude.ai/design closes on 14 December 2026 (Claude Design help article); systems made there must be migrated.
- **Bears on:** A school club or a long project can keep one small design system so every flyer and deck looks like the same group made it. (helper's inference)

#### E2. Package your style as a skill; use scripts where exactness matters and instructions where judgment does

- **What it says:** Several use cases end the same way: once a piece is right, turn the method into a skill so you don't re-explain it. The brand-guidelines use case encodes colours with hex codes, fonts with fallbacks and application rules. Its key tip: "Instructions allow interpretation variance. Scripts execute identically every time." So put exact steps (applying set colours, formatting data) in a bundled script, and keep instructions for decisions and creative choices. The design-elevation use case's sample prompt asks for a skill with reference files (a checklist of design questions to ask before delivering, a catalogue of techniques, exemplars, a refinement process); Claude's sample reply says it picks one or two techniques to apply strongly rather than many weakly (sample output). The page's tip is to update the skill as patterns in your feedback emerge. The brand-assets page suggests asking Claude, after a good session, to write a brand guidelines document from the conversation for future chats.
- **Source:** Package your brand guidelines in a skill, https://academy.claude.com/use-cases/package-your-brand-guidelines-in-a-skill, sections 1 and 5. Elevate Claude's design using skills, https://academy.claude.com/use-cases/elevate-claudes-design-using-skills, sample prompt, section 3 (sample reply) and section 5. Create brand assets (URL in A4), "Create a brand document for future work" and "Create a Skill for consistent quality". All read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current. How skills work in general is in the Feature map (B1 to B4, E7).
- **Bears on:** A "how I want my lab reports formatted" skill is the student-sized version. (helper's inference)

#### E3. In Word, Excel and PowerPoint, saved instructions apply per app

- **What it says:** Each Office add-in has an Instructions field in its sidebar Settings for preferences that apply to every conversation in that app (examples: formal tone or APA citations in Word; thousand separators in Excel; one-line bullets or a set accent colour in PowerPoint). Instructions set in one app don't carry to the others. The add-ins share conversation context across Excel, PowerPoint, Word and Outlook. PowerPoint's page says to apply your template before asking Claude to generate content.
- **Source:** Use Claude for Word, Excel and PowerPoint (URLs in C2, C3), "Set persistent instructions", "Work across M365 apps", "Best practices". Read 9 November 2026.
- **Kind:** Anthropic product documentation
- **Current?** Current.
- **Bears on:** Set the citation style once in Word rather than in every request. (helper's inference)

#### E4. For something that keeps changing, keep its sources and standards in a Project

- **What it says:** The flowchart use case suggests a Project for process maps: put the process documents and your flowchart standards in project knowledge, and when things change, start a new chat there and describe the update, so Claude edits specific sections while staying consistent rather than starting over. The design-plans use case uses a Project to keep the style guide, choices and budget so later questions need no re-explaining.
- **Source:** Create a process flowchart, https://academy.claude.com/use-cases/create-a-process-flowchart, "Make edits as the process evolves". Turn inspiration into design plans (URL in A5), "Track progress in a Project". Read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current. Projects in general: "Projects, folders and workspaces.md".
- **Bears on:** A semester-long project's diagrams and decks stay consistent when their source notes live in one place. (helper's inference)

### F. Kind by kind: decks, documents, prototypes, pages, print, diagrams, spreadsheets, motion

#### F1. Decks: images, presenting, and what survives export to PowerPoint

- **What it says:** Claude Slides draws charts from data you name, showing the data as it was when built; ask it to update when numbers change. For images, attach logos and photos or drop them on a slide; Claude may not be able to find or create photos. Present plays the deck full screen; once there are notes, Present with speaker notes opens a second window with notes, a clock and the next slide. Teammates with edit access can work in the deck at the same time. Download options: PDF, a web page that keeps transitions, the current slide as an image, PowerPoint with current fonts, or PowerPoint with basic fonts (replaced with fonts every computer has). In PowerPoint, text boxes, tables, pictures, backgrounds and notes stay editable, but charts, icons and shapes become pictures, and transitions and skipped slides are left out. If you've connected Google Drive, Share > Export > Google Slides sends an editable copy there. To get a PowerPoint file instead of a Slides deck, ask for a .pptx by name; to go the other way, ask Claude to make it a Slides deck. If your deck is already a PowerPoint file, Claude can work inside PowerPoint itself (C2, C6).
- **Source:** Making slides and presentations with Claude (URL in A1), sections 5, 6, 7 and "If something looks off". Read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Current.
- **Bears on:** If a teacher needs a .pptx with editable charts, build in PowerPoint (or ask for a .pptx file) rather than exporting a Slides deck. (helper's inference)

#### F2. Documents: Claude Docs for shared drafting; Claude for Word for a document that must stay a Word file

- **What it says:** In Claude Docs, Claude asks questions, drafts on screen, and leaves comments explaining its choices; you can type at any time ("Nothing is locked while Claude works."), and every change is attributed to the person or to Claude. Charts and diagrams pulled from connected apps are snapshots; ask Claude to refresh them. Export to Word, PDF, Markdown or Google Docs, or ask Claude to turn the doc into a Slides deck. Claude for Word works inside an existing document: questions answered with clickable section citations, template sections drafted in the document's own heading and paragraph styles, tables filled in place without changing column widths, and semantic navigation that finds every passage on a theme, not just keyword hits. Its document-QA sample prompts check for inconsistent defined terms, broken cross-references, numbering gaps, the same party under different names, and spelling and grammar (samples).
- **Source:** Get started with Claude Docs (URL in A1). Use Claude for Word (URL in C2), "Key features", "Document QA and consistency". Read 9 November 2026.
- **Kind:** Help Center article; Anthropic product documentation
- **Current?** Current. Claude Docs has view and edit access only, no comment-only level.
- **Bears on:** The Word QA prompts work for any long report: consistent terms, working cross-references, and numbering. (helper's inference)

#### F3. Prototypes: ask for clickable screens, every state, and written-down decisions

- **What it says:** The prototypes tutorial says to say whether a design should be clickable (ask for clickable screens or a working prototype; a Play button marks a clickable artboard). For a whole flow, describe the journey step by step. Before building for real: ask for the empty, error and loading states first, and how the screen behaves with very little data and far more than you expect; name artboards and components clearly; and write decisions in a note on the artboard (for example, why tabs beat a sidebar), where Claude Code can read them. To build it, stay in the Claude Code session that made it, or share the design with edit access and paste its link into Claude Code inside the repository, so the build starts from the real design, not a screenshot. Name existing components in prompts, and point Claude at the folder that holds them in a large codebase. The April 2026 launch post says you can use adjustment knobs to tweak spacing, colour and layout live, with custom sliders Claude makes, then ask Claude to apply your changes across the full design.
- **Source:** Using Claude for prototypes and UX (URL in B2), sections 1, 2, 3 and 6. Introducing Claude Design by Anthropic Labs, https://anthropic.com/news/claude-design-anthropic-labs, 17 April 2026. Read 9 November 2026.
- **Kind:** Academy tutorial; Anthropic news
- **Current?** Current; the launch post describes the April research preview.
- **Bears on:** For an app project, a clickable prototype with every state drawn is a cheap way to find gaps before writing code. Coding detail is in "Claude Code and coding projects.md". (helper's inference)

#### F4. Web pages and print pieces: give the content, the taste, the specs, and how you'll publish

- **What it says:** The portfolio use case uploads a résumé, project descriptions and screenshots of sites the person admires, describes the feel and what to avoid, and asks for exact publishing steps for someone who has never deployed a site (sample). Follow-ups add restrained hover and scroll effects, expand one project into a case study, or deploy through a connector. The brand-assets use case states print specs in the prompt (size, card stock, bleeds and crop marks for the card; an editable, professionally printable flyer), and Claude returns print-ready PDFs (its reply lists 1/8-inch bleeds and crop marks for the card, and CMYK colour at 300 DPI for the flyer) plus a separate high-resolution QR code (sample output). A follow-up builds a matching web page from the print pieces.
- **Source:** Create a custom webpage (URL in A5), sections 1, 2 and 4. Create brand assets (URL in A4), sections 1, 3 and 4. Read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** Current.
- **Bears on:** For anything that will be printed, state size and print requirements up front and check a proof; the page doesn't say how to check print files, so ask the printer what they need. (helper's inference)

#### F5. Diagrams and interactive tools: write the prompt as a design brief, then build on it

- **What it says:** The interactive-diagram use case says to treat the prompt as a design brief: what you're learning, how you want to interact with it, where the data comes from, and your aesthetic standard. Pin down each choice, because Claude builds from what you specify. When something breaks, paste the error or describe what you see and let Claude trace it. From the same session you can produce companion materials (a printable study guide, flashcards) that share one source of truth. The flowchart use case says messy documentation is fine (Claude finds decision points and branches in prose, lists or emails); follow-ups expand one section while keeping the others at their current detail, change direction or colour-code by owner, or convert the diagram to an editable Mermaid format through a connector.
- **Source:** Build interactive diagram tools (URL in A4), sections 1, 2, 4 and 5. Create a process flowchart (URL in E4), sections 4 and 5. Read 9 November 2026.
- **Kind:** Academy use cases
- **Current?** The diagram page cites Opus 4.5 for long sessions; the advice still applies. In-chat visuals for studying are in "Learning and schoolwork.md".
- **Bears on:** A physics simulation or a study tool is built the same way: state what you need to see and do, give the authoritative source, and check its explanations (D2). (helper's inference)

#### F6. One source, several matching outputs

- **What it says:** The file-creation tutorial shows one survey CSV becoming a PowerPoint of findings, a PDF report and an Excel workbook that tell a consistent story, and batch edits across Word, PDF, Excel and PowerPoint that change a term everywhere except where it shouldn't change (for example, in job titles). Other pages build several outputs in one place: the board deck with its appendix and brief (A3), the impact report's stakeholder versions and social posts, and the diagram tool's study guide. Claude 101 says you can ask for one artifact from another ("turn this doc into a deck", sample).
- **Source:** Create and edit files with Claude to eliminate hours of busy work, https://academy.claude.com/tutorials/create-and-edit-files-with-claude-to-eliminate-hours-of-busy-work, "See file creation at work". Write an impact report (URL in A4), "4. Follow up prompts". Creating with artifacts (URL in A1). Read 9 November 2026.
- **Kind:** Academy tutorial and use case; Academy course lesson
- **Current?** Current.
- **Bears on:** Make the analysis once, check it once, then derive the poster, the slides and the summary from it, so the numbers can't drift between versions. (helper's inference)

#### F7. Dashboards and Motion: the examples name the source, the length and the audience; check the query behind each number

- **What it says:** The 8 October 2026 announcement adds a few practical points beyond what the Feature map (E6) covers: for a dashboard, its example names a connected source (a dashboard of your Salesforce opportunities); click any number to see its query or ask Claude to explain it; check each chart's last-refresh time. For Motion (type `/motion`), its example asks Claude to turn a quarterly report into a 30-second explainer for an all-hands, which names the source, the length and the audience. Because Motion is code, every word, number and timing stays editable in the editor or by asking. It animates your own text, charts, shapes and images; it doesn't generate footage or people. You can download it as an MP4 file.
- **Source:** Build live dashboards and animate explainers with Claude, https://claude.com/resources/articles/dashboards-and-motion, 8 October 2026. Read 9 November 2026.
- **Kind:** Anthropic article (resources)
- **Current?** Current; both in beta (Dashboards on paid plans, Motion on Team and Enterprise).
- **Bears on:** The article gives no checking method for numbers inside an animation; treat them like any figure in D1. (helper's inference)

### G. Creative work and keeping it yours

#### G1. The creative course starts from "no AI", and either outcome counts if you reasoned your way there

- **What it says:** The course's first lesson (presented by Rick Dakan, who teaches creative technology at Ringling College and is one of the course's authors) sets its stance: begin without AI, then use analysis to decide whether and how to opt in. Arriving at "no AI" through analysis is AI fluency, and so is arriving at integration; what matters is that the outcome comes from analysis, not a default. It names five concerns creators raise: authenticity anxiety (whether work AI touched is still yours); dependence (losing skills); settling for good enough (AI tends to produce adequate, median work, so without your own standards the work drifts toward generic and can lose its voice); slop fatigue and guilt by association; and fear that their work is worthless (the course says the role is changing, and judgment matters more). It says it won't teach tools or prompting, won't push toward or away from AI, and that two similar creators may reasonably decide differently. Its opening exercise: write your honest current stance, which concern is yours, and what you want to be able to do by the end.
- **Source:** Welcome to AI Fluency for creative work, https://academy.claude.com/courses/ai-fluency-for-creative-work/welcome-to-ai-fluency-for-creative-work, video transcript, key takeaways and exercise. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated.
- **Bears on:** Writing down your starting stance gives you something to check your later choices against. The "No AI" outcomes themselves are in "AI Fluency.md", B5. (helper's inference)

#### G2. The creative value lens: what a piece is for (expression, connection, distinctiveness)

- **What it says:** Lesson 2 names three kinds of value, all present at once, none ranked above the others, each rated high, medium or low for a given piece:
  - **Expression:** the maker finds something compelling in making it, and the audience in engaging with it. High when that response is the goal; low when clarity, accuracy or function is.
  - **Connection:** "Connection lives between people rather than inside the work itself". It depends on what the audience believes about who made the work and why; it rewards authenticity and is damaged by deception. The lesson's example: a personal essay is high connection (the reader should feel a specific person telling them something true); the same writer's grant proposal is medium.
  - **Distinctiveness:** being unlike other work, through originality or through the specificity of decisions (a new production of Hamlet is distinct in its choices, not its concept).
  The dimensions can pull against each other (a festival poster can gain distinctiveness and lose the community's sense that it speaks to them). The lens surfaces the trade-off; it doesn't choose. The exercise rates three of your own pieces with specific reasons and asks you to find one mismatch between what you value and what your audience values.
- **Source:** The creative value lens, https://academy.claude.com/courses/ai-fluency-for-creative-work/the-creative-value-lens, video transcript, key takeaways and exercise. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated.
- **Bears on:** The same person can reasonably use AI differently on a personal essay (high connection) and on a lab report (low expression, low connection). (helper's inference)

#### G3. "Is it still mine?" has two answers: your decisions in the work, and what the audience perceives

- **What it says:** Lesson 2 splits authenticity in two. First, the work itself: authenticity comes from decisions, techniques and expression; if the final work reflects your decisions throughout and you can describe your process honestly, it is more likely to feel yours, while accepting what AI produced without serious engagement gives it a different authenticity. Second, connection: even authentic work is received through what the audience perceives; if they expect a human presence and AI use changes it in a way they would care about, that matters. Connection is the dimension most affected by how AI use is perceived. The nonprofit writing lesson ends on the same note in practice: the grant proposal is the writer's, not AI's, because he supplied the relationships and the record, checked every claim, and finished it himself, so he can stand behind every word.
- **Source:** The creative value lens (URL in G2), section on authenticity. Writing with AI, AI Fluency for nonprofits (URL in C5), video transcript and key takeaways. Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Undated.
- **Bears on:** Two working tests for any piece meant to be your own: can you describe honestly how it was made, and would its readers care about how it was made? Institutional rules (a school's, a contest's) sit on top of both. (helper's inference)

#### G4. AI makes outputs converge, so distinctiveness has to come from your specific choices

- **What it says:** Lesson 2 says distinctiveness matters for AI decisions because AI tools tend to converge outputs across users: two creators using the same model with similar prompts get similar results. That is sometimes fine and sometimes corrosive; the lens shows which of your work depends on being distinct. Lesson 3 adds a new constraint: audiences now pattern-match against AI output, so stylistic markers they associate with AI shape how your work is received, whether or not you used AI. Anthropic's pptx skill gives a concrete design example: it tells Claude never to put accent lines under titles or decorative colour stripes on slides, because these read as AI-generated filler.
- **Source:** The creative value lens (URL in G2). The production lens, https://academy.claude.com/courses/ai-fluency-for-creative-work/the-production-lens, "AI introduces new constraints". anthropics/skills, skills/pptx/SKILL.md, "Avoid (Common Mistakes)". Read 9 November 2026.
- **Kind:** Academy course lessons; Anthropic GitHub (skill written for Claude)
- **Current?** Undated (course); skill current at the 6 November 2026 commit.
- **Bears on:** The course's lesson 6 advice (in "AI Fluency.md", B6) follows: find where the distinctive part of your work gets made and keep AI out of that part. (helper's inference)

#### G5. The production lens: AI rearranges costs, and moves effort from making to directing

- **What it says:** Lesson 3 breaks a piece's cost into time, effort (skill, labour, thinking, emotional work) and resources. Its main claim: "Technology rarely just reduces constraints; it rearranges them." (Digital recording cut studio costs but moved mixing skill onto the musician.) AI compresses execution but adds time costs of its own: learning the tool, writing prompts, reviewing against your standards, revising or re-prompting, and checking accuracy. For some tasks these exceed the savings. Effort shifts from execution to direction (knowing what you want, recognising quality, putting standards into words), and execution skill stays necessary because you can't direct what you can't recognise. The lesson's personal-essay example: drafts take seconds, but the writer now spends more time on voice, structure and what the essay is for. New constraints include depending on a tool's access, ongoing learning, and the audience pattern-matching in G4. Its closing point: as baseline output gets cheap, what the work is for and what makes it specific become the difference. The exercise maps one real project stage by stage and asks whether the new costs outweigh the savings.
- **Source:** The production lens (URL in G4), video transcript, key takeaways and exercise. Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated.
- **Bears on:** Before using Claude on a creative piece, list the stages and ask at each one whether review and revision would cost more than doing it yourself. (helper's inference)

#### G6. Decide per kind of work and per stage, write it down, and set when you'll revisit it

- **What it says:** Lesson 8 assembles a personal AI use policy: your described practice, lens analyses, delegation decisions and diligence commitments, kept for yourself and as a reference when others ask. Three questions anchor it: where AI fits and where it doesn't, what you disclose and to whom, and when you'll revisit. "A policy without revision triggers goes stale silently." Its worked example, an illustrator called Sam, lands differently by kind of work: no AI anywhere visible in children's books (high expression, connection and distinctiveness; the binding constraint is thinking time, which is the human work itself); no AI at the concept stage of editorial work but AI as consultant for research; and more room in commercial work (medium expression, low connection), such as variations within brand rules. The exercise assigns a role per stage, sets disclosure by audience, names revision triggers, and tests the policy against three realistic situations before signing and dating it. Lesson 4 (the 4D framework) is mostly a recap for this course; its new exercise asks where your describe-and-evaluate loop breaks down and what a human collaborator did that you had to do yourself with AI.
- **Source:** Putting it all together, https://academy.claude.com/courses/ai-fluency-for-creative-work/putting-it-all-together, video transcript, key takeaways and exercise. The 4D Framework, https://academy.claude.com/courses/ai-fluency-for-creative-work/the-4d-framework, exercise Part II. Read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Undated.
- **Bears on:** A student can write a short version for their own work (essays, art, code) and check it against each class's rules; the "Learning and schoolwork" file covers diligence statements. (helper's inference)

#### G7. Writing that must sound like you: give your real past work and the facts only you know, then finish it yourself

- **What it says:** The nonprofit writing lesson's method for a high-stakes piece: describe the product (sections, length), the process (upload past successful work and the mission page, and ask Claude to learn the voice and strengths before writing), and the performance (tone and values, stated explicitly). Then review for factual errors, lapses in reasoning and wrong assumptions about what you can actually do (its example found an understated capacity section and a timeline that skipped community input). Inject the details AI can't know, revise with specifics, and decide when to finish by hand. Its exercises ask you to check whether the language sounds like you or generic, and which parts need complete rewriting. Building a reusable voice profile is covered in "Organizing files and knowledge.md" (E5).
- **Source:** Writing with AI, AI Fluency for nonprofits (URL in C5). Read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated.
- **Bears on:** The details only you know are both what makes the piece true and what makes it distinct. (helper's inference)

#### G8. Anthropic frames Claude in creative software as tutor, tool-builder, bridge and helper with repetitive work

- **What it says:** Anthropic's 28 April 2026 post announced connectors for creative software (Ableton, Adobe Creative Cloud apps, Affinity by Canva, Autodesk Fusion, Blender, Resolume, SketchUp, Splice). It describes four uses: a tutor for complex software, extending tools with code (scripts, plugins, shaders), bridging tools in a pipeline, and handling repetitive work such as batch processing and project setup. It says "Claude can't replace taste or imagination", and positions Claude for the parts of the process that eat up time.
- **Source:** Claude for Creative Work, https://www.anthropic.com/news/claude-for-creative-work, 28 April 2026 (updated 1 May 2026). Read 9 November 2026.
- **Kind:** Anthropic news
- **Current?** Current as an announcement; connector details may have changed since.
- **Bears on:** These four uses map onto the course's "tool builder" and "consultant" outcomes, which leave the expressive decisions with you. (helper's inference)

### H. The habits, gathered (helper's synthesis)

#### H1. A working sequence for making something with Claude

- **What it says (helper's synthesis from A to G):**
  1. Decide what the piece is for, who reads it, and (for creative or personal work) where AI fits at all (A2, G1 to G6).
  2. Brief: purpose, reader, the decision or claim, every part you want back, the information, an example of the look, an "avoid" list, and the checks to run (A1 to A6).
  3. For short or unclear requests, ask for questions or an outline first (B1).
  4. Ask Claude to list its assumptions and leave visible placeholders for missing facts (B2).
  5. Treat version one as a draft; for big pieces, build in stages (B3).
  6. Small fixes by hand, one element by comment, broad changes by asking; duplicate before big changes (C1 to C3).
  7. When unsure, compare options side by side (C4); give specific feedback (C5).
  8. Before it leaves your hands: check every figure and quote against its source, the text around good data, the rendered file in its real format, leftover placeholders, and (for spreadsheets) that formulas are real and assumptions are labelled (D1 to D4).
  9. Once it works, save the method: a design system, a skill, saved instructions or a Project (E1 to E4).
- **Source:** The findings above.
- **Kind:** Helper's synthesis
- **Current?** As of 9 November 2026.
- **Bears on:** A checklist any project can adapt. (helper's inference)

## Where sources disagree

- **Who can use Claude Design and design systems.** The newest sources say Claude Design is on every plan including Free: the Claude Design help article says it is available on Free, Pro, Max, Ultra, Team and Enterprise and on by default, turning on by default for Enterprise on 15 October 2026; the prototypes tutorial and Claude 101 agree. The June 2026 "stays on brand" post, even in its September 2026 update, still says Claude Design is in beta on paid plans; it looks out of date. Design systems are a separate feature: the design-system tutorial says they are in beta on Pro, Max, Ultra, Team and Enterprise and not available on Free. The "Feature map" and "The Claude app" files note related beta disagreements.
- **Version history and co-editing in Claude Design.** The prototypes tutorial says people with edit access can work on the canvas at the same time and see each other's changes. The Claude Design help article says two or more people editing at the same time is still basic and may not work reliably, and that there is no version history yet. Plan as if both limits hold (helper's inference).
- **How to push past generic design.** The custom-webpage use case's tip recommends naming quality benchmarks (its examples: a top-tier consulting report, a premium SaaS product), and several sample prompts use benchmark phrases (flagship quality, Tufte-level information design, named companies and design movements). The 31 October "Judging subjective work.md" file records that, in Anthropic's own design experiment, calling the best designs "museum quality" pulled designs toward one look, and the pptx skill asks for a palette specific to the topic rather than a borrowed one. These fit together if benchmark words set the quality bar while the specific choices come from the subject and your references (helper's inference). Relatedly, two use cases' sample replies chose cream (brand assets) or warm beige (diagram tool) backgrounds, which the pptx skill tells Claude not to use as a default. Those prompts asked for a warm or brand-matched look (match the brand guidelines document and a dawn-inspired feel; warm colours over cold) rather than naming beige, so Claude chose it within the requested look; this is a default-versus-request difference more than a contradiction.
- **Model names on older pages.** The board-deck use case is written around Opus 4.6, and the sales-proposal and diagram pages cite Opus 4.5 for long sessions; the inherited-spreadsheet page recommends Opus 5.5. The advice itself does not depend on the model. Current model choice is in "The Claude app - surfaces, models and settings.md", section B.
- **Docs export list.** The Docs help article lists Word, PDF, Markdown and Google Docs; Claude 101 lists Google Docs and .docx. The help article is the fuller list.

## What first-party sources don't cover

- **Craft guidance for fiction, poetry or song.** No Anthropic page found teaches how to co-write fiction or poetry with Claude, or how to keep a creative voice while drafting with it, beyond the creative course's analysis (G1 to G6) and voice-profile use cases. Searches tried: Academy "creative writing fiction story voice keep the work your own"; web "Claude creative writing tips voice fiction brainstorm" (claude.com, anthropic.com, support.claude.com, platform.claude.com); web "Claude writing collaborator writers authors creative work blog".
- **The Claude for Word and Claude in Excel tutorials.** Both Academy pages are videos with only a title and summary as text; their content could not be read. The add-in documentation pages were used instead.
- **Checking print files and accessibility.** The brand-assets use case states print specs but gives no way to check a print file; no page found covers proofing. Accessibility of outputs appears only in passing (the Design help article suggests asking for an accessibility and contrast review; the brand-skill sample claims accessible contrast). No first-party guide to making accessible decks or documents was found.
- **Images.** The Slides tutorial says Claude may not be able to find or create photos; Motion doesn't generate footage. No page found explains how to source or credit images for a piece.
- **Motion storyboarding and checking numbers inside animations.** The announcement gives neither.
- **Disclosure wording for creative work.** The creative course asks you to set disclosure commitments by audience but gives no wording; diligence statements are in "Learning and schoolwork.md".
- **The creative course quiz** returns only an outline.

## Sources

Claude Academy (undated unless stated; all read 9 November 2026):
- Making slides and presentations with Claude, https://academy.claude.com/tutorials/using-claude-design-for-presentations-and-slide-decks
- Building a PowerPoint with Claude, https://academy.claude.com/tutorials/building-a-powerpoint-with-claude (video transcript)
- Refining a PowerPoint with Claude, https://academy.claude.com/tutorials/refining-a-powerpoint-with-claude (video transcript)
- Working smarter with Claude in PowerPoint, https://academy.claude.com/tutorials/working-smarter-with-claude-in-powerpoint (video transcript; read, no finding beyond C2 and D5 material)
- Claude for Word: Turn a draft into a finished document with Claude, https://academy.claude.com/tutorials/claude-for-word-turn-a-draft-into-a-finished-document (video page; title and summary only)
- Getting started with Claude in Excel, https://academy.claude.com/tutorials/getting-started-with-claude-in-excel (video page; title and summary only)
- Using Claude for prototypes and UX, https://academy.claude.com/tutorials/using-claude-design-for-prototypes-and-ux
- Setting up a design system in Claude, https://academy.claude.com/tutorials/create-a-design-system-with-claude
- Create and edit files with Claude to eliminate hours of busy work, https://academy.claude.com/tutorials/create-and-edit-files-with-claude-to-eliminate-hours-of-busy-work
- Creating with artifacts (Claude 101), https://academy.claude.com/courses/claude-101/creating-with-artifacts
- Use cases: Turn research into presentations, https://academy.claude.com/use-cases/turn-research-into-presentations (checked; covered in "Learning and schoolwork.md" F9); Source insights from your tools to build a deck, https://academy.claude.com/use-cases/source-insights-from-your-tools-to-build-a-deck; Variance to exec slides, https://academy.claude.com/use-cases/variance-exec-slides; Create a sales proposal presentation, https://academy.claude.com/use-cases/create-a-sales-proposal-presentation; Write an impact report, https://academy.claude.com/use-cases/write-an-impact-report; Create a custom webpage, https://academy.claude.com/use-cases/create-a-custom-webpage; Create brand assets, https://academy.claude.com/use-cases/create-brand-assets; Elevate Claude's design using skills, https://academy.claude.com/use-cases/elevate-claudes-design-using-skills; Package your brand guidelines in a skill, https://academy.claude.com/use-cases/package-your-brand-guidelines-in-a-skill; Create on-brand content, https://academy.claude.com/use-cases/on-brand-content; Repurpose content across channels, https://academy.claude.com/use-cases/repurpose-content; Write in my voice, https://academy.claude.com/use-cases/my-voice (checked; covered elsewhere); Turn inspiration into design plans, https://academy.claude.com/use-cases/turn-inspiration-to-design-plans; Understand and extend an inherited spreadsheet, https://academy.claude.com/use-cases/understand-and-extend-an-inherited-spreadsheet; Create a process flowchart, https://academy.claude.com/use-cases/create-a-process-flowchart; Build interactive diagram tools, https://academy.claude.com/use-cases/build-interactive-diagram-tools
- AI Fluency for creative work (course page), https://academy.claude.com/courses/ai-fluency-for-creative-work, and lessons: Welcome to AI Fluency for creative work, /welcome-to-ai-fluency-for-creative-work; The creative value lens, /the-creative-value-lens; The production lens, /the-production-lens; The 4D Framework, /the-4d-framework; Putting it all together, /putting-it-all-together
- Writing with AI (AI Fluency for nonprofits), https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai

Anthropic product documentation and Help Center (read 9 November 2026):
- Use Claude for Word, https://claude.com/docs/office-agents/word (reached from https://support.claude.com/en/articles/14465370-use-claude-for-word)
- Use Claude for Excel, https://claude.com/docs/office-agents/excel
- Use Claude for PowerPoint, https://claude.com/docs/office-agents/powerpoint
- Claude for M365 overview, https://claude.com/docs/office-agents/overview
- Get started with Claude Docs, https://support.claude.com/en/articles/16923645-get-started-with-claude-docs ("Updated over 3 weeks ago")
- Get started with Claude Design, https://support.claude.com/en/articles/14604416-get-started-with-claude-design ("Updated over a week ago")

Anthropic articles and news (read 9 November 2026):
- How the product designer who built Claude Design uses it to explore ideas before building them, by Nate Parrott, https://claude.com/resources/articles/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them, 24 July 2026
- Claude Design now stays on brand for daily work, https://claude.com/blog/claude-design-stays-on-brand-for-daily-work, 17 June 2026 (with a September 2026 update)
- Introducing Claude Design by Anthropic Labs, https://anthropic.com/news/claude-design-anthropic-labs, 17 April 2026
- Build live dashboards and animate explainers with Claude, https://claude.com/resources/articles/dashboards-and-motion, 8 October 2026
- Claude for Creative Work, https://www.anthropic.com/news/claude-for-creative-work, 28 April 2026 (updated 1 May 2026)

Anthropic GitHub (read from a shallow clone, newest commit 6 November 2026):
- anthropics/skills, https://github.com/anthropics/skills: skills/pptx/SKILL.md, skills/xlsx/SKILL.md, skills/docx/SKILL.md; skills/canvas-design/SKILL.md and skills/theme-factory/SKILL.md (read for context; no finding)
