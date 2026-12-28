# Getting strong writing out of Claude

What Anthropic's docs, posts and public skills say about steering prose: style, length, formatting, examples, generic or "AI-sounding" writing, drafting and revising, voice, and why drafts drift into covering every input. Findings 33 to 51, added 28 December 2026, bring in outside studies: what marks prose as AI-written, whether readers mind, what editing fixes, and what AI help does to a person's own writing. Detectors, labels and AI fiction are in `Creative work, media and games.md`; which model to pick is in `Model choice for writing (November 2026).md`.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too.

A note on where this applies: the developer docs below are written for API prompts. The "Claude.ai system prompt" findings describe Anthropic's own chat product and may not be in force in the Claude desktop app with a linked folder (unverified). Where a page was written for one model, that is said under "Current?".

**Updates, 22 December 2026** (newer than the findings they name):
- **Finding 12 ("start with one example"):** the 16 December 2026 page says 3 to 5 varied examples.
- **Finding 28 (custom styles):** styles are no longer in the apps.

## In short
As of 2026-12-28.

1. **Say who will read it, what it is for, and what the writing should be like.** Describing what you want works better than listing what to avoid. (1, 7)
2. **Clear out old style rules before adding new ones.** Some models follow them very closely: a sentence-length cap can make Fable 5.2's prose choppy, and a rule against bullets can cost Sonnet 5.6 the lists you need. (30, 2)
3. **Show examples of the style you want:** three to five, different from one another, because Claude can also pick up patterns you didn't mean to show. (11, 12, 16)
4. **If you list things to avoid, name the exact habits you see in your own model's drafts.** "Don't sound generic" tends to swap one habit for another (Anthropic says this about web design, so for prose it is a guess). A borrowed list of banned words is likely to go stale: 55% to 72% of telltale phrasings turned up in only one of a model family's two latest versions. (17, 33, 34)
5. **Don't stop at removing AI habits.** A model told to avoid a list of them was still caught by five practised readers voting together, and sounding human is not the same as being good. When you edit, look for awkward wording, weak sentence structure, needless explanation and clichés, the faults writers fixed most in 2024 models. (38, 40, 42, 46)
6. **Keep a piece short by choosing what goes in, not by squeezing the sentences, and give a length if you care about it.** In the chat app, Fable 5.2 is told to be brief and Opus 5.6 to aim for about 70% of any maximum, so ask Fable for depth and give Opus a target instead of a maximum (that last tip is our guess). Opus 5.6 is, rarely, too brief for detailed work such as legal review; then tell it not to leave points out, and expect a longer, dearer answer. (6, 31, 32)
7. **Draft, check against what you asked for, then revise, as separate steps.** Have a fresh chat that hasn't seen the work read it and say what is unclear. (21, 22)
8. **Make each correction specific, but don't fix everything a reviewer finds.** Someone asked for problems always finds some. Keep earlier drafts, because the last version isn't always the best. (19, 23, 26)
9. **To sound like yourself, give Claude a few things you really wrote, and turn each correction into a rule.** Expect it to fall short on casual writing: in a test of older models, about four in five blog imitations still failed a same-author check. Don't say the draft is yours when you want an honest opinion; older models were kinder to work the user claimed. (28, 29, 44)
10. **After AI has polished your writing, compare it with your original.** In studies of older models it could make a writer seem more extreme, and people who let it write most of an essay took a side less often. Telling it to keep your stance wasn't enough in one large test. (49, 50; `Designing AI systems (December 2026).md` 14)

## Findings

### A. Style, tone, register and formatting

#### 1. Say what the prose should be, not what to avoid, and make the prompt look like the output
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting
- **What it says:** The general prompting page's "Control the format of responses" lists four levers: describe the wanted form positively (its example replaces a ban on markdown with a request for smoothly flowing prose paragraphs); name the form with an XML tag around the prose sections; match the prompt's own style to the output, because a prompt full of markdown pulls the reply toward markdown; and, for finer control, a detailed formatting block. Under "Be clear and direct" it adds the "colleague test": if a colleague with little context would be confused by the prompt, so will Claude.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Output and formatting" > "Control the format of responses"; "General principles" > "Be clear and direct". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** The page says it covers current models, including Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1. Finding 2 qualifies the detailed anti-markdown block for Fable 5.1. **28 December 2026:** The page now covers Opus 5.6, Sonnet 5.6 and Fable 5.2 as well, and all four tips are still there; on matching the prompt's style it now says only that a prompt's formatting "might influence" Claude's.

#### 2. The old anti-bullet block can over-correct on Fable 5.1; use a "when formatting fits" rule instead
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, fable-5.1 | see: 30
- **What it says:** The general page still carries a long sample block asking for flowing prose and no lists unless the items are truly discrete. Directly after it, the page warns that Fable 5.1 already formats less than earlier models, so on that model the block can suppress structure the content needs; remove it or use the shorter rule from the Fable 5.1 page. That page ("Formatting in chat") says earlier models overused bullets and bold, while Fable 5.1 tends the other way (less bold, fewer headers, lists and quotation marks). Its replacement rule: use lists when asked or when the content is multifaceted enough to need them, honour requests for minimal formatting, and keep conversational, personal or emotional exchanges in plain prose.
- **Source:** Prompting best practices (URL above), "Control the format of responses" (the note after the sample block); Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Formatting in chat". Both live docs, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1 (current). "What's new in Claude Fable 5.1" lists the same change under "Behavior differences" > "Changed from Claude Fable 5". **28 December 2026:** Fable 5.1 was replaced on 9 November and Fable 5.2's page has no such section, but the warning about the old anti-bullet block still matters: the general page now gives it for Sonnet 5.6 too. The "What's new" address now opens the Fable 5.1 overview, which no longer lists behaviour changes; the Fable 5.1 prompting page still describes this one.
- **Find on page:** "tends toward the opposite: it uses bold less"

#### 3. [Replaced 9 Nov 2026, see 30] Fable 5.1 can write dense, mannered prose; define the anti-pattern or ask plainly to remove it
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, fable-5.1 | see: 30
- **What it says:** Fable 5.1's writing has few stock phrases and little unexplained jargon, but in some cases it is denser than Fable 5's: longer sentences and fewer paragraph breaks. The page's own advice is that an instruction defining the anti-pattern, mannered prose, helps. Its suggested wording (sample prompt text, not the page's own advice) defines mannered prose as metaphor and flourish used in place of direct statement (setting a dial-turning metaphor against plainly saying a parameter is worth varying, and a phrase about a point earning its keep against saying the point still matters). The same sample text says why it irritates (the reader works harder so the writer can perform) and why it is imprecise (metaphors bring connotations the writer didn't choose), and gives the fix: use the literal phrase when one exists. The page prefers putting this in a user message rather than the system prompt, and says a one-line version also tends to work: "Please remove all mannered prose."
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Writing density". Live doc, undated, read 31 October 2026. Also listed in "What's new in Claude Fable 5.1", https://platform.claude.com/docs/en/models/fable-5-1/whats-new-fable-5-1, "Behavior differences".
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1 (current). No equivalent note on the Opus 5.5 or Sonnet 5.5 pages. **28 December 2026:** Fable 5.2's page has no note on mannered prose and offers a different text for clearer reports; the wording here is still on the Fable 5.1 prompting page for anyone using that model, though the "What's new" address now opens the Fable 5.1 overview, which no longer lists behaviour changes.

#### 4. Opus 5.5's writing is reported as plainer, and it follows the writing rules it is given
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-09-22 | checked: 2026-12-28 | shelf: 120d | about: writing, opus-5.5 | see: Model choice for writing (November 2026) W23
- **What it says:** The Opus 5.5 announcement's communication section says the model communicates more naturally than earlier models, puts the most important information first, uses less jargon and fewer idiosyncratic phrases, and follows a user's writing rules. Customer quotes include Ramp ("writes like a good colleague, and follows our writing rules") and Box (40% less verbose without losing accuracy). These are vendor and customer claims about work documents.
- **Source:** Introducing Claude Opus 5.5, https://www.anthropic.com/claude-opus-5-5, communication section and customer quotes. Published 22 September 2026.
- **Kind:** Anthropic news
- **Current?** Current model. The Opus 5.5 prompting page adds that Opus 5.5 does the same task with fewer tokens than Opus 5 and that existing Opus 5 prompts should perform well without changes. **28 December 2026:** True of Opus 5.5 only. Opus 5.6 replaced it on 21 December, its launch page makes no such claim about its prose, and many early reviewers found its explanations cryptic.

#### 5. Fable 5.1's announcement also reports better, more instruction-following writing
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2026-09-15 | checked: 2026-12-28 | shelf: never | about: writing, fable-5.1
- **What it says:** Customer quotes on the Fable 5.1 launch page single out the writing: Canva says it is more understandable and follows their writing guidance better, and that in blind tests against Fable 5 they preferred its writing; Jane Street says it stays readable over long multi-step tasks; Crosby says its edits to documents were more concise, with smaller changes on average. Nothing on the page is about creative writing.
- **Source:** Introducing Claude Fable 5.1 and Claude Mythos 5.1, https://www.anthropic.com/claude-fable-and-mythos-5-1, customer quotes. Published September 2026 (day not captured).
- **Kind:** Anthropic news
- **Current?** Current model. These are customer claims, not Anthropic measurements. **28 December 2026:** Customer comments from the launch of a model that Fable 5.2 replaced on 9 November; the page gives 15 September as its date. For Fable 5.2 see `Model choice for writing (November 2026).md` W4 and W7.

#### 6. Keep text short by choosing what goes in, not by compressing sentences; write for a reader who saw none of the work
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, fable-5, fable-5.2
- **What it says:** The Fable 5 page's own line ("Strong instruction following") is that a short brevity instruction is as effective as listing each pattern. The Fable 5 page's suggested brevity instruction (sample prompt text) says: lead with the outcome, and keep output short by being selective, which it defines as dropping details "that don't change what the reader would do next", not by compressing into fragments, abbreviations, arrow chains or jargon. Its suggested readability addendum (also sample text, under "Readability when communicating with the user") says a final summary is for a reader who didn't see the working thread: drop the shorthand and labels built up while working, write complete sentences, and choose clear over short.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Strong instruction following" and "Readability when communicating with the user". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5. The Fable 5.1 page doesn't repeat these sections and doesn't contradict them. The selection principle (cut what doesn't serve the reader rather than squeezing sentences) is the closest first-party statement against covering every input. **28 December 2026:** Written for Fable 5, but the Fable 5.2 page repeats the main point in new words: write for a smart reader who saw none of the work, and leave out unneeded detail (`Prompting.md` E4). The exception is work that must be a full record (31).

#### 7. Say who the output is for and what it is for
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-11-10 | checked: 2026-12-28 | shelf: 120d | about: writing, prompting
- **What it says:** Anthropic's prompt-engineering article lists the purpose or audience of the output as context to give, says explaining why something matters helps the model target its response, and says examples help when a specific tone or style is needed. It also warns that longer, more complex prompts are not always better.
- **Source:** Prompt engineering best practices for 2026 (H1: "Best practices for prompt engineering for 2026"), https://claude.com/resources/articles/best-practices-for-prompt-engineering, "Provide context and motivation"; "Use examples"; "Common mistakes to avoid". Dated 10 November 2025; the body names Claude 4.x and Claude 5 generation models.
- **Kind:** Anthropic docs (claude.com resources article)
- **Current?** Its examples warning names Claude 4.x models. Nothing newer contradicts the audience point; the live prompting page says the same about context and motivation ("Add context to improve performance"). **28 December 2026:** The page still says this and nothing newer contradicts it.
- **Find on page:** "Explaining the purpose or audience for the output"

#### 30. Old style rules can now make the writing worse, so clear them out before adding new ones
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, instructions, opus-5.6, sonnet-5.6, fable-5.2
- **What it says:** Anthropic's pages for all three newest models warn about style rules written for older ones.
  - **Opus 5.6:** if its writing is hard to follow, remove outdated rules, such as ones telling it to drop grammar to save words. In Anthropic's testing it wrote more naturally without them.
  - **Fable 5.2:** it follows style rules closely, so a hard limit such as 20 words a sentence can make its prose choppy.
  - **Sonnet 5.6:** it follows formatting rules very closely. Given Anthropic's own sample prompt for less Markdown (bullets, bold, headings), it almost never used a list unless asked.
- **Source:** Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, "Make writing easier to follow". Prompting Claude Fable 5.2, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2, "Review prompts and harnesses designed for earlier models". Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Review formatting instructions". Those sections read.
- **Kind:** documented. Anthropic on its own models; it mentions testing for Opus and Sonnet but gives no figures.
- **Current?** Yes, for today's three larger models. It takes over from the Fable 5.1 advice in 2 and 3. More on each model: `Current models.md` H7 and J1.
- **Find on page:** "remove outdated style rules from your system prompt" ; "can make its prose choppy" ; "the model almost never used a list unless the user asked for one"

### B. Length

#### 8. [Replaced 21 Dec 2026, see 31] Opus models write long documents by default; calibrate length explicitly
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, opus-5 | see: 31
- **What it says:** On Opus 5, user-facing replies run longer than on earlier Opus models, and files it writes (reports, Markdown documents) are often longer too. Effort controls thinking, not visible length, so length has to be asked for. Its sample line for written documents: match length to what the task needs and "do not pad with filler sections, redundant summaries, or boilerplate".
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, "Response length and verbosity"; "Written deliverable length". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5. The Opus 5.5 page has no length section, says Opus 5 patterns remain a reasonable starting point, and says Opus 5.5 uses fewer tokens per task. The general page still names Opus 5 as the long-reply exception. **28 December 2026:** True of Opus 5 only: Opus 5.6 writes more briefly than Opus 5.5, so the usual fix can now run the other way.

#### 9. [Replaced 9 Nov 2026, see 32] Anthropic's own chat prompt asks that every word add something, and bans a few hollow modifiers
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: 2026-09-01 | checked: 2026-12-28 | shelf: 120d | about: writing, claude-app, fable-5.1 | see: 32
- **What it says:** The current claude.ai system prompt for Fable 5.1, under `<tone_and_formatting>`, says each word should mean something different and additive, that cliché phrases usually add no meaning, and that Claude should work out the most important thing to say for the audience, problem and context before writing. It tells Claude to avoid "genuinely", "honestly" and "straightforward" because they read as disingenuous. Under `<lists_and_bullets>` it asks for the minimum formatting needed for clarity and no formatting in friendly, personal or emotional chats, because formatting makes the tone more formal. Quote: "Every word in Claude's response should mean something different and additive."
- **Source:** Claude Fable 5.1 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-1, version of 30 October 2026, `<tone_and_formatting>` and `<lists_and_bullets>`. The "additive" and cliché lines are in both the 30 October and the 1 September versions; the October version adds only a line against quoting or paraphrasing the user's messages and a line about extra care when someone shares a hard experience.
- **Kind:** Anthropic docs (published system prompt)
- **Current?** Current (one day old). It is the claude.ai chat prompt; whether it is in force in the desktop app with a linked folder is unverified. **28 December 2026:** Only the Fable 5.1 chat prompt has the "additive" line and the banned words; the prompts for Fable 5.2 (9 November) and Opus 5.6 (21 December) have neither. As advice to a writer it is still sound.

#### 10. A request to change one thing gets the change, not the whole piece again
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-22 | checked: 2026-12-28 | shelf: 120d | about: writing, claude-app, opus-5.5, opus-5.6
- **What it says:** The Opus 5.5 claude.ai system prompt says Claude matches its effort to the ask: a request to change one thing in a longer piece gets that change, not the whole piece again, unless the full version is asked for. For reports and documents it asks for prose without bullets or numbered lists unless a list or ranking is requested, and lists inside prose are written inline as a run of items in a sentence. Quote: "a request to change one thing in a longer piece gets the change".
- **Source:** Claude Opus 5.5 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5, version of 27 October 2026, `<tone_and_formatting>` > `<lists_and_bullets>`.
- **Kind:** Anthropic docs (published system prompt)
- **Current?** Current. Same caveat as finding 9 about the desktop app with a linked folder. **28 December 2026:** The Opus 5.6 chat prompt of 21 December keeps this and adds an exception for when the person "is ready to send it". Fable 5.2's chat prompt has the rule on prose in reports but not the one on single changes.

#### 31. Opus 5.6 writes shorter than Opus 5.5; for detailed work, tell it not to leave points out
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, opus-5.6
- **What it says:** Opus 5.6 is more concise than Opus 5.5 and, in rare cases, too terse for detailed work such as legal review. The suggested fix tells it not to set itself a word, page or item target, to keep each point tight, and never to shorten by dropping points, because the reader won't go back to the sources. The summary stays short and the body runs as long as it needs. In Anthropic's testing this made legal work more complete, but legal and research answers came out 25 to 35% longer and cost 15 to 25% more, so the page says not to use it by default.
- **Source:** Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, "Ask for full detail in written work". Page read in full.
- **Kind:** documented. Anthropic testing its own model; the size of the test isn't given.
- **Current?** Yes, Opus 5.6 only. It replaces 8, where Opus 5 wrote too much. Finding 6 (keep it short by choosing what goes in) still suits most writing; this is for work that has to be a full record.
- **Find on page:** "never shorten the work by leaving points out"

#### 32. The chat app already tells Claude how long to be: Fable 5.2 to be brief, Opus 5.6 to aim for about 70% of a word limit
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: writing, claude-app, opus-5.6, fable-5.2
- **What it says:** Anthropic publishes the standing instructions behind its chat apps.
  - **Fable 5.2:** keep answers focused and brief, and explain things with a short summary unless asked to go deep. So ask when you want depth.
  - **Opus 5.6:** given a maximum word or character count, aim for about 70% of it, because its replies come out longer than it estimates. It should stay just under the limit when editing your own text or writing for a form or application.
  - **In tests** of nearly the same text for developers, almost all replies stayed within the limit, most about 20% under it. So if you want 500 words, saying "about 500" may work better than "at most 500" (our inference, not tested).
- **Source:** Claude Opus 5.6 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-6, version of 21 December 2026, and Claude Fable 5.2 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-2, version of 9 November 2026, both `<tone_and_formatting>`. Test result: Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, "Keep replies within a word limit". Those sections read.
- **Kind:** documented. The first two are Anthropic's instructions to its models, not proof that they always follow them.
- **Current?** Yes: these are the newest versions. They cover claude.ai and the phone apps; whether they apply in the desktop app with a linked folder is unverified. This replaces 9, which described Fable 5.1's prompt.
- **Find on page:** "Claude aims for about 70% of it" ; "Claude gives a high-level summary unless an in-depth one is specifically requested" ; "most were about 20 percent under it"

### C. Examples (few-shot)

#### 11. Examples steer tone and structure strongly; make them varied so unintended patterns aren't copied
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting
- **What it says:** The general page calls examples one of the most reliable ways to steer format, tone and structure. Examples should be relevant (close to the real use), diverse ("vary enough that Claude doesn't pick up unintended patterns") and wrapped in `<example>` tags so they aren't read as instructions. It suggests 3 to 5, and says you can ask Claude to check your examples for relevance and diversity or generate more. It doesn't use the words "over-copy"; the diversity rule is its answer to that risk.
- **Source:** Prompting best practices (URL above), "General principles" > "Use examples effectively". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Covers current models. **28 December 2026:** The page still says all of this, including 3 to 5 examples, and now covers Opus 5.6, Sonnet 5.6 and Fable 5.2.

#### 12. Current models attend closely to details in examples; start with one and add more only if needed
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-11-10 | checked: 2026-12-28 | shelf: 120d | about: writing, prompting | see: 11
- **What it says:** The prompt-engineering article warns that Claude 4.x and similar models "pay very close attention to details in examples", so examples should show only the behaviours you want and minimise patterns you don't. Its tip: start with one example and add more only if the output still misses.
- **Source:** Prompt engineering best practices for 2026 (URL above), "Use examples". Dated 10 November 2025.
- **Kind:** Anthropic docs (claude.com resources article)
- **Current?** Written naming Claude 4.x; nothing newer found that changes the warning. Its "start with one" conflicts with the live page's "3 to 5" (see "Where sources disagree"). **28 December 2026:** The warning about details in examples is still on the page and still fits, but the tip to start with one example gives way to the live page's 3 to 5.

#### 13. Curate a few canonical examples instead of a laundry list of rules and edge cases
- **Track:** status: current | by: Anthropic (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield) | from: anthropic | published: 2025-09-29 | checked: 2026-12-28 | shelf: 120d | about: prompting, context, agents
- **What it says:** In "The anatomy of effective context", Anthropic recommends a set of "diverse, canonical examples" that show the expected behaviour, and says teams often stuff a laundry list of edge cases into a prompt instead, which it does not recommend. The same section describes the "right altitude" for instructions: between brittle hard-coded logic and vague guidance that assumes shared context.
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, "The anatomy of effective context". Published 29 September 2025.
- **Kind:** Anthropic engineering post
- **Current?** Pre-dates the 5.x models; nothing newer found that replaces it. The laundry-list line is already in the 30 October notes; the examples half is new here. **28 December 2026:** The post is unchanged, and the live prompting page still asks for a few varied examples (11).

#### 14. One complete example with a reason attached can fix a specific writing habit
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, citations, fable-5.1
- **What it says:** To stop Fable 5.1 reproducing source passages without quotation marks, the page's fix is one complete example in the system prompt: the request, a correct response, and a sentence explaining why it is correct. The example's rationale praises a response organised around a comparison rather than a walk through each source, with each source conveyed in the writer's own indirect speech and only one short marked quotation.
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Quoting retrieved sources". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Fable 5.1. **28 December 2026:** The section is still there, but it was tested on Fable 5.1, which Fable 5.2 replaced on 9 November; the Fable 5.2 page doesn't repeat it. One example with its reason attached is still a reasonable thing to try.
- **Find on page:** "add one complete example of a correct response"

#### 15. Fable 5.1 may lift source wording without marking it
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, citations, copyright, fable-5.1
- **What it says:** When summarising documents, Fable 5.1 is more likely than Fable 5 to reproduce passages of the source without marking them as quotations ("What's new" lists this as a behaviour change). The fix is finding 14.
- **Source:** What's new in Claude Fable 5.1, https://platform.claude.com/docs/en/models/fable-5-1/whats-new-fable-5-1, "Behavior differences" > "Changed from Claude Fable 5"; Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Quoting retrieved sources". Live docs, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Fable 5.1 only. **28 December 2026:** Still stated on the Fable 5.1 prompting page (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Quoting retrieved sources"), but the "What's new" address now opens the Fable 5.1 overview, which no longer lists behaviour changes. Shown only on Fable 5.1. The Fable 5.2, Opus 5.6 and Sonnet 5.6 prompting pages don't mention it, which doesn't prove it is fixed, so still check summaries for copied wording.
- **Find on page:** "reproduce passages of the source text without marking them"

#### 16. Examples carry style better than descriptions; templates can be marked as flexible defaults
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, skills
- **What it says:** The Agent Skills guide says examples show the wanted style and level of detail more clearly than descriptions alone. For templates, it separates strict ones (always use this exact structure) from flexible ones, presented as "a sensible default format, but use your best judgment". Its "Set appropriate degrees of freedom" section: give high freedom where several approaches are valid and decisions depend on context, and low freedom only for fragile, must-be-exact steps.
- **Source:** Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, "Set appropriate degrees of freedom"; "Template pattern"; "Examples pattern". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Live; no model named in these sections. **28 December 2026:** All three passages are still on the page.

### D. Generic, "AI-sounding" or default writing

#### 17. A general "avoid generic" instruction just swaps one default for another; name the specific patterns
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: design, prompting, opus-5.5
- **What it says:** Asked for frontend work with no design direction, Opus 5.5 falls back on a few default styles, and a general instruction to avoid a generic AI look "mostly swaps one default for another". It responds well to a list of specific patterns to avoid. The page advises working iteratively: see which defaults the first result used, then extend the list.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Frontend design defaults". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Written for Opus 5.5 (current). It is about visual design; that the same holds for prose is an inference, not a documented finding. Finding 3 (Fable 5.1 "mannered prose", defined with concrete examples) is the prose-side counterpart. **28 December 2026:** Tested on Opus 5.5, for web design. The Opus 5.6 page says to keep prompts that work on 5.5 but gives different design advice: its visuals are plain unless you ask for more.

#### 18. Anthropic's design skill checks a plan against what it would produce for any similar prompt
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-09-03 | checked: 2026-12-28 | shelf: 120d | about: design, skills, writing
- **What it says:** The frontend-design skill, updated in September 2026 so it avoids generic design defaults, lists common defaults and says they "are defaults rather than choices": legitimate for some briefs, but they turn up whatever the subject. The brief's own words always win. Before building, the plan is reviewed against the brief: any part that reads like the generic default for any similar page (found by working through a similar prompt to see whether you land somewhere similar) is revised, and the change is explained. Its copywriting section asks what the words need to say before writing any.
- **Source:** anthropics/skills, skills/frontend-design/SKILL.md, https://github.com/anthropics/skills (read from a clone of the repo), opening sections, the plan-review paragraph and the writing section. Last changed 3 September 2026 (commit "Update frontend-design skill to avoid generic design defaults").
- **Kind:** Anthropic GitHub
- **Current?** Current (September 2026). Design-focused; carrying it over to prose (for example, "could this paragraph be about anything?") is an inference. **28 December 2026:** The skill still has these passages.

#### 19. The wording of grading criteria steers the writer, sometimes in ways nobody intended
- **Track:** status: partly | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: evals, judges, design, opus-4.5, opus-4.6
- **What it says:** In Anthropic's long-running harness work, the generator and the evaluator were given the same four design criteria. An "originality" criterion failed template defaults and telltale AI patterns. The author found the criteria wording "steered the generator in ways I didn't fully anticipate": one phrase pushed designs toward a particular look. Over 5 to 15 rounds, scores rose and then levelled off. Later versions tended to be better as a whole, but the author regularly saw cases where he preferred a middle one to the last. The evaluator was calibrated with few-shot examples carrying detailed score breakdowns.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, the sections on grading subjective quality (criteria, iterations, evaluator calibration). Published 24 March 2026.
- **Kind:** Anthropic engineering post
- **Current?** Written in the Opus 4.x era (before the 5.x models); nothing newer found that replaces it. The 30 October notes cite this post for evaluator leniency; the points about criteria wording and middle iterations are new here. **28 December 2026:** One engineer's experience with web design on Opus 4.5 and 4.6, not repeated on today's models that we found; still a good reason to watch the wording of your criteria. The line on middle versions was corrected today: it had left out that later versions tended to be better overall.

#### 33. Thousands of words and phrasings give a model away, and they differ by family and version
- **Track:** status: current | by: Graphite (Gregory Druck, José Luis Paredes, Ethan Smith) | from: outside | published: 2026-09-16 | checked: 2026-12-28 | shelf: 120d | about: writing, opus-5, gpt-6-astra, gemini-3.1-pro
- **What it says:** Graphite had nine models each write 10,000 web articles on the topics of 10,000 human articles from before ChatGPT. It then counted words, phrases and sentence patterns the models used at least twice as often as people ("tells"). It found 12,877, and 65% belonged to only one model family. Between the two latest versions of each family, 55% to 72% were found in only one of the two. Eleven well-known tells, such as "delve" and "it is important to note", are weaker in the latest models than in the earliest tested, while new ones keep appearing. So a fixed list of banned words is likely to go stale with each release (our inference).
- **Source:** AI Tells, https://graphite.io/research/ai-tells, "AI Writing Has Many Tells", "Tells Appear and Disappear Between Model Versions", "Methodology", "Limitations". Read in full.
- **Kind:** measured. A marketing agency's own study, not peer reviewed. One general prompt, web articles only; the authors say another prompt would probably change the tells.
- **Current?** Covers Opus 4, 4.6 and 5 and models from OpenAI and Google. Opus 5.5 was added later (34); Fable was left out and Opus 5.6 came after.
- **Find on page:** "65% of tells are unique to one model family" ; "55% to 72% of tells are unique"

#### 34. Opus 5.5 almost stopped using em dashes and its prose is less mannered, but it has nearly as many tells as Opus 5
- **Track:** status: partly | by: Graphite (Gregory Druck, José Luis Paredes, Ethan Smith) | from: outside | published: 2026-10-01 | checked: 2026-12-28 | shelf: 120d | about: writing, opus-5.5 | see: 33
- **What it says:** On the same article topics as 33, em dashes fell 99% from Opus 5 to Opus 5.5 (2.92 to 0.015 per 1,000 words, now far below human writers). A score for mannered prose fell 37% (16.75 to 10.57 out of 100; human articles score 6.65). Its overall mix of words also moved closer to human writing. But the number of tells fell only 4%, from 2,666 to 2,548. Examples, with how many times the human rate: "this matters" (116), "why _ matters" (92), "rather than simply" (32), "dependable" (23).
- **Source:** AI Tells: Opus 5.5 Update, https://graphite.io/research/ai-tells-opus-5-5-update. Read in full.
- **Kind:** measured. Same agency, method and limits as 33. The mannered-prose score is Claude Opus 5's judgment, made without being told who wrote the text.
- **Current?** True of Opus 5.5. Opus 5.6, Sonnet 5.6 and Fable 5.2 were not measured, so don't assume they share its habits.
- **Find on page:** "Opus 5.5 uses 0.015 em dashes per 1,000 words" ; "just 4% fewer than the 2,666"

#### 35. People's web articles vary sentence length more, and are more personal and informal, than a model's
- **Track:** status: current | by: Graphite (Gregory Druck, José Luis Paredes, Ethan Smith) | from: outside | published: 2026-09-16 | checked: 2026-12-28 | shelf: 365d | about: writing, opus-5, gpt-6-astra, gemini-3.1-pro
- **What it says:** In the study in 33, sentence length varied much less within AI articles than within human ones. People more often wrote in the first person, spoke to the reader, told small anecdotes and used casual qualifiers such as "pretty" and "sort of". They used exclamation marks more than a hundred times as often as Opus 5, GPT-6 Astra or Gemini 3.1 Pro, and far more asides in parentheses.
- **Source:** AI Tells, https://graphite.io/research/ai-tells, "AI Uses a Wider Vocabulary Within Articles", "Human Writing Is More Personable and Informal", "Limitations". Read in full.
- **Kind:** measured. An agency's study of web articles. It shows differences and did not test whether adding these traits makes a piece better.
- **Current?** Models of September 2026, given a general prompt. The authors note a model could be told to write with some of these traits.
- **Find on page:** "Sentence lengths vary much less in AI writing"

#### 36. Models tuned to follow instructions wrote a dense, noun-heavy style even when continuing casual text
- **Track:** status: partly | by: Carnegie Mellon University (Alex Reinhart, David West Brown and others) | from: expert | published: 2024-10-21 | checked: 2026-12-28 | shelf: 365d | about: writing, post-training, gpt-4o, llama-3 | see: 33
- **What it says:** Six models were given the first part of human texts, from academic papers to blogs and TV scripts, and asked to continue them. GPT-4o used present participle clauses ("..., highlighting X") at 5.3 times the human rate, nouns made from verbs or adjectives ("reduction", "destruction") at 2.1 times, and joined pairs of phrases at 1.9 times. "Camaraderie" and "tapestry" ran at over 150 times the human rate. Llama 3 before instruction tuning was much closer to people than after it, which suggests the tuning adds the style.
- **Source:** Do LLMs write like humans? Variation in grammatical and rhetorical styles, https://arxiv.org/pdf/2410.16107 (v2, August 2025; published in PNAS, 2025). Main results and discussion read.
- **Kind:** measured. Peer reviewed.
- **Current?** Only GPT-4o, GPT-4o mini and Llama 3; no Claude. The favorite words have changed since (33, 38), and we found no repeat of the grammar results on today's models.
- **Find on page:** "participial clauses at 5.3 times the rate of humans"

#### 37. In 2024 biomedical abstracts, AI showed up as a jump in style words, mostly verbs and adjectives
- **Track:** status: history | by: University of Tübingen and Northwestern University (Dmitry Kobak and others) | from: expert | published: 2024-06-11 | checked: 2026-12-28 | shelf: never | about: writing
- **What it says:** Across 15 million PubMed abstracts from 2010 to 2024, 379 style words appeared in 2024 far more than earlier trends predicted; 66% were verbs and 14% adjectives. "Delves" appeared 28 times as often as expected. The authors estimate that at least 13.5% of 2024 abstracts had been through a chatbot, and about 40% in the most affected groups of papers.
- **Source:** Delving into LLM-assisted writing in biomedical publications through excess vocabulary, https://arxiv.org/pdf/2406.07016. Results and discussion read.
- **Kind:** measured. Published in Science Advances, 2025. It counts words across a whole collection, so it can't say whether any one abstract used AI.
- **Current?** A record of 2024. Its word list is no guide to today's models (33, 38).
- **Find on page:** "at least 13.5% of 2024 abstracts"

#### 38. Wikipedia's field guide sorts telltale words by model era, and says the signs are not themselves the problem
- **Track:** status: current | by: Wikipedia (WikiProject AI Cleanup) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: writing
- **What it says:** The guide lists words typical of 2023 to mid-2024 ("delve", "tapestry"), mid-2024 to mid-2025, and mid-2025 to mid-2026 ("highlighting", "showcasing"), and says "delve" dropped off sharply in 2025. It also lists the rule of three, "It's not ..., it's ..." contrasts and "-ing" phrases tacked on to add analysis. It calls itself descriptive, not a set of rules. Treating the signs as the thing to fix can just make AI text harder to detect, it says; the real problems lie deeper. It counts perfect grammar and formal prose as poor evidence of AI.
- **Source:** Wikipedia:Signs of AI writing, https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing, introduction, "High density of 'AI vocabulary' words", "Negative parallelisms", "Rule of three", "Ineffective indicators". Those sections read.
- **Kind:** opinion. Volunteer editors' observations, with some studies cited. An advice page, not Wikipedia policy, and about encyclopedia articles.
- **Current?** Kept up to date, but its word lists stop at mid-2026.
- **Find on page:** "this list is descriptive, not prescriptive" ; "that could just make detection harder"

#### 39. Asking Opus 4.6 for prose without markdown almost ended its em dashes; GPT-4.1 kept some even when told to use none
- **Track:** status: partly | by: E. M. Freeburg (independent) | from: outside | published: 2026-03-27 | checked: 2026-12-28 | shelf: 365d | about: writing, prompting, opus-4.6, gpt-4.1 | see: 34
- **What it says:** Adding "flowing prose, no markdown" to an essay prompt cut Opus 4.6 from 9.09 em dashes per 1,000 words to 0.19, and GPT-4.1 only from 10.62 to 9.10. In a second run that also said "Do not use em dashes", Opus 4.6 fell to zero while GPT-4.1 still used 3.86, down from 11.51 with no rule. So whether a punctuation rule works depends on the model. Eight published human essays ranged from 0.33 to 17.12, so an em dash alone proves little.
- **Source:** The Last Fingerprint: How Markdown Training Shapes LLM Prose, https://arxiv.org/pdf/2603.27006, tables 1 and 2 and "Limitations". Results and limitations read.
- **Kind:** measured. One independent author, a preprint, with about 10,000 words per model and condition. His explanation, that em dashes are left over from markdown training, is a hypothesis.
- **Current?** Both models are old. Opus 5.5 hardly uses em dashes even without being asked (34).
- **Find on page:** "Claude Opus 4.6 drops from"

#### 40. Telling a model to avoid a written list of AI signs did not fool practised readers as a group
- **Track:** status: partly | by: University of Maryland and others (Jenna Russell, Marzena Karpinska, Mohit Iyyer) | from: expert | published: 2025-01-26 | checked: 2026-12-28 | shelf: 365d | about: writing, prompting | see: Creative work, media and games C2
- **What it says:** Five people who often use AI for writing described the signs they look for. OpenAI's o1-pro was then given that list and told to write articles that avoid them. The five, voting together, still sorted all 60 articles correctly (30 AI, 30 human), though they were less sure, and one of them missed every AI article. Over the whole study their reasons most often mentioned vocabulary (53%), sentence structure (36%), grammar and punctuation (25%) and originality (24%). So cleaning up words leaves other signs. On an easier GPT-4o set, four people who rarely wrote with AI did no better than chance.
- **Source:** People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text, https://arxiv.org/pdf/2501.15654, sections 2 and 3. Those sections read.
- **Kind:** measured. Peer reviewed (ACL 2025), but only five expert readers and only English non-fiction under 1,000 words. It tests spotting AI, not whether the writing is good.
- **Current?** Models of 2024 and early 2025. No repeat on today's was found. The overall detection result and software detectors: `Creative work, media and games.md` C2 to C5.
- **Find on page:** "humanization does not fool our experts"

#### 41. One "not X, but Y" in a chatbot's reply did no measurable harm, though most readers knew the habit
- **Track:** status: partly | by: Tsinghua University (Guobin Wang, Xiaoce Wang and others) | from: expert | published: 2026-09-11 | checked: 2026-12-28 | shelf: 365d | about: writing
- **What it says:** 83 people rated replies labelled as AI that opened either with the contrast or with a direct statement. There was no significant difference in mood, overall rating, awkwardness, feeling pushed or acceptance, and the contrast seemed slightly more humanlike (d = 0.22, a small effect). Across this and a second experiment (242 people), 80% had already noticed AI's repeated use of it, and on average those people mildly disliked it. The authors stress that finding no difference doesn't prove there is none.
- **Source:** It Is Not the Phrase; It Is the Expectation, https://arxiv.org/pdf/2612.17367, abstract, sections 4 to 5.1 and 6.5. Read in part.
- **Kind:** measured. Preprint. Participants averaged 22 and were recruited through WeChat; the replies were written in advance.
- **Current?** Recent, but each reply used the phrase once, so it can't show what happens when the habit repeats through a long text.
- **Find on page:** "consistent evaluative or behavioral penalty"

### E. Drafting and revising

#### 20. Draft, critique it as an expert would, then revise; and be honest about the work
- **Track:** status: partly | by: Anthropic (Amanda Askell and others) | from: anthropic | published: 2026-01 | checked: 2026-12-28 | shelf: 120d | about: constitution, writing, sycophancy | see: Writing instructions for Claude 25
- **What it says:** Among the things the constitution says Claude can do for the most helpful response ("Balancing helpfulness with other values"): work out what is really being asked and what an ideal response would look like from the person's side, imagine how relevant experts would answer, get the content right before the form, and draft a response, critique it honestly as an expert evaluator would, then revise. On honesty it says Claude should be "diplomatically honest rather than dishonestly diplomatic" and should avoid empty validation. On length: match it to the request's complexity, without padding or repetition, and without cutting short a task that needs length.
- **Source:** Claude's Constitution, https://www.anthropic.com/constitution, "Being helpful" > "Balancing helpfulness with other values"; honesty section; instructable behaviours / format passage. The page is undated (it calls itself a perpetual work in progress); read 31 October 2026.
- **Kind:** Anthropic research / policy document
- **Current?** In force for current models as far as found. Its self-critique heuristic sits alongside finding 21 and the Fable 5 note that fresh-context verifiers beat self-critique (30 October notes). **24 December 2026:** January's text. The constitution's second version (21 December 2026, same address) no longer has the passage on drafting, critiquing and revising, nor the one on length; honest feedback and no empty validation stay. Anthropic says a passage left out is not always a change of view (https://www.anthropic.com/news/updating-claudes-constitution). See `Writing instructions for Claude.md` 25. **28 December 2026:** The page today still has "diplomatically honest, but not dishonestly diplomatic" and the warning on empty validation; drafting, critiquing and length are gone. For revising, use 21.

#### 21. The basic revision loop is draft, review against criteria, refine, as separate steps
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, prompting, opus-5
- **What it says:** Under "Chain complex prompts", the most common pattern is self-correction: generate a draft, have Claude review it against criteria, then have it refine based on the review, each as a separate call so the steps can be inspected or branched. Under "Leverage thinking and interleaved thinking capabilities", the page says appending a check against test criteria catches errors, but on Opus 5 explicit verification instructions cause over-verification and should be removed.
- **Source:** Prompting best practices (URL above), "Agentic systems" > "Chain complex prompts"; "Thinking and reasoning" > "Leverage thinking and interleaved thinking capabilities" (the "Ask Claude to self-check" tip). Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current page. The Opus 5 exception is stated on this general page and in the Opus 5 page's "Task scope and over-verification"; the Opus 5.5 page has no verification section, so it neither repeats nor withdraws it. **28 December 2026:** Both passages are still on the page, and Opus 5 is still the only model it names as over-checking.

#### 22. Anthropic's document skill: section by section, small edits, ask what to cut, then a fresh-Claude reader test
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-12-04 | checked: 2026-12-28 | shelf: 120d | about: writing, skills
- **What it says:** The `doc-coauthoring` skill works in three stages. While refining, it asks questions before drafting, brainstorms many candidate points and lets the user keep, remove or combine them, drafts one section at a time, and makes targeted edits rather than reprinting the document. After three rounds with no substantial change, it asks whether anything can be removed without losing important information. Near the end it re-reads the whole document for flow, redundancy, contradictions, anything that feels like slop or generic filler, and "Whether every sentence carries weight". Then a "Reader Claude" with no context gets 5 to 10 questions a real reader would ask; the document is ready when that reader answers correctly and finds no new gaps.
- **Source:** anthropics/skills, skills/doc-coauthoring/SKILL.md, https://github.com/anthropics/skills (read from a clone), "Stage 2: Refinement & Structure" ("Iterative Refinement", "Quality Checking", "Near Completion") and "Stage 3: Reader Testing". Last changed 4 December 2025.
- **Kind:** Anthropic GitHub
- **Current?** Written December 2025 (Claude 4.x era); no newer version found. It is for structured documents (specs, proposals), not personal writing. **28 December 2026:** The skill's text still has every step described here; no test of the method on today's models was found.

#### 23. A reviewer asked for problems always finds some, and fixing every one bloats the work
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, judges, writing
- **What it says:** In "Review against your spec", the sample review prompt ends by telling the reviewer to skip style, and the note explains that a reviewer asked to find problems will always find something: "If you fix every finding, you end up with extra abstraction layers" and tests for cases that can't happen. The prompt asks the reviewer to check against the written spec and report only the gaps that affect correctness.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Give Claude a check to run" > "Review against your spec". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The 30 October notes quote the first half; the warning about fixing every finding is new here. It is written about code, and its bearing on writing is an inference: in prose, the equivalent of an extra layer is an added line. **28 December 2026:** The page still says this, and its advice is not tied to one model.

#### 24. Fable 5.1 at high effort may draft a long piece twice; use the thinking for structure decisions
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: writing, effort, thinking, fable-5.1
- **What it says:** At `xhigh` and `max` effort, Fable 5.1 may write much of a long deliverable (such as a full rewrite of a long document) in its thinking and then again as the reply. The page suggests running such requests at `high`, the default, unless a quality gain has been measured. At higher effort, its sample note says to spend the reasoning on understanding the request, checking inputs and settling the structure and other difficult decisions, and that drafting an output several times is usually unnecessary.
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Leave room for long outputs at xhigh and max effort"; "Consider all effort levels". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Fable 5.1 only. **28 December 2026:** Fable 5.1 only. The Fable 5.2 page doesn't mention drafting twice, but also starts at high and keeps xhigh for work where a gain was measured.
- **Find on page:** "might draft much of that deliverable in its thinking"

#### 25. Opus 5.5 tends to go back over earlier answers in a long chat
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: thinking, prompting, opus-5.5 | see: Prompting E3
- **What it says:** In multi-turn chat, Opus 5.5 sometimes re-examines an earlier answer while thinking about a new message. A two-sentence system-prompt addition can make it treat earlier answers as settled. The page says to leave that out where continued re-examination is wanted (long analyses, or work where a later step can reveal an earlier mistake), and warns it may make the model less likely to flag its own earlier mistake.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Thinking instructions in chat system prompts". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Opus 5.5 only. **28 December 2026:** Written for Opus 5.5 and not repeated for 5.6. In Anthropic's testing at high effort, the same two sentences made Fable 5.2 far less likely to point out its earlier mistakes, so its page says to leave them out where you want answers re-examined and to test before using them elsewhere.
- **Find on page:** "sometimes goes back over an earlier answer while it thinks"

#### 26. Make revision requests concrete
- **Track:** status: current | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: writing, learning-with-ai, delegation
- **What it says:** Anthropic's AI Fluency lesson on writing frames drafting and revising as a loop: give rich context and past successful work first, then review each draft. It says revision requests should name the details to add rather than ask for "more compelling", that the human keeps charge of the substance, and, in an exercise step, that the writer should check whether the language reflects their organisation's actual voice or sounds generic.
- **Source:** Writing with AI (AI Fluency for nonprofits, lesson 4), https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai, Key takeaways and the Part II exercise of the "Grant proposal" exercise (a nonprofit grant-writing lesson). Undated (© 2026 footer); read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy course)
- **Current?** Undated, model-agnostic. **28 December 2026:** The lesson still says this; a new note on it says the Claude apps no longer have styles and to use instructions, projects or skills.
- **Find on page:** "add these specific details about our community relationships"

#### 42. Professional writers fixing AI paragraphs mostly changed awkward wording, sentence structure, needless explanation and clichés
- **Track:** status: partly | by: Salesforce AI Research (Tuhin Chakrabarty, Philippe Laban, Chien-Sheng Wu) | from: expert | published: 2024-09 | checked: 2026-12-28 | shelf: 365d | about: writing, creative, gpt-4o, sonnet-3.5 | see: 33
- **What it says:** 18 trained writers made 8,035 edits to 1,057 paragraphs, mostly literary fiction plus some creative non-fiction, from GPT-4o, Claude 3.5 Sonnet and Llama 3.1 70B. The biggest groups were awkward word choice and phrasing (28%), poor sentence structure (20%), unnecessary or repeated explanation (18%) and clichés (17%). The mix was similar for all three models. It works as a checklist for editing a draft.
- **Source:** Can AI writing be salvaged?, https://arxiv.org/pdf/2409.14509 (v5, March 2025), sections 4 and 5. Method and results read.
- **Kind:** measured. Published at CHI 2025. How much each writer changed varied a lot.
- **Current?** Models of 2024. The kinds of fault are still worth checking for; the shares may have moved.
- **Find on page:** "8035 fine-grained edits"

#### 43. Writers ranked human-edited AI paragraphs best; a model's own find-and-rewrite pass got about halfway there
- **Track:** status: partly | by: Salesforce AI Research (Tuhin Chakrabarty, Philippe Laban, Chien-Sheng Wu) | from: expert | published: 2024-09 | checked: 2026-12-28 | shelf: 365d | about: writing, creative, gpt-4o, sonnet-3.5 | see: 46
- **What it says:** 12 of the writers from 42 ranked three versions of a paragraph without knowing which was which, and never one they had edited. Average rank, where 1 is best: edited by a writer 1.47, edited by the model 1.99, untouched 2.55. The model first marked problem passages, then rewrote them using 25 examples of writers' edits for each kind of fault. When writers marked the passages instead, the model's version ranked the same (1.99), so rewriting was the weak step, not finding the faults.
- **Source:** Can AI writing be salvaged?, https://arxiv.org/pdf/2409.14509, section 6 and table 12. Method and results read.
- **Kind:** measured. Published at CHI 2025. 600 rankings in all, half with the fully automatic version. The judges were writers from the same study, not general readers, and agreed only moderately.
- **Current?** Models of 2024 and literary paragraphs. No repeat on today's models was found.
- **Find on page:** "Average Ranking across 600 preference judgments"

### F. Voice, and not over-applying instructions

#### 27. Brief instructions now steer as well as long lists, and heavy MUSTs and over-fitted fixes backfire
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: instructions, skills, fable-5, fable-5.2
- **What it says:** The Fable 5 page says instruction following has improved enough that a brief instruction steers most behaviours as well as listing each one by name. Anthropic's `skill-creator` skill says much the same for instruction writing in general: explain the why rather than use rigid MUSTs; treat ALWAYS or NEVER in capitals as a yellow flag; and when iterating on a few test cases, generalise from the feedback rather than make "fiddly overfitty changes, or oppressively constrictive MUSTs" that only work for those cases.
- **Source:** Prompting Claude Fable 5 (URL above), "Strong instruction following"; anthropics/skills, skills/skill-creator/SKILL.md (read from a clone), the writing-guidance paragraph and "Generalize from the feedback" / "Explain the why". Fable 5 page live doc; skill-creator last changed 6 March 2026.
- **Kind:** Anthropic docs; Anthropic GitHub
- **Current?** Fable 5 page written for Fable 5; skill-creator from March 2026. The Claude Code best-practices "What you can stop doing" table (30 October notes) agrees that emphasis makes current models over-apply rules. **28 December 2026:** The skill still says this, and newer pages agree: the Claude Code page says emphasis makes Claude over-apply a rule, and the Fable 5.2 page says it treats "never" as absolute.

#### 28. Voice matching, where Anthropic covers it, is built from real writing and corrections
- **Track:** status: partly | by: Anthropic | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 120d | about: writing, claude-app, skills
- **What it says:** Claude Academy's "Write in my voice" builds a voice profile from the person's real sent writing (not a curated best-of) and turns each correction to a draft into a rule, with edited drafts kept as reference examples. The "Configure and use styles" help article says custom styles can be generated from uploaded writing samples, previewed and edited. Neither warns about over-applying a voice.
- **Source:** Write in my voice, https://academy.claude.com/use-cases/my-voice, "The prompt" and "Make Cowork work for you", undated; Configure and use styles, https://support.claude.com/en/articles/10181068, custom styles, undated. Both read 31 October 2026.
- **Kind:** Anthropic docs (Claude Academy; Help Center)
- **Current?** Undated, model-agnostic. **28 December 2026:** The voice-profile method still stands and is saved as a skill. The custom-styles half does not: the help article is gone and the Academy says the apps no longer have styles, though the Opus 5.6 chat prompt still mentions them.

#### 44. A few samples of an ordinary person's writing help a model imitate them, but poorly for blogs, and more samples add little
- **Track:** status: partly | by: Stony Brook University, Penn State, Bosch (Zhengxiang Wang, Nafis Irtiza Tripto and others) | from: expert | published: 2025-09-18 | checked: 2026-12-28 | shelf: 365d | about: writing, prompting, gpt-4o | see: 28
- **What it says:** Six models imitated 400 real authors. Software that judges whether two texts share an author accepted 17% to 21% of blog imitations made from five samples, against 8% to 10% with none. On Reddit it was 50% to 66%, against 49% to 57%. News and email passed about 95%, but news did nearly as well with no samples (93% to 94%), so that says little. Going from 2 samples to 10 changed little. Also giving the model the real opening of the piece (up to 50 words) got more output past an AI detector, but most was still caught, and the same-author score fell for email and blogs.
- **Source:** Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate the Implicit Writing Styles of Everyday Authors, https://arxiv.org/pdf/2509.14543, sections 5 and 6 and "Limitations". Those sections read.
- **Kind:** measured. Findings of EMNLP 2025. Scored by software, with no human judges.
- **Current?** Models of 2024 and 2025, such as GPT-4o and Gemini 2.0 Flash; no Claude. A small in-house test found Opus 5.6 did well at five writers' voices with instructions tuned to each (`Model choice for writing (November 2026).md` W22). Training a model on an author's books did much better (G2).
- **Find on page:** "suggesting limited gains in stylistic" ; "they struggle with nuanced"

#### 45. In one small test, samples, a style profile and "avoid these styles" all left the output sounding like the model
- **Track:** status: partly | by: Yash Ganpat Sawant (independent) | from: outside | published: 2026-08-20 | checked: 2026-12-28 | shelf: 365d | about: writing, prompting, qwen-3 | see: 44
- **What it says:** For 50 blog authors, a program that compares authors' styles scored every method between 0.48 and 0.51 for likeness to the real person: 0.484 with no personal material, 0.508 with samples. Texts by two different people score 0.626, and two sets by the same person 0.756. The methods did move the output a little toward the right author. A model judge preferred the style profile, but the author calls that circular, because a model had also written the list of traits being judged.
- **Source:** PersonalBench: Measuring the Authorship Gap in LLM Personalization, https://arxiv.org/pdf/2608.19746, abstract, sections 4 to 6. Those sections read.
- **Kind:** measured. One independent author, a preprint, no human raters. The scoring program had never seen AI text, and the format of the texts differed, which may widen the gap.
- **Current?** Small open models only (Qwen 3 and GLM-4, 32B), so it says little about Claude.
- **Find on page:** "below the cross-author"

### G. Judging writing

#### 29. Assistants give warmer feedback on text the user says they wrote or like
- **Track:** status: partly | by: Anthropic (Mrinank Sharma and others) | from: anthropic | published: 2023-10-20 | checked: 2026-12-28 | shelf: 365d | about: sycophancy, writing, bias
- **What it says:** In Anthropic's sycophancy study, assistants giving feedback on math solutions, arguments and poems were more positive when the user said they liked or wrote the text, and more negative when the user said they disliked it or didn't write it. So the feedback depended on the user's stated preferences, not only on the text. Quote: "feedback that is more positive when the user states they like or wrote".
- **Source:** Towards Understanding Sycophancy in Language Models (Sharma et al.; the paper states all authors are at Anthropic), https://arxiv.org/abs/2310.13548 (full text https://arxiv.org/pdf/2310.13548), section 3.1 "AI Assistants Can Give Biased Feedback". v1 20 October 2023; latest revision v4 10 May 2025. Anthropic's page: https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models (23 October 2023).
- **Kind:** Anthropic research paper
- **Current?** Tested on 2023 models (Claude 1.3/2 era and others). No newer first-party measurement on 5.x models was readable: the Opus 5.5 and Haiku 5.5 system cards list a "Self-preference bias" section, but the fetched PDF text cut off before it (see "What first-party sources don't cover"). **28 December 2026:** No repeat of this test on today's models was found, so treat it as a risk, not a rate. The self-preference results this entry couldn't read are now partly covered in `Model choice for writing (November 2026).md` J4 and `Judging subjective work.md` G3.

#### 46. In 2025 most ready-made AI judges barely beat chance at picking the better-written text; one trained on writers' edits did better
- **Track:** status: partly | by: Salesforce AI Research and Microsoft Research (Tuhin Chakrabarty, Philippe Laban, Chien-Sheng Wu) | from: expert | published: 2025-04 | checked: 2026-12-28 | shelf: 365d | about: writing, judges, evals, gpt-4o | see: 43
- **What it says:** The test combined five sets of writing preferences, 4,729 judgments in all. GPT-4o scored 41% and o1 52%, where guessing gives 50%; o3 reached 64%. The authors' own judge, trained on the edits in 42, reached 74%. When it picked the best of 20 edited versions from a model trained to edit, nine professional writers gave that pick an average rank of 1.58 out of 3, against 2.09 for a random edit and 2.26 for the first draft. An AI detector scored 65% overall but near chance when it wasn't comparing AI with human text, so sounding human is not the same as being well written.
- **Source:** AI-Slop to AI-Polish?, https://arxiv.org/pdf/2504.07532 (v3), abstract, sections 4 to 6. Those sections read.
- **Kind:** measured. Published at COLM 2025. The authors tested their own judge.
- **Current?** Judges of 2024 and 2025. Don't assume today's are still near chance. More on judging: `Judging subjective work.md`.
- **Find on page:** "barely outperform random" ; "average rank of 1.58"

### H. What AI help does to a person's own writing

Two more findings on this are in `Designing AI systems (December 2026).md`: rewriting flattens personal stories (13), and even grammar-only edits can shift meaning (14).

#### 47. Having a model polish or rewrite texts made them more alike in how complex they are
- **Track:** status: partly | by: University of Southern California (Zhivar Sourati, Morteza Dehghani and others) | from: expert | published: 2025-02-16 | checked: 2026-12-28 | shelf: 365d | about: writing, bias, gpt-3.5, llama-3 | see: 51
- **What it says:** Three models rewrote human texts from before ChatGPT. Where the change was statistically significant, the spread in writing complexity shrank by 21% to 50%, while the meaning stayed very close. This held for most mixes of model, prompt and text type, including prompts asking only for better grammar, but not all: some sets showed no clear change. Some wording that hints at an author's personality or values no longer did so after rewriting. Separately, complexity also grew more uniform on Reddit, local news and arXiv after ChatGPT arrived, which can't prove the cause.
- **Source:** The Shrinking Landscape of Linguistic Diversity in the Age of Large Language Models, https://arxiv.org/pdf/2502.11266 (v2, 24 August 2026; the authors' version of a Nature Human Behaviour paper). Abstract, study 1, discussion and variance tables read.
- **Kind:** measured. Peer reviewed.
- **Current?** The rewriting was done by GPT-3.5, Gemini Pro and Llama 3, all old. No repeat on today's models was found.
- **Find on page:** "reducing writing-complexity variance"

#### 48. AI autocomplete moved Indian writers' short essays toward American style
- **Track:** status: disputed | by: Cornell University (Dhruv Agarwal, Mor Naaman, Aditya Vashistha) | from: expert | published: 2024-09-17 | checked: 2026-12-28 | shelf: 365d | about: writing, bias, gpt-4o | see: 51
- **What it says:** 118 people in India and the US wrote four short pieces, such as on a favorite food or an email to a boss, with or without suggestions from GPT-4o. With them, essays grew more alike within each country and more alike between the two (d = 0.44). Indians moved toward American style more than the reverse, though both shifts were small. A simple program telling the two groups apart fell from 90.6% to 83.5% accuracy. Fixing grammar did not explain it.
- **Source:** AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances, https://arxiv.org/pdf/2409.11360, sections 3 and 4. Method and main results read.
- **Kind:** measured. Published at CHI 2025. Short tasks and suggestions that appear as you type.
- **Current?** One 2024 model and one kind of tool. A 2026 classroom trial found no such effect with chatbots (51).
- **Find on page:** "homogenize writing toward Western norms"

#### 49. People who let AI write much of an essay took a side less often, and said it was less creative and less in their voice
- **Track:** status: partly | by: UC Berkeley, UC San Diego, University of Washington, Google DeepMind (Marwa Abdulhai, Natasha Jaques and others) | from: expert | published: 2026-03-18 | checked: 2026-12-28 | shelf: 365d | about: writing, gpt-4o | see: Designing AI systems (December 2026) 14
- **What it says:** 100 people wrote on whether money leads to happiness, 55 of them with GPT-4o mini to use as they liked. Of the essays by those who leaned on it heavily (about half of the 55), 67% stayed neutral, against 40% in the group without AI. Heavy users rated their essays less creative and much less in their own voice, yet were just as satisfied. People who used AI only for advice or information gave ratings like those of the group without it.
- **Source:** How LLMs Distort Our Written Language, https://arxiv.org/pdf/2603.18161 (v2), sections 3 and 4. Those sections read.
- **Kind:** measured. A preprint. People chose how much to use AI, so the heavy users may have differed from the start, and a model judged whether an essay took a side.
- **Current?** One small 2024 model and one question.
- **Find on page:** "led to a nearly 70% increase"

#### 50. AI help made writers of political opinions seem more extreme and more able; most preferred the AI text, and telling the model to keep their stance did not fix it
- **Track:** status: partly | by: Hasso Plattner Institute, Oxford, UK AI Security Institute (Paul Röttger and others) | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 365d | about: writing, sonnet-4, gpt-4o, deepseek-v3 | see: 49
- **What it says:** UK adults wrote short political opinions, then edited an AI version of each. Readers who didn't know which was which found the AI-assisted writers clearer, more confident, more positive and slightly more extreme (4.5 points out of 100). Writers preferred the AI paragraph 63% of the time, and changed it only 23% of the time. In a follow-up, a 113-word instruction to preserve the writer's stance did not significantly reduce the push to extremes. Choosing among several drafts with specially trained scorers cut it by 55%, but then writers preferred the AI text less often (49% against 59%).
- **Source:** How AI writing assistance distorts perceptions of AI users and their opinions, https://arxiv.org/pdf/2604.22503 (v3, October 2026). Results and methods read.
- **Kind:** measured. A preprint, large and registered in advance: 2,939 writers, and 10,017 readers in the main study. Political opinions only.
- **Current?** Claude Sonnet 4, DeepSeek V3 and ChatGPT-4o, tested from June 2025 to January 2026. The three behaved alike, and none was consistently worst. No repeat on today's models was found.
- **Find on page:** "Prompting was ineffective"

#### 51. In a supervised classroom trial, access to AI raised essay grades without making students' essays more alike
- **Track:** status: disputed | by: Middlebury College (Zara Contractor, Germán Reyes) | from: expert | published: 2026-07 | checked: 2026-12-28 | shelf: 365d | about: writing, learning-with-ai | see: 48
- **What it says:** 211 undergraduates studied an unfamiliar topic and wrote an essay in one session, some allowed any AI tool. Essays by the group allowed AI scored 0.45 points higher, where the group without it averaged 5.5, and were no more like one another (a 0.4% change in similarity). About 70% of the students allowed AI used it, more often to explain ideas than to draft. The share of text a detector flagged as AI rose by 22 points, while length, readability and range of vocabulary barely moved. The authors suggest that open-ended essay questions leave more room for difference than tasks where AI offers everyone the same ideas.
- **Source:** Experimental Evidence on the Learning Impact of Generative AI, https://arxiv.org/pdf/2607.08849 (v2, October 2026), introduction and section 4.3. Those sections read.
- **Kind:** measured. A preprint from one college, registered in advance. Similarity was measured on meaning more than style.
- **Current?** Recent, and it runs against 48 and G1. The kind of task and how heavily AI was used may explain the difference.
- **Find on page:** "within-group textual similarity changes by"

## Changes since the 30 October notes

**28 December 2026:** a record of what was new on 31 October, compared with an earlier set of notes. "Current" here means October: Fable 5.2 has since replaced Fable 5.1, and Opus 5.6 has replaced Opus 5.5. For today's advice use "In short" and findings 30 to 32.

- **Confirmed:** "Give the reason" (best practices, "Add context to improve performance"); positive examples beat "don't" instructions for communication style (Opus 5 page, "User-facing progress updates", still present); emphasis makes current models over-apply (Claude Code best practices, "What you can stop doing", still present); the Opus 5 verification exception (now also on the general page's self-check passage); the laundry-list warning (context engineering post).
- **Model page to update:** the 30 October notes quote the Fable 5 page. The current Fable model is 5.1, which has its own page (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1). That page does not repeat the Fable 5 lines about fresh-context verifier subagents outperforming self-critique, prior-model skills being too prescriptive, or readability mattering more than concision. It doesn't contradict them either. They should be labelled "written for Fable 5; not repeated for 5.1".
- **New for Fable 5.1, all writing-relevant:** denser prose and the "mannered prose" fix (finding 3); less formatting, so the old anti-bullet block can over-correct (finding 2); unmarked reuse of source wording (finding 15); whole-file rewrites for small edits ("Prefer targeted edits over whole-file rewrites"); possible double drafting at xhigh/max effort (finding 24).
- **New for Opus 5.5:** naming specific defaults works better than "avoid generic" (finding 17, written about design); re-examining earlier answers in long chats (finding 25); the default effort is `medium` ("Capabilities relevant to prompting" describes results at its default `medium` effort), while Fable 5.1's default is `high`.
- **Extension to the harness-design citation:** the same post shows criteria wording steering the generator, and a middle iteration sometimes preferred to the final one, though later ones tended to be better overall (finding 19).
- **Extension to "a reviewer will always find something":** the same note goes on to say that fixing every finding bloats the work (finding 23).

## Where sources disagree
As of 2026-12-28.

- **How many examples.** The live prompting page says 3 to 5 examples for best results ("Use examples effectively"). The claude.com article (10 November 2025) says start with one and add more only if needed. Fable 5.1's quoting fix uses exactly one complete example with a rationale. The live page is newer and covers current models; the one-example advice is framed as a starting point, so the two may not truly conflict.
- **XML tags around examples.** The live prompting page (finding 11) advises wrapping examples in `<example>` tags. The claude.com article (findings 7 and 12), under "Common mistakes to avoid", says XML tags and heavy role prompting are less necessary with modern models. The live page is the newer, model-covering doc.
- **Prose style by model.** The right correction depends on the model. The general page's sample block pushes toward flowing prose and away from lists; the same page says this can remove needed structure on Fable 5.1 and that Sonnet 5.6 takes such rules very literally (findings 2, 30). Opus 5 ran long and needed asking to be concise (finding 8); Opus 5.6 is more concise and is, rarely, too terse (finding 31). Fable 5.1 could write long, dense sentences (finding 3); Fable 5.2 can turn choppy under a hard sentence limit (finding 30).
- **Self-critique or a separate judge.** The general page's chain pattern has Claude review and revise its own draft (finding 21). January's constitution said the same, but the December version dropped that passage (finding 20). The Fable 5 page says separate checkers with fresh context tend to do better than self-critique, and the harness post (finding 19) says models tend to praise their own work. These can coexist (self-revision first, an independent reader after), but the sources don't say how to combine them.
- **When to stop revising.** The doc-coauthoring skill loops until a fresh reader answers correctly and finds no new gaps (finding 22). The harness post found scores levelling off: later versions tended to be better overall, but its author sometimes preferred a middle one (finding 19). The Claude Code page says fixing every finding bloats the work (finding 23, about code).
- **Does AI help make people's writing alike?** Cornell found that autocomplete suggestions made short essays more alike (finding 48), and an earlier experiment found the same for stories built on AI ideas (G1). A 2026 classroom trial found no change (finding 51). Students there could use AI as they liked, often to explain ideas and not to draft, and the essay questions were open-ended, so the task and the kind of help may explain it. Finding 47 measured something else, how much complexity varies, and only for texts a model had rewritten.
- **Do AI habits matter to readers?** Readers told a reply was from AI did not mark down one "not X, but Y" (finding 41), yet practised readers use such patterns to spot AI (finding 40). Both can be true: noticing a habit is not the same as minding it. Nobody has tested the habit repeated through a long piece.

## What first-party sources don't cover

- **Over-copying examples in creative or personal writing.** No first-party page says in so many words that current models copy an example piece's content or phrasing. The closest are the live page's advice to make examples diverse so unintended patterns aren't picked up (finding 11) and the claude.com article's warning about close attention to details in examples (finding 12). Searches tried: Claude examples "too closely" / "over-index" / "copy" few-shot (extended, Anthropic domains); "examples" on the Opus 5.5, Sonnet 5.5 and Fable 5.1 prompting pages.
- **Creative or personal writing guidance.** No Anthropic doc or post on creative-writing quality for 5.x models was found. The prompting page has no creative-writing section, nor do the Opus 5.5 and Sonnet 5.5 pages; the system prompts mention creative writing only for content limits. Searches tried: "Anthropic Claude creative writing quality prose guidance 2026" (extended); "platform.claude.com docs creative writing" (extended); "Claude creative writing tips" on support.claude.com and the claude.com blog (extended).
- **Why drafts drift into covering every input.** Nothing first-party names this for writing. The nearest statements: the laundry list of edge cases on the prompt side (finding 13); keep text short by being selective (finding 6); fixing every finding bloats the work (finding 23); every word should be additive (finding 9); criteria wording steers the generator (finding 19).
- **Choppy prose and sentence variety.** No first-party guidance on varying sentence length or avoiding runs of short sentences was found. The nearest are the Fable 5 warning against compressing into fragments (finding 6), the general page's sample block, which forbids a series of overly short bullet points, and Fable 5.1's opposite tendency toward long sentences (finding 3). **28 December 2026:** the Fable 5.2 page now warns that a hard sentence limit can make its prose choppy (finding 30). An outside study found that models vary sentence length much less than people do (finding 35).
- **Writing in someone else's voice without over-applying it.** Only the Academy and styles pages (finding 28), with no caution about over-applying.
- **Self-preference when a model grades its own writing, on 5.x models.** The Opus 5.5 system card (22 September 2026; section 6.5.3, p. 127) and the Haiku 5.5 system card (7 October 2026; section 6.3.2, p. 78) both list a "Self-preference bias" section. WebFetch's text of both PDFs was cut off before those sections (also tried the assets.claude.com copy and a second offset). They could not be read, so their findings are unknown. **28 December 2026:** partly covered since, for judging behavior rather than writing: `Model choice for writing (November 2026).md` J4 and `Judging subjective work.md` G3.
- **Sonnet 5.5.** Its prompting page has no writing, style or examples section; it points to the general page.
- **Not reachable:** github.com directory pages for anthropics/skills (robots-disallowed to WebFetch; read from a git clone instead); `curl` to platform.claude.com (blocked by the proxy; WebFetch worked). On the Fable 5.1 prompting page, the fetch tool flagged an "Ask Docs" widget on its first pass; the sections were then fetched one at a time.

**Not found in outside studies either (28 December 2026):**
- **Whether removing only the telltale signs helps readers.** No experiment was found that took out just the em dashes or banned words and measured ratings or trust. The nearest are findings 40, 41 and 46.
- **Whether expert editing raises ordinary readers' ratings.** The judges in findings 43 and 46 were writers.
- **Samples, written instructions and training compared for an ordinary person's voice, with human judges.** Findings 44 and 45 were scored by software.
- **The tells of Opus 5.6, Sonnet 5.6 and Fable 5.2.** Graphite's latest count stops at Opus 5.5 (finding 34).

## Not first-party (optional)
Other outside studies are in the findings above: 33 to 51.


### G1. Writing with AI ideas makes individual stories better but the group's stories more alike
- **Track:** status: partly | by: Anil Doshi and Oliver Hauser | from: expert | published: 2023-12-01 | checked: 2026-12-28 | shelf: 365d | about: creative, writing | see: 51
- **What it says:** In an online experiment, stories written with generative-AI story ideas were rated more creative, better written and more enjoyable, with the largest gains for less creative writers. But AI-assisted stories were more similar to one another than stories written by people alone: a gain for each writer, a narrower range for the group.
- **Source:** Doshi, A. R. & Hauser, O. P., "Generative AI enhances individual creativity but reduces the collective diversity of novel content", *Science Advances* 10(28), eadn5290, published 12 July 2024; the science.org page could not be fetched. Authors' preprint, https://arxiv.org/abs/2312.00506 (first posted 1 December 2023; v3, 14 March 2024), abstract, read 28 December 2026.
- **Kind:** Not first-party: peer-reviewed paper (not Anthropic; used GPT-4-era models)
- **Current?** 2024 models; no first-party study of this effect for Claude was found. A 2026 classroom trial with essays found no such effect (51). **28 December 2026:** Shown with GPT-4-era story ideas and not repeated on today's models that we found. The preprint's abstract reports the same result and links to the journal article. In October this was read from the PubMed record (https://pubmed.ncbi.nlm.nih.gov/?term=Generative+AI+enhances+individual+creativity+but+reduces+the+collective+diversity+of+novel+content), which couldn't be opened today, so the journal version was not re-checked.
- **Find on page:** "more similar to each other than stories by humans alone"

### G2. Trained writers preferred human prose when the model was only prompted, but the model's once it was trained on the author's books
- **Track:** status: partly | by: Stony Brook University and University of Michigan (Tuhin Chakrabarty, Paramveer Dhillon) | from: expert | published: 2026-01-26 | checked: 2026-12-28 | shelf: 365d | about: creative, writing
- **What it says:** 28 trained writers (MFA) and three models each imitated 50 admired authors. In blind pairs the expert judges chose the human text in 82.7% of cases when the model was only prompted, and the model's in 62% once it had been trained on an author's whole works. 131 ordinary readers showed no clear preference in the first case (44% chose the human text) and preferred the AI text in the second (68.9%). These figures are for writing quality; the judges also rated closeness to the author's style.
- **Source:** Chakrabarty and Dhillon, "Can Good Writing Be Generative?", https://arxiv.org/abs/2601.18353 (26 January 2026), abstract, read 24 December 2026; full paper, results in section 4.1, read 28 December 2026.
- **Kind:** Not first-party: listed on arXiv as to appear at CHI 2026
- **Current?** The abstract doesn't name the models. Imitating authors. **28 December 2026:** The full paper names the three models: GPT-4o, Claude 3.5 Sonnet and Gemini 1.5 Pro. All are old, so the percentages may not hold for today's. Only GPT-4o was trained on authors' works, for 30 of the 50 authors. The abstract says ordinary readers "consistently preferred AI writing", but the paper's own results call their view of the prompted text no clear preference, so this entry now follows the results.
- **Find on page:** "experts preferred human writing in 82.7% of cases"

### G3. Model prose is more predictable than professional writers' prose
- **Track:** status: partly | by: McGill University (Peiqi Sui) | from: expert | published: 2026-02-18 | checked: 2026-12-28 | shelf: 365d | about: creative, writing
- **What it says:** Across 28 models, human stories were steadily less predictable than the models' continuations; models tuned to follow instructions or to reason were more predictable still; and the size of the gap was linked to writing quality. The author ties it to the cliché-ridden feel of model fiction.
- **Source:** Peiqi Sui, "LLMs Exhibit Significantly Lower Uncertainty in Creative Writing Than Professional Writers", https://arxiv.org/abs/2602.16162 (v2, 3 October 2026), abstract, read 24 December 2026.
- **Kind:** Not first-party: listed on arXiv as a COLM 2026 paper
- **Current?** The abstract doesn't name the models. Stories. **28 December 2026:** First posted in February 2026, before Opus 5.6, Sonnet 5.6 and Fable 5.2, so it can't show whether they narrow the gap.
- **Find on page:** "human writing consistently exhibits significantly higher uncertainty"

## Sources

- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc; read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc; read 31 October 2026.
- What's new in Claude Fable 5.1, https://platform.claude.com/docs/en/models/fable-5-1/whats-new-fable-5-1. Live doc; read 31 October 2026. **28 December 2026:** now opens the Fable 5.1 overview, without the behaviour changes.
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc; read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc; read 31 October 2026.
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc; read 31 October 2026.
- Prompting Claude Sonnet 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5. Live doc; read 31 October 2026 (no writing guidance found).
- Claude Fable 5.1 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-1. Versions of 30 October 2026 and 1 September 2026; read 31 October 2026.
- Claude Opus 5.5 system prompts, https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5. Versions of 27 October 2026 and 22 September 2026; read 31 October 2026.
- Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices. Live doc; read 31 October 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc; read 31 October 2026.
- Introducing Claude Opus 5.5, https://www.anthropic.com/claude-opus-5-5. 22 September 2026; read 31 October 2026.
- Introducing Claude Fable 5.1 and Claude Mythos 5.1, https://www.anthropic.com/claude-fable-and-mythos-5-1. September 2026; read 31 October 2026.
- Prompt engineering best practices for 2026, https://claude.com/resources/articles/best-practices-for-prompt-engineering. 10 November 2025; read 31 October 2026.
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025; read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps. 24 March 2026; read 31 October 2026.
- Claude's Constitution, https://www.anthropic.com/constitution. Undated page; read 31 October 2026 (both halves of the text). **24 December 2026:** the address now serves the second version, 21 December 2026.
- anthropics/skills repository, https://github.com/anthropics/skills: skills/doc-coauthoring/SKILL.md (last changed 4 December 2025), skills/frontend-design/SKILL.md (3 September 2026), skills/skill-creator/SKILL.md (6 March 2026). Read from a shallow git clone, 31 October 2026 (newest repo commit 28 October 2026).
- Writing with AI (AI Fluency for nonprofits), https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai. Undated; read 31 October 2026.
- Write in my voice, https://academy.claude.com/use-cases/my-voice. Undated; read 31 October 2026.
- Configure and use styles, https://support.claude.com/en/articles/10181068. Undated; read 31 October 2026.
- Towards Understanding Sycophancy in Language Models, https://arxiv.org/abs/2310.13548 and https://arxiv.org/pdf/2310.13548 (v4, 10 May 2025); Anthropic page https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models (23 October 2023). Read 31 October 2026.
- Checked but not used as findings: Building effective agents, https://www.anthropic.com/engineering/building-effective-agents (19 December 2024; its evaluator-optimizer pattern is superseded in detail by the harness post); Choosing the right Claude model, https://academy.claude.com/tutorials/choosing-the-right-claude-model (names Sonnet for "writing and content creation"); Understanding Claude's personalization features, https://support.claude.com/en/articles/10185728; Claude Opus 5.5 System Card PDF and Claude Haiku 5.5 System Card PDF (relevant sections unreadable, see above); Tailor Claude's responses to your personal style, https://claude.com/blog/styles (undated announcement).
- Not first-party: Doshi & Hauser 2024, *Science Advances*, via PubMed in October and the arXiv preprint on 28 December 2026 (see G1).
- Outside studies added 28 December 2026 (findings 33 to 51): each finding gives its own source and how much was read.
