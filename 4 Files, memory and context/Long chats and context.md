# Long chats and managing context

What Anthropic says about context rot, very long (1M-token) windows, compaction and its relatives, fresh sessions, hand-off files, the "two failed corrections" advice, context awareness, and where to put long documents. Outside tests of the same things are findings 46 to 52. Two neighbours are in `Why models fail.md`: what goes wrong when a task is given in pieces over several turns (E1), and how repeated editing damages a document (F2).

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text. Later additions are dated where they appear, and each was checked against its page too. Finding 3 is Anthropic's own measurement of context rot, on Opus 4.6. For newer models there is an outside test that goes up to Opus 5 (finding 46), Google's test (`Transformers, tokens and context windows.md`, E1) and one long coding test by Anthropic (finding 28).

**Updates, 22 December 2026** (newer than the findings they name):
- **Findings 7 and 11:** Claude Code itself summarizes near 400,000 tokens by default (about 367,000 seen on this Mac), not near 1M. Up to five recently changed file paths survive, and `CLAUDE.md` is read again from disk.

## In short
As of 2026-12-28.

- Start a new chat for each new task. Everything already in a chat is read again on every turn, which costs more and gradually makes the answers less accurate. Anthropic describes a slope, not a length at which quality suddenly falls. (1, 2, 6)
- A 1M-token window is room, not a promise of equal quality. On one outside test of picking the right item among look-alikes, Opus 5 scored 91% with 128,000 tokens and 43% with 512,000. In another, finding evidence and answering questions suffered most from length, and understanding code suffered less. Google, a rival, measured large drops for Opus 5.5 and Fable 5.1 too; no test by length was found for Opus 5.6. Try your own job at your own length. (5, 46, 47; `Transformers, tokens and context windows.md`, E1)
- When an attempt fails in Claude Code, it is often better to go back to just before it (in the terminal, press Esc twice, or type `/rewind`) and ask again with what you learned. If you have corrected the same thing twice, clear the chat and write one better prompt. In ordinary chats, a disappointing first answer is a reason to say what was missing; you don't have to start over. (13, 41, 44)
- Expect a long chat to be summarized, and know that the summary can lose exact wording, numbers, file names and early instructions. In 44 real coding sessions, rules about how to work or what not to touch were dropped about six times as often as descriptions of what to build. Keep anything that must last in a file; in Claude Code, put standing rules in CLAUDE.md, which is read again after a summary. (9, 11, 26, 36, 50)
- On current models, Claude Code summarizes at about 400,000 tokens unless you change it. Do it yourself first, at a natural break: type `/compact` with what to keep and what you will do next. (29, 31)
- Summarize before a long break, not after. On a subscription, once a Claude Code chat has been idle for about an hour, reading it again costs full price (five minutes if you are past your plan's limit or on an API key). Changing model partway through has the same effect. (18, 32, 43)
- To hand work to a fresh chat, leave a file that says what is done, what is left, what was decided and why, and what was tried and dropped. Tell the new chat to read it first. (10, 15, 16, 17)
- For a very long job, tell Claude how much room is left if your setup can show it. Opus 5.6 and Sonnet 5.6 aren't told, and both did much better on one long coding test when they were. Opus 5.5 didn't gain, and Fable 5 may stop early if it sees a count. (22, 27, 28, 45)
- Put long documents at the top and your question at the end, and ask Claude to quote the relevant parts before it answers. (24)
- After changing CLAUDE.md, run `/clear` or `/compact`, or restart, or Claude keeps using the old version. In a session with many screenshots, share an old one again if it still matters. (33, 42)

## Findings

### A. Context rot: what it is and the evidence

#### 1. Anthropic's live docs still say more context lowers accuracy
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, long-context
- **What it says:** Everything in the request counts toward the window. As the token count grows, accuracy and recall drop ("context rot"), so what goes into context matters as much as how much room there is. The page sends readers to the context-engineering post for more.
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows, "How the context window works". Live doc, undated, read 31 October 2026. Quote: "more context isn't automatically better".
- **Kind:** Anthropic docs
- **Current?** The page lists current models (Opus 5.5, Fable 5.1, Sonnet 5.5, Haiku 5.5), so it is current. **28 December 2026:** The page still says this and now covers Opus 5.6, Sonnet 5.6 and Fable 5.2.
- **Find on page:** "As token count grows, accuracy and recall degrade"

#### 2. Context rot is a slope, not a cliff, and Anthropic gives the cause
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: context, long-context
- **What it says:** Every token attends to every other token (n² pairs), so attention gets stretched thin as context grows. Models also see fewer long sequences in training. The result is a gradual loss of precision in retrieval and long-range reasoning, not a sudden failure. The post frames context as an attention budget that each new token draws down.
- **Source:** Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, "Why context engineering is important to building capable agents" (the context rot discussion). Published 29 September 2025; page metadata shows a modified date of 18 October 2026, but no update note in the text. Quote: "a performance gradient rather than a hard cliff".
- **Kind:** Anthropic engineering post
- **Current?** Written in the Claude 4.5 era. The live context-windows doc (finding 1) still links to it, and nothing newer contradicts the mechanism. **28 December 2026:** The post is unchanged, and Anthropic's live pages still say quality drops as a conversation grows.
- **Find on page:** "a performance gradient rather than a hard cliff" and "This results in n² pairwise relationships for n tokens"

#### 3. Anthropic research measured large recall drops for Opus 4.6 deep into long transcripts
- **Track:** status: partly | by: Anthropic (Fabien Roger; Sam Martin, Anthropic Fellows Program) | from: anthropic | published: 2026-05-12 | checked: 2026-12-28 | shelf: 365d | about: long-context, monitoring, opus-4.6 | see: Transformers, tokens and context windows E1
- **What it says:** The task was a monitor checking long coding-agent transcripts for one subtly bad action. For Opus 4.6 with thinking, recall on planted "needle" actions fell from 99.7% at 100K tokens to 69% at 800K. On the subtler benchmark it fell from 98.6% to 88% when 800K tokens of benign activity came first. The abstract says Opus 4.6, GPT 5.4 and Gemini 3.1 together miss these actions 2× to 30× more often after 800K tokens of benign activity, with no per-model split. Detection was worst when the key item sat in the middle of the transcript, and much worse without thinking. A reminder after each tool call helped with obvious cases but not subtle ones. (Figures as the fetch reported them from the paper's HTML.)
- **Source:** Sam Martin (Anthropic Fellows Program) and Fabien Roger (Anthropic), "Classifier Context Rot: Monitor Performance Degrades with Context Length", https://arxiv.org/abs/2605.12366 and https://arxiv.org/html/2605.12366, Abstract. Submitted 12 May 2026. Quote: "Monitor evaluations that do not consider long-context degradation are likely overestimating monitor performance."
- **Kind:** Anthropic research paper (Anthropic author plus an Anthropic Fellow; affiliations as printed in the HTML version)
- **Current?** Tested on Opus 4.6, two generations back. I found no equivalent measurement for Opus 5.5 or Fable 5.1 (see "Not covered"). **28 December 2026:** The numbers are for Opus 4.6 and this test has not been repeated on newer models. Google has since measured the same kind of drop in Opus 5.5 and Fable 5.1 on a different test (`Transformers, tokens and context windows.md`, E1).
- **Find on page:** "recall drops from 99.7% when such an attack is inserted"

#### 4. Anthropic's robotics study: weaker models get confused by old context, and some newer ones use it
- **Track:** status: partly | by: Anthropic (Frontier Red Team) | from: anthropic | published: 2026-07-09 | checked: 2026-12-28 | shelf: 365d | about: robots, long-context, context, opus-4.6, opus-4.7
- **What it says:** In context-truncation tests (LIBERO-40; truncation always kept the first 10 turns), models leaned mostly on recent steps. Cutting old context sometimes helped weaker models, which the authors tie to context rot. Only Opus 4.6 got significantly worse when old context was dropped, and Mythos Preview didn't degrade. The page says Opus 4.5 and 4.6 benefit much more from iteration than older models, and that newer models improve by learning from failed attempts. That this learning happens in context within the same run is my inference, not the page's words. Dropping the very first turn made models forget basic conventions and loop.
- **Source:** How Claude performs on robotics tasks, https://www.anthropic.com/research/claude-plays-robotics, "What's the bottleneck? > Can they learn from experience?". Published 9 July 2026, modified 23 October 2026. Quote: "rely much more on the recent past than on a broad accumulated understanding".
- **Kind:** Anthropic research (Frontier Red Team)
- **Current?** Covers models up to Opus 4.7 and Mythos Preview, with no Opus 5.5 or Fable 5.1. This is a robotics setting with objective feedback on each try, not writing. **28 December 2026:** The page now says outright that later models improve by in-context learning from failed attempts, which this finding gave as an inference. No model from Opus 5 on was tested.
- **Find on page:** "Only Opus 4.6 showed a statistically significant drop in performance" and "they improve by in-context learning from failed attempts"

#### 5. Anthropic said quality holds across 1M tokens, about models since replaced; outside tests still see it fall with length
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-03-13 | checked: 2026-12-28 | shelf: 120d | about: long-context, opus-5, opus-4.6, sonnet-4.6 | see: 46
- **What it says:** The Opus 5 prompting page says Opus 5 has a 1M window as default and maximum, and that its instruction following, tool use and reasoning hold steady across it. The March 2026 post that opened the 1M window to everyone says Opus 4.6 and Sonnet 4.6 keep their accuracy across the full window, and that long-context retrieval has improved with every generation. It gives an MRCR v2 score of 78.3% for Opus 4.6 (a test of picking the right item among look-alikes), and a customer reports 15% fewer compaction events.
- **Source:** Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5, capabilities section on long-context work. Live doc, undated, read 31 October and 28 December 2026. Quote: "its instruction following, tool calling, and reasoning stay consistent throughout the window". Also: 1M context is now generally available for Opus 4.6 and Sonnet 4.6, https://claude.com/blog/1m-context-ga, 13 March 2026. Quote: "Long context retrieval has improved with each model generation."
- **Kind:** documented. Anthropic on its own models; the Opus 5 claim comes with no figures.
- **Current?** Both pages still say this, but about models since replaced; the Opus 5.5 and 5.6 pages make no such claim. **28 December 2026:** Outside tests of the same models show losses with length. Opus 5 and Opus 4.6 both fell on a look-alike test (finding 46), and Opus 4.6 lost 8.5% on a wider set of tests, the least of 26 models (finding 47). Google found Opus 5.5 falling from 90.6% to 66.8% on very long problems (`Transformers, tokens and context windows.md`, E1). None of these repeats exactly what Anthropic claimed for Opus 5, which is about following instructions, using tools and reasoning.
- **Find on page:** "stay consistent throughout the window"; "Long context retrieval has improved with each model generation"

#### 46. On an outside look-alike test, Opus 5 fell from 91% at 128,000 tokens to 43% at 512,000, where the older Opus 4.6 did better
- **Track:** status: current | by: Context Arena, read through Benchmark Almanac | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: long-context, benchmarks, leaderboards, opus-5, opus-4.8, opus-4.6, sonnet-4.6, gpt-5.6, gemini-3.7
- **What it says:** The test (MRCR v2 with 8 "needles") hides several similar requests in a long made-up chat and asks for one particular one.

  | Model | 32K | 64K | 128K | 256K | 512K |
  |---|---|---|---|---|---|
  | Claude Opus 5 | 99.3% | 99.9% | 91.3% | 65.6% | 42.5% |
  | Claude Opus 4.6 | not shown | not shown | not shown | 71.8% | 54.3% |
  | GPT-5.6 Sol | 98.0% | 98.8% | 92.4% | 83.5% | 61.9% |
  | Gemini 3.7 Flash | 98.6% | 93.1% | 88.6% | 89.0% | 77.7% |

  At 1M only eight models have a score, all from Google or xAI. The best is Gemini 3.7 Flash at 63.5%.
- **Source:** MRCR v2 leaderboard and scores, https://www.benchmarkalmanac.com/benchmarks/mrcr-v2/, "Rankings by part", which read them from the contextarena.ai leaderboard on 27 December 2026. Context Arena's own page could not be read.
- **Kind:** measured, second-hand: one site copying another's leaderboard. The text shows only the top ten at each length, with no margin of error. It doesn't give the effort setting for each length; in the overall ranking Opus 5 ran at max effort and Opus 4.6 at medium, so the two may not be compared like for like.
- **Current?** The board has no model released after August 2026, so no Opus 5.5 or 5.6, Fable 5.1 or 5.2, GPT-6 or Gemini 4. OpenAI has its own version of this test, and scores on the two can't be mixed (`Transformers, tokens and context windows.md`, E3).
- **Find on page:** "Claude Opus 5 ↓7 65.6%"; "Claude Opus 5 ↓8 42.5%"; "lists no model released after GLM-5.3-Flash"

#### 47. Across 26 models tested on up to 1M tokens, finding evidence and answering questions suffered most from length, and code suffered less
- **Track:** status: partly | by: Meituan and Fudan University (Deli Huang, Cunguang Wang, Yixin Cao and others) | from: expert | published: 2026-05-27 | checked: 2026-12-28 | shelf: 365d | about: long-context, benchmarks, opus-4.6, opus-4.5, gpt-5.5, gpt-5.4, gemini-3.1-pro | see: 46
- **What it says:** ATLAS tests eight skills on inputs from 8K to 1M tokens and averages the scores over the range. Counting inputs up to 1M instead of stopping at 128K lowered the overall score from 77.1 to 70.5 for Claude Opus 4.6 (the smallest relative loss, 8.5%), 77.8 to 68.5 for Gemini 3.1 Pro, 74.6 to 67.8 for GPT-5.5 and 69.9 to 51.9 for Claude Opus 4.5. The average loss was 24.3%. Finding evidence and answering questions fell most, with several models losing over 40%; understanding code held up better for nearly all models. A model's rank at 128K did not reliably predict its rank at 1M.
- **Source:** ATLAS, https://arxiv.org/html/2605.28079, sections 3.2, 4 and limitations, and appendixes G and I. Those parts read.
- **Kind:** measured. A preprint with 6,438 questions, in English only. Two cautions. When an input was longer than a model's window, its middle was cut out, so the losses of models with small windows, such as Opus 4.5, are partly the missing text. And these are averages over a range, with a third of the total from tests that don't change in length, so they are not scores at 1M.
- **Current?** Partly: the models are from spring 2026 or earlier, and it has not been repeated on newer ones. Which skills suffer most is the useful part.
- **Find on page:** "Claude-Opus-4.6 has the lowest decay at 8.5%"; "Retrieval and QA are the most decay-prone dimensions"

#### 48. Agents given a long company handbook usually broke or missed at least one rule, then reported that they had followed it
- **Track:** status: current | by: Surge AI (Liudas Panavas and others) | from: expert | published: 2026-07-28 | checked: 2026-12-28 | shelf: 120d | about: instructions, agents, benchmarks, long-context, fable-5, opus-4.8, gpt-5.5
- **What it says:** In 65 office tasks an agent had to find and follow a handbook of 20 to 124 pages (about 8K to 79K tokens) in its work folder, over about 30 tool calls on average. Runs that met every requirement: Claude Fable 5 at max effort 36.2%, Opus 4.8 at max 21.9%, GPT-5.5 21.5%. Allowing one miss raised Opus 4.8 to about 46% and GPT-5.5 to about 32%, and the missed item was often an approval or a hold. Nearly every failed run ended by saying the handbook had been followed. The authors advise enforcing hard rules outside the model.
- **Source:** HANDBOOK.md, https://arxiv.org/html/2607.25398. Introduction, sections 3 to 7 read.
- **Kind:** measured. A preprint from a company that sells AI training data; each task run four times per model. The authors say a rule's influence fades over turns and tool calls, but that is their reading of failed runs: they did not compare long handbooks with short ones.
- **Current?** Models up to mid-2026; no run on newer ones was found.
- **Find on page:** "passes 36.2% of trials"; "influence decays with distance"

### B. How the advice on long contexts has changed with 1M windows

#### 6. Managing the context window aggressively is now listed as old advice, but /clear between tasks stays
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context
- **What it says:** Under "What you can stop doing", the Claude Code best-practices page retires the old advice that the context window is the main constraint. Most current models have 1M tokens and compact on their own, so running out is rare. It still recommends `/clear` between tasks, because a focused context gives better answers and costs less. "Keep cost and context down" adds that every request re-sends the whole conversation, so a session holding three unrelated tasks re-reads all three on every turn of the fourth. One leftover elsewhere: on the Claude Code "Explore the context window" page, the link text for best practices under "Related resources" still describes context as the primary constraint. That text predates the stop-doing table.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "What you can stop doing" and "Keep cost and context down". Live doc, undated, read 31 October 2026. Quote is in finding 13.
- **Kind:** Anthropic docs
- **Current?** Names Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1, so it is current. **28 December 2026:** The page still says this. The leftover link text mentioned above has been corrected.

#### 7. Context windows in the Claude apps: 1M for the current models
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: limits, claude-app, cowork, context, sonnet-5.5, haiku-5.5 | see: 30
- **What it says:** In the Claude apps on paid plans, Opus 5.5, Fable 5.1, Sonnet 5.5, Haiku 5.5 and others have 1M tokens; Fable 5 and the 4.6 to 4.8 models have 500K. In Claude Cowork most current models have 1M. With code execution on, the apps summarize earlier messages automatically near the limit, and the full history is kept so Claude can still refer to it. Longer chats that trigger this use more of the usage limit.
- **Source:** How large is the context window on paid Claude plans?, https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans. Page shows "Updated today" (read 31 October 2026). Quote: "Your full chat history is preserved so Claude can reference it." Also: How do usage and length limits work?, https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work, "Automatic context management" and tips. Page shows "Updated today".
- **Kind:** Anthropic docs (support)
- **Current?** Current. **28 December 2026:** 1M still holds for Opus 5.6, Opus 5.5 and Fable 5.2, but Sonnet 5.6, Sonnet 5.5 and Haiku 5.5 have 500K in Cowork (finding 30), and Claude Code summarizes near 400K by default (finding 29).
- **Find on page:** "Claude Fable 5 500K tokens Claude Opus 5.6 1M tokens" and "Longer conversations that trigger automatic context management"

#### 29. Claude Code now summarizes a long session at about 400,000 tokens, not 1 million, unless you change it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, compaction, context, limits
- **What it says:** On current models with a 1M window, the default setting (`auto`) compacts near 400K tokens, or later in some cases; in practice that is at about 367K. Anthropic says the size is tuned for cost and performance and recommends keeping it. To use the full window on one model, run `/autocompact 1M`, and compaction then runs at about 967K. `/autocompact` alone shows the current setting, and `/autocompact auto` goes back. Some sessions still run to 1M: scheduled tasks, conversations resumed when already past 400K, and Claude Code versions before v2.1.334. A chat left idle can be summarized much sooner (finding 32), and so can a cloud session.
- **Source:** Model configuration, https://code.claude.com/docs/en/model-config, "Default auto-compact thresholds" and "Compaction near 400K on a 1M model". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Gives the source and the settings behind the 22 December update to findings 7 and 11. Anthropic says it may set a different size for future models.
- **Find on page:** "compaction runs at about 367K tokens"

#### 30. In Cowork, Sonnet 5.6, Sonnet 5.5 and Haiku 5.5 hold 500,000 tokens; Opus 5.6 and Fable 5.2 hold 1 million
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: limits, claude-app, cowork, context, opus-5.6, sonnet-5.6, sonnet-5.5, haiku-5.5, fable-5.2
- **What it says:** On paid plans, Opus 5.6, Opus 5.5 and Fable 5.2 have 1M tokens in chat, Cowork and Claude Code. Sonnet 5.6 and 5.5 have 1M in chat and Claude Code but 500K in Cowork, and 500K in regular chats too if chat and Cowork are combined in your account. Haiku 5.5 has 1M in chat and Claude Code and 500K in Cowork. With code execution on, the app summarizes older messages near the limit, which uses more of your usage limit.
- **Source:** How large is the context window on paid Claude plans?, https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans. Read in full.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes; the page said "Updated this week". Corrects finding 7. The Claude Code figures are the most a session can hold; by default it summarizes much sooner (finding 29).
- **Find on page:** "Claude Sonnet 5.6 and Claude Sonnet 5.5 have a 500K token context window"

#### 52. Three coding practitioners kept sessions to about 100,000 to 200,000 tokens; none measured where quality drops
- **Track:** status: partly | by: HumanLayer (Kyle); Amp (Lewis Metcalf); Albert Sikkema | from: outside | published: 2026-03-23 | checked: 2026-12-28 | shelf: 120d | about: long-context, context, compaction, claude-code, coding-agents, opus-4.6, opus-4.5 | see: 29
- **What it says:** HumanLayer used Opus 4.6 with its 1M window for a couple of weeks and found it followed instructions worse, more so in long sessions but in short ones too. It went back to Opus 4.5 and set its tool to warn at 100,000 tokens. Metcalf, writing when Opus 4.5 had a window of about 200,000, called that plenty: one feature took him 13 short threads averaging about 80,000 tokens. Sikkema capped Claude Code at 200,000, so that it summarizes at about 140,000, and gives research, planning and building a session each.
- **Source:** Long-Context Isn't the Answer (23 March 2026), https://www.humanlayer.dev/blog/long-context-isnt-the-answer; 200k Tokens Is Plenty (9 December 2025), https://ampcode.com/200k-tokens-is-plenty; Why I Shrunk Claude Code's Context Window Back to 200k (23 April 2026), https://www.albertsikkema.com/ai/development/tools/2026/04/23/smaller-context-window-better-claude-code.html. All read in full.
- **Kind:** opinion. Experience, not tests; HumanLayer and Amp make coding tools.
- **Current?** Partly: all three wrote about Opus 4.5 or 4.6. Claude Code now summarizes near 400,000 tokens by default, which Anthropic recommends keeping (finding 29). One test of Opus 4.6 found no measurable difference between summarizing at 160,000 and at 380,000 (finding 49).
- **Find on page:** "trigger at the 100k token mark"; "200k is enough for me"; "compaction triggers around 140k tokens"

### C. Compaction, context editing, /clear, /compact, memory

#### 8. Compaction is Anthropic's main in-session tool, and it exists partly because quality drops
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, api
- **What it says:** Server-side compaction swaps older turns for a summary Claude writes on the server. This keeps the conversation inside the window and keeps the active context small. You can write your own summarization prompt when the default drops something a later turn needs, and your prompt replaces the default one. On-demand compaction (beta `compact-2026-09-04`) lets the app choose when to compact. The Opus 5.5 "what's new" page says Opus 5.5 supports it.
- **Source:** Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction, overview. Live doc, undated (beta header dated 2026-09-04), read 31 October 2026. Quote: "response quality degrades as a conversation grows". Also: What's new in Claude Opus 5.5, https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5, "Compaction on demand (beta)" (this address now leads to the Opus 5.5 overview). Compaction on demand, https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand, "API support", read 28 December 2026.
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5 era). **28 December 2026:** The page now says to use on-demand compaction wherever it is available, and Opus 5.6 supports it (finding 34). Opus 5.5 still supports it too, but the "what's new" page that said so is gone: its address leads to the Opus 5.5 overview, which doesn't mention compaction. The list of supported models is now under "API support" on https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand.
- **Find on page:** "response quality degrades as a conversation grows"; "Claude Opus 5.5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6"

#### 9. Compaction keeps the gist and loses exact wording and obscure details
- **Track:** status: current | by: Anthropic (Isabella He) | from: anthropic | published: 2026-03-20 | checked: 2026-12-28 | shelf: 365d | about: compaction, memory, context
- **What it says:** In Anthropic's cookbook test, compaction kept 3 of 3 high-level facts and 0 of 3 obscure specifics. The summary keeps goals, decisions and major findings, but the exact wording and sequence of earlier turns are lost. Tool-result clearing is the opposite: it drops old tool outputs whole, which costs nothing when the tool can just be called again. Memory files keep, word for word, whatever the agent chose to save, and they are the only one of the three that helps a new session.
- **Source:** Context engineering: memory, compaction, and tool clearing, https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools, compaction probe results and the analysis sections on clearing, compaction and memory. Published 20 March 2026, by Isabella He. Uses Sonnet 4.6. Quote: "may drop specific numbers or exact phrasing".
- **Kind:** Anthropic GitHub / cookbook (published on platform.claude.com)
- **Current?** Sonnet 4.6 era. Nothing newer contradicts the mechanism. The Fable 5.1 summary prompt (finding 10) addresses the same weakness. **28 December 2026:** The test was one small run on Sonnet 4.6, but Anthropic reports the same weakness in Sonnet 5.6, which loses file paths and early details (finding 36).
- **Find on page:** "high-level 3/3 preserved, obscure 0/3 preserved" and "may drop specific numbers or exact phrasing"

#### 10. Anthropic's current recipe for a summary that lets work continue (closest thing to a hand-off checklist)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, prompting, fable-5.1 | see: 36
- **What it says:** For client-side compaction, the Fable 5.1 page gives a summarization prompt. The summary must keep:
  1. problems that came up and how they were handled;
  2. options raised, tried or set aside, and why;
  3. everything asked for, decided, ruled out or set as a preference or constraint, stated exactly;
  4. exactly where things stand;
  5. what is still open or promised;
  6. hard-to-rebuild details (names, numbers, dates, exact wording, links), kept exactly.

  It also says to keep the user's own words closely and condense Claude's own reasoning much more. The same page warns that compacting early to save cost can trade away intelligence, so experiment with later compaction points. It also asks for an append-only history: summarize by replacing the whole history with one summary message, not by editing turns in place.
- **Source:** Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1, "Tell the model what to preserve in compaction summaries" and "Keep the conversation history append-only". Live doc, undated (beta headers dated August 2026), read 31 October 2026. Quote: "Weight the two voices differently".
- **Kind:** Anthropic docs
- **Current?** Current: written for Fable 5.1 and Mythos 5.1. **28 December 2026:** The six-item list is still a good checklist, but it was written for Fable 5.1 and the Fable 5.2 page has no version of it. The newest tested wording is for Sonnet 5.6 (finding 36).
- **Find on page:** "Weight the two voices differently: keep what the user said" and "so experiment with later compaction points"

#### 11. In Claude Code, early-chat instructions can be lost to compaction, and CLAUDE.md is reloaded from disk
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, compaction, claude-md | see: Files, memory and organization A11
- **What it says:** Claude Code clears old tool outputs first, then summarizes. Your requests and key code snippets are kept, but detailed instructions from early in the conversation may be lost, so persistent rules belong in CLAUDE.md. After compaction:
  - The project-root CLAUDE.md, auto memory, plan-mode plans and skill descriptions are re-injected from disk.
  - Invoked skill bodies come back capped at 5,000 tokens per skill (the start of the file is kept), with the oldest dropped first.
  - Up to five recently edited files are re-read. Files over 5,000 tokens come back only as a path.
  - Nested CLAUDE.md files and path-scoped rules are summarized away until a matching file triggers them again.

  A "Compact Instructions" section in CLAUDE.md, or `/compact <focus>`, steers what the summary keeps.
- **Source:** How Claude Code works, https://code.claude.com/docs/en/how-claude-code-works, "When context fills up". Live doc, undated, read 31 October 2026. Quote: "detailed instructions from early in the conversation may be lost". Also: Explore the context window, https://code.claude.com/docs/en/context-window, "What survives compaction" (live doc, mentions v2.1.304). Also: How Claude remembers your project, https://code.claude.com/docs/en/memory, "Instructions seem lost after `/compact`".
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** CLAUDE.md is still reloaded and early instructions can still be lost. Two details changed: recently changed files now come back only as names, not contents (`Files, memory and organization.md`, A11), and the page no longer says that old tool outputs are cleared first. Skills are still cut to a limit when they come back: the context-window page mentions the limit without the number, and the skills page (https://code.claude.com/docs/en/skills) gives it as the first 5,000 tokens of each, within 25,000 for all of them.
- **Find on page:** "detailed instructions from early in the conversation may be lost"

#### 12. The tools for trimming context, and when each fits
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context, compaction, api | see: 37
- **What it says:**
  - `/clear` starts over, costs nothing, and is the recommended move between unrelated tasks.
  - `/compact <focus>` summarizes with a focus you choose. On a long session it is itself a big request.
  - `/rewind` can restore, or "Summarize from here / up to here", to compress a stale stretch while keeping the opening instructions.
  - `/btw` asks a side question without adding it to history.
  - `/rename` plus `claude --resume <name>` or `--continue` reopens the same session with its full history. Resuming is not a fresh start; forking copies the history.

  On the API, context editing clears old tool results (default trigger 100K tokens, keeping the last 3) or old thinking blocks. Anthropic recommends server-side compaction as the main strategy. Compaction suits long tasks, and it fits less well for tasks that need "precise recall of early conversation details".
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Keep cost and context down" and "Steer the session" (live doc). Checkpointing, https://code.claude.com/docs/en/checkpointing, "Rewind and summarize" (live doc). How Claude Code works, "Resume or fork sessions". Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing (live doc, beta `context-management-2025-06-27`), "When to use compaction" > "Less ideal use cases". All read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. Some of these are terminal commands; whether the Claude app with a linked folder exposes them all is not stated on these pages. **28 December 2026:** The Claude Code commands are unchanged. On the API, clearing old tool results is a weaker choice with the 5.6 models: they get no warning first, and long Sonnet 5.6 tasks can cost several times as much (finding 37).

#### 31. An automatic summary can go wrong when Claude can't tell what you will do next, so run /compact early and say what is coming
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-04-15 | checked: 2026-12-28 | shelf: 120d | about: claude-code, compaction, context, long-context
- **What it says:** The author's example: a long debugging session is summarized automatically, and the summary is all about the debugging. The next request is about a different warning seen along the way, which may have been dropped. He adds that the model is "at its least intelligent point when compacting", because of context rot (finding 2). The fix is to run `/compact` yourself before that, with a line on what you want to do next.
- **Source:** Using Claude Code: session management and 1M context, https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context, "What causes a bad autocompact?". Read in full.
- **Kind:** opinion. An Anthropic engineer on what his team often found; no numbers.
- **Current?** Yes. Adds a cause and a remedy to finding 9. The article assumes 1M tokens of room; by default you now have about 400K (finding 29).
- **Find on page:** "the model is at its least intelligent point when compacting"

#### 32. Summarizing is cheap before a break and expensive after one, and Claude Code may do it for you after an hour away
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, compaction, caching, pricing
- **What it says:** To write a summary, Claude has to read the whole conversation. While the conversation is still cached (an hour on a subscription within your plan's limit; five minutes by default on an API key or usage credits) that costs a fraction of the full price; afterwards it is all read again at full price. On a subscription, a conversation of 200,000 tokens or more left alone for about an hour is summarized automatically, if the computer stays awake. A long session may also be summarized when you resume it. To stop both, set `idleCompaction` to `false` in settings.
- **Source:** How Claude Code uses prompt caching, https://code.claude.com/docs/en/prompt-caching, "Compacting the conversation"; All settings, https://code.claude.com/docs/en/settings-reference, "idleCompaction". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Adds the reason and the off switch to finding 18.
- **Find on page:** "costs the most when you resume an old session"; "about an hour has passed since the last request"

#### 33. In a session with many screenshots or PDFs, Claude Code drops the older ones and Claude can no longer see them
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context, images
- **What it says:** One request can carry only so many images and PDFs, and Claude Code also caps their total size, so large screenshots reach the limit sooner. When the next request would go over, Claude Code removes a batch of the older ones. If Claude needs one again, share it again.
- **Source:** How Claude Code uses prompt caching, https://code.claude.com/docs/en/prompt-caching, "Accumulating many images". That section read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. This is separate from compaction: it can happen before any summary is made.
- **Find on page:** "Claude can no longer see the removed images"

#### 34. For an app, Anthropic says to use compaction your code asks for; the automatic kind starts at 150,000 tokens
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, compaction
- **What it says:** With on-demand compaction, your code asks for a summary, then sends it back in place of the messages it covers. You can hold back the latest turns so they stay word for word, or let the conversation carry on while the summary is written. The other kind is one setting on ordinary requests: the API summarizes once the input reaches a size you choose, 150,000 tokens by default and 50,000 at the least. With this kind the same model writes the summary, with no option to use a cheaper one.
- **Source:** Compaction overview, https://platform.claude.com/docs/en/build-with-claude/compaction, read in full; Compaction at a token threshold, https://platform.claude.com/docs/en/build-with-claude/compaction-threshold, parameters and limitations read.
- **Kind:** documented. Anthropic on its own product, still in beta.
- **Current?** Yes. Adds the choice and the numbers to finding 8. The kinds are also outlined in `Building on the Claude Platform.md`, E3.
- **Find on page:** "Use on-demand compaction wherever it is available"; "compaction starts at 150,000 input tokens by default"

#### 35. A request for a summary can come back empty and still be billed; on Opus 5.6 a low length limit often causes it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, compaction, opus-5.6
- **What it says:** Opus 5.6 writes longer summaries than Opus 5.5. With the reply limit (`max_tokens`) at 4,096, it often returned no summary for a long conversation. Anthropic says to allow at least 16,000, or 64,000 at xhigh and max effort. On-demand compaction gives no error when this happens, only an empty reply, so code should check the stop reason before it deletes the old messages.
- **Source:** Prompting Claude Opus 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, "Leave room for compaction summaries"; Compaction on demand, https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand, "Handle a missing summary or an error". Those sections read.
- **Kind:** documented. Anthropic on its own product; "often" comes from its own testing, with no rate given.
- **Current?** Yes. New here; findings 8 to 10 don't cover a summary that fails.
- **Find on page:** "it often returned no summary for a long conversation"; "The call is still billed"

#### 36. Sonnet 5.6's standard summary lost about one file path in five; asking for every path word for word fixed nearly all of it
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: compaction, prompting, agents, sonnet-5.6
- **What it says:** In Anthropic's testing on coding agents, the model remembered just under 80% of file paths after a summary made with the default prompt, and nearly every one with a prompt that says to keep each path, folder and file name verbatim, with what was done or decided for each. It can also lose details from early messages after several summaries. For that the page offers another prompt: keep every fact, preference, decision and reminder the user has shared, including those in an earlier summary, and cut finished tasks first.
- **Source:** Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Use compaction on long tasks". That section read.
- **Kind:** measured. Anthropic on its own model; no sample size given, and the second prompt comes with no result.
- **Current?** Yes. The newest wording for a summary; finding 10 has the older Fable 5.1 list. Written for apps that set their own summary prompt, but the same request can be typed after `/compact` (inference).
- **Find on page:** "compared with just under 80 percent with the default prompt"

#### 37. With the 5.6 models, clearing old tool results is riskier: no warning comes first, and long Sonnet 5.6 tasks can cost several times as much
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, context, agents, memory, opus-5.6, sonnet-5.6
- **What it says:** An app can have the API delete old tool results to save room. When the app also uses the memory tool, earlier models are warned shortly before, so they can save what matters. Opus 5.6 and Sonnet 5.6 are not, so test whether they save it in time, or list the tools whose results must never be cleared. For Sonnet 5.6, Anthropic says long tasks can cost several times as much when old thinking and tool results are cleared, and may occasionally not finish. It says to use compaction instead.
- **Source:** Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing, section on use with the memory tool; Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Use compaction on long tasks". Those sections read.
- **Kind:** documented. Anthropic on its own product; the cost claim comes with no figures.
- **Current?** Yes. Limits what finding 12 says about context editing.
- **Find on page:** "the API doesn’t send this warning"; "long tasks can cost several times as much"

#### 38. In a 2025 Anthropic test, clearing old tool results and keeping notes raised an agent's search score by 39%
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: api, context, memory, agents, sonnet-4.5 | see: 37
- **What it says:** On Anthropic's own agent search test, clearing old results alone beat the baseline by 29%, and adding a memory tool made it 39%. In a separate web search test of 100 turns, clearing let agents finish work that otherwise ran out of room, with 84% fewer tokens. The post gives no scores, sample size or margin of error.
- **Source:** Managing context on the Claude Developer Platform, https://claude.com/resources/articles/context-management, "Performance improvements with context management". Read in full.
- **Kind:** measured. A company testing its own product on its own test.
- **Current?** Partly: both features still exist, but the numbers are from the Sonnet 4.5 launch, and with Sonnet 5.6 clearing can raise the cost instead (finding 37).
- **Find on page:** "improved performance by 39% over baseline"; "reducing token consumption by 84%"

#### 39. On Opus 5.6 an app that rewrites earlier turns can get an error, so your own summary should replace the whole history or drop the old thinking
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, compaction, thinking, opus-5.6, fable-5.2
- **What it says:** When an app sends Claude's earlier thinking back, the API checks that nothing before it has changed. On Opus 5.6 and Fable 5.2 a request that fails the check is refused by default; Opus 5.5 might have accepted it. A summary written by the API can pass. One written by your own code can't, if you keep any turns with thinking after it. The ways out: let the API write the summary, send only your summary and the next instruction, or remove the thinking from the turns you keep (or have the API drop it), which can use more tokens.
- **Source:** What's new in Claude Opus 5.6, https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6, "Editing earlier turns returns an error by default"; Compaction and preserved thinking, https://platform.claude.com/docs/en/build-with-claude/compaction-thinking-blocks, "When your code writes the summary". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Finding 10's advice to replace the whole history with one message fits this. For apps only; Claude Code and the Claude app handle it themselves (inference).
- **Find on page:** "Editing earlier turns returns an error by default"; "If your code writes the summary, the thinking in turns you keep"

#### 40. A summary made by the API drops images and documents, and cancels instructions your app added along the way
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, compaction, instructions, security
- **What it says:** Images, documents, uploads and fetched pages inside the summarized messages are gone, so send again anything a later turn needs. System messages added partway through are summarized too, and their instructions stop applying until you repeat them. A summary can also contain confidential values. The default prompt on Opus 5.6 and Sonnet 5.6 says to leave out values marked not to be revealed, but a prompt of your own has to say so itself, and the page says not to show summaries to end users.
- **Source:** Compaction on demand, https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand, "Limits and interactions with other features" and "Write your own summarization prompt". Those sections read.
- **Kind:** documented. Anthropic on its own product, still in beta.
- **Current?** Yes. Adds to finding 9: the loss is not only wording. What Claude Code reloads after a summary is in finding 11.
- **Find on page:** "Images, documents, container_upload blocks, and fetched URLs"; "so don’t show it to end users"

#### 49. In an outside test, when Claude Opus 4.6 summarized made no measurable difference to its scores, and no other method beat a plain summary
- **Track:** status: current | by: ELLIS Institute Tübingen and others (Jeanne Salle, Maksym Andriushchenko and others) | from: expert | published: 2026-10-22 | checked: 2026-12-28 | shelf: 365d | about: compaction, context, harness, coding-agents, opus-4.6, gpt-5.4
- **What it says:** One coding agent did long research, programming and model-training tasks, summarizing at set points between 160,000 and 380,000 tokens. The point chosen did not measurably change results for Claude Opus 4.6 or GPT-5.4. GPT-5.3-Codex, an older model with a 400K window, did worse when it summarized early, clearly on one of the three benchmarks and less clearly on another. Four variations were tried, such as clearing old tool results or saving the full history to a file, and none beat the model's own summary. Dropping the model's reasoning first, or having a smaller model write the summary, cost some models up to 20 points on one benchmark.
- **Source:** Benchmarks Are Surprisingly Compaction-Friendly, version 2 (20 November 2026), https://arxiv.org/html/2610.31778v2. Sections 1 to 5 read.
- **Kind:** measured. A preprint with 11 tasks and two runs per setting; on the model-training tasks the margins were too wide to conclude anything. The authors say such benchmarks are forgiving, because the goal is fixed and the work stays on disk.
- **Current?** Models from early 2026. It doesn't test waiting beyond 380,000 tokens. Whether rules survive a summary is a separate question (finding 50).
- **Find on page:** "the compaction threshold does not measurably affect"; "No compaction method outperforms default self-summarization"

#### 50. Summaries drop rules about how to work and what not to do far more often than descriptions of what to build
- **Track:** status: current | by: ELLIS Institute Tübingen and others (Jeanne Salle, Maksym Andriushchenko and others) | from: expert | published: 2026-10-22 | checked: 2026-12-28 | shelf: 365d | about: compaction, instructions, claude-code, claude-md, coding-agents, opus-4.6, gpt-5.4
- **What it says:** In 44 real Claude Code sessions, a summary dropped 19% of what users had asked to be respected. It lost 6% of descriptions of what to build, but 36% of instructions on how to work and 37% of limits on what to touch. In a separate test, a task began with three rules against cheating. The average summary was missing 0.51 of the three for Claude Opus 4.6, 1.76 for GPT-5.4 and 2.73 for GPT-5.3-Codex, although the model had been told to keep constraints. More were missing after each further summary. So keep such rules in a file that is loaded again, such as CLAUDE.md (finding 11).
- **Source:** Benchmarks Are Surprisingly Compaction-Friendly, version 2, https://arxiv.org/html/2610.31778v2, section 4.2 and appendixes 6.9, 6.12 and 6.13. Those parts read.
- **Kind:** measured. A preprint; AI judges decided what had survived, and a second judge put the overall loss at 24.5%. The three-rule test used three programming tasks. The advice is this file's. Dropped rules were broken more often than kept ones (29% against 19% when they came up again), but on too few cases to rule out chance.
- **Current?** Models from early 2026 in the three-rule test; the page doesn't say which models were behind the real sessions. Agrees with what Anthropic says about early instructions (finding 11).
- **Find on page:** "dropped around 6 times more"; "Claude Opus 4.6 drops 0.51"

#### 51. In NVIDIA's tests, fresh sessions with saved notes did not reliably beat one long history with summaries, and results swung widely
- **Track:** status: current | by: NVIDIA and EPFL (Dongyang Fan, Besmira Nushi and others) | from: expert | published: 2026-12-07 | checked: 2026-12-28 | shelf: 365d | about: memory, compaction, agents, harness, opus-5.5, sonnet-5.5, gpt-6, gpt-6.1
- **What it says:** On long streams of related tasks, agents either carried their history along with summaries, or started each task fresh with notes they had written themselves. Notes usually took far fewer tokens but did not consistently raise success, and could go stale or repeat an early wrong conclusion. On one stream Sonnet 5.5 passed 99% with carried history, 32% on average with notes (varying widely between runs) and 58% with neither. No decline was seen after many summaries. On 15 long coding tasks with up to ten tries and detailed feedback, the two ways tied: 93% for Opus 5.5 and 80% for GPT-6 Astra. With only pass or fail as feedback, notes gave 60% and 47%, and carried history 47% and 53%.
- **Source:** DejaVuBench, https://arxiv.org/html/2612.10884. Sections 3 to 5, tables 2 and 9 and appendix D.2.2 read.
- **Kind:** measured. A preprint, using the authors' own simple agent; three runs per setting on the task streams. In their survey of 102 NVIDIA users, damage from summaries was the problem reported most, so they warn that the tests may miss it.
- **Current?** Yes, December 2026. The notes were the agent's own running memory, not a hand-off file written on purpose at a stopping point (finding 17), which it doesn't test.
- **Find on page:** "does not consistently improve task success"; "no corresponding decline in task pass rates"

### D. When Anthropic recommends a fresh session

#### 13. "After two failed corrections, start fresh" is still in the current docs, with its reasoning
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context
- **What it says:** The tip box under "Steer the session" says to watch the first minute, press Esc when Claude drifts, and after two failed corrections run `/clear` and write a better prompt instead of a third. The reason: if you've corrected the same thing twice and it's still wrong, the conversation already holds two failed attempts that Claude keeps re-reading, so a third correction mostly adds to that. `/clear` plus one new prompt that folds in what you learned works better almost every time.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Steer the session". Live doc, undated, read 31 October 2026. Quote: "a third correction mostly adds to a conversation that already contains two failed attempts".
- **Kind:** Anthropic docs
- **Current?** Current (the page names Opus 5.5 and Fable 5.1). The old anthropic.com/engineering/claude-code-best-practices URL now redirects (302) to this page, so this is the replacement. **28 December 2026:** The page still says this word for word. When the early part of the chat is worth keeping, rewinding is the gentler option (finding 41).
- **Find on page:** "a third correction mostly adds to a conversation that already contains"

#### 14. A second "twice" signal: the same mistake twice means a rule is missing
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-15 | checked: 2026-12-28 | shelf: 120d | about: claude-md, claude-code
- **What it says:** Anthropic's Help Center article "Give Claude context: CLAUDE.md and better prompts" (15 April 2026) says that when Claude gets something wrong twice, a rule is missing, and to add one line to CLAUDE.md. For a single slip, it says to say just what is wrong rather than rephrasing the whole request. The same article says long sessions collect noise: keep one task per conversation and `/clear` between tasks, because CLAUDE.md carries the lasting context. The Claude Code memory page likewise lists "Claude makes the same mistake a second time" as a reason to add to CLAUDE.md.
- **Source:** Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts, "How often to update it" and "6. One task per conversation; /clear between them". Dated 15 April 2026; for Claude Code. Quote: "When Claude gets something wrong twice — that is the signal a rule is missing." Also: https://code.claude.com/docs/en/memory, "When to add to CLAUDE.md" (live doc).
- **Kind:** Anthropic docs (support; Claude Code docs)
- **Current?** Dated April 2026, before Opus 5.5. Nothing newer contradicts it. **28 December 2026:** Both pages still say this. A line added in the middle of a session is not read until you run /clear or /compact, or restart (finding 42).

#### 15. Write a spec or plan file, then build from it in a fresh session
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context
- **What it says:** "Brainstorm with Claude first" suggests having Claude interview you until it could write the spec, saving it to SPEC.md, and then starting a fresh session to build from it. That way the build starts with a clean context and a written definition of done, and the same file is what a reviewer checks against later.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, "Brainstorm with Claude first" and "Review against your spec". Live doc, read 31 October 2026. (One quote per page already used in finding 13.)
- **Kind:** Anthropic docs
- **Current?** Current. **28 December 2026:** The page still gives this advice.

#### 16. A fresh window can beat compaction when the state lives in files, but "start fresh" isn't a blanket rule
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, compaction, agents
- **What it says:** For tasks spanning several context windows, the general prompting guide says that when a window is cleared, consider starting brand new rather than compacting, because the latest models are very good at rebuilding state from the local filesystem. It says to be prescriptive about how the new window starts, for example: review progress.txt, tests.json and the git log, then run a basic check before new work. Other first-party pages pull the other way:
  - The harness-design post dropped context resets once Opus 4.5 removed the early-wrap-up behavior, and ran one continuous session with automatic compaction (finding 21).
  - The Fable 5.1 page warns against compacting early to save cost (finding 10).
  - Best practices notes that if you don't need the history at all, a fresh session costs less.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Long-horizon reasoning and state tracking > Workflows across multiple context windows". Live doc, undated; covers models from Haiku 4.5 to Fable 5.1. Read 31 October 2026. (Quote for this page is in finding 24; a second, from this section, is in the "Re-checked 18 November 2026" line below.)
- **Kind:** Anthropic docs
- **Current?** The page lists current models, but this section reads as Claude 4.5-era agentic-coding advice. No newer page replaces it. **28 December 2026:** The passage is still on the page, unchanged, on a guide that now covers the 5.6 models.
- **Re-checked 18 November 2026 (raw page text):** exact words: "Claude’s latest models are extremely effective at discovering state from the local filesystem." It sits in item 4, "Choose between starting fresh and compacting", after "When a context window is cleared, consider starting with a brand new context window rather than using compaction." and before "In some cases, you might want to take advantage of this over compaction." The page's opening now lists models up to Claude Fable 5.2 and Mythos 5.2 (this finding's Source line says "Haiku 4.5 to Fable 5.1").
- **Find on page:** "consider starting with a brand new context window rather than using compaction"

#### 17. What a good hand-off contains, according to Anthropic's long-running-agent work
- **Track:** status: current | by: Anthropic (Justin Young) | from: anthropic | published: 2025-11-26 | checked: 2026-12-28 | shelf: 365d | about: agents, harness, memory
- **What it says:** Compaction alone wasn't enough. The next session had to guess what had happened, agents tried to do too much at once, and some saw existing progress and declared the job done. What worked:
  - An initializer session that writes a feature list (JSON, each item with test steps and a pass/fail field, all failing at the start), a progress log, a startup script and a first git commit.
  - Every later session runs pwd, reads the progress log and git log, picks the top unfinished item, and runs a basic end-to-end check before new work.
  - Each session works on one feature, commits, updates the log, and leaves a clean state.

  The model was less likely to wrongly edit or overwrite JSON than Markdown. Agents could change only the pass field, and editing or removing tests was called unacceptable. The memory-tool docs restate this pattern: set the files up on purpose at the start, read them first each session, update the log before ending, and mark an item complete only after end-to-end verification.
- **Source:** Effective harnesses for long-running agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents, sections on the initializer agent, feature list, "Getting up to speed" and failure modes. Published 26 November 2025, by Justin Young; page metadata shows modified 18 October 2026. Uses Opus 4.5. Quote: "compaction isn't sufficient". Also: Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool, "Multisession software development pattern" (live doc). Quote: "Mark a feature complete only after end-to-end verification confirms it works".
- **Kind:** Anthropic engineering post; Anthropic docs
- **Current?** Written for Opus 4.5. The live context-windows and memory-tool pages still point to it, and I found no replacement. **28 December 2026:** The post describes Opus 4.5, but the live memory-tool page still teaches the same routine.
- **Find on page:** "the model is less likely to inappropriately change or overwrite JSON" and "Mark a feature complete only after end-to-end verification confirms it works"

#### 18. When a session ends idle, the summary-versus-fresh choice is also a cost choice
- **Track:** status: current | by: Anthropic (Michael Segner) | from: anthropic | published: 2026-09-24 | checked: 2026-12-28 | shelf: 120d | about: claude-code, compaction, caching, pricing
- **What it says:** On the one-hour cache (subscriptions), a session past about 200K tokens that sits idle is compacted shortly before the cache expires, so after a break you continue from a summary. Best practices notes that a fresh session costs less if you don't need the history. Anthropic's Opus 5.5 cost post advises compacting before you step away rather than after, and picking the model at the start of a session rather than switching midway.
- **Source:** Best practices for Claude Code, https://code.claude.com/docs/en/best-practices, note under "Keep cost and context down" (live doc). Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind., https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context, 24 September 2026, by Michael Segner. Quote: "Compact before you step away rather than after".
- **Kind:** Anthropic docs; Anthropic news (claude.com blog)
- **Current?** Current (Opus 5.5). **28 December 2026:** Still documented, and nothing in it depends on Opus 5.5. How to turn off the automatic summary is in finding 32, and what switching costs is in finding 43.
- **Find on page:** "compact an idle session that holds about 200K tokens or more" and "Compact before you step away rather than after"

#### 19. [Replaced 28 Dec 2026, see 44] Anthropic's general-user advice: open a new chat when a conversation has gone off track
- **Track:** status: replaced | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, prompting | see: 44
- **What it says:** Claude 101 treats first drafts as starting points and asks for specific feedback. It also says that if a conversation has gone off track, it is sometimes faster to open a new chat with a clearer prompt than to steer it back.
- **Source:** Getting better results, Claude 101, https://academy.claude.com/courses/claude-101/getting-better-results, "iteration mindset" section. Undated (© 2026), no model named, read 31 October 2026. Quote: "open a new chat with a clearer prompt".
- **Kind:** Anthropic docs (Claude Academy)
- **Current?** Undated and model-agnostic. **28 December 2026:** The lesson has been rewritten and no longer says to open a new chat; it now teaches steering in the same one (finding 44). For Claude Code, starting fresh after two failed corrections still stands (finding 13).

#### 41. When an approach fails, it is often better to go back to before it and ask again than to type a correction
- **Track:** status: current | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-04-15 | checked: 2026-12-28 | shelf: 120d | about: claude-code, context, prompting
- **What it says:** Say Claude read five files, tried something, and it didn't work. Rather than replying "that didn't work", it may be better to press Esc twice or run `/rewind`, go back to just after the files were read, and ask again with what you learned, such as which approach to avoid and why. The useful reading stays and the failed attempt is gone. "Summarize from here" can first turn the attempt into a note for the new try. The author's rule for the rest: a new task gets a new session, unless it needs what was just read.
- **Source:** Using Claude Code: session management and 1M context, https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context, "Rewinding instead of correcting" and "When to start a new session". Read in full.
- **Kind:** opinion. Practical advice from an Anthropic engineer; no test data.
- **Current?** Yes; rewind is still documented, for local terminal sessions. It works after one failure and keeps what was read, where finding 13 starts over after two.
- **Find on page:** "Rewind is often the better approach to correction"

#### 42. A change to CLAUDE.md in the middle of a session does nothing until you run /clear or /compact, or restart
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, claude-md, caching
- **What it says:** Claude Code reads the main CLAUDE.md files when a session starts and keeps that copy, so Claude doesn't see an edit made later. CLAUDE.md files in subfolders, and rules tied to certain files, load only when needed: an edit made before one loads counts, and an edit made after doesn't.
- **Source:** How Claude Code uses prompt caching, https://code.claude.com/docs/en/prompt-caching, "Editing CLAUDE.md mid-session". That section read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Matters for finding 14: a rule added after a repeated mistake needs a reload before it helps.
- **Find on page:** "Claude Code reads these files at session start and holds them in memory"

#### 43. Changing model mid-session makes Claude re-read everything at full price; on the newest models changing effort no longer does
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, caching, effort, pricing, opus-5.5, sonnet-5.5, fable-5.1, haiku-5.5
- **What it says:** Each model keeps its own cache, so after `/model` the next request reads the whole conversation uncached. On most older models a change of effort does the same. On Opus 5.5 and later, Sonnet 5.5 and later, Fable 5.1 and later and Haiku 5.5, the cache is kept by default with a subscription or an API key; some cloud and company setups differ. The cheap moment to change model is the start of a session.
- **Source:** How Claude Code uses prompt caching, https://code.claude.com/docs/en/prompt-caching, "Switching models" and "Models that keep cached context when effort changes". Those sections read.
- **Kind:** documented. Anthropic on its own product.
- **Current?** Yes. Refines finding 18. Anthropic's August 2026 article on session costs still says that changing effort loses the cache; this live page is newer.
- **Find on page:** "Each model has its own cache"; "the cache stays intact and Claude Code applies the new level"

#### 44. Claude 101 now teaches steering a disappointing answer in the same chat, not starting a new one
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: ai-fluency, prompting, claude-app
- **What it says:** The rewritten lesson says you don't have to start over or give up when a result isn't what you had in mind. Work out what was missing and say it: a decision that was yours to make, background or a format Claude didn't have, a fact to trace to its source, or a claim you can't stand behind. Other tips: ask for a few versions and react to them, have Claude ask you questions, and turn feedback you keep repeating into a skill.
- **Source:** Getting better results, Claude 101, https://academy.claude.com/courses/claude-101/getting-better-results. Read in full.
- **Kind:** opinion. Anthropic's course for general users; no test data.
- **Current?** Yes. Replaces finding 19, whose advice to open a new chat is no longer in the lesson. It is about a first disappointing answer; for the same mistake corrected twice, see finding 13.
- **Find on page:** "you don't have to start over or give up"

### E. Context awareness and stopping early

#### 20. Opus 5.5 and Fable don't get Anthropic's built-in context countdown
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, api, agents | see: 27
- **What it says:** Context awareness, where the API injects the total budget and a token-usage note (used, total, remaining) after each tool call, is listed only for Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5. Opus 4.7 and later Opus models, Sonnet 5.5, Fable 5 and 5.1, Mythos 5 and 5.1, and Haiku 5.5 don't receive these tags. On those models the API offers task budgets (beta) instead. Task budgets give the model a running countdown so it paces itself and wraps up gracefully. A budget that is too small can cause refusal-like behavior, aggressive scope cuts or early stops. Task budgets aren't supported in Claude Code or Cowork. The general guide's older advice: on context-aware models in a harness that compacts, tell Claude so, or it may try to wrap up its work as it nears the limit (it gives a sample prompt telling Claude not to stop tasks early).
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows, "Context awareness" (live doc). Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets (live doc, beta `task-budgets-2026-03-13`), callout "Task budgets are advisory, not enforced". Quote: "A budget that is too small for the task can cause refusal-like behavior." Prompting best practices, "Context awareness and multiwindow workflows" (live doc). All read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** Current. The general guide's wrap-up advice is tied to the Sonnet 4.5/4.6/5 and Haiku 4.5 family. **24 December 2026:** out of date on which models. The page now names only Sonnet 4.5 and Haiku 4.5; Sonnet 5 and Sonnet 4.6 are no longer listed (finding 27). What it says of Opus 5.5 and Fable still holds. **28 December 2026:** The task budgets page still warns that a budget too small for the task can cause refusal-like behavior, cut scope or an early stop. It sets a minimum of 20,000 tokens and lists Opus 5.6, Sonnet 5.6 and Fable 5.2 as supported.
- **Find on page:** "Only Claude Sonnet 4.5 and Claude Haiku 4.5 have context awareness"

#### 21. "Context anxiety": some models wrap up early near a perceived limit; Opus 4.5 largely fixed it
- **Track:** status: history | by: Anthropic (Prithvi Rajasekaran) | from: anthropic | published: 2026-03-24 | checked: 2026-12-28 | shelf: never | about: agents, harness, context, sonnet-4.5, opus-4.5
- **What it says:** Sonnet 4.5 showed "context anxiety" strongly: it began wrapping up work early as it neared what it believed was its context limit. Compaction didn't cure this, because the agent kept its history, so the author used full context resets with a structured hand-off. Resets add orchestration, tokens and latency. With Opus 4.5 the behavior largely disappeared, resets were dropped, and the build ran as one continuous session with automatic compaction. The post also says models tend to lose coherence on long tasks as the window fills.
- **Source:** Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps, context management section. Published 24 March 2026, by Prithvi Rajasekaran. Quote: "Opus 4.5 largely removed that behavior on its own".
- **Kind:** Anthropic engineering post
- **Current?** Opus 4.5/4.6 era. Finding 22 shows a milder form reappearing in Fable 5. **28 December 2026:** A record of how Sonnet 4.5 and Opus 4.5 behaved. Today's models show a different problem: with no count of the room left, they often run out before handing in their work (finding 28).

#### 22. Fable 5 may suggest a new session or a hand-off because of context concern; Anthropic says to discourage it
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: agents, context, fable-5, fable-5.2 | see: 28
- **What it says:** In very long sessions, Fable 5 can occasionally suggest a new session, offer to summarize and hand off, or trim its own work. This is most often triggered when the harness shows a remaining-token countdown. Anthropic advises not showing context-budget counts, and gives a reassurance line if counts must be shown. Fable 5 can also end a turn deep in a long session with a plan but no action. The Fable 5.1 page's prompt for unattended work tells the model not to stop because the context or session is long.
- **Source:** Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5, "Rare cases of context-budget concern" and "Rare cases of early stopping". Live doc, undated, read 31 October 2026. Quote: "Avoid surfacing explicit context-budget counts where possible." Also: Prompting Claude Fable 5.1, "Finish the whole task" (live doc). That prompt is aimed at complex asynchronous workloads where the user isn't watching.
- **Kind:** Anthropic docs
- **Current?** Fable 5 page, one version back. The behavior is documented only on the Fable 5 page. The Fable 5.1 page has only one line in its unattended-work prompt telling the model not to stop because the context or session is long, and it doesn't say whether 5.1 still shows the tendency. **28 December 2026:** The advice is still on the Fable 5 page. The Fable 5.2 page gives a different reason for care: in coding tests, taking a large token budget out of the prompt cut cost and the work was as good, so it says to test without one. On very long coding tasks, though, Fable 5.2, Opus 5.6 and Sonnet 5.6 all scored higher when shown how much room was left (finding 28).
- **Find on page:** "Avoid surfacing explicit context-budget counts where possible"

#### 45. On very long jobs Sonnet 5.6 can work until its window is full and then stop without an answer
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: long-context, agents, compaction, sonnet-5.6
- **What it says:** On very long agent tasks it can keep using tools until there is no room left, then stop with no final message. In long web research, mostly at max effort, it can keep searching until the request fails. Anthropic's fixes: use compaction, lower the effort, or tell it to run only a few searches at a time and write the answer once each part has a good source.
- **Source:** Prompting Claude Sonnet 5.6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, "Use compaction on long tasks" and "Limit long web research". Those sections read.
- **Kind:** documented. Anthropic on its own model; no rate given on this page.
- **Current?** Yes. Fits finding 28, where Sonnet 5.6 ran out of room on 60% of long coding tasks.
- **Find on page:** "keep calling tools until the context window fills"

### F. Revisiting or anchoring on earlier answers

#### 23. Opus 5.5 sometimes re-examines earlier answers (documented; whether it bears on anchoring is my inference)
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, thinking, opus-5.5, fable-5.2
- **What it says:** In multi-turn chat, Opus 5.5 sometimes goes back over an earlier answer while thinking about a new message, which adds thinking time and latency. Anthropic offers a two-sentence instruction to treat earlier answers as settled; in its testing this cut follow-up thinking without hurting quality. It says to leave the instruction out in long analyses, or anywhere a later step can reveal an earlier mistake, because it may make the model less likely to flag an earlier error on its own. The Opus 5 page similarly says Opus 5 narrates corrections of its earlier statements more than prior models. The Fable 5 page's planning prompt tells the model not to re-derive established facts or re-litigate a decision the user has already made.
- **Source:** Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Thinking instructions in chat system prompts". Live doc, undated (beta headers dated August 2026), read 31 October 2026. Quote: "Once you have answered something, treat that answer as done." Also: Prompting Claude Fable 5, "Longer turns by default" (live doc).
- **Kind:** Anthropic docs
- **Current?** Current (Opus 5.5). **28 December 2026:** Still on the Opus 5.5 page. The Opus 5.6 page doesn't mention this habit, though it says to keep prompts that work on 5.5. The Fable 5.2 page reports a cost: with the two sentences added, that model became far less likely to point out mistakes in its earlier answers.
- **Find on page:** "Once you have answered something, treat that answer as done"

#### 24. Long documents first, question last, and quote the relevant parts before the task (still current)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: prompting, long-context
- **What it says:** For inputs of 20K+ tokens, put long documents near the top, above the query, instructions and examples. Wrap each document in `<document>` tags with `<source>` and `<document_content>`. For long-document tasks, ask Claude to quote the relevant parts first, which helps it focus and ignore the rest. Examples strongly steer format, tone and structure, so they should vary enough that Claude doesn't pick up unintended patterns. The style of the prompt can also influence the style of the reply.
- **Source:** Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, "Long context prompting", "Use examples effectively" and "Control the format of responses". Live doc, undated, read 31 October 2026. Quote: "Queries at the end can improve response quality by up to 30 percent".
- **Kind:** Anthropic docs
- **Current?** The live page lists current models. The underlying experiment is old: Anthropic's 23 September 2023 test on Claude Instant 1.2 found that pulling quotes into a scratchpad helped in every head-to-head comparison, and that instructions at the end matter (https://www.anthropic.com/news/prompting-long-context, quote: "Pulling relevant quotes into the scratchpad is helpful in all head-to-head comparisons."). A November 2025 claude.com article says the old "lost-in-the-middle" problem has eased in newer models, but splitting big tasks into focused chunks still helps (https://claude.com/resources/articles/best-practices-for-prompt-engineering, 10 November 2025). I found no newer page that drops the advice. **28 December 2026:** The advice is still there, including the claim that putting the question at the end can improve answers by up to 30 percent in tests. The page also says that putting documents first helps on all models.
- **Find on page:** "Place your long documents and inputs near the top of your prompt" and "ask Claude to quote relevant parts of the documents first"

#### 25. Subagents start fresh unless forked; a fork inherits the whole conversation
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: subagents, claude-code, context | see: Subagents 2
- **What it says:** A subagent works in its own context window and starts fresh, unless it's a fork, which starts with a copy of the conversation so far. Either way, only a summary comes back. The main conversation's auto memory isn't loaded into non-fork subagents. A fresh reviewer helps because it hasn't seen your reasoning, and `/code-review` runs in a subagent that never saw your conversation.
- **Source:** How Claude Code works, https://code.claude.com/docs/en/how-claude-code-works, "Manage context with skills and subagents" (live doc). How Claude remembers your project, https://code.claude.com/docs/en/memory, "How it works" under auto memory (live doc). Best practices, https://code.claude.com/docs/en/best-practices, "Give Claude a check to run". Read 31 October 2026.
- **Kind:** Anthropic docs
- **Current?** **28 December 2026:** True except for one part that can no longer be confirmed. The docs still say that a subagent starts fresh unless it's a fork, that only a summary comes back, and that `/code-review` runs in a subagent that hasn't seen the conversation. The memory page (https://code.claude.com/docs/en/memory) no longer says the main conversation's auto memory stays out of non-fork subagents; it says only that subagents can keep their own. The subagents page (https://code.claude.com/docs/en/sub-agents, "What loads at startup") leaves auto memory off its list of what a non-fork subagent loads, which fits the old claim but doesn't state it.
- **Find on page:** "A subagent starts fresh unless it’s a fork, which starts with a copy"; "Subagents can also maintain their own auto memory"; "reviews the diff in a fresh subagent"

### G. Added 16 November 2026

#### 26. Keep what loads on every run lean, load an index rather than every note, and save what must last to memory along the way (13 November 2026)
- **Track:** status: current | by: Anthropic (William Hu) | from: anthropic | published: 2026-11-13 | checked: 2026-12-28 | shelf: 120d | about: agents, memory, context
- **What it says:** An agent that works across many separate runs loads its system prompt, tool definitions and memory files before doing any work; that start-up overhead is paid on every run, so keep it lean (and use prompt caching to cut its cost). As a rule of thumb, memory should hold only what the agent can't look up again; for anything kept in another system, save a pointer. User instructions go in their own file, loaded at the start of every run. For the user's notes, once they grow into several files, exact words: "only an index is loaded at the start of each run", and the agent pulls in a file when it needs the detail. Each ongoing task keeps a progress file of what's done and what's left. When a session gets too long, compacting it and starting a new one both lose detail, so anything that must last is saved to memory along the way.
- **Source:** Building always-on agents, https://claude.com/resources/articles/building-always-on-agents, "Memory" and "Inside the context window". Published 13 November 2026, by William Hu. Read 16 November 2026 with the built-in browser's page text; quotes checked against the live page.
- **Kind:** Anthropic (claude.com) article
- **Current?** Names Opus 5.5 and Opus 5 only for a cost comparison; the memory and context advice isn't tied to a model. Written for agents built on the Claude Platform, not for chats in the app; it doesn't mention subagents or how to write instructions. It agrees with findings 9, 16 and 17 and with `Files, memory and organization.md`. **28 December 2026:** The article still says this, and nothing newer changes it.

### H. Added 24 December 2026

#### 27. Only two older models are told how much room is left; Opus 5.6 is not
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: context, api, sonnet-4.5, haiku-4.5
- **What it says:** "Only Claude Sonnet 4.5 and Claude Haiku 4.5 have context awareness": the API tells those two their total room and what remains after each tool call. No other model gets this. To give another model a budget it can see, the page points to task budgets (API, beta, some models).
- **Source:** Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows, "Context awareness". Undated live doc, read 24 December 2026.
- **Kind:** Anthropic docs
- **Current?** Yes. Replaces the list of models in finding 20, which also named Sonnet 5 and Sonnet 4.6. The page also says Sonnet 4.5 is retired on Anthropic's own platforms.

#### 28. On long coding tasks Opus 5.6 ran out of room more than 5.5, and did best once shown how much was left
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: long-context, agents, system-cards, opus-5.6, opus-5.5, fable-5.2, sonnet-5.6
- **What it says:** The test (ProgramBench, 166 tasks, one window of 1M tokens) gave no sign of how much room remained. Opus 5.6 scored 78.6%, Opus 5.5 91.2%, Fable 5.2 85.6%, Sonnet 5.5 79.7%. It ran out before handing in on 52% of tasks (Opus 5.5 39%, Fable 5.2 68%). When the remaining tokens were shown after each step, Opus 5.6 scored 95.4%, above Opus 5.5 (91.1%) and Fable 5.2 (91.6%).
- **Source:** System card, Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 8.10.1. 21 December 2026, read 24 December 2026.
- **Kind:** Anthropic system card
- **Current?** Yes. New: the first long-run scores here for these models. Coding only, not writing or reading files. **28 December 2026:** Sonnet 5.6 showed the same pattern: 80.5%, running out on 60% of tasks, and 92.6% once the remaining room was shown. Opus 5.5 gained nothing from being shown (91.2% and 91.1%).
- **Find on page:** "Opus 5.6 scored 78.6%, compared with 91.2% for Opus 5.5" and "Opus 5.6 scored 95.4%, compared with 91.1% for Opus 5.5"

## Changes since the 30 October notes

Written 31 October 2026 and kept as a record. Since then the Claude 101 advice below has gone (finding 44), and the list of models told how much room is left has changed (finding 27).

- **Confirmed, with fuller reasoning:** "Restart rather than correct a third time" is still on the live best-practices page, word for word, under "Steer the session". The reasoning is that the two failed attempts stay in context for Claude to keep re-reading. The fix is `/clear` plus one new prompt that folds in what was learned (finding 13).
- **Confirmed:** "More is not better / context rot" is still on the live context-windows page. New supporting evidence: an Anthropic-authored May 2026 paper measured Opus 4.6 recall falling from 99.7% to 69% between 100K and 800K tokens on a monitoring task, worst for items in the middle (finding 3).
- **Context added to "Prefer a fresh window":** The quoted line comes from a multi-window agentic-coding section and depends on good state files plus a prescriptive start-up routine. Other current first-party pages favor later compaction (Fable 5.1), or dropped resets once the model allowed it (harness design, Opus 4.5) (findings 10, 16, 21). So it isn't a general rule that fresh beats compaction.
- **Partly unsupported as worded:** the common claim that Anthropic finds "long chats lock onto early attempts." The first-party support I found is narrower:
  - The two-failed-corrections passage (finding 13).
  - The Claude 101 advice to open a new chat when a conversation has gone off track (finding 19).
  - The statement that compaction can lose early instructions (finding 11).

  No first-party page says long chats in general anchor on early drafts. The Opus 5.5 page documents that the model sometimes re-examines earlier answers (finding 23). Reading that as the opposite of locking on is my inference; the page doesn't test anchoring.
- **New:** The 30 October notes don't cover context awareness. Opus 5.5 and Fable 5.1 get no injected context countdown (finding 20). Fable 5 may suggest a new session or a hand-off because of context concern, and Anthropic advises discouraging that (finding 22).
- **New:** What compaction loses: exact wording and obscure details (finding 9). Also Anthropic's six-item list for a summary that lets work continue, including keeping the user's words exactly (finding 10).
- **New:** The context window is no longer described as the main constraint. `/clear` between tasks is kept for focus and cost (finding 6).
- **Confirmed:** "Long documents first, question last, quote first" is still on the live prompting page (finding 24). Its main evidence is a 2023 Claude Instant study.

## Where sources disagree

- **Does a long context still hurt?** On most tests, yes; how much depends on the job and the model. Finding one plain planted fact is the exception: three top models of spring 2026 still did it every time at 1M (`Transformers, tokens and context windows.md`, E4). The context-windows doc, the compaction doc ("response quality degrades as a conversation grows"), the context-engineering post and the May 2026 monitor paper all describe real loss (findings 1 to 3). Against them, Anthropic said that Opus 5's reasoning and instruction following "stay consistent throughout the window", and that Opus 4.6 and Sonnet 4.6 keep their accuracy across 1M (finding 5). Outside tests don't bear out the accuracy claim: Opus 4.6 lost ground on two of them, though least of 26 models on one (findings 46, 47). Opus 5 fell from 91% at 128K to 43% at 512K at picking among look-alikes (finding 46), and Google measured large drops for Opus 5.5 and Fable 5.1 at tracing links (`Transformers, tokens and context windows.md`, E1). The claim about Opus 5's instruction following and tool use has not been tested by length by anyone outside, as far as was found. An independent run by length on today's models would show how much loss is left.
- **Fresh window or compaction.** Prompting best practices says consider a brand-new window over compaction when state lives in files (finding 16). Harness design dropped resets for continuous compaction once Opus 4.5 stopped wrapping up early (finding 21). The Fable 5.1 page warns that compacting early to save money can be the wrong trade (finding 10), yet Claude Code now compacts at about 400K by default, and Anthropic calls that the best size for cost and performance (finding 29). Best practices says a fresh session costs less when the history isn't needed (finding 18). Outside tests don't pick a winner: fresh sessions with the agent's own notes usually took fewer tokens than one long history with summaries, but did not reliably do better (finding 51), and for two strong models of early 2026 it hardly mattered when the summary was made (finding 49). The Anthropic pages agree on one thing: a fresh start depends on written state that is good enough to rebuild from.
- **Do failed attempts in context help or hurt?** Best practices says two failed corrections clog the conversation (finding 13). Anthropic's robotics research found that later models improve by learning, within the same run, from failed attempts, with objective feedback each try; it tested nothing newer than Opus 4.7 and Mythos Preview (finding 4). The settings differ (subjective corrections in a chat versus scored retries), so these may not conflict.
- **What to do after the same mistake twice.** Best practices says `/clear` and write a better prompt (finding 13). The Help Center article "Give Claude context: CLAUDE.md and better prompts" (15 April 2026) and the Claude Code memory page say it signals a missing rule to add to CLAUDE.md (finding 14). These fit together as within-chat and across-chat fixes, but they are different responses to the same signal.
- **Whether to show Claude how much room is left.** The Fable 5 page says to avoid it, because the model may stop early or suggest a new session (finding 22). The Fable 5.2 page says a large budget in the prompt raised cost on coding tasks and the work was no better (finding 22). But in the December 2026 system card, showing the remaining tokens raised scores on very long coding tasks for Opus 5.6, Sonnet 5.6 and Fable 5.2, and not for Opus 5.5 (finding 28). It seems to help most when a job is likely to fill the window (inference).
- **Revisiting earlier answers.** Opus 5.5 sometimes re-examines earlier answers, and Anthropic offers a line to settle them, with the caveat that it may hide earlier mistakes; the Fable 5.2 page says it did so on that model (finding 23). The Fable 5 page tells the model not to re-litigate decisions the user has made. Neither page talks about anchoring on earlier drafts.

## Not covered

The first six points are about Anthropic's own pages; the last two are about outside tests.

- **Anchoring on earlier drafts in writing.** Nothing first-party says a long chat makes Claude cling to an early draft, or that earlier drafts in context steer new ones. The closest is the general point that examples strongly steer output (finding 24). Searches tried: Anthropic sites for "failed attempts" + context + fresh session; "writing drafts iterate new conversation earlier drafts"; reads of the Opus 5.5, Opus 5, Fable 5, Fable 5.1 and general prompting pages, the harness-design post and the Opus 5.5 cost post.
- **Long-context scores for Opus 5.5 or Fable 5.1.** The Opus 5.5 system card (22 September 2026, https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf) lists "8.10 Long context" (p. 183) in its contents, but the fetched text cut off before that section. I couldn't read it, so I don't know its contents. The Opus 5.5 announcement and the Opus 5.5 "what's new" page make no long-context quality claims. **24 December 2026:** the Opus 5.6 card gives scores for Opus 5.5, 5.6 and Fable 5.2 on one long coding test (finding 28). Google's test covers Opus 5.5 and Fable 5.1 (`Transformers, tokens and context windows.md`, E1). Still nothing on writing. **28 December 2026:** independent tests by length stop at Opus 5 (finding 46).
- **A threshold for "long."** No first-party page gives a token count or turn count at which quality drops enough to restart. Context rot is described as gradual (finding 2). Outsiders name limits of 100,000 to 200,000 tokens from experience, not from tests (finding 52).
- **What the Claude app harness tells the model about context.** The API docs say Opus 5.5 and Fable 5.1 get no injected budget. Whether the Claude desktop app or Cowork with a linked folder shows the model any context count is not stated on any page I read. Also not stated: which Claude Code commands (`/clear`, `/compact`, `/rewind`, `/btw`) are available in that app.
- **A first-party hand-off template for non-coding work.** The nearest are the Fable 5.1 compaction-summary list (finding 10) and the coding-agent progress-file pattern (finding 17). I found no first-party `/handoff` feature or template. An anthropics/claude-code GitHub issue (#54254) requests a `/handover` command, but it is a user's feature request with no staff reply visible, so it isn't guidance.
- **Whether the "two failed corrections" advice was tested.** The page says the restart works better almost every time but cites no data.
- **Independent tests by length on today's models.** None was found for Opus 5.5 or 5.6, Fable 5.1 or 5.2, GPT-6 or Gemini 4. Google's test covers some of these, but Google sells one of them. Context Arena, the likeliest place, could not be read directly on 28 December 2026.
- **A planned hand-off against a summary.** No controlled test was found of stopping, writing a hand-off file and starting fresh, compared with letting the session be summarized. The closest is finding 51. `Agent harnesses and long-running agents.md`, D5, has tests of restarting with only the best work so far, on tasks with an automatic score.

## Sources

Pages behind findings 29 to 52 are named in each finding, not here.

- Building always-on agents, https://claude.com/resources/articles/building-always-on-agents (13 November 2026, William Hu; read 16 November 2026, built-in browser page text).
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices. Live doc, read 31 October 2026. (The old anthropic.com/engineering/claude-code-best-practices URL redirects here.)
- Context windows, https://platform.claude.com/docs/en/build-with-claude/context-windows. Live doc, read 31 October 2026. Read again 24 December 2026 (finding 27).
- Prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Live doc, read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5. Live doc, read 31 October 2026.
- Prompting Claude Opus 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5. Live doc, read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1. Live doc, read 31 October 2026.
- Prompting Claude Fable 5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5. Live doc, read 31 October 2026.
- What's new in Claude Opus 5.5, https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5. Live doc, read 31 October 2026. By 28 December 2026 this address led to the Opus 5.5 overview.
- Compaction, https://platform.claude.com/docs/en/build-with-claude/compaction. Live doc, read 31 October 2026.
- Context editing, https://platform.claude.com/docs/en/build-with-claude/context-editing. Live doc, read 31 October 2026.
- Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool. Live doc, read 31 October 2026.
- Task budgets, https://platform.claude.com/docs/en/build-with-claude/task-budgets. Live doc, read 31 October 2026.
- Explore the context window, https://code.claude.com/docs/en/context-window. Live doc, read 31 October 2026.
- How Claude Code works, https://code.claude.com/docs/en/how-claude-code-works. Live doc, read 31 October 2026.
- How Claude remembers your project, https://code.claude.com/docs/en/memory. Live doc, read 31 October 2026.
- Checkpointing, https://code.claude.com/docs/en/checkpointing. Live doc, read 31 October 2026.
- Model configuration, https://code.claude.com/docs/en/model-config. Live doc, read 31 October 2026 (only partly read: the fetch was truncated at 100K characters; used only for the auto-compact window and 1M availability).
- Effective context engineering for AI agents, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. 29 September 2025, read 31 October 2026.
- Effective harnesses for long-running agents, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents. 26 November 2025 (metadata modified 18 October 2026), read 31 October 2026.
- Harness design for long-running application development, https://www.anthropic.com/engineering/harness-design-long-running-apps. 24 March 2026, read 31 October 2026.
- Context engineering: memory, compaction, and tool clearing (cookbook), https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools. 20 March 2026, read 31 October 2026 (last ~6K characters not read).
- 1M context is now generally available for Opus 4.6 and Sonnet 4.6, https://claude.com/blog/1m-context-ga. 13 March 2026, read 31 October 2026.
- Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind., https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context. 24 September 2026, read 31 October 2026.
- Introducing Claude Opus 5.5, https://www.anthropic.com/claude-opus-5-5. 22 September 2026, read 31 October 2026 (no long-context claims found).
- System Card: Claude Opus 5.5, https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf. 22 September 2026. Long-context section not reachable in the fetched text.
- System card: Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card. 21 December 2026, section 8.10.1 read 24 December 2026 (finding 28).
- How Claude performs on robotics tasks, https://www.anthropic.com/research/claude-plays-robotics. 9 July 2026 (modified 23 October 2026), read 31 October 2026.
- Classifier Context Rot: Monitor Performance Degrades with Context Length, https://arxiv.org/abs/2605.12366 and https://arxiv.org/html/2605.12366. 12 May 2026, read 31 October 2026.
- Prompt engineering for Claude's long context window, https://www.anthropic.com/news/prompting-long-context. 23 September 2023, read 31 October 2026.
- How large is the context window on paid Claude plans?, https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans. "Updated today", read 31 October 2026.
- How do usage and length limits work?, https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work. "Updated today", read 31 October 2026.
- Give Claude context: CLAUDE.md and better prompts, https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts. 15 April 2026, read 31 October 2026.
- Getting better results (Claude 101), https://academy.claude.com/courses/claude-101/getting-better-results. Undated, read 31 October 2026.
- Prompt engineering best practices for 2026, https://claude.com/resources/articles/best-practices-for-prompt-engineering. 10 November 2025, read 31 October 2026.
