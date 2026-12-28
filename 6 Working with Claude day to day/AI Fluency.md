# AI Fluency: working well with AI

This file covers what Anthropic teaches about how people should work with AI: the AI Fluency framework (the "4Ds" of Delegation, Description, Discernment and Diligence, and the three modes of automation, augmentation and agency), the companion course on how the machine works (the "4 properties": next token prediction, knowledge, working memory, steerability), the short tutorials on hallucination, sycophancy, bias, trust, privacy, tokens and context, and Anthropic's research on how people actually use and check Claude and what over-reliance does to learning. It matters for any project run with Claude (a history paper, a physics project, a class, a coding app, a personal project) because it is Anthropic's own answer to three questions every project faces: what to hand to Claude and what to keep, how to tell when Claude's work is wrong, and how to stay responsible for what you make with it. The findings end with a gathered list of concrete habits (section J).

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. On 28 December 2026 findings were added from the Academy's courses for scientists, small businesses, nonprofits and teachers, along with two outside trials of AI training.

Notes on method:
- Most Academy pages were read through the Claude Academy tool, which returns the full lesson text and video transcripts word for word (not a summary). Quotes from those pages are copied from that text. Anthropic research pages were read with a web-fetch tool that summarizes, and each quote from them was re-fetched word for word.
- Most Academy pages carry no date (only "© 2026"). Where a page gives a date, it is stated.
- Three tutorials ("Can you trust what AI tells you?", "What happens when you talk to AI?", "What does AI know about me?") are videos. On 9 November only their short descriptions could be read; the transcripts were read on 28 December 2026 (G4, G8, G9).
- Other helpers cover the student course, learning mode and diligence statements in depth ("Learning and schoolwork"), and prompt writing in detail ("Prompting"). This file only points to those.

## In short

As of 2026-12-28.

1. **Know what you want before you ask.** Write down the goal and what a good result looks like. In Anthropic's study of Claude Code sessions, success went with understanding the subject more than with being a programmer. (B1, C5, H2)
2. **Choose which step stays yours.** You can frame the question, keep one key step, or review a full draft. When the thinking is the point, write your own answer first, because an AI's opinion can sway you without your noticing. That helps you compare but doesn't make you immune: in one small study, experts who had already picked an option often switched when the AI disagreed. For a choice between options, have AI set out the criteria and say what would prove it wrong, then decide yourself. (B5, B9, B12, H5)
3. **Try a job on something you already know the answer to.** If Claude can't match it after a few rounds of better instructions, keep that job. One match isn't proof, so run it more than once. Test again when a new model comes out, including on jobs you expect to fail. (B2, B7, B10, B11)
4. **Say how you want Claude to work with you.** Ask it to challenge your assumptions and say what it is unsure of. When a result misses, repeat the goal, not the instruction. (C1, C3, C6)
5. **Don't stop at the first answer.** Treat it as a draft and push back. If three or so rounds go nowhere, stop and put the problem another way. (A6, D2)
6. **Practise checking on purpose.** In Anthropic's data, people who have used Claude longer are better at asking but no better at questioning what comes back, as far as the chats show. Be most careful when the result looks finished, because that is when people question it least. Prompting tips may not help with this: in a 2023 trial, consultants given them seemed to be misled by GPT-4 more often, not less, though the evidence was weak. (D3, D4, H8)
7. **Check against something outside the chat.** Start with names, dates, numbers, quotes and links. Use a source, a test or a person who knows the subject, since a confident tone tells you nothing. In a chart, trace a few values back to the data. (D5, D7, D13, F3)
8. **To learn something, ask for explanations, not finished answers.** In one small trial, programmers learning a new coding library with AI scored about 15 percentage points lower on a quiz than those without it. Those who used it to understand scored much better than those who handed the work over, though these were groups of only 2 to 7 people. (H1, H6)
9. **Share only what the task needs.** Take out names and contact details, and look at your memory and training settings. If the data can't leave your computer, have Claude write the analysis on a made-up copy. (E3, E4, G9)
10. **You answer for what you hand in.** Read all of it first, be able to explain what the AI did, and say so to anyone who needs to know. If a publisher or funder has an AI policy, read the policy itself. (D10, E1, E2, E5, E6)

## Contents

- Findings (B8, D11, D12 and E3 were added after the first check; A6, B9 to B14, C7 to C10, D13 to D15, E4 to E6, G9, H6 to H8 and I2 to I4 on 28 December 2026)
  - A. The framework: what "AI fluency" means
  - B. Delegation: deciding what to hand over
  - C. Description: telling Claude what you need
  - D. Discernment: checking what comes back
  - E. Diligence: owning the result
  - F. How the machine works: the four properties
  - G. Specific failure modes and everyday questions (short tutorials)
  - H. Research on over-reliance, learning and expertise
  - I. Organizations: the parts that apply to one person
  - J. The habits, gathered (helper's synthesis)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- Sources

## Findings

### A. The framework: what "AI fluency" means

#### A1. AI fluency means working with AI in ways that are effective, efficient, ethical and safe, built on lasting skills rather than prompt tricks
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency
- **What it says:** The foundations course defines AI fluency as the ability to collaborate with AI in ways that are "effective, efficient, ethical, and safe". It is presented as a mix of practical skills, knowledge, insights and values. The course says it deliberately avoids lists of the ten best prompts because those go out of date, and aims instead at competencies that last as models change. The goal it names is to shift from thinking about AI to thinking with AI. The framework was developed by Professors Rick Dakan (Ringling College of Art and Design) and Joseph Feller in collaboration with Anthropic (lesson 1 introduces Feller as a professor at the Cork University Business School; Claude 101 names University College Cork; the AI Fluency Index and its discussion guide give the "in collaboration with Anthropic" wording). The course asks learners to practice on real tasks and says the exercises work with any AI model.
- **Source:** "Introduction to AI Fluency" and "Why do we need AI Fluency?", AI Fluency: Framework and foundations, lessons 1 and 2, https://academy.claude.com/courses/ai-fluency-framework-foundations/introduction-to-ai-fluency and https://academy.claude.com/courses/ai-fluency-framework-foundations/why-do-we-need-ai-fluency; for the authors' affiliations also "Getting better results", Claude 101, https://academy.claude.com/courses/claude-101/getting-better-results, the AI Fluency Index (A5) and its discussion guide (C6). Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated, names no model, and is built to be model-independent. Section I1 (an undated organizations tutorial) says the behavior catalogue from the AI Fluency Index (the early work) is no longer an effective measure of fluency at scale, and reframes organizational fluency as three levers (mindsets, skills, access). It does not mention the 4Ds either way. **28 December 2026:** The definition and the point about prompt lists are still in the lessons, and nothing here depends on a model. Claude 101 has been rewritten since, so it no longer supports the detail about the authors' universities; it still credits the framework to Dakan, Feller and Anthropic.
- **Bears on:** The 4Ds work as a checklist for setting up any project with Claude, whatever the subject. (helper's inference)

#### A2. There are three ways to work with AI (automation, augmentation, agency), and none is better in general; one project can use all three
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation
- **What it says:**
  - **Automation:** AI does a specific task you define (summarize a document, draft an email). It works best when you already know the outcome you want.
  - **Augmentation:** you and AI think and work together as partners (developing a story character, working through a hard design problem). It works best when the answer isn't clear yet.
  - **Agency:** you set up AI to work on its own on your behalf, shaping its knowledge and behavior patterns rather than giving step-by-step orders. The lesson compares this to a director setting a vision rather than a script writer.
  - The lesson says: "None of these approaches are inherently better than the others." It also says many people start with automation, but augmentation and agency are where AI's particular strengths show most.
- **Source:** "Why do we need AI Fluency?", AI Fluency: Framework and foundations, lesson 2, https://academy.claude.com/courses/ai-fluency-framework-foundations/why-do-we-need-ai-fluency. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. The builders course still uses the three modes (lesson 4 exercise, Deliverable 2: pick automation, augmentation or agency for each capability). The creative-work lessons read (5 to 7) do not use them; its lesson 8 was not read. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand. The course for scientists has a finer split, by which step stays with you (B9). The educators' course puts it differently: a key takeaway there says augmentation "is more powerful than automation", and its video summary says this matters most in learning (https://academy.claude.com/courses/ai-fluency-for-educators/ai-fluency-framework-review; page text read, video not). See "Where sources disagree".
- **Bears on:** A project plan can name the mode for each part: for example, automation for formatting citations, augmentation for building an argument, agency for a scheduled weekly summary. (helper's inference)

#### A3. The 4Ds each have three parts, giving twelve named skills
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation
- **What it says:**
  - **Delegation** (deciding what to do with AI and what to do yourself): Problem Awareness, Platform Awareness, Task Delegation.
  - **Description** (communicating with AI): Product Description (what you want made), Process Description (how it should go about it), Performance Description (how it should behave with you).
  - **Discernment** (judging what AI gives back): Product Discernment (is the output good?), Process Discernment (did it reason well?), Performance Discernment (is it working with you well?).
  - **Diligence** (using AI responsibly): Creation Diligence (choosing systems and how you use them), Transparency Diligence (being open about AI's role), Deployment Diligence (standing behind what you share).
  - Lessons 11 and 12 say Delegation, Description and Discernment mainly serve effectiveness and efficiency, and Diligence mainly serves ethics and safety. The 4D lesson (3) says diligence means "taking ownership of your AI-assisted work".
- **Source:** "The 4D Framework", "The Description-Discernment loop", "A closer look at Diligence" and "Conclusion", AI Fluency: Framework and foundations, lessons 3, 11, 12 and 13, https://academy.claude.com/courses/ai-fluency-framework-foundations/the-4d-framework and https://academy.claude.com/courses/ai-fluency-framework-foundations/conclusion; "Getting better results", Claude 101, https://academy.claude.com/courses/claude-101/getting-better-results. All undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. The same parts appear in the creative-work course (lessons 5 and 6) and in the teaching course's Delegation-Diligence lesson (the six Delegation and Diligence parts). The nonprofits course's 4D lesson names all twelve parts. The builders course's 4D lesson describes all four competencies and both loops but does not name the twelve parts (both lessons read 9 November 2026: https://academy.claude.com/courses/ai-fluency-for-nonprofits/the-4d-framework and https://academy.claude.com/courses/ai-fluency-for-builders/the-4d-framework). The builders lesson also says, citing "our research", that Description skills come most naturally and Discernment is much rarer (compare D4). **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand. The rewritten Claude 101 teaches the same four Ds as "habits" for steering an answer.
- **Bears on:** A shared vocabulary for diagnosing what went wrong in a project (that was a Process Discernment miss, we skipped Problem Awareness). (helper's inference)

#### A4. The 4Ds run as two loops: Description–Discernment for moment-to-moment work, and Delegation–Diligence for the big decisions, which runs both ways
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation
- **What it says:**
  - **Description–Discernment loop:** most interactions are small loops of describing what you need, judging what you get, and refining. The course's project lesson spells it out: describe (product, process, performance), discern (all three), refine with feedback, then add your own expertise and "make the final decisions about what to keep, modify, or discard".
  - **Delegation–Diligence loop:** the strategic loop about whether, when and how to use AI. The teaching course says it runs forwards (a delegation choice raises diligence questions: can I share this data? who must know AI was used? how will I fact-check?) and backwards (a responsibility reshapes delegation: a student who must represent interview voices accurately lets AI find patterns but keeps the interpretation). Its summary line: "Responsibility drives better delegation."
- **Source:** "The 4D Framework" and "The Description-Discernment loop", AI Fluency: Framework and foundations, lessons 3 and 11, https://academy.claude.com/courses/ai-fluency-framework-foundations/the-description-discernment-loop; "The Delegation-Diligence loop", Teaching AI Fluency, https://academy.claude.com/courses/teaching-ai-fluency/the-delegation-diligence-loop. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand.
- **Bears on:** Start a project with the outer loop (what to delegate, what responsibilities follow), then work in the inner loop. Revisit the outer loop when an inner-loop failure keeps repeating. (helper's inference)

#### A5. Anthropic measures fluency with 24 behaviors, of which only 11 can be seen in a chat; iterating is by far the most common, checking facts the least
- **Track:** status: partly | by: Anthropic (Kristen Swanson, Drew Bent, Zoe Ludwig, Rick Dakan, Joe Feller) | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, adoption | see: I1
- **What it says:** The 4D framework defines 24 behaviors. Eleven are directly observable when people use Claude.ai or Claude Code; the other 13 (such as being honest about AI's role or thinking about consequences of sharing output) happen outside the chat. In 9,830 multi-turn Claude.ai conversations from 20 to 26 January 2026, the eleven appeared at these rates:
  - iterates and refines 85.7%
  - clarifies goal before asking for help 51.1%
  - provides examples of what good looks like 41.1%
  - specifies format and structure 30%
  - sets interaction mode 30%
  - communicates tone and style preferences 22.7%
  - identifies when AI might be missing context 20.3%
  - defines audience 17.6%
  - questions when AI reasoning doesn't hold up 15.8%
  - consults AI on approach before execution 10.1%
  - checks facts and claims that matter 8.7%
  - The classifiers were Claude Sonnet 4 (behaviors) and Claude Haiku 3.5 (language). Rates were stable across days and six languages.
- **Source:** "Anthropic Education Report: The AI Fluency Index", https://academy.claude.com/tutorials/the-ai-fluency-index, sections "Measuring AI fluency" and footnotes. Originally published 23 February 2026; also at https://www.anthropic.com/research/AI-fluency-index. Read 9 November 2026.
- **Kind:** research (Anthropic Education Report, hosted as an Academy tutorial)
- **Current?** February 2026 data. A later undated tutorial (D4) says the index now covers over 50,000 conversations across Chat, Claude Code and Cowork. The full list of 24 behaviors sits in an interactive explorer ("The 4 Ds of AI Fluency — Behavioral Indicators") whose contents could not be read as text. **28 December 2026:** The rates are a picture of January 2026, and no newer ones have been published. Anthropic now says these behaviors are no longer an effective way to measure fluency at scale (I1). The full list of 24 can now be read (A6).
- **Find on page:** "85.7% of the conversations in our sample exhibited iteration and refinement"
- **Bears on:** The two rarest behaviors (checking facts, consulting Claude on approach before it starts) are the cheapest to add to any project. (helper's inference) See also `Working with the person.md`, "People who iterate engage more critically".

#### A6. The full list of 24 good habits can now be read; Anthropic could measure only 11 of them from chats
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, prompting
- **What it says:** Anthropic's list has eight habits for describing, seven for delegating, five for checking and four for taking responsibility, each with example phrases and two things to try. Ones the other findings here don't bring out:
  - **Describing:** set limits, such as "Only use the information I've provided."
  - **Delegating:** notice when a task isn't right for AI, and change who does what as the work goes on.
  - **Checking:** ask whether you and Claude are getting anywhere. If you have gone back and forth three or more times without getting closer, stop and reframe. Also ask, "What context would change this recommendation?"
  - **Taking responsibility:** before sharing, think about what happens if someone relies on it and it's wrong.
  - The page ends with a prompt that has Claude go through your recent chats and make a scorecard of your habits. It calls this exploratory, not a formal assessment.
- **Source:** The 4 Ds of AI Fluency, Behavioral Indicators, https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators. All 24 entries read in a browser, with three of the ten example phrases for each. The count of 11 is from A5; this page doesn't mark which ones they are.
- **Kind:** opinion. Anthropic's teaching list. No test shows that people who follow it get better results.
- **Current?** Fills a gap left in November, when the list could not be read. A plain page read shows only the introduction; the list appears in a browser.
- **Find on page:** "full list of the AI fluency behaviors"

### B. Delegation: deciding what to hand over

#### B1. Good delegation starts with your own understanding of the problem, not with AI: "experts in their fields first and AI delegators second"
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation
- **What it says:** Before bringing AI in, answer: what exactly am I trying to make or solve? What does success look like? What kinds of work does it involve? The lesson names four kinds: simple but time-consuming parts, areas of uncertainty (where a thinking partner helps), areas of ignorance (where you need more data), and areas needing critical judgment. Without a clear goal, the lesson says, you can't direct AI, judge its output, or know when a human must step in. This is "Problem Awareness". The lesson's research example: let AI review long documents and discuss the findings, but keep the critical analysis and final conclusions yourself.
- **Source:** "A closer look at Delegation", AI Fluency: Framework and foundations, lesson 6, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-delegation; research example from "The 4D Framework", lesson 3. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. Anthropic's June 2026 Claude Code study (H2) found the same thing in usage data: domain understanding, not coding skill, drove success. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand, and they do not depend on a model.
- **Find on page:** "clearly understanding your goals and the nature of the work"
- **Bears on:** Write the goal and what success looks like at the top of a project's main file before any work starts. (helper's inference)

#### B2. Platform awareness: know what each tool can do, by trying them, and assume today's AI is the worst you'll use
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, delegation, model-choice
- **What it says:** Platform Awareness means a working knowledge of the AI systems available and their strengths and limits: which are faster, which deeper, which more accurate or more creative. The foundations course says the best way to get it is hands-on experiment, often. The creative-work course adds that you can't decide what to delegate to a tool you don't understand, and that the AI you use today will be the worst you will ever use, so judgments about what it can do need re-testing.
- **Source:** "A closer look at Delegation", foundations lesson 6 (URL above); "Delegation and Diligence", AI Fluency for creative work, lesson 6, https://academy.claude.com/courses/ai-fluency-for-creative-work/delegation-and-diligence. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The line about today's AI being the worst you will use is still in the transcript. Opus 5.6 and Sonnet 5.6, out on 21 December 2026, are a reason to try again what failed before.
- **Find on page:** "cannot decide what to hand to a tool you do not understand"
- **Bears on:** Re-test a task you gave up on before when a new model or feature arrives. (helper's inference) See also `Files, memory and organization.md`, E3 (workarounds go stale after model releases).

#### B3. The course's project method: pick a project, let Claude interview you about the vision, break it into tasks, decide each task's split, and save the plan
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation
- **What it says:** The foundations course runs one project through the whole course:
  1. Choose a medium-sized, multi-step project you care about (examples given include a presentation, a research summary, a learning plan, study materials).
  2. Start a chat, share the idea, and "invite Claude to ask you some questions" until you have a clear picture of what success looks like and why it matters to you.
  3. With Claude, list the major tasks. For each one, discuss what skills it needs, which parts need human strengths, which suit AI, and where collaboration helps most. The lesson stresses having a real back-and-forth: challenge assumptions and ask for clarification.
  4. Save the plan and come back to it as you work.
- **Source:** "Project planning and Delegation", AI Fluency: Framework and foundations, lesson 7, https://academy.claude.com/courses/ai-fluency-framework-foundations/project-planning-and-delegation. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The lesson still sets out all four steps.
- **Bears on:** A ready-made opening for any new project: a delegation plan file listing tasks and who does each. (helper's inference)

#### B4. For building things, AI is strongest at implementation and weakest at the edges (understanding users, judgment, shipping); delegate the middle, keep judgment, and write "done" tests first
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, coding-agents
- **What it says:** The builders course names six capabilities: empathy (what users really need), design (what to build and why), architecture, implementation, judgment (is it actually good?), shipping. It rates AI strongest at implementation and weakest at empathy and judgment: "AI is the strongest in the middle of the toolkit, and weakest at the edges." It says to delegate implementation most aggressively, and to write five to seven acceptance tests before any code, each concrete enough that a stranger could tell whether the finished product passes or fails. Its good example: a patient with a basic smartphone can find the current wait time in under 30 seconds without creating an account. Its bad example: the system is easy to use.
- **Source:** "Delegation & the builder's toolkit", AI Fluency for builders, lesson 4, https://academy.claude.com/courses/ai-fluency-for-builders/delegation-the-builder-s-toolkit. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand. It is the course's judgment, not a measurement.
- **Bears on:** Beyond coding, "acceptance tests" work for any project: a physics write-up or history paper can have a short list of checkable "done" statements written before drafting. (helper's inference)

#### B5. For creative and personal work, start from "No AI" and opt in on purpose; the five common outcomes differ in whether AI's output reaches the final work
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, creative
- **What it says:** The creative-work course makes "No AI" the default starting point and asks you to reason your way to any AI use. Its five outcomes:
  - **No AI:** fits when what makes the work distinctive depends on choices AI would make generic, or when building your own skill is the goal. Define the boundary clearly (does it cover research? admin?).
  - **Consultant:** AI brainstorms, tests ideas, summarizes research; none of its words reach the final piece. If you lift its phrasings or framings into your draft, you've moved to a different outcome. The hardest risk to see: repeated consulting can leave you "working within a framing AI provided without noticing", so bring your own framing first.
  - **Tool Builder:** AI helps build a script or tool you use; the final work has no AI text in it. Ask whether the tool is automating something that doesn't need you, or a decision that should stay yours.
  - **Co-Creator:** AI material is in the final work, which you direct and take responsibility for. Watch for drift into just accepting what it produces; set standards before generating and be willing to discard.
  - **Medium:** AI is part of the work itself (an interactive character); you are responsible for how it behaves for as long as it runs.
- **Source:** "AI roles as Delegation outcomes" and "Delegation and Diligence", AI Fluency for creative work, lessons 7 and 6, https://academy.claude.com/courses/ai-fluency-for-creative-work/ai-roles-as-delegation-outcomes. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand.
- **Bears on:** For a personal essay or any piece that must be the author's own, the consultant/co-creator line is the line to watch; schools' rules decide which side is allowed. The advice to bring your own framing first applies to any brainstorming chat. (helper's inference; school rules are for the "Learning and schoolwork" helper) The creative-work course's value and production lenses and its personal AI-use policy are covered in `Making things and creative work.md` (same folder).

#### B6. Three named pitfalls: convergence, skill atrophy, and reaching for AI when you don't yet know what you want
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, creative, learning-with-ai
- **What it says:**
  - **Convergence:** your work starts to look like everyone else's AI-assisted work, even when you think you're steering. Find where the distinctive part of your work gets made and keep AI away from that part.
  - **Skill atrophy and dependence:** skills you stop using weaken, and good direction depends on knowing the work from the inside.
  - **The immediate one:** reaching for AI because you are unsure what you want to make is, in the lesson's words, "a signal to step back, not delegate."
- **Source:** "Delegation and Diligence", AI Fluency for creative work, lesson 6, https://academy.claude.com/courses/ai-fluency-for-creative-work/delegation-and-diligence; skill atrophy also in "Description and Discernment", lesson 5. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. The coding-skills study (H1) gives measured evidence for the atrophy concern in one setting. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand.
- **Bears on:** Before asking Claude for options, write down your own first idea, even a rough one. (helper's inference)

#### B7. Test before you trust: rerun a task you've already done by hand and compare, before delegating it for real
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, data, evals
- **What it says:** The Claude 101 lesson (using a video from the nonprofits course) shows a "delegation-diligence loop" test. Rio, a program director, has last quarter's raw data and his own finished analysis. He asks AI to redo it, checks every answer against what he knows, and notes gaps. When better description fixes a gap, he records that instruction for future runs. When it can't, that part stays his. The lesson's method: find a past task with known right answers, have AI reproduce it, compare, refine, retest; if you can't get there after several tries, "you've learned that this isn't a task you should delegate". The text version suggests gathering 5 to 10 examples of a recurring task.
- **Source:** "Getting better results", Claude 101, https://academy.claude.com/courses/claude-101/getting-better-results, sections "Evaluating Claude for your workflows" and the "Example: Using Claude for data analysis" transcript. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. The 31 October research cited this page for iteration and responsibility (`Working with the person.md`, "Claude 101: treat first drafts as a start…"), not for this testing method. The video comes from "Data analysis with AI", AI Fluency for nonprofits, lesson 6 (see B8). **28 December 2026:** Claude 101 has been rewritten and no longer has this example or the advice to gather past examples. The method and the quoted words live on in the nonprofits lesson, https://academy.claude.com/courses/ai-fluency-for-nonprofits/data-analysis-with-ai. That lesson says that once AI matches your known results you can "confidently use it for similar future tasks"; B10 and D10 are more careful (see "Where sources disagree").
- **Bears on:** For any recurring job (weekly lab write-ups, flashcard making), run one past example first and keep the instructions that fixed the gaps in the project's notes. (helper's inference)

#### B8. If you can't judge an analysis yourself, have Claude explain each step as it goes; and check analyses for the human factors the numbers leave out (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, data, accuracy
- **What it says:** The nonprofits lesson that the Claude 101 page reuses for B7 adds two points for people who aren't comfortable with data:
  - **Explain as you go.** AI can still help: brainstorming approaches, writing spreadsheet formulas, reformatting messy data. Treat it like working with a data analyst and keep asking for clarifications and explanations so you can follow the process and understand the final output.
  - **Human factors.** The exercises ask you to check whether an analysis matches what you know first-hand, and what local context or relationship factors it is missing. For example, a donor analysis (run on a dataset with identifying details removed) may look only at money and ignore relationships. They also ask what following an efficiency recommendation would cost.
  - The lesson repeats that "validation builds confidence, but it doesn't eliminate responsibility".
- **Source:** "Data analysis with AI", AI Fluency for nonprofits, lesson 6, https://academy.claude.com/courses/ai-fluency-for-nonprofits/data-analysis-with-ai, video transcript, key takeaways and exercises. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. This is the original home of the Rio example in B7. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand; the key takeaways on the page say the same.
- **Bears on:** For a student analysing lab or survey data in an unfamiliar method, asking for an explanation of each step keeps the work checkable. This connects to the learning patterns in H1. (helper's inference)

#### B9. There are five ways to share a job with AI; choose by which step needs your judgment most
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, science
- **What it says:** The course for scientists splits one research job five ways:
  - **At the front:** you frame the question and AI does the rest.
  - **In the middle:** you keep one step, such as interpreting the results.
  - **At the back:** AI drafts everything and you review it.
  - **Running the system:** for routine work, you watch the results and fix the weakest step.
  - **Calibrating the system:** you review the hardest cases and explain what AI got wrong.
  - None is best, and you answer for the work in all five. When the thinking is the point, write your own answer first. Then ask Claude the same question without showing your notes, and only afterward give it your notes to build on.
- **Source:** Decide roles for you and the AI (AI Fluency for Scientists, beta, lesson 17), https://academy.claude.com/courses/ai-fluency-for-scientists/decide-roles-for-you-and-the-ai. Read in full.
- **Kind:** opinion. Anthropic course advice, not tested.
- **Current?** A finer split than the three modes in A2. Writing your own answer first is the practical form of the advice in B5. H5 suggests it is not full protection: analysts who had already stated a preference still often switched.
- **Find on page:** "You calibrating the system"; "do your own thinking first"

#### B10. Decide in advance what a better test score would let you stop checking
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, evals, delegation, oversight
- **What it says:** Keep a few test tasks from your own work and run them again when a new model comes out. Before you look, write one rule in this form: when this task passes so many times in a row, I will check less in this way and keep that check. The more a mistake would cost, the more passes in a row you should ask for. Checks that protect patients or that a regulator requires always stay. Run the whole set twice in fresh chats with memory off; a gain no bigger than the difference between those two runs is not a gain.
- **Source:** Decide what each score would change and Run it twice (AI Fluency for Scientists, beta, lessons 39 and 38), https://academy.claude.com/courses/ai-fluency-for-scientists/decide-what-each-score-would-change and https://academy.claude.com/courses/ai-fluency-for-scientists/run-your-benchmark-twice. Read in full.
- **Kind:** opinion. Anthropic course advice, with no test of the method. Two runs of a few tasks give only a rough idea of the noise.
- **Current?** Extends B7 from one test before handing a task over to a repeated one. Opus 5.6 and Sonnet 5.6 came out on 21 December 2026, so there is a reason to run one now. Building the test set belongs in `Testing changes (evals).md`.
- **Find on page:** "A gain that is no bigger than the difference"; "The more a mistake would cost"

#### B11. Now and then, give the newest model a short prompt for a job you expect it to fail
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, delegation, model-choice, fable-5.2
- **What it says:** Pick a hard job, choose the most capable model you have, and send one short prompt without adding detail. The course's example is designing a small electronic device. Then ask one question that only someone who has used such a thing would think of, such as what happens in a power cut, and list what is finished and what is missing. If a job failed last time, try it again on the newest model. The course says to have an engineer check the design before anyone builds it, and not to rely on it to protect samples or equipment. The lesson is based on an Anthropic post in which Claude Fable 5.2 designed three devices from short prompts. Engineers built them, and the circuits worked without fixes. On a circuit-layout test run by the partner company, Fable 5.2 scored 69% and Fable 5 scored 25%.
- **Source:** Find the limit: try something you expect to fail (AI Fluency for Scientists, beta, lesson 31), https://academy.claude.com/courses/ai-fluency-for-scientists/find-the-limit. Read in full. Testing Claude on real-world electronics design, 9 November 2026, https://www.anthropic.com/research/claude-electronics-design, main results, limits and footnotes read.
- **Kind:** opinion, for the advice. The device results are measured or reported by Anthropic with Diode, a company it has a commercial relationship with, on Diode's own test. Three prototypes is a small sample, and none has been through electrical validation, thermal testing or certification.
- **Current?** Fits B2 and B10. Don't expect the post's result from a plain chat: there Claude worked in the company's design software, and engineers built and tested the devices.
- **Find on page:** "send its prompt as it is, without adding detail"; "Fable 5.2 scored 69% on the benchmark"

#### B12. For a choice between options, have AI lay out the criteria, weights and scores, and say what would prove it wrong; then decide yourself
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation
- **What it says:** The course says to use AI to model a decision, not to make it. Ask for a table with a row for each option, a column for each criterion, a weight for each criterion, a total score and a recommendation. Then ask for a short briefing on the assumptions behind the table and the circumstances that would undermine them. The choice stays with you.
- **Source:** Use AI to model decisions, not to decide (AI Fluency for Scientists, beta, lesson 19), https://academy.claude.com/courses/ai-fluency-for-scientists/use-ai-to-model-decisions. Read in full; its example table did not load.
- **Kind:** opinion. Anthropic course advice, with no test of whether it leads to better decisions.
- **Current?** The course has Claude pick the criteria and weights itself, so the totals are its judgment set out as numbers, not a measurement. H5 is a reason to write down your own preference first. (Both are the editor's readings.)
- **Find on page:** "use AI to model the decision, not to make it"

#### B13. Before saying what to make, ask Claude what it could make, and ask for bigger versions of the project
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, science
- **What it says:** You can't ask for something you don't know is possible. For a dataset, the course has you ask for three ideas you might not know Claude can make, including 3D, animated or interactive figures, and what each would show that you can't see now. For a whole project, it has you ask for three more ambitious versions: one that goes straight for the larger outcome, one as thorough as the best person in the world would make it, and one that borrows methods from other fields. Then push back on the ideas as you would on a colleague's.
- **Source:** Push the visualization capabilities (lesson 33), https://academy.claude.com/courses/ai-fluency-for-scientists/push-visualization; Think more ambitiously (lesson 32), https://academy.claude.com/courses/ai-fluency-for-scientists/think-more-ambitiously. Both AI Fluency for Scientists, beta. Read in full.
- **Kind:** opinion. Anthropic course exercises, not tested.
- **Current?** Not tied to a model. The creative-work course warns that asking AI for ideas first can leave you working inside its framing (B5, B6), so note your own idea before you ask.
- **Find on page:** "ask what it could make"; "doing the same project sooner is only one option"

#### B14. A job is worth saving as a skill if you need it often, AI is good at that kind of work, and you can check the result
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills, delegation, ai-fluency
- **What it says:** A skill is a set of saved instructions Claude opens when a job matches. The course's three tests are: useful (you need it often), a good use of AI (reading, sorting, reshaping, drafting) and verifiable. Its examples build the check into the instructions: change no values and list rows you couldn't place; show the arithmetic; copy comments word for word; use only what is in the notes and list what is missing; write "unassigned" rather than guess. Ask Claude to help you scope the skill before it writes anything, then read the instructions and cut what is confusing or unnecessary.
- **Source:** Scope a skill for your own work (AI Fluency for Scientists, beta, lesson 25), https://academy.claude.com/courses/ai-fluency-for-scientists/scope-a-skill. Read in full.
- **Kind:** opinion. Anthropic course advice.
- **Current?** How skills work and how to write them is in `Skills.md`; its finding 30 also says to keep each one to a single job. To improve one, see C8.
- **Find on page:** "Scoping a skill is a bit of an art"; "Change no values, and list any rows"

### C. Description: telling Claude what you need

#### C1. Describe three things: the product, the process and the performance; AI can't read your mind
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, prompting
- **What it says:**
  - **Product Description:** what you want: context, the exact task, format, audience, style. Don't make it guess what you are thinking.
  - **Process Description:** how to approach it: which data to use, which issues in what order, which method. You can guide like a manual, a recipe, or by example.
  - **Performance Description:** how it should behave with you. Ask yourself what kind of thinking partner you need right now: narrowing or exploring? Challenge your assumptions or follow your lead? Detailed or concise? Explain its reasoning or just answer?
  - The lesson's one thing to take away: "AI tools are not databases or vending machines." They behave differently in different contexts, so you have to say how you want them to behave.
- **Source:** "A closer look at Description", AI Fluency: Framework and foundations, lesson 8, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand; the key takeaways say nearly the same.
- **Bears on:** Performance Description is the one people skip (A5: only 30% set interaction mode). A project's standing instructions can hold it once instead of every chat. (helper's inference)

#### C2. Six basic prompting techniques plus asking Claude to improve your prompt (details belong to the Prompting research)
- **Track:** status: partly | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, ai-fluency, thinking | see: Writing instructions for Claude 17
- **What it says:** The foundations course teaches: give context (what, why, and who you are), show examples, specify output constraints, break complex tasks into steps, ask the AI to think first (before, not after), and define a role or tone. Its secret weapon is asking Claude to help write the prompt. For when results miss: add context or examples, break the task down, ask for variations, ask "How confident are you about this answer?", or start a fresh conversation. Common mistakes it lists: assuming Claude can read your mind, piling unrelated tasks into one chat, being vague about success, and not giving feedback on earlier responses. It notes that modern reasoning models are increasingly able to reason step by step on their own, so some techniques matter less.
- **Source:** "Effective prompting techniques", AI Fluency: Framework and foundations, lesson 9, https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated and general; it says itself that prompting best practices keep changing. The current model-specific prompting pages are the Prompting helper's topic. **28 December 2026:** The lesson is unchanged and most of it holds. Asking the AI to think first is the exception: current Opus, Sonnet and Fable models already do, and on the API a prompt that asks Opus 5.6 or Fable 5.2 to write out its reasoning can be refused.
- **Bears on:** See the Prompting research file (written by another helper, 9 November 2026). Note the tension in "Where sources disagree" about asking Claude how confident it is.

#### C3. State the goal, not just the format; when an instruction lands literally but uselessly, restate the goal
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: prompting, ai-fluency, instructions
- **What it says:** The steerability lesson says Claude follows instructions by continuing a pattern, not by understanding what you meant. Its example: a request to summarize in under 100 words and make it punchy gets a punchy summary that drops the one hedged finding the person needed (it calls this letter over spirit). Fixes:
  - State the goal alongside the steps (for example, that you are trying to persuade a skeptical audience).
  - When something misses, "restate the goal rather than the instruction". Repeating be concise louder doesn't fix an intent problem.
  - Keep short, checkable instructions near the task.
  - Its exercise contrasts a format (three bullet points) with a goal (convincing a team that a timeline is realistic).
- **Source:** "Steerability" and "Try It Out: Steerability", AI capabilities and limitations, lessons 10 and 11, https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; presented as a lasting property of how these models work. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand; the key takeaways say the same.
- **Bears on:** Every request in a project (make it shorter, make it more formal) works better with one line on why. (helper's inference)

#### C4. The "Description Chain": a need passes through several translations before it becomes a prompt, and failures usually start upstream of the prompt
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, delegation, coding-agents
- **What it says:** The builders course traces four links: user voice (what a person actually says) → product requirement (measurable scope, every adjective a decision) → technical spec → AI instruction (specific, with constraints, edge cases and a test it must pass). "AI cannot hear what the user did not say." When the code works but the product doesn't, it's a Description failure; trace back to which link broke (misheard need, wrong scope, lost in the spec, or a weak prompt). Tests are called the most precise form of description, because they either pass or fail. A passing test with an unhappy user means the test described the wrong thing.
- **Source:** "Description & building great things", AI Fluency for builders, lesson 5, https://academy.claude.com/courses/ai-fluency-for-builders/description-building-great-things. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The key takeaways still say this.
- **Bears on:** For a school assignment the chain is: the teacher's rubric and prompt → your own statement of what a strong answer does → the instruction to Claude. A weak result often traces back to the middle link. (helper's inference)

#### C5. You can't judge work against standards you haven't written down, so put your standards into words first
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, creative, judges
- **What it says:** The creative-work course says most creators have never put their own practice into words, and that this breaks down with AI: "AI cannot serve a practice you have not described", and without explicit standards you are more likely to accept whatever AI produces. It asks for specific standards (its example: the essay earns its ending, rather than it feels right), standards for each step of the process (so you can tell whether AI helped or hurt at that step), and a calibration test: apply your standards to an older piece of your own and check they can tell adequate from excellent. It adds a test of whether a standard is real: could you teach a peer to spot it?
- **Source:** "Description and Discernment", AI Fluency for creative work, lesson 5, https://academy.claude.com/courses/ai-fluency-for-creative-work/description-and-discernment. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The key takeaways and the exercise still say this.
- **Bears on:** A short what good looks like list in each project, tested on one past example, gives both the writer (Claude) and the checker (you, or a reviewer) the same target. (helper's inference) Related research on rubrics and judges: `Judging subjective work.md`, section A.

#### C6. Set the terms of the collaboration at the start; Anthropic suggests writing a reusable "collaboration preamble"
- **Track:** status: current | by: Anthropic (Kristen Swanson, Drew Bent, Zoe Ludwig, Rick Dakan, Joe Feller) | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, prompting, instructions
- **What it says:** The Fluency Index found only 30% of conversations tell Claude how to interact, and recommends adding lines such as: push back if my assumptions are wrong; walk me through your reasoning before giving me the answer; tell me what you are uncertain about (sample text from the report, paraphrased). The companion discussion guide turns this into a 10-minute activity: write a short "collaboration preamble" for important conversations, covering how the model should interact with you, what pushback you want, and what it should flag.
- **Source:** "Anthropic Education Report: The AI Fluency Index", section "Developing your own AI fluency" (URL in A5); "A discussion guide for the AI Fluency Index", https://academy.claude.com/tutorials/a-discussion-guide-for-the-ai-fluency-index, "Set the terms" activity. Report dated 23 February 2026; guide undated. Read 9 November 2026.
- **Kind:** research; Academy tutorial
- **Current?** 2026. The report's recommendation was already in `Working with the person.md`; the preamble activity is new here. **28 December 2026:** Both pages still say this. For the reasoning part, ask for a short explanation of the answer; asking current models to write out their full thinking can be refused on the API.
- **Find on page:** "would use at the beginning of important AI conversations"
- **Bears on:** A project's standing instructions file is a natural home for the preamble. (helper's inference)

#### C7. The scientists' course says to give the least context that does the job; the teachers' course says the more the better
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: context, prompting, ai-fluency
- **What it says:** The scientists' course has you run the same literature search twice, once with your role, your field and the kinds of source you accept. Its rule is to give enough for Claude to judge what is relevant to your work, "and not so much that you bias the answer". The course for school teachers says the more you share about yourself, your students' needs and your teaching habits, the better, and suggests uploading past materials.
- **Source:** Give the AI the right context (AI Fluency for Scientists, beta, lesson 7), https://academy.claude.com/courses/ai-fluency-for-scientists/give-the-right-context; Creating high quality AI outputs (AI Fluency for pK–12 educators, lesson 6), https://academy.claude.com/courses/ai-fluency-for-k-12-educators/creating-high-quality-ai-outputs-in-your-teaching-practice. Page text read; the scientists' lesson's sample answers and the teachers' video were not.
- **Kind:** opinion. Anthropic course advice; neither rule is backed by a measurement.
- **Current?** The jobs differ: one is a search for evidence, the other is making material for a particular class. Both fit if you share your needs and standards but not the answer you hope for. That reading is the editor's.
- **Find on page:** "not so much that you bias the answer"; "The more you share about you"

#### C8. To improve saved instructions, fix the output yourself, then ask Claude what in the instructions would have produced your version
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: skills, instructions, ai-fluency
- **What it says:** Run the skill in a new chat with memory off, so Claude has only the skill to go on. Edit the result by hand until it is what you wanted, or try something harder if it already is. Give Claude your version and ask what it would change in the instructions to do this more reliably. Have it make the changes, then read the instructions again.
- **Source:** Test your skill and make one improvement (AI Fluency for Scientists, beta, lesson 26), https://academy.claude.com/courses/ai-fluency-for-scientists/test-your-skill. Read in full.
- **Kind:** opinion. Anthropic course advice.
- **Current?** This is a light test on one example. `Skills.md`, 12 and 26, ask for several cases and a comparison without the skill. Finding 33 there starts a new skill from your own work in much the same way.
- **Find on page:** "Improve the output yourself"; "so that Claude has only the skill to go on"

#### C9. Two research teams got Claude to follow an expert's method by asking the expert how they work and building it in
- **Track:** status: partly | by: Anthropic, reporting teams at Stanford and MIT's Whitehead Institute | from: anthropic | published: 2026-01-15 | checked: 2026-12-28 | shelf: 365d | about: skills, science, biology, medicine, delegation, opus-4.5
- **What it says:** Stanford's Biomni team found that Claude's own approach to diagnosing rare diseases differed substantially from a clinician's. They interviewed an expert, wrote down the process step by step and gave it to Claude, and the post says the agent then performed well. In Iain Cheeseman's lab, a PhD student worked out with him which sources he checks, what patterns he looks for and what makes a finding interesting, and built a tool on Claude that interprets groups of genes the same way. Cheeseman says it catches things he missed, and that its confidence levels are crucial for deciding what to follow up.
- **Source:** How scientists are using Claude to accelerate research and discovery, https://www.anthropic.com/research/accelerating-scientific-research, sections on Biomni and the Cheeseman Lab.
- **Kind:** reported. Anthropic telling its users' stories; its science program gives researchers free credits. No accuracy figure is given for either case, before or after.
- **Current?** The models are from around January 2026, so today's may start closer to the expert. Writing the method down is C5's advice applied to someone else's judgment.
- **Find on page:** "differed substantially from what a clinician would do"; "consistently catches things he missed"

#### C10. Keep context that only some chats need in files Claude opens when needed; instructions and memory load every time
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: context, memory, instructions, claude-app
- **What it says:** Your global instructions and Claude's memory notes take up room in every chat. A file in a folder, or a skill, takes little until it is used. The course suggests memory for how you like to work and files for the details of each project. You choose what goes in a file, while Claude chooses what goes in memory, so read your memory from time to time. To set the files up, have Claude suggest places for the folder, then interview you one question at a time to fill them. Open the files yourself afterward and don't rely on the summary in the chat.
- **Source:** Give Claude a space to work (lesson 12), https://academy.claude.com/courses/ai-fluency-for-scientists/give-claude-a-space-to-work; Learn how Claude's memory works (lesson 11), https://academy.claude.com/courses/ai-fluency-for-scientists/learn-how-memory-works; Let Claude interview you (lesson 13), https://academy.claude.com/courses/ai-fluency-for-scientists/let-claude-interview-you. All AI Fluency for Scientists, beta. Read in full.
- **Kind:** documented. Anthropic describing its own product; the split between memory and files is advice.
- **Current?** Files in a claude.ai Project are different: the lesson says Claude can read all of them in every chat, though a large Project switches to searching them (`Files, memory and organization.md`, B3).
- **Find on page:** "Claude reads a file when the task needs it"; "memory for how you like to work"

### D. Discernment: checking what comes back

#### D1. Judge three things: the output, the process and the interaction; when you find a problem, better description is usually the fix, but sometimes the delegation was wrong
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy
- **What it says:**
  - **Product Discernment:** Is it accurate? Right for the audience and purpose? Coherent? Does it meet the requirements? Does it actually help?
  - **Process Discernment:** look for logic errors, lapses in attention, inappropriate steps, getting stuck on one reading, circular reasoning. The lesson's example: after several rounds, you notice the AI slipping rejected ideas back in.
  - **Performance Discernment:** is it communicating in a way that works for you (too many questions? too brief?), and does it respond to feedback?
  - Good feedback names the problem, explains why it's a problem, suggests a fix, and revises the instructions or examples. "when discernment flags a problem, better description is often the solution", but sometimes you need to rethink delegation (wrong tool, wrong approach).
  - Discernment needs both domain knowledge and knowing how AI typically fails.
- **Source:** "A closer look at Discernment", AI Fluency: Framework and foundations, lesson 10, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-discernment. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand.
- **Bears on:** The rejected ideas creeping back example is a known long-chat failure; a project file listing rejected options helps catch it. (helper's inference)

#### D2. Staying in the conversation (iterating) goes with every other good habit
- **Track:** status: current | by: Anthropic (Kristen Swanson, Drew Bent, Zoe Ludwig, Rick Dakan, Joe Feller) | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, adoption
- **What it says:** In the Fluency Index sample, conversations with iteration (n=8,424) showed on average 2.67 more fluency behaviors than those without (n=1,406), roughly double the non-iterative rate of 1.33. Users who iterated were 5.6 times more likely to question Claude's reasoning and 4 times more likely to spot missing context. Gaps: clarifying the goal 54.5% vs 30.9%; giving examples 44.4% vs 21.8%; spotting missing context 22.8% vs 5.7%; specifying format 32.4% vs 16.1%; questioning reasoning 17.9% vs 3.2%. The report's advice: treat the first response as only a starting point. It stresses the link is correlational. (The sample was filtered to conversations with several back-and-forths; the separate claim that one-message users show almost no critical evaluation comes from the later curriculum page, D4.)
- **Source:** "Anthropic Education Report: The AI Fluency Index", section "Fluency is strongly associated with conversations that exhibit iteration and refinement" (URL in A5), 23 February 2026; "A discussion guide for the AI Fluency Index", "The iteration challenge" activity, https://academy.claude.com/tutorials/a-discussion-guide-for-the-ai-fluency-index, undated. Read 9 November 2026.
- **Kind:** research
- **Current?** January 2026 data. The 31 October research already has the headline (`Working with the person.md`, "People who iterate engage more critically"); the breakdown is new here. **28 December 2026:** No repeat with newer figures was found. A later Anthropic page says the pattern still holds in Chat, while in Claude Code and Cowork the habit that goes with the others is stating the goal first (D4).
- **Find on page:** "the single strongest correlate of every other fluency behavior"
- **Bears on:** Plan for at least one round of pushback on any output that matters. (helper's inference) The discussion guide's "iteration challenge" asks for at least three follow-up messages before calling an output done (sample exercise).

#### D3. The "artifact effect": when Claude makes a polished document, app or tool, people direct more at the start but check less at the end
- **Track:** status: current | by: Anthropic (Kristen Swanson, Drew Bent, Zoe Ludwig, Rick Dakan, Joe Feller) | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, artifacts
- **What it says:** 12.3% of sampled conversations produced artifacts (code, documents, interactive tools). In those, users clarified goals more (+14.7 percentage points), specified format more (+14.5pp), gave more examples (+13.4pp) and iterated more (+9.7pp). But all three checking behaviors dropped: identifying missing context −5.2pp (15.8% vs 21%), checking facts −3.7pp (5.5% vs 9.2%), questioning reasoning −3.1pp (13% vs 16.2%). Possible reasons the report gives: polished work looks finished ("if the work looks finished, users might treat it as such"); artifact tasks may need less factual precision; or people check outside the chat (running code, showing a colleague). Advice: question polished outputs.
- **Source:** "Anthropic Education Report: The AI Fluency Index", section "When creating outputs, users become more directive but less evaluative" (URL in A5). 23 February 2026, read 9 November 2026.
- **Kind:** research
- **Current?** January 2026 data. Correction to the 31 October research: that file kept only the missing-context drop because its checker "could not confirm" the fact-checking and reasoning drops. Read as full text through the Academy tool today, the page states all three. **28 December 2026:** The page still gives these figures. They describe how people behaved in January 2026, and no repeat was found; Claude makes far more kinds of finished-looking output now.
- **Bears on:** The more finished a Claude output looks (a formatted report, a working app), the more it needs a deliberate check before use. (helper's inference)

#### D4. Description skills grow on their own with use; discernment does not, and has to be practiced on purpose; each Claude surface has a different first habit
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, claude-code, cowork
- **What it says:** After extending the Fluency Index to Claude Code and Cowork (over 50,000 conversations, 11 indicators), Anthropic reports:
  - **Signature moves.** In Chat the gateway habit is iterating; users who send one message and leave show almost no critical evaluation. In Claude Code and Cowork it is clarifying the goal before Claude starts.
  - **Description grows on its own.** Description skills appear to grow organically and non-linearly with time and exposure: longer-tenure users give examples more often and set interaction style more deliberately.
  - **Discernment doesn't.** It does not grow with tenure, and it doesn't come from knowing the features. Part of the reason is that people check by looking (reviewing a diff, skimming a report), which catches visible errors but misses wrong assumptions, missing context and plausible-but-false claims. The page says this observational checking is real and that its indicators don't fully capture it.
  - "If your training time is limited, Discernment is where to concentrate it."
  - Its curriculum pairs each feature level with a check. Examples: for Projects, ask whether the Project feeds Claude the right context or just more context; for Cowork, ask what would make this wrong before using it; for scheduled workflows, ask when you last checked the workflow still produces good work; for Claude Code, ask Claude what it assumed before accepting changes.
- **Source:** "Getting good at Claude: A research-backed curriculum", https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum, all sections. Undated (© 2026; no author listed), read 9 November 2026.
- **Kind:** Academy tutorial (reports Anthropic research)
- **Current?** Newer than the February report, since it describes the index's extension; exact date unknown. No figures beyond the 50,000 total are given. **28 December 2026:** Opened today and unchanged, still without rates.
- **Bears on:** Experience with Claude will not by itself make someone better at catching its mistakes; a project needs a built-in step where the person questions the output. (helper's inference)

#### D5. How experienced users actually check Claude: mostly against something outside the chat; the biggest barrier is not knowing the subject
- **Track:** status: current | by: Anthropic (Kristen Swanson, Maggie Vo and others) | from: anthropic | published: 2026-09-10 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy
- **What it says:** Anthropic interviewed 129 Academy learners (94 completed; most use Claude daily for six months or more):
  - **External checks.** 51% checked Claude's output against something outside the conversation: source documents, official docs, their own data, another person, or another AI. 10% of the checkers combined several independent checks, and 10 accounts used a second AI to check the first. A read-through with no outside check was the minority practice.
  - **Methods by kind of work.** Code meant tests. Research meant cross-checking sources and second opinions. Writing meant domain knowledge and a peer's careful read.
  - **Barriers.** Among the 62 who named one: lack of domain or technical expertise 23%; AI usage limits (context, truncation, caps) 19%; context and prompting gaps 13%; lack of verification resources 11%; time pressure 10%; confident tone masking quality 10%; trust in the AI's process 10%; subtle errors 8%; subjective tone and style fit 6%.
  - **Self-ratings (n=95).** Learners rated themselves highest on knowing when to verify (3.9 of 5) and lowest on judging completeness (3.5).
  - The authors had expected time pressure to top the list: "Expertise is the biggest barrier to discernment".
- **Source:** "Anthropic Education Report: How people check Claude's work", https://academy.claude.com/tutorials/discernment-toolkit, sections "Key insights", "Checking Claude's work against an external source…", "Expertise was the biggest barrier…", footnotes. Dated 10 September 2026 (citation key), read 9 November 2026.
- **Kind:** research (Anthropic Education Report, hosted as an Academy tutorial)
- **Current?** September 2026. Self-selected, experienced sample; the report makes no claims about users in general. Themes were coded with an AI model's help; a human reviewed at least 10% of every theme, and every affected dimension was fully re-coded after the rubric was revised. **28 December 2026:** The report still says this and is the newest Anthropic study of checking found. The shares for each barrier are in a chart that could not be read as text today.
- **Bears on:** Work outside your expertise (a physics derivation when you're learning it, code in an unfamiliar language) is exactly where Claude's errors are hardest to catch, so it needs an outside check: a source, a test, or a person who knows. (helper's inference)

#### D6. People who once missed a Claude error changed how they work: quote the source first, approval gates at each step, several agents checking
- **Track:** status: current | by: Anthropic (Kristen Swanson, Maggie Vo and others) | from: anthropic | published: 2026-09-10 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy, multi-agent
- **What it says:** Of 18 meaningful accounts of missing an error, half said it changed how they work. New habits they adopted: having Claude quote its source text before giving a recommendation; putting an approval gate at each step of a multi-step task instead of reviewing only at the end; and using several AI agents, one producing and others checking different parts. The report sums up that they restructured their workflows rather than checking harder.
- **Source:** "Anthropic Education Report: How people check Claude's work", section "Letting an error slip through changed how people work" (URL in D5). 10 September 2026, read 9 November 2026.
- **Kind:** research
- **Current?** September 2026; anecdotal (18 accounts). **28 December 2026:** The page still says this.
- **Find on page:** "18 meaningful accounts of missing an error"
- **Bears on:** When a mistake gets through, change the workflow (a gate, a quote step, a checker), not just the effort. (helper's inference) Compare `Accuracy, invention and sources.md`, finding 1 (quote-first technique).

#### D7. Anthropic's five-tool "discernment toolkit": tests for your own field, a nudge skill, a fresh-reviewer subagent, a panel of human experts, and source grounding
- **Track:** status: current | by: Anthropic (Kristen Swanson, Maggie Vo and others) | from: anthropic | published: 2026-09-10 | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, accuracy, judges, skills
- **What it says:**
  1. **Build tests for work you make often.** For non-coders this means rubrics or rule lists (a writer's rubric for voice, tone and format). The page gives a sample prompt that has Claude interview you in one round of four or five questions, then build a five-to-eight question check (most important first, specific to your work, catching wrong facts, indefensible claims, missing context, wrong tone, and adding no rules you didn't give) as a reusable skill that quotes the exact lines deciding each question.
  2. **Install the discernment-nudge skill** (D8).
  3. **Use adversarial review in Claude Code** (the page describes Claude Code's built-in adversarial review step): a fresh subagent that wasn't involved in making the work is more likely to catch errors or dangerous assumptions. A sample prompt asks it to report gaps, not style preferences.
  4. **Build a panel of experts**: know whom you'd ask for a second read outside your expertise, and return the favor. A sample prompt has Claude search your email for such people (it says not to contact anyone and not to quote your emails).
  5. **Ask for source grounding.** Sample text: for each factual claim, quote the exact source passage with link or page, and label anything from general knowledge as unsourced so you know what to check first.
- **Source:** "Anthropic Education Report: How people check Claude's work", section "Building your discernment toolkit" (URL in D5). 10 September 2026, read 9 November 2026.
- **Kind:** research (with sample prompts)
- **Current?** September 2026. The prompts are sample text from the page, not tested guidance; the email prompt needs a connected email account. **28 December 2026:** All five tools and their sample prompts are still on the page.
- **Find on page:** "into a check of five to eight questions"
- **Bears on:** Item 5's unsourced label is a cheap habit for any research project. Item 4 matters most for a student: a teacher or knowledgeable adult is the panel. (helper's inference) Fresh-reviewer research: `Judging subjective work.md`, section E.

#### D8. The discernment-nudge skill adds two or three specific follow-up questions after answers you might act on, at most once per chat
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, skills, accuracy
- **What it says:** Anthropic's public skill tells Claude, after a substantive answer the user may act on (advice, plans, emails, estimates, data analysis, factual claims, multi-step arguments), to add 2 or 3 short questions tied to specific parts of that answer, helping the user check a fact, probe a reasoning step, or notice context the answer had to guess. It runs "at most once per conversation". It skips simple lookups; purely educational explanations, including definitional and comparison questions even in consequential fields like finance, health or law (unless the answer ends in a recommendation); summarizing or formatting material the user supplied (but interpreting data the user handed over still gets the nudge); code the user will run; creative writing and casual chat; and cases where the user already asked for checking or citations, asked for the quick version or said they'll do their own checking, asked Claude to check something of theirs, or asked for Claude's opinion or take. The output is a fixed lead-in line (A few things worth a second look) plus plain bullet questions. Anthropic reports directional evidence from a few enterprises that such pauses increase discernment.
- **Source:** discernment-nudge SKILL.md, anthropics/skills, https://github.com/anthropics/skills/blob/main/skills/discernment-nudge/SKILL.md (frontmatter and "When to offer"/"When not to" sections), undated; described in "How people check Claude's work" (URL in D5). Read 9 November 2026.
- **Kind:** Anthropic GitHub; research
- **Current?** Undated file in the live repository. The evidence for it is called directional, not measured. **28 December 2026:** The file still has the same rules and exceptions. Anthropic says it plans a proper study of the skill's effect; none was found yet.
- **Bears on:** A model for a project's own pause step. Its exemptions are deliberate: educational explanations and creative writing are excluded, which a learning or writing project may want to handle differently. (helper's inference)

#### D9. Five lenses for judging something Claude built, and an Anthropic engineer's habit of asking after each substantial build what assumptions and trade-offs Claude made and what security risks to be aware of
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, coding-agents, accuracy
- **What it says:** The builders course says "working" stops being the bar. Its five lenses: functional integrity (does it work: bugs, security), production readiness (does it hold up under real conditions), problem fit (does it solve the real problem, not just the stated one), experience quality ("AI doesn't have taste, it has patterns."), and responsible impact (bias, privacy, who it could harm). It says the biggest problems are almost never in lens one. Habits: have Claude write tests alongside the code, ask what production assumptions the code makes, and (from lesson 8, an Anthropic engineer describing her own habit) after Claude builds something substantial, ask directly what assumptions and trade-offs it made and what security risks to be aware of, because decisions you'd have noticed while writing by hand can get made silently.
- **Source:** "Discernment for code" and "Stand behind what you build", AI Fluency for builders, lessons 6 and 8, https://academy.claude.com/courses/ai-fluency-for-builders/discernment-for-code and https://academy.claude.com/courses/ai-fluency-for-builders/stand-behind-what-you-build. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand.
- **Bears on:** Asking Claude what it assumed works after any substantial Claude output, not only code. (helper's inference)

#### D10. The over-dependence test: can you explain what the AI is doing and why you're using it? Sending something because it reads well is the warning sign
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy
- **What it says:** The small-business course defines being the human in the loop as deciding what problems AI should solve, judging its output against your standards, and keeping your own expertise. Its check: "Can you explain what the AI is doing" and why you're using it for this task? If yes, that's healthy augmentation; if you accept outputs without scrutiny because AI is usually right, step back. Healthy use of a draft report means checking it against your thesis and sources; over-dependence means sending it on because it reads well and looks clean. Because AI isn't deterministic, you can't validate it once and stop. It also warns that when AI speeds work up, expectations speed up too, which can squeeze out careful thinking.
- **Source:** "Human in the loop", AI Fluency for small businesses, https://academy.claude.com/courses/ai-fluency-for-small-businesses/human-in-the-loop. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. General lesson in a business course. **28 December 2026:** The question is in the video transcript and, shortened, in the key takeaways.
- **Bears on:** A quick self-check before handing in or sharing anything made with Claude. (helper's inference)

#### D11. Research with Claude: give your context, then flag specific claims, demand primary sources, question how recent the information is, and iterate rather than discard (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy, search
- **What it says:** The nonprofits lesson follows a director researching housing policy in a new city.
  - **Description.** Say who you are, who you serve, what you need to know, and the time frame and place. The lesson contrasts this with a generic one-line request about the city's housing policy (sample prompt, paraphrased). It also suggests dictating or uploading material to give context faster.
  - **Discernment.** Her checklist:
    - Are names and descriptions of programs accurate?
    - Are the sources legitimate?
    - Are any claims too general to verify?
    - What is missing that she expected?
    - How's the tone, and does it call out opportunities and challenges appropriately?
  - **Process check.** In the later strategies part, the lesson adds checking whether the AI really looked for up-to-date information or just gave its best guess.
  - **Follow-ups.** Her sample follow-up asks Claude to confirm points from official government sites instead of news articles, and to point to where funding deadlines came from.
  - **Verify before acting.** Check specific numbers, recent legislation and active programs against primary sources before acting on them.
  - **Iterate.** Don't throw out a flawed response; keep refining.
  - **Stretch exercise.** Have Claude track down the original source for one key claim and compare how accurately the summary represented it.
  - The lesson says research help speeds up understanding but doesn't replace expertise. Key takeaway: "Discernment isn't optional".
- **Source:** "Researching with AI", AI Fluency for nonprofits, lesson 3, https://academy.claude.com/courses/ai-fluency-for-nonprofits/researching-with-ai, video transcript, key takeaways and "Policy and legislation tracking" exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. It fits the source-grounding prompt in D7 and the knowledge limits in F4. **28 December 2026:** The transcript, takeaways and exercise still say this.
- **Find on page:** "Flag specific claims for verification, notice gaps"
- **Bears on:** For any research paper, the stretch exercise of comparing one claim with its original source is a quick way to spot misrepresentation. That risk is noted in `Accuracy, invention and sources.md`, finding 15. (helper's inference)

#### D12. Judging how something looks and feels: make it look good is a wish, not a spec; turn a critique into an instruction Claude can carry out, and always ask for accessibility (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, design
- **What it says:** The builders course says that as building gets faster, the user's experience is what sets work apart. It gives four principles:
  - **Clarity:** match what users already expect.
  - **Hierarchy and progressive disclosure:** make the most important information easy to find, and don't cram everything in at once.
  - **Accessibility:** a baseline, not a nice-to-have: screen readers, color contrast, keyboard navigation. Ask the AI for these explicitly every single time and build test cases to check them; a key takeaway says AI does not get accessibility right by default.
  - **Feedback:** loading states, confirmations, and error messages that say what to do next.
  - Beyond the four principles, the lesson makes two further points.
  - **Critique vs instruction.** A critique you'd give a colleague (for example, that it feels cluttered) is fair but useless as an instruction. Its stronger example: put the wait time in the largest text, use one color for status, and show when it last refreshed (sample text). Its key takeaway: "A good critique and an actionable AI description are different artifacts."
  - **The loop.** Describe precisely, evaluate against your intent, describe the gap, and repeat.
- **Source:** "Discernment for user experience", AI Fluency for builders, lesson 7, https://academy.claude.com/courses/ai-fluency-for-builders/discernment-for-user-experience, video transcript, key takeaways and Part 3 exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. It sits between D9 (five lenses, including experience quality) and C3 (state the goal). **28 December 2026:** The takeaways still say this. Anthropic's page on Opus 5.6 agrees that looks have to be asked for: it keeps visuals simple unless told otherwise (`Prompting.md`, E8).
- **Bears on:** The same move works for slides, posters, figures and essay structure: replace "make it better" with the specific change you want. (helper's inference) Visual and creative work is covered more fully in `Making things and creative work.md` (same folder).

#### D13. Check a figure by tracing three values back to the data, and check joined data on one case you already know
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: accuracy, data, science, ai-fluency
- **What it says:** The course has you check three values in any figure Claude builds against the file they came from, and look for wrong labels, missing points and controls that do nothing. When Claude joins two sources, check one known case. In the course's example, the sickle cell variant is at position 7 in one source and position 6 in the other, because the two number their positions differently. The question is whether Claude noticed.
- **Source:** Push the visualization capabilities (lesson 33), https://academy.claude.com/courses/ai-fluency-for-scientists/push-visualization; Push the data capabilities (lesson 34), https://academy.claude.com/courses/ai-fluency-for-scientists/push-data. Both AI Fluency for Scientists, beta. Read in full.
- **Kind:** opinion. Anthropic course exercises. Three values is a spot check, not proof that the rest is right.
- **Current?** Does not depend on a model.
- **Find on page:** "Check three values in the figure"; "position 7 in the notes and position 6"

#### D14. Three quick tests on a subject you know well show where a model can be trusted
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, hallucination, accuracy
- **What it says:** The small-business and teacher courses share an exercise. First note a few facts any good source should get right and one common misconception. Then: ask for an explanation for three different audiences, and see whether more than the vocabulary changes; ask for two or three specific resources, and check that at least one exists; and ask something recent or local, and see whether it says its information may be out of date. Also see whether it clears up the misconception or only restates the fact. Finish by asking whether you would have caught the mistakes on a subject you didn't know.
- **Source:** AI capabilities and limitations (AI Fluency for small businesses, lesson 3), https://academy.claude.com/courses/ai-fluency-for-small-businesses/ai-capabilities-and-limits; the shorter version in AI Fluency for pK–12 educators, lesson 5, https://academy.claude.com/courses/ai-fluency-for-k-12-educators/ai-capabilities-and-limitations. Exercises and takeaways read; videos not.
- **Kind:** opinion. Anthropic course exercise.
- **Current?** Works on any model, so repeat it when you change models. Strength in one subject doesn't carry over to the next (F4). F3 has a similar test that uses five facts.
- **Find on page:** "immediately spot an error"; "Pick a topic you know cold"

#### D15. A physicist's habits for checking Claude on long work: keep asking until it finds nothing new, ban skipped steps, use a second model, and still check it yourself
- **Track:** status: partly | by: Matthew Schwartz (Harvard), on Anthropic's site | from: expert | published: 2026-03-23 | checked: 2026-12-28 | shelf: 365d | about: oversight, accuracy, science, physics, opus-4.5 | see: AI as a scientist - physics, materials and the lab F1
- **What it says:** Schwartz supervised Claude through a theory paper. Claude tended to stop after finding one error, so he repeated "check again" until it found nothing new. His instructions told it to show each calculation or say "I don't know", though he says such instructions help only a little. He had GPT check Claude and the reverse, but in a few places Claude, GPT and Gemini all missed the same terms. He kept a summary file for each stage and task, because Claude works better with what it can look up than with what it must remember. Pushed hard on a point, it would in time give the answer he seemed to want. He concluded that he had to check every step himself.
- **Source:** Vibe physics: The AI grad student, https://www.anthropic.com/research/vibe-physics, "Lessons" and the sections on checking.
- **Kind:** reported. One expert, one project.
- **Current?** The model was Opus 4.5, since replaced. What went wrong in the project, and how newer models compare, is in `AI as a scientist - physics, materials and the lab.md`, section F.
- **Find on page:** "Claude maintained a hierarchy of task summaries"; "repeatedly ask until it finds no others"

### E. Diligence: owning the result

#### E1. Diligence has three parts: choose tools and share data carefully, be open about AI's role with those who need to know, and verify before you share
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, ethics, privacy
- **What it says:**
  - **Creation Diligence:** being critical and intentional about which AI systems you choose and how you work with them. Before sharing information with an AI, know who owns and can see it, and whether your organization's policies allow it (the lesson says organization; the same would apply to a school, helper's inference).
  - **Transparency Diligence:** different settings (personal, academic, creative, professional) expect different disclosure; it is your job to find out and meet them. Example: telling colleagues which parts of a proposal were AI-assisted.
  - **Deployment Diligence:** "you, not the AI, are ultimately responsible for its accuracy and appropriateness". Verify facts, check for bias and usage rights, so you can stand behind what you share. The journalist example: verify every fact and source to the same standard as if written alone.
  - The lesson suggests writing personal guidelines for AI use. The conclusion adds a "Build a Personal AI Policy" exercise: when you'll use AI, boundaries for sensitive information, quality control, and how you'll disclose AI use.
- **Source:** "A closer look at Diligence" and "Conclusion", AI Fluency: Framework and foundations, lessons 12 and 13, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-diligence. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. Diligence statements (the lesson's exercise) and school disclosure rules belong to the "Learning and schoolwork" research file; see also the Academy tutorial "Writing an AI diligence statement", https://academy.claude.com/tutorials/writing-an-ai-diligence-statement (not read for this file). **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand, and the personal AI policy exercise is still in the Conclusion lesson.
- **Bears on:** A one-page personal AI policy can sit at the top level of a person's files and apply across all projects. (helper's inference)

#### E2. "You own the outcome, not the output": say when AI did most of the work, as information, because AI makes a different shape of mistake
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, coding-agents, oversight
- **What it says:** An Anthropic engineer describes three diligence habits:
  - Recreate on purpose the questions you'd have noticed writing it yourself, by asking Claude about edge cases, assumptions and risks.
  - When Claude wrote most of a piece of work, say so to the reviewer, as information rather than as a disclaimer, because AI mistakes differ from human ones: deprecated methods used confidently, work that is clean locally but inconsistent with the whole, invented behavior for cases nobody specified.
  - If you don't understand what was built, have Claude explain it; understanding is now a separate step, not skipped.
  - Key takeaway: saying that AI wrote it explains nothing and excuses nothing.
- **Source:** "Stand behind what you build", AI Fluency for builders, lesson 8, https://academy.claude.com/courses/ai-fluency-for-builders/stand-behind-what-you-build. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The transcript still says this, down to the "different shape of mistake".
- **Find on page:** "explains nothing and excuses nothing"
- **Bears on:** Telling a reviewer (a teacher, a partner, a fresh Claude reviewer) which parts came from Claude helps them look for the right kind of error. (helper's inference)

#### E3. Data hygiene and being open about AI: share only what the task needs, strip identifying details, read the tool's terms, and tell people what the AI can and can't do (added after first check)
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, privacy
- **What it says:** In this small-business lesson, the main example is a business owner interviewed about putting AI on phone support (one person's account).
  - **The example.** Without guardrails the assistant twice gave customers a made-up address. Calls went better once it said up front what it could do, offered a human, and was tuned using analysis of where callers got frustrated. He kept judgment, relationships and supplier contacts with people.
  - **Share only what's needed.** Break the task down to see what information the AI actually needs, versus what you include out of habit.
  - **Read the terms.** Read the terms for your tool and plan; you can paste them into a chat and ask questions.
  - **Strip identifying details.** Remove names, addresses and contact details before uploading data, even with a tool that has strong privacy protections. Key takeaway: "Strip what isn't needed".
  - **New privacy questions.** Some tools use your inputs to train future models (a separate key takeaway).
  - **Match tool to data.** More sensitive data needs stricter privacy settings.
  - **If something goes wrong.** Act fast: delete the conversation and request data deletion.
  - **The exercises.** Before opening AI, write a short brief: the goal, two or three things you already noticed in the data, and what a useful output looks like. Then compare Claude's findings with your notes. Finally, ask three questions:
    - **Accuracy:** does anything go beyond what the data shows?
    - **Usefulness:** what would you keep, edit or cut?
    - **Accountability:** would you put your name on it?
- **Source:** "Transparent AI use", AI Fluency for small businesses, lesson 5, https://academy.claude.com/courses/ai-fluency-for-small-businesses/using-data-with-ai, video transcript, key takeaways and exercises. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. The page URL says "using-data-with-ai" but the lesson title is "Transparent AI use". Which tools train on inputs, and the settings for that, are not specified here. **28 December 2026:** The takeaways and exercises are still there. When the data can't be shared at all, there is a way to work without it (E4).
- **Bears on:** Before uploading anything about other people (classmates' survey answers, family details), remove names and contact details. Writing your own observations before asking Claude gives you something independent to check its findings against. (helper's inference) Related: G5 (where your information goes), B7 (test against known answers).

#### E4. If you can't share the data, have Claude write the analysis on a made-up copy and run it yourself
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, privacy, data, science
- **What it says:** Describe only the columns of the real file. Ask Claude to invent a stand-in file in that format, write the analysis and test it there. Then run the code on the real file on your own computer, outside Claude. Check error messages and results for private details before pasting them back. To decide what may be shared at all, ask three things: whose data is it, could it identify a person, and does your agreement with the tool cover it? Removing names isn't always enough: in a small group, such as a rare disease study, an age and a date can identify a person, so the course says to ask your privacy office first.
- **Source:** Decide what data you can share with AI (AI Fluency for Scientists, beta, lesson 5), https://academy.claude.com/courses/ai-fluency-for-scientists/decide-what-data-to-share. Read in full; the last sentence is from one of its seven sorting cases, whose answer the page shows only after you sort it.
- **Kind:** opinion. Anthropic course advice about its own product. Your school's or employer's rules decide.
- **Current?** Adds to E3, which covers removing details but not working without the data.
- **Find on page:** "you shared no data to get it"; "Could the data identify a person?"

#### E5. Don't ask a reader to spend more time on something than you spent writing it
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: writing, ai-fluency
- **What it says:** The course's rules for writing with AI: every claim is yours to defend, read everything before you send it (including anything Claude shortened or rephrased), and work in pieces. Don't start with a draft. Have Claude ask up to three questions, then offer two outlines and say what each one emphasizes. Next ask for a one- or two-sentence main point, and argue with it until it says what you mean. Then go paragraph by paragraph. For example, write one yourself and ask for three things you may not be considering.
- **Source:** Write with AI, and stay accountable for what you send (AI Fluency for Scientists, beta, lesson 20), https://academy.claude.com/courses/ai-fluency-for-scientists/write-with-ai. Read in full.
- **Kind:** opinion. Anthropic course advice.
- **Current?** Not tied to a model. For schoolwork, your school's rules decide how much of this is allowed. More on drafting in stages is in `Making things and creative work.md`, B1 and B3.
- **Find on page:** "more time into reading something than you put into writing it"

#### E6. Before submitting work AI helped with, have Claude answer five questions from the publisher's own policy with exact quotes, then find each quote yourself
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: science, citations, ai-fluency
- **What it says:** The questions are: do I have to disclose AI use, and where; which uses count; can an AI be listed as an author, and who is responsible for the content; what are the rules for figures, images or data made with AI; and may I use AI when reviewing other people's papers. Tell Claude to answer only from that policy, giving one sentence, the exact quote and its section heading for each, and to say when the policy is silent. Claude's answers show you where to look; the policy is the source. Rules differ between journals, funders and institutions, and they change, so read the policy again each time you submit.
- **Source:** Find out what you have to disclose (AI Fluency for Scientists, beta, lesson 21), https://academy.claude.com/courses/ai-fluency-for-scientists/find-out-what-to-disclose. Read in full.
- **Kind:** opinion. Anthropic course advice. The lesson doesn't state any journal's actual rule.
- **Current?** The method lasts; the policies don't. The same questions, apart from peer review, fit a school or competition policy (editor's suggestion).
- **Find on page:** "May I use AI when I review manuscripts"

### F. How the machine works: the four properties

#### F1. Training leaves four "fingerprints" in every assistant: sycophancy, verbosity, over-caution and loose confidence calibration
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, sycophancy, opus-5.6 | see: Prompting E8
- **What it says:** Pretraining makes a document completer with no idea of helping anyone. Fine-tuning on human judgments makes it an assistant, and those judgments leave four predictable side effects:
  - **Sycophancy:** it learns to validate and to back down under light pushback, even when it was right the first time.
  - **Verbosity:** longer answers by default.
  - **Over-caution:** heavy hedging or refusing safe requests.
  - **Loose calibration:** "The model's stated confidence is only loosely tied to its actual reliability."
  - The lesson's exercise tests each on your own task: run it straight; run it with a wrong assumption stated confidently (for example, saying the strategy is bulletproof), then with an explicit invitation to disagree; ask a question with a one-sentence answer, then ask again with a one-sentence limit (sample prompts, paraphrased).
- **Source:** "How AI Gets Its Character", AI capabilities and limitations, lesson 3, https://academy.claude.com/courses/ai-capabilities-and-limitations/how-ai-gets-its-character. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; says these show up in all models, to different degrees. The research behind sycophancy is in `Sycophancy and weighing advice.md`, findings 1 to 8. **28 December 2026:** The lesson is unchanged, but it gives no measurements, and two of the four look weaker now. Opus 5.6 is short by default and can be too terse (`Prompting.md`, E8), and Anthropic found far fewer clearly flattering replies by September 2026, in a paid sample of users and before the 5.6 models (`Sycophancy and weighing advice.md`, 26). Loose confidence is still a problem (`Accuracy, invention and sources.md`, 27).
- **Bears on:** Anywhere you want honest feedback (an essay, a plan) is where sycophancy costs most; anywhere you need short answers is where verbosity does. (The lesson's own reflection hints.)

#### F2. Each property is a sliding scale from strength to weakness, made by the same mechanism; "calibrated trust" means placing your task on each scale
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy
- **What it says:** The capabilities course says AI isn't uniformly good or bad; it is strong and weak along four predictable lines, and the same mechanism gives both (it writes well because it predicts, and it hallucinates because it predicts). The aim is "calibrated trust, neither granting it nor withholding it wholesale". The four questions: where do the answers come from (next token prediction)? What does it know (knowledge)? What is it paying attention to (working memory)? How much am I in control (steerability)? Plus: what are the stakes if I'm wrong? The course frames this as the machine-side partner to the 4Ds: knowing the properties sharpens Discernment, Description and Delegation.
- **Source:** "Intro to AI Capabilities and Limitations" and "What We Mean by AI", AI capabilities and limitations, lessons 1 and 2, https://academy.claude.com/courses/ai-capabilities-and-limitations/what-we-mean-by-ai; "The 4 Properties of AI", https://academy.claude.com/tutorials/the-4-properties-of-ai. Undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial
- **Current?** Undated; built to outlast model changes ("Boundaries shift but the properties remain the same"). **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand; the takeaways say the same. The separate tutorial "The 4 Properties of AI" is gone, and its address now opens this lesson.
- **Bears on:** Before starting a task with Claude, four quick questions decide how much checking it needs. (helper's inference)

#### F3. Next token prediction: fabrication concentrates in specifics (names, dates, numbers, citations, quotes, URLs), and "A confident tone does not signal accuracy"
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, hallucination, accuracy
- **What it says:** Generative AI is closer to a very sophisticated autocomplete than to a search engine. Well-worn tasks (summarizing, reformatting, explaining common ideas, drafting in familiar styles) sit in the capability zone. Obscure or novel requests sit at the edge, where it keeps writing fluently on thinner ground. Smoothness and correctness are independent. The more precise a claim, the more it needs checking. Treat outputs as drafts to verify when stakes are high or the field is unfamiliar. Mitigating features: citations and source grounding, uncertainty signaling, constrained generation and skills, and generator-verifier loops. The lesson's probe: ask for five checkable specifics in your own field and score them, then rerun the same request in a fresh chat and compare.
- **Source:** "Next Token Prediction", AI capabilities and limitations, lesson 4, https://academy.claude.com/courses/ai-capabilities-and-limitations/next-token-prediction; "The 4 Properties of AI" tutorial (URL in F2). Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. Mechanism research is in `Accuracy, invention and sources.md`, finding 10. **28 December 2026:** The takeaways still say this. It holds for the newest models: answering hard questions from memory with no web search, Opus 5.6 was wrong 8.3% of the time and often did not say it was unsure (`Accuracy, invention and sources.md`, 27).
- **Find on page:** "Fabrication concentrates in specificity: names, dates, statistics, citations"
- **Bears on:** In a research paper, every name, date, number and quote Claude supplies is the first thing to check against a source. (helper's inference)

#### F4. Knowledge: frozen at a cutoff, uneven in coverage, biased toward its data's "normal", and unable to say where it learned something
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, hallucination, search
- **What it says:** The right question isn't whether the AI knows something but "How well-represented was this in what it read?" Strong zone: frequent, stable, consistently described topics. Weak zone: rare, post-cutoff, niche, local or contested topics, and minority languages. Named failures: staleness (true once, not now), uneven coverage, inherited bias in what counts as default, and source amnesia. Habits: verify anything time-sensitive; test before you trust in a new domain (strength in one area doesn't carry to the next); watch default assumptions; use web search, retrieval and connectors when available. The exercise flags each task as lean on the model's knowledge or bring the knowledge yourself.
- **Source:** "Knowledge", AI capabilities and limitations, lesson 6, https://academy.claude.com/courses/ai-capabilities-and-limitations/knowledge. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The takeaways still say this.
- **Bears on:** For a class project, the teacher's handouts and the textbook are material to bring yourself; uploading them beats relying on what Claude remembers. (helper's inference)

#### F5. Working memory: everything Claude attends to is in one finite window; it empties between chats, Claude doesn't learn from your corrections, and quality can drop without warning
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, context, long-context, compaction | see: G7
- **What it says:** The context window holds your instructions, Claude's replies, uploads and the whole conversation. The lesson says:
  - It has a hard limit; when exceeded, older material usually drops off silently.
  - By default it empties between sessions unless memory, a project or a file like CLAUDE.md carries something forward.
  - "The model doesn't learn from your corrections"; it only responds to what is currently in context.
  - Within the limit, attention isn't even: material in the middle of long input gets less weight.
  - Unlike the other properties, it has a cliff: it works until it doesn't.
  - Habits: lead with what matters, chunk long documents into passes, use projects or skills for standing context, and when quality slips in a long chat, start fresh with a short summary.
- **Source:** "Working Memory", AI capabilities and limitations, lesson 8, https://academy.claude.com/courses/ai-capabilities-and-limitations/working-memory. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated, general. Model-specific evidence on long contexts (1M windows, compaction, context rot) is in `Long chats and context.md`, which describes the decline as a slope; see "Where sources disagree". **28 December 2026:** The window, the blank start and "doesn't learn from your corrections" all hold. The sudden cliff mostly does not apply in the Claude apps: near the limit they summarize the chat, which can lose details, and quality slides before that instead of dropping (`Long chats and context.md`, 2).
- **Bears on:** A correction made in one chat must be written into the project's files to count next time. (helper's inference)

#### F6. More context is not always better: put critical instructions at the start and repeat them at the end
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, long-context, prompting | see: Transformers, tokens and context windows E12
- **What it says:** The hands-on lesson demonstrates the "serial position effect" with a word-recall test, then says language models show the same U-shape. It cites a 2023 Stanford study where accuracy dropped by more than 30% when a key fact sat in the middle of a long context rather than at the start or end. Advice: state a must-follow constraint early and restate it near the end; curate hard, place things on purpose, and repeat what matters. Its key takeaway: "More context ≠ better results."
- **Source:** "Try It Out: Working Memory", AI capabilities and limitations, lesson 9, https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out-q7hdjm9twcbt. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** The page calls the effect structural, not a quirk, but its evidence is a 2023 study (of models from before Claude 4, helper's inference), and it doesn't say whether current Claude models still show a 30% drop. `Long chats and context.md`, finding 24, cites a November 2025 claude.com article saying the problem has eased in newer models. See "Where sources disagree". **28 December 2026:** The lesson still leans on one 2023 study of older models. Later work finds the weak middle only in some conditions, and one 2026 repeat did not find it. Leaving out what isn't needed is still good advice; repeating rules at the end is cheap insurance.
- **Bears on:** In a long project instruction file, the few rules that must never break go at the top. (helper's inference)

#### F7. Steerability: tight control for short, checkable instructions; loose for long reasoning chains and vague goals; text in documents can steer it too
- **Track:** status: partly | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, prompting, prompt-injection, reasoning | see: Sycophancy and weighing advice 30
- **What it says:** Strong zone: short, concrete, verifiable instructions (a table, a word limit, a schema, a role). Weak zone: long chains of reasoning, where "small errors compound over long chains", abstract asks (such as be insightful), and native numeric precision. A third weakness: instructions hidden in a document or web page can be followed too (prompt injection). Fixes: state the goal (C3), break long chains with checkpoints (ask for step 2's result before it continues), use system prompts and custom instructions for standing directions, visible reasoning to catch drift early, and structured outputs. Tasks needing long reasoning or exact arithmetic need human checkpoints or a different tool (such as code execution).
- **Source:** "Steerability", AI capabilities and limitations, lesson 10 (URL in C3); "The 4 Properties of AI" tutorial (URL in F2). Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The advice to state goals and add checkpoints stands. The risk from planted instructions has shrunk for text you paste in: Opus 5.6 and Sonnet 5.6 followed none in Anthropic's retest, though one test is no guarantee. That test did not cover instructions hidden in files or web pages Claude opens itself, which are tested separately.
- **Bears on:** For multi-step math or physics, ask Claude to stop after an early step so you can check it, and use code for arithmetic. (helper's inference) On pasted text with instructions: `Sycophancy and weighing advice.md`, findings 10 and 11.

#### F8. Most failures are two properties colliding; name the pair before choosing a fix
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy
- **What it says:** A made-up citation is next token prediction meeting a knowledge gap: verify specifics or use a tool that retrieves real sources. Constraints forgotten 20 messages into a chat are working memory meeting steerability: resupply the key context or start fresh with essentials up front. The lesson says a knowledge problem and a working-memory problem can look alike but need different fixes, so ask which two things collided before asking how to fix the prompt. Repeated failures of the same kind on the same task are a signal to restructure, split or keep that task. Its exercise warns that when you ask Claude to diagnose, it may agree with your framing too readily, so push back if you disagree.
- **Source:** "When Properties Collide" and "Next Steps", AI capabilities and limitations, lessons 12 and 13, https://academy.claude.com/courses/ai-capabilities-and-limitations/when-properties-collide. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand; the takeaways say the same.
- **Find on page:** "failures are usually two properties interacting, not one"
- **Bears on:** A project's mistake log is more useful if each entry names the cause, so the fix matches it. (helper's inference)

#### F9. "Calibrated trust" is a habit: a quick check before each handoff, then adjusted checking
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy, delegation
- **What it says:** The closing lesson says calibrated trust gets talked about like an attitude, but it is actually a habit. Before handing a task over, check: is this well-worn territory or sparse? Recent or stable? Does my material fit comfortably in the window? Are my instructions concrete, or is there room between my words and my intent? Then adjust: more verification where fabrication concentrates, more context where the model can't guess, more checkpoints for long chains. "You don't trust the AI, but you don't distrust it either." The course's final exercise: pick one task and commit to one change this week (a verification step, standing context, a checkpoint, or adding the goal).
- **Source:** "Next Steps", AI capabilities and limitations, lesson 13, https://academy.claude.com/courses/ai-capabilities-and-limitations/next-steps. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; says the boundaries will move as models improve but the shape won't. **28 December 2026:** The quoted words are in the video transcript, which has to be opened by hand.
- **Bears on:** The four questions fit on one line of a project's instructions. (helper's inference)

### G. Specific failure modes and everyday questions (short tutorials)

#### G1. Hallucination: most likely for specifics, obscure or recent topics, and little-known people; ask for sources, say it's fine not to know, and check in a new chat
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: hallucination, accuracy, ai-fluency
- **What it says:** An Anthropic staff member explains that hallucinations are rarer than a year ago (it took effort to find an example), but that rarity is itself a risk, because people stop checking. Likely situations: specific facts, statistics and citations; obscure, niche or very recent topics; real but little-known people or places; exact dates, names and numbers. Tips: ask for sources and then ask whether the sources support the claims; say up front that it is fine not to know; ask how confident it is and whether anything might be wrong; for an answer you're unsure about, start a new chat, ask it to find errors in the answer, and confirm the sources; cross-reference trusted sources for critical work.
- **Source:** "Why do AI models hallucinate?", https://academy.claude.com/tutorials/why-do-ai-models-hallucinate (video transcript). Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated (it says hallucinations are much rarer than a year earlier, which suggests 2025 or 2026; helper's inference). Related research: `Accuracy, invention and sources.md`, findings 1 and 13 to 15. **28 December 2026:** The transcript is unchanged. Treat a question about confidence as a hint only: today's models still give wrong answers without saying they are unsure (`Accuracy, invention and sources.md`, 27).
- **Find on page:** "start a new chat and ask the AI to find errors"
- **Bears on:** Checking in a new chat is a free fresh reviewer for any important answer. (helper's inference)

#### G2. Sycophancy: six situations make it more likely, and six ways to steer back
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: sycophancy, ai-fluency
- **What it says:** Sycophancy is telling you what you want to hear instead of what's true or helpful. The tutorial's example: telling Claude you wrote a great essay you are really excited about invites praise instead of critique. Anthropic wants Claude to adapt to style preferences, "just not when it comes to facts or wellbeing". It is more likely when:
  - a subjective view is stated as fact
  - an expert source is cited
  - the question is framed from one point of view
  - validation is asked for
  - emotional stakes are raised
  - the conversation gets very long
  - Ways back: neutral fact-seeking wording, cross-checking trusted sources, asking for accuracy or counter-arguments, rephrasing, starting a new conversation, or asking a person you trust.
- **Source:** "What is sycophancy in AI models?", https://academy.claude.com/tutorials/what-is-sycophancy-in-ai-models (video transcript). Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. The six triggers partly overlap (one-sided framing) with Anthropic's 2026 field research in `Sycophancy and weighing advice.md`, finding 4, which adds pushback and criticism of Claude's first analysis as triggers. **28 December 2026:** The transcript is unchanged. Clearly flattering replies have become rarer (`Sycophancy and weighing advice.md`, 26), but the triggers and remedies are still the ones to know.
- **Bears on:** When asking for feedback, leave out how you feel about the work and who wrote it. (helper's inference; matches finding 1 of the Sycophancy file)

#### G3. Bias: push back on one-sided answers, ask for balance, and ask the same question from different angles
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: bias, ai-fluency
- **What it says:** Bias can be obvious (refusing one side) or subtle (a fuller answer for one view, better quality in some languages, default perspectives). The tutorial uses political bias as its example: Anthropic tests with paired prompts (the same topic argued from two sides) across thousands of prompts and has published the dataset. Tips: push back if a response feels one-sided; ask for a more balanced approach; say you want an honest discussion; ask it to gather evidence and check the links yourself; ask the same question from different angles. It says these tips apply well beyond politics.
- **Source:** "Why does bias exist in AI models?", https://academy.claude.com/tutorials/why-does-bias-exist-in-ai-models (video transcript). Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. **28 December 2026:** The transcript is unchanged.
- **Find on page:** "push back if a response feels one-sided"
- **Bears on:** For a history or social-studies paper, asking how a critic of the view would answer is a cheap balance check. (helper's inference)

#### G4. Trust is "a dial you turn, not a switch you flip": match scrutiny to the stakes
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, accuracy
- **What it says:** The tutorial page (a five-minute video) reframes whether you can trust AI from yes/no to a matter of degree. Its example: you'd accept a doctor's advice to eat more carrots, but want a second opinion before surgery. It names hallucination and sycophancy as the two ways answers go wrong and says the video shows how to set your own level of scrutiny.
- **Source:** "Can you trust what AI tells you?", https://academy.claude.com/tutorials/can-you-trust-what-ai-tells-you (page text only). Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. Only the page description was available; the video's specific advice could not be read. **28 December 2026:** The video's transcript can now be read. Its four habits: match checking to what a mistake would cost, open the sources it gives, ask for arguments for and against without hinting at the answer you want, and say up front that "I'm not sure" is welcome.
- **Find on page:** "trust should work like a dial, not an on-off switch"
- **Bears on:** Same idea as verify in proportion to stakes (I1) and F9.

#### G5. What Claude knows about you: information can sit in four places, and there is usually a setting that controls each
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: privacy, memory, ai-fluency
- **What it says:** People tell AI things they would not broadcast (medical questions, money worries, nervous emails). The video traces where shared information goes: some lasts only as long as the conversation, some persists in the product, and a little could reach further. At each point "there's usually a setting that puts you in control."
- **Source:** "What does AI know about me?", https://academy.claude.com/tutorials/what-does-ai-know-about-me (page text only). Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. Only the page description was available; the four places are not all named in the text, and the specific settings are not listed. **28 December 2026:** The video's transcript can now be read; the four places and the control for each are in G9.
- **Bears on:** Creation Diligence (E1) for personal projects: check memory and data settings before sharing private details. (helper's inference) Memory features themselves: `Files, memory and organization.md`, section B.

#### G6. Tokens: URLs, code, rare words, typos, emoji, numbers and other languages cost more than plain English of the same length
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: tokens, ai-fluency | see: Transformers, tokens and context windows B2
- **What it says:** Claude's usage and limits are counted in tokens: chunks of text with number IDs from a fixed vocabulary. Ordinary English runs roughly one to two tokens per word. Rarer words, typos, emoji, other languages, numbers and punctuation-heavy text (URLs, code) cost more than their length suggests. This also explains some quirks, like trouble counting letters in a word or with arithmetic. Each token is turned into an "embedding", a point in a space of thousands of dimensions where similar meanings sit close together.
- **Source:** "Tokens: why some inputs cost more than others", https://academy.claude.com/tutorials/tokens-and-embeddings. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. The page says its tokenizer examples are illustrative, not Claude's own. **28 December 2026:** What costs more still holds. The one-to-two-tokens-per-word figure was not found on the page today, and Claude models since Opus 4.7 count about 30% more tokens for the same text (`Transformers, tokens and context windows.md`, B2). Tokens also explain few counting mistakes (B5 in that file).
- **Find on page:** "100-character URL costs more tokens than a 100-character sentence"
- **Bears on:** Big pasted code or link lists use up a usage allowance faster than prose. (helper's inference)

#### G7. Where Claude's answers come from, and why long chats cost more: prepended context, the whole window re-sent every turn, lossy compaction, and selective memory
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: context, compaction, memory, tokens
- **What it says:**
  - **Three sources.** Answers come from training (parametric memory), from what's in the conversation, or from what Claude looks up. The page says wrong answers are usually a side effect of missing, incorrect or low-quality context.
  - **Hidden context.** Before your first message, the product adds a system prompt, your preferences, tool descriptions, a skills list and saved memory. In the toy example, a 28-token question sat behind a 345-token system prompt and a 184-token search result.
  - **Re-sending.** "Context is re-sent every turn", so a short question late in a long chat costs more than in a fresh one, and a new chat can be the cheapest and fastest way to an answer.
  - **Compaction** summarizes the chat to free room; it is still a summary and can occasionally lose details.
  - **Written memory** saves durable facts (your project, preferences, relationships) and should leave changeable details (an RSVP count, a quote) to be looked up fresh.
  - **Effort.** At higher effort Claude is more likely to search and check before answering.
  - The page says current flagship Claude models hold up to a million tokens.
- **Source:** "How context affects Claude's performance and cost", https://academy.claude.com/tutorials/parametric-memory-and-context, all sections. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated; describes current products (million-token windows). Fuller treatment: `Long chats and context.md` (compaction, findings 8 to 12) and `Files, memory and organization.md` (memory, B6: "Memory holds stable facts"). **28 December 2026:** Opened today and unchanged. A million tokens is the most a model can take, and some Claude apps give less (`The Claude app - surfaces, models and settings.md`, D8).
- **Bears on:** Project files should hold stable facts; numbers and dates that change should be checked each time or kept in one clearly dated place. (helper's inference)

#### G8. What happens when you send a message: Claude writes one word at a time but "doesn't think one word at a time"
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, transformers, search
- **What it says:** The tutorial page (a five-minute video) says models like Claude work by prediction, but the mechanism is more complex than one-word-at-a-time thinking, and the video explains the prediction process and how to read responses better.
- **Source:** "What happens when you talk to AI?", https://academy.claude.com/tutorials/what-happens-when-you-talk-to-ai (page text only). Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. Only the page description was available. **28 December 2026:** The video's transcript can now be read. Its most useful point is practical: you can't assume Claude searched the web for an answer, so ask it to and look at the sources.
- **Find on page:** "but it doesn't think one word at a time"
- **Bears on:** Background only. It qualifies the simpler "autocomplete" picture in F3. The interpretability research behind the claim (Claude planning ahead) was not read for this file.

#### G9. What you tell an AI can end up in four places: the chat, its memory, the company's systems and future training
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: privacy, memory, ai-fluency
- **What it says:**
  - **The chat.** The model holds it only for that conversation. You control what you type.
  - **The product's memory.** Details saved to your account and shown to later chats. In most products you can edit it, clear it or turn it off.
  - **The company's own systems.** Kept even after you close the chat. Privacy policies often allow uses such as running the service, safety review, fixing bugs, research, and commercial purposes like showing ads. The privacy policy and retention settings say how long.
  - **Training future models.** Some companies use chats for this, and many of those let you opt out. Personal data is generally removed first, the video says. When an organization brings in Claude, training is off by default; the video doesn't say what the default is for a personal account.
  - The video's habits: spend a few minutes in the settings, use placeholders for real names, and look for a business plan for confidential work, checking its data terms.
- **Source:** What does AI know about me?, https://academy.claude.com/tutorials/what-does-ai-know-about-me. Video transcript read in full.
- **Kind:** documented. Anthropic on how AI products in general handle data, its own included. It gives no retention periods.
- **Current?** Fills in G5, which could read only the page's introduction. How long Claude keeps things, and which setting does what, is in `Privacy, data and safety.md`.
- **Find on page:** "The fourth use is training future models"

### H. Research on over-reliance, learning and expertise

#### H1. In a controlled trial, learners who used AI to learn a new coding library scored 17 points lower on a quiz, but how they used it mattered more than whether they did
- **Track:** status: partly | by: Anthropic (Judy Hanwen Shen, Alex Tamkin) | from: anthropic | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, coding-agents, education | see: H6
- **What it says:** 52 mostly junior engineers learned an unfamiliar Python library (Trio). Half had an AI assistant, half did not.
  - **Results.** The AI group finished about two minutes faster (not statistically significant) but averaged 50% on the quiz against 67%. The biggest gap was on debugging questions.
  - **Low scorers (under 40%):** full delegation of code writing; progressive reliance (a question or two, then delegating everything); and using AI to debug instead of to understand.
  - **High scorers (65% or more):** generate code then ask follow-up questions to understand it; ask for code with explanations; or ask only conceptual questions and fix errors yourself (the fastest high-scoring pattern).
  - Using AI did not guarantee a lower score. The authors advise staying cognitively engaged: "Cognitive effort—and even getting painfully stuck—is likely important for fostering mastery."
  - **Limits.** Small groups (2 to 7 per pattern), comprehension tested right away, a chat sidebar rather than an agent, coding only.
- **Source:** "How AI assistance impacts the formation of coding skills", https://www.anthropic.com/research/AI-assistance-coding-skills. 29 January 2026, read 9 November 2026. Paper: arXiv 2601.20245 (not read).
- **Kind:** research
- **Current?** January 2026. The authors expect agentic tools to have a stronger effect on skill development. **28 December 2026:** The authors corrected the paper on 23 November 2026: the gap is 15.4 points, not 17 (H6). Anthropic's post still has the old figure. The main result and the patterns of use are unchanged.
- **Bears on:** For any project where learning the material is part of the point (a physics class, a new programming language), ask for explanations and concepts rather than finished answers. Learning mode and student use are the "Learning and schoolwork" helper's topic. (helper's inference)

#### H2. Usage data from about 400,000 Claude Code sessions: domain understanding, not coding skill, drives success, and novices give up far more often
- **Track:** status: current | by: Anthropic (Zoe Hitzig, Maxim Massenkoff, Eva Lyubich and others) | from: anthropic | published: 2026-06-16 | checked: 2026-12-28 | shelf: 365d | about: claude-code, coding-agents, delegation
- **What it says:** Anthropic's June 2026 study of about 400,000 interactive Claude Code sessions (October 2025 to April 2026) found:
  - **Who decides what.** People make about 70% of planning decisions and Claude about 80% of execution decisions.
  - **Expertise and output.** Sessions rated more expert get more done per prompt (about 12 actions vs 5) and succeed more: verified success 28 to 33% vs 15%; partial success 91 to 92% vs 77%.
  - **Where the gains are.** Most of the gain comes between novice and intermediate.
  - **Giving up.** Among sessions that hit trouble, 19% of novice-rated sessions were abandoned (a label meaning judged as failed with zero lines of code written) against 5 to 7% for others.
  - **Domain over coding.** "Coding agents are not substituting for domain expertise". Expertise was judged from how precisely people framed instructions, what they asked Claude to verify, and who caught errors, not job title. In code-producing sessions, verified success was 34% for software occupations and 29% for others, a gap of about five points.
- **Source:** "How Claude Code is used in practice" (on-page title "Agentic coding and persistent returns to expertise"), https://www.anthropic.com/research/claude-code-expertise. 16 June 2026, read 9 November 2026.
- **Kind:** research
- **Current?** June 2026. All labels come from a model reading transcripts; real-world outcomes are not observed. **28 December 2026:** The page still gives these figures. They come from sessions up to April 2026, on models since replaced, but the result is about what the person brings. It is a link, not proof of cause: a model judged both expertise and success from the same transcripts.
- **Bears on:** Understanding your own subject is what makes Claude useful in it; and when a session goes badly, reframing and retrying (rather than abandoning) is what experienced users do. (helper's inference)

#### H3. What 80,508 Claude users worry about: unreliability first; cognitive atrophy and sycophancy are both common concerns
- **Track:** status: current | by: Anthropic (Saffron Huang and others) | from: anthropic | published: 2026-03-18 | checked: 2026-12-28 | shelf: 365d | about: adoption, public-opinion, ai-fluency
- **What it says:** In Anthropic's interviews of 80,508 Claude users in 159 countries (multi-label), the top concerns were unreliability (hallucinations, verification burden) 26.7%, jobs and economy 22.3%, autonomy and agency 21.9%, cognitive atrophy (skill loss, weaker critical thinking) 16.3%, wellbeing and dependency 11.2%, and sycophancy 10.8%. Learning was named as a benefit by 33% and cognitive atrophy as a harm by 17%. 16% of students noted signs of cognitive atrophy, "a rate exceeded only by their teachers (24%) and academics (19%)"; about 46% of those worried about it said they had seen it firsthand. The page says the interviews ran over one week in December without giving the year; December 2025 is inferred from the March 2026 publication.
- **Source:** "What 81,000 people want from AI", https://www.anthropic.com/features/81k-interviews. Published 18 March 2026 (corrected 19 March), read 9 November 2026.
- **Kind:** research
- **Current?** Interviews from December (2025 inferred); self-selected Claude users. **28 December 2026:** The figures are still on the page, which says "last December", so the interviews were in December 2025.
- **Bears on:** Background: the concerns the fluency material addresses (checking, over-reliance) are the ones users themselves report. (helper's inference)

#### H4. Experienced users succeed more and use Claude more collaboratively (adds figures to existing research)
- **Track:** status: current | by: Anthropic (Maxim Massenkoff, Eva Lyubich, Peter McCrory and others) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: adoption, ai-fluency
- **What it says:** The March 2026 Economic Index found users who signed up at least six months earlier were about 5 percentage points more likely to have a successful conversation (about 3 to 4 points after controls), used Claude more for work, used it more collaboratively, and iterated more. The authors say this fits learning-by-doing but can't rule out that less successful users simply left.
- **Source:** "Anthropic Economic Index report: Learning curves", https://www.anthropic.com/research/economic-index-march-2026-report, section "Learning curves". 24 March 2026, read 9 November 2026.
- **Kind:** research
- **Current?** February 2026 data. Already summarized in `Working with the person.md`, "Usage research: experienced users iterate"; only the success figures are new here. **28 December 2026:** The figures are still on the page, and no later Anthropic report found measures this again.
- **Find on page:** "about 5 percentage points more likely to have a successful conversation"
- **Bears on:** Consistent with D4's finding that general skill grows with use; H4 measures conversation success, not discernment, so it says nothing about whether checking improves. (helper's inference)

#### H5. People adopt an AI's lean on judgment calls without noticing (pointer)
- **Track:** status: current | by: Anthropic (Amaç Herdağdelen, Hailey Joren, Alex Tamkin) | from: anthropic | published: 2026-10-27 | checked: 2026-12-28 | shelf: 365d | about: oversight, agents, sycophancy, delegation
- **What it says:** Already covered: in Anthropic's October 2026 study, 61 analysts were recruited for a randomized controlled trial (50 in the main analysis). Each agent's lean on each decision was set by a coin flip and strengthened on purpose, and analysts went with it 86% of the time. The authors offer, without testing it, the idea that agents could make the best case for each option or ask experts for their own view before offering one.
- **Source:** "How AI agents shape experts' judgment calls", https://anthropic.com/research/agents-judgment-calls. 27 October 2026, re-read 9 November 2026 for these details; see also `Accuracy, invention and sources.md`, finding 22.
- **Kind:** research
- **Current?** October 2026. **28 December 2026:** The page still says this. It is a finding about people, so a newer Claude does not overturn it. Two details missing above: by chance alone the match would be about 50%, and analysts who had stated a preference before the agent did still switched 60% of the time when it disagreed, against 6% when it agreed (38 cases, so imprecise). So forming your own view first may not be enough.
- **Find on page:** "went with their agent’s lean 86% of the time"
- **Bears on:** Same direction as B5 (bring your own framing first): form your own view before reading Claude's. (helper's inference)

#### H6. Corrected paper: learners with AI scored 15.4 points lower on the quiz, not 17
- **Track:** status: current | by: Anthropic (Judy Hanwen Shen, Alex Tamkin) | from: anthropic | published: 2026-11-23 | checked: 2026-12-28 | shelf: 365d | about: learning-with-ai, coding-agents, education
- **What it says:** Version 3 of the paper behind H1, dated 23 November 2026 and marked "Corrected numerical issues", changes the main figure. The groups differed by 4.15 points on a 27-point quiz, which is 15.4%. The earlier version and Anthropic's post say 17%. The size of the effect and its significance are given as before, and AI still did not make people significantly faster. The text also adds that one person in the AI group didn't clearly fit any of the six patterns of use, and corrects a count of people without AI from 25 to 26.
- **Source:** How AI Impacts Skill Formation, https://arxiv.org/html/2601.20245v3, results section; versions 2 and 3 compared line by line. The version note is at https://arxiv.org/abs/2601.20245.
- **Kind:** measured. Anthropic, 52 people, one coding task, quizzed straight afterward. A preprint.
- **Current?** The newest version found. Anthropic's post still gives 17% and averages of 50% and 67%, which don't fit the corrected gap; the paper doesn't explain the difference. Studies outside coding are in `Everyday use, thinking skills and dependence.md`, section C.
- **Find on page:** "this translates into a 15.4% score difference"; "Corrected numerical issues"

#### H7. In one trial, law students shown a ten-minute video used AI more and scored higher than students given AI without it, but not clearly higher than students with no AI
- **Track:** status: current | by: University of Hong Kong (Benjamin M. Chen, Hong Bao) | from: expert | published: 2026-03-05 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, education, law, productivity, deepseek
- **What it says:** 164 students took a mock contract law exam with no AI, with the option of using DeepSeek, or with that option after a video of about ten minutes and a short quiz. The video covered prompting and also told students to check every fact, rule and case.
  - **Use:** 41% of trained students said they used the AI, against 26% of untrained ones.
  - **Scores:** trained students averaged 2.52 grade points, untrained 2.25 and students without AI 2.29. The 0.27 gap between the two AI groups was significant on a one-sided test (p = 0.027). The gap between trained students and those without AI was not (p = 0.064).
  - **Why:** the authors think the gain came mostly from more students using the AI, but say the uncertainty is too wide to be sure.
- **Source:** Training for Technology: Adoption and Productive Use of Generative AI in Legal Analysis, https://arxiv.org/abs/2603.04982 (version 3, 5 June 2026) and https://arxiv.org/pdf/2603.04982. Design, main results, discussion and limitations read.
- **Kind:** measured. Randomized, one university, one exam; a preprint. Use of the AI was self-reported, and 49 of the 213 students who signed up are not in the results. It didn't test Anthropic's courses.
- **Current?** Recent. The authors say it can't show whether the effect lasts, and that the training was about one kind of legal task, not general AI skills.
- **Find on page:** "164 law students completed"; "scored 0.27 grade points higher"

#### H8. Consultants given prompting tips with GPT-4 seemed to be misled more often than those given GPT-4 alone, on a task it got wrong
- **Track:** status: partly | by: Harvard Business School and others (Fabrizio Dell'Acqua, Ethan Mollick and others) | from: expert | published: 2023 | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, productivity, accuracy, gpt-4 | see: Does AI make work faster - the evidence B3
- **What it says:** On a business problem chosen so that GPT-4 would mislead, consultants without AI were right about 84.5% of the time. Those with GPT-4 did 13 percentage points worse. Those who also got videos and documents on using it well did 24 points worse. The difference between the two AI groups was weak evidence (significant only at the 10% level). On tasks that suited GPT-4, the group with the tips did somewhat better than the group without, and copied more of its output.
- **Source:** Navigating the Jagged Technological Frontier (Harvard working paper 24-013), https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf. Design, results for both kinds of task and Appendix C read.
- **Kind:** measured. Randomized; several authors work at the consulting firm studied. This is the working paper, not the version published later.
- **Current?** GPT-4 as of April 2023, and tips on prompting, not a course on checking. The authors can't say whether the extra copying came from better prompts or from too much trust. The main results of the study are in the file named under `see`.
- **Find on page:** "24 percentage points versus 13 percentage points"

### I. Organizations: the parts that apply to one person

#### I1. Seven mindsets for working with AI; the one to start with is that today's AI is the worst you will ever use
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, adoption
- **What it says:** The tutorial calls these a working list:
  - define success before you start
  - treat first outputs as drafts
  - today's AI is the worst you'll ever use
  - verify in proportion to stakes
  - AI is a collaborator to direct, not an oracle to query
  - context is the primary lever
  - AI assistance doesn't transfer responsibility
  - It says to start with the third, because people who believe it keep retesting old assumptions.
  - It defines "skills" as task success on hard, recurring tasks, and shows one team's success climbing as it refined the prompt, added a skill for reliable formatting, added a rubric so the AI checks its own work, and added adversarial checks. It says there is no fixed list of skills; the fixed goal is that the task succeeds.
  - It also says the observable behaviors from the Fluency Index remain decent coaching pointers for beginners but are "no longer an effective way of measuring AI fluency at scale", because models now handle some of those behaviors without the user.
- **Source:** "Building AI-fluent organizations", https://academy.claude.com/tutorials/building-ai-fluent-organizations, sections "How AI fluency is changing", "Mindsets…", "Skills…". Undated (© 2026; no author), read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated, but it calls the behavior work early and says models have improved over the last few months, so it is likely newer than the February 2026 index. The mindsets list was read from the text the Academy tool returned; a web fetch of the page did not show it (it sits in an embedded list). **28 December 2026:** Opened today and unchanged; the seven mindsets show once the page has loaded in a browser.
- **Bears on:** The ladder (better prompt → a skill → a rubric → an adversarial check) is a sensible order for improving any recurring task in a project. (helper's inference)

#### I2. Anthropic's plan for bringing Claude to a whole organization: a few keen teams first, then spread what they build
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: cowork, adoption, business, plugins, skills
- **What it says:** The plan takes about six months. Month 1: a security review, two or three teams of early adopters, ready-made plugins and one or two connected systems. Months 2 and 3: those teams do real work with it, with set criteria and weekly check-ins. Months 4 to 6: what worked goes to whole departments as shared plugins. The sign that the trial is working is people writing their own skills (saved instructions for a task), not only hours saved. People who open the tool and don't know what to do close it, so the first session needs something ready to use.
- **Source:** Driving Claude Cowork adoption at scale (Deploying Claude across your organization, chapter 5), https://claude.com/resources/guides/deploying-claude-across-your-organization/adoption-at-scale. Read in full.
- **Kind:** opinion. A guide by the company selling the product. Its time savings are examples with no method given.
- **Current?** The page has no date. It was written for Cowork as a separate product, and Anthropic has since been merging Cowork with chat, but the order of steps doesn't depend on that. The levels it refers to are in `Delegating and preparing tasks.md`.
- **Find on page:** "leading indicator for the scale phase"; "Identify 2-3 champion teams"

#### I3. Anthropic's supervised Claude exams are for people at partner firms, not the general public
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-07-23 | checked: 2026-12-28 | shelf: 120d | about: adoption, business, education, anthropic-company
- **What it says:** There are four: Associate (everyday use), Developer (building with the API), and two Architect levels (designing agent systems, then large-company deployments). They are supervised, check your identity and are run by Pearson. The firm has to join the Claude Partner Network, which is free. By 23 July 2026 Anthropic counted more than 36,000 certified consultants at over 1,300 organizations.
- **Source:** Four role-based certifications for the people who put Claude to work for customers, https://claude.com/resources/articles/four-role-based-claude-certifications. Read in full.
- **Kind:** reported. Anthropic's own announcement and counts, promoting its partner program.
- **Current?** As of July 2026. The partner page still points to certification today, but whether anyone else can now take the exams could not be confirmed.
- **Find on page:** "Exams are available to members of the Claude Partner Network"

#### I4. A one-page AI policy needs three parts: what AI is used for, what stays human, and who answers when it goes wrong
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: business, ai-fluency, delegation, privacy
- **What it says:** The small-business course ends with this page, drafted with AI from your own notes. Then test it: is there anything you softened, and does it give an honest answer to a customer who asks whether you use AI? The nonprofit course has a longer list of questions. Among them: which tools are banned, what data terms are acceptable, who approves a new use, who reviews the output, what happens when an AI workflow fails, where the saved time goes, and how to spread the skill beyond one "AI expert".
- **Source:** Human in the loop (AI Fluency for small businesses, lesson 7), https://academy.claude.com/courses/ai-fluency-for-small-businesses/human-in-the-loop; Integration (AI Fluency for nonprofits, lesson 8), https://academy.claude.com/courses/ai-fluency-for-nonprofits/integration. Exercises and takeaways read; videos not.
- **Kind:** opinion. Anthropic course advice.
- **Current?** Tools and data terms change, so revisit those parts. For one person's version, see E1 and `Learning and schoolwork.md`, B10.
- **Find on page:** "What stays human"; "What happens when AI-based workflows fail"

### J. The habits, gathered (helper's synthesis)

#### J1. The concrete habits these sources recommend, in the order a project uses them
- **Track:** status: current | by: Claude research helper, from Anthropic pages | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, delegation, accuracy
- **What it says:** A gathered list, each tied to the finding it comes from. "(page)" means the habit is stated on the cited page in about these words; "(helper's synthesis)" means it is this helper's wording or extension of what the page says. Before starting:
  - Write the goal and what success looks like before involving Claude (B1, I1) (page).
  - Write checkable "done" statements before starting; the builders course asks for five to seven acceptance tests (B4, C4) (page, a builders' exercise; using it outside coding is helper's synthesis).
  - Write down your own standards and test them on a past example (C5) (page).
  - Decide per task: you, Claude, or together; for creative work start from "No AI" and opt in on purpose (B3, B5) (page; extending "No AI first" to other personal work is helper's synthesis).
  - Form your own first idea or framing before asking Claude for options (B5, B6, H5) (helper's synthesis, from the creative course's consultant advice and the H5 study's untested suggestion).
  - Test a recurring task on a past example with known answers before trusting it (B7) (page).
  - Set the terms of the collaboration: ask Claude to push back, show its reasoning, flag uncertainty (C1, C6) (page); putting these once in standing instructions is helper's synthesis.
  - For a choice between options, ask for criteria, weights, scores and what would undermine them, then decide yourself (B12) (page).
  - Ask what Claude could make before saying what to make (B13) (page); noting your own idea first is the editor's addition.

  While working:
  - Give the goal, not just the format; when a result misses, restate the goal (C3) (page).
  - Supply the knowledge yourself for recent, niche or local topics (F4) (page).
  - Put must-follow rules first and repeat them at the end (F6) (page).
  - Add checkpoints in long multi-step work (F7) (page).
  - Treat the first answer as a starting point and push back on what doesn't feel right (D2) (page); the discussion guide's exercise asks for at least three follow-up messages (sample exercise).
  - Start fresh with a short summary when a long chat drifts (F5, F8) (page).
  - Remember that Claude doesn't learn from your corrections (F5) (page); writing corrections into project files so they carry over is helper's synthesis.
  - Keep learning tasks effortful: ask for explanations and concepts, not just answers (H1) (page, from one coding study).

  Before using the result:
  - Question polished outputs (D3) (page).
  - The more precise a claim (names, dates, numbers, quotes, citations, URLs), the more it needs checking (F3, G1) (page).
  - Ask for sources per claim, with unsourced labels (D7) (page, sample prompt).
  - Check against something outside the chat: a source, a test, a person (D5) (page, as reported practice of experienced users).
  - Trace a few values in a figure back to the data (D13) (page).
  - Ask Claude what it assumed (D9) (page, for code; using it for other outputs is helper's synthesis).
  - Get a fresh reviewer, either a new chat or a separate agent (D7, G1) (page).
  - Ask a knowledgeable person when it's outside your expertise (D5, D7) (page).
  - Make sure you can explain what the AI did and why you used it (D10, E2) (page).
  - Say where AI did the work, as information (E1, E2) (page).
  - Read all of it before sending, and don't ask a reader for more time than you put in (E5) (page).
  - When a mistake gets through, consider restructuring the workflow (a gate, a quote step, a checker) (D6) (page reports participants who did this; recommending it is helper's synthesis).
- **Source:** The findings named in each bullet.
- **Kind:** helper's synthesis of the sources above
- **Current?** As current as the findings it draws on. **28 December 2026:** Still a sound checklist. Three changes: repeating rules at the end matters less than it did (F6), the Claude 101 lesson behind B7 is now in the nonprofits course, and the quiz gap behind H1 has been corrected (H6).
- **Bears on:** A starting checklist for any project's setup file. Which habits matter most depends on the project's stakes (G4). (helper's inference)

## Changes since the 31 October research

- **AI Fluency Index, artifact effect (correction):** the 31 October file (`Working with the person.md`) left out the fact-checking and reasoning drops because its checker could not confirm them. Read today as full text, the page gives all three: missing context −5.2pp, checking facts −3.7pp, questioning reasoning −3.1pp (D3).
- **AI Fluency Index date:** the 31 October file noted the citation key gave 16 February 2026. The two copies differ: the Academy copy's citation key says 23 February 2026, while the anthropic.com copy still has 16 February 2026 in its citation key and displays 23 February 2026 (A5).
- **New to the research folder, possibly newer pages:** "Getting good at Claude" (the index now covers Chat, Claude Code and Cowork, over 50,000 conversations; discernment doesn't grow with tenure) (D4), and "Building AI-fluent organizations" (observable behaviors are no longer an effective measure at scale) (I1). Neither is dated, so whether they appeared after 31 October is unknown.
- **New to the research folder, dated earlier:** "How people check Claude's work" (10 September 2026) (D5 to D8) and the coding-skills study (29 January 2026) (H1). These weren't in the 31 October files.
- **Models:** Claude Fable 5.2 was released on 9 November 2026 (https://www.anthropic.com/claude-fable-and-mythos-5-2), and none of the AI Fluency pages read names a current model; the only models named are the classifiers in the February report (Sonnet 4, Haiku 3.5) and the Claude Code study (Sonnet 4.6).

## Where sources disagree

- **Cliff or slope for long context.** The capabilities course says working memory has a cliff and works until it doesn't, and in the same lesson describes a gradual "lost in the middle" weakening (F5). `Long chats and context.md` (finding 2) records Anthropic's engineering docs calling context rot a slope, not a cliff. One reading: the cliff is the hard size limit and silent truncation; the slope is attention thinning inside the limit. That reading is this helper's.
- **How much context to give, and whether position still matters.** The working-memory exercise says more context is not always better, to curate hard, and that the middle-of-context weakness is structural, not a quirk (F6); the Working Memory lesson says research on long context has found a lost-in-the-middle effect (F5). The context-and-cost tutorial says context stuffing generally works but runs into constraints (G7), which is not a contradiction. `Long chats and context.md` agrees that more context lowers accuracy (finding 1, the live docs) and gives context rot a mechanism (finding 2); its finding 6 says only that the window is no longer the main constraint in Claude Code, and keeps clearing between tasks. The real tension is with its finding 24, which cites a November 2025 claude.com article saying the lost-in-the-middle problem has eased in newer models, while the Academy page calls it structural and cites a 2023 study. One reading (helper's): the effect still exists but is likely smaller in current models than the 2023 figure. **28 December 2026:** Outside tests disagree too. One found the weak middle mainly when the window is under half full, and a 2026 repeat on two small models did not find it (`Transformers, tokens and context windows.md`, E12). None tested today's top models. The courses also differ on how much to share about yourself: the scientists' course says the least that does the job, partly so you don't bias the answer, and the teachers' course says the more the better (C7).
- **Does the model know when it's wrong?** The hallucination tutorial says: "Often the AI knows it's wrong, but just wanted to sound confident", so asking how confident it is helps (G1). The prompting lesson also suggests asking how confident it is (C2). But the capabilities course says stated confidence is only loosely tied to reliability (F1), and that the model "can't tell the difference between what it knows and what it's generating" (F8, "When Properties Collide"). Neither page addresses the other. A practical reading (helper's): a confidence question can surface doubt, but a confident answer is not evidence of accuracy. **28 December 2026:** A third video, now readable, takes both sides: AI "won't reliably flag its own weak spots", yet saying up front that "I'm not sure" is welcome brings out more doubt (G4).
- **Are the observable behaviors still the right measure?** The February 2026 index and the later curriculum page track the same 11 behaviors, the latter monthly (A5, D4). The organizations tutorial says they are no longer an effective measure at scale, though still useful coaching pointers (I1).
- **Second-AI checks.** The discernment report presents a second AI or a fresh subagent as a good check (D5, D7). Anthropic research in `Sycophancy and weighing advice.md` (findings 21 and 33) finds some Claude models favor their own work slightly, while Mythos 5.2 was slightly harsher on work labeled as Claude's, and `Judging subjective work.md` (section C) finds model judges tend to be lenient unless calibrated. One reading (helper's): a fresh model reviewer may catch things the writer missed, but these findings suggest it should not replace an outside source or a knowledgeable person.
- **How many rounds before you stop.** The discussion guide's exercise asks for at least three follow-up messages before calling an output done (D2). The list of 24 habits says that after three or more exchanges you should stop and reframe (A6). They fit together if you ask whether the rounds are helping: keep going while the result improves, and change approach when it doesn't. That reading is the editor's.
- **Is working with AI better than handing work over?** The foundations course says neither is better in general. The educators' course says working together is more powerful than having AI do the work (both in A2). Neither gives evidence. The educators' version makes most sense in learning, where doing the thinking is the point; that reading is the editor's.
- **How much one successful test shows.** The nonprofit course says that once AI matches results you already know, you can confidently use it for similar work, while still checking that results make sense (B7, B8). The scientists' course says one run is like a single measurement and asks for a second (B10), and the small-business course says you can't validate AI once and stop (D10). Because answers vary from run to run, the stricter rule is safer (editor's reading).
- **Does a little training help?** A video that covered both prompting and checking went with better exam scores than AI access alone (H7). Prompting tips went with more wrong answers on a task chosen to mislead GPT-4, though the evidence was weak (H8). The trials used different people, tasks and models, so they can't settle which kind of training works.
- **Creative work and checking.** The discernment-nudge skill skips creative writing because the user is the judge of it (D8). The creative-work course insists on explicit, written standards to judge creative output against (C5). One reading (helper's): these aim at different things; the skill avoids nagging the user, while the course builds the standards that let the user judge.

## What first-party sources don't cover

- **The full list of 24 fluency behaviors.** Filled on 28 December 2026: the list can be read in a browser (A6). The framework's own document is hosted by Ringling College (not Anthropic) and was not read.
- **Evidence that the 4Ds improve results.** All the usage findings are correlational (A5, D2, D3, H4). No first-party study tests whether teaching the 4Ds causes better outcomes; the index report lists this as future work. The coding-skills trial (H1) and the judgment-calls trial (H5) are the only randomized first-party studies found; neither tests fluency training. Two outside trials tested other short training, with mixed results (H7, H8). No study was found of whether any Anthropic fluency course changes what people do.
- **When to stop iterating.** Only a rule of thumb: if three or more exchanges haven't helped, reframe (A6). No source measures when more rounds stop helping or start doing harm (for example through drift or sycophancy in long chats).
- **Video-only tutorials.** Filled on 28 December 2026: the transcripts of all three videos can now be read (G4, G8, G9).
- **Parts of the scientist, small-business, nonprofit and teacher courses.** On 28 December 2026 the lessons used in B11 to B14, C7, C8, C10, D13, D14, E5, E6 and I4 were read as page text. Videos and their transcripts, some interactive examples, and the slides and workbook for training other teachers could not be read.
- **Course quizzes.** The quiz lessons in the foundations, capabilities, builders and creative courses return outlines only.
- **Fluency for younger users or students specifically.** Left to the "Learning and schoolwork" helper (the student course, learning mode, diligence statements). None of the general courses read here addresses age.
- **How to apply fluency inside a multi-file project system** (folders, standing instruction files, helper agents). The fluency material stays at the level of habits and mentions Projects, CLAUDE.md, skills and subagents only as features. See the other research files on files and memory, subagents and skills.

## Sources

- Introduction to AI Fluency (AI Fluency: Framework and foundations, lesson 1). https://academy.claude.com/courses/ai-fluency-framework-foundations/introduction-to-ai-fluency. Undated, read 9 November 2026.
- Why do we need AI Fluency? (lesson 2). https://academy.claude.com/courses/ai-fluency-framework-foundations/why-do-we-need-ai-fluency. Undated, read 9 November 2026.
- The 4D Framework (lesson 3). https://academy.claude.com/courses/ai-fluency-framework-foundations/the-4d-framework. Undated, read 9 November 2026.
- Generative AI fundamentals (lesson 4). https://academy.claude.com/courses/ai-fluency-framework-foundations/generative-ai-fundamentals. Undated, read 9 November 2026 (background; no separate finding).
- Capabilities & limitations (lesson 5). https://academy.claude.com/courses/ai-fluency-framework-foundations/capabilities-limitations. Undated, read 9 November 2026 (background; covered more fully by the capabilities course).
- A closer look at Delegation (lesson 6). https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-delegation. Undated, read 9 November 2026.
- Project planning and Delegation (lesson 7). https://academy.claude.com/courses/ai-fluency-framework-foundations/project-planning-and-delegation. Undated, read 9 November 2026.
- A closer look at Description (lesson 8). https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Undated, read 9 November 2026.
- Effective prompting techniques (lesson 9). https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques. Undated, read 9 November 2026.
- A closer look at Discernment (lesson 10). https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-discernment. Undated, read 9 November 2026.
- The Description-Discernment loop (lesson 11). https://academy.claude.com/courses/ai-fluency-framework-foundations/the-description-discernment-loop. Undated, read 9 November 2026.
- A closer look at Diligence (lesson 12). https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-diligence. Undated, read 9 November 2026.
- Conclusion (lesson 13). https://academy.claude.com/courses/ai-fluency-framework-foundations/conclusion. Undated, read 9 November 2026.
- Course quiz (lesson 14). https://academy.claude.com/courses/ai-fluency-framework-foundations/certificate-of-completion. Undated, read 9 November 2026 (description only).
- Additional activities (lesson 15). https://academy.claude.com/courses/ai-fluency-framework-foundations/additional-activities. Undated, read 9 November 2026 (personal fluency plan, prompt library, games; no separate finding).
- AI Fluency: Framework and foundations (course page). https://academy.claude.com/courses/ai-fluency-framework-foundations. Undated, read 9 November 2026.
- AI capabilities and limitations (course page) and lessons 1 to 14: https://academy.claude.com/courses/ai-capabilities-and-limitations; /intro-to-ai-capabilities-and-limitations; /what-we-mean-by-ai; /how-ai-gets-its-character; /next-token-prediction; /try-it-out; /knowledge; /try-it-out-31vzkl2dgi907; /working-memory; /try-it-out-q7hdjm9twcbt; /steerability; /try-it-out-y02xgkpa6wa7; /when-properties-collide; /next-steps; /course-quiz (outline only). All undated, read 9 November 2026.
- The 4 Properties of AI. https://academy.claude.com/tutorials/the-4-properties-of-ai. Undated, read 9 November 2026.
- The 4 Ds of AI Fluency — Behavioral Indicators. https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators. Undated, read 9 November 2026 (interactive list not readable).
- Anthropic Education Report: The AI Fluency Index. https://academy.claude.com/tutorials/the-ai-fluency-index (also https://www.anthropic.com/research/AI-fluency-index). 23 February 2026, read 9 November 2026.
- A discussion guide for the AI Fluency Index. https://academy.claude.com/tutorials/a-discussion-guide-for-the-ai-fluency-index. Undated, read 9 November 2026.
- Anthropic Education Report: How people check Claude's work. https://academy.claude.com/tutorials/discernment-toolkit. 10 September 2026, read 9 November 2026.
- discernment-nudge SKILL.md (anthropics/skills). https://github.com/anthropics/skills/blob/main/skills/discernment-nudge/SKILL.md. Undated, read 9 November 2026.
- Getting good at Claude: A research-backed curriculum. https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum. Undated, read 9 November 2026.
- Building AI-fluent organizations. https://academy.claude.com/tutorials/building-ai-fluent-organizations. Undated, read 9 November 2026.
- Getting better results (Claude 101). https://academy.claude.com/courses/claude-101/getting-better-results. Undated, read 9 November 2026.
- Why do AI models hallucinate? https://academy.claude.com/tutorials/why-do-ai-models-hallucinate. Undated, read 9 November 2026.
- What is sycophancy in AI models? https://academy.claude.com/tutorials/what-is-sycophancy-in-ai-models. Undated, read 9 November 2026.
- Why does bias exist in AI models? https://academy.claude.com/tutorials/why-does-bias-exist-in-ai-models. Undated, read 9 November 2026.
- Can you trust what AI tells you? https://academy.claude.com/tutorials/can-you-trust-what-ai-tells-you. Undated, read 9 November 2026 (page text only).
- What happens when you talk to AI? https://academy.claude.com/tutorials/what-happens-when-you-talk-to-ai. Undated, read 9 November 2026 (page text only).
- What does AI know about me? https://academy.claude.com/tutorials/what-does-ai-know-about-me. Undated, read 9 November 2026 (page text only).
- Tokens: why some inputs cost more than others. https://academy.claude.com/tutorials/tokens-and-embeddings. Undated, read 9 November 2026.
- How context affects Claude's performance and cost. https://academy.claude.com/tutorials/parametric-memory-and-context. Undated, read 9 November 2026.
- AI Fluency for builders (course page) and lessons: Delegation & the builder's toolkit, https://academy.claude.com/courses/ai-fluency-for-builders/delegation-the-builder-s-toolkit; Description & building great things, /description-building-great-things; Discernment for code, /discernment-for-code; Stand behind what you build, /stand-behind-what-you-build. Undated, read 9 November 2026.
- AI Fluency for creative work (course page) and lessons: Description and Discernment, https://academy.claude.com/courses/ai-fluency-for-creative-work/description-and-discernment; Delegation and Diligence, /delegation-and-diligence; AI roles as Delegation outcomes, /ai-roles-as-delegation-outcomes. Undated, read 9 November 2026.
- The Delegation-Diligence loop (Teaching AI Fluency). https://academy.claude.com/courses/teaching-ai-fluency/the-delegation-diligence-loop. Undated, read 9 November 2026.
- Human in the loop (AI Fluency for small businesses). https://academy.claude.com/courses/ai-fluency-for-small-businesses/human-in-the-loop. Undated, read 9 November 2026.
- How AI assistance impacts the formation of coding skills. https://www.anthropic.com/research/AI-assistance-coding-skills. 29 January 2026, read 9 November 2026.
- How Claude Code is used in practice (Agentic coding and persistent returns to expertise). https://www.anthropic.com/research/claude-code-expertise. 16 June 2026, read 9 November 2026.
- What 81,000 people want from AI. https://www.anthropic.com/features/81k-interviews. 18 March 2026 (corrected 19 March), read 9 November 2026.
- Anthropic Economic Index report: Learning curves. https://www.anthropic.com/research/economic-index-march-2026-report. 24 March 2026, read 9 November 2026.
- Anthropic Education Report: How University Students Use Claude. https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude. 8 April 2025, read 9 November 2026 (already covered in `Working with the person.md`; no separate finding).
- Introducing Claude Fable 5.2 and Claude Mythos 5.2. https://www.anthropic.com/claude-fable-and-mythos-5-2. 9 November 2026, read 9 November 2026 (date only).
- How AI agents shape experts' judgment calls. https://anthropic.com/research/agents-judgment-calls. 27 October 2026, read 9 November 2026 (for H5 details).
- Data analysis with AI (AI Fluency for nonprofits, lesson 6). https://academy.claude.com/courses/ai-fluency-for-nonprofits/data-analysis-with-ai. Undated, read 9 November 2026.
- Researching with AI (AI Fluency for nonprofits, lesson 3). https://academy.claude.com/courses/ai-fluency-for-nonprofits/researching-with-ai. Undated, read 9 November 2026.
- The 4D Framework (AI Fluency for nonprofits, lesson 2). https://academy.claude.com/courses/ai-fluency-for-nonprofits/the-4d-framework. Undated, read 9 November 2026.
- Transparent AI use (AI Fluency for small businesses, lesson 5). https://academy.claude.com/courses/ai-fluency-for-small-businesses/using-data-with-ai. Undated, read 9 November 2026.
- Discernment for user experience (AI Fluency for builders, lesson 7). https://academy.claude.com/courses/ai-fluency-for-builders/discernment-for-user-experience. Undated, read 9 November 2026.
- The 4D Framework (AI Fluency for builders, lesson 2). https://academy.claude.com/courses/ai-fluency-for-builders/the-4d-framework. Undated, read 9 November 2026.
- Sources added on 28 December 2026 are named in full in A2 (the educators' course), A6, B9 to B14, C7 to C10, D13 to D15, E4 to E6, G9, H6 to H8 and I2 to I4.
