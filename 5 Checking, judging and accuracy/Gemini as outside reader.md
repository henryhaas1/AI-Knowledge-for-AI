# Gemini as an outside reader

What Google's own public pages say about the Gemini app's models, thinking levels and temporary chats, how Google says to prompt Gemini and use it as a judge (autorater), and what Anthropic says about grading with a different model. It is useful whenever Gemini gives a second opinion on something Claude made.

Researched 31 October 2026 by a Claude research helper, then checked the same day by a separate Claude with fresh context, which re-opened the cited pages; its fixes are in the text.

Note on quotes: pages were read through a fetch tool that returns the page via a summarizing model. Quotes below are ones the tool marked as exact, but apostrophes (straight or curly) and small wording should be checked on the page before filing. Some cloud.google.com pages could not be read whole on docs.cloud.google.com (the fetch returned only the navigation menu, and direct download was blocked by the proxy); for those I read the same page on Google's own documentation host `cloud-dot-devsite-v2-prod.appspot.com`, which serves the same Google Cloud docs. That is marked where used.

## Findings

### A. The Gemini app: models, Auto, thinking levels

### 1. The app offers four models plus Auto; Auto mostly answers with Flash-Lite
- **What it says:** The Gemini app's models are Flash-Lite, Flash, Pro and Argon. With Auto on, Gemini picks a model and a thinking level for each prompt: most prompts go to Flash-Lite, and prompts that need more reasoning "may" go to Flash or Pro. With Auto off, everything uses Flash-Lite. Prompts are "automatically routed to the most efficient model and thinking level".
- **Source:** About Gemini models, Gemini Apps Help, https://support.google.com/gemini/answer/18648722 , sections "Overview of Gemini models" and "Auto model selection". Live doc, undated ("subject to change without notice"), read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Reflects the October 2026 app lineup (Argon is listed, which launched 30 September 2026). No newer page found.

### 2. Auto is only offered on the no-plan tier
- **What it says:** The page's plan table gives "No Google AI plan" the choice of Auto or Flash-Lite (no Flash, Pro or Argon in chat). Google AI Plus gets Flash-Lite, Flash and Pro; Google AI Pro and Ultra get all four including Argon. All plans get Low, Medium and High thinking levels. Locked models show a lock icon. A second help page says the same for October 2026 and that Auto became the default for users without a plan from 9 October 2026; it is unclear there whether Plus includes Pro.
- **Source:** About Gemini models (as above), section "Model availability"; and Changes to Gemini model access and limits, https://support.google.com/gemini/answer/17004136 , section "Model availability". Both live docs, undated, read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Current as of the 9 October 2026 change. Google says availability can change without notice.

### 3. What "High" means in the app, and the default
- **What it says:** Low gives fast, concise answers for straightforward queries and is the default if you don't pick a level. Medium balances speed and depth. High carefully reasons through complex, multi-step prompts. Higher models and higher levels use more of your usage. A model and level you pick manually stay in use for the rest of that conversation.
- **Source:** About Gemini models, https://support.google.com/gemini/answer/18648722 , sections "Thinking levels" and "Manually switch models". Live doc, read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc, undated. The page does not say when thinking levels were introduced or what they replaced.

### 4. Google does not say whether a chosen High level overrides Auto's own choice
- **What it says:** The page says Auto routes each prompt to the most efficient model and thinking level, and separately that a manually chosen model and level are kept for the conversation. It never says how the two combine: whether picking High while Auto is on forces High, or whether Auto can still choose a lower level or Flash-Lite.
- **Source:** About Gemini models, https://support.google.com/gemini/answer/18648722 , sections "Auto model selection" and "Manually switch models". Read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc.

### 5. The app can show which model wrote a response
- **What it says:** Under a response, More, then "See response details", shows the model used. The page gives mobile-app and web-app steps, both written for an Android phone or tablet; it gives no desktop-browser steps, so that the same menu exists in a desktop browser is an inference.
- **Source:** About Gemini models, https://support.google.com/gemini/answer/18648722 , section "View which model generated a response". Read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc.

### 6. Usage limits fall back to Flash-Lite
- **What it says:** Limits are compute-based, refresh every 5 hours up to a weekly limit, and depend on prompt complexity and chat length (Changes page). Higher thinking levels require more of your usage (About Gemini models); the Pro model and other premium features reach the limit faster (Changes page). On a Google AI plan, reaching the limit continues the chat with Flash-Lite (About Gemini models). The pages do not say what happens on the no-plan tier at the limit.
- **Source:** Changes to Gemini model access and limits, https://support.google.com/gemini/answer/17004136 , section "Previous changes: Usage limits"; About Gemini models, https://support.google.com/gemini/answer/18648722 , section "Thinking levels" (the Flash-Lite fallback and higher-levels-use-more sentences). Read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Limits changed 17 May 2026 (over 18) and 24 July 2026 (under 18), per the page.

### 7. The newest API models and their thinking levels
- **What it says:** Google's model list (updated 28 October 2026) names Gemini 4 Argon as its flagship reasoning model; Gemini 3.8 Flash as its "most intelligent Flash model"; 3.5 Flash-Lite as the "fastest, most cost-effective 3.5 model". The thinking page (updated 14 October 2026) says Argon and 3.8 Flash support low, medium and high (default medium) and 3.5 Flash-Lite supports minimal to high (default minimal). The newest models ignore temperature, top_p and top_k (Argon page, "Migration checklist"; and the prompting-strategies page, https://ai.google.dev/gemini-api/docs/prompting-strategies , for Gemini 4 and Gemini 3.6+). Google's own app pages do not say which of these versions the app's "Flash-Lite", "Flash" and "Pro" are.
- **Source:** Gemini models, https://ai.google.dev/gemini-api/docs/models (last updated 2026-10-28 UTC), model tables; Gemini thinking, https://ai.google.dev/gemini-api/docs/thinking (last updated 2026-10-14 UTC), section "Controlling thinking"; New model (Gemini 4 Argon), https://ai.google.dev/gemini-api/docs/latest-model (last updated 2026-10-27 UTC), sections "Understanding thinking levels" and "Migration checklist".
- **Kind:** Google docs (developer).
- **Current?** Yes, all updated in October 2026. Gemini 4 Argon announced 30 September 2026 (blog.google, "Gemini 4 Argon: our next era of frontier intelligence"); in the app from 13 October 2026 for AI Pro and Ultra only ("Gemini 4 Argon is now available in the Gemini app").

### 8. Google's own guidance on when to use high thinking
- **What it says:** Use minimal or low thinking for fact retrieval or classification; default thinking for comparing concepts or creative reasoning; and maximum thinking for hard tasks: "Use maximum thinking for advanced coding, math, or multi-step planning". The Argon page adds: test your task at all three levels and pick the lowest that meets your quality bar.
- **Source:** Gemini thinking, https://ai.google.dev/gemini-api/docs/thinking , section "Best practices" (last updated 2026-10-14 UTC); New model, https://ai.google.dev/gemini-api/docs/latest-model , section "Understanding thinking levels" (2026-10-27 UTC).
- **Kind:** Google docs (developer).
- **Current?** Current (October 2026). Written for the API, not the app.

### B. Temporary chats

### 9. Temporary chats leave history and personalization out
- **What it says:** A temporary chat won't appear in Gemini Apps Activity or recent chats, and once you leave it you can't get back to it. In a temporary chat you can't use Gems, can't use Connected Apps that need Keep Activity, don't get personalized responses, can't save info for future personalization, and can't give feedback. Personal Google Accounts only. Start on the web with "Temporary chat" next to "New chat". Exact words: "won’t appear in your Gemini Apps Activity or your recent chats".
- **Source:** Use Gemini Apps, https://support.google.com/gemini/answer/13275745 , section "Start a temporary chat" (subsection "What you can't do with a temporary chat"). Live doc, undated, read 31 October 2026.
- **Kind:** Google docs (help centre).
- **Current?** Live doc; no newer change found.

### 10. Temporary chats are not used for training and are kept up to 72 hours
- **What it says:** Google's launch post says temporary chats don't appear in recent chats or Gemini Apps Activity, are kept for up to 72 hours to respond and handle feedback, and "won't be used to personalize your Gemini experience or train Google's AI models".
- **Source:** Gemini adds Temporary Chats and new personalization features, https://blog.google/products/gemini/temporary-chats-privacy-controls/ , section "Have quick, one-off chats with Temporary Chat". Published 13 August 2025 (Michael Siliski).
- **Kind:** Google docs (blog.google).
- **Current?** Written at the 2025 launch, before the October 2026 model changes. The current help page (finding 9) agrees on history and personalization but doesn't repeat the 72 hours or training points; nothing newer contradicts them.

### C. How Google says to prompt current Gemini models

### 11. Short, direct prompts; current models may overthink elaborate prompts
- **What it says:** Gemini 3 works best with short, clear, direct instructions and may over-analyze elaborate prompt techniques built for older models. It is terse by default; ask explicitly for detail or a chattier style. With long inputs (documents), put the data first and the question or instructions at the end, starting the question with a phrase that points back to the material: "place your specific instructions or questions at the end of the prompt".
- **Source:** Gemini 3 developer guide, https://ai.google.dev/gemini-api/docs/gemini-3 , section "Prompting best practices". Last updated 2026-10-09 UTC.
- **Kind:** Google docs (developer).
- **Current?** Written for Gemini 3; updated October 2026. No separate Gemini 4 prompting guide found (the Argon page has no prompting section).

### 12. Structure, examples, roles and format
- **What it says:** Use XML-style tags or Markdown headings to separate role, constraints, context and task, one format consistently. Put role, behavioural constraints and output format at the start or in the system instruction; state goals directly, avoid persuasive language, define ambiguous terms. For long context, context first and question last, with a short bridging phrase that points back to the material. State the output format directly (table, list, paragraphs). Google recommends few-shot examples in nearly every prompt ("We recommend to always include few-shot examples in your prompts."), varied, identically formatted, and not too many, since the model can overfit to them. Reordering content can change answers; test orders. Prompting is iterative.
- **Source:** Prompt design strategies, https://ai.google.dev/gemini-api/docs/prompting-strategies , sections on clear and specific instructions, few-shot examples, adding context, and the Gemini 3 section. Last updated 2026-10-13 UTC.
- **Kind:** Google docs (developer).
- **Current?** Updated October 2026; most examples were written on Gemini 2.5, with Gemini 3 additions and Gemini 4 parameter notes.

### 13. Google's prompt guidance has no specific advice on asking for critique
- **What it says:** Neither the developer prompting page nor Google's Workspace prompting guide gives a technique for asking Gemini to critique a text. The developer page's closest items are a "Validate" step in its Gemini 3 template and outcome-checking in its agent template. The Workspace guide frames prompts as persona, task, context and format, in natural sentences, and says to review outputs before using them.
- **Source:** Prompt design strategies (as above); Writing effective prompts, https://workspace.google.com/intl/en/resources/ai/writing-effective-prompts/ , sections "How to write effective prompts" and "How to use this prompt guide". Workspace page undated, no model stated, read 31 October 2026.
- **Kind:** Google docs.
- **Current?** Developer page current; Workspace guide undated and generic.

### D. Gemini as an evaluator (Google Cloud's evaluation service)

### 14. Judges are random; Google samples them several times
- **What it says:** Google's judge-model page says the judge can give different answers on the same input: "The judge model can exhibit randomness in its responses during an evaluation." Its fix is multi-sampling: call the judge several times per item and aggregate; the count can be 1 to 32, default 4, chosen to balance randomness and latency.
- **Source:** Configure a judge model, Google Cloud docs, section "Multi-sampling". Read on Google's docs host https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/configure-judge-model (the canonical https://cloud.google.com/vertex-ai/generative-ai/docs/models/configure-judge-model redirects to https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model , which returned only navigation). Date not visible; read 31 October 2026.
- **Kind:** Google docs (Cloud).
- **Current?** Undated in what was read; the service is current (the canonical page is live under "Gemini Enterprise Agent Platform").

### 15. Swap the order in pairwise comparisons to counter position bias
- **What it says:** In pairwise evaluation the judge may favour the baseline or the candidate depending on position. Google's fix is "response flipping": swap the two responses for half of the judge calls. The same page says the judge weights system instructions more than the prompt, and that you can tune a Gemini judge on your own rated data for specialised domains.
- **Source:** Configure a judge model (as above), sections "Response flipping", "System instructions" and "Tuned judge model".
- **Kind:** Google docs (Cloud).
- **Current?** As above.

### 16. Google recommends per-item pass/fail rubrics over overall scores
- **What it says:** The evaluation service's recommended method is "adaptive rubrics": for each prompt it first writes a set of pass/fail tests a good answer should meet, then judges the answer against each with a verdict and a reason, and reports the pass rate. Google calls this "the recommended method for most evaluation use cases", and says rubrics replace subjective overall ratings with specific results you can diagnose. Static rubrics (one fixed set for everything) are the alternative. Quality for non-English inputs may be lower.
- **Source:** Gen AI evaluation service overview, Google Cloud docs, sections "Evaluations with adaptive rubrics" and "Rubrics evaluation example". Read on https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/evaluation-overview ; last updated 2025-08-27 UTC on that copy.
- **Kind:** Google docs (Cloud).
- **Current?** The copy read is dated August 2025, written for Gemini 2.5-era judges; the October 2026 metric-details page (finding 17) still describes adaptive rubrics as current.

### 17. Google's own managed judges use a Flash model and several calls
- **What it says:** The latest versions of most managed rubric metrics use Gemini 3.5 Flash as the judge (some agent metrics also use Gemini 3.1 Pro to write rubrics). "General quality" and "Text quality" (fluency, coherence, grammar) each make 6 calls to Gemini 3.5 Flash and score the answer as its pass rate against the generated rubrics. This client does not support pairwise metrics.
- **Source:** Details for managed rubric-based metrics, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details , sections "General quality" and "Text quality" (read from the article part of the page). Date not visible; read 31 October 2026.
- **Kind:** Google docs (Cloud).
- **Current?** Current (names Gemini 3.5 Flash as the latest judge).

### 18. Check the judge against human ratings
- **What it says:** Google's page on evaluating a judge model says to build a set of human-rated examples and compare the judge's verdicts with them (balanced accuracy, F1, confusion matrix); its last step is calibrating the metric against human preferences. Customising the judge's prompt is covered on a separate page, not this one. A Google Cloud blog post adds that LLM judges raise valid questions about limitations, robustness and bias, and that the core problem is trust: "The fundamental challenge is building trust in its results."
- **Source:** Evaluate a judge model, https://cloud-dot-devsite-v2-prod.appspot.com/vertex-ai/generative-ai/docs/models/evaluate-judge-model , sections "Prepare the dataset" and "Evaluate the model-based metric" (date not visible); How to evaluate your gen AI at every stage, https://cloud.google.com/blog/products/ai-machine-learning/how-to-evaluate-your-gen-ai-at-every-stage (13 June 2025, Irina Sigler and Ivan Nardini).
- **Kind:** Google docs (Cloud) and Google Cloud blog.
- **Current?** The judge-evaluation page's default judge is a Gemini 1.5 Pro configuration, so it predates the current models. Blog is from June 2025 (Gemini 2.5 era); nothing newer contradicts either.

### E. Gemini's tendencies and consistency

### 19. Google claims less flattery from Gemini 3 onward
- **What it says:** Google's Gemini 3 launch says its responses are "trading cliché and flattery for genuine insight", telling you what you need to hear, not just what you want to hear, and reports reduced sycophancy in its safety section. This is Google's own claim without published detail on this page. The Gemini 4 Argon announcement mentions writing quality but says nothing about sycophancy.
- **Source:** A new era of intelligence with Gemini 3, https://blog.google/products/gemini/gemini-3/ , section "State-of-the-art reasoning with unprecedented depth and nuance", and the safety section. Published 18 November 2025 (Pichai, Hassabis, Kavukcuoglu). Gemini 4 Argon: our next era of frontier intelligence, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/ , 30 September 2026.
- **Kind:** Google docs (blog.google).
- **Current?** Written for Gemini 3 Pro; nothing newer found on Flash-Lite or Flash specifically, which Auto mostly uses.

### 20. Google says answers to the same prompt vary
- **What it says:** Google's overview of the Gemini app says an LLM's answer to the same prompt "will not necessarily be the same every time", that responses can be inaccurate yet confident, and that they can reflect training-data biases. It doesn't discuss agreeing with users.
- **Source:** An overview of the Gemini app, https://gemini.google/overview/ , sections "How Gemini works" and "Known limitations". Editor's note says last updated 25 July 2024; "living document".
- **Kind:** Google docs (Google's own product site; not on the domain list given, but Google's own page).
- **Current?** Dated July 2024 (pre-Gemini 3); finding 14 (Cloud docs) says the same about judges, so the point still holds.

### F. Anthropic on grading with a different model

### 21. Anthropic: grade with a different model than the one that wrote the output (re-confirmed)
- **What it says:** The eval-building page's code examples still carry the comment that it is generally best practice to "evaluate with a different model from the one used to generate" the output. Its tips: detailed rubrics with exact pass/fail conditions, constrained outputs (correct/incorrect or 1 to 5), and a grader with thinking on for complex judgment; test reliability before scaling. Examples now use `claude-opus-5-5`.
- **Source:** Create strong empirical evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests , sections "Grade your evaluations" and "Tips for LLM-based grading". Live doc, undated, read 31 October 2026.
- **Kind:** Anthropic docs.
- **Current?** Current: code examples use Opus 5.5. Those examples use `claude-opus-5-5` for both generating and grading, so they don't follow their own comment. The page does not say whether "different model" means another vendor; its examples use Claude models.

### 22. Anthropic's own cross-model check found high but imperfect agreement
- **What it says:** In its political even-handedness study, Anthropic graded with Claude Sonnet 4.5 ("Claude Sonnet 4.5 scored the model results in our main analysis.") and checked it against two other graders: Claude Opus 4.1, and OpenAI's GPT-5 on a subsample of prompts (the Opus 4.1 comparison is not described as a subsample). On the even-handedness measure, per-item agreement with Sonnet was 94% (Opus 4.1) and 92% (GPT-5). Score correlations with Sonnet were above 0.99 (Opus) and 0.86 (GPT-5) for even-handedness; 0.89 and 0.76 for opposing perspectives; 0.91 and 0.82 for refusals. The post does not test whether a grader favours its own model's outputs.
- **Source:** Measuring political bias in Claude, https://www.anthropic.com/research/political-even-handedness , section "Tests using other models as graders". Published 13 November 2025 (figure corrected 24 November 2025).
- **Kind:** Anthropic research post.
- **Current?** Written for Claude 4.x models; no newer Anthropic cross-vendor grading study found.

### 23. Anthropic: model graders need calibration, a way out, and one judge per dimension
- **What it says:** Model-based graders are non-deterministic and need calibration against expert humans; "Model grading often takes careful iteration to validate accuracy." Let the judge answer "Unknown" when it lacks information. Use clear rubrics and grade each dimension with its own isolated judge rather than one judge scoring everything. Read transcripts and grades to confirm graders work. The post does not discuss using a different model as grader.
- **Source:** Demystifying evals for AI agents, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents , Step 5 and Step 6 and the model-based graders section. Published 9 January 2026; page modified 18 October 2026.
- **Kind:** Anthropic engineering post.
- **Current?** Written for Claude 4.x-era agents; nothing newer contradicts it. The Opus 5.5 and Fable 5.1 prompting pages say nothing on graders (checked 31 October 2026).

## Changes since the 30 October notes

- **Confirmed:** "evaluate with a different model" (develop-tests page) is still on the live page, now with Opus 5.5 examples (finding 21). The best-practices lines on a fresh reviewer, a second session, and "A reviewer that's asked to find problems will always find *something*." are still present (code.claude.com/docs/en/best-practices, sections "Review against your spec" and the table of things to stop doing).
- **Adds:** The 30 October notes had nothing on Google. New: Auto mostly answers with Flash-Lite (finding 1); Google doesn't say whether a chosen High overrides Auto (finding 4); "See response details" shows the model used (finding 5); Google's own judge guidance uses multi-sampling (default 4) and order-flipping (findings 14, 15), and per-item rubrics (16, 17).
- **Updates:** The 30 October notes quote the Fable 5 page ("Separate, fresh-context verifier subagents tend to outperform self-critique"). The newer Fable 5.1 prompting page does not repeat or discuss verifier subagents or cross-model review (checked 31 October 2026); nothing contradicts the Fable 5 line, but it now comes from the older model's page.
- **Opus 5.5 page:** mentions only a separate, smaller model checking whether a task is finished (section on unattended agentic runs), not grading quality.

## Where sources disagree

- **How much thinking for comparisons and creative work.** Google's thinking page puts "comparing concepts or creative reasoning" at default thinking and reserves maximum thinking for coding, math and multi-step planning (finding 8). The app's help page describes High as for "complex, multi-step prompts" (finding 3). Anthropic's develop-tests page says a grader with thinking on does better at complex judgment (finding 21). None tests critique of writing directly.
- **Prompt length and examples.** Google's Gemini 3 guide says keep prompts short and direct, since elaborate techniques may be overthought (finding 11); the same site's prompting page recommends few-shot examples in nearly every prompt (finding 12). Both are Google; they pull in different directions for a long fixed reader prompt.

## What first-party sources don't cover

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
- **Authorship labels bias judges.** Chae et al., "Self- and Other-Labels Induce Bidirectional Bias in LLM Judges", listed as EMNLP Findings 2026 (https://arxiv.org/abs/2608.18091 , v3 16 October 2026), abstract: in blind evaluation judges showed no self-preference, but telling a judge which text is "self" or "other" raised or lowered scores. Not first-party; affiliations not shown on the abstract page. Bears on whether a reader prompt hints at whose version is whose.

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
