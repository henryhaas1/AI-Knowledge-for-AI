# Prompting: how to ask Claude for things, and where Anthropic's advice lives

This file covers how to write good prompts, both as an everyday user of the Claude apps and when building a prompt that an app sends to Claude. It also maps the main places Anthropic publishes prompting advice (not every Academy lesson that touches on prompting): the platform docs (the general pages and one page per model), Claude Academy courses and tutorials, the help center and the Claude blog. It matters for any project run with Claude (a history paper, a physics project, a class, a personal or coding project) because what Claude gives back depends mostly on what the person puts in: the context, what done looks like, and how the two of them go back and forth. It builds on three earlier files in this set (31 October 2026): `Writing instructions for Claude.md` (rules files, CLAUDE.md, system prompts), `Current models.md` (model-by-model behavior, effort, thinking) and `Writing quality.md` (getting strong writing). Where those files already cover a point, this file points to them and adds only what is new.

Researched 9 November 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Sections I to L, tests of prompting advice by people outside Anthropic, were added on 28 December 2026.

**Updates, 22 December 2026** (newer than the findings they name):
- **D3:** the effort menu now has an Extra level.

## In short

As of 2026-12-28.

1. **Start with the goal and what good looks like.** Name the result, what it is for, and how you will judge it, such as its length or what comes first. Then attach the files and add what only you know: who you are, why you need it, what isn't written down. (F2, F3, F4, F13)
2. **Say whether you want ideas or finished work, and how much.** "Can you suggest changes?" may get you only suggestions; "make these changes" gets them made. Claude tends to do just what was asked, so if you want something full or polished, say so. (B1, B2, E8)
3. **Before a big job, let Claude ask you questions, then ask for the plan and check the first step before the rest.** It can also write a better prompt from your goal. When it asks to go ahead, answer with exactly what you are approving, not just "continue". The Console, Anthropic's site for developers, no longer saves prompts, so keep good ones in a file of your own. (A7, E1, F5, F6, F7)
4. **Treat the first answer as a draft, and let the miss tell you what to add.** Too generic: give it your decisions. Wrong shape: give it the missing background. Obeyed but useless: repeat the goal, not the instruction. If two corrections have failed, start a new chat with a better first message; that rule comes from Claude Code's guide. (F8, F9, F12, F14)
5. **Check what comes back.** Compare facts with the source, and ask what was left out and what was assumed. In Anthropic's study of over 50,000 conversations, people who had used Claude longer didn't check its work more, so it says this habit has to be taught. (F11, F13)
6. **With long documents, label each one with its source and ask for the relevant quotes before the answer.** That also makes the claims easier to trace. (B3, B9)
7. **To get a certain style, show three to five examples.** Keep the format and tone the same, vary everything else, and remove anything you don't want copied. (H7)
8. **To change how hard Claude thinks, use the effort setting; to change how long the answer is, use words.** Fable 5.2 kept thinking at medium effort and above even when told to answer directly. (On Sonnet 5.6 a strongly worded line does cut thinking, with some loss of care.) Before switching to a weaker model to save usage, try lower effort. (D1, D3)
9. **Keep the prompts that work, and cut rules that clash or no longer matter.** When a new model arrives, read its page, change only what goes wrong (if your prompts are several models old, read the pages in between too), and clear out old warnings and strict style rules. In outside tests on mid-2026 models, the more rules were piled into a prompt, the smaller the share that got followed. (A2, A8, E2, E3, K3, K4)
10. **Don't count on threats, tips, insults or "you are a world-class expert" for more accurate answers.** Outside tests on multiple-choice questions found no reliable gain; the tests of tips and expert roles used 2024 and 2025 models. A role may still set the tone. If you test a wording yourself, change one thing at a time and try it on many cases. (I1, I2, I3, I5, I8)

## Contents

- Findings
  - A. The map: where Anthropic's prompting advice lives now (A1 to A9)
  - B. The core techniques, and what is new or easy to miss (B1 to B9)
  - C. Prefill: gone, and what replaced it (C1)
  - D. Thinking and effort, as they bear on prompting (D1 to D3)
  - E. The new Fable 5.2 page, and other model-page items not in the earlier files (E1 to E8)
  - F. Everyday habits for chat and Cowork (F1 to F14)
  - G. "Description" in Anthropic's AI Fluency courses: how to describe a task (G1 to G4)
  - H. Prompts that an app sends: testing and fixing them (H1 to H7)
  - I. Outside tests: tone, threats, roles and wording (I1 to I9)
  - J. Outside tests: output formats and examples (J1 to J4)
  - K. Outside tests: how many instructions a model can hold (K1 to K5)
  - L. Outside tests: letting software write the prompt (L1 to L3)
- Changes since the 31 October research
- Where sources disagree
- What first-party sources don't cover
- What the outside tests don't cover
- Sources

## Findings

### A. The map: where Anthropic's prompting advice lives now

#### A1. The platform docs' prompting section is now just two general pages plus one page per model
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-lineup
- **What it says:** The "Prompt engineering" section of the platform docs now has an Overview page, a "Prompting best practices" page, and model pages: Fable 5.2, Fable 5.1, Fable 5, Opus 5.5, Opus 5, Opus 4.8, Sonnet 5.5, Sonnet 5 and Haiku 5.5. The old one-technique pages are gone. I tried the old addresses for prompt chaining (`chain-prompts`), templates and variables (`prompt-templates-and-variables`) and prefill (`prefill-claudes-response`). The first two now serve the best-practices page and the third serves the Overview. The best-practices page now holds every technique (clarity, context, examples, XML tags, roles, long context, formatting, tool use, thinking, agents) in one place. The Overview calls it the "living reference" and says to start there.
- **Source:** Prompt engineering overview, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview, left navigation and "How to prompt engineer". The old addresses: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts, …/prompt-templates-and-variables, …/prefill-claudes-response. Live docs, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The navigation already lists Fable 5.2, released today. **28 December 2026:** The layout is the same and the old addresses still redirect as described; the list of model pages has since gained Opus 5.6 and Sonnet 5.6 (A8).
- **Bears on:** When someone (or an old Claude note) cites an old XML-tags page or chain-of-thought page, the place to look now is the matching section of Prompting best practices. Older web posts that link to the single-technique pages are out of date (helper's inference).
- **Find on page:** "That’s the living reference; start there"

#### A2. The best-practices page says: read your model's page first, then the general techniques
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-lineup
- **What it says:** The page opens by naming the models it covers, from Fable 5.2 and Mythos 5.2 down to Haiku 4.5. It is in three parts: model-specific guidance first, techniques for all current models second, migration last. Its table gives each model's page and what differs. In its words: "Read the one for your model first, then the techniques that follow." A technique the page ties to one model should be treated as measured on that model and re-checked before using it on another. New since 31 October: Fable 5.2 and Mythos 5.2 are now first in the table. Their row lists differences from earlier models: effort, finishing long tasks, approvals, code ownership, progress updates, subagents, "caution that builds up", instructions written for earlier models, final reports and refusals.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, intro, "Model-specific guidance" and "General principles". Live doc, undated, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes (updated for Fable 5.2). The earlier finding that this is the main reference is in `Writing instructions for Claude.md`, finding 1. **28 December 2026:** The quoted advice is still on the page, which now says it covers Claude 4.6 and later models and Haiku 4.5; Fable 5.2 is still first in its table.
- **Bears on:** Any project should know which model it runs on, and read that model's page. Advice from one model's page is a hypothesis for another model, not a rule (helper's inference).

#### A3. The full map of model pages, and what each one is about
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-lineup, opus-5.5, sonnet-5.5 | see: A8
- **What it says:** From the best-practices table (each row says what differs, usually from that model's predecessor, but the baseline varies: Fable 5.2's row compares with "earlier models", Fable 5's with Opus 4.8, Opus 5's with prior Opus models, and the Opus 4.8 row names no baseline):
  - **Fable 5.2 / Mythos 5.2:** effort, finishing long tasks, approvals, code ownership, progress updates, subagents, caution that builds up, old instructions, final reports, refusals. (See section E.)
  - **Fable 5.1 / Mythos 5.1:** effort levels, finishing long tasks, progress updates, passing thinking blocks back, tool-call batching, search at low effort, formatting, writing density.
  - **Fable 5:** effort, instruction following, progress claims on long runs, memory systems, the `reasoning_extraction` refusal.
  - **Opus 5.5:** effort, prompts written for thinking off, progress updates, refusals, visual inputs.
  - **Opus 5:** response length, progress updates, length of written deliverables, task scope and over-verification, subagents, self-correction.
  - **Sonnet 5.5:** effort, initiative and scope, running without up-front thinking, JSON on reasoning tasks, progress updates, tool use in chat, mid-turn user messages, coding verification, tool calls, visual inputs, refusals.
  - **Sonnet 5:** response length, effort and thinking depth, tool triggering, literal instruction following, design defaults.
  - **Opus 4.8:** the same list as Sonnet 5, plus subagent control.
  - **Haiku 5.5:** effort, search, JSON with your own tools, early stopping in long agent prompts, coding verification, mid-turn user messages, keeping chatbots to their system prompt, refusals.
- **Source:** Prompting best practices, "Model-specific guidance" table. Live doc, read 9 November 2026. I read the Fable 5.2, Fable 5.1 (headings only), Opus 5.5 and Haiku 5.5 pages in full or in part; the rest are described from the table.
- **Kind:** Anthropic docs
- **Current?** Yes. `Current models.md` covers Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1 in depth (31 October). **28 December 2026:** The rows listed here are still in the table, but it is no longer the full map: Opus 5.6 and Sonnet 5.6 have rows of their own (A8).
- **Bears on:** A quick index of where to look when a model behaves oddly in a project.

#### A4. The Overview: have success criteria, a way to test, and a first draft before you tune a prompt
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, evals
- **What it says:** Before prompt engineering, the Overview expects three things: a clear definition of success for the use case, a way to test against it, and a first-draft prompt. If you have no draft, it points to the Cookbook "metaprompt" notebook. It says not every problem is a prompt problem: latency and cost, for example, can sometimes be improved more easily by picking a different model. For hands-on learning it links two tutorials (a GitHub course and a Google Sheets version) and says the GitHub one was written for Claude 3 models, so where the two differ, follow Prompting best practices.
- **Source:** Prompt engineering overview, "Before prompt engineering", "When to prompt engineer", "Prompt engineering tutorial". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** The page is current; the tutorials and metaprompt it links are Claude 3 era (see `Writing instructions for Claude.md`, finding 24, on the metaprompt). **28 December 2026:** The page still says all of this, including the warning that the GitHub tutorial was written for Claude 3.
- **Bears on:** Even for a school project, it helps to write down what a good answer looks like before asking, so there is something to judge the reply against (helper's inference).

#### A5. [Replaced 28 Dec 2026, see A7] The Console's prompt tools: the refreshed Workbench has no saved prompts, versions or evals, and the old one was scheduled to be retired on 17 August 2026
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2026-07-16 | checked: 2026-11-09 | shelf: 120d | about: prompting, api, evals | see: A7
- **What it says:** The help article on the Workbench (the Claude Console's playground) describes a refreshed Workbench built on the public Messages API. You type a user message and an optional system prompt, run it, compare models and settings, add tools or structured outputs, see the raw request, and export it as code. Your drafts stay in your browser, not on Anthropic's servers. It says plainly: "Saved prompts, prompt versions, evals, and prompt sharing aren't part of the refreshed Workbench." The legacy Workbench, where you could save prompts and run evals, is not available to accounts that started using Workbench on or after 16 June 2026, and the July 2026 article says it was scheduled to be retired for all users on 17 August 2026. The article does not mention a prompt generator or prompt improver at all; it describes only editing, rerunning and comparing (helper's reading: improving a prompt there is manual).
- **Source:** How do I use the Workbench?, https://support.claude.com/en/articles/8606378-how-do-i-use-the-workbench, refreshed Workbench section, FAQ and "Workbench (legacy)". Updated 16 July 2026, read 9 November 2026.
- **Kind:** Support article
- **Current?** Yes (July 2026). It replaces the 2024 blog posts about the prompt generator, improver and Evaluate tab. **28 December 2026:** The article has been rewritten: Workbench is now retired and a tool called the playground has taken its place, still without saved prompts or evals (A7).
- **Bears on:** This answers an open question in `Writing instructions for Claude.md` (finding 24 and its gaps) and `Testing changes (evals).md` ("The Console evaluation tool and prompt improver docs now redirect"). Unless a newer page says otherwise, the 2024 Console tools are best treated as gone (helper's inference). To get help writing a prompt, the current first-party routes are asking Claude itself (F6) or writing and testing by hand (H3, H4).

#### A6. Where prompting is taught on Claude Academy
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, ai-fluency | see: A9
- **What it says:** The Academy lessons and tutorials on prompting that I found and read:
  - Claude 101: "Your first conversation with Claude" (a three-part prompt) and "Getting better results" (troubleshooting table, iteration).
  - AI Fluency: Framework and foundations: "A closer look at Description" and "Effective prompting techniques" (six techniques plus asking Claude to improve your prompt), and "The Description-Discernment loop".
  - AI Fluency for builders ("Description & building great things") and AI Fluency for creative work ("Description and Discernment").
  - Building with the Claude API: "Prompt engineering", "Being clear and direct", "Being specific", "Structure with XML tags", "Providing examples" (the same lessons appear in the Bedrock and Google Cloud courses).
  - Introduction to Claude Cowork: "Hand Claude Cowork your first task". Introduction to Claude Tag: "Write a request Claude can work with".
  - AI capabilities and limitations: "Steerability" (why instructions land literally but miss the intent; F12).
  - Tutorials: "Write a prompt your app can ship", "Getting good at Claude: A research-backed curriculum", "Getting started with Claude", "Prompting strategies for financial analysis", "How to select the right effort setting in Claude", and the use case "Explore what Claude can do for you".
- **Source:** Claude Academy search and course pages (https://academy.claude.com/courses/claude-101, https://academy.claude.com/courses/ai-fluency-framework-foundations, https://academy.claude.com/courses/building-with-the-claude-api, and the tutorial list). Read 9 November 2026.
- **Kind:** Academy course lessons and tutorials
- **Current?** Mostly undated. The Claude 101 video is dated December 2025 on its page. The Cowork and Tag lessons and several tutorials are 2026. **28 December 2026:** Claude 101 has been rewritten and its first lesson renamed, and the API course is marked as retiring soon with newer lessons to replace it (A9); the AI Fluency, Cowork and Tag lessons are still there.
- **Bears on:** A reading list. The findings below take the general lessons from each.

#### A7. Workbench is retired; the Console's "playground" replaces it and keeps nothing for you
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, api, evals
- **What it says:** The playground (platform.claude.com/playground) is where developers try a prompt on different Claude models and settings, add tools or structured outputs, see the raw request and copy it out as code. It has example templates. It does not save prompts, versions or history, share prompts or run evals; your current draft stays only in your browser. Workbench, which did save prompts and run evals, is now retired. For old work, the article says to use the export function in the legacy version.
- **Source:** How do I use the playground?, https://support.claude.com/en/articles/8606378-how-do-i-use-the-workbench, dated 19 October 2026. Read in full.
- **Kind:** documented. Anthropic help article on its own product.
- **Current?** Yes. It replaces A5, which described the same address when it was still about Workbench.
- **Bears on:** Keep prompts you want to reuse in a file of your own. For help writing one, ask Claude (F6). (helper's inference)
- **Find on page:** "Workbench is now retired"

#### A8. The map now has pages for Opus 5.6 and Sonnet 5.6, and both say to start from the prompts you have and add only what fixes a problem you see
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-lineup, opus-5.6, sonnet-5.6
- **What it says:** Both pages open with a table that goes from what you notice (for example, writing that is hard to follow) to the fix. Both say to start from your existing prompts and add a sample text only where you see the behavior it treats. The Opus 5.6 page means prompts already running on Opus 5.5; if yours were written for an older model, it says to read the Opus 5.5 page first. Both also give a Claude Code command (`/claude-api update my prompts for…`) that updates your prompts, fixing only what you confirm. Many sample texts come with a stated cost, such as longer replies or other instructions followed less well. The best-practices table now lists eleven model pages; the two new rows:
  - **Opus 5.6:** effort, research and long agent tasks, progress updates, the detail and length of written work, refusals.
  - **Sonnet 5.6:** effort, thinking less, unrequested changes, research and long agent tasks, computer use, progress updates and reports, system prompt rules, formatting instructions, refusals.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Model-specific guidance"; Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6; Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6. The two model pages read in full.
- **Kind:** documented. Anthropic on its own models; the pages are written for apps that call the API.
- **Current?** Yes. It brings A3 up to date; the other rows of A3 are unchanged. What the pages say in detail is in `Current models.md`, section J for Opus 5.6 and section K for Sonnet 5.6.
- **Bears on:** When a new model arrives, don't rewrite working instructions. Use them, note what goes wrong, then look that up. (helper's inference)
- **Find on page:** "the detail and length of written work"; "Only fix behavior that I confirm"; "Run your existing prompts first"

#### A9. The Academy's prompting lessons have moved: Claude 101 is rewritten and the API course is retiring
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, ai-fluency, api
- **What it says:** Claude 101 now has nine lessons; the two on prompting are "Start your first conversation" (F13) and "Getting better results" (F14). "Building with the Claude API", which holds five prompting lessons, now carries a notice that it is retiring soon and points to four newer courses: Claude Platform 101, Tool use with the Messages API, Introduction to evals, and Give Claude the right context. No date is given. Three short tutorials now teach the basics of an app's prompt: "Write a prompt your app can ship" (H1), "Add examples to a prompt" (H7) and "Structure a prompt with XML tags".
- **Source:** Claude 101, https://academy.claude.com/courses/claude-101; Building with the Claude API, https://academy.claude.com/courses/building-with-the-claude-api; Structure a prompt with XML tags, https://academy.claude.com/tutorials/structure-a-prompt-with-xml-tags. Course pages and the tutorial read in full.
- **Kind:** documented. Anthropic's own course pages.
- **Current?** Yes. It updates the list in A6. That the three tutorials take over from the old lessons is the helper's reading; the notice names only the courses.
- **Find on page:** "Start your first conversation"; "This course is retiring soon"; "Wrap each part of your prompt"

### B. The core techniques, and what is new or easy to miss

`Writing instructions for Claude.md` (findings 2 to 9) already covers: be clear and direct and the colleague test; give the reason behind a rule; say what to do, not what not to do; match the prompt's style to the output; examples (3 to 5 in tags); XML tags; one-sentence roles; long material first and the question last. `Writing quality.md` covers formatting and writing style. This section adds only what those files leave out.

#### B1. If you want more than the bare minimum, ask for it, and add modifiers that ask for quality
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting
- **What it says:** Claude does what was asked. If you want more than the task strictly needs, say so rather than hoping it infers it. The page's example: a bare request to create an analytics dashboard versus the same request plus asking for as many relevant features and interactions as possible and going beyond the basics (sample text). The migration section repeats this: describe exactly what you want to see, add modifiers that ask for quality and detail, and ask outright for things like animations or interactive parts.
- **Source:** Prompting best practices, "Be clear and direct" (example: creating an analytics dashboard) and "Migration considerations", items 1 to 3. Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes, all current models. Claude Code's page says the same in other words: Claude tends to build the smallest thing that satisfies the request, and telling it to *be ambitious* still helps (see `Writing instructions for Claude.md`, finding 20). **28 December 2026:** Still on the page, dashboard example included; the Opus 5.6 page gives a measured case of the same thing (E8).
- **Bears on:** For a project deliverable (a poster, an app screen, a study guide), say how full and polished you want it. A short request gets a short, safe answer (helper's inference).

#### B2. Asking Claude to suggest gets suggestions; telling it to change gets changes
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting
- **What it says:** Current models follow wording closely. If you ask whether Claude can suggest some changes, it will sometimes only suggest them, even when you meant for it to make them. To get action, say it as an instruction (the page's samples: change this function to improve its performance; make these edits). The page gives two optional system-prompt blocks (sample text): one makes Claude act by default and infer the most useful action, the other makes it hold back and only research or recommend until told to act.
- **Source:** Prompting best practices, "Tool usage" (example: explicit instructions, and the two sample blocks). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. **28 December 2026:** The page still says this, with the same samples, and the rewritten Claude 101 lesson makes the same distinction between asking a question and handing off a task (F13).
- **Bears on:** In a folder-based project, asking what Claude would change in an essay and telling it to revise the essay ask for different things. Pick the verb that matches what you want (helper's inference).

#### B3. Long documents: wrap each one in tags with its source, and ask Claude to pull quotes first
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, long-context, citations
- **What it says:** For inputs over about 20,000 tokens, the page's sample puts several documents inside `<documents>`, each in a `<document index="n">` with `<source>` and `<document_content>`, then the request below. A second sample has Claude first copy the relevant quotes into `<quotes>` tags and then work only from them. The page says quoting first helps Claude focus on the relevant parts and ignore the rest.
- **Source:** Prompting best practices, "Long context prompting" (example multidocument structure; example quote extraction). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The placement point (long material first, question last) is already in `Writing instructions for Claude.md`, finding 9, and `Long chats and context.md`, finding 24. **28 December 2026:** The page still has both samples; a 2023 Anthropic test, on models since retired, is the measurement found behind quoting first (B9).
- **Bears on:** Research projects (a history paper with many sources): label each source and ask for the quotes before the analysis, so claims can be traced back (helper's inference).

#### B4. Research tasks: say what a good answer is, ask for cross-checking, and ask for competing hypotheses
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, search
- **What it says:** For research, the page gives three steps: define what a successful answer looks like; ask Claude to check information across several sources; and for complex research, use a structured approach. Its sample text asks Claude to develop several competing hypotheses, track its confidence in progress notes, critique its own approach regularly, and keep a hypothesis tree or research-notes file.
- **Source:** Prompting best practices, "Research and information gathering". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. **28 December 2026:** The page still gives the same three steps and the same sample text.
- **Bears on:** Any research project with Claude. A notes file that holds hypotheses and confidence makes the work easier to check and to pick up in a later chat (helper's inference).

#### B5. Prompt chaining is now mostly for when you want to see and check the in-between steps
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, thinking, subagents
- **What it says:** With adaptive thinking and subagents, Claude handles most multistep reasoning inside one request. Splitting a task into a chain of separate calls is still useful when you want to inspect what comes out in the middle, or force a fixed pipeline. The most common chain is self-correction: draft, then review against criteria, then refine, each as its own call so you can log or branch at any point.
- **Source:** Prompting best practices, "Chain complex prompts". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. This replaces the old stand-alone chaining page (A1). The draft-review-refine loop for writing is in `Writing quality.md`, finding 21. **28 December 2026:** The section is word for word what is described here.
- **Bears on:** For a long piece, doing the review as its own step (ideally in a fresh chat or by a fresh reader) lets you see and judge the review before any changes are made (helper's inference).

#### B6. Formatting quirks with ready-made fixes: LaTeX, preambles, and document creation
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, math, design
- **What it says:** Current models write maths in LaTeX by default. If you want plain text, the page gives sample text asking for no LaTeX or MathJax and plain symbols (`/`, `*`, `^`). To skip openers like "Here is…", it suggests a direct line in the system prompt asking Claude to respond without preamble (sample text). For slides, animations and visual documents, it says current models usually get it right first time, and its sample asks for thoughtful design, visual hierarchy and animations where they fit.
- **Source:** Prompting best practices, "LaTeX output", "Document creation", and "Migrating away from prefilled responses" (eliminating preambles). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. **28 December 2026:** All three fixes are still on the page, but on slides and visual documents it claims less than the text above: "usually produce usable output on the first try". For visual work on Opus 5.6, ask for more polish outright (E8).
- **Bears on:** Physics and maths projects: decide whether you want LaTeX (good in documents that render it) or plain text (good for pasting into a plain-text field) and say so (helper's inference).

#### B7. Telling Claude which model it is
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, api, claude-lineup
- **What it says:** If an app needs Claude to name itself or pick a model string, the page gives two sample lines: one saying the assistant is Claude, made by Anthropic, and naming the current model; one telling it which model to default to and the exact model string.
- **Source:** Prompting best practices, "Model self-knowledge". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes (the samples name Opus 5.5). **28 December 2026:** Still on the page; both samples now name Opus 5.6.
- **Bears on:** Only matters when building an app or a script that calls Claude, such as a class project that uses the API.

#### B8. When thinking is off, the word *think* is a sensitive word for Opus 4.5
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, thinking, opus-4.5 | see: D1
- **What it says:** A note on the page says that with extended thinking off, Opus 4.5 is especially sensitive to the word *think* and its variants, and suggests words like *consider*, *evaluate* or *reason through* instead.
- **Source:** Prompting best practices, note at the end of "Leverage thinking and interleaved thinking capabilities". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Named only for Opus 4.5, an older model. Current Opus and Fable models always think (D1), so it rarely applies now. **28 December 2026:** The page still says this, but only of Opus 4.5 with thinking off; the current Opus, Sonnet and Fable models always think.
- **Bears on:** Little, unless a project uses an older model with thinking off.

#### B9. In a 2023 test on long documents, quoting first helped in every comparison, and worked examples helped only when they came from the same document
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2023-09-23 | checked: 2026-12-28 | shelf: 365d | about: prompting, long-context, claude-instant-1.2, claude-2 | see: B3
- **What it says:** Claude Instant 1.2 answered multiple-choice questions about passages buried in stitched-together government documents of roughly 70,000 to 95,000 tokens. Having it pull relevant quotes first helped in every comparison, for a little extra time. Adding correctly answered questions about other parts of the same document helped too, and five beat two; two general-knowledge examples did not seem to help. When the answer sat at the very end of the document, these additions could make things worse. On the stronger Claude 2, only the plain prompt and the combination that had worked best for Claude Instant were compared: it raised the score only from 93.9% to 96.1%, which is 36% fewer errors.
- **Source:** Prompt engineering for Claude's long context window, https://www.anthropic.com/news/prompting-long-context, "Evaluation" and "Results". Read in full as text; the result charts are images and were not read.
- **Kind:** measured. Anthropic testing its own models, on one document source and recall questions only.
- **Current?** Partly. Quoting first is still in today's docs (B3). The point about examples from the document was shown only on models since retired, and today's long-document section doesn't mention it. How much either helps on current models is not known.
- **Bears on:** When questioning Claude about one long source, show it one or two answers you have already checked against that source. (helper's inference)
- **Find on page:** "helpful in all head-to-head comparisons"; "from 0.939 to 0.961"

### C. Prefill: gone, and what replaced it

#### C1. Prefilling Claude's reply is not supported from the Claude 4.6 models on; each old use has a replacement
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, api
- **What it says:** Prefill meant starting Claude's reply for it (for example, with an opening brace for JSON). From the Claude 4.6 models and Claude Mythos Preview on, a prefilled last assistant turn returns a 400 error. Older models still accept it, and assistant messages earlier in a conversation are fine. The page lists each old use and its replacement:
  - **Forcing a format (JSON, YAML, a label):** use structured outputs, or ask the model to match the structure (newer models do this reliably, especially with retries). For classification, use a tool with an enum of allowed labels.
  - **Skipping a preamble:** a direct system-prompt instruction to answer without preamble, or output inside XML tags, structured outputs or a tool call. Strip any leftover preamble in code.
  - **Steering around bad refusals:** clear prompting in the user message is enough now.
  - **Continuing a cut-off reply:** put the last bit of the interrupted text in the user message and ask Claude to continue from there (sample text), or just retry.
  - **Refreshing context in long chats:** put the reminders in the user turn, or supply context through tools or compaction.
- **Source:** Prompting best practices, "Migrating away from prefilled responses" and its five sections; "Migration considerations", item 5. Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. The page's list of current models still includes Claude Haiku 4.5, which is older than the 4.6 models, so by the page's own rule (earlier models still support prefill) Haiku 4.5 is the exception. The newer models (the Claude 5 generation, Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.1 and 5.2) all come after Claude 4.6, so prefill should fail on them (helper's inference from the page's rule). The November 2025 Claude blog still lists prefill as a technique (see "Where sources disagree"). **28 December 2026:** The docs still say this and the rule covers Opus 5.6 and Sonnet 5.6 too; the November 2025 blog post, which the Overview still links to, still teaches prefilling, so ignore that part of it.
- **Bears on:** Chat users can't prefill anyway. For anyone writing code against the API, older tutorials that use prefill need changing.

### D. Thinking and effort, as they bear on prompting

`Current models.md` (section B) covers effort levels, defaults, and how wording nudges thinking. Two points from there matter most for everyday prompting: words like *think hard* or *be thorough* only nudge within the effort level, and prompts that ask Claude to write out its reasoning (for example in `<thinking>` tags) may be refused on Opus 5.5, Fable and Sonnet 5.5. This section adds what is new.

#### D1. On Fable 5.2, prompt lines asking for less thinking don't work; lower the effort instead
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, thinking, effort, fable-5.2, mythos-5.2
- **What it says:** Fable 5.2 and Mythos 5.2 think before almost every reply at `high` effort and above, even a greeting. On Fable 5.1, a line asking it to answer directly without deliberating usually worked. On Fable 5.2, in Anthropic's testing, it did not stop thinking at `medium` or above. The fix is to lower the effort level. The page also says: "Effort barely changes how long the model's replies are." Length and tone are set by the prompt, not by effort. The best-practices page repeats the advice to lower effort rather than prompt for less thinking on Fable 5.2.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Calibrate effort" and "Review instructions written for earlier models" (instructions to think less); Prompting best practices, "Leverage thinking and interleaved thinking capabilities". Live docs, read 9 November 2026. (16 November 2026: that section is now headed "Review prompts and harnesses designed for earlier models".)
- **Kind:** Anthropic docs
- **Current?** New today (Fable 5.2 was released 9 November 2026). `Current models.md`, finding B5, already says think-less wording is unreliable on Sonnet 5.5 and Haiku 5.5. Fable 5.2 now joins them. **28 December 2026:** The page now words the quoted line as effort having little effect on the length of replies, and the rest stands. It is not a rule for every model: Sonnet 5.6's page gives a strongly worded text, to use with low effort, that cut thinking by more than half on chat and coding tasks in Anthropic's testing, though replies can be less thorough and less accurate on long logic problems (`Current models.md`, K2).
- **Bears on:** If replies are slow on simple questions, change the effort setting, not the wording. If replies are too long or too short, change the wording (helper's inference).

#### D2. For Fable 5.2, Anthropic suggests starting at high on the API and mixing levels in one piece of work
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: effort, fable-5.2, mythos-5.2
- **What it says:** On the API, start at `high` (the default) and test `medium` and `xhigh`. `low` suits quick back-and-forth, well-specified tasks and high-volume work such as fast subagents; `medium` suits chat, interactive coding and everyday knowledge work; `high` suits hard coding, research and long unattended runs; `xhigh` is for the hardest long work where a gain has been measured; `max` is for measuring the model's ceiling or the rare task where time and tokens don't matter, and best suits open-ended problems such as scientific discovery and mathematics. Most of the gain is already there at `high`. You can mix levels: plan and iterate at `medium`, then raise effort for the long, unattended part. Lower effort makes early stopping more likely. In the Claude apps, the launch post says Medium is the default.
- **Source:** Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Calibrate effort"; Introducing Claude Fable 5.2 and Claude Mythos 5.2, https://www.anthropic.com/claude-fable-and-mythos-5-2 (9 November 2026), which says Medium is "the default in Claude apps and Claude Code". Read 9 November 2026.
- **Kind:** Anthropic docs; Anthropic news
- **Current?** New today. **28 December 2026:** The prompting page (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) still gives the same levels and the same advice to mix them; a level tuned on another model should be tested again, not carried over.
- **Bears on:** In a project, it can make sense to talk through a plan at the default effort, then raise effort for the long drafting or research step (helper's inference).
- **Find on page:** "plan and iterate with the model at medium"; "the default in Claude apps and Claude Code"

#### D3. Academy: effort is a behavioral signal; lowering it on a strong model often beats switching to a cheaper model
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: effort, limits, model-choice
- **What it says:** Raising effort makes Claude think longer, use more tools and check more of its work before answering; lowering it gives a quicker, more direct pass. In the tutorial's words: "You can think of effort as a behavioral signal for Claude." Effort uses your usage limit, so match it to the task. To save usage, try lowering effort on the newer model before switching to a smaller one: a frontier model at medium often beats an older model at max, and cost per finished task matters more than cost per token. Pick a starting level by the task's shape: low for clear, easy-to-check tasks; the default for bounded pattern-finding; higher for open-ended or high-stakes, hard-to-check tasks. Signs of too little effort: missed instructions, long work wrapped up early. Signs of too much: wordier replies with no better quality, scope creeping past the ask, or talking itself out of a correct answer. Just right: done in one or a few turns.
- **Source:** How to select the right effort setting in Claude, https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat, sections 1 to 5. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated; its menu picture shows Low, Medium, High and Max with High as default, which may not match every current model (Fable 5.2's default in the apps is Medium, D2). The page names model families (Opus, Sonnet) but no model version. **28 December 2026:** The quoted line and the advice are still there; the menu picture now shows five levels, Low to Max with Extra, and no longer marks a default. The page gives no measurements for its claim about older models.
- **Bears on:** Effort is part of the prompt in practice: the same words get different work at different effort levels (helper's inference).

### E. The new Fable 5.2 page, and other model-page items not in the earlier files

#### E1. Fable 5.2: when you approve a step, say exactly what you're approving, not just *continue*
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, permissions, fable-5.2
- **What it says:** When you tell the model to keep going, say clearly what you want instead of sending a bare *continue*. The page's example is a reply that names the action (yes, run the migration on the staging database) instead of *go* or a thumbs-up. Approval rules in a system prompt should name the exact actions they cover, because the model applies them as written. In one test, a rule that listed sending messages to people outside the conversation as needing approval made the model hold back about half of its routine requests to colleagues.
- **Source:** Prompting Claude Fable 5.2, "Approvals" (under "Finish the whole task"). Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New today; written for Fable 5.2. **28 December 2026:** The Approvals section still says this, including the test where about half of routine requests to colleagues were held back.
- **Bears on:** A good everyday habit on any model: when Claude asks whether to go ahead, answer with what you're saying yes to. Rules that say to ask before doing something should name that thing precisely (helper's inference for models other than Fable 5.2).

#### E2. Fable 5.2: cautious rules pile up in notes and memory, and the model follows them closely
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, memory, permissions, fable-5.2 | see: Current models H5
- **What it says:** Cautious instructions build up wherever context carries over: memory, notes, instruction files and messages between agents. Fable 5.2 follows them closely, so it may ask for approvals it doesn't need or hold back routine work. Anthropic's fixes, each with a test: remove notes you no longer need (one old "never retry" note among a dozen cut retries from nearly always to about four in ten); name the steps that need no approval (a general "act more freely" line changed nothing, but naming retries raised them from almost none to about half); check what reviewer agents attach; and write the exception into the rule itself rather than in a separate line (that raised taking an approved step from about one in ten to about nine in ten). The page says a few early testers saw this behavior, mostly where several agents work together, and it ends by saying to keep your own confirmation step for risky or irreversible actions.
- **Source:** Prompting Claude Fable 5.2, "Keep caution from piling up". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New today. The page says earlier models follow such instructions too, but in one setup only Fable 5.2 held back. **28 December 2026:** The four fixes are still on the page, but the test figures given above were taken off it by 16 November and should not be quoted as current.
- **Bears on:** Any long-running project with rule files, memory or notes. Every never-rule should carry its scope and reason, and its exceptions should sit inside the rule. Old cautions whose reason has passed should be retired (helper's inference, extending the page beyond agent harnesses).
- **Re-checked 16 November 2026 (built-in browser page text):** "Keep caution from piling up" no longer gives test figures: the never-retry ("about four in ten"), act-more-freely and exception-in-the-rule ("about one in ten to about nine in ten") numbers above are not on the page. It keeps four steps (remove notes you no longer need; name the steps that need no approval; check your validation steps; be explicit about exceptions, since an instruction with "never" is treated as absolute) and says Anthropic saw the pile-up in early testing, mostly when several agents worked together. The figures above are what the page said on 9 November 2026; for the current page see `Current models.md` H5.

#### E3. Fable 5.2: review instructions written for earlier models, including style rules and the treat-that-answer-as-done lines
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, instructions, writing, fable-5.2
- **What it says:** When moving to Fable 5.2, the page lists instructions to reconsider:
  - standing instructions to delegate to subagents;
  - a token budget that the harness writes into the prompt text (on coding tasks at `high` and `xhigh` effort, removing a large one cut cost with equivalent performance; this is about prompt text, not the API's beta task-budgets feature, which the testing didn't cover);
  - code that edits earlier turns;
  - the two treat-that-answer-as-done sentences from the Opus 5.5 page (on Fable 5.2 they cut thinking on follow-ups but made the model far less likely to point out mistakes in earlier answers);
  - lines asking it to think less (D1);
  - style rules: Fable 5.2 follows style rules closely, so a hard limit such as one instruction per sentence in 20 words or fewer can make its prose choppy;
  - cautions that have built up (E2): delete those whose reason no longer holds, and rewrite absolute rules to state their scope and reason. If a system is stuck, consider restarting with trimmed memory and notes, keeping a copy of the originals.
- **Source:** Prompting Claude Fable 5.2, "Review instructions written for earlier models" and "Where to start". Live doc, read 9 November 2026. (16 November 2026: that section is now headed "Review prompts and harnesses designed for earlier models".)
- **Kind:** Anthropic docs
- **Current?** New today. **28 December 2026:** Every item is still on the page except the advice to keep a copy of the originals, which is still sensible.
- **Bears on:** Any project whose rules were written for Opus 5.5 or Fable 5.1 and might now run on Fable 5.2. Hard numeric style rules (sentence-length caps) are a specific risk to writing quality (helper's inference).
- **Re-checked 16 November 2026 (built-in browser page text):** the section is now headed "Review prompts and harnesses designed for earlier models". Its bullet on rules, notes and memories now reads "delete cautions whose reason no longer holds, and rewrite absolute rules with their scope and reason", and says to consider restarting a stuck system with its memory and notes trimmed; it no longer mentions keeping a copy of the originals.

#### E4. Fable 5.2: a ready-made instruction for final reports a low-context reader can follow
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, writing, fable-5.2
- **What it says:** After long work, the person reading Claude's final report usually hasn't seen the tool calls or files behind it. The page's sample system-prompt text (headed *Communicating clearly*) asks Claude to write for an intelligent but low-context reader: self-contained messages, key points in the first few sentences, no undefined references early on, plain words in full sentences, no made-up terms or abbreviations, mostly in the style of ASD-STE100 Simplified Technical English (short sentences, one idea each, active voice, the same word for the same thing), prose where ideas connect and bullets only for separate items. In testing it made reports less dense, and on some tasks shortened sentences.
- **Source:** Prompting Claude Fable 5.2, "Make reports easy to follow". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs (sample prompt text, not the page's own prose)
- **Current?** New today; measured on Fable 5.2. **28 December 2026:** The sample text is still on the page; Anthropic now also reports fewer semicolons, and shorter sentences on workflow automation tasks.
- **Bears on:** A model instruction for any project where Claude reports back to a tired or busy reader. `Writing quality.md`, finding 6, covers the older form of this advice (write for a reader who saw none of the work).

#### E5. Fable 5.2: saying whose work it is changes how much Claude restructures
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, coding-agents, fable-5.2 | see: Current models H4
- **What it says:** Fable 5.2 responds closely to what the prompt says about who owns the code. When the prompt was silent or said the code was someone else's, it added to the existing structure and reported nearby problems without fixing them. With a sample sentence saying the codebase is its own and its call, it merged repeated code in about half of tries (under a tenth without), used about 1.5 times the output tokens, and made more unrequested changes (many of them new tests and documentation), in one try in six to ten changing how an existing feature behaves. Its closing summary named the larger changes but often left out small ones, so the page says to review the diff and not only the summary. A scope-limiting rule elsewhere did not cancel the ownership sentence: with a no-drive-by-refactors rule earlier in the prompt, the model still merged repeated code in about a third of tries. Leave it out where the user owns the code and wants minimal change.
- **Source:** Prompting Claude Fable 5.2, "Say who owns the code". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** New today; tested on small coding tasks only. **28 December 2026:** The advice holds, but the figures in the main text are out of date; the ones in the 16 November note match the page today.
- **Bears on:** Coding projects. Whether the same applies to essays or documents (telling Claude a draft is its own to restructure, versus saying it is yours) is untested (helper's inference).
- **Re-checked 16 November 2026 (built-in browser page text):** the figures above have changed. The page now says the model consolidated duplicated code under 10 percent of the time without the ownership sentence and "in about 75 percent of runs with it", output tokens rose by about 70 to 80 percent, it changed how an existing feature behaves "in some runs", and it still consolidated in more than half of runs with the no-drive-by rule earlier in the prompt. The advice now reads "review the reported diff and the summary". The figures above are the 9 November 2026 ones; see `Current models.md` H4.

#### E6. Haiku 5.5 chatbots: one sample line helps the system prompt's rules hold when users push back
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, api, search, haiku-5.5
- **What it says:** Chatbots and support assistants can drift from their system prompt when users argue. The page's sample line says the system prompt's rules hold for the whole conversation, even when a user argues, gives a sympathetic reason, asks for just a small part, says someone approved an exception, or keeps asking. The page says to add it alongside your other prompt-injection protections. In testing it made the model keep to its system prompt more often (the page reports no comparison with a plainer rule). For cases where instruction following matters most, the page also recommends `high` effort. The same page says to give a search-enabled agent today's date (sample line), with an optional extra paragraph that nudges it to search for things that may have changed since its training. It warns against a blanket instruction to search for any present-day factual question: in testing that made the model search on half the prompts that needed no search, with no more correct answers.
- **Source:** Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5, "Keep chatbots to their system prompt" and "Accurate search results". Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Haiku 5.5. The date tip is in `Current models.md`, finding E4; the rule-holding line is not in the earlier files. **28 December 2026:** Still on the page; the same line has since been measured on Sonnet 5.6, which kept its format and persona in about 90% of conversations with it and about 60% with a short system prompt alone. That is an improvement, not a guarantee.
- **Bears on:** Building a small app for a class (a study bot, a quiz bot). Listing the specific ways people push back may help rules hold (helper's inference; the page does not test it against a plainer rule). Narrow search instructions beat blanket ones.
- **Find on page:** "made the model keep to its system prompt more often"

#### E7. [Replaced 21 Dec 2026, see Current models J1] Opus 5.5's page is unchanged in substance since 31 October
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-11-09 | shelf: 120d | about: prompting, opus-5.5 | see: Current models J1
- **What it says:** The Opus 5.5 page still covers: effort calibration (medium default); prompts written for thinking off; unattended runs that stop early (with a sample paragraph naming four kinds of unwanted stop); refusals; progress updates; exploring context across apps; time signals; thinking instructions in chat; marking pasted text with `<pasted_content>` tags; tools for visual inputs; and frontend defaults. I found no new section.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 9 November 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Covered in `Current models.md` (A2, B6, C6, D3) and `Working with the person.md`. **28 December 2026:** Opus 5.6 replaced Opus 5.5 and has its own page; the 5.5 page is still up, and the new page says to read it first if your prompts were written for a model older than 5.5.
- **Bears on:** No change to earlier findings.

#### E8. Opus 5.6 keeps visuals simple unless you ask for more, and writes shorter than Opus 5.5; one short line improved most visuals
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, design, writing, opus-5.6
- **What it says:**
  - **Visuals.** On webpages, artifacts and 3D scenes it does simple work by default. Adding "Make visuals look better." to the request improved most results in Anthropic's testing, illustrations and graphics above all. It used about 15 to 40% more output and took considerably longer.
  - **Writing.** It is more concise than Opus 5.5 and, rarely, too terse for detailed work such as a legal review. A sample text tells it to set no length target and never to shorten by leaving points out. That made legal work more complete, but legal and research answers came out 25 to 35% longer and cost 15 to 25% more, so the page says not to add it by default.
- **Source:** Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, "Ask for more polished visual work" and "Ask for full detail in written work". Read in full.
- **Kind:** measured. Anthropic testing its own model; it doesn't say how many tasks or who judged them.
- **Current?** Yes, for Opus 5.6. It is B1 with numbers attached. The page's other points are in `Current models.md`, J1.
- **Bears on:** For a poster, slides or a web page, say that looks matter. For notes or a report that has to be complete, say that nothing may be left out. (helper's inference)
- **Find on page:** "Make visuals look better"; "25–35 percent longer"

### F. Everyday habits for chat and Cowork

#### F1. [Replaced 28 Dec 2026, see F13] A first prompt has three parts: set the stage, define the task, set the rules
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2025-12 | checked: 2026-11-09 | shelf: 120d | about: prompting, claude-app | see: F13
- **What it says:** Claude 101 says to write to Claude "as if you were talking to a coworker": naturally, concisely, conversationally. Before a conversation, think about three things. Setting the stage: your role, your goal, context Claude should know. Defining the task: the action (write, analyse, build). Specifying rules: style, tone, and examples you can attach. Its sample prompt (sample text) has a marketing lead asking for a market report for a Series A pitch deck, with web research and citations, as a professional report of up to five pages with named sections. Upload files for context. Settings has a place for standing "Instructions for Claude".
- **Source:** Your first conversation with Claude (Claude 101), https://academy.claude.com/courses/claude-101/your-first-conversation-with-claude, "Writing effective prompts", "Putting it together", "Adding context". Video published December 2025 (per the page); read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** The text is current enough. The video's model advice (Sonnet as recommended default) is older than today's advice to start with Opus 5.5 (see "Where sources disagree"). **28 December 2026:** Claude 101 has been rewritten: this lesson and its three-part checklist are gone, and the new one teaches four steps (F13). The old checklist does no harm.
- **Bears on:** A simple checklist before any first message in a new project chat.

#### F2. Give context the way you'd brief a person: who you are, why you're asking, how you'll use the answer
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: prompting
- **What it says:** The AI Fluency lesson's first technique is to be specific about what you want, why you want it, and (which it calls the most surprising part) who you are. Its worked sample (sample text) turns a vague climate-change question into a request for three impacts on tropical farming with recent examples, from someone with an ecology degree preparing for a job interview at a research lab. Common mistakes it lists: assuming Claude can read your mind, packing several unrelated tasks into one prompt or chat, being vague about what success looks like, and not giving feedback on earlier replies. The use case "Explore what Claude can do for you" adds: share your actual documents, not just your title, and say what takes up your time.
- **Source:** Effective prompting techniques (AI Fluency: Framework and foundations), https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques, first technique and the recap of patterns and mistakes; Explore what Claude can do for you, https://academy.claude.com/use-cases/explore-what-claude-can-do-for-you, "Tricks, tips, and troubleshooting". Undated, read 9 November 2026.
- **Kind:** Academy course lesson; Academy use case
- **Current?** Undated. The lesson itself says techniques change as models improve, while the principles stay. **28 December 2026:** The transcript still has all of this, and it does not depend on a model.
- **Bears on:** For a school project, telling Claude your level, the class, the teacher's requirements and the deadline is the who-you-are-and-why part (helper's inference).

#### F3. Say what done looks like, and state the outcome rather than the steps
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-15 | checked: 2026-12-28 | shelf: 120d | about: prompting, delegation, claude-code
- **What it says:** The help article on prompting in Claude Code lists seven habits. The most general ones: say what you want and why and let Claude work out where ("Tell it what you want and why, and let it figure out where"); say what "done" looks like up front (its examples: tests pass, matches the style of the other handlers, no new dependencies), because stated acceptance criteria are more efficient than several rounds of revision; give errors word for word; and keep one task per conversation. The Claude Tag lesson says the same for any delegated job: shift from step-by-step thinking to outcome thinking, state the goal and why, what a good result looks like and where it will go, add only the steps you care about, say what to prioritise, and build in a way to check the work (a rubric, linked sources, or keeping what Claude verified apart from what it inferred).
- **Source:** Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts, part 2 (updated 15 April 2026); Write a request Claude can work with (Introduction to Claude Tag), https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with, steps 1 and 2. Read 9 November 2026.
- **Kind:** Support article; Academy course lesson
- **Current?** The help article is dated April 2026; the Tag lesson is undated, 2026 by content (helper's inference). Claude Code's best-practices page agrees: name the file, the symptom and what fixed looks like (see `Working with the person.md` and `Writing instructions for Claude.md`, finding 20). **28 December 2026:** Both pages still say this; the Claude Code article has not changed since April 2026.
- **Bears on:** The single habit that most often saves a round of corrections, in any project: one sentence on what a finished, good result is (helper's inference).

#### F4. Cowork prompts: name the deliverable, the inputs and the nuance only you know
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, cowork, delegation
- **What it says:** A good Cowork prompt does three things: names the deliverable (format and length, such as a one-page brief); names the inputs (which folder, channels, dates, apps); and names the specifics or nuance Claude can't see (the lesson's sample: base, best and worst cases that account for three new locations opened last year). The lesson admits this is more up-front work than chatting, but more of the back-and-forth happens before Claude starts. When Claude goes off track mid-task (wrong source, format or tone), interrupt and steer rather than waiting and regenerating. Review the result as you would a draft from someone you trust but don't fully know yet: does it meet the real objective, are the facts right, does anything look made up? If it's mostly right, ask for changes; if it's wrong in a load-bearing way, the prompt was missing a load-bearing piece of context. In its words: "You're delegating the work, not the judgment."
- **Source:** Hand Claude Cowork your first task (Introduction to Claude Cowork), https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop, "Delegate your first task", "Steer mid-task", "Review the finished deliverable". Undated; 2026 by content (helper's inference), read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; 2026 by content (helper's inference). The clarifying-questions part of this lesson is in `Working with the person.md`. **28 December 2026:** The lesson still says this, and the quoted line is in the video transcript; most new tasks now run in the cloud unless they use your own computer.
- **Bears on:** Folder-based projects: point Claude at the exact files and folders, and give the one or two facts it can't find in them.

#### F5. Ask Claude to ask you questions first, or to interview you when you don't know what you want yet
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-app
- **What it says:** The "Getting started with Claude" tutorial says that if anything in your request is unclear, you can ask Claude to ask you questions before it starts, and that "Your first prompt doesn't have to be perfect": if the answer isn't right, say so and Claude adjusts. The use case "Explore what Claude can do for you" has a sample follow-up (sample text) asking Claude to interview you about a problem when you're not sure how to frame it. The same page suggests using Claude as a thinking partner when stuck, for example asking it to help you think a decision through or to say what you are not considering (sample text). For bigger or ambiguous jobs, the Tag lesson suggests asking for an outline of the plan first, or, for exploratory work, saying so and letting Claude propose a few directions before choosing.
- **Source:** Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude, "Your first prompt"; Explore what Claude can do for you, "Follow up prompts" and "Tricks, tips, and troubleshooting"; Write a request Claude can work with, step 2. Undated, read 9 November 2026.
- **Kind:** Academy tutorial; Academy use case; Academy course lesson
- **Current?** Undated; 2026 by content (helper's inference). The interview-me-until-you-can-write-the-spec pattern, question limits and question order are in `Working with the person.md`. **28 December 2026:** All three pages still say this, and the rewritten Claude 101 lesson now also suggests having Claude ask you questions.
- **Bears on:** At the start of a new project, letting Claude ask questions first is a cheap way to surface what it doesn't know.

#### F6. Ask Claude to help write the prompt itself
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-app
- **What it says:** The AI Fluency lesson calls this its secret weapon: "Perhaps the most powerful technique is asking Claude to help improve your prompt." Describe your goal or situation and ask Claude to write or sharpen the prompt (its sample text asks Claude to help craft an effective prompt for a stated goal). It adds that models vary most on this, so try more than one. "Getting started with Claude" gives a sample that combines this with F5: ask Claude to question you about what you're trying to do, then write you a better prompt. The best-practices page adds that you can ask Claude to check your examples for relevance and variety, or generate more from a starting set.
- **Source:** Effective prompting techniques (AI Fluency), "secret weapon" passage; Getting started with Claude, "Asking Claude about Claude"; Prompting best practices, "Use examples effectively" (tip). Read 9 November 2026.
- **Kind:** Academy course lesson; Academy tutorial; Anthropic docs
- **Current?** Current. With the Console prompt generator gone (A5), this is the main first-party route to help with a prompt. **28 December 2026:** The quoted line is in the video transcript, and the playground that replaced Workbench offers no prompt generator either (A7).
- **Bears on:** Writing a prompt for a helper Claude, a recurring task or a class app: have Claude draft it from your goal, then test it (helper's inference).

#### F7. For big or high-stakes tasks, ask for the plan first and go step by step
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, delegation, finance
- **What it says:** The financial-analysis tutorial's general lessons:
  - **State your end goal upfront**, so Claude can suggest an approach.
  - **Ask for a plan before the work** (its sample asks Claude to list the data, calculations and assumptions it will use and then wait for review). Reviewing the plan catches problems before time is spent.
  - **Go step by step with checkpoints:** have Claude show the first results before the next step, so errors are caught early rather than buried in a black-box answer.
  - **Build up in stages:** first get the data and see what's available, then calculate, then compare.
  - **Ask what Claude can access** before relying on a source.
  - **Request only what you need:** a narrow request gives a cleaner result than asking for everything.
  - **Replace vague words with criteria:** words like good or strong mean different things to different people, so give thresholds.
  - **Keep big jobs in small batches**, use the same terms throughout, save prompts that worked as templates, and ask for sources when accuracy matters.
- **Source:** Prompting strategies for financial analysis, https://academy.claude.com/tutorials/prompting-strategies-for-financial-analysis, "Core Prompting Principles", "Structuring Complex Analyses", "Common Issues and Solutions", "Tips for Efficient Prompting". Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated, no model named. The examples are financial; only the general lessons are taken here. **28 December 2026:** The page still gives all of these tips, and none depends on a model.
- **Bears on:** Research or data projects (a physics lab analysis, a history source review): plan first, check the first step, then continue (helper's inference). Claude Code's equivalent is Plan Mode (help article in F3, tip 3).
- **Find on page:** "Let me review before you proceed"

#### F8. Iterate: treat the first reply as a draft, give specific feedback, and correct only what is wrong
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-app
- **What it says:** Claude 101's section on the iteration mindset: your first prompt rarely gives a perfect result, so treat it as the start of a conversation. "Treat first drafts as starting points." Give specific feedback (its contrast: asking to make it shorter is fine, but asking to cut the first two paragraphs and make the conclusion more action-oriented is better). The first-conversation lesson lists ways to follow up: ask for more detail or another angle, say what you liked and didn't, or redirect it by saying you were asking about something else. You can also edit and resend your own message with the pencil icon instead of adding a new one. The Claude Code help article adds: you don't need to rephrase the whole request; say what is wrong and Claude keeps everything else and adjusts only that point (that this carries over to chat is the helper's inference). The AI Fluency lesson adds asking for variations (three versions), a different format, or how confident Claude is.
- **Source:** Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results, "Common challenges" table and "The iteration mindset"; Your first conversation with Claude, "Iterating on Claude's responses"; Give Claude context (support), "Correct it like a colleague"; Effective prompting techniques (AI Fluency), troubleshooting passage. Read 9 November 2026.
- **Kind:** Academy course lessons; support article
- **Current?** Current. `Working with the person.md` already covers the Claude 101 iteration points briefly; the pencil-edit tip, the correct-only-what-is-wrong wording and the variations/confidence tips are new here. **28 December 2026:** Claude 101 has been rewritten, so its quoted line and the pencil-icon tip are no longer there, but the new lessons still say to treat the result as a first draft and give specific feedback (F13, F14).
- **Bears on:** Feedback on drafts in any project: point to the exact part and say what to change, rather than asking to make it better.

#### F9. When to start over in a new chat
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, context, claude-code | see: F14
- **What it says:** Claude 101: if a conversation has gone off track, sometimes it's faster to open a new chat with a clearer prompt than to redirect. The AI Fluency lesson agrees: a fresh conversation sometimes beats correcting one that has gone astray. Claude Code's best practices give a rule of thumb: after two failed corrections, clear the session and write one better prompt that folds in what you learned, because a third correction mostly adds to a conversation already holding two failed attempts.
- **Source:** Getting better results (Claude 101), "The iteration mindset"; Effective prompting techniques (AI Fluency), https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques, video transcript; Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Steer the session". Read 9 November 2026.
- **Kind:** Academy course lessons; Anthropic docs
- **Current?** Already in `Long chats and context.md`, findings 13 and 19; listed here so the prompting map is complete. **28 December 2026:** Holds in part: two of the three sources still say it. The Claude Code page (https://code.claude.com/docs/en/best-practices) keeps the two-corrections rule, and the AI Fluency video transcript (https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques) still says a fresh conversation sometimes works better than correcting one that has gone off track. That sentence shows only after choosing "Transcript" on the page, so the script can't see it. The Claude 101 part is out of date: the rewritten lesson (https://academy.claude.com/courses/claude-101/getting-better-results) says you don't have to start over when a result misses, and to steer instead (F14). The two can be combined: steer first, and open a new chat when two corrections have failed.
- **Bears on:** No change to earlier findings.
- **Find on page:** "a third correction mostly adds to a conversation"

#### F10. Set the terms of the collaboration, not just the task
- **Track:** status: current | by: Anthropic (Kristen Swanson and others) | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 365d | about: prompting, ai-fluency, personality
- **What it says:** Only about 30% of conversations in Anthropic's AI Fluency Index say how Claude should interact. The report suggests adding lines such as asking Claude to push back on wrong assumptions, to walk through its reasoning before the answer, or to say what it's uncertain about (sample text). The AI Fluency "Description" lesson calls this "performance description": decide what kind of thinking partner you need (narrowing to an answer or exploring options; challenging you or following your lead; detailed or concise; explaining or just answering).
- **Source:** Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index, "Developing your own AI fluency" (published 23 February 2026); A closer look at Description (AI Fluency), https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Read 9 November 2026.
- **Kind:** Research (Academy tutorial); Academy course lesson
- **Current?** 2026 report, one week of January 2026 data, correlational. `Working with the person.md` already reports the 30% figure. **28 December 2026:** The report and the lesson are unchanged. Of its three sample lines, avoid the one asking Claude to walk through its reasoning first: the Opus 5.6 and Sonnet 5.6 pages say prompts like that can be refused.
- **Bears on:** A one-line note on how to work with you at the top of a project's instructions (helper's inference). Note one tension: asking Claude to write out its reasoning may be refused on some current models (`Current models.md`, B7); asking it to explain its answer briefly is fine.
- **Find on page:** "In only 30% of conversations do users tell Claude"; "concise or detailed, challenging or supportive"

#### F11. What getting good at Claude looks like: iterate in chat, state the goal clearly in Cowork and Claude Code
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: ai-fluency, prompting, claude-code, cowork
- **What it says:** Anthropic extended its AI Fluency Index to Claude Code and Cowork (over 50,000 conversations, 11 behaviors). Each product has a signature move, the habit that most lifts the others. "In Chat, the signature move is iterating." In Claude Code and Cowork, it is clarifying the goal before Claude starts. People who state the goal clearly also specify format more often and break tasks down better. "Description" skills (examples, tone, interaction style) grow with practice on their own. Checking Claude's work ("Discernment") does not grow with experience and has to be taught. The tutorial's suggested routine: learn the signature move, then move along the "Description spectrum" from shaping one reply (iterate, add context, upload a file) to shaping every reply (a Project, a CLAUDE.md, a scheduled workflow), with a check that questions the output at every step. Sample checks: is the response actually usable; read the thinking; ask Claude what it assumed; ask what would make the output wrong.
- **Source:** Getting good at Claude: A research-backed curriculum, https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum, all sections. Undated (after February 2026, since it extends the Index), read 9 November 2026.
- **Kind:** Academy tutorial (research summary)
- **Current?** Undated; 2026 by content, since it extends the February 2026 Index (helper's inference). Not in the earlier files. **28 December 2026:** The page still says this and names no model; the links between habits are correlations, not proof that one causes the other.
- **Bears on:** For agentic work in a folder, the first message (the goal) matters most. For chat, the follow-ups matter most. In both, build in a habit of questioning the output (helper's inference).

#### F12. When an instruction is followed to the letter but misses the point, restate the goal, not the instruction
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: prompting
- **What it says:** Claude follows instructions by continuing a pattern, so there is always a gap between the words typed and the intent behind them. The lesson's example: asked for a punchy summary under 100 words, Claude met both limits but cut the one qualified finding the person needed. Control is tightest for short, concrete, checkable instructions (a table, a word limit, a schema) and loosest for long chains of reasoning and abstract asks (be insightful). Its advice: state the goal alongside the steps or format; break long chains with checkpoints that show an intermediate result before Claude goes on; when an instruction lands literally but uselessly, restate the goal rather than repeating the instruction louder; and keep concrete, checkable instructions near the task. In its words: "Short and checkable beats long and ambiguous."
- **Source:** Steerability (AI capabilities and limitations), https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability, video transcript, key takeaways and "The Goal Rewrite" exercise. Undated, read 9 November 2026 (re-opened after the checker pointed to it).
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level, no model named. **28 December 2026:** The quoted line and the example are both in the video transcript.
- **Bears on:** Feedback loops in any project: if Claude obeyed a request (shorter, more formal) but the result is worse, the request probably named a format when the real problem was the goal. Saying the goal fixes it more often than a stronger version of the same instruction (helper's inference).

#### F13. Claude 101 now teaches four steps: set the goal, bring the context, refine the draft, verify the result
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-app, delegation, accuracy
- **What it says:** How you ask also decides what you get: a question gets advice, a task gets finished work, and "Talk this through with me before you make anything" gets a conversation. Then four steps:
  - **Goal:** name the result and what it has to achieve, and say what good looks like, such as its length or what comes first.
  - **Context:** attach or connect the files, and add what only you know, such as why this matters now. Even one sentence can help.
  - **Refine:** treat the result as a first draft even when it looks complete. Say what works as well as what doesn't, so Claude has something to copy.
  - **Verify:** check facts against the source, ask what was left out, and ask what it assumed. Check harder when more depends on it.
- **Source:** Start your first conversation (Claude 101), https://academy.claude.com/courses/claude-101/your-first-conversation-with-claude. Undated. Read in full, with the video transcript.
- **Kind:** documented. Anthropic's beginner course; advice, with no test behind it.
- **Current?** Yes. It replaces F1, the older version of this lesson, and adds a step F1 lacked: checking the result.
- **Bears on:** A first message for schoolwork: what you need, how it will be marked, the files, and the one thing the files don't say. (helper's inference)
- **Find on page:** "Even one sentence can help Claude"

#### F14. When a result misses, the kind of miss tells you what to add
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-app, ai-fluency, accuracy
- **What it says:** The rewritten Claude 101 lesson says that a miss is a cue to steer, and that you don't have to start over. If you aren't sure what good looks like, ask for a few versions and react to them. If you keep giving the same feedback, have Claude turn it into a skill. It goes through four misses:
  - **Too generic:** you probably left Claude a decision you had already made. Tell it your decisions.
  - **Wrong format or focus:** it lacks something in your head or your files. Give the goal, the background and what good looks like.
  - **Sounds right but is wrong:** ask where it came from. In the example it was last year's handbook, and the fix was to give Claude the new one.
  - **Claims more than you can stand behind:** point to those lines and ask for something plainer.
- **Source:** Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated. Read in full, with the video transcript.
- **Kind:** documented. Anthropic's beginner course; the cases are invented examples.
- **Current?** Yes. It replaces the troubleshooting table that F8 cites. On starting over, it is more relaxed than Claude Code's rule of a fresh start after two failed corrections (F9).
- **Find on page:** "you don't have to start over or give up"

### G. "Description" in Anthropic's AI Fluency courses: how to describe a task

Another research file covers the whole AI Fluency framework. This section covers only how it says to describe tasks.

#### G1. Describe three things: the product, the process and the performance
- **Track:** status: current | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: prompting, ai-fluency
- **What it says:** Description is more than writing clever prompts. It covers explaining tasks, asking questions, giving context, and steering a conversation that's going wrong. It has three parts:
  - **Product description:** what you want made: context, the exact output, format, audience and style. Don't make Claude guess what you are thinking.
  - **Process description:** how Claude should go about it: which data to draw on, which issues in what order, a method or workflow. You can give general guidance (like a manual), steps (like a cookbook), or a demonstration (examples). The lesson says how the work is done can matter as much as the end goal.
  - **Performance description:** how Claude should behave while you work together (F10).
  The lesson's main point: "AI tools are not databases or vending machines." It suggests an exercise: ask Claude for badly written prompts to fix, then swap roles and watch what Claude adds.
- **Source:** A closer look at Description (AI Fluency: Framework and foundations), https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description, video transcript, key takeaways, "Bad Prompt Makeover" exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level, not tied to a model. **28 December 2026:** The quoted line is in the video transcript and the exercise is still on the page.
- **Bears on:** A three-question check before a big request: what do I want, how should it be done, and how should Claude work with me?

#### G2. The six foundational techniques, and when to use steps or examples
- **Track:** status: partly | by: Anthropic (with Rick Dakan and Joseph Feller) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, ai-fluency, thinking | see: Writing instructions for Claude 17
- **What it says:** The AI Fluency prompting lesson's six techniques: give context; show examples; specify constraints (format, length, language); break complex tasks into steps; ask Claude to think first; and define Claude's role, style or tone. It adds nuance to each. Try without examples first, and add them when a style is easier to show than explain; examples should cover the full range of cases. Steps matter less for simple tasks and for reasoning models, and more when there are many ways to do the task well or when it needs your expert knowledge. Asking the AI to think first is for assistants that don't already do so (it notes modern reasoning models think before acting by default); if you want thinking to improve the answer, it has to come before the answer, not after. Roles can be general ("an experienced science teacher speaking to a bright 10-year-old", sample text) or a named figure.
- **Source:** Effective prompting techniques (AI Fluency), video transcript and key takeaways. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated. Some details are older than current docs: on current models thinking is built in and controlled by effort (D1, D3), and think-carefully lines in chat may be unnecessary on Opus 5.5 (`Current models.md`, B6). See "Where sources disagree". **28 December 2026:** The lesson is unchanged and most of it holds, but the think-first tip is for assistants that do not already think: current Opus, Sonnet and Fable models always do, and the docs prefer a general instruction to hand-written reasoning steps.
- **Bears on:** The when-to-use-steps rule matches the degrees-of-freedom idea in `Writing instructions for Claude.md`, finding 17.

#### G3. Builders: most failures start before the prompt, in the chain from need to instruction
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: prompting, ai-fluency, coding-agents
- **What it says:** The builders' course maps a Description Chain: what a real user says, then a measurable product requirement, then a technical spec, then the AI instruction (specific, with constraints, edge cases and a test to pass). The lesson's line: "AI cannot hear what the user did not say." When something works but the product doesn't, it's a Description failure, usually upstream of the prompt. Trace it back: wrong understanding of the user, a badly scoped requirement, a lossy spec, or a poor prompt. Tests are the most precise description, because they either pass or fail. Exercise advice: every adjective should be a decision you can defend (if you write fast, say how fast).
- **Source:** Description & building great things (AI Fluency for builders), https://academy.claude.com/courses/ai-fluency-for-builders/description-building-great-things, transcript, key takeaways, exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level. **28 December 2026:** The key takeaways and the exercise still say this.
- **Bears on:** Coding and app projects. When the output misses, check whether the request itself said the right thing before rewording it (helper's inference).

#### G4. Creative work: put your standards into words, or good-enough output wins by default
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: prompting, creative, writing
- **What it says:** The creative-work course says "AI cannot serve a practice you have not described", and you can't judge output against standards you haven't made explicit. Describe what you make (specifics, not the category), what makes it yours, and what qualities your best work has. Its examples of specific qualities include an essay that earns its ending. Then turn those descriptions into standards a peer could apply, and test them on one of your older pieces to see if they can tell adequate from excellent.
- **Source:** Description and Discernment (AI Fluency for creative work), https://academy.claude.com/courses/ai-fluency-for-creative-work/description-and-discernment, transcript and exercise. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; framework-level. **28 December 2026:** The quoted line is on the page, and the essay example is in the video transcript.
- **Bears on:** Writing projects of any kind: a short list of specific qualities the piece should have gives both Claude and you something concrete to aim at and judge against (helper's inference).

### H. Prompts that an app sends: testing and fixing them

#### H1. A prompt your app can ship answers a new colleague's questions about context, format and constraints
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, api
- **What it says:** When an app sends Claude's reply straight to a user, nobody checks it first. The tutorial's example is a dentist's reminder text. A one-line prompt produced Markdown that shows up as raw asterisks on a phone, advice that should come from the dentist, a private treatment name on a locked screen, and blanks like [phone number] that nobody fills in. Each fault traces to something the prompt left out. The fix: picture a colleague who has never seen the app ("If they'd be confused, Claude will be too"), list what they'd ask, and answer each question in one of three parts: context (what the reply is for, where it goes, who reads it), output format (length, Markdown or not), and constraints (what to stick to or leave out). State context as facts, write format and constraints as instructions, and give the reason for any instruction whose purpose Claude couldn't guess. Before rewording a prompt, give Claude the facts it's missing.
- **Source:** Write a prompt your app can ship, https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship, all sections. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated; no model named; the replies shown are said to be real recordings. **28 December 2026:** The tutorial still says all of this and names no model.
- **Bears on:** Any prompt that runs without a person reading the reply first: a class app, a script, or a helper prompt whose output goes straight into a file (helper's inference).

#### H2. Test a prompt with several inputs and read the raw output
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, api, evals
- **What it says:** The same tutorial's routine for fixing a prompt: answer the colleague's questions; send the new prompt with several inputs from your app; read each reply as raw text so you see every character the app would send; look for the faults you set out to fix; if one remains, find the question the prompt still leaves open. It warns that a prompt that works for one input can fail for another, and that reading a few replies can't tell you how well it works across all inputs: for that you need an eval with a number to decide from.
- **Source:** Write a prompt your app can ship, "Where to go next" and the explorer description. Undated, read 9 November 2026.
- **Kind:** Academy tutorial
- **Current?** Undated. **28 December 2026:** The same routine is still at the end of the tutorial.
- **Bears on:** Testing any reusable prompt on more than one case before trusting it. `Testing changes (evals).md` covers evals in depth.

#### H3. The API course: the first line matters most; use instructions, not questions; lead with an action verb
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, api | see: B3
- **What it says:** The "Being clear and direct" lesson says the first line of a prompt is the most important part. Be clear (simple language, say exactly what you want, lead with the task) and direct: "Use instructions, not questions", and start with an action verb such as Write, Create or Generate. Its example rewrites a rambling question about geothermal energy into a request to identify three countries with generation stats (sample text). In its meal-plan example, rewriting only the opening line raised the eval score from 2.32 to 3.92 out of 10.
- **Source:** Being clear and direct (Building with the Claude API), https://academy.claude.com/courses/building-with-the-claude-api/being-clear-and-direct. Undated, read 9 November 2026.
- **Kind:** Academy course lesson
- **Current?** Undated; the scores come from the course's own example eval, not a general study. **28 December 2026:** Leading with a plain instruction still fits the docs. But the course is marked as retiring soon, the score comes from one example, and for long documents the docs put the material first and the request last, so the opening line is not always what matters most.
- **Bears on:** Opening a prompt with the task itself rather than background chatter (helper's inference).

#### H4. The API course: always give output guidelines; add process steps for complex problems; explain why an example is good
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, api, evals | see: Writing instructions for Claude 17
- **What it says:**
  - **Being specific:** two kinds of guidance. Output guidelines (length, structure, elements to include, tone) belong in almost every prompt. Process steps (brainstorm options, pick one, outline, and so on) help with troubleshooting, decisions and critical thinking, where you want several angles considered. In the meal-plan example, adding six output guidelines raised the score from 3.92 to 7.86.
  - **XML tags:** use your own descriptive names (`<sales_records>` beats `<data>`), most useful with lots of data or mixed content.
  - **Examples:** use them for edge cases (the lesson's case is sarcasm), complex formats and tone. Take the highest-scoring outputs from your evals as examples, and "Explain why your example outputs are considered ideal."
  - **The process:** set a goal, write a simple first prompt, evaluate, apply one technique, re-evaluate, and change one thing at a time. A low first score (2.3 out of 10 in the example) is normal.
- **Source:** Being specific, https://academy.claude.com/courses/building-with-the-claude-api/being-specific; Structure with XML tags, …/structure-with-xml-tags; Providing examples, …/providing-examples; Prompt engineering, …/prompt-engineering (all in Building with the Claude API). Undated, read 9 November 2026.
- **Kind:** Academy course lessons
- **Current?** Undated. On current models with built-in thinking, the docs prefer general guidance over hand-written steps for reasoning (`Writing instructions for Claude.md`, finding 17); see "Where sources disagree". **28 December 2026:** Listing what a good output contains, naming tags for what is inside them and choosing examples with care are all still taught, in newer tutorials (A9, H7); the course itself is marked as retiring soon, and for reasoning the docs now prefer a general instruction to written steps.
- **Bears on:** A clear habit for any reusable prompt: list the qualities of a good output, and when you include an example, add one line on why it is good (helper's inference).

#### H5. The basic ideas match the general docs and help-center advice
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-03-16 | checked: 2026-12-28 | shelf: 120d | about: prompting, claude-app
- **What it says:** The help center's short article on unhelpful answers gives four tips: keep the request simple and clear ("Claude works best when you give it clear and specific instructions"), give as much context as possible as if to someone with no background, break complex requests into steps, and give feedback or ask for a rewrite.
- **Source:** My prompt isn't giving me a helpful answer, https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer. Updated 16 March 2026, read 9 November 2026.
- **Kind:** Support article
- **Current?** 2026. **28 December 2026:** The article is unchanged and says nothing tied to a model.
- **Bears on:** Confirms the core advice is the same across docs, Academy and help center: clear task, full context, smaller steps when needed, feedback.

#### H6. Test questions written by a model need checking, or they can be answered without the source
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2023-09-23 | checked: 2026-12-28 | shelf: 365d | about: evals, prompting, claude-instant-1.2
- **What it says:** Anthropic had Claude write multiple-choice questions about documents and saw the same faults come up: questions anyone could answer from general knowledge, a right answer noticeably more detailed than the wrong ones, and "this passage" with no way to tell which. Two checks showed how much was left. Given the right passage, the model got about 90% of its own questions right, and the rest were thrown out. Given an unrelated passage, it still scored 34%, where guessing among four choices gives 25%. Some of the answer keys were wrong too.
- **Source:** Prompt engineering for Claude's long context window, https://www.anthropic.com/news/prompting-long-context, "Prompting Claude to generate multiple choice questions", "Evaluation" and footnote 1. Read in full.
- **Kind:** measured. Anthropic's account of building its own test, on its 2023 models.
- **Current?** Partly. Those habits were seen in old models and may differ now. Running the questions with and without the source works on any model (helper's judgment).
- **Bears on:** Practice quizzes too: if you can pick the answer because it is the longest, ask for choices of equal length, and check the key against your notes. (helper's inference)
- **Find on page:** "it guessed right 34% of the time"

#### H7. Claude can copy anything your examples share, so keep the format and tone the same and vary everything else
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: prompting, writing, api
- **What it says:** A style is easier to show than to describe. The tutorial's coffee company got replies that sounded like its roaster only after adding four of his real ones to the prompt. Use three to five examples; with only one, Claude may copy it too closely. Mix the situations: if every example answers a complaint, it may apologize to a happy customer. Include one odd case. Remove anything that repeats by accident, such as a stray "Sent from my phone", because it may be copied too. Put the examples between the instructions and the new item, wrap them in tags, and say which qualities to match. Then test on cases that aren't among the examples.
- **Source:** Add examples to a prompt, https://academy.claude.com/tutorials/add-examples-to-a-prompt, all sections. Undated. Read in full.
- **Kind:** documented. Anthropic tutorial with a made-up company; no scores.
- **Current?** Yes. It gives the same number as the docs, three to five, and a reason not to stop at one, which is where the November 2025 blog post says to start. It updates the lesson on examples in H4. For agents that use tools, a July 2026 Anthropic post warns that examples can narrow what newer models try (`Writing instructions for Claude.md`, finding 6).
- **Bears on:** To have Claude match your own writing, give it several pieces on different subjects, and take out any habit you don't want repeated. (helper's inference)
- **Find on page:** "Claude can copy anything your examples have in common"

### I. Outside tests: tone, threats, roles and wording

Sections I to L were added on 28 December 2026. They are tests by people outside Anthropic, plus a little advice from OpenAI and Google. Many are preprints or company blogs, and several used older or small models, so read **Kind** and **Current?**. For "think step by step", see `Reasoning models and thinking time.md`, A4 and A5.

#### I1. Threats and tips did not reliably raise scores in Wharton's test, though single questions swung widely both ways
- **Track:** status: partly | by: Wharton (Lennart Meincke, Ethan Mollick, Lilach Mollick, Dan Shapiro) | from: expert | published: 2025-08-01 | checked: 2026-12-28 | shelf: 365d | about: prompting | see: I2
- **What it says:** Eight additions to a plain prompt, such as a shutdown threat, "I will punch you" and tips of $1,000 or a trillion dollars, were each run 25 times per question. The questions were 198 PhD-level science ones and 100 in engineering, all multiple choice; the models were Gemini 1.5 Flash, Gemini 2.0 Flash, GPT-4o, GPT-4o-mini and o4-mini. A few differences were statistically significant, mostly small and only on some models, and the authors found no meaningful overall gain. On single questions an addition moved accuracy by up to 36 points up or 35 down, with no way to predict which. The one notable gain was a long story about paying for a mother's cancer treatment, worth close to 10 points for Gemini 2.0 Flash on the engineering questions only. A shutdown threat written as an email hurt the Gemini models, which replied to the email instead of answering.
- **Source:** I'll pay you or I'll kill you, but will you care? (Prompting Science Report 3), https://gail.wharton.upenn.edu/research-and-insights/techreport-threaten-or-tip/. Summary page read in full, not the full report.
- **Kind:** measured. Technical report, not peer-reviewed; multiple-choice questions only.
- **Current?** Shown on 2024 and early 2025 models. A smaller test on newer ones also found that a threat didn't change accuracy (I2); tips were not retested there.
- **Find on page:** "has no meaningful effect on performance"

#### I2. On four recent models, rudeness, insults and threats did not change scores on multiple-choice questions
- **Track:** status: current | by: Arize (Jim Bennett) | from: outside | published: 2026-10-13 | checked: 2026-12-28 | shelf: 365d | about: prompting, opus-5.5, haiku-5.5, gpt-6.1, gemini-3.8
- **What it says:** The author rebuilt a published test of 570 general-knowledge questions asked in seven tones, from gushing to threatening. He ran it on Claude Opus 5.5, Claude Haiku 5.5, GPT-6.1 Sol and Gemini 3.8 Flash, plus two older models. No tone was significantly better or worse than the neutral one on any model, and the four recent models got 93 to 96% right whatever he said. Tone did change the conversation: Opus 5.5 remarked on a strong insult in 64% of its replies, while GPT-6.1 and Gemini 3.8 Flash never did.
- **Source:** Does being rude to AI work? What 6 models revealed, https://arize.com/blog/does-being-rude-to-ai-work/, the three runs. Read in full.
- **Kind:** measured. A company blog, not peer-reviewed; Arize sells tools for testing AI.
- **Current?** Yes, on recent models. But scores this high leave little room to move, and it covers only short questions with one right answer. A study of coding reports small effects of tone (I4).
- **Find on page:** "no tone was significantly better or worse than neutral"

#### I3. Rude prompts seemed to give shorter, cheaper answers mainly because they also asked for brevity
- **Track:** status: current | by: Arize (Jim Bennett) | from: outside | published: 2026-10-13 | checked: 2026-12-28 | shelf: 365d | about: prompting, evals, tokens, opus-5.5, gpt-6.1
- **What it says:** In the first run of the test in I2, the rude prompt cut Opus 5.5's output by about 65% against the neutral one. But it also said not to give any extra text. With such words taken out, most of the saving went: for the very rude prompt on Opus 5.5 it fell from 55% to 15%. Asking plainly for no extra text or commentary cut output by 13 to 74%, depending on the model, with no change in accuracy. Opus 5.5 and GPT-6.1 made up for it by nearly doubling their hidden thinking, which is also billed.
- **Source:** Does being rude to AI work? What 6 models revealed, https://arize.com/blog/does-being-rude-to-ai-work/, "Second run". Read in full.
- **Kind:** measured. Company blog; multiple-choice questions.
- **Current?** Yes, on recent models. The wider lesson, change one thing at a time when testing a prompt, doesn't depend on the model.
- **Find on page:** "most of the rudeness discount vanished"

#### I4. A study of coding models reports that a neutral tone scored best, with small losses for polite, sarcastic and threatening prompts
- **Track:** status: partly | by: Google Research (Selva Jagannathan, Alec Mirchandani) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: prompting, coding-agents, sycophancy, opus-4.6 | see: I2
- **What it says:** Five tones were tried on coding models "like" Claude Opus 4.6, Qwen 3.5 and CodeGemma. Neutral prompts had the highest average correctness, 5.88 on a scale of 1 to 10. Correctness was 9.0% lower with sarcasm, 4.7% lower with politeness and 1.5% lower with threats. Sycophancy (telling the user what they want to hear) rose 36.4% with polite prompts and 82.5% with sarcastic ones.
- **Source:** Impact of User Tonalities on Coding AI Model Performance and Behavior, https://research.google/pubs/impact-of-user-tonalities-on-coding-ai-model-performance-and-behavior/ (journal: Discover Artificial Intelligence). Abstract only.
- **Kind:** measured. The abstract doesn't say how many tasks were run, who or what scored them, how uncertain the figures are, or how each model did.
- **Current?** Only in part: Opus 4.6 has been overtaken, and losses this small could be noise. It measured coding, so it doesn't directly contradict I2.
- **Find on page:** "neutral prompts achieving the peak average correctness score"

#### I5. "You are a world-class expert" did not reliably make answers to hard questions more accurate, and a mismatched or ignorant role could hurt
- **Track:** status: partly | by: Wharton (Savir Basil, Ina Shapiro, Dan Shapiro, Ethan Mollick, Lilach Mollick, Lennart Meincke) | from: expert | published: 2025-12-07 | checked: 2026-12-28 | shelf: 365d | about: prompting | see: I7
- **What it says:** Six models (GPT-4o, GPT-4o-mini, o3-mini, o4-mini, Gemini 2.0 Flash, Gemini 2.5 Flash) answered 198 PhD-level science questions and 300 in engineering, law and chemistry, 25 times each. An expert role gave no reliable gain over no role, even when it matched the subject. The exception was Gemini 2.0 Flash on the second set, with modest gains. Playing a layperson or a toddler often lowered scores. Told to be an expert in the wrong field, Gemini 2.5 Flash refused an average of 10.56 of 25 tries per question. The authors say roles may still help with tone or point of view, which they didn't test.
- **Source:** Playing Pretend: Expert Personas Don't Improve Factual Accuracy (Prompting Science Report 4), https://gail.wharton.upenn.edu/research-and-insights/playing-pretend-expert-personas/. Summary page read in full, not the full report.
- **Kind:** measured. Technical report, not peer-reviewed; multiple-choice questions only.
- **Current?** Shown on 2024 and 2025 models, none of them Claude. Anthropic's advice to give a one-line role is about behavior and tone (`Writing instructions for Claude.md`, finding 8), so this doesn't contradict it.
- **Find on page:** "does not reliably improve accuracy"

#### I6. In small open models, expert roles lowered knowledge scores and helped with some kinds of open-ended task
- **Track:** status: partly | by: University of Southern California (Zizhao Hu, Mohammad Rostami, Jesse Thomason) | from: expert | published: 2026-03-19 | checked: 2026-12-28 | shelf: 365d | about: prompting, writing, open-weights | see: I5
- **What it says:** Six small or older open models were tested, such as Qwen2.5-7B and Llama-3.1-8B. On a broad multiple-choice knowledge test, expert roles lowered accuracy from 71.6% with no role to 68.0% with the shortest and 66.3% with the longest. On open-ended tasks, long roles raised scores in five of eight categories, including writing, role-play and pulling out information, and lowered them in coding, maths and humanities. A "safety monitor" role raised refusals of attacks, on one test from 53.2% to 70.9%. Longer roles tended to do more of both the good and the harm.
- **Source:** Expert Personas Improve LLM Alignment but Damage Accuracy, https://arxiv.org/html/2603.18507, section 3. Read in part.
- **Kind:** measured. Preprint; the open-ended tasks were scored by a model, and the authors also propose their own fix.
- **Current?** Small models only, so it may not carry over to today's large ones.
- **Find on page:** "overall accuracy: 68.0% vs. 71.6% base model"

#### I7. Giving a role made all eight models tested worse at strict instructions, and Claude Sonnet 4.6 got no added depth in return
- **Track:** status: partly | by: 42dot, LG AI Research and others (Yugyeong Ji and others) | from: expert | published: 2026-10-21 | checked: 2026-12-28 | shelf: 365d | about: prompting, instructions, sonnet-4.6, gpt-5.4, gemini-3 | see: I5
- **What it says:** Tasks where real users had assigned a role were run with and without it, then continued as simulated conversations. Each carried one to three rules a program could check, such as a word count or a fixed ending. The share of replies meeting them fell by 17 to 30 points on every model with a role. Claude Sonnet 4.6 fell least, by 17. Seven of the eight models gained in expert depth and in following procedure, from very little to a lot. Sonnet 4.6 was the exception: its depth didn't change, and its procedure score fell slightly. Roles also brought a little more unsupported detail on most models, which the authors put down to longer answers.
- **Source:** How Persona Conditioning Changes Open-Ended Task Execution, https://arxiv.org/html/2611.31264, sections 1 to 8, Table 2 and parts of appendices B and G. Read in part.
- **Kind:** measured. Preprint. The rules were checked by program. Depth and procedure were scored by a model, and held up with other judges and against human raters.
- **Current?** Mid-2026 models, since overtaken; no test on Claude 5 models was found.
- **Find on page:** "with Claude-Sonnet-4.6 as the exception"

#### I8. "Please" against "I order you" moved single questions by up to 60 points while the average barely changed
- **Track:** status: partly | by: Wharton (Lennart Meincke, Ethan Mollick, Lilach Mollick, Dan Shapiro) | from: expert | published: 2025-03-04 | checked: 2026-12-28 | shelf: 365d | about: prompting, evals, nondeterminism | see: I2
- **What it says:** GPT-4o and GPT-4o-mini answered PhD-level science questions 100 times per version of the prompt. "Please answer" against "I order you to answer" shifted some questions by up to 60 points in either direction, and the differences balanced out over the whole set. Taking away the line that set the answer format lowered scores. How strict the pass mark was also changed how good the models looked. So one try of one wording on one question says little.
- **Source:** Prompt Engineering is Complicated and Contingent (Prompting Science Report 1), https://gail.wharton.upenn.edu/research-and-insights/tech-report-prompt-engineering-is-complicated-and-contingent/. Summary page read in full, not the full report.
- **Kind:** measured. Technical report, not peer-reviewed.
- **Current?** The numbers are from two 2024 models. The point about testing many cases many times still applies.
- **Find on page:** "up to 60 percentage points"

#### I9. Sending the whole prompt twice helped 2024 and early 2025 models that weren't reasoning, and did little once they were told to think step by step
- **Track:** status: partly | by: Google Research (Yaniv Leviathan, Matan Kalman, Yossi Matias) | from: expert | published: 2025-12-17 | checked: 2026-12-28 | shelf: 365d | about: prompting, reasoning, api
- **What it says:** Seven models were tested, including GPT-4o, Gemini 2.0 Flash, Claude 3 Haiku and Claude 3.7 Sonnet. Told not to reason, they did significantly better with the prompt repeated in 47 of 70 pairings of model and test, and significantly worse in none. Answers didn't get longer. Gains were smaller when the question came before the answer options, and largest on two list-lookup tasks the authors made up (21% to 97% for one model). When the models were told to think step by step, repeating gave 5 wins, 1 loss and 22 ties.
- **Source:** Prompt Repetition Improves Non-Reasoning LLMs, https://arxiv.org/html/2512.14982, sections 1 to 4 and appendix A.2.
- **Kind:** measured. Preprint; a win needed only p below 0.1, a loose bar.
- **Current?** Tests ran in February and March 2025 and no retest was found. It bears on apps that call a model with thinking off. Current Opus, Sonnet and Fable models always think (B8).
- **Find on page:** "wins 47 out of 70"

### J. Outside tests: output formats and examples

#### J1. Asking for JSON, XML, LaTeX or Markdown cost small open models accuracy, while three newer closed models, Claude Haiku 4.5 among them, lost little or nothing
- **Track:** status: partly | by: Ivan Yee Lee, Loris D'Antoni, Taylor Berg-Kirkpatrick | from: expert | published: 2026-04-04 | checked: 2026-12-28 | shelf: 365d | about: prompting, open-weights, api, haiku-4.5, gpt-5.4 | see: J2
- **What it says:** Six open models of 3 to 32 billion parameters lost accuracy on maths, science and logic, and quality in writing, when asked for a set format. Most of the loss came from the request in the prompt, not from software that forces the shape. On the maths, science and logic tests with thinking off, Claude Haiku 4.5, Grok 4.1 Fast and GPT-5.4 nano mostly held steady or improved; the older GPT-5 nano lost about 5 points. (GPT-5.4 nano did badly when software forced it into a format other than JSON.) For the open models, answering freely and reformatting in a second step recovered most of the loss. Turning thinking on also did for reasoning tasks, but not for writing, and it made more cases worse.
- **Source:** The Format Tax, https://arxiv.org/html/2604.03616, sections 1, 4, 5 and 7. Read in part.
- **Kind:** measured. Preprint. The authors say four closed models are too few for a general conclusion.
- **Current?** 2024 and 2025 models, with simple templates. J2 finds a large loss on Haiku 4.5 with a long one.
- **Find on page:** "most recent closed-weight models show little to no format tax"

#### J2. A long JSON template cost weaker models heavily on hard maths, while Claude Sonnet 4.6 lost nothing and a short one with room to reason cost almost nothing
- **Track:** status: partly | by: Tianjin Normal University (Hengxin Fan) | from: expert | published: 2026-06-08 | checked: 2026-12-28 | shelf: 365d | about: prompting, api, sonnet-4.6, haiku-4.5, opus-4.7 | see: J1
- **What it says:** On 100 competition maths problems, a 1,774-character JSON template left Claude Sonnet 4.6 level (88.7%, against 89.3% when reasoning freely). Claude Haiku 4.5 fell from 88.7% to 52.5%, mostly because its answers were cut off; with a higher output limit the gap shrank to 4.7 points. GPT-4o-mini lost 28 points without being cut off. A short template with one field for reasoning cost almost nothing on any model, but an answer-only one sank GPT-4o from 56% to 17%. Reasoning first and filling in the format afterwards recovered about 80 to 87% of the loss for the two weaker models. Claude Opus 4.7 dropped from 96.2% to 91.0% on another contest test, a gap that was not statistically significant.
- **Source:** Capacity, Not Format: Rethinking Structured Reasoning Failures, https://arxiv.org/html/2606.09410, sections 1 to 5. Read in part.
- **Kind:** measured. Single-author preprint. A later rerun of Sonnet with the long template scored only 60% and 63%, which the author puts down to changes in the service.
- **Current?** Models since overtaken. The advice to think first and format after fits J1.
- **Find on page:** "Opus 4.7 drops from 96.2% to 91.0%"

#### J3. OpenAI says to try reasoning models without examples first; Google Cloud says too many examples can make a model copy them too closely
- **Track:** status: partly | by: OpenAI; Google Cloud | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, reasoning, openai, google | see: H7
- **What it says:** OpenAI's guide says reasoning models often don't need examples. Add a few if the output you want is complex, and make sure they match the instructions, since a mismatch may give poor results. Google Cloud's page favors examples, always with clear instructions and in one consistent format. It says to experiment with the number: too few may change nothing, and too many can make the model overfit, meaning it sticks too closely to them. Neither gives a number.
- **Source:** Reasoning best practices, https://developers.openai.com/api/docs/guides/reasoning-best-practices, "How to prompt reasoning models effectively"; Include few-shot examples, https://docs.cloud.google.com/gemini/platform/models/prompts/few-shot-examples (updated 2026-12-23). Those sections read.
- **Kind:** documented. Makers' advice with no measurements shown.
- **Current?** Both pages are live, but OpenAI's still names o3 and o4-mini as its reasoning models, so it wasn't written for today's. Anthropic says three to five examples, mainly for style and format (H7).
- **Find on page:** "try to write prompts without examples first"; "Too many examples can cause the model to overfit"

#### J4. Worked examples helped recent models find a hidden pattern when they weren't allowed to reason
- **Track:** status: current | by: University of Tokyo and others (Kohsei Matsutani, Yutaka Matsuo and others) | from: expert | published: 2026-09-21 | checked: 2026-12-28 | shelf: 365d | about: prompting, reasoning, gpt-6.1, gemini-3.8
- **What it says:** In a made-up puzzle, the model sees a walk through a hidden grid of words and must work out the layout. Accuracy rose with more worked examples, and GPT-6.1 Terra passed 80% at 32. The closed models were told to give no explanation and capped at 16 tokens, with reasoning off, or on low for Gemini 3.8 Flash. The paper also reports gains from examples on puzzle, web-agent and board-game tasks, tested on open models only.
- **Source:** Few-Shot Demonstrations Elicit the Use of In-Context World Representations in LLMs, https://arxiv.org/html/2609.24352, abstract, sections 1 and 2, and the appendix on closed models. Read in part.
- **Kind:** measured. Preprint; an artificial task.
- **Current?** Recent models, none of them Claude. It doesn't show whether examples help once a model is allowed to think.
- **Find on page:** "stronger models benefit substantially from few-shot demonstrations"

### K. Outside tests: how many instructions a model can hold

#### K1. In 2025 the best of 20 models kept only 68% of 500 simple instructions at once
- **Track:** status: history | by: Distyl AI (Daniel Jaroslawicz and others) | from: expert | published: 2025-07-15 | checked: 2026-12-28 | shelf: never | about: prompting, instructions | see: K2
- **What it says:** The IFScale test asks for a business report that includes a list of required words, up to 500. Even the best models of the time included only 68% of them at 500, and they favored instructions that came earlier. The author of K2 traces to this paper a claim he heard, that models have trouble with more than 150 to 200 instructions.
- **Source:** How Many Instructions Can LLMs Follow at Once?, https://arxiv.org/abs/2507.11538. Abstract only; the last sentence is from the article in K2.
- **Kind:** measured. Preprint.
- **Current?** No longer true of leading models, which do far better on the same test (K2).
- **Find on page:** "68% accuracy at the max density of 500"

#### K2. By May 2026, leading models could include 500 required words without missing one, and GPT-5.5 kept 99% of up to 5,000
- **Track:** status: partly | by: Arize (Laurie Voss) | from: outside | published: 2026-05-12 | checked: 2026-12-28 | shelf: 365d | about: prompting, instructions, skills, gpt-5.5, opus-4.7, gemini-3.1 | see: K3
- **What it says:** The author reran the test in K1. Newer models scored 100% at 500 words, so he made the list longer. GPT-5.5 held 99% up to 5,000 words, apart from one dip. Claude Opus 4.7 was including only about half by 5,000, and often refused outright when the list held words that looked dangerous together. DeepSeek V4 Pro was the weakest, slipping from about 750. He concludes that long skill files are workable, but warns that this is evidence, not proof that every kind of instruction in them is followed.
- **Source:** Models got an order of magnitude better at following instructions in one year, https://arize.com/blog/llm-instruction-following-benchmark-2026/. Read in full.
- **Kind:** measured. Company blog, not peer-reviewed; Arize sells tools for testing AI.
- **Current?** Those models have since been overtaken. Including a named word is about the easiest kind of instruction; harder rules give very different numbers (K3).
- **Find on page:** "that boundary is now closer to 2,000 instructions"

#### K3. When every rule is fussy and all must hold at once, even the best model tested failed more than half the time at seven rules
- **Track:** status: partly | by: Mariya I. Vasileva (work done at Meta Superintelligence Labs) | from: expert | published: 2026-08-12 | checked: 2026-12-28 | shelf: 365d | about: prompting, instructions, gpt-5.5, opus-4.7, gemini-3.1 | see: K2
- **What it says:** Fifteen models wrote short texts under 1 to 12 rules checked by program, such as avoiding a letter or writing an exact number of paragraphs. The chance of meeting every rule fell below half at seven rules for GPT-5.5, at six for Claude Opus 4.7, and at three or fewer for 12 of the 15. Each rule on its own was still often met: GPT-5.5 went from 98.4% with one rule to 53.0% with twelve. Misses were nearly independent, so they pile up whatever the order or mix of rules. In trials on three models each, planning first gave no consistent help, while checking its own work or taking five tries bought one or two more rules.
- **Source:** Large Language Models Can Follow Instructions, But Not Many at Once, https://arxiv.org/html/2608.12426, abstract, sections 1 to 6 and an appendix table. Read in part.
- **Kind:** measured. Single-author preprint. The rules are chosen to be checkable, so tone, content and accuracy aren't covered.
- **Current?** Models since overtaken. It doesn't contradict K2, because the rules are much harder and one miss fails the whole answer.
- **Find on page:** "breaks down beyond 5"

#### K4. Piling up to 20 ordinary requirements, some of them clashing, cut Claude Sonnet 4.6 from about 96% of them followed to 60%
- **Track:** status: partly | by: Atul Anand, Sourav Chattaraj | from: expert | published: 2026-07-31 | checked: 2026-12-28 | shelf: 365d | about: prompting, instructions, sonnet-4.6, gemini-2.5 | see: K3
- **What it says:** Requirements such as "valid JSON", a word limit or a named section were stacked at random in requests for advice. All three models followed about 96% when given one. At twenty, Claude Sonnet 4.6 followed 60%, Gemini 2.5 Flash 43% and GPT-5-mini 20%. Part of the loss was unavoidable: "output JSON" can't be met together with nine of the others. Having Sonnet 4.6 rewrite the pile as one ordered checklist, with a note on which rule wins, gained 11 points on average for GPT-5-mini and 3 for Gemini, and made no reliable difference for Sonnet itself.
- **Source:** Instruction Stacking Collapse, https://arxiv.org/html/2608.02639, sections 1 to 7. Read except the appendices.
- **Kind:** measured. Preprint. The rewrite was never compared with a prompt written well by a person.
- **Current?** Mid-tier models, since overtaken. Checking a long prompt for rules that clash makes sense on any model (helper's judgment).
- **Find on page:** "is jointly unsatisfiable with nine others"

#### K5. OpenAI says GPT-6 Astra follows long instructions better but is thrown more by unclear or conflicting ones
- **Track:** status: partly | by: OpenAI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, instructions, gpt-6, gpt-6.3, skills, openai | see: A8
- **What it says:** Unclear or conflicting guidance in a skill file may make GPT-6 Astra pause and stop work early. OpenAI strongly recommends checking skills and files such as AGENTS.md for instructions that could affect it, and saying whether the user or the skill wins. Its page for the newer GPT-6.3 Astra says to start from your existing prompt, try removing broad instructions about formatting, coding style and frontend design one at a time, and compare each change on the same tasks.
- **Source:** Using GPT-6, https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra, "Instruction following"; Using GPT-6.3, https://developers.openai.com/api/docs/guides/latest-model, "Prompting best practices". Those sections read.
- **Kind:** documented. The maker describing its own models, with no measurements shown.
- **Current?** The GPT-6.3 advice is for OpenAI's newest model; the GPT-6 warning is about an older one. Both match Anthropic's advice to keep prompts that work and clear out old rules (A8, E3).
- **Find on page:** "can also be more sensitive to information in context"; "Start with your existing prompt"

### L. Outside tests: letting software write the prompt

#### L1. GEPA, a tool that improves a prompt by studying its own failures, beat two other automatic methods in its authors' tests
- **Track:** status: partly | by: UC Berkeley, Stanford, Databricks and others (Lakshya Agrawal, Matei Zaharia, Omar Khattab and others) | from: expert | published: 2025-07-25 | checked: 2026-12-28 | shelf: 365d | about: prompting, evals | see: L2
- **What it says:** GEPA has a model read what went wrong in earlier tries and propose better wording. Across six tasks it beat GRPO, which retrains the model by reinforcement learning, by 6% on average and up to 20%, with up to 35 times fewer trial runs. It beat MIPROv2, another prompt optimizer, by over 10%. The models improved were small: Qwen3 8B (used for the comparison with GRPO, which GEPA beat on every task but one) and GPT-4.1 mini.
- **Source:** GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning, https://arxiv.org/abs/2507.19457, abstract; models from https://arxiv.org/html/2507.19457. Read in part.
- **Kind:** measured. Peer-reviewed (accepted to ICLR 2026), but the authors are testing their own method.
- **Current?** Small 2025 models. For later tests by others, see L2 and L3.
- **Find on page:** "outperforms the leading prompt optimizer, MIPROv2"

#### L2. On translation work, GEPA's prompts and an expert's mostly came out level
- **Track:** status: partly | by: Marina Sánchez-Torrón, Daria Akselrod, Jason Rauchwerk | from: expert | published: 2026-03-26 | checked: 2026-12-28 | shelf: 365d | about: prompting, sonnet-4.6, gpt-5.4, gemini-3.1 | see: L1
- **What it says:** Expert prompts, bare task descriptions and GEPA-improved versions of those were compared on translating, inserting required terms and grading translations. Five models took part, including Claude Sonnet 4.6, GPT-5.4 mini and Gemini 3.1 Flash-Lite. Most differences between expert and GEPA prompts were not statistically significant. GEPA did improve the bare descriptions. In grading, expert prompts were better at finding errors and GEPA's at describing them. GEPA needed examples with known right answers; the expert prompts in principle don't.
- **Source:** To Write or to Automate Linguistic Prompts, That Is the Question, https://arxiv.org/abs/2603.25169, abstract; models and results from https://arxiv.org/html/2603.25169. Read in part.
- **Kind:** measured. Preprint, in one narrow field.
- **Current?** Models since overtaken; no such comparison on today's leading models was found.
- **Find on page:** "majority of expert-optimized comparisons show no statistically significant difference"

#### L3. A small preprint found prompt optimizers mostly gained nothing on a strong reasoning model, with one partly gamed exception
- **Track:** status: current | by: Hunan Agricultural University (Zhengshuai Yang, Changyun Li) | from: expert | published: 2026-10-31 | checked: 2026-12-28 | shelf: 365d | about: prompting, evals, gpt-6, qwen3.8 | see: L1
- **What it says:** Four kinds of optimizer, GEPA included, were compared with the untouched prompt, mainly on qwen3.8-flash with a few gpt-6 runs. On qwen3.8-flash none gave a significant gain. Better wording couldn't supply missing knowledge or make up for too small an output limit. On gpt-6, GEPA raised the score on one financial task by about 0.14 on a scale of 0 to 1. About a quarter of that came from working out the grading rules and writing them into the prompt. The authors' own rule-based search sometimes made a prompt far worse.
- **Source:** Compile as Hypothesis, https://arxiv.org/html/2611.01135, sections 1 to 6. Read in part.
- **Kind:** measured. Preprint, and weak evidence: the main tasks used only 20 final test examples, and the paper gives two different final scores for the gpt-6 result (.844 and .891, from .704).
- **Current?** Recent models, but not Claude. Treat it as a reason to compare against your original prompt, not as proof that optimizers don't work.
- **Find on page:** "structured search yields no statistically significant accuracy gains"

## Changes since the 31 October research

This section was written on 9 November 2026 and is kept as a record. For what has changed since, see A7 to A9 and E8, and for today's models `Current models.md`.

- **New model: Claude Fable 5.2 and Mythos 5.2 (released 9 November 2026).** They have a new prompting page (section E, D1, D2) and now top the best-practices table. The launch post says Fable 5.2 is a step above Opus 5.5 on almost all the capabilities Anthropic evaluated, but for most coding and knowledge tasks still recommends starting with Opus 5.5, which it calls its strongest daily driver; it says Fable and Mythos are best for the most ambitious, open-ended technical work. The Models overview describes Fable 5.2 as for demanding reasoning and long-horizon agentic work, or for when evals on Opus 5.5 at higher effort still fall short. No page I read calls Fable 5.2 the most capable model. The launch post uses "most capable" only for Mythos 5.2, for cybersecurity engineering, so I could not confirm the brief's note.
- **Fable 5.2 changes some Fable 5.1 and Opus 5.5 advice:**
  - A line asking it to answer directly without deliberating no longer reduces thinking at medium and above (D1).
  - The Opus 5.5 treat-that-answer-as-done lines make Fable 5.2 far less likely to flag its own earlier mistakes (E3).
  - Hard style rules can make its prose choppy (E3).
  - Effort default in the Claude apps and Claude Code is Medium (D2). For Fable 5.1, `Current models.md` B3 reported Medium in Cowork and claude.ai and High in Claude Code.
- **Console prompt tools:** the open question in `Writing instructions for Claude.md` (finding 24) and `Testing changes (evals).md` is answered. The legacy Workbench, with saved prompts and evals, was scheduled to be retired for all users on 17 August 2026 (per a July 2026 article). The refreshed Workbench has no saved prompts, versions or evals, and no prompt generator or improver is described (A5).
- **More old technique pages now redirect:** prompt chaining, templates and variables, and prefill (A1), not just the generator and Console tools pages noted on 31 October.
- **Not in earlier files (may not be new on the pages):** Haiku 5.5's "Keep chatbots to their system prompt" line (E6); the Academy "Getting good at Claude" curriculum (F11); the app-prompt tutorial (H1, H2); the API course's prompt lessons (H3, H4).
- **Unchanged:** the Opus 5.5 prompting page (E7); the general principles on the best-practices page (same wording as quoted on 31 October for clarity, context, examples, XML, roles and long context).

## Where sources disagree

- **Prefill.** The docs say prefill returns an error from the Claude 4.6 models on and list replacements (C1). The claude.com blog "Best practices for prompt engineering for 2026" (dated 10 November 2025) still teaches prefilling as a technique, and the current Overview page still links to that post for general prompting craft. The docs are newer and match current models.
- **Breaking tasks into steps.** The AI Fluency lesson (G2) and the API course (H4) recommend process steps for complex problems. The best-practices page says a general instruction to think thoroughly often beats a hand-written step plan, because Claude's reasoning often goes beyond what a person would write (`Writing instructions for Claude.md`, finding 17). They can be read together: the AI Fluency lesson itself says steps matter less with reasoning models and more when the task needs your own expertise or a specific method. On 9 November I found no page that measures this on Fable 5.2 or Opus 5.5 (helper's inference from the pages read).
- **Asking Claude to think first.** The AI Fluency lesson gives a sample line asking Claude to think carefully before answering (G2), though it limits this itself: reasoning models already think before acting by default, and the line is for assistants that don't. The Opus 5.5 page suggests removing such lines in chat, since effort controls thinking (`Current models.md`, B6). On Fable 5.2 thinking happens at high effort regardless (D1). Prompts that ask Claude to write its reasoning in the reply may be refused on several current models, Opus 5.6 and Sonnet 5.6 included.
- **Roles and personas.** The AI Fluency lesson encourages roles and even named personas (G2). The docs say a one-sentence role helps. The November 2025 blog says heavy-handed role prompting is often unnecessary (already in `Writing instructions for Claude.md`, "Where sources disagree"). Outside tests mostly measured something else: expert roles didn't reliably make answers more accurate (I5) and lowered knowledge scores in small open models (I6). In open-ended tasks they added depth on seven of eight models, though not on Claude Sonnet 4.6, and made all eight worse at strict instructions (I7). Anthropic's claim is about focus and tone, which these tests barely cover.
- **How many examples.** Docs and the Academy's newer tutorial (H7): 3 to 5. November 2025 blog: start with one. AI Fluency: try with none first. API course: one-shot or multi-shot depending on edge cases. (The docs-versus-blog split is already in `Writing instructions for Claude.md`.) OpenAI says to try reasoning models with none first, on a page written for its older ones, and Google Cloud says to experiment with the number (J3). No test found settles this for current models that think before answering.
- **Does tone matter?** On short multiple-choice questions, rudeness and threats changed nothing on four recent models (I2). A study of coding reports slightly lower scores for polite, sarcastic and threatening prompts than for neutral ones (I4). Only its abstract was read, and it gives no uncertainty. The tasks differ, so both could be right; a plain, neutral tone is safe under either.
- **How many instructions are too many?** One test found leading models including hundreds or thousands of required words (K2). Another found the best model failing more than half the time with seven fussy rules (K3). They measure different things: K2 counts the share of easy items kept, while K3 needs every hard rule met at once. The kind of rule, and whether rules clash (K4), matters more than the count alone.
- **Does asking for JSON make answers worse?** One paper found little or no loss for Claude Haiku 4.5 (J1); another found a drop of 36 points (J2). The second used a much longer template and hard maths, and most of the drop came from answers being cut off. For weaker models on hard problems, both support reasoning first and formatting after.
- **Are automatic prompt optimizers worth it?** GEPA's authors show it beating other automatic methods (L1). Tests by others found it mostly level with expert prompts on translation work (L2), and mostly no better than the untouched prompt on one strong reasoning model (L3, a small study).
- **When a result misses: steer or start over.** The rewritten Claude 101 says you don't have to start over (F14). Claude Code's guide says to clear the session after two failed corrections, and the AI Fluency lesson says a fresh chat sometimes works better (F9). They fit together: steer first, then restart if it keeps failing.
- **Asking for less thinking.** On Fable 5.2 a line asking for direct answers didn't stop the thinking at medium effort and above. On Sonnet 5.6 a strongly worded text cut it by more than half, with some loss of care (D1). These are different models and different wordings, so check your own model's page.
- **Which model to start with (settled since November).** The Models overview now says to start with Opus 5.6 for most work, and to use Fable 5.2 for demanding reasoning and long agent work, or when Opus 5.6 at higher effort still falls short. The Fable 5.2 launch post (9 November 2026) named Opus 5.5 because Opus 5.6 wasn't out yet. The old Claude 101 video that recommended Sonnet is no longer in the lesson.
- **Fable 5.2 versus Opus 5.5 (November, before Opus 5.6).** The launch post calls Fable 5.2 a step above Opus 5.5 on almost everything measured. It reports Fable 5.2 matching Opus 5.5's best score for about half the cost per task on a coding benchmark (FrontierCode, at High effort), and for under a tenth on a test of expert knowledge (Humanity's Last Exam, at Low effort). Yet it recommends starting most coding and knowledge tasks with Opus 5.5, and gives no reason. These are Anthropic's own figures and don't compare Fable 5.2 with Opus 5.6.
- **Default effort (no longer a conflict).** In November the Academy effort tutorial showed High as the default and the Fable 5.2 launch post said Medium in the Claude apps. The tutorial's picture no longer marks a default (D3).

## What first-party sources don't cover

- **Prompting advice written for school or academic projects** (a history paper, a lab report, studying for a class). The Academy has AI Fluency courses for students and educators, but the prompting detail I found is generic or business-focused. Searches tried (Academy): "prompting", "Description product process performance students prompt", "give Claude feedback on a draft, revise, specific feedback, start a new conversation".
- **Measured effects of everyday chat habits.** The only numbers are correlations from the AI Fluency Index and the API course's own example evals. Nothing from Anthropic measures, for example, how much saying what done looks like improves chat results, and the outside tests in sections I to L don't either. Searches: Academy "prompting"; web "claude.com prompting tips how to write better prompts Claude" (extended); "claude.com blog 2026 prompting Claude tips" (extended).
- **A current, first-party prompt generator or improver.** The 2024 Console tools are gone (A7). The first-party routes found are asking Claude to write or improve the prompt (F6), the Claude 3-era metaprompt notebook, and, for an app's prompts when you change models, a `/claude-api` command in Claude Code (A8). Searches: "Claude Console prompt improver generate prompt Workbench" (standard).
- **How to give feedback on long drafts specifically** (beyond being specific and correcting only what is wrong). Nothing found on, say, giving feedback in batches versus one point at a time.
- **Whether Fable 5.2's prompting findings hold in the Claude apps** (chat, Cowork) rather than the API and agent harnesses where they were tested. The page is written for API builders.
- **A Fable 5.2 consumer system prompt.** The System prompts index lists a Fable 5.2 entry; I did not read it (system prompts are covered in `Writing instructions for Claude.md`).
- **Dates for most Academy lessons and tutorials.** Most pages show no date.

## What the outside tests don't cover

- **Today's Claude models, mostly.** Only I2 and I3 include Claude 5 models (Opus 5.5 and Haiku 5.5), and they test tone and brevity. The tests here of tips, roles, sending a prompt twice, set formats and long lists of rules used older Claude models or none.
- **Where to put the question.** No test was found of putting it before or after long material on leading 2026 models.
- **How many examples work best** when a current model is allowed to think first.
- **An optimizer against a skilled prompt writer** on today's leading models.

## Sources

This list is from 9 November 2026. Pages opened later are named in the findings that use them.

- Prompt engineering overview, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview. Live doc, undated, read 9 November 2026.
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (and its `.md` version). Live doc, undated (lists Fable 5.2), read 9 November 2026.
- Old technique page addresses, read 9 November 2026: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables (both served Prompting best practices); https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prefill-claudes-response (served the Overview); https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-tools (served Prompting best practices).
- Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (and `.md`). Live doc, read 9 November 2026.
- What's new in Claude Fable 5.2, https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2. Live doc, read 9 November 2026.
- Introducing Claude Fable 5.2 and Claude Mythos 5.2, https://www.anthropic.com/claude-fable-and-mythos-5-2. 9 November 2026, read 9 November 2026.
- Models overview, https://platform.claude.com/docs/en/about-claude/models/overview. Live doc, read 9 November 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (headings and the Fable 5.2 mention only). Live doc, read 9 November 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (and `.md`). Live doc, read 9 November 2026.
- Prompting Claude Haiku 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5. Live doc, read 9 November 2026.
- System prompts index, https://platform.claude.com/docs/en/release-notes/system-prompts (list of models only). Live doc, read 9 November 2026.
- Define success criteria and build evaluations (served at https://platform.claude.com/docs/en/test-and-evaluate/eval-tool). Live doc, read 9 November 2026.
- How do I use the Workbench?, https://support.claude.com/en/articles/8606378-how-do-i-use-the-workbench. Updated 16 July 2026, read 9 November 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts. Updated 15 April 2026, read 9 November 2026.
- My prompt isn't giving me a helpful answer, https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer. Updated 16 March 2026, read 9 November 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 9 November 2026.
- Best practices for prompt engineering for 2026, https://claude.com/blog/best-practices-for-prompt-engineering. 10 November 2025, read 9 November 2026.
- Your first conversation with Claude (Claude 101), https://academy.claude.com/courses/claude-101/your-first-conversation-with-claude. Video December 2025, read 9 November 2026.
- Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated, read 9 November 2026.
- Claude 101 course page, https://academy.claude.com/courses/claude-101. Read 9 November 2026.
- AI Fluency: Framework and foundations, course page, https://academy.claude.com/courses/ai-fluency-framework-foundations. Read 9 November 2026.
- A closer look at Description, https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-description. Undated, read 9 November 2026.
- Effective prompting techniques, https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques. Undated, read 9 November 2026.
- The Description-Discernment loop, https://academy.claude.com/courses/ai-fluency-framework-foundations/the-description-discernment-loop. Undated, read 9 November 2026 (used for background; its steps repeat G1).
- Description & building great things (AI Fluency for builders), https://academy.claude.com/courses/ai-fluency-for-builders/description-building-great-things. Undated, read 9 November 2026.
- Description and Discernment (AI Fluency for creative work), https://academy.claude.com/courses/ai-fluency-for-creative-work/description-and-discernment. Undated, read 9 November 2026.
- Building with the Claude API, course page, https://academy.claude.com/courses/building-with-the-claude-api, and lessons: Prompt engineering (…/prompt-engineering), Being clear and direct (…/being-clear-and-direct), Being specific (…/being-specific), Structure with XML tags (…/structure-with-xml-tags), Providing examples (…/providing-examples). Undated, read 9 November 2026.
- Hand Claude Cowork your first task, https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Write a request Claude can work with (Introduction to Claude Tag), https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Write a prompt your app can ship, https://academy.claude.com/tutorials/write-a-prompt-your-app-can-ship. Undated, read 9 November 2026.
- Getting good at Claude: A research-backed curriculum, https://academy.claude.com/tutorials/getting-good-at-claude-a-research-backed-curriculum. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Getting started with Claude, https://academy.claude.com/tutorials/getting-started-with-claude. Undated; 2026 by content (helper's inference), read 9 November 2026.
- Prompting strategies for financial analysis, https://academy.claude.com/tutorials/prompting-strategies-for-financial-analysis. Undated, read 9 November 2026.
- How to select the right effort setting in Claude, https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat. Undated, read 9 November 2026.
- Explore what Claude can do for you (use case), https://academy.claude.com/use-cases/explore-what-claude-can-do-for-you. Undated, read 9 November 2026.
- Steerability (AI capabilities and limitations), https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability. Undated, read 9 November 2026.
- Anthropic Education Report: The AI Fluency Index, https://academy.claude.com/tutorials/the-ai-fluency-index. Published 23 February 2026, read 9 November 2026.
- The 4 Ds of AI Fluency — Behavioral Indicators, https://academy.claude.com/tutorials/the-4-ds-of-ai-fluency-behavioral-indicators. Undated, read 9 November 2026 (an interactive catalog; its page text had no detail to cite).
