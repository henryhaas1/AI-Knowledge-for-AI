# Gemini as an outside reader

What Google's own public pages say about the Gemini app's models, thinking levels and temporary chats, how Google says to prompt Gemini and use it as a judge (autorater), and what Anthropic says about grading with a different model. It is useful whenever Gemini gives a second opinion on something Claude made.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Note on quotes: pages were read through a fetch tool that returns the page via a summarizing model. Quotes below are ones the tool marked as exact, but apostrophes (straight or curly) and small wording should be checked on the page before filing. Some cloud.google.com pages could not be read whole on docs.cloud.google.com (the fetch returned only the navigation menu, and direct download was blocked by the proxy); for those I read the same page on Google's own documentation host `cloud-dot-devsite-v2-prod.appspot.com`, which serves the same Google Cloud docs. That is marked where used.

## In short
As of 2026-12-28.

1. **Choose the model and the thinking level yourself.** On a paid plan, pick the strongest you have (Helium on Plus, Neon on Pro, Carbon on Ultra) and set High. Auto never uses Neon or Carbon, and a model you pick starts at Low. Without a plan you can't choose. (24, 25)
2. **Use a new temporary chat for each reading.** Earlier chats and personalization then stay out of the answer, and the text isn't used for training. (9, 28)
3. **Don't treat a temporary chat as private.** Since November, Google keeps them for about two months, and people may see them for safety reasons. Leave out other people's private details. (28)
4. **Check the length first.** Without a plan, Gemini can hold only about 50 pages at once; past that its answer may leave things out. (26)
5. **Keep the request short and plain:** the text first, your question last, and a plain statement of the form of answer you want. Leave out pleading, praise and pressure. (11, 12, 29)
6. **Tell it to put truth above agreeing with you, and to challenge what is wrong.** In seven of eight older Gemini models a short, direct instruction did more than a long procedure. Google's own test shows low scores for flattery in Helium and Neon, but no outside test was found. (31, 33)
7. **Ask specific yes-or-no questions with a reason for each,** instead of an overall score. Whether to ask them together or one at a time is disputed; the one study here found asking together better for most models, but not for Gemini. (16, 23, 35)
8. **Don't rely on one answer.** Ask a few times in new chats. When comparing two versions, swap their order. (14, 15, 20)
9. **Use Gemini for a second opinion, not as a stand-in for a human reader.** A judge from another company may avoid favoring its own work, but AI judges share tastes that people don't. For anything important, ask a person too. (18, 21, 34)
10. **Look up any fact it corrects.** In Google's test without web search, Helium, one of the two models behind Auto, guessed wrong more often than Neon when it didn't know. (32)

## Where sources disagree

- **All the questions at once, or one at a time.** Anthropic advises a separate judge for each quality, in a guide to grading AI agents (finding 23). A study of student writing found one combined prompt closer to human graders for most of its seven models, but Gemini 3.1 Pro did as well or slightly better one at a time (finding 35). Neither tested the Gemini 4 models or criticism of a draft, so for Gemini this is open.
- **How much thinking for comparisons and creative work.** Google's thinking page puts "comparing concepts or creative reasoning" at default thinking and reserves maximum thinking for coding, math and multi-step planning (finding 8). The app's help page describes High as for "complex, multi-step prompts" (finding 3). Anthropic's develop-tests page says a grader with thinking on does better at complex judgment (finding 21). None tests critique of writing directly.
- **Prompt length and examples.** Google's Gemini 3 guide says keep prompts short and direct, since elaborate techniques may be overthought (finding 11); the same site's prompting page recommends few-shot examples in nearly every prompt (finding 12). Both are Google; they pull in different directions for a long fixed reader prompt. Google Cloud's page, updated in December, sits between: use examples when the task is complex, needs a set format or has a subtle tone.

## Findings

### A. The Gemini app: models, Auto, thinking levels

#### 24. The app now offers Helium, Neon and Carbon; without a paid plan you get only Auto
- **Track:** status: current | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, frontier-lineup, limits, gemini-4-helium, gemini-4-neon, gemini-4-carbon
- **What it says:** For chats, people without a paid plan get only Auto. Google AI Plus adds Helium (fast, general), Pro adds Neon (deeper analysis), and Ultra adds Carbon (the strongest, for the hardest long problems). Auto picks between Helium and an unnamed "fast, lightweight model", so a free user may get either and cannot choose. This is for personal accounts; work and school accounts depend on their license.
- **Source:** About Gemini models, Gemini Apps Help, https://support.google.com/gemini/answer/18648722, "Overview of Gemini models" and "Model availability". Phone and computer versions read in full. Helium's date and free access through Auto: Introducing Gemini Helium, https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium, 18 December 2026.
- **Kind:** documented. Google on its own app.
- **Current?** Yes, read 28 December 2026. Replaces findings 1 and 2. An older Google help page (17004136) still describes the October names.
- **Find on page:** "Gemini will select Helium or a fast, lightweight model"

#### 25. Auto sets the thinking level itself and never uses Neon or Carbon; if you choose a model by hand, thinking starts at Low
- **Track:** status: current | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, thinking, effort, gemini-4-neon, gemini-4-carbon
- **What it says:** Auto sends each prompt to Helium or the lightweight model and sets the thinking level, partly to save your usage. Google's own tip is to select the more advanced models by hand. When you do, you can choose Low, Medium or High, and it is Low unless you change it. The choice then stays for that conversation, even if you come back to it later. So for a careful second opinion, pick the model and set High before sending the text; more advanced models and higher levels use up your limit faster.
- **Source:** About Gemini models, Gemini Apps Help, https://support.google.com/gemini/answer/18648722, "Thinking levels", "Auto model selection" and "Manually switch models". Read in full.
- **Kind:** documented. Google on its own app. The advice in the last sentence is this file's inference.
- **Current?** Yes, read 28 December 2026. Replaces finding 4.
- **Find on page:** "it will default to Low"; "To use more advanced models, select them manually"

#### 26. How much Gemini can read at once depends on the plan: 32,000 tokens free, 128,000 on Plus, 1 million on Pro and Ultra
- **Track:** status: current | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, limits, context, long-context
- **What it says:** A token is a piece of a word, and Google has described 32,000 tokens as around 50 pages. Beyond the limit, answers may leave out some of what you gave it or miss links between distant parts. A long essay fits on any plan, but a whole book needs a paid one, or has to be split up.
- **Source:** Gemini Apps limits & feature availability, https://support.google.com/gemini/answer/16275805, "Context windows" and "Why you might want a larger context window". Relevant sections read. The 50 pages: Gemini Apps release notes, https://gemini.google/release-notes/ (an older entry).
- **Kind:** documented. Google on its own app.
- **Current?** Yes, read 28 December 2026.
- **Find on page:** "32k tokens"; "miss connections or details throughout the content"

#### 27. For developers, Helium, Neon and Hydrogen think at High unless told otherwise, and Carbon and Argon at Medium
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, api, thinking, effort, frontier-lineup, gemini-4-helium, gemini-4-neon, gemini-4-hydrogen, gemini-4-carbon, gemini-4-argon
- **What it says:** Helium accepts five levels, from minimal to xhigh. Neon and Hydrogen accept low to xhigh, Carbon and Argon low to high. Google suggests low for simple, high-volume work, medium for moderate work, high for complex prompts that need deep reasoning, and xhigh for the hardest math, science and long coding jobs. The app differs: it stops at High and starts at Low (finding 25), so test results published for a Gemini model may not match what the app gives you.
- **Source:** Thinking, Google Cloud, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/thinking, "Thinking level values" and "Supported thinking levels by model". Those sections read. Updated 25 December 2026.
- **Kind:** documented. Google on its own models. The warning about test results is this file's inference.
- **Current?** Yes. Replaces finding 7. OpenAI's levels are compared in `Reasoning models and thinking time.md`, E7.
- **Find on page:** "Allocates the maximum thinking capacity for the hardest math"

### 1. [Replaced 18 Dec 2026, see 24] The app offers four models plus Auto; Auto mostly answers with Flash-Lite
- **Track:** status: replaced | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, frontier-lineup, gemini-4-helium | see: 24
- **What it says:** The Gemini app's models are Flash-Lite, Flash, Pro and Argon. With Auto on, Gemini picks a model and a thinking level for each prompt: most prompts go to Flash-Lite, and prompts that need more reasoning "may" go to Flash or Pro. With Auto off, everything uses Flash-Lite. Prompts are "automatically routed to the most efficient model and thinking level".
- **Source:** About Gemini models, Gemini Apps Help, https://support.google.com/gemini/answer/18648722 , sections "Overview of Gemini models" and "Auto model selection". Live doc, undated ("subject to change without notice"), read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Reflects the October 2026 app lineup (Argon is listed, which launched 30 September 2026). No newer page found. **28 December 2026:** The page now lists Helium, Neon and Carbon in place of Flash-Lite, Flash, Pro and Argon, and Auto chooses between Helium and an unnamed lightweight model.

### 2. [Replaced 18 Dec 2026, see 24] Auto is only offered on the no-plan tier
- **Track:** status: replaced | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, frontier-lineup, limits | see: 24
- **What it says:** The page's plan table gives "No Google AI plan" the choice of Auto or Flash-Lite (no Flash, Pro or Argon in chat). Google AI Plus gets Flash-Lite, Flash and Pro; Google AI Pro and Ultra get all four including Argon. All plans get Low, Medium and High thinking levels. Locked models show a lock icon. A second help page says the same for October 2026 and that Auto became the default for users without a plan from 9 October 2026; it is unclear there whether Plus includes Pro.
- **Source:** About Gemini models (as above), section "Model availability"; and Changes to Gemini model access and limits, https://support.google.com/gemini/answer/17004136 , section "Model availability". Both live docs, undated, read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Current as of the 9 October 2026 change. Google says availability can change without notice. **28 December 2026:** Every plan now has Auto. Without a plan it is the only choice for chats.

### 3. What "High" means in the app, and the default
- **Track:** status: current | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, thinking, effort
- **What it says:** Low gives fast, concise answers for straightforward queries and is the default if you don't pick a level. Medium balances speed and depth. High carefully reasons through complex, multi-step prompts. Higher models and higher levels use more of your usage. A model and level you pick manually stay in use for the rest of that conversation.
- **Source:** About Gemini models, https://support.google.com/gemini/answer/18648722 , sections "Thinking levels" and "Manually switch models". Live doc, read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc, undated. The page does not say when thinking levels were introduced or what they replaced. **28 December 2026:** The three descriptions are unchanged. The page now adds that you can set a level only when you pick the model yourself, and that Low is the default then (finding 25).
- **Find on page:** "Balances processing speed and reasoning depth for everyday tasks"

### 4. [Replaced by newer advice, see 25] Google does not say whether a chosen High level overrides Auto's own choice
- **Track:** status: replaced | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, thinking | see: 25
- **What it says:** The page says Auto routes each prompt to the most efficient model and thinking level, and separately that a manually chosen model and level are kept for the conversation. It never says how the two combine: whether picking High while Auto is on forces High, or whether Auto can still choose a lower level or Flash-Lite.
- **Source:** About Gemini models, https://support.google.com/gemini/answer/18648722 , sections "Auto model selection" and "Manually switch models". Read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc. **28 December 2026:** The page now settles most of this: levels are offered when you pick a model by hand, and Auto sets its own.

### 5. Google's help page no longer says how to see which model wrote a response
- **Track:** status: partly | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, frontier-lineup
- **What it says:** In October the page said that More, then "See response details", under a response showed the model used. It gave steps for the mobile and web apps, written for Android phones and tablets. That section is now gone. The page still says that a model and thinking level you pick by hand stay in use for that conversation, including when you come back to it.
- **Source:** About Gemini models, https://support.google.com/gemini/answer/18648722, "Manually switch models". Computer, Android and iPhone versions read 28 December 2026. The October steps were in "View which model generated a response", read 31 October 2026.
- **Kind:** documented. Google's help centre on its own app.
- **Current?** In part. The lasting choice of model is on the page today. The response-details menu isn't, nor is it on the three related help pages checked (using Gemini Apps, learning about responses, viewing sources). It may still be in the app, which was not opened.
- **Find on page:** "continue to use that model and thinking level"

### 6. Usage limits fall back to Flash-Lite
- **Track:** status: current | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, limits
- **What it says:** Limits are compute-based, refresh every 5 hours up to a weekly limit, and depend on prompt complexity and chat length (Changes page). Higher thinking levels require more of your usage (About Gemini models); the Pro model and other premium features reach the limit faster (Changes page). On a Google AI plan, reaching the limit continues the chat with Flash-Lite (About Gemini models). The pages do not say what happens on the no-plan tier at the limit.
- **Source:** Changes to Gemini model access and limits, https://support.google.com/gemini/answer/17004136 , section "Previous changes: Usage limits"; About Gemini models, https://support.google.com/gemini/answer/18648722 , section "Thinking levels" (the Flash-Lite fallback and higher-levels-use-more sentences). Read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Limits changed 17 May 2026 (over 18) and 24 July 2026 (under 18), per the page. **28 December 2026:** Still so, though one page now calls the fallback "our fast, lightweight model" and another Flash-Lite. The gap is filled too: without a plan you wait for the limit to refresh, or upgrade (https://support.google.com/gemini/answer/16275805).
- **Find on page:** "refresh every 5 hours until you reach your weekly limit"; "your chats will continue with our fast, lightweight model"

### 7. [Replaced 18 Dec 2026, see 27] The newest API models and their thinking levels
- **Track:** status: replaced | by: Google (Gemini API docs) | from: outside | published: live | checked: 2026-10-31 | shelf: 30d | about: google, api, thinking, frontier-lineup, gemini-4-argon, gemini-3.8-flash | see: 27
- **What it says:** Google's model list (updated 28 October 2026) names Gemini 4 Argon as its flagship reasoning model; Gemini 3.8 Flash as its "most intelligent Flash model"; 3.5 Flash-Lite as the "fastest, most cost-effective 3.5 model". The thinking page (updated 14 October 2026) says Argon and 3.8 Flash support low, medium and high (default medium) and 3.5 Flash-Lite supports minimal to high (default minimal). The newest models ignore temperature, top_p and top_k (Argon page, "Migration checklist"; and the prompting-strategies page, https://ai.google.dev/gemini-api/docs/prompting-strategies , for Gemini 4 and Gemini 3.6+). Google's own app pages do not say which of these versions the app's "Flash-Lite", "Flash" and "Pro" are.
- **Source:** Gemini models, https://ai.google.dev/gemini-api/docs/models (last updated 2026-10-28 UTC), model tables; Gemini thinking, https://ai.google.dev/gemini-api/docs/thinking (last updated 2026-10-14 UTC), section "Controlling thinking"; New model (Gemini 4 Argon), https://ai.google.dev/gemini-api/docs/latest-model (last updated 2026-10-27 UTC), sections "Understanding thinking levels" and "Migration checklist".
- **Kind:** Google docs (developer).
- **Current?** Yes, all updated in October 2026. Gemini 4 Argon announced 30 September 2026 (blog.google, "Gemini 4 Argon: our next era of frontier intelligence"); in the app from 13 October 2026 for AI Pro and Ultra only ("Gemini 4 Argon is now available in the Gemini app"). **28 December 2026:** Carbon, Hydrogen, Neon and Helium have come out since. These pages could not be opened today; finding 27 uses Google Cloud's.

### 8. Google's own guidance on when to use high thinking
- **Track:** status: partly | by: Google (Gemini API docs) | from: outside | published: live | checked: 2026-10-31 | shelf: 120d | about: google, thinking, effort, api | see: 27
- **What it says:** Use minimal or low thinking for fact retrieval or classification; default thinking for comparing concepts or creative reasoning; and maximum thinking for hard tasks: "Use maximum thinking for advanced coding, math, or multi-step planning". The Argon page adds: test your task at all three levels and pick the lowest that meets your quality bar.
- **Source:** Gemini thinking, https://ai.google.dev/gemini-api/docs/thinking , section "Best practices" (last updated 2026-10-14 UTC); New model, https://ai.google.dev/gemini-api/docs/latest-model , section "Understanding thinking levels" (2026-10-27 UTC).
- **Kind:** Google docs (developer).
- **Current?** Current (October 2026). Written for the API, not the app. **28 December 2026:** These pages could not be opened today. Google Cloud's page gives similar advice (low for simple work, high for complex), but some newer models have a level above high, kept for the hardest math, science and long coding jobs.

### B. Temporary chats

#### 28. Temporary chats are now kept for about two months, not 72 hours; they are still not used for training
- **Track:** status: current | by: Google (Gemini Apps Privacy Hub) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: google, privacy
- **What it says:** Google changed this in November 2026, saying it needs the time to find and investigate abuse. The chats are stored with your account and used to answer you and to protect Google, its users and the public. Google says they are not used to train its AI models. But whatever your settings, it may use chats for protection "including with help from human reviewers". So a temporary chat keeps a text out of your history, Gemini's memory and training, but not off Google's computers. For comparison, TechCrunch gives 30 days for Claude's incognito chats and up to 30 for ChatGPT's temporary ones.
- **Source:** Gemini Apps Privacy Hub, https://support.google.com/gemini/answer/13594961, "How long does Google retain my temporary chats". Relevant sections read. The change, its date and the comparison: TechCrunch, 17 November 2026, https://techcrunch.com/2026/11/17/google-to-keep-gemini-chats-for-two-months-up-from-72-hours-even-with-history-off, read in full.
- **Kind:** documented, by Google; the date and reason are reported, with a statement from a Google spokesperson.
- **Current?** Yes, read 28 December 2026. Replaces finding 10.
- **Find on page:** "are retained with your account for around two months"; "Temporary chats are not used to train Google’s AI models"

### 9. Temporary chats leave history and personalization out
- **Track:** status: current | by: Google (Gemini Apps Help) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: google, privacy, memory
- **What it says:** A temporary chat won't appear in Gemini Apps Activity or recent chats, and once you leave it you can't get back to it. In a temporary chat you can't use Gems, can't use Connected Apps that need Keep Activity, don't get personalized responses, can't save info for future personalization, and can't give feedback. Personal Google Accounts only. Start on the web with "Temporary chat" next to "New chat". Exact words: "won’t appear in your Gemini Apps Activity or your recent chats".
- **Source:** Use Gemini Apps, https://support.google.com/gemini/answer/13275745 , section "Start a temporary chat" (subsection "What you can't do with a temporary chat"). Live doc, undated, read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc; no newer change found. **28 December 2026:** Reopened today and unchanged. Google's Privacy Hub also names a temporary chat as the way to keep something out of Gemini's Memory.

### 10. [Replaced 17 Nov 2026, see 28] Temporary chats are not used for training and are kept up to 72 hours
- **Track:** status: replaced | by: Google (Michael Siliski) | from: outside | published: 2025-08-13 | checked: 2026-12-28 | shelf: 120d | about: google, privacy | see: 28
- **What it says:** Google's launch post says temporary chats don't appear in recent chats or Gemini Apps Activity, are kept for up to 72 hours to respond and handle feedback, and "won't be used to personalize your Gemini experience or train Google's AI models".
- **Source:** Gemini adds Temporary Chats and new personalization features, https://blog.google/products/gemini/temporary-chats-privacy-controls/ , section "Have quick, one-off chats with Temporary Chat". Published 13 August 2025 (Michael Siliski).
- **Kind:** Google docs (blog.google).
- **Current?** Written at the 2025 launch, before the October 2026 model changes. The current help page (finding 9) agrees on history and personalization but doesn't repeat the 72 hours or training points; nothing newer contradicts them. **28 December 2026:** Google now keeps temporary chats for around two months, not 72 hours. They are still not used for training.

### C. How Google says to prompt current Gemini models

#### 29. Google says pressure, flattery and emotional appeals in a prompt no longer help and often hurt
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: google, prompting
- **What it says:** Google's checklist for a prompt that isn't working says to remove emotional appeals, flattery and artificial pressure: they sometimes helped the first models, but now performance "will no longer improve and in many cases will get worse". It also says to replace vague words with something that can be checked ("3 sentences or less", not "brief"), to split a prompt that asks for several different jobs, and, with thinking on, to try leaving out step-by-step instructions on how to reason.
- **Source:** Overview of prompting strategies, Google Cloud, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-design-strategies, "Prompt health checklist". Read in full. Updated 23 December 2026.
- **Kind:** documented. Google's advice, with no test results shown and no model named.
- **Current?** Yes. General advice, not written for the Gemini 4 models in particular; no official prompting guide for those was found.
- **Find on page:** "performance will no longer improve and in many cases will get worse"

### 11. Short, direct prompts; current models may overthink elaborate prompts
- **Track:** status: partly | by: Google (Gemini API docs) | from: outside | published: live | checked: 2026-10-31 | shelf: 120d | about: google, prompting, gemini-3 | see: 29
- **What it says:** Gemini 3 works best with short, clear, direct instructions and may over-analyze elaborate prompt techniques built for older models. It is terse by default; ask explicitly for detail or a chattier style. With long inputs (documents), put the data first and the question or instructions at the end, starting the question with a phrase that points back to the material: "place your specific instructions or questions at the end of the prompt".
- **Source:** Gemini 3 developer guide, https://ai.google.dev/gemini-api/docs/gemini-3 , section "Prompting best practices". Last updated 2026-10-09 UTC.
- **Kind:** Google docs (developer).
- **Current?** Written for Gemini 3; updated October 2026. No separate Gemini 4 prompting guide found (the Argon page has no prompting section). **28 December 2026:** Written for Gemini 3, which the app no longer lists, and the page could not be opened today. No official prompting guide for the Gemini 4 models was found. Google Cloud's general page, updated 23 December, also warns against wordy prompts.

### 12. Structure, examples, roles and format
- **Track:** status: current | by: Google (Gemini API docs) | from: outside | published: live | checked: 2026-10-31 | shelf: 120d | about: google, prompting
- **What it says:** Use XML-style tags or Markdown headings to separate role, constraints, context and task, one format consistently. Put role, behavioural constraints and output format at the start or in the system instruction; state goals directly, avoid persuasive language, define ambiguous terms. For long context, context first and question last, with a short bridging phrase that points back to the material. State the output format directly (table, list, paragraphs). Google recommends few-shot examples in nearly every prompt ("We recommend to always include few-shot examples in your prompts."), varied, identically formatted, and not too many, since the model can overfit to them. Reordering content can change answers; test orders. Prompting is iterative.
- **Source:** Prompt design strategies, https://ai.google.dev/gemini-api/docs/prompting-strategies , sections on clear and specific instructions, few-shot examples, adding context, and the Gemini 3 section. Last updated 2026-10-13 UTC.
- **Kind:** Google docs (developer).
- **Current?** Updated October 2026; most examples were written on Gemini 2.5, with Gemini 3 additions and Gemini 4 parameter notes. **28 December 2026:** This page could not be opened today, but Google Cloud's prompting page, updated 23 December, gives the same main advice on labelled sections, roles and a stated format. It is less insistent on examples: use them when the task is complex, needs a set format or has a subtle tone.

### 13. Google's prompt guidance has no specific advice on asking for critique
- **Track:** status: current | by: Google (Gemini API docs, Workspace) | from: outside | published: live | checked: 2026-10-31 | shelf: 120d | about: google, prompting, judges
- **What it says:** Neither the developer prompting page nor Google's Workspace prompting guide gives a technique for asking Gemini to critique a text. The developer page's closest items are a "Validate" step in its Gemini 3 template and outcome-checking in its agent template. The Workspace guide frames prompts as persona, task, context and format, in natural sentences, and says to review outputs before using them.
- **Source:** Prompt design strategies (as above); Writing effective prompts, https://workspace.google.com/intl/en/resources/ai/writing-effective-prompts/ , sections "How to write effective prompts" and "How to use this prompt guide". Workspace page undated, no model stated, read 31 October 2026.
- **Kind:** Google docs.
- **Current?** Developer page current; Workspace guide undated and generic. **28 December 2026:** The Workspace guide, reopened today, still has nothing on critique; the developer page could not be opened. The nearest thing found is in Google Cloud's thinking guide, which suggests asking Gemini to check its reasoning and look for errors, with examples from Gemini 2.5.
- **Find on page:** "review it to ensure clarity, relevance, and accuracy"

### D. Gemini as an evaluator (Google Cloud's evaluation service)

#### 30. Most of Google's ready-made judges now use Hydrogen, with Neon writing the tests
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, judges, evals, gemini-4-hydrogen, gemini-4-neon
- **What it says:** For general quality, text quality and instruction following, one call to Neon and five to Hydrogen now replace six calls to Gemini 3.5 Flash. Neon writes the list of pass/fail tests in the metrics that generate one, and Hydrogen does the judging; the score is the share of tests passed. So Google uses one model to decide what to check and another to check it. Grading code is an exception and still uses Gemini 3.1 Pro.
- **Source:** Details for managed rubric-based metrics, Google Cloud, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details, "Model versions", "General quality" and "Text quality". First half read.
- **Kind:** documented. Google on its own service. It gives no accuracy figures for these judges and doesn't say why it split the work this way.
- **Current?** Yes, read 28 December 2026. Replaces finding 17.
- **Find on page:** "1 call to Gemini Neon and 5 calls to Gemini Hydrogen"

### 14. Judges are random; Google samples them several times
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: google, judges, nondeterminism, evals
- **What it says:** Google's judge-model page says the judge can give different answers on the same input: "The judge model can exhibit randomness in its responses during an evaluation." Its fix is multi-sampling: call the judge several times per item and aggregate; the count can be 1 to 32, default 4, chosen to balance randomness and latency.
- **Source:** Configure a judge model, Google Cloud docs, section "Multi-sampling". Read on Google's docs host https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/configure-judge-model (the canonical https://cloud.google.com/vertex-ai/generative-ai/docs/models/configure-judge-model redirects to https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model , which returned only navigation). Date not visible; read 31 October 2026. The address read in October no longer opens; the live page is https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model .
- **Kind:** Google docs (Cloud).
- **Current?** Undated in what was read; the service is current (the canonical page is live under "Gemini Enterprise Agent Platform"). **28 December 2026:** The page (updated 23 December 2026) is reworded but says the same: some randomness, 1 to 32 calls, 4 recommended. The code it shows belongs to an older toolkit Google no longer develops.
- **Find on page:** "an integer between 1 and 32"

### 15. Swap the order in pairwise comparisons to counter position bias
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: google, judges, bias, evals
- **What it says:** In pairwise evaluation the judge may favour the baseline or the candidate depending on position. Google's fix is "response flipping": swap the two responses for half of the judge calls. The same page says the judge weights system instructions more than the prompt, and that you can tune a Gemini judge on your own rated data for specialised domains.
- **Source:** Configure a judge model (as above), sections "Response flipping", "System instructions" and "Tuned judge model". The address read in October no longer opens; the live page is https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model .
- **Kind:** Google docs (Cloud).
- **Current?** As above. **28 December 2026:** Still on the page, updated 23 December 2026. Google's newer evaluation tool does not offer side-by-side judging, so there you would have to swap the order yourself.
- **Find on page:** "half of the calls to the judge model flips"

### 16. Google recommends per-item pass/fail rubrics over overall scores
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: google, judges, evals
- **What it says:** The evaluation service's recommended method is "adaptive rubrics": for each prompt it first writes a set of pass/fail tests a good answer should meet, then judges the answer against each with a verdict and a reason, and reports the pass rate. Google calls this "the recommended method for most evaluation use cases", and says rubrics replace subjective overall ratings with specific results you can diagnose. Static rubrics (one fixed set for everything) are the alternative. Quality for non-English inputs may be lower.
- **Source:** Gen AI evaluation service overview, Google Cloud docs, sections "Evaluations with adaptive rubrics" and "Rubrics evaluation example". Read on https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/evaluation-overview ; last updated 2025-08-27 UTC on that copy. The address read in October no longer opens; the live page is https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview .
- **Kind:** Google docs (Cloud).
- **Current?** The copy read is dated August 2025, written for Gemini 2.5-era judges; the October 2026 metric-details page (finding 17) still describes adaptive rubrics as current. **28 December 2026:** The live page, updated 23 December 2026, still marks adaptive rubrics as recommended, for writing quality among other things. The exact sentence quoted is gone, and so is the warning about languages other than English.
- **Find on page:** "Generates a unique set of pass or fail rubrics"

### 17. [Replaced by newer advice, see 30] Google's own managed judges use a Flash model and several calls
- **Track:** status: replaced | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: google, judges, evals, gemini-3.5-flash | see: 30
- **What it says:** The latest versions of most managed rubric metrics use Gemini 3.5 Flash as the judge (some agent metrics also use Gemini 3.1 Pro to write rubrics). "General quality" and "Text quality" (fluency, coherence, grammar) each make 6 calls to Gemini 3.5 Flash and score the answer as its pass rate against the generated rubrics. This client does not support pairwise metrics.
- **Source:** Details for managed rubric-based metrics, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details , sections "General quality" and "Text quality" (read from the article part of the page). Date not visible; read 31 October 2026.
- **Kind:** Google docs (Cloud).
- **Current?** Current (names Gemini 3.5 Flash as the latest judge). **28 December 2026:** The page now names Hydrogen as the main judge, with Neon writing the tests.

### 18. Check the judge against human ratings
- **Track:** status: current | by: Google Cloud (Irina Sigler, Ivan Nardini for the blog post) | from: outside | published: 2025-06-13 | checked: 2026-12-28 | shelf: 365d | about: google, judges, evals
- **What it says:** Google's page on evaluating a judge model says to build a set of human-rated examples and compare the judge's verdicts with them (balanced accuracy, F1, confusion matrix); its last step is calibrating the metric against human preferences. Customising the judge's prompt is covered on a separate page, not this one. A Google Cloud blog post adds that LLM judges raise valid questions about limitations, robustness and bias, and that the core problem is trust: "The fundamental challenge is building trust in its results."
- **Source:** Evaluate a judge model, https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/evaluate-judge-model , sections "Prepare the dataset" and "Evaluate the model-based metric" (date not visible); How to evaluate your gen AI at every stage, https://cloud.google.com/blog/products/ai-machine-learning/how-to-evaluate-your-gen-ai-at-every-stage (13 June 2025, Irina Sigler and Ivan Nardini). The address read in October no longer opens; the live page is https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluate-judge-model .
- **Kind:** Google docs (Cloud) and Google Cloud blog.
- **Current?** The judge-evaluation page's default judge is a Gemini 1.5 Pro configuration, so it predates the current models. Blog is from June 2025 (Gemini 2.5 era); nothing newer contradicts either. **28 December 2026:** The page on evaluating a judge (updated 23 December 2026) gives the same steps and no longer shows the old Gemini 1.5 Pro default. The blog post is unchanged.
- **Find on page:** "Calibrate model-based metric result and human preferences"

### E. Gemini's tendencies and consistency

#### 31. In Google's own test, Helium flatters less than Neon or Hydrogen and is slightly drier
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 120d | about: google, sycophancy, system-cards, gemini-4-helium, gemini-4-neon, gemini-4-hydrogen
- **What it says:** About 900 prompts, a third of them long conversations where the user keeps pushing, were scored in two directions: too much (over-pleasing, over-eager or over-dramatic) or too dry. They cover nine sides of personality, of which two, resisting false agreement and knowing its limits, bear most directly on flattery. Lower is better. On too much, Helium scored 0.6, Neon 1.4 and Hydrogen 3.3; on dryness, 2.5, 1.8 and 1.4. In advice conversations replayed from real ones, Helium made 1.92 mistakes per conversation (overstating, leaving out caveats, making things up), Neon 2.19 and Hydrogen 2.45. So Helium looks least flattering of the three, but all three still give overconfident advice.
- **Source:** Gemini Helium Safety & Security Report, December 2026, https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf, section 5.4 and Figures 5.11 and 5.12. That section and the summary read.
- **Kind:** measured. Google testing its own models, with an AI as the scorer. Search was switched on. The report doesn't explain the scale of the two scores or give a margin of error. Carbon is not in the comparison, and this section doesn't test criticism of a person's writing.
- **Current?** Yes: Helium is the newest model and one of the two that Auto uses. Replaces finding 19. No independent test of flattery in the Gemini 4 models was found.
- **Find on page:** "Helium also shows the lowest level of sycophancy compared"

#### 32. When Helium doesn't know a fact, it guesses wrong more often than Neon or Hydrogen
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 120d | about: google, hallucination, accuracy, system-cards, gemini-4-helium, gemini-4-neon, gemini-4-hydrogen
- **What it says:** On 3,000 factual questions answered without search, Helium's hallucination rate was 18.1%, against 14.4% for Neon and 8.5% for Hydrogen. That is not the share of all answers that were wrong: it counts how often the model guessed wrong, instead of saying it didn't know, on questions it couldn't answer. Helium was right on 55.9% of all the questions, Neon on 60.5% and Hydrogen on 50.5%. So if a Gemini reader says a fact in your text is wrong, look it up before changing anything.
- **Source:** Gemini Helium Safety & Security Report, December 2026, https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf, section 5.5. Read. The benchmark is AA-Omniscience, version 1.1.
- **Kind:** measured. Google's own run of an outside benchmark. The advice is this file's inference; the app can search the web, which this test did not allow.
- **Current?** Yes. Helium and Neon are in the app; Hydrogen is not on its list of models, and Carbon is not in this comparison.
- **Find on page:** "Its hallucination rate is 18.1%"

#### 33. A short instruction to put truth above agreement cut flattery in most older Gemini models more than a long procedure did
- **Track:** status: partly | by: Patrick Keough | from: expert | published: 2026-04-19 | checked: 2026-12-28 | shelf: 365d | about: google, sycophancy, prompting, gemini-2.5, gemini-3 | see: 31
- **What it says:** Eight Gemini models, from 2.0 to 3.0, answered 350 prompts built to invite agreement, and an AI judge scored flattery from 1 to 5. The average was 2.21 with no instruction, 1.42 with an elaborate reasoning procedure and 1.16 with a short, direct one: put truth above agreement, and challenge a false premise openly. When users demanded praise for their own cleverness, the short one took the score from 3.27 to 1.28. It did better than the long procedure in seven of the eight models; Gemini 3.0 Flash was the exception.
- **Source:** The Granularity Gap, https://arxiv.org/abs/2606.05183; details from https://arxiv.org/html/2606.05183v3 (28 August 2026). Abstract, methods, section 6 and part of the limitations read.
- **Kind:** measured. Preprint by one author, who withdrew three claims from the first version. The judge was Gemini 3.0 Pro Preview, itself one of the models tested. It was checked against another company's model and against five people, who included the author and members of his family and who agreed poorly on how severe the flattery was. Most of the prompts were written by an AI, and the instruction was given as a system prompt, not typed into a chat.
- **Current?** Partly: not tested on the Gemini 4 models, which start from less flattery by Google's measure (finding 31). The instruction costs nothing to add.
- **Find on page:** "cutting mean severity in the most vulnerable category by 60.9%"

### 19. [Replaced 18 Dec 2026, see 31] Google claims less flattery from Gemini 3 onward
- **Track:** status: replaced | by: Google (Sundar Pichai, Demis Hassabis, Koray Kavukcuoglu) | from: outside | published: 2025-11-18 | checked: 2026-12-28 | shelf: 120d | about: google, sycophancy, gemini-3 | see: 31
- **What it says:** Google's Gemini 3 launch says its responses are "trading cliché and flattery for genuine insight", telling you what you need to hear, not just what you want to hear, and reports reduced sycophancy in its safety section. This is Google's own claim without published detail on this page. The Gemini 4 Argon announcement mentions writing quality but says nothing about sycophancy.
- **Source:** A new era of intelligence with Gemini 3, https://blog.google/products/gemini/gemini-3/ , section "State-of-the-art reasoning with unprecedented depth and nuance", and the safety section. Published 18 November 2025 (Pichai, Hassabis, Kavukcuoglu). Gemini 4 Argon: our next era of frontier intelligence, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/ , 30 September 2026.
- **Kind:** Google docs (blog.google).
- **Current?** Written for Gemini 3 Pro; nothing newer found on Flash-Lite or Flash specifically, which Auto mostly uses. **28 December 2026:** Google has since published test figures for flattery in the newer models, including Helium, one of the two that Auto now uses.

### 20. Google says answers to the same prompt vary
- **Track:** status: current | by: Google (James Manyika, Sissie Hsiao) | from: outside | published: 2024-07-25 | checked: 2026-12-28 | shelf: 365d | about: google, nondeterminism, accuracy, bias
- **What it says:** Google's overview of the Gemini app says an LLM's answer to the same prompt "will not necessarily be the same every time", that responses can be inaccurate yet confident, and that they can reflect training-data biases. It doesn't discuss agreeing with users.
- **Source:** An overview of the Gemini app, https://gemini.google/overview/ , sections "How Gemini works" and "Known limitations". Editor's note says last updated 25 July 2024; "living document".
- **Kind:** Google docs (Google's own product site; not on the domain list given, but Google's own page).
- **Current?** Dated July 2024 (pre-Gemini 3); finding 14 (Cloud docs) says the same about judges, so the point still holds.

### F. Anthropic on grading with a different model

### 21. Anthropic: grade with a different model than the one that wrote the output (re-confirmed)
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: judges, evals, opus-5.6
- **What it says:** The eval-building page's code examples still carry the comment that it is generally best practice to "evaluate with a different model from the one used to generate" the output. Its tips: detailed rubrics with exact pass/fail conditions, constrained outputs (correct/incorrect or 1 to 5), and a grader with thinking on for complex judgment; test reliability before scaling. Examples now use `claude-opus-5-5`.
- **Source:** Create strong empirical evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests , sections "Grade your evaluations" and "Tips for LLM-based grading". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs.
- **Current?** Current: code examples use Opus 5.5. Those examples use `claude-opus-5-5` for both generating and grading, so they don't follow their own comment. The page does not say whether "different model" means another vendor; its examples use Claude models. **28 December 2026:** Reopened today: the comment and the tips are still there, and the examples now use Opus 5.6 for both jobs. Another Anthropic checklist does suggest a judge from a different family for close calls (`Judging subjective work.md`, B1).

### 22. Anthropic's own cross-model check found high but imperfect agreement
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-11-13 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, bias, sonnet-4.5, opus-4.1, gpt-5 | see: 34
- **What it says:** In its political even-handedness study, Anthropic graded with Claude Sonnet 4.5 ("Claude Sonnet 4.5 scored the model results in our main analysis.") and checked it against two other graders: Claude Opus 4.1, and OpenAI's GPT-5 on a subsample of prompts (the Opus 4.1 comparison is not described as a subsample). On the even-handedness measure, per-item agreement with Sonnet was 94% (Opus 4.1) and 92% (GPT-5). Score correlations with Sonnet were above 0.99 (Opus) and 0.86 (GPT-5) for even-handedness; 0.89 and 0.76 for opposing perspectives; 0.91 and 0.82 for refusals. The post does not test whether a grader favours its own model's outputs.
- **Source:** Measuring political bias in Claude, https://www.anthropic.com/research/political-even-handedness , section "Tests using other models as graders". Published 13 November 2025 (figure corrected 24 November 2025).
- **Kind:** Anthropic research post.
- **Current?** Written for Claude 4.x models; no newer Anthropic cross-vendor grading study found. **28 December 2026:** The figures are still on the page, but every model in it has been replaced and the check was not repeated on newer ones. It also reports that people agreed with each other only 85% of the time in a similar comparison, so 92% between models is high.

### 23. Anthropic: model graders need calibration, a way out, and one judge per dimension
- **Track:** status: disputed | by: Anthropic | from: anthropic | published: 2026-01-09 | checked: 2026-12-28 | shelf: 120d | about: judges, evals, agents | see: 35
- **What it says:** Model-based graders are non-deterministic and need calibration against expert humans; "Model grading often takes careful iteration to validate accuracy." Let the judge answer "Unknown" when it lacks information. Use clear rubrics and grade each dimension with its own isolated judge rather than one judge scoring everything. Read transcripts and grades to confirm graders work. The post does not discuss using a different model as grader.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents , Step 5 and Step 6 and the model-based graders section. Published 9 January 2026; page modified 18 October 2026.
- **Kind:** Anthropic engineering post.
- **Current?** Written for Claude 4.x-era agents; nothing newer contradicts it. The Opus 5.5 and Fable 5.1 prompting pages say nothing on graders (checked 31 October 2026). **28 December 2026:** Only the advice on one judge per dimension is in dispute: a study of student writing found that scoring all the criteria together matched human graders better for most models, though not for Gemini (finding 35). Calibrating against people and allowing "Unknown" stand.

### G. Outside tests of Gemini and others as judges

#### 34. As a judge, Gemini 3.8 Flash barely favored its own answers, but AI judges from every company liked Claude Fable's more than people did
- **Track:** status: partly | by: Arena | from: outside | published: 2026-09-30 | checked: 2026-12-28 | shelf: 365d | about: google, judges, bias, gemini-3.8-flash, fable-5.1, opus-5, gpt-6-astra | see: 22
- **What it says:** Twelve AI judges scored 1,460 blind contests that people had voted on. Gemini picked its own answer 3.5 percentage points more often than people did, too small a gap to be sure of; Fable 5.1's was 37.7 points and GPT-6 Astra's 55.3. So a judge from another company can avoid self-favoring. It does not bring a human reader's taste: the ten judges from outside Anthropic rated Fable's answers 20 points above people on average, and every judge agreed with the other AIs more than with people. Gemini also named a winner 93% of the time, while people called about a third of contests a tie or both bad.
- **Source:** Do LLM Judges Favor Themselves?, https://arena.ai/blog/llm-judge-self-preference. Read in full; Gemini's 3.5 points are from a chart's text description.
- **Kind:** measured. Independent, on real user votes about everyday chat answers, not on criticism of a draft.
- **Current?** Partly: Gemini 3.8 Flash is no longer in the app, and neither the Gemini 4 models nor Claude 5.5 and 5.6 were tested. The rest of the study is in `Model choice for writing (November 2026).md`, J1.
- **Find on page:** "all ten outside judges liked Fable more than people did"; "Gemini 93%"

#### 35. Scoring student writing, most AI graders matched instructors better with all the criteria at once, but Gemini did not
- **Track:** status: disputed | by: Dennis Zyska, Alla Rozovskaya, Ilia Kuznetsov, Iryna Gurevych | from: expert | published: 2026-01-10 | checked: 2026-12-28 | shelf: 365d | about: judges, evals, writing, education, gemini-3.1-pro, opus-4.6, gpt-5.2 | see: 23
- **What it says:** Seven models scored 55 student research proposals and 110 peer reviews on 31 and 22 criteria. The authors report that one combined prompt came closer to the human graders across tasks and models, and it costs less. Their own table shows an exception that matters here: Gemini 3.1 Pro did no better with it, at 0.13 against 0.12 one at a time on proposals and 0.06 both ways on reviews (lower is closer). No model was best at both jobs: GPT-5.2 came closest on proposals and was among the worst on reviews, while Claude Opus 4.6 was consistently close on both. The authors warn that simple agreement figures make AI graders look better than they are, because the instructors themselves often disagreed.
- **Source:** Exposía, https://arxiv.org/abs/2601.06536; details from https://arxiv.org/html/2601.06536v3 (2 September 2026). Abstract, sections 5.2 and 6, limitations and parts of the appendix read; the Gemini figures are in Table 29.
- **Kind:** measured. University study, one computer science course, with fixed criteria and number scores. The differences are small and no test of whether they could be chance was seen.
- **Current?** The models are old and it has not been repeated on newer ones. It disagrees with Anthropic's advice to use a separate judge for each quality (finding 23), which was written for grading AI agents. See also `Judging subjective work.md`, D2.
- **Find on page:** "combined prompting yields higher alignments with human raters"

#### 36. Gemini 3.1 Pro came closest of four AI judges to a panel of scientists, and example ratings brought it closer
- **Track:** status: partly | by: Emma Granqvist, Rocío Mercado, Samuel Genheden | from: expert | published: 2026-08-21 | checked: 2026-12-28 | shelf: 365d | about: google, judges, evals, science, gemini-3.1-pro, opus-4.7, gpt-5 | see: 18
- **What it says:** Five experts scored answers from AstraZeneca's drug-discovery assistant, and four models judged the same ones. Gemini 3.1 Pro agreed best with the experts' majority overall; Claude Opus 4.7 did better on some qualities. When Gemini differed, it was always by one step: stricter on completeness, more generous on clear structure. Showing it answers the experts had already scored raised its match from 0.80 to 0.86.
- **Source:** Designing a Robust LLM-Based Evaluation System for Agentic AI in Drug Discovery Through Human Alignment, https://arxiv.org/abs/2608.21057; details from https://arxiv.org/html/2608.21057v2. Results on alignment and the limitations read.
- **Kind:** measured. Preprint; AstraZeneca staff testing a judge for their own company's system. Very small: 30 questions, of which 10 tested the gain from examples.
- **Current?** Partly: older models, and one technical field. It fits finding 18, on comparing the judge with people first.
- **Find on page:** "improving alignment with the human majority vote from 0.80 to 0.86"

## Changes since the 30 October notes

Written 31 October 2026 and kept as a record. Findings 1, 4 and 17, mentioned here, have since been replaced.

- **Confirmed:** "evaluate with a different model" (develop-tests page) is still on the live page, now with Opus 5.5 examples (finding 21). The best-practices lines on a fresh reviewer, a second session, and "A reviewer that's asked to find problems will always find *something*." are still present (code.claude.com/docs/en/best-practices, sections "Review against your spec" and the table of things to stop doing).
- **Adds:** The 30 October notes had nothing on Google. New: Auto mostly answers with Flash-Lite (finding 1); Google doesn't say whether a chosen High overrides Auto (finding 4); "See response details" shows the model used (finding 5); Google's own judge guidance uses multi-sampling (default 4) and order-flipping (findings 14, 15), and per-item rubrics (16, 17).
- **Updates:** The 30 October notes quote the Fable 5 page ("Separate, fresh-context verifier subagents tend to outperform self-critique"). The newer Fable 5.1 prompting page does not repeat or discuss verifier subagents or cross-model review (checked 31 October 2026); nothing contradicts the Fable 5 line, but it now comes from the older model's page.
- **Opus 5.5 page:** mentions only a separate, smaller model checking whether a task is finished (section on unattended agentic runs), not grading quality.

## What first-party sources don't cover

Written 31 October 2026. **28 December 2026:** three of these gaps have since been filled: how High and Auto combine (finding 25), what happens at the limit without a plan (finding 6), and test figures for flattery in newer models (finding 31). Anthropic has also suggested a judge from a different family for close calls (finding 21). The app's models now have the names Helium, Neon and Carbon; the lightweight model behind Auto is still unnamed on the main models page.

- **Which versions the app's models are.** Google's app pages name only "Flash-Lite", "Flash", "Pro" and "Argon", with no version numbers. Searches: "Gemini app 3.5 Flash-Lite", "blog.google Gemini 3.8 Flash Gemini app", the September 2026 AI updates post. Only press (9to5Google, 9 October 2026, not used as a finding) reports the Auto model as "(3.5) Flash-Lite" and Flash as "(3.8) Flash". The API's Pro entry (gemini-3.1-pro-preview) has no description, so the app's "Pro" version is unknown.
- **Whether High overrides Auto** (finding 4). Not stated on any help page read.
- **Whether temporary chats ignore Saved info / "Instructions for Gemini" / past chats by name.** The help page says only "no personalized responses"; the Save info page (https://support.google.com/gemini/answer/16413516) doesn't mention temporary chats.
- **What happens at the usage limit on the no-plan tier.** Only the plan case (fallback to Flash-Lite) is stated.
- **Length and self-preference bias in Gemini judges.** Google's judge pages discuss position bias and randomness only. Searched "Vertex AI judge model bias position length self-preference", "deepmind.google autorater self-preference". Not found.
- **A Google technique for asking Gemini to critique writing.** Not found in the developer prompting page, the Gemini 3 guide or the Workspace guide.
- **Gemini's tendency to praise or criticize, for Flash-Lite/Flash.** Only the Gemini 3 (Pro) launch claim exists.
- **Anthropic on cross-vendor readers specifically.** Anthropic says "different model" but never says whether a model from another company is better or worse than another Claude model as a grader.
- **Pages that could not be read:** the "Define your evaluation metrics" and "Templates for model-based metrics" Cloud pages (docs.cloud.google.com returned navigation only; the devsite host returned an error), so Google's pairwise prompt templates were not checked. https://gemini.google/faq could not be fetched.

## Not first-party (optional)

- **Classic LLM-judge biases.** Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 Datasets and Benchmarks (https://arxiv.org/abs/2306.05685 , revised 24 December 2023), abstract: examines "position, verbosity, and self-enhancement biases", and finds strong judges (GPT-4) reach over 80% agreement with humans, about the human-human level. Not first-party (UC Berkeley and others); written for 2023 models; fills the gap on length and self-preference bias that Google's pages leave.
- **Authorship labels bias judges.** Chae et al., "Self- and Other-Labels Induce Bidirectional Bias in LLM Judges", listed as EMNLP Findings 2026 (https://arxiv.org/abs/2608.18091 , v3 16 October 2026), abstract: ten models judged sets of story requirements, not finished writing. Blind, they showed no self-preference, but labelling a set "self" or "other" raised or lowered its score whoever had really made it. Not first-party; affiliations not shown on the abstract page. Bears on whether a reader prompt hints at whose version is whose.

## Sources

- About Gemini models, Gemini Apps Help, https://support.google.com/gemini/answer/18648722 , live doc, read 31 October 2026.
- Changes to Gemini model access and limits, Gemini Apps Help, https://support.google.com/gemini/answer/17004136 , live doc, read 31 October 2026.
- Use Gemini Apps, Gemini Apps Help, https://support.google.com/gemini/answer/13275745 , live doc, read 31 October 2026.
- Save info and reference past chats in Gemini Apps, https://support.google.com/gemini/answer/16413516 , live doc, read 31 October 2026.
- Gemini adds Temporary Chats and new personalization features, https://blog.google/products/gemini/temporary-chats-privacy-controls/ , 13 August 2025, read 31 October 2026.
- Temporary chats and conversation deletion control for Gemini, Google Workspace Updates, https://workspaceupdates.googleblog.com/2026/06/temporary-chats-and-conversation-deletion-control-for-gemini.html , 16 June 2026, read 31 October 2026 (only says chats aren't saved to history; not used as a finding).
- Gemini models, https://ai.google.dev/gemini-api/docs/models , updated 2026-10-28, read 31 October 2026.
- Gemini thinking, https://ai.google.dev/gemini-api/docs/thinking , updated 2026-10-14, read 31 October 2026.
- New model (Gemini 4 Argon), https://ai.google.dev/gemini-api/docs/latest-model , updated 2026-10-27, read 31 October 2026.
- Gemini 3 developer guide, https://ai.google.dev/gemini-api/docs/gemini-3 , updated 2026-10-09, read 31 October 2026.
- Prompt design strategies, https://ai.google.dev/gemini-api/docs/prompting-strategies , updated 2026-10-13, read 31 October 2026.
- Writing effective prompts, Google Workspace, https://workspace.google.com/intl/en/resources/ai/writing-effective-prompts/ , undated, read 31 October 2026.
- Configure a judge model, Google Cloud docs, read at https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/configure-judge-model (canonical https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model ), date not visible, read 31 October 2026.
- Evaluate a judge model, Google Cloud docs, read at https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/evaluate-judge-model , date not visible, read 31 October 2026.
- Gen AI evaluation service overview, Google Cloud docs, read at https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/evaluation-overview , last updated 2025-08-27 on that copy, read 31 October 2026.
- Details for managed rubric-based metrics, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details , date not visible, read 31 October 2026.
- How to evaluate your gen AI at every stage, Google Cloud blog, https://cloud.google.com/blog/products/ai-machine-learning/how-to-evaluate-your-gen-ai-at-every-stage , 13 June 2025, read 31 October 2026.
- A new era of intelligence with Gemini 3, https://blog.google/products/gemini/gemini-3/ , 18 November 2025, read 31 October 2026.
- Gemini 4 Argon: our next era of frontier intelligence, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/ , 30 September 2026, read 31 October 2026.
- Gemini 4 Argon is now available in the Gemini app, https://blog.google/innovation-and-ai/products/gemini-app/gemini-4-argon-availability/ , 13 October 2026, read 31 October 2026.
- The latest AI news we announced in September 2026, https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-september-2026/ , 2 October 2026, read 31 October 2026.
- An overview of the Gemini app, https://gemini.google/overview/ , updated 25 July 2024, read 31 October 2026.
- Create strong empirical evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests , live doc, read 31 October 2026.
- Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents , 9 January 2026, read 31 October 2026.
- Measuring political bias in Claude, https://www.anthropic.com/research/political-even-handedness , 13 November 2025, read 31 October 2026.
- Best practices for Claude Code, https://code.claude.com/docs/en/best-practices , live doc, read 31 October 2026.
- Prompting Claude Opus 5.5, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 , live doc, read 31 October 2026.
- Prompting Claude Fable 5.1, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 , live doc, read 31 October 2026.
- Not first-party: https://arxiv.org/abs/2306.05685 and https://arxiv.org/abs/2608.18091 , read 31 October 2026.
