# Choosing a model across companies

How to compare AI vendors for a job: what a finished task costs, speed, privacy terms, routing and fallbacks, the cost of switching, and using several models together. Choosing among Claude models is in "Current models". What each public test measures is in "Benchmarks and leaderboards". How serving and caching work is in "Making models cheaper, smaller and faster". Licences and the open-model debate are in "Open models and the openness debate".

## In short

As of 2026-12-28. Claude, which keeps this library, is made by one of the vendors compared here. So the cross-vendor results below come from outside testers, and each finding says who measured it.

- **Do not choose by price per token.** In a study of eight models, the one with the lower list price cost more in 32% of comparisons (A1). It still happens: Grok 4.7's list price is a quarter of GPT-6.3 Astra's or less, yet on one index it cost more per task at the same named setting and scored far lower (A1, A5). Compare cost per task done right, count the failures, and look hardest at your most difficult tasks (A3, A4).
- **The setting can matter more than the vendor.** On the same index in late December, six model settings all scored 59 while costing from $1.44 to $18.22 a task, and four of the six were Claude (B1). The last few points cost most: Claude Opus 5.6 at its top setting cost over three times as much as one step down, for 3 more points (B2). So test two or three effort settings per vendor before deciding.
- **Who looks good now.** On that index Opus 5.6 gave the best score for the money at the top, and OpenAI's GPT-6.2 Sol in the middle (B1, B4). A small independent test also found Opus 5.6 cheaper than GPT-6.3 Astra at equal success, mostly because of three web tasks, though Astra passed more at the top setting (B3). Another index puts those two level on ability (`Benchmarks and leaderboards.md`, A1). Expect this to change within weeks.
- **Open models are cheap for proven, repeated work, not automatically cheap.** Uber, Pinterest and AT&T report large savings, though at Uber and AT&T open models were only part of the change (B5). On general ability per dollar, closed models led in December at nearly every score, and at every one above 40 (B4).
- **Check the host as well as the model.** In tests published in November, 24 of 103 hosted versions of six open models scored below a reference copy (C1). Time per task for one model ran from 2 to 61 minutes (C2). Avoid unofficial resellers, some of which appear to serve a different model (C3).
- **Read the data terms for the exact model and route.** The Anthropic, OpenAI, Google Cloud and xAI business terms we read all say they do not train on your content without permission. Most keep it for up to 30 days as standard. They differ on the exceptions and on who can get "zero retention" (D1 to D4). If your company has a no-storage arrangement, check before moving to Anthropic's strongest models, now including Opus 5.6: they need 30-day retention unless you qualify, and otherwise the request fails (D1).
- **Be sceptical of automatic routers.** In an October test, none of six commercial ones beat a random mix of two well-chosen models at the same cost (E3). GitHub reports good results from its own, against an easier yardstick (E4). Sending known kinds of work to a cheaper model you have tested is the safer form (B5). Do not switch models in the middle of a long chat, because the stored work is lost (E5).
- **Keep a tested backup from another company.** Over 90 days to mid-October, by their own status pages, OpenAI's and Anthropic's APIs were both in trouble for only 36 minutes (E7). Make sure the backup also catches rate limits (E8) and refusals, which can look like success (E9).
- **Switching is easy in code and harder in behaviour.** Prompts tuned for one model often do worse on another (F2). Fine-tuning, stored memory and vendor-specific tools tie you down most (F1, F4). Keep your own test set, and keep model names out of the code.
- **Several models at once is a special tool.** Panels helped on deep research in the seller's own test, but one good model gave more for the tokens spent in a small outside one (G2, G3). No vote or router can fix a question that every member gets wrong (G1).

## Where sources disagree

**Do routers save money?** Early papers and GitHub say yes, by half or more (E1, E4). Two benchmarks and an October study say most do no better than something simple (E2, E3). Part of it is the yardstick. GitHub compares with always using the strong model, which is easier to beat than a random mix of a strong and a cheap one. But RouteLLM did beat a random mix in 2024, with two models further apart. On two of its three tests that took training examples closer to the test. The cases differ too: GitHub's paper covers coding, and the October study single questions without tools. In live use GitHub's router cut the cost of a request by only 2.3% against the system it replaced (E4). Testing it against a random mix at equal cost would settle most of it.

**Are open models the cheaper choice?** Companies say so for work they have tested, and in Pinterest's case tuned a model for (B5). Nathan Lambert and the December index say not yet for general ability (B4). Both can be true. The test is your own task, with failures counted.

**Is switching nearly free?** Arvind Narayanan and Akash Kapur call the cost of switching models minimal today (F4). Drew Breunig says hand-tuned prompts tie you to one model, and a paper on moving prompts supports him (F2). In public code only 8% of forced moves changed vendor (F1), but that does not show whether cost, habit or satisfaction was the reason. Measured effort for the same app moved within and across vendors would settle it.

**Do panels of models beat one?** OpenRouter, which sells one, says yes on deep research (G2). A blogger's small test says not for the tokens used (G3). They measured different things: top score, and quality for the cost. Independent repeats on current models, with cost reported, would help.

**How often do vendors fail together?** Status pages show 36 minutes of API overlap between OpenAI and Anthropic in 90 days. News reports describe an overlap on 3 September that this count does not include (E7). OpenAI's trouble that day was reported in ChatGPT and Codex, which the count leaves out.

## Findings

### A. What a finished task costs

#### A1. A lower price per token often means a higher bill: it did in about a third of comparisons
- **Track:** status: current | by: Stanford, Berkeley and Microsoft researchers (Lingjiao Chen, Ion Stoica, Matei Zaharia, James Zou and others) | from: expert | published: 2026-03-25 | checked: 2026-12-28 | shelf: 365d | about: pricing, model-choice, reasoning, thinking, tokens
- **What it says:** Eight models that think before answering were run on 12 kinds of task. In 106 of 336 pairings (32%) the one with the lower list price cost more in total, by up to 28 times. The rate ran from 11% on one task set to 57% on another. Gemini 3 Flash was listed 80% below GPT-5.4 but cost 38% more over everything. The causes were how much each model thought and, for agents, how many steps it took. The study counted cost only, not whether answers were right. The pattern is still visible: on 28 December, at the setting both call xhigh, Grok 4.7 cost $16.07 a task on the Artificial Analysis index and scored 34. GPT-6.3 Astra, listed at four times the input price, cost $3.38 and scored 59.
- **Source:** The Price Reversal Phenomenon, https://arxiv.org/html/2603.23971v2, sections 3 to 5. Read in part. December figures: LLM API Providers Leaderboard, https://artificialanalysis.ai/leaderboards/providers.
- **Kind:** measured. Academic preprint; the December check is our reading of an independent company's table.
- **Current?** The eight models are overtaken, so the 32% is a dated number. The effect is not. `Making models cheaper, smaller and faster.md`, H7, covers the same paper.
- **Find on page:** "in 32% of model-pair comparisons"; "Grok 4.7 (xhigh)"

#### A2. The same model on the same question can cost nearly ten times more on one run than on another
- **Track:** status: current | by: Stanford, Berkeley and Microsoft researchers (Lingjiao Chen and others) | from: expert | published: 2026-03-25 | checked: 2026-12-28 | shelf: 365d | about: pricing, nondeterminism, reasoning, evals
- **What it says:** With model and prompt fixed, repeated runs differed by up to 9.7 times between the cheapest and the dearest. That is the worst case, not the usual gap. So a task's cost is a range, not a number, and one run per vendor can pick the wrong one. Run each task several times and compare the spread as well as the average.
- **Source:** The Price Reversal Phenomenon, https://arxiv.org/html/2603.23971v2, section 5. Read in part.
- **Kind:** measured. Preprint; tested on contest maths and command-line agent tasks. The advice is inference.
- **Current?** Nothing found against it.
- **Find on page:** "between the cheapest and most expensive run"

#### A3. The fair measure is the price of one correct answer: cost per try divided by the success rate
- **Track:** status: current | by: Stanford (Mehmet Hamza Erol, Batu El, James Zou and others) | from: expert | published: 2025-04-17 | checked: 2026-12-28 | shelf: 365d | about: pricing, model-choice, evals
- **What it says:** The authors call this "cost-of-pass". A model that costs 10 cents a try and succeeds half the time really costs 20 cents. A person's fee can go on the same scale. In 2024 and early 2025, small models did most to cut the cost of simple number problems, large ones of knowledge questions, and reasoning models of hard maths. Taking a vote over three or four answers did not pay for itself. The sum assumes each try is independent and that you can tell right from wrong.
- **Source:** Cost-of-Pass, https://arxiv.org/html/2504.13359v2, sections 2 and 3. Read in part. The 10-cent example is ours.
- **Kind:** measured. Academic paper on test questions.
- **Current?** The method stands. Which class of model wins each kind of task was not re-tested on 2026 models.
- **Find on page:** "the expected monetary cost of generating a correct solution"

#### A4. Anthropic's advice: judge vendors on your hardest tasks, and try a stronger model at a lower setting
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: pricing, model-choice, effort, evals, opus-5.5, sonnet-5.5
- **What it says:** The cheaper model's failures decide the bill: you pay for the failed try, the retry and the damage. So compare on the hardest tenth of your tasks, not the typical one. On one set of 20 research problems, two problems took 43% of the money. A dearer model can also be economical at low effort. On part of a coding test, Opus 5.5 at low effort, with token prices twice Sonnet 5.5's, cost about 7% more per solved task than Sonnet 5.5 at its default (high) effort, and solved about the same share.
- **Source:** Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence, "Compare models on cost per task". Relevant sections read.
- **Kind:** measured. Anthropic testing models it sells; it compares only Claude. Using the method across vendors is our step.
- **Current?** Live guide. It does not yet cover Opus 5.6 or Sonnet 5.6, released on 21 December.
- **Find on page:** "Price the tail of your workload, not the median"

#### A5. List prices on 28 December: OpenAI and Anthropic now charge the same at three price steps
- **Track:** status: current | by: OpenAI, Anthropic, Google, xAI and DeepSeek | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: pricing, frontier-lineup, gpt-6.3-astra, gpt-6.2-sol, gpt-6-luna, opus-5.6, fable-5.2, sonnet-5.6, haiku-5.5, gemini-4, grok-4.7, deepseek-v4.1
- **What it says:** Dollars per million tokens, input then output. (A token is a piece of a word.) **OpenAI:** GPT-6.3 Astra 8 and 40, GPT-6.2 Sol 2 and 10, GPT-6.1 Terra 1 and 5, GPT-6 Luna 0.10 and 0.50. **Anthropic:** Fable 5.2 8 and 40, Opus 5.6 4 and 20, Sonnet 5.6 2 and 10, Haiku 5.5 0.10 and 0.50. The OpenAI and Haiku prices are for shorter requests; long ones cost more (A6). **Google:** Gemini 4 Carbon 4 and 20 (double its promotional price, which ended on 30 November), Neon 3 and 15, Helium 1.50 and 7.50. **xAI:** Grok 4.7 2 and 6. **DeepSeek:** V4.1 Flash 0.15 and 0.60 off-peak. Gemini 3.7 and 3.8 Flash double on 1 January 2027, when an introductory price ends.
- **Source:** https://developers.openai.com/api/docs/pricing; https://platform.claude.com/docs/en/about-claude/pricing.md; https://cloud.google.com/vertex-ai/generative-ai/pricing; https://docs.x.ai/developers/models; https://api-docs.deepseek.com/quick_start/pricing. Price tables read.
- **Kind:** documented. Each vendor's own page.
- **Current?** Correct today and quick to change. Where list prices match, as with Astra and Fable 5.2 or Sol and Sonnet 5.6, the tokens used per task decide the difference (A1, B1).
- **Find on page:** "gpt-6.3-astra"; "Claude Opus 5.6"; "Gemini 4 Neon"; "$6.00 / 1M tokens"; "DeepSeek-V4.1-Flash-1214"

#### A6. The same price can buy different amounts: watch token counts, long inputs, peak hours and location fees
- **Track:** status: current | by: Anthropic, OpenAI and DeepSeek | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: pricing, tokens, long-context, haiku-5.5, gpt-6.3-astra, deepseek-v4.1, claude-lineup
- **What it says:** Vendors cut text into tokens differently. Claude 4.7 and later count about 30% more tokens for the same text than older Claude models did. OpenAI doubles the input price, and raises output by half, when a request passes 272,000 input tokens. Haiku 5.5 costs five times as much past 100,000, while the larger Claude models charge the same rate up to a million. DeepSeek charges double in weekday peak hours, set in UTC. Keeping processing in one region usually adds 10% (D7). Count your own text with each vendor's counter, or compare real bills.
- **Source:** https://platform.claude.com/docs/en/about-claude/pricing.md; https://developers.openai.com/api/docs/pricing; https://api-docs.deepseek.com/quick_start/pricing. Relevant sections read.
- **Kind:** documented. Each vendor on its own prices. The advice is inference.
- **Current?** On the live pages today.
- **Find on page:** "approximately 30% more tokens for the same text"; "Above 272,000 input tokens"; "Off-peak rates are half of the peak rates"

#### A7. On one large marketplace, reusing stored input cut the price people paid more than new cheaper models did
- **Track:** status: current | by: OpenRouter (Peter Walker) | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 365d | about: pricing, caching, open-weights, adoption
- **What it says:** The average price paid fell from $0.88 to $0.14 per million tokens between early January and late November, down 84%. Of those 84 points, 33 came from caching (paying much less for input the vendor has already processed), 28 from moving to open models, 16 from a mix heavier in input, and only 3 from newer, cheaper models. In November the typical host of open models served 91% of agent input from its cache, up from 55% in January. Ask each vendor what share of your own input will be cached.
- **Source:** State of AI 2026, https://openrouter.ai/state-of-ai/2026, "Why has price per token fallen?". Read in part.
- **Kind:** measured. A marketplace reporting its own traffic, which leans towards developers and is not the whole market. Price per token, not per task.
- **Current?** Covers December 2025 to November 2026. How the price of a fixed level of ability falls is in `Reasoning models and thinking time.md`, G2.
- **Find on page:** "prompt caching accounted for 33 percentage points of decline"

### B. What comparisons show now

#### B1. In late December, six model settings with the same score differed nearly 13-fold in cost per task
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: pricing, model-choice, effort, leaderboards, frontier-lineup, opus-5.6, sonnet-5.6, fable-5.2, gpt-6.3-astra, gemini-4
- **What it says:** All of these scored 59 on its Intelligence Index: Claude Opus 5.6 (low) at $1.44 and 4.5 minutes a task, Opus 5.6 (medium) at $1.62 and 4.9, GPT-6.3 Astra (xhigh) at $3.38 and 7.8, Claude Sonnet 5.6 (max) at $7.96 and 21.9, Gemini 4 Neon (xhigh) at $10.81 and 22.1, and Claude Fable 5.2 (xhigh) at $18.22 and 30.9. Four of the six are from one company, so the choice of model and setting mattered as much as the vendor. By our reading of the table, Opus 5.6 was the cheapest way to reach any score from 55 up, and OpenAI's GPT-6.2 Sol any score from 42 to 54 (for example 52 for $0.73, at xhigh). The cost is for each task tried, not each task solved, using live measurements of how much input is cached.
- **Source:** LLM API Providers Leaderboard, https://artificialanalysis.ai/leaderboards/providers, read in full; method, https://artificialanalysis.ai/methodology/intelligence-benchmarking, read in part.
- **Kind:** measured. An independent company on its own mix of nine tests, weighted equally between office work, coding, science and general. Scores are rounded. Opus 5.6 ran with some requests passed to an older Claude model, according to B3's author (see also E9).
- **Current?** A snapshot. Astra's top-setting cost was reported as $8.06 on 21 December (B3) and read $8.71 a week later. Another index has Opus 5.6 and Astra level (`Benchmarks and leaderboards.md`, A1).
- **Find on page:** "Claude Opus 5.6 (low)"; "GPT-6.3 Astra (xhigh)"

#### B2. The top setting is often poor value: for three leading models, one step down kept most of the score for less than half the price
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: effort, pricing, model-choice, opus-5.6, gpt-6.3-astra, gemini-4
- **What it says:** Claude Opus 5.6 scored 65 for $11.54 and 27.5 minutes a task at max, and 62 for $3.48 and 9.8 minutes at xhigh. GPT-6.3 Astra went from 61 for $8.71 to 59 for $3.38. Gemini 4 Neon went from 59 for $10.81 at its top setting to 57 for $4.36. The saving was smaller for Claude Fable 5.2 (62 for $32.67 to 59 for $18.22) and GPT-6.2 Sol (54 for $1.14 to 52 for $0.73). In a small outside test, asking for max also led both Opus and Astra to use up the tester's output limit on some tasks and return nothing (B3). So compare vendors along their whole range of settings, not top against top.
- **Source:** LLM API Providers Leaderboard, https://artificialanalysis.ai/leaderboards/providers. Rows for these models read.
- **Kind:** measured. An independent company's own test mix.
- **Current?** Live figures. On much longer research tasks a higher setting may earn its cost; this index does not settle that.
- **Find on page:** "Claude Opus 5.6 (xhigh)"

#### B3. A small independent test found Opus 5.6 did the same work as GPT-6.3 Astra for about half the money
- **Track:** status: current | by: Kingy AI (Curtis Pyke) | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 30d | about: pricing, model-choice, effort, opus-5.6, gpt-6.3-astra
- **What it says:** On 18 everyday tasks, two tries each at high effort, Opus fully passed 35 of 36 for $1.11 and Astra 33 of 36 for $3.74. Three web-page tasks made up 97% of the gap; without them the two cost nearly the same. On six of the tasks at max, Astra passed 10 of 12 and Opus 8 of 12. Both hit the tester's 30,000-token limit and returned nothing on a web page task, and Opus also did so on a writing task. Over all 96 tries each passed 43 of 48, and Opus cost 48% less.
- **Source:** GPT-6.3 Astra vs Claude Opus 5.6, https://kingy.ai/blog/astra-6-3-vs-opus-5-6/. Read in full.
- **Kind:** measured. A blog that publishes its prompts and results. Few runs, invented data, no tools, fixed output limits, and an AI graded the writing.
- **Current?** One week old. Six tasks at max are far too few to overturn B2's scores. Useful as a model of how to test, more than as a verdict.
- **Find on page:** "Three web tasks explain nearly the entire cost gap"

#### B4. Open models did not lead on general ability for the money in late 2026
- **Track:** status: current | by: Nathan Lambert (Trillium Labs, Interconnects) | from: expert | published: 2026-11-03 | checked: 2026-12-28 | shelf: 120d | about: open-weights, pricing, model-choice, gpt-6.2-sol, deepseek-v4.1
- **What it says:** Lambert says open models (ones you can download) are 3 to 9 months behind and "not competitive" yet on overall intelligence per dollar. He expects them to win elsewhere: making repeated, proven work very cheap, and giving companies a private model they own. The December index agrees on the first point. The best open model with a price, Kimi K3.1 Pro, scored 43 for $2.82 or more a task, while the closed GPT-6.2 Sol scored 48 for $0.47. The exception was around 40, where DeepSeek V4.1 Flash cost $0.40 from its cheapest (and slow) host, just under the nearest closed models. Lower down, from about 25 to 38, closed models were cheapest again.
- **Source:** How Open Models Win (slides), https://natolambert.com/slides/2026/fireworks/talk, read in full; LLM API Providers Leaderboard, https://artificialanalysis.ai/leaderboards/providers, comparison ours.
- **Kind:** opinion, from a researcher who works on open models, backed by an independent company's measurements.
- **Current?** This is about general tests. Tuned open models on narrow work are a different question (B5). For how far behind they are, see `Open models and the openness debate.md`, D1.
- **Find on page:** "Open models are not competitive on overall, general intelligence per dollar"; "GPT-6.2 Sol (medium)"

#### B5. Uber, Pinterest and AT&T reported large savings from sending tested kinds of work to cheaper models
- **Track:** status: current | by: The Pragmatic Engineer (Gergely Orosz) | from: outside | published: 2026-09-10 | checked: 2026-12-28 | shelf: 365d | about: pricing, open-weights, business, coding-agents, model-choice
- **What it says:** Uber cut the cost of an AI request by 34% and of a session by 52%. It did several things together: open models for some jobs, weekly tests on real work, cheaper helper agents, medium effort and caching. Pinterest said its open models, some tuned on its own data, cost under 8% as much per transaction as comparable closed ones. AT&T said some advanced tasks, such as coding, got up to 56% cheaper with 2% lower quality after it began using a router.
- **Source:** The Pulse: tech companies move to open AI models, https://blog.pragmaticengineer.com/the-pulse-tech-companies-move-to-open-ai-models/. Read in full. AT&T's figures come through The Information.
- **Kind:** reported. Companies on their own results, unaudited. The article's headline turns AT&T's "as much as 56%" on some tasks into its whole bill.
- **Current?** A record of mid-2026. Uber's and AT&T's savings are against their own earlier spending, and Pinterest's is for its own narrow uses, so they do not contradict B4.
- **Find on page:** "cost per AI request by 34%"; "less than 8% of the cost"

#### B6. "Speed" is several numbers; for models that think, compare time to the first word of the answer and time per task
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: inference, api, model-choice, reasoning
- **What it says:** A fast stream of words can follow a long silent think. The company therefore separates time to the first token, time to the first token of the answer (which includes thinking), writing speed and total time. It tests every 6 hours under load and averages 5 days. Its tests run from one US region, so results elsewhere may differ. A model's headline speed usually comes from its maker's own service. In December, GPT-6.3 Astra took 146 seconds to begin answering at max and under 3 at medium.
- **Source:** Performance benchmarking method, https://artificialanalysis.ai/methodology/performance-benchmarking, read in full; https://artificialanalysis.ai/leaderboards/providers for the example.
- **Kind:** documented. The company on its own method. The example is measured.
- **Current?** Current method (version 3.0, November 2026). Paid fast modes are in `Making models cheaper, smaller and faster.md`, A3 to A5.
- **Find on page:** "measures the wait for an answer the same way for reasoning and non-reasoning models"

### C. The same model is not the same service

#### C1. About a quarter of hosted open models scored below the original in November, with output limits and mishandled tool calls among the causes
- **Track:** status: current | by: Artificial Analysis | from: outside | published: 2026-11-09 | checked: 2026-12-28 | shelf: 120d | about: inference, open-weights, evals, model-choice, quantization, api
- **What it says:** Many companies sell access to the same open model. Of 103 such services for six models, 24 scored clearly below a careful copy run by the testers. It depends on the model: all 22 services for one DeepSeek model matched, while 10 of 26 for GLM-5.3 fell short, the worst at 67% of the original. Causes included cutting answers off, less thinking at the same setting, garbled tool calls and time limits. Rounding the model's numbers to 4 bits was usually not the problem: five of six 4-bit GLM-5.3 services held up. Ask a host about output limits and tool calls first.
- **Source:** Endpoint Accuracy Index v1.1, https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1. Read in full.
- **Kind:** measured. Independent company, three tests, October to November 2026. Of 45 services scored under both versions of the index, 10 changed category.
- **Current?** Hosts change often, so check the live page. Earlier evidence is in `Making models cheaper, smaller and faster.md`, F1 and F2.
- **Find on page:** "24 score statistically below our self-hosted reference"

#### C2. For one open model, hosts differed seven-fold in cost and more than twenty-fold in time per task
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: inference, pricing, open-weights, model-choice, glm-5.3
- **What it says:** Across 24 services for GLM-5.3-Flash, a task cost from $0.42 to $2.96 and took from 2.2 to 60.6 minutes. Failed requests ran from none to 6.5%. The maker's own service was among the slowest, at 36.7 minutes. The dearest was a premium fast version, but plain ones also ranged up to $2.52. Cheap and fast can go together: the cheapest took 3.9 minutes. So compare hosts after choosing a model.
- **Source:** LLM API Providers Leaderboard, https://artificialanalysis.ai/leaderboards/providers, GLM-5.3-Flash rows. Ranges are ours.
- **Kind:** measured. Independent company. The table shows one ability score per model, so it does not reveal a host that serves the model badly (C1).
- **Current?** Live figures that move daily.
- **Find on page:** "GLM-5.3-Flash (max)"

#### C3. Some resellers and gateways appear to serve a different model from the one advertised
- **Track:** status: current | by: Yage Zhang, Michael Backes, Yang Zhang and others; Guanjie Lin and others | from: expert | published: 2026-03-02 | checked: 2026-12-28 | shelf: 365d | about: security, model-choice, api, evals
- **What it says:** The first study found 17 "shadow APIs", unofficial services that claim to resell models such as GPT-5, used in 187 academic papers. It audited three. Results differed from the official service by up to 47%, and 46% of identity checks failed. The second tested 10 commercial gateways and found frequent problems, including silent swaps of model, bills that did not match posted prices, and uneven delays. An unusually low price for a closed model is a warning sign.
- **Source:** Real Money, Fake Models, https://arxiv.org/abs/2603.01919; Behavioral Consistency and Transparency Analysis on LLM API Gateways, https://arxiv.org/abs/2604.21083. Abstracts only.
- **Kind:** measured. Two papers accepted at conferences. The abstract of the second does not name the gateways, and the first covers a grey market, not the big clouds. The last sentence is inference.
- **Current?** Services come and go: 4 of the 17 had already closed.
- **Find on page:** "identity verification failures in 45.83%"; "silent model substitutions"

#### C4. A vendor can slip without noticing: Anthropic served worse answers for weeks in 2025 and its tests missed it
- **Track:** status: history | by: Anthropic (Sam McAllister) | from: anthropic | published: 2025-09-17 | checked: 2026-12-28 | shelf: never | about: api, evals, inference, model-choice
- **What it says:** Three faults degraded some Claude answers in August and early September 2025, with different effects on Anthropic's own service, Amazon and Google. In the worst hour one fault hit 16% of Sonnet 4 requests. Anthropic said its tests had not shown what users reported, partly because Claude often recovers from single mistakes. It said it never lowers quality because of demand. The lesson for a buyer is to keep a small test of your own running after you choose.
- **Source:** A postmortem of three recent issues, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues. Read apart from the technical middle.
- **Kind:** reported. Anthropic on its own faults. The lesson is inference.
- **Current?** A record; the faults were fixed.
- **Find on page:** "three infrastructure bugs intermittently degraded Claude"

### D. Privacy terms and location

#### D1. Anthropic's API deletes chats within 30 days as standard, and a no-storage deal does not automatically cover its strongest models
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: privacy, api, opus-5.6, fable-5.2, mythos-5.2
- **What it says:** Ordinary API prompts and answers are deleted within 30 days, though flagged ones can be kept up to 2 years. Kept data is not used for training without your express permission. Companies can agree "zero data retention" instead. The Fable and Mythos models, and now Opus 5.6, require 30-day retention on every platform that sells them, unless your organization qualifies for an exception. An older zero-retention deal does not automatically cover Opus 5.6. Standard API accounts already meet the rule and need do nothing. With storage switched off and no exception, the request returns an error, so a planned upgrade or backup can simply fail. On Amazon Bedrock and on Google's own Claude service, the kept data stays with the cloud company, whose terms apply.
- **Source:** API and data retention, https://platform.claude.com/docs/en/manage-claude/api-and-data-retention, "Model-specific data retention requirements"; Data retention practices for Covered Models, https://support.claude.com/en/articles/15425996; How long do you store my organization's data?, https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data. Relevant sections read.
- **Kind:** documented. Anthropic on its own terms. The first page also says chats are "not retained by default", which fits poorly with the 30-day deletion on the third; we follow the more specific one.
- **Current?** The policy began on 9 June 2026, and Opus 5.6 joined it on release. What zero retention leaves out is in `Building on the Claude Platform.md`, I9; the consumer apps are in `Privacy, data and safety.md`.
- **Find on page:** "A Claude API organization with standard data retention already meets"; "within 30 days of receipt or generation"

#### D2. OpenAI's API keeps logs up to 30 days, and approved customers can still get zero retention on frontier models
- **Track:** status: current | by: OpenAI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, openai, law, monitoring
- **What it says:** API content has not been used for training since March 2023 unless you opt in. Logs for spotting abuse are kept up to 30 days, or longer if law or safety requires. Zero retention needs approval, some features still store data, and OpenAI can withdraw it for a given customer and model after written notice. In August it announced a system that looks for misuse across related requests while content stays with the customer; rollout began in September. A promise to delete can also be overridden: a court made OpenAI keep data in 2025, until 26 September, but zero-retention customers were spared because nothing was stored.
- **Source:** Data controls, https://developers.openai.com/api/docs/guides/your-data, read in part; Offering Zero Data Retention for frontier models, https://openai.com/index/offering-zero-data-retention-for-frontier-models, read in full; https://openai.com/index/response-to-nyt-data-demands/, read in part.
- **Kind:** documented. OpenAI on its own terms and on a lawsuit it is party to.
- **Current?** On the live page today. The standard period is the same as Anthropic's. Both offer zero retention only to approved customers, but Anthropic restricts it further for its strongest models (D1).
- **Find on page:** "retained for up to 30 days, unless longer retention is required by law"; "continue offering ZDR as frontier models become more capable"

#### D3. On Google Cloud, retention depends on your contract and on which model you call
- **Track:** status: current | by: Google | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, google, gemini-4, opus-5.6
- **What it says:** Google Cloud says it will not train on your data without permission. For newer Gemini models, including Neon, Helium and Carbon, it may log prompts and answers for up to 30 days, stored inside the customer's own environment. Customers on standard online terms can also have flagged prompts read by staff; those with a negotiated master agreement are exempt by default. For other Gemini models, prompts flagged by automatic checks may be kept up to 90 days, again only for customers on the online terms. Search grounding stores queries for 3 days and Maps grounding for 30, and neither can be turned off. Some outside models sold there, such as Opus 5.6 and OpenAI's GPT-6 family, are logged for up to 30 days unless the model's maker approves an exemption.
- **Source:** Abuse monitoring, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/abuse-monitoring; Gemini platform and zero data retention, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/vertex-ai-zero-data-retention. Main sections read.
- **Kind:** documented. Google on its own terms.
- **Current?** The first page was updated on 23 December 2026. Google's separate developer service, AI Studio, has other terms, which we could not open.
- **Find on page:** "the customer's environment for up to 30 days"; "won't use your data to train or fine-tune any AI/ML models"

#### D4. xAI lets a team turn on zero retention itself; otherwise requests are kept 30 days
- **Track:** status: current | by: xAI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, xai, grok-4.7
- **What it says:** xAI (its documents now call the company SpaceXSI) says it never trains on API content without explicit permission. By default it keeps requests and answers for 30 days to look into abuse, then deletes them. A team administrator can switch on zero retention where it is available, and it then covers all the team's keys. Stored files, batch jobs and server-side chat history stop working.
- **Source:** Security FAQ, https://docs.x.ai/developers/faq/security. Relevant sections read.
- **Kind:** documented. The company on its own terms; no outside check found.
- **Current?** On the live page today.
- **Find on page:** "never trains on your API inputs or outputs without your explicit permission"

#### D5. DeepSeek's own apps may train on what you type and store it in China; the same model elsewhere follows that host's terms
- **Track:** status: current | by: DeepSeek | from: expert | published: 2026-02-10 | checked: 2026-12-28 | shelf: 120d | about: privacy, deepseek, chinese-labs, china
- **What it says:** The privacy policy for its apps and websites says personal data is used to train and improve its technology, with a right to opt out, and is stored in the People's Republic of China. It does not cover people using products that other developers build on DeepSeek's service; those developers must supply their own policy. Because the weights can be downloaded, another company can run the model under its own terms and in its own location.
- **Source:** DeepSeek Privacy Policy, https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html. Read in part.
- **Kind:** documented. The company's own policy. The last sentence is inference.
- **Current?** The version found today. We did not find a clear statement on training in the part of its developer terms we read. US limits on DeepSeek are in `Open models and the openness debate.md`, G3.
- **Find on page:** "train and improve our"

#### D6. A router's "zero retention" switch can still allow hosts that keep data for abuse checks
- **Track:** status: current | by: OpenRouter | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, api, google, search
- **What it says:** OpenRouter's setting has two strengths. The strict one uses only hosts classed as not routinely storing anything. The looser one also allows hosts that may keep prompts to look for abuse, and it is the default for ordinary self-serve accounts; enterprise accounts start on strict. Neither covers add-ons such as web search, and input held briefly in memory for caching does not count as kept. Suspected child abuse material may be kept in any case. Since 18 October 2026, Google's cloud versions of its models may keep flagged prompts up to 90 days, so they fail the strict setting. Anthropic's own service is removed too, though Claude through Amazon or Google can remain. If you tell OpenRouter that you have your own zero-retention deal, it takes your word for it.
- **Source:** Zero Data Retention, https://openrouter.ai/docs/guides/features/zdr. Read in part.
- **Kind:** documented. The company on its own product.
- **Current?** On the live page today. Google's own page (D3) gives 30 days for its newer models, so check which limit applies to yours.
- **Find on page:** "does not apply to plugins and tools you choose to enable"

#### D7. Keeping data in one region usually costs 10% more, and not every vendor offers Europe directly
- **Track:** status: current | by: OpenAI, Anthropic, Google and xAI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, pricing, eu, api
- **What it says:** OpenAI offers processing in the US and the EU for eligible customers, at 10% extra on models released since March 2026. In Australia, India and Japan it does so only for its small GPT-6 Luna model. Anthropic's own API can fix processing to the US, at 1.1 times the price, but its only regional choice is the US. xAI has a US address at 10% extra. Google charges about 10% more for non-global processing of Gemini 4. For Claude in Europe, look at the big clouds instead.
- **Source:** https://developers.openai.com/api/docs/guides/data-residency; https://platform.claude.com/docs/en/manage-claude/data-residency; https://docs.x.ai/developers/regions; https://cloud.google.com/vertex-ai/generative-ai/pricing. Relevant sections read.
- **Kind:** documented. Each vendor on its own service.
- **Current?** On the live pages today. Whether this satisfies a particular law is a question for a lawyer. Claude detail: `Building on the Claude Platform.md`, I3.
- **Find on page:** "Data residency endpoints are charged a 10% uplift"; "is the only available workspace geo"; "costs 10% more than on the global endpoint"

### E. Routing and backups

#### E1. Two classic ways to save: try the cheap model first and check, or guess in advance which model is needed
- **Track:** status: partly | by: Stanford (Lingjiao Chen, Matei Zaharia, James Zou); UC Berkeley and others (Isaac Ong, Ion Stoica and others) | from: expert | published: 2023-05-09 | checked: 2026-12-28 | shelf: 365d | about: model-choice, pricing | see: E2
- **What it says:** In a cascade, a cheap model answers, a checker scores the answer, and doubtful ones go to a stronger model. FrugalGPT saved 50% to 98% this way on 2023 question sets at matching quality. It needs a checker that spots bad answers, and examples like your own traffic. In routing, a small program picks one model from the question alone. RouteLLM learned this from people's votes. It reported over 2 times savings with little quality lost, and beat choosing at random, though some versions did not until they were given examples closer to the test. A cascade can pay twice; a router can guess wrong.
- **Source:** FrugalGPT, https://arxiv.org/html/2305.05176; RouteLLM, https://arxiv.org/html/2406.18665. Both read in part.
- **Kind:** measured. Academic, on test questions.
- **Current?** Both ideas are in use. The savings belong to 2023 and 2024 prices, and later tests of routers are cooler (E2, E3). A version with one model, starting at low effort and retrying higher, is in `Reasoning models and thinking time.md`, E2.
- **Find on page:** "range from 50% to 98%"; "achieving over 2x cost savings on popular benchmarks"

#### E2. Two large benchmarks found many routers no better than a simple rule
- **Track:** status: current | by: Martian and university researchers (RouterBench); Shanghai AI Laboratory and Northwestern Polytechnical University (Hao Li and others) | from: expert | published: 2024-03-18 | checked: 2026-12-28 | shelf: 365d | about: model-choice, evals, benchmarks, pricing
- **What it says:** The simple rule in RouterBench is to send a chosen share of questions to a strong model by chance and the rest to a cheap one. Neither kind of trained router clearly beat that overall, though both did on one set of document-search questions. Cascades did better in a simulation, when the checker was accurate enough, and got worse quickly when it erred more than about 20% of the time. LLMRouterBench (2026) compared 10 methods on over 400,000 cases and 33 models. Models did have different strengths, but several recent routers, commercial ones included, did not reliably beat a simple baseline. Choosing the pool well helped more than enlarging it.
- **Source:** RouterBench, https://arxiv.org/html/2403.12031, read in part; LLMRouterBench, https://arxiv.org/abs/2601.07206, abstract only.
- **Kind:** measured. Two research papers. RouterBench was co-written by a company that sells routing.
- **Current?** The 2026 study repeats the 2024 caution.
- **Find on page:** "none of the routing algorithms significantly outperform the baseline Zero router"; "fail to reliably outperform a simple baseline"

#### E3. In an October test, none of six commercial routers beat a random mix of two good models at the same cost
- **Track:** status: disputed | by: Fastino Labs (Sam Wang and others) | from: expert | published: 2026-10-02 | checked: 2026-12-28 | shelf: 120d | about: model-choice, pricing, google, gemini-3.7, opus-5 | see: E4
- **What it says:** The test covered six routers in 14 settings, including OpenRouter's, Microsoft Azure's and Not Diamond's. Each was compared with choosing at random between Gemini 3.7 Flash and Claude Opus 5. None did better, and some were more than 10 points worse. Not every router had access to those two models. Against a random mix of models available when each was last updated, five of the settings were level and the rest were still worse. They often failed to send the hardest questions to the stronger model. Even perfect knowledge of difficulty made a third model worth at most 1 point. One reason: the cheap model was only 1.6 points behind, for 96% less. Before paying for a router, test it against a random mix of your two best candidates.
- **Source:** Dynamic LLM Routers are Often Misguided, https://arxiv.org/html/2610.02762. Read in part (results, method, limits).
- **Kind:** measured. A preprint from a model company that built its own router for comparison, which gained little too. 800 single questions, no tools or long chats.
- **Current?** Routers were tested on 25 and 26 August 2026 and change often. Gemini 3.7 Flash doubles in price on 1 January 2027 (A5).
- **Find on page:** "none of them outperforms a router that randomly selects between two well-chosen models"

#### E4. GitHub says its Copilot router matched a strong model on a coding test for about half the cost, but live savings over its old router were small
- **Track:** status: disputed | by: GitHub and Microsoft (HyDRA) | from: expert | published: 2026-05 | checked: 2026-12-28 | shelf: 120d | about: model-choice, coding-agents, pricing, sonnet-4.6, microsoft | see: E3
- **What it says:** HyDRA scores each request on reasoning, coding, debugging and tool use, then picks the cheapest model that is strong enough. On 500 coding tasks with five models, it matched always using Claude Sonnet 4.6 at 54% less cost. A cheaper setting saved 72.5% and lost 3.2 points. On a smaller shared pool, no router won throughout. It runs in Copilot's automatic mode. In a two-week live trial with close to a million users on each side, cost per request fell only 2.3% against GitHub's previous router, with fewer errors and slightly faster answers.
- **Source:** HyDRA, https://arxiv.org/abs/2605.17106, abstract, with parts of the full text at https://arxiv.org/html/2605.17106.
- **Kind:** measured. The maker testing its own product. The yardstick is always using the strong model, not a random mix, and we found no comparison with a random mix in the parts we read.
- **Current?** The models are older, but the router is in use. Coding agents are a different case from the single questions in E3, so both results may hold.
- **Find on page:** "iso-quality matches Sonnet at 54.1% cost savings"

#### E5. Switching models in the middle of a chat throws away stored work, which can cost more than it saves
- **Track:** status: current | by: Microsoft (Liu, Qiu, Bianchini and others); GitHub | from: expert | published: 2026-07-30 | checked: 2026-12-28 | shelf: 365d | about: caching, model-choice, coding-agents, pricing, microsoft
- **What it says:** Vendors charge much less for input they have already processed, but one model cannot use another's stored work. Across 819 million Copilot conversations, about 90% of input was reused within one turn, 52% when a new turn began and only 6% after a change of model. GitHub's router therefore chooses only at the start of a chat, or just after a long chat has been condensed, when there is little to lose. Do the same: change model between tasks, not within them.
- **Source:** Agentic Coding in the Wild, https://arxiv.org/abs/2608.00101, abstract, with section 4.4 of https://arxiv.org/html/2608.00101; Getting more from each token, https://github.blog/ai-and-ml/github-copilot/getting-more-from-each-token-how-copilot-improves-context-handling-and-model-routing/, read in full.
- **Kind:** measured. Microsoft on its own traffic, June and July 2026.
- **Current?** Holds for any vendor with this kind of caching. How big the loss is depends on prices (`Making models cheaper, smaller and faster.md`, C2).
- **Find on page:** "to 6% after model switches"; "Switching models mid-conversation breaks that cache"

#### E6. Choosing a host is a separate step, and a gateway can do it for you
- **Track:** status: current | by: OpenRouter | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: api, model-choice, pricing, caching, inference
- **What it says:** For each model, OpenRouter weighs the hosts' real price after caching, speed, reliability and whether tool calls come back well formed. Failed requests go to another host, and a chat stays with one host while its stored input is fresh. You can fix, exclude or filter hosts, for example by how far the model was rounded or whether data is stored. A separate list names backup models, tried in order if the first is down, at its rate limit or refuses on moderation grounds. You pay the price of the model that answered. Which host answered can change, so fix one when results must be repeatable.
- **Source:** Provider routing, https://openrouter.ai/docs/guides/routing/provider-selection; Model fallbacks, https://openrouter.ai/docs/guides/routing/model-fallbacks. Both read in part.
- **Kind:** documented. The company on its own product. The last sentence is inference.
- **Current?** Live pages. This is host choice with rules you can see, not the automatic model choice that did poorly in E3.
- **Find on page:** "while its prompt cache is warm"; "rate-limited, or refuse to reply due to content moderation"

#### E7. OpenAI's and Anthropic's APIs were rarely in trouble at the same moment: 36 minutes in 90 days
- **Track:** status: current | by: DevToolLab | from: outside | published: 2026-10-12 | checked: 2026-12-28 | shelf: 120d | about: api, model-choice, openai, limits
- **What it says:** From 14 July to 11 October 2026, OpenAI reported API problems for 72.7 hours in total and Anthropic for 76.5. Anthropic's were more frequent and shorter (median 51 minutes against 124). They overlapped for 36 minutes, never on the same kind of request. One Anthropic outage hit every Claude model for 2.5 hours, so a backup from the same company would have failed too. Counts reflect how openly each vendor reports, so do not rank reliability by them. On 3 September, OpenAI, Anthropic and xAI had overlapping trouble, with no shared cause shown.
- **Source:** LLM API Outages in 2026, https://devtoollab.com/blog/llm-api-outages, read in full; https://circleid.com/posts/chatgpt-claude-and-grok-suffer-overlapping-service-outages, read in full.
- **Kind:** measured. A tools company reading vendors' own status pages, with its data published. It counts only API problems the vendors declared.
- **Current?** One 90-day window. The September overlap is missing from its count, apparently because OpenAI's part was in ChatGPT and Codex. A government order can also remove a model: Fable 5 was offline for 18 days in June (`Claude model history.md`).
- **Find on page:** "incidents overlapped for 36 minutes in total"; "overlapping service disruptions on September 3"

#### E8. Running into rate limits was a leading cause of failed calls in early 2026
- **Track:** status: partly | by: Datadog | from: outside | published: 2026-04-21 | checked: 2026-12-28 | shelf: 365d | about: limits, api, agents, model-choice | see: E7
- **What it says:** A rate limit is a cap on how much you may send in a given time. In February 2026, 5% of the AI calls Datadog saw failed, and 60% of those failures were rate limits. In March, 2% failed, almost a third of them for that reason. So ask each vendor what limit you will actually get, and let the backup take over on rate limits as well as outages.
- **Source:** State of AI Engineering, https://www.datadoghq.com/state-of-ai-engineering/, fact 6. That section read.
- **Kind:** measured. A monitoring company on its own customers' traffic. The advice is inference.
- **Current?** Two months of early 2026, with a big swing between them. No newer figure found.
- **Find on page:** "rate limit errors are the most common LLM call failure"

#### E9. What a model refuses is part of the choice, and a refusal can look like success
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: model-choice, api, opus-5.6, sonnet-5.6, cyber, bio
- **What it says:** Opus 5.6 and Sonnet 5.6 screen requests about biology, cybersecurity, cryptography and some related advanced mathematics, and Opus 5.6 also blocks research on pretraining language models. In most cases the request goes to an older, less capable Claude model and the user is told. Anthropic says the screens are deliberately strict for now and may block useful work. On the API this hand-off must be switched on; without it, a refusal arrives as a normal, successful reply, so backups that react only to errors miss it. If your work is near these subjects, test real requests on each vendor before choosing.
- **Source:** Claude Opus 5.6 announcement, https://www.anthropic.com/news/claude-opus-5-6, "Safeguards"; Refusals and fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback. Those parts read.
- **Kind:** documented. Anthropic on its own models. The advice is inference; we found no fair cross-vendor count of wrong refusals.
- **Current?** One week old; Anthropic says it expects to loosen the screens. More in `Building on the Claude Platform.md`, C20, and `Current models.md`, J8.
- **Find on page:** "redirect a potentially harmful query to a less capable model"; "error handlers and automatic retries don"

### F. The cost of switching

#### F1. Most public projects replaced a retired model only after its shutdown date, and few changed vendor
- **Track:** status: current | by: Myongji University (Hyungjin Lukas Kim) | from: expert | published: 2026-09-25 | checked: 2026-12-28 | shelf: 365d | about: api, model-choice, openai, google, fine-tuning
- **What it says:** The author studied public code changes tied to models retired by OpenAI, Anthropic and Google in 2024 to 2026. An estimated 82% came after the shutdown date, though in many of those cases nothing was reported broken. Of the changes that named a new model, 8% moved to another vendor and 16% added a second. The model's name was written into the code in 94%. Simple apps needed about 6 changed lines, agents 63, document-search apps 155 and fine-tuned ones nearly 700. Shorter notice went with later moves: 89% were late for Anthropic, which promises at least 60 days, against 66% for OpenAI and 64% for Google. OpenAI now promises at least 6 months for its general models.
- **Source:** When the Model Retires, https://arxiv.org/html/2609.31288, read in part; OpenAI deprecations, https://developers.openai.com/api/docs/deprecations, policy section read.
- **Kind:** measured. Single-author preprint. It sees only public projects whose notes name the old model. The link with notice length is a correlation.
- **Current?** Recent. Lines of code leave out re-testing and prompt changes (F2).
- **Find on page:** "only 8% of migrations switch provider"; "Generally available models: At least 6 months"

#### F2. A prompt tuned for one model often does clearly worse on another
- **Track:** status: disputed | by: Yaxuan Wang, Yujia Bao and others (PromptBridge); Drew Breunig | from: expert | published: 2025-12-01 | checked: 2026-12-28 | shelf: 365d | about: prompting, model-choice, evals | see: F4
- **What it says:** The paper found that reusing a prompt written for one model on another often gives much worse results than a prompt tuned for the new one. Breunig calls the build-up of small fixes "prompt debt". Each fix suits one model's habits, so teams stay on old models and miss better or cheaper ones. His cure is to define good behaviour with tests, then let software search for the prompt. Two lessons follow: tune the prompt for each vendor before comparing them, and count that work as part of the cost of moving.
- **Source:** PromptBridge, https://arxiv.org/abs/2512.01420, abstract only; The Problem is Prompt Debt, https://www.dbreunig.com/2026/06/22/the-problem-is-prompt-debt.html, read in full.
- **Kind:** measured, by authors offering a remedy, and opinion, from an independent practitioner. The two lessons are inference.
- **Current?** We found no test of how well the newest models cope with old prompts.
- **Find on page:** "often yields substantially worse performance"; "prompt debt ties you to a single model"

#### F3. OpenAI-style code can call Claude after a few changes, but judging Claude that way can mislead
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, model-choice, caching, effort
- **What it says:** Changing the address, key and model name is enough to point OpenAI's toolkit at Claude. Anthropic says this is mainly for testing, not for long-term use. Through it, the effort setting is ignored, prompt caching is unavailable, strict tool formats are not enforced, and most other unsupported settings are dropped with no error. So a quick comparison can understate quality and overstate cost. Check any vendor's "compatible" address for the same gaps before trusting a result.
- **Source:** OpenAI SDK compatibility, https://platform.claude.com/docs/en/api/openai-sdk.md, limitations. Read in part.
- **Kind:** documented. Anthropic on its own product. The last two sentences are inference.
- **Current?** On the live page today.
- **Find on page:** "primarily intended to test and compare model capabilities"

#### F4. Narayanan and Kapur: changing models is nearly free today, so labs are building lock-in around them
- **Track:** status: disputed | by: Princeton (Arvind Narayanan) and Akash Kapur | from: expert | published: 2026-07-09 | checked: 2026-12-28 | shelf: 365d | about: model-choice, business, economy, memory | see: F2
- **What it says:** They argue that models are largely alike, that switching costs are minimal, and that competition will push prices towards cost. So they expect labs to earn their money higher up: stored memory and history, uploaded documents, custom skills, test sets, workflows, long contracts, even attachment to a model's personality. These stay behind when you leave. To stay free, keep documents, tests and instructions in formats you own.
- **Source:** Up the Stack, https://www.normaltech.ai/p/up-the-stack-how-ais-escape-from. Main sections read.
- **Kind:** opinion. Academic essay. The last sentence is inference.
- **Current?** Partly a forecast. "Minimal" fits swapping the API call better than re-tuning a finished product (F2).
- **Find on page:** "Switching costs are minimal"

#### F5. Large companies add AI platforms far more often than they cut them, and rank quality and security above cost
- **Track:** status: current | by: Morning Consult | from: outside | published: 2026-08-03 | checked: 2026-12-28 | shelf: 365d | about: adoption, business, model-choice
- **What it says:** In July 2026, 44% of people deciding on AI at US firms with 5,000 or more staff said their firm had added a platform in the past year, and 5% had cut the number. About a quarter ran one main platform. Still, 36% said they might replace a main platform within a year. Quality of output mattered most (78% called it very important), then security (75%). Total cost ranked eighth of 12.
- **Source:** The State of Enterprise AI, https://morningconsult.com/articles/state-of-enterprise-ai. Read in full.
- **Kind:** measured. A survey of 500 people at such firms, with a margin of about 4 points. It covers workplace tools such as Copilot, not only developer APIs.
- **Current?** Five months old. It records what people said, not what they later did.
- **Find on page:** "44% of the largest companies added at least one new platform"

### G. Using several models together

#### G1. Picking or voting among models cannot fix the questions they all get wrong
- **Track:** status: current | by: Josef Chen (KAIKAKU) | from: expert | published: 2026-06-25 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, model-choice, evals
- **What it says:** Any router, vote or cascade hands back one member's answer, so it cannot beat the share of questions that at least one member gets right. Across 67 models from 21 makers, all failed together on 5.2% of 330 maths questions, more than twice what their one-to-one overlap predicted. On tasks with checkable answers, combining rarely beat the best single model without a strong clue about which to trust. Models that fail on different questions help; more of the same do not. The limit does not cover methods that write a new answer from several (G2).
- **Source:** When Does Combining Language Models Help?, https://arxiv.org/html/2606.27288. Read in part.
- **Kind:** measured. Single-author preprint, not repeated by others.
- **Current?** Recent. Why different companies' models share mistakes is in `Many agents working together.md`, A3.
- **Find on page:** "combining models rarely beats the single best model without a strong query-level routing signal"

#### G2. OpenRouter reports that a panel of models plus a writer beat any single model on deep research
- **Track:** status: disputed | by: OpenRouter (Brian Thomas) | from: outside | published: 2026-06-12 | checked: 2026-12-28 | shelf: 120d | about: multi-agent, model-choice, evals, search | see: G3
- **What it says:** Several models researched each of 100 questions, and Claude Opus 4.8 merged their reports. Fable 5 with GPT-5.5 scored 69.0%, against 65.3% for Fable 5 alone. A panel of three cheap models scored 64.7% for about half of Fable 5's cost. Opus 4.8 paired with itself rose from 58.8% to 65.5%, so much of the gain came from the second look and the merging, not from mixing companies. OpenRouter says it is not a drop-in replacement for coding models.
- **Source:** Surpassing Frontier Performance with Fusion, https://openrouter.ai/blog/announcements/fusion-beats-frontier/. Read in full.
- **Kind:** measured. The seller testing its own product on one benchmark, graded by an AI. Results with Fable 5 cover 93 questions, because its filters blocked 7.
- **Current?** The models are overtaken, and we found no independent repeat.
- **Find on page:** "fused together scored 69.0%"

#### G3. A small outside test found one good model gave more quality for the tokens spent than panels
- **Track:** status: disputed | by: Interesting Engineering ++ (independent blog) | from: outside | published: 2026-07-06 | checked: 2026-12-28 | shelf: 120d | about: multi-agent, model-choice, pricing, sonnet-4.6 | see: G2
- **What it says:** In 55 runs over 11 tasks, one call to Claude Sonnet 4.6 gave the most quality per unit of cost on every type of task. OpenRouter's panel, although built from stronger models, used 8.8 times as many tokens. Among the four multi-model designs tested, that panel did best on creative writing, where its stronger models may be the reason, but it still lost to the single model on value. Panels may still suit work where quality matters far more than cost.
- **Source:** The Fusion Fallacy, https://interestingengineering.substack.com/p/the-fusion-fallacy. Design, results and discussion read.
- **Kind:** measured. One author, one run per case, invented tasks, partly graded by AI. Cost was counted in tokens, not money. The author was testing a multi-model design of his own, which also lost. The last sentence is inference.
- **Current?** Older models, and a product that changes.
- **Find on page:** "won on Sigma across every task type"

#### G4. Pairing a cheap model with a strong adviser paid off in April but barely on newer Claude models
- **Track:** status: partly | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: multi-agent, subagents, pricing, model-choice, opus-5.5, sonnet-5.5, fable-5.1 | see: A4
- **What it says:** In April, Sonnet with an Opus adviser scored 2.7 points higher than Sonnet alone on a coding test and cost 11.9% less per task, though the lone Sonnet ran with thinking on and the pair with it off. In the current guide, Opus 5.5 with a Fable 5.1 adviser gained 1.7 points, at the edge of chance, for about 2.1 times the cost. That is about what a higher effort setting would have bought. Two other sets of pairings hardly ever asked the adviser and gained nothing. Splitting very large jobs among cheaper helpers did pay: about a third less for a similar score. Anthropic's rule is to tune one model first, and to add a second only if the pair beats every setting of the first.
- **Source:** Optimizing for cost and intelligence, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence, multimodel sections; The advisor strategy, https://claude.com/blog/the-advisor-strategy. Both read in part.
- **Kind:** measured. Anthropic on its own models and features. The two tests used different models and tasks, so they show that results change, not by how much.
- **Current?** The April result belongs to 4.6 models. The rule should carry over to pairs from different companies, but that was not tested. More in `Subagents.md`.
- **Find on page:** "for about 2.1 times the cost"; "reducing cost per agentic task by 11.9%"

## Not covered

- **Google's developer service (AI Studio).** Its terms refuse automated reading, so D3 covers Google Cloud only.
- **DeepSeek's developer terms on training.** Read only in part, and nothing clear found (D5).
- **Subscriptions against paying per use.** We found personal accounts but no careful measurement. What Claude plans include is in "Current models" and "The Claude app - surfaces, models and settings".
- **Wrong refusals by vendor.** No fair cross-vendor count found (E9).
- **Uptime since October, and at xAI and Mistral.** Their status pages blocked the study in E7.
- **Which chat app to use day to day.** Ethan Mollick's guides cover this; we could not open the latest one we traced (July 2026).
- **Meta, Mistral, Amazon and Microsoft terms and prices**, beyond single examples.
- **Independent tests of the 21 December Claude models** beyond B1 to B3. They were a week old when this was written.
