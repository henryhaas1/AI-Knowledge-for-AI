# Making models cheaper, smaller and faster

How a finished model is run for less money, in less memory or at higher speed: batching, caching, guessing ahead, storing numbers in fewer bits, training small models from big ones, and running AI on your own laptop or phone. Designs that save by changing the model itself (mixture of experts, looped layers, linear attention) are in "New architectures and continual learning". Copying a rival's model is in "Chinese AI labs"; prices across vendors in "Choosing a model across companies"; how to use Claude's cache and batch tools in "Building on the Claude Platform"; the chips in "AI chips and the supply chain".

## In short

As of 2026-12-28.

- **What it has achieved.** The price of reaching a fixed score on a benchmark has fallen about 5 to 10 times a year; a newer estimate that counts thinking says about 13. The first study puts about 3 times a year down to better methods, judging from open models and allowing for cheaper hardware. Over the same period, running the newest models got 3 to 18 times dearer each year, because they are bigger and think longer (A1). Yesterday's ability gets cheap; the bill need not.
- **Most of the tricks attack one problem: memory.** To write each token, a chip must read the whole active model from memory. Serving many people at once shares that cost (A2). That is why fast answers cost more: on one test setup, making each user's output 10 times faster cut the chip's total output about 30 times (A3). Claude's fast mode sells this trade: up to 2.5 times the speed for twice the price (A4). The one outside measurement found, on an older model, saw it slip to about 1.75 times (A5).
- **Caching saves the most when a long beginning is reused.** Claude charges 2.5% to 10% of the normal input price to re-read cached text, depending on the model (C1). Keep the start of a request unchanged. The well-known advice that handing an easy question to Haiku mid-conversation costs more than letting Opus answer no longer holds at today's prices for conversations up to 100,000 tokens. Above that it can still hold (C2).
- **Guessing ahead speeds up writing without changing what the model would say, but headline numbers come from quiet servers.** On a production engine, older methods gave about 2 to 2.5 times at best with one user, and less under load (D2). Newer ones check fewer guesses when the server is busy. DeepSeek reports 60 to 85% faster output per user on live traffic than its previous method, and two open-source teams saw the same pattern (D4).
- **8 bits is usually safe, 4 bits often is, 3 bits often is not.** Recent checks of 8-bit and 4-bit models found no clear loss, but they were small (E3, E4). At 3 bits, five small reasoning models all got worse, and the smallest also wrote far more (E5). The same pattern holds for the model's working memory: in Red Hat's tests 8 bits was the best default, 4 bits cost 1 to 4 points on most tests, and 3 bits up to about 20 on hard ones for a 30-billion-parameter model and about 8 for a much larger one (E6). That contradicts Google's claim of 3 bits with no loss (E7).
- **"The same model" is not the same everywhere.** With the same weights and the same requested settings, the choice of serving software moved one small model's test score by 16.6 points, mostly because one program added defaults of its own (F1). Test the exact service you will use, on your own work, and test again after it changes.
- **Copying a big model into a small one works, within limits.** It carries over reasoning well when the base model is good (G2), and Anthropic says big labs do it routinely to make their cheaper models (G4). When both models start from the same base, it can also carry over traits nobody can see in the data (G5).
- **Laptop models are useful, and falling further behind.** The best open model that fits a 48 GB MacBook Pro trails the frontier by about 11 months on average since 2024, but the fitted gap had grown to about 16 months by December 2026 (H1). They are closest on coding agents and science reasoning, and about 28 months behind on recalling facts (H2). So give a local model the facts it needs. In December 2026 Muse Glimmer 1.5 scored highest among open models under 40 billion parameters, and Qwen4 35B-A3B, in second place, wrote several times faster (I6). With 16 GB of memory, start with Gemma 4 12B (I5).
- **To run one yourself, check the memory first, then the settings.** Count about one GB per billion parameters at 8 bits, or half that at 4, plus a few GB (I1) and more for long chats (I2). Some new models break the rule by leaving parts on the SSD (I3). Then set the context length, which often starts too short (I10), and lower the thinking level if answers crawl (I11). Local servers ask for no password by default, so keep them off open networks (I13, I14). Claude Code can run on a local model, but Anthropic does not support that (I15), and it needs about 64,000 tokens of context (I16).
- **What to do.** Compare cost per finished task, not price per token: in 32% of pairs tested in early 2026, the reasoning model with the lower list price cost more in total (H7). Use small models for narrow, repeated jobs and large ones for complex work (H5, H6). In one developer's small trials, having Claude hand coding to a local model cost more Claude per success than letting Claude do it (I19). Look again at speed and cost figures for a new open model after a few weeks: better software has multiplied output on the same chips several times over, though mature setups can barely move (B5).

## Where sources disagree

**Does a 3-bit working memory lose accuracy?** Google says its TurboQuant method keeps full accuracy at 3 bits (E7). Red Hat's engineers, testing models of 30 to over 200 billion parameters on long and hard tasks, found drops at 3 bits of up to about 20 points on a 30-billion-parameter model and about 8 on the largest. Every TurboQuant setting also wrote more slowly (E6). AMD's engineers default to 4 bits, but would go lower on models that use full attention in only some layers (E6). The tests differ: Google used Gemma and Mistral models and standard long-context tests, and Red Hat says most earlier results came from small models and short contexts. The evidence from outside Google favours 4 bits or more for most models. The open question is whether an improved 3-bit method would pass Red Hat's tests.

**Who should get credit for it?** The authors of the earlier RaBitQ method say TurboQuant compared itself unfairly and mostly does worse (E8). Google's post came out a month before that paper and claims better results than RaBitQ in search. No published reply was found. On working memory at about 3.5 bits, even the critics found the two comparable. A re-run by a neutral group would settle it.

**Does guessing ahead help on a busy server?** A Berkeley group says it always helps, by less and less (D2). A Microsoft-linked group found it slower than no guessing once more than 32 requests ran together (D2). They used different models, tasks and chips, and the second group was promoting its own method. Berkeley's own test of wide guess-trees also showed losses under load. The makers of newer methods say that adjusting to the load keeps a benefit even with 256 requests at once (D4). An outside test of those methods with hundreds of users at once would settle it.

**Are laptop models nearly as good as the frontier?** Simon Willison said one felt almost competitive, about his drawing test only (H1). Epoch's index says the gap is widening, though the trend for small models rests on few record-setters (H1). Both can be true: the gap is at least five to seven months on some tasks and over two years on others (H2).

**Should small models do most of an agent's work?** Nvidia researchers say yes (H5). Anthropic gives its small model narrow jobs and keeps complex coding for larger ones (H6). A cheap model can also cost more in total if it thinks longer (H7). In one developer's small trials with older local models, delegating coding cost more Claude per success than direct work (I19). Published cost per finished task for whole agents, with and without small models, would settle it. Nvidia and Anthropic both sell into this market.

**Is Ollama open to the network when first installed?** Cyera, the security company that found a serious hole in it, says it listens on every network connection by default (I14). Ollama's own FAQ says it answers only the computer it runs on, at 127.0.0.1. Different ways of installing it may explain this, but neither page says so. Check the OLLAMA_HOST setting on your own machine.

**Is it cheaper to run a model yourself?** In one company's study Claude was cheaper per token because nearly all its input came from cache, yet shared servers were cheaper once everything was counted, and reserved ones dearer (I20). For transcription, a hosted copy costs cents an hour (I7). Neither covers a personal computer. How many hours the hardware is busy decides most of it.

## Findings

### A. What it achieves, and why running a model costs what it does

#### A1. The price of a fixed level of performance fell about 5 to 10 times a year, while running the newest models got 3 to 18 times dearer
- **Track:** status: current | by: MIT (Hans Gundlach, Jayson Lynch, Matthias Mertens, Neil Thompson) | from: expert | published: 2025-11-28 | checked: 2026-12-28 | shelf: 365d | about: pricing, inference, benchmarks, economy
- **What it says:** The authors gathered past and present prices of running benchmarks. For knowledge, reasoning, maths and software engineering, the price of reaching a given score fell 5 to 10 times a year. Looking only at open models and allowing for cheaper hardware, they estimate that better methods alone gave about 3 times a year. The price of running frontier models rose 3 to 18 times a year, because models are bigger and reason longer.
- **Source:** The Price of Progress: Price Performance and the Future of AI, https://arxiv.org/abs/2511.23455 (revised March 2026). Abstract only.
- **Kind:** measured, from prices charged, not from providers' true costs. Preprint. The 3 times figure is an estimate.
- **Current?** The data predate the price cuts of late 2026. A later Epoch AI estimate, which counts the cost of thinking, finds a faster fall, about 47% a quarter or 13 times a year: "Reasoning models and thinking time", G2.
- **Find on page:** "price for a given level of benchmark performance has decreased"

#### A2. Writing each token means reading the whole active model from memory, so serving many people at once is what makes it affordable
- **Track:** status: current | by: MatX (Reiner Pope), on the Dwarkesh Podcast; Kipply | from: expert | published: 2026-04-29 | checked: 2026-12-28 | shelf: never | about: inference, chips, mixture-of-experts
- **What it says:** With few requests, a chip spends most of its time fetching the model's weights (its stored numbers), not calculating. That fetch costs the same for one request or hundreds, so grouping requests into a batch spreads it. Pope works out that unbatched serving can be up to a thousand times more expensive. Past a certain size, calculating and reading each request's own stored state take over, and the cost per token stops falling. So a "slow mode" with waits of minutes would save little more. A 2022 derivation by the engineer Kipply reaches the same shape, with a break-even at about 208 for one older Nvidia chip.
- **Source:** Reiner Pope: The math behind how LLMs are trained and served, https://www.dwarkesh.com/p/reiner-pope, first section. And Transformer Inference Arithmetic, https://kipp.ly/transformer-inference-arithmetic/, sections on the cache and batch sizes.
- **Kind:** documented. Two worked calculations from hardware figures, not measurements of any lab. Pope runs a chip company, and the host has invested in it.
- **Current?** The reasoning does not depend on a model generation. The break-even number changes with chip and model.
- **Find on page:** "can be a thousand times worse than if you do batch", "we get a distinct ratio here of 208"

#### A3. Faster output for each user costs far more than in proportion
- **Track:** status: current | by: SemiAnalysis (Bryan Shan and others) | from: outside | published: 2026-08-10 | checked: 2026-12-28 | shelf: 365d | about: inference, chips, nvidia, pricing
- **What it says:** In one setup, raising each user's speed from about 25 to 260 tokens a second cut each chip's total output from about 5,900 to 200 tokens a second: 10 times faster, about 30 times less work done. In another, an open DeepSeek model cost about $0.56 per million output tokens at 50 tokens a second per user and about $4 at 125. Special software pushes the limit but pays the same price: TileRT reached about 500 tokens a second with short prompts, and 340 with longer ones, on one eight-chip server that handled only one request at a time.
- **Source:** Ultra-High Interactivity on NVIDIA GPUs?, https://newsletter.semianalysis.com/p/ultra-high-interactivity-on-nvidia, opening and trade-off sections; part is paid. And InferenceX v2 (February 2026), https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs, fast mode section.
- **Kind:** measured, on specific setups, by an industry research firm. It worked with TileRT's makers on that test.
- **Current?** The trade-off is general. The exact numbers are snapshots from 2026.
- **Find on page:** "roughly a 30× reduction in aggregate throughput", "a 2.5× speed increase for a ~7× price increase"

#### A4. Claude's fast mode sells the same model at up to 2.5 times the writing speed for twice the price
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: inference, pricing, api, fable-5.2, opus-5.6, opus-5.5
- **What it says:** Anthropic says fast mode runs the same model in a faster setup. It speeds up writing, not the wait for the first token. Fable 5.2 costs $16 and $80 per million input and output tokens in this mode, and Opus 5.6 and 5.5 cost $8 and $40. Each is double the standard price. Fast mode is offered for Opus 5.6 only through Google Cloud so far, and in the version Google runs itself, Google sets the price. It cannot be combined with batch processing, and changing speed mid-conversation loses the cache.
- **Source:** Fast mode, https://platform.claude.com/docs/en/build-with-claude/fast-mode.md, opening, availability and pricing. Those sections read. Standard prices from the prompt caching page (C1).
- **Kind:** documented. The speed is a ceiling set by the seller ("up to").
- **Current?** Live page read today. On Opus 4.6 the premium was 6 times (A5).
- **Find on page:** "Speed benefits apply to output tokens per second"

#### A5. One outside check found Claude's fast mode slipping below its promised speed on an older model
- **Track:** status: history | by: SemiAnalysis | from: outside | published: 2026-05-13 | checked: 2026-12-28 | shelf: never | about: inference, pricing, opus-4.6
- **What it says:** With data gathered through OpenRouter, the firm put standard Opus 4.6 at about 40 tokens a second. Fast mode had delivered over 100 but had fallen to about 70, or 1.75 times standard, while still costing 6 times as much. The firm was a heavy user: it said 80% of its own AI spending in April went on that mode.
- **Source:** Cerebras: Faster Tokens Please, https://newsletter.semianalysis.com/p/cerebras-faster-tokens-please. Passages on fast mode read; part of the article is paid.
- **Kind:** measured, by a research firm that gives little detail on method.
- **Current?** An older model and price; Opus 4.6 no longer has a fast mode. No outside measurement for today's models was found, so time it yourself before paying.
- **Find on page:** "it recently degraded to ~70 tps"

### B. Serving many people at once

#### B1. Modern servers swap requests in and out after every token, so short answers no longer wait for long ones
- **Track:** status: current | by: Seoul National University and FriendliAI (Gyeong-In Yu and others) | from: expert | published: 2022-07-11 | checked: 2026-12-28 | shelf: never | about: inference
- **What it says:** Older servers formed a group of requests and waited for all of them to finish. Orca, a research system, decides afresh at every token: finished requests leave at once and new ones join. This is now called continuous batching. On a model the size of GPT-3 it handled 36.9 times as many requests as Nvidia's system of the time at the same delay.
- **Source:** Orca: A Distributed Serving System for Transformer-Based Generative Models, https://www.usenix.org/conference/osdi22/presentation/yu. Abstract only.
- **Kind:** measured. The authors testing their own system against one 2022 rival.
- **Current?** The method is standard in later serving software. The multiple is not a guide to gains today.
- **Find on page:** "iteration-level scheduling, a new scheduling mechanism"

#### B2. Storing each conversation's working memory in small blocks let servers handle 2 to 4 times more
- **Track:** status: current | by: UC Berkeley and others (Woosuk Kwon and others) | from: expert | published: 2023-09-12 | checked: 2026-12-28 | shelf: never | about: inference, caching
- **What it says:** While writing, a model keeps notes on every earlier token, called the KV cache ("Transformers, tokens and context windows", D2). Older systems reserved one big block per request for the longest possible answer, and only 20.4% to 38.2% of that memory held real data. This paper split it into small blocks that can sit anywhere and be shared by requests with the same beginning. The result is vLLM, now one of the main open serving programs. It handled 2 to 4 times as much as the best systems then at the same delay.
- **Source:** Efficient Memory Management for Large Language Model Serving with PagedAttention, https://arxiv.org/pdf/2309.06180. Abstract and introduction read.
- **Kind:** measured. The authors testing their own system.
- **Current?** The block idea is what vLLM is built on. The multiple is against 2023 systems.
- **Find on page:** "only 20.4% - 38.2% of the"

#### B3. Reading the prompt and writing the answer are such different work that large services put them on separate chips
- **Track:** status: current | by: Peking University and UC San Diego (Yinmin Zhong and others); SemiAnalysis | from: expert | published: 2024-01-18 | checked: 2026-12-28 | shelf: 365d | about: inference, chips, nvidia
- **What it says:** Reading a prompt is a burst of heavy calculation. Writing is a long, steady loop limited by memory. On shared chips they get in each other's way. DistServe separated them and reported serving up to 7.4 times more requests within its delay targets than the best systems then. SemiAnalysis's February 2026 tests of a DeepSeek model found the split, combined with spreading the model over many chips, ahead at almost all speeds on Nvidia chips. On AMD's MI355X it helped only at low speeds with large batches, which the firm blames on immature software.
- **Source:** DistServe, https://arxiv.org/abs/2401.09670, abstract only. And InferenceX v2, https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs, sections on separated serving.
- **Kind:** measured. The authors' own system, then an industry benchmark.
- **Current?** SemiAnalysis says the big labs, Anthropic included, use this in production. That is its claim, not theirs. The AMD result may have changed since February.
- **Find on page:** "serve 7.4x more requests or 12.6x tighter SLO", "disagg outperform aggregated inference"

#### B4. DeepSeek's published day of service shows the tricks working together: over half its input came from cache
- **Track:** status: history | by: DeepSeek | from: expert | published: 2025-02 | checked: 2026-12-28 | shelf: never | about: deepseek, inference, caching, mixture-of-experts
- **What it says:** Over 24 hours in February 2025, DeepSeek served its V3 and R1 models on an average of about 227 servers of eight chips each. They took in 608 billion tokens, 56.3% of them from cache, and wrote 168 billion. Each server wrote about 14,800 tokens a second. The company kept reading and writing apart, spread the model over many chips, and moved spare servers to research at night. Its famous "545%" profit margin is theoretical: it prices every token at R1's full rate, and DeepSeek says real income was much lower.
- **Source:** DeepSeek-V3/R1 Inference System Overview, https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md. Read in full.
- **Kind:** reported. A company's figures for its own service on one day.
- **Current?** A rare look inside a real service, on older chips and models.
- **Find on page:** "342B tokens (56.3%) hit the on-disk KV cache"

#### B5. Better software and settings can multiply a new model's output on the same chips within weeks, while mature setups can barely move
- **Track:** status: current | by: SemiAnalysis (InferenceX) | from: outside | published: 2026-05-26 | checked: 2026-12-28 | shelf: 365d | about: inference, chips, nvidia, deepseek, moonshot
- **What it says:** SemiAnalysis re-runs open models on the same hardware as software changes. DeepSeek-V4-Pro on an AMD chip went from 20 to 2,256 tokens a second per chip in 26 days, a 110-fold rise from a barely working first run. Part of that came from switching to 4-bit weights. In November 2026 a new vLLM version with tuned settings raised Kimi K3.1 Pro's output on one Nvidia system 5.9 to 9.2 times at matched speeds per user. By contrast, a well-supported older Nvidia chip had not changed in four months. So a benchmark from a model's first weeks says little about its cost later.
- **Source:** InferenceX articles, https://inferencex.semianalysis.com/blog, the MI355X entry (summary only). InferenceX news, https://inferencex.semianalysis.com/news, entry of late November 2026. InferenceX v2, https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs, on changes over time.
- **Kind:** measured. An industry benchmark; many setups come from the chip makers and software teams themselves.
- **Current?** The log runs to 25 December 2026 and shows new jumps most weeks.
- **Find on page:** "110.5x Throughput per GPU in 26 Days", "up to 9x faster on GB200 NVL72", "has not changed in performance in the span of 4 months"

### C. Caching: not doing the same reading twice

#### C1. If a request starts exactly like an earlier one, the stored work can be reused, and Claude charges 2.5% to 10% of the input price for that part
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: caching, api, pricing, opus-5.6, sonnet-5.6, fable-5.2, haiku-5.5
- **What it says:** Only an identical beginning counts; one early change spoils everything after it. Re-reading cached text costs 2.5% of the input price on Fable and Mythos 5.1 and 5.2, 5% on Opus and Sonnet 5.5 and 5.6, and 10% on other models, Haiku 5.5 included. Storing it costs 1.25 times the input price for five minutes or 2 times for an hour. When Anthropic cut Fable 5.1's cache price by 75% in September 2026, it estimated 25% off typical bills and up to about 45% off heavy agent work, a sign of how much agents re-read.
- **Source:** Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md, pricing and structure sections. And https://www.anthropic.com/claude-fable-and-mythos-5-1, price passages.
- **Kind:** documented. Anthropic's price list; the savings are its own estimates.
- **Current?** Live page read today. How to set it up, and how to change tools or instructions without losing the cache, is in "Building on the Claude Platform", E5, C2 and C16.
- **Find on page:** "Cache hits require 100 percent identical prompt segments", "Cache reads now cost 75% less"

#### C2. Claude Code's team says never to switch model mid-conversation, but its cost example no longer holds at today's prices for chats up to 100,000 tokens
- **Track:** status: partly | by: Anthropic (Thariq Shihipar) | from: anthropic | published: 2026-04-30 | checked: 2026-12-28 | shelf: 30d | about: caching, pricing, claude-code, harness, haiku-5.5, opus-5.6, opus-5.5 | see: Building on the Claude Platform E10
- **What it says:** Claude Code is built around keeping the start of each request unchanged, and the team treats a falling cache rate as an incident. Its example: 100,000 tokens into an Opus chat, asking Haiku an easy question costs more than asking Opus, because Haiku must read everything afresh. That was true in April. By my sums from today's price list, Opus 5.6 re-reads 100,000 cached tokens for 2 cents, and Haiku 5.5 reads them afresh and stores them for 1.25 cents, with far cheaper output. Just above 100,000 tokens Haiku's price rises five times, and Opus is again cheaper for a short answer.
- **Source:** Lessons from building Claude Code: Prompt caching is everything, https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything. Read in full. Prices from https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md.
- **Kind:** documented, about Anthropic's own product. The sums are mine; they assume both models count the text the same way and ignore quality.
- **Current?** The rule about identical beginnings stands. The cost example was overtaken by Haiku 5.5 (7 October 2026). Handing a side question to a helper with a short summary avoids the problem altogether.
- **Find on page:** "we run alerts on our prompt cache hit rate", "for prompts up to 100,000 tokens"

#### C3. A money-saving change with a bug made Claude Code forgetful for two weeks in 2026, and tests did not catch it
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2026-04-23 | checked: 2026-12-28 | shelf: never | about: caching, claude-code, thinking, opus-4.6, sonnet-4.6
- **What it says:** From 26 March, Claude Code was meant to drop old reasoning once when a session had sat idle for over an hour, since the cache had expired anyway. A bug dropped it on every later turn, until 10 April. Claude forgot why it had done things and repeated itself. The change had passed code reviews and automated tests. It was one of three product changes behind that spring's complaints; the model itself and the API were not affected. Anthropic says it never intentionally degrades its models.
- **Source:** An update on Claude Code quality reports, https://www.anthropic.com/research/april-23-postmortem. Read in full.
- **Kind:** reported. Anthropic's account of its own incident.
- **Current?** Fixed. The lesson lasts: savings made around a model can change its answers. A 2025 case, in the serving software, is in "Building on the Claude Platform", G16.
- **Find on page:** "it cleared it on every turn for the rest of the session"

#### C4. Open models fit about 2.3 times more context into each gigabyte every year, mostly through new forms of attention
- **Track:** status: current | by: Epoch AI (Jason Li) | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 365d | about: inference, long-context, architectures, open-weights, caching
- **What it says:** Epoch worked out how many tokens of context each layer of 79 large open models can hold per gigabyte. The figure rose 2.3 times a year from July 2023 (90% interval 1.9 to 2.7), and 3.2 times a year among the six record-setters. In 2024 most models used one standard design throughout; in 2026 only two of 32 did. Cache prices for closed models fell too: Claude Opus went from 10% of the input price to 5% in about ten months.
- **Source:** Open-weight models store 2.3× more context tokens per GB of memory per layer each year, https://epoch.ai/data-insights/context-cache-efficiency-open-models. Main text and method read.
- **Kind:** measured, from published designs, assuming 8 bits per stored number. It does not test whether the leaner designs lose ability.
- **Current?** Published this month. Whether efficient attention costs ability is an open question: "New architectures and continual learning", B4 to B8.
- **Find on page:** "has increased 2.3× per year"

#### C5. DeepSeek says reading long inputs and holding them in memory is now the main barrier to cheaper models, and cut one model's working memory to about a quarter
- **Track:** status: current | by: DeepSeek | from: expert | published: 2026-09-17 | checked: 2026-12-28 | shelf: 365d | about: inference, deepseek, deepseek-v4.1, caching, long-context, agents
- **What it says:** Agents send very long inputs, so DeepSeek says reading prompts and storing and moving the cache are the main obstacle to lower costs. V4.1-Flash uses 16 billion parameters per token when writing but only 8 billion when reading. It shares its cache across layers and stores it in 4 bits, so what must stay on the chip is 890 bytes per token, about a quarter of V4-Flash's. The part kept on disk or in main memory is about an eighth. DeepSeek reports better performance than the older model.
- **Source:** DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression, https://arxiv.org/abs/2609.19969. Abstract only.
- **Kind:** measured, by the maker. Preprint.
- **Current?** Describes a model released in September 2026. The model was built with this cache, unlike the add-on compression in E6 and E7.
- **Find on page:** "890 bytes per token"

### D. Speculative decoding: guessing ahead

#### D1. A small model can guess several tokens for a big one to check at once, and the result is what the big model would have written
- **Track:** status: current | by: Google (Yaniv Leviathan, Matan Kalman, Yossi Matias); DeepMind (Charlie Chen and others) | from: expert | published: 2022-11-30 | checked: 2026-12-28 | shelf: never | about: inference
- **What it says:** Models write one token at a time, but checking a short run of guesses takes a big model about as long as writing one token. So a cheap "draft" model proposes a few tokens and the big model accepts or corrects them. A mathematical rule keeps the odds of every output exactly as the big model would have them. Google reported 2 to 3 times faster writing; DeepMind, on its own, 2 to 2.5 times on a model of 70 billion parameters.
- **Source:** Fast Inference from Transformers via Speculative Decoding, https://arxiv.org/abs/2211.17192. And Accelerating Large Language Model Decoding with Speculative Sampling, https://arxiv.org/abs/2302.01318. Abstracts, plus the method section of the first.
- **Kind:** measured. Each lab on its own model.
- **Current?** The method stands and is widely built in. The gains shrink on busy servers (D2).
- **Find on page:** "without changing the distribution", "preserves the distribution of the target model"

#### D2. On real serving software, older ways of guessing ahead gave about 2 to 2.5 times at best, and less as more people were served
- **Track:** status: partly | by: UC Berkeley (Xiaoxuan Liu, Ion Stoica and others); authors of AgentSpec | from: expert | published: 2025-12-30 | checked: 2026-12-28 | shelf: 365d | about: inference, agents | see: D4
- **What it says:** Berkeley tested five methods in vLLM on four models. With one request at a time the EAGLE method reached up to 1.96 times normal speed on a large model. On a smaller model and maths questions, its gain fell from 1.73 times with one request to 1.21 with 128. Checking guesses took 42 to 95% of the time, so wrong guesses are costly. Wide "trees" of guesses, tested in another program, made things slower at 64 requests. For editing code, simply reusing phrases from the prompt worked best. A separate August 2026 study of a coding agent, using a model with 8 billion parameters, saw over 2.5 times with one request, but found guessing slower than not guessing beyond 32 at once.
- **Source:** Speculative Decoding: Performance or Illusion?, https://specdecode-bench.github.io/ (paper: arXiv 2601.11580). Project page read in full. And AgentSpec, https://arxiv.org/pdf/2608.24004, analysis section.
- **Kind:** measured. Preprints. The AgentSpec authors were presenting their own fix.
- **Current?** Shown for methods up to 2025, most of which do not adjust to the load. Newer ones do (D4).
- **Find on page:** "not the 3x-4x numbers often cited", "When the maximum batch size exceeds 32"

#### D3. DFlash guesses a whole block at once and beats the earlier leader in its makers' and Nvidia's tests, but its "6 times" and "15 times" need care
- **Track:** status: current | by: UC San Diego (Jian Chen, Yesheng Liang, Zhijian Liu); Nvidia | from: expert | published: 2026-02-05 | checked: 2026-12-28 | shelf: 120d | about: inference, diffusion, nvidia
- **What it says:** Earlier drafters guessed token by token. DFlash uses a small diffusion model to fill in a block in one pass. Its authors report over 6 times normal speed and up to 2.5 times the gain of EAGLE-3. Nvidia's figure of up to 5.8 times on Gemma 4 31B is for one request at a time; chat questions gained 3 times. In Nvidia's comparison at matched numbers of users, the average was 2.3 times on one model against 1.7 for EAGLE-3. Its "15 times" applies only at very high speeds per user and is against no guessing at all; there the lead over EAGLE-3 was 1.5 times.
- **Source:** DFlash: Block Diffusion for Flash Speculative Decoding, https://arxiv.org/abs/2602.06036, abstract only. And https://developer.nvidia.com/blog/boost-inference-performance-up-to-15x-on-nvidia-blackwell-using-dflash-speculative-decoding, tables read.
- **Kind:** measured, by the inventors and by a chip maker promoting its hardware.
- **Current?** The lead changes every few months. A paper revised in December 2026 (DICE, https://arxiv.org/pdf/2611.27891) reports beating a second version of DFlash, and DSpark, by its own tests.
- **Find on page:** "over 6x lossless acceleration", "Speedups at Concurrency 1"

#### D4. DeepSeek's DSpark checks fewer guesses when servers are busy, and made live output 60 to 85% faster than its previous method
- **Track:** status: current | by: DeepSeek and Peking University (Xin Cheng and others); vLLM and SGLang teams | from: expert | published: 2026-07-06 | checked: 2026-12-28 | shelf: 365d | about: inference, deepseek, nvidia
- **What it says:** DSpark estimates how likely each guess is to survive and checks only those worth the effort at the current load. On DeepSeek's live service, each user's output came 60 to 85% faster than with the company's earlier guessing method, for the same total output. The teams behind the two main open serving programs added it and saw the same pattern. vLLM's test, on a DeepSeek model, kept a benefit with 256 requests at once, where fixed-length guessing tends to fail.
- **Source:** DSpark, https://arxiv.org/abs/2607.05147, abstract only. Adaptive Verification in vLLM, https://vllm.ai/blog/2026-08-14-dspark-adaptive-verification, read in full. DSpark in SGLang, https://lmsys.org/blog/2026-07-06-dspark-sglang, opening read.
- **Kind:** measured, by the company that runs it, then by software teams promoting the feature. The vLLM post gives charts, not exact gains, and its authors work at Red Hat and Nvidia.
- **Current?** In use well beyond DeepSeek by December 2026: SemiAnalysis's log lists it for Kimi K3.1 Pro and Amazon Ergo.
- **Find on page:** "by 60 to 85 percent at matched throughput", "provide benefits all the way to concurrency 256", "We reproduce the shape of the"

### E. Quantization: storing numbers in fewer bits

#### E1. Rounding a model's numbers to 8 bits halves its memory, once a few extreme values are protected
- **Track:** status: current | by: University of Washington, Meta and others (Tim Dettmers and others) | from: expert | published: 2022-08-15 | checked: 2026-12-28 | shelf: never | about: quantization, inference
- **What it says:** Models are usually trained with 16 bits per number. Using fewer saves memory and time. But transformers develop a few very large values, and rounding everything on their scale ruins the rest. This paper kept those few in 16 bits and did over 99.9% of values in 8. Memory halved with no measured loss, on models up to 175 billion parameters.
- **Source:** LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale, https://arxiv.org/abs/2208.07339. Abstract only.
- **Kind:** measured. The authors' own tests.
- **Current?** The explanation stands. Newer chips have built-in 8-bit and 4-bit formats that do this job differently.
- **Find on page:** "more than 99.9% of values are multiplied in 8-bit"

#### E2. A finished model can be cut to 4 bits in hours, without retraining
- **Track:** status: partly | by: IST Austria (Elias Frantar and others); MIT (Ji Lin and others) | from: expert | published: 2022-10-31 | checked: 2026-12-28 | shelf: 365d | about: quantization, inference | see: E5
- **What it says:** GPTQ rounds the weights in steps and adjusts the ones not yet rounded to make up for the error. It cut a model of 175 billion parameters to 3 or 4 bits in about four hours on one chip, with little loss on the tests of the day, and ran it about 3.25 times faster. AWQ found that a small share of weights matters most: protecting 1% of them removes much of the error. These methods made it practical to run large open models on modest hardware.
- **Source:** GPTQ, https://arxiv.org/abs/2210.17323. And AWQ, https://arxiv.org/abs/2306.00978. Abstracts, plus part of GPTQ's results.
- **Kind:** measured. The authors' own tests, before reasoning models existed.
- **Current?** Both are still used at 4 bits. The claim of negligible loss at 3 bits does not hold for small reasoning models (E5).
- **Find on page:** "in approximately four GPU hours", "Protecting only 1% salient weights"

#### E3. An outside check could not tell 16-, 8- and 4-bit versions of one model apart, but the test was easy and small
- **Track:** status: current | by: OpenRouter | from: outside | published: 2026-11-11 | checked: 2026-12-28 | shelf: 120d | about: quantization, open-weights, qwen, qwen-3.8, inference
- **What it says:** OpenRouter sent the same 240 exact-answer tasks to six services running Qwen3.8 27B at 16, 8 or 4 bits. All scored 98.3 to 99.2%. With scores that close to perfect, a gap of a point or two could be missed. Thinking was switched off, so the test says nothing about long reasoning. On a harder extra, multiplying four-digit numbers without working, one 4-bit service scored lowest, within the range of chance. Lower precision was usually cheaper, but the choice of provider moved price more. About 60% of all services listed state no precision; most of those run closed models.
- **Source:** LLM Quantization: What fp8 and fp4 Do to Quality and Price, https://openrouter.ai/blog/insights/llm-quantization/. Read in full.
- **Kind:** measured, on one model on one day, by a company that sells access to these services.
- **Current?** Recent. OpenRouter itself says it does not show that 4-bit is safe for every model or job.
- **Find on page:** "a test this size can’t rule out a gap"

#### E4. Good 4-bit versions of three current laptop models lost little or nothing on Epoch's tests
- **Track:** status: current | by: Epoch AI (Avery Yen) | from: outside | published: 2026-12-22 | checked: 2026-12-28 | shelf: 365d | about: quantization, open-weights, gemma-4, qwen-3.8, meta
- **What it says:** On Epoch's index of overall ability, Gemma 4 31B scored 145.9 at full precision and 145.4 with Google's own 4-bit weights. Meta's Muse Glimmer 1.5 scored 156.3 and 154.7, a gap within the margin of error. A 4-bit Qwen3.8 27B made by others moved up on some of five tests and down on others. The first two were trained with the compression in mind, which helps.
- **Source:** Frontier AI performance arrives in laptop-sized open models approximately 11 months later, https://epoch.ai/data-insights/laptop-open-models-eci-gap, assumptions and limitations. Read in full.
- **Kind:** measured, independently. Only three comparisons, and Epoch has no data on other bit levels or methods.
- **Current?** Published six days ago.
- **Find on page:** "scores 145.9 at full precision and 145.4 at 4-bit"

#### E5. Cut to 3 bits, small reasoning models lose accuracy, and the smallest thinks much longer and talks itself out of right answers
- **Track:** status: current | by: authors of "Quantized Reasoning Models Overthink" (Hu and others) | from: expert | published: 2026-05-29 | checked: 2026-12-28 | shelf: 365d | about: quantization, reasoning, open-weights
- **What it says:** Five open reasoning models, from 1.5 to 32 billion parameters, largely kept their accuracy with 4-bit weights. In the worst case, the smallest cut to 3 bits with AWQ, a maths score fell from 85.6% to 47.0% while its reasoning grew from 5,200 to 23,400 tokens. Another 3-bit method did less harm there (71.6%). With AWQ at 3 bits the four larger models lost about 4 to 15 points on average over five tests, and their reasoning grew by about a fifth or less. In up to 52% of failures, again the smallest model at 3 bits, it had reached the right answer and then dropped it. Discouraging words such as "wait" and "but" shortened the reasoning by 12 to 23% on average without losing accuracy.
- **Source:** Quantized Reasoning Models Overthink, https://arxiv.org/pdf/2606.00206, sections 4.1 and 4.2. Results read in part.
- **Kind:** measured. Preprint on small open models.
- **Current?** Not tested on large models. It shows how a cheaper copy can cost more per task.
- **Find on page:** "accuracy from 85.6% to 47.0%"

#### E6. For the model's working memory, 8 bits is the best default, 4 bits a compromise, and 3 bits hurt hard tasks
- **Track:** status: disputed | by: Red Hat AI (Eldar Kurtić, Michael Goin, Alexandre Marques); AMD | from: expert | published: 2026-05-11 | checked: 2026-12-28 | shelf: 365d | about: quantization, inference, caching, long-context, reasoning | see: E7
- **What it says:** Red Hat tested compressed KV caches on four open models, from 30 to over 200 billion parameters. Eight bits doubled the room with almost no loss and no slowdown. TurboQuant at 4 bits gave up to 3.4 times the room for 1 to 4 points on most tests, and slower writing. At 3 bits, scores on hard maths and coding fell by up to about 20 points on a 30-billion-parameter model and about 8 on the largest. AMD's engineers also recommend 4 bits as the default, though they suggest going lower on models that use full attention in only some layers. In their test of long agent chats that overflowed memory, it raised total output 1.63 times over 8 bits, because far fewer chats had to be re-read.
- **Source:** A First Comprehensive Study of TurboQuant, https://vllm.ai/blog/2026-05-11-turboquant. Read in full. And Productionizing TurboQuant on AMD GPUs, https://rocm.blogs.amd.com/artificial-intelligence/turboquant-vllm-agentic/README.html, main results.
- **Kind:** measured, by two companies that build serving software or chips. AMD's gain is for a case it chose as especially suitable.
- **Current?** Tests from May and June 2026. It contradicts E7's claim about 3 bits.
- **Find on page:** "remains the best default for KV-cache quantization", "28,539 tok/s"

#### E7. Google says TurboQuant shrinks working memory at least 6 times, to 3 bits, with no loss of accuracy
- **Track:** status: disputed | by: Google Research | from: expert | published: 2026-03-24 | checked: 2026-12-28 | shelf: 365d | about: quantization, inference, google | see: E6
- **What it says:** The method rotates each list of numbers at random, which spreads out extreme values, and then rounds. No retraining is needed. Google reports 3-bit caches with no loss on long-context tests with Gemma and Mistral models. The "6 times" comes from tests of finding one planted fact, which are easy. The "8 times faster" is one step of the calculation, at 4 bits against uncompressed 32-bit numbers, not the whole model.
- **Source:** TurboQuant: Redefining AI efficiency with extreme compression, https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression. Main claims read.
- **Kind:** measured, by the authors.
- **Current?** Not borne out by Red Hat's tests at 3 bits (E6), and its comparison with earlier work is contested (E8).
- **Find on page:** "at least 6x"

#### E8. The authors of an earlier method say TurboQuant's comparison with theirs was unfair and partly cannot be reproduced
- **Track:** status: disputed | by: RaBitQ authors (Jianyang Gao, Cheng Long and others) | from: expert | published: 2026-04-21 | checked: 2026-12-28 | shelf: 365d | about: quantization, inference, google | see: E7
- **What it says:** RaBitQ is an earlier way to compress lists of numbers, and both methods begin with the same kind of random rotation. On equal hardware, the RaBitQ authors found TurboQuant behind in most settings. For working memory, RaBitQ was clearly better at 2.5 bits and about equal at 3.5. TurboQuant's released code took up to about 100 times longer to compress data than its paper said. They quote an email in which a TurboQuant author says the RaBitQ test ran on a single processor core, while TurboQuant had a graphics chip. The paper did not disclose this.
- **Source:** Revisiting RaBitQ and TurboQuant, https://arxiv.org/html/2604.19528v2. Abstract, framing, timing and cache sections read.
- **Kind:** measured, with code released, by the rival authors. Preprint.
- **Current?** A search found no published reply from the TurboQuant authors.
- **Find on page:** "we were using a single-core CPU instance", "comparable performance at 3.5-bit"

#### E9. Training a model with the compression in mind put Google's smallest Gemma 4 in about 1 GB, small enough for phones
- **Track:** status: current | by: Google DeepMind (Olivier Lacombe, Omar Sanseviero) | from: expert | published: 2026-06-05 | checked: 2026-12-28 | shelf: 120d | about: quantization, google, gemma-4, open-weights
- **What it says:** Quantization-aware training imitates the rounding while the model is still learning, so it adapts. Google says this keeps more quality than rounding afterwards. Its phone format uses 2 bits only in the parts that produce tokens, keeps more elsewhere, and also compresses the working memory. Gemma 4 E2B then takes 1 GB. The ordinary 4-bit files run in common free programs such as Ollama and LM Studio.
- **Source:** Gemma 4 QAT models, https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4. Article text read.
- **Kind:** documented. The maker's claims, with no scores in the text read. Epoch's test of a larger 4-bit Gemma supports the general point (E4), not the 2-bit phone format.
- **Current?** The current Gemma generation in Epoch's December data.
- **Find on page:** "memory footprint of Gemma 4 E2B to 1GB"

### F. The same model is not the same everywhere

#### F1. With the same weights and requested settings, the choice of serving software moved test scores by up to 16.6 points
- **Track:** status: current | by: CISPA Helmholtz Center (David Pape, Jonathan Evertz, Lea Schönherr) | from: expert | published: 2026-05 | checked: 2026-12-28 | shelf: 365d | about: inference, evals, benchmarks, nondeterminism, open-weights
- **What it says:** The authors ran five open models of 4 to 30 billion parameters in five popular programs and a reference one, with the same hardware, precision and requested settings and no randomness. The largest gap was 16.6 points, for a small reasoning model on school maths in Ollama. A Llama model lost ten points on the same test there. Most of both gaps came from Ollama quietly adding a start marker and a penalty for repeating words, and can be corrected. Other gaps ranged from under 1 point to about 9, partly from shortcuts for speed. The ranking of models almost always stayed the same, but close pairs could swap. No program was best overall.
- **Source:** The Silent Hyperparameter, https://arxiv.org/pdf/2605.19537. Abstract, method and accuracy results read.
- **Kind:** measured. Preprint, revised November 2026. Small models only.
- **Current?** Recent. Paid services differ too: "Independent evaluators, audits and verification", G1. Why one prompt gives varying answers even without randomness is in "Transformers, tokens and context windows", C4.
- **Find on page:** "can shift benchmark scores by up to 16.6 percentage"

#### F2. In 2025 one open model scored from 36.7% to 93.3% on the same maths test, depending on who hosted it
- **Track:** status: history | by: Artificial Analysis, reported by Simon Willison | from: outside | published: 2025-08-15 | checked: 2026-12-28 | shelf: never | about: inference, open-weights, openai, benchmarks
- **What it says:** Artificial Analysis ran OpenAI's gpt-oss-120b on several hosts. Six hosts, and a reference run of the vLLM software, scored 93.3%; Amazon scored 83.3% and Microsoft's Azure 80%. A service selling a heavily compressed version scored 36.7%. Azure's cause was outdated software that ignored the setting for how hard to think. It was fixed within days, and Azure then matched the best.
- **Source:** Open weight LLMs exhibit inconsistent performance across providers, https://simonwillison.net/2025/Aug/15/inconsistent-performance/. Read in full. The original benchmark was not opened.
- **Kind:** reported, second-hand. The test has few questions, so small gaps mean little.
- **Current?** A dated snapshot. It shows that a wrong setting can do as much harm as compression, and that publishing scores gets faults fixed.
- **Find on page:** "all requests defaulted to medium"

### G. Distillation: training a small model from a big one

#### G1. A big model's full set of probabilities teaches a small one more than the right answers alone
- **Track:** status: current | by: Google (Geoffrey Hinton, Oriol Vinyals, Jeff Dean) | from: expert | published: 2015-03-09 | checked: 2026-12-28 | shelf: never | about: distillation, machine-learning
- **What it says:** When a model rates wrong answers, some come out far likelier than others, and that shows what it thinks resembles what. The paper trains a small "student" to match these softened ratings from a large "teacher". In a speech recognition test, one student matched a group of ten models: 10.7% of words wrong, against 10.9% for the same model trained normally.
- **Source:** Distilling the Knowledge in a Neural Network, https://arxiv.org/pdf/1503.02531, sections 1, 2 and 4.
- **Kind:** measured. The authors' own experiments.
- **Current?** The idea underlies the field. With language models, the student often learns from the teacher's written text instead (G2).
- **Find on page:** "The relative probabilities of incorrect answers tell us"

#### G2. Copying a stronger chatbot's answers passed on its style more than its knowledge in 2023; copying worked-out reasoning later did much better
- **Track:** status: partly | by: UC Berkeley (Arnav Gudibande and others) | from: expert | published: 2023-05-25 | checked: 2026-12-28 | shelf: 365d | about: distillation, fine-tuning, open-weights, reasoning | see: Reasoning models and thinking time B4
- **What it says:** Models of 1.5 to 13 billion parameters were trained on ChatGPT's answers. People rated them about as good as ChatGPT, yet targeted tests showed they closed little or none of the gap outside the kinds of task they had copied. They had learned to sound right. The authors said better base models mattered more. In 2025 DeepSeek trained better base models on 800,000 samples that included full reasoning, and even small ones became strong at maths.
- **Source:** The False Promise of Imitating Proprietary LLMs, https://arxiv.org/abs/2305.15717. Abstract only. DeepSeek's result is in "Reasoning models and thinking time", B4.
- **Kind:** measured. Preprint on 2023 models.
- **Current?** The pessimism is partly overtaken. The warning holds: do not judge a small model by how fluent it sounds.
- **Find on page:** "mimicking ChatGPT's style but not its factuality"

#### G3. Distillation saves computing when the teacher already exists; training a teacher for a single student usually does not pay
- **Track:** status: current | by: Apple and Oxford (Dan Busbridge and others) | from: expert | published: 2025-02-12 | checked: 2026-12-28 | shelf: 365d | about: distillation, scaling, pretraining
- **What it says:** The authors trained many teacher and student pairs, from 143 million to 12.6 billion parameters, and fitted a formula. If a teacher exists, or will teach many students, distilling beats ordinary training up to a budget that grows with the student's size. If one student needs a teacher built just for it, ordinary training is generally better for the same total computing. A stronger teacher does not always help: past a point, the student cannot keep up and may get worse.
- **Source:** Distillation Scaling Laws, https://arxiv.org/pdf/2502.08606. Abstract, introduction and main results read.
- **Kind:** measured. Small to medium models, scored on prediction error, not on tasks.
- **Current?** Not tested at frontier size, or for copying written reasoning.
- **Find on page:** "supervised learning is generally"

#### G4. Cutting parts out of a big model and then distilling took up to 40 times less training text than starting fresh, and labs now do this kind of thing routinely
- **Track:** status: current | by: Nvidia (Minitron authors); Anthropic | from: expert | published: 2024-07-19 | checked: 2026-12-28 | shelf: 365d | about: distillation, nvidia, open-weights
- **What it says:** Pruning removes whole layers or narrows them. Nvidia cut a model of 15 billion parameters to 8 and 4 billion, then retrained the smaller ones with the original as teacher. Each needed up to 40 times fewer training tokens than starting from nothing. The saving for the whole family of three was smaller, 1.8 times, because the big model still had to be trained. Anthropic wrote in February 2026 that frontier labs routinely distill their own models into cheaper versions for customers.
- **Source:** Compact Language Models via Pruning and Knowledge Distillation, https://arxiv.org/abs/2407.14679. Abstract only. And Detecting and preventing distillation attacks, https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks, opening.
- **Kind:** measured, by the authors on their own models; Anthropic's sentence is a general statement that names no model.
- **Current?** The method is still used. How specialists are merged into one model by distillation is in "Post-training - RLHF, constitutional AI and reinforcement learning", G2.
- **Find on page:** "up to 40x fewer training tokens per model", "routinely distill their own models"

#### G5. A student can pick up its teacher's hidden traits from data that never mentions them, if both began as the same model
- **Track:** status: current | by: Anthropic Fellows with Anthropic, Truthful AI and others (Alex Cloud, Minh Le and others) | from: anthropic | published: 2025-07-22 | checked: 2026-12-28 | shelf: 365d | about: distillation, alignment, data
- **What it says:** A model told to love owls wrote nothing but lists of numbers. A copy trained on those lists came to prefer owls. Bad behaviour passed the same way, through numbers, code and reasoning that had been filtered to look harmless. It happened only when teacher and student shared the same base model. So checking the training data may not be enough when a model is distilled from a flawed relative of itself.
- **Source:** Subliminal learning, https://alignment.anthropic.com/2025/subliminal-learning/. Summary and opening results read.
- **Kind:** measured, in controlled experiments.
- **Current?** No later evidence against it was looked for beyond this page.
- **Find on page:** "only occurs when the teacher and student share"

### H. Small models and AI on your own machine

#### H1. The best open model that fits a good laptop is about 11 months behind the frontier on average, and the gap is growing
- **Track:** status: current | by: Epoch AI (Avery Yen); Simon Willison | from: outside | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: open-weights, benchmarks, inference, meta, qwen-3.8
- **What it says:** Epoch compared open models under 40 billion parameters, which fit a 48 GB MacBook Pro ($3,299), with the best of any kind. On its index of overall ability they reached the same level 11.2 months later on average since January 2024 (90% interval 9.8 to 12.2). The fitted gap grew from 6.3 months to 16.2. The current best, Meta's Muse Glimmer 1.5, scores near Claude Opus 4.6 from February 2026. In September the developer Simon Willison said Qwen 3.8 27B, a 17 GB download, was the first to feel almost competitive on his laptop, at least at drawing pelicans. One picture took 21 minutes.
- **Source:** Frontier AI performance arrives in laptop-sized open models approximately 11 months later, https://epoch.ai/data-insights/laptop-open-models-eci-gap. Read in full. And https://simonwillison.net/2026/Sep/27/2026-in-llms-so-far/, passages on local models.
- **Kind:** measured by Epoch, with full-precision models, so a compressed copy may do slightly worse. The small-model trend rests on few models. Willison's is an opinion from a playful test.
- **Current?** Six days old. It replaces Epoch's August 2025 estimate of 6 to 12 months, which used another machine and other tests.
- **Find on page:** "widens from 6.3 months in January 2024 to 16.2 months", "felt almost competitive with what was going on"

#### H2. Laptop models are at least five to seven months behind on coding agents and science reasoning, but over two years behind on recalling facts
- **Track:** status: current | by: Epoch AI (Avery Yen) | from: outside | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: open-weights, hallucination, coding-agents, benchmarks
- **What it says:** On two coding-agent tests and one of hard science, the best small models trail by roughly five to seven months. On a test of recalling facts without looking them up, the best scores 12.9%, about the frontier of February 2024. Across 29 open models, size explained about 73% of the differences in recall, and release date almost none. Facts take room. So give a small model documents or search rather than trusting its memory.
- **Source:** The Epoch page in H1, https://epoch.ai/data-insights/laptop-open-models-eci-gap, analysis section.
- **Kind:** measured. Two of the three short lags are lower bounds, because some frontier models have no scores there. The advice in the last sentence is mine.
- **Current?** Uses data from 21 December 2026.
- **Find on page:** "lag by roughly 28 months on offline factual recall"

#### H3. On a 48 GB MacBook Pro, three leading small models finished a coding job within the hour, writing 38 to 157 tokens a second
- **Track:** status: current | by: Epoch AI (Avery Yen) | from: outside | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: open-weights, inference, coding-agents, meta, qwen
- **What it says:** Epoch gave the three top small models one coding-agent task on an M5 Pro laptop. They took about 4 to 16 minutes, with room for at least 256,000 tokens of context. Speeds were 38 tokens a second for Muse Glimmer 1.5, 72 for Inkling 2 Mini and 157 for Qwen4 35B-A3B, which uses only part of itself per token. For comparison, Epoch cites typical cloud speeds of 45 tokens a second for GPT-6.2 Astra and 75 for Claude Fable 5.2.
- **Source:** The Epoch page in H1, https://epoch.ai/data-insights/laptop-open-models-eci-gap, analysis section.
- **Kind:** measured, but one task, one machine, and different software and compression for each model.
- **Current?** Recent. It shows laptop use is practical, not that the results equal a frontier model's.
- **Find on page:** "generation throughput ranged from 38.3"

#### H4. Apple's newest on-device model keeps 20 billion parameters in storage and loads only 1 to 4 billion for each request
- **Track:** status: current | by: Apple Machine Learning Research | from: expert | published: 2026-06-08 | checked: 2026-12-28 | shelf: 365d | about: apple, mixture-of-experts, quantization, google
- **What it says:** A phone or laptop has far more storage than working memory, but storage is too slow to fetch new parts for every token. So AFM 3 Core Advanced picks the parts it needs once per prompt, re-picking now and then, beside a shared core that is always loaded. It runs only on Apple's most capable chips; other devices get a plain model of 3 billion parameters. Apple says the family was built in collaboration with Google and compressed with quantization-aware training (E9).
- **Source:** Introducing the Third Generation of Apple's Foundation Models, https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models. Design and training sections read.
- **Kind:** documented. Apple's own announcement; quality was judged by its own graders.
- **Current?** Apple's 2026 generation. No outside test was found.
- **Find on page:** "activating just 1 to 4 billion parameters at a time"

#### H5. Nvidia researchers argue that small models should do much of the work inside agents
- **Track:** status: current | by: NVIDIA Research (Peter Belcak and others) | from: expert | published: 2025-06-02 | checked: 2026-12-28 | shelf: 365d | about: agents, multi-agent, model-choice, nvidia
- **What it says:** Their case: agents mostly repeat a few narrow tasks. Small models are good enough for those, suit them better and cost less, with a large model called only when general ability is needed. They also outline how to move an agent from a large model to small ones.
- **Source:** Small Language Models are the Future of Agentic AI, https://arxiv.org/abs/2506.02153. Abstract only.
- **Kind:** opinion. A position paper from a company that sells hardware for running models.
- **Current?** Still argued over. H6 shows where one model maker draws the line, and H7 why a low list price can mislead.
- **Find on page:** "are the future of agentic AI"

#### H6. Anthropic aims its small model at narrow, high-volume jobs and keeps complex coding for Sonnet and Opus
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-10-07 | checked: 2026-12-28 | shelf: 120d | about: haiku-5.5, sonnet-5.5, opus-5.5, subagents, model-choice
- **What it says:** Anthropic suggests Haiku 5.5 for summaries, sorting, database queries, shortening long chats and helper tasks inside coding work. It says Sonnet 5.5 and Opus 5.5 remain better for complex coding agents. It also says Haiku 5.5 costs about 75% less to run than Haiku 4.5 on average. In practice that means a mix of sizes, not a small model in place of a large one.
- **Source:** Introducing Claude Haiku 5.5, https://www.anthropic.com/claude-haiku-5-5. Opening, pricing and positioning passages read.
- **Kind:** documented. A company describing its own products. The last sentence is my reading.
- **Current?** Haiku 5.5 is the current small Claude model. Prices are in "Claude model history", F6.
- **Find on page:** "best suited to more narrowly scoped tasks"

#### H7. In 32% of pairs tested, the reasoning model with the lower price per token cost more in total
- **Track:** status: partly | by: Lingjiao Chen, Matei Zaharia, James Zou and others | from: expert | published: 2026-03-25 | checked: 2026-12-28 | shelf: 365d | about: pricing, reasoning, model-choice, thinking
- **What it says:** The authors ran eight leading reasoning models on 12 kinds of task. List price often misled, by up to 28 times. Gemini 3 Flash was listed 80% cheaper than GPT-5.4 yet cost 38% more over all tasks. The main cause was how much each model thought and how many steps it took. Even the same question to the same model varied up to 9.7 times in thinking tokens. So measure cost per finished task, over several runs.
- **Source:** The Price Reversal Phenomenon: When Cheaper Reasoning Models Cost More, https://arxiv.org/abs/2603.23971. Abstract only.
- **Kind:** measured. Preprint.
- **Current?** The models tested have been replaced, and no re-test on newer ones was found. The cause has not gone away.
- **Find on page:** "in 32% of model-pair comparisons"

### I. Running a model on your own computer

#### I1. A model takes about one GB per billion parameters at 8 bits and half that at 4, plus a few GB more in practice
- **Track:** status: current | by: Unsloth; Sebastian Raschka | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: quantization, open-weights, inference, qwen-3.8, gemma-4, meta
- **What it says:** The rule is parameters (in billions) times bits, divided by 8. Unsloth, which makes compressed model files, recommends about 2 to 7 GB of total memory above that. At 4 and 8 bits, Qwen3.8 27B needs 16 to 19 GB and 30 to 32 GB (the rule gives 13.5 and 27). Gemma 4 31B needs 17 to 20 and 34 to 38. Meta's Muse Glimmer 1.5, with 30 billion, needs 18 and 32 for text chat; reading pictures adds a few GB. Raschka measured 17.9 GiB (19.2 GB) for a 4-bit Glimmer before giving it any text. On a PC the total is graphics memory plus ordinary memory, but it slows down when the model does not fit in graphics memory. Long chats need more on top (I2).
- **Source:** Unsloth's guides to Qwen3.8, https://unsloth.ai/docs/models/qwen3.8, Gemma 4, https://unsloth.ai/docs/models/gemma-4, and Muse Glimmer 1.5, https://unsloth.ai/docs/models/muse-glimmer, requirements tables. And Three Great Local LLMs Right Now, https://sebastianraschka.com/blog/2026/three-great-local-llms-nemotron-cascade-qwen4-muse-glimmer.html, table 1.
- **Kind:** documented by the maker of the files, plus one outside measurement. Setting the rule beside the tables is this file's work.
- **Current?** Live pages read today. The arithmetic does not age; the models do. Some new designs break the rule (I3).
- **Find on page:** "4-bit quants work on 16-19GB VRAM", "Gemma-4-31B needs 20GB RAM", "18GB RAM/VRAM setups", "how much RAM each model used before I fed it any tokens"

#### I2. A long conversation can add from a few GB to more than the model itself, depending on its design
- **Track:** status: current | by: Sebastian Raschka; Ollama | from: expert | published: 2026-12-24 | checked: 2026-12-28 | shelf: 120d | about: inference, context, long-context, quantization, qwen, nvidia, meta
- **What it says:** The model's working memory (the KV cache) grows with the length of the chat. Raschka measured three 4-bit models on an Nvidia DGX Spark, empty and then with 256,000 and about 1 million tokens. Muse Glimmer 1.5 went from 17.9 GiB to 23.2 and 34.5, Qwen4 35B-A3B from 20.7 to 28.3 and 49.1, and Nemotron Cascade 3 from 24.3 to 26.5 and 32.8. All three are built to save this memory; a model whose every layer looks at the whole chat would need more. Ollama says that serving four requests at once needs four times the context memory. It also says that storing this memory at 8 bits about halves it with very little loss, and that 4 bits quarters it with a small to medium loss (see also E6).
- **Source:** Three Great Local LLMs Right Now, https://sebastianraschka.com/blog/2026/three-great-local-llms-nemotron-cascade-qwen4-muse-glimmer.html. Read in full. And Ollama FAQ, https://docs.ollama.com/faq, sections on concurrent requests and the K/V cache.
- **Kind:** measured by Raschka, one run per length on one machine. Ollama's part is documented.
- **Current?** Four days old. The sentence about other designs is this file's reasoning.
- **Find on page:** "I ran each 4-bit LLM once per context length", "results in increasing the context size by the number of parallel requests"

#### I3. Some large new models run in far less memory than their size suggests, by leaving parts on the SSD
- **Track:** status: current | by: Unsloth | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: open-weights, mixture-of-experts, inference, qwen, deepseek, model-choice
- **What it says:** Qwen's and DeepSeek's newest models include a big lookup table (an "engram") that can be read from the SSD as needed. At 4 bits, the 125-billion-parameter Qwen3.8-Flash-Next takes 97 to 115 GB fully in memory, or 68 to 86 GB with the table on the SSD. So a 128 GB machine holds it at 4 bits, and a 64 GB one only at about 3 bits with little to spare. DeepSeek V4.1 Flash is a 233 GB download at 1 bit, yet Unsloth says it starts at 64 GB, because it also loads other parts only when needed. A small active part does not mean a small file: Qwen4 35B-A3B uses 3 billion parameters per token but needs 21 to 25 GB at 4 bits, even with its table on the SSD.
- **Source:** Unsloth's guides to Qwen3.8-Flash-Next, https://unsloth.ai/docs/models/qwen3.8-next, DeepSeek-V4.1-Flash, https://unsloth.ai/docs/models/deepseek-v4.1-flash, and Qwen4, https://unsloth.ai/docs/models/qwen4. Requirements sections read.
- **Kind:** documented, by a company that makes these files. No outside test was found of how fast or how good the 1-bit DeepSeek file is on a 64 GB machine.
- **Current?** Lineup as of today. It needs recent versions of the software. How the lookup table works is in "New architectures and continual learning", F2.
- **Find on page:** "to keep the whole model in memory", "How does a 233GB GGUF run on 64GB", "with the engram on SSD"

#### I4. On a Mac, a model that nearly fills the memory can run slowly until a system limit is raised
- **Track:** status: current | by: Apple (MLX LM project) | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: apple, inference
- **What it says:** MLX LM, the language-model tool built on Apple's MLX, says models that are large relative to the Mac's memory can be slow. It tries to pin the model and its cache in memory, which needs macOS 15 or later. If it warns that the model needs too much, and the model does fit in memory, the command `sudo sysctl iogpu.wired_limit_mb=N` can often speed it up. N must be above the model's size in megabytes and below the machine's memory. So do not count on using all of a Mac's memory for a model.
- **Source:** ml-explore/mlx-lm readme, https://github.com/ml-explore/mlx-lm, "Large Models". That section read.
- **Kind:** documented. The last sentence is this file's reading.
- **Current?** Live readme read today.
- **Find on page:** "increasing the system wired memory limit"

#### I5. With 16 GB, Gemma 4 12B fits at 4 bits with room to spare, while models of about 30 billion parameters fit only when cut to 2 or 3 bits
- **Track:** status: current | by: Unsloth | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: open-weights, model-choice, gemma-4, meta, qwen, quantization, vision
- **What it says:** Gemma 4 12B needs 7 to 8 GB at 4 bits and 13 to 14 GB at 8, and accepts images and audio. The Gemma 4 26B needs 16 to 18 GB at 4 bits, which leaves nothing for the system or the chat. Muse Glimmer 1.5 needs 12 to 14 GB at 2 bits and 15 to 16 at 3. Qwen4 35B-A3B needs 12 to 16 GB at 2 bits. Small reasoning models have lost accuracy at 3 bits (E5), so the smaller model at 4 bits or more is the safer start.
- **Source:** Unsloth's guides, https://unsloth.ai/docs/models/gemma-4, https://unsloth.ai/docs/models/muse-glimmer and https://unsloth.ai/docs/models/qwen4. Requirements sections read.
- **Kind:** documented memory figures. The advice is this file's; no test was found that compares these choices at 16 GB, and Unsloth argues that its own low-bit files hold up well.
- **Current?** Lineup as of today; it changes often.
- **Find on page:** "It runs on 8GB RAM (4-bit)", "Mac 16GB, RTX 3060 12GB", "use the 2-bit quants"

#### I6. Muse Glimmer 1.5 scored highest among open models under 40 billion parameters in December 2026, but Qwen4 35B-A3B writes several times faster
- **Track:** status: current | by: Sebastian Raschka | from: expert | published: 2026-12-20 | checked: 2026-12-28 | shelf: 30d | about: open-weights, model-choice, leaderboards, meta, qwen, coding-agents, vision, nvidia
- **What it says:** On 19 December Glimmer had 31 points on the Artificial Analysis Intelligence Index and Qwen4 24, first and second in that size. Raschka timed 4-bit versions on an Nvidia DGX Spark with 4,096-token prompts. Glimmer wrote 11.6 tokens a second and Qwen4 54.1, because Qwen4 uses only 3 billion parameters per token. With guessing ahead switched on (D1), they reached 27.9 and 88.7. Peak memory was then about 22 and 23 GiB, too tight for a 24 GB machine without a smaller file. He would try Glimmer first at this size, especially for coding. Four days later he wrote that both, and Nvidia's Nemotron Cascade 3, run well locally. Glimmer reads images and video but not audio.
- **Source:** Muse Glimmer 1.5 vs. Qwen4, https://sebastianraschka.com/blog/2026/muse-glimmer-1-5-vs-qwen4.html. Read in full. And https://sebastianraschka.com/blog/2026/three-great-local-llms-nemotron-cascade-qwen4-muse-glimmer.html; Unsloth's Glimmer guide, https://unsloth.ai/docs/models/muse-glimmer, for what it reads.
- **Kind:** measured speed (median of five runs on one machine), scores passed on from Artificial Analysis, and one expert's preference. The 24 GB remark is this file's.
- **Current?** Eight days old. Raschka's own pick at this size changed within two weeks. On a MacBook Pro the same two wrote 38 and 157 tokens a second (H3).
- **Find on page:** "highest score of any open-weight LLM under 40B", "54.1 tokens/s for Qwen4", "Merry Christmas", "Audio isn’t supported"

#### I7. Cohere says its free Transcribe 2 makes the fewest errors of any open transcription model on the main public tests, and a hosted copy costs about 9 cents an hour
- **Track:** status: current | by: Cohere; OpenAI | from: expert | published: 2026-12-07 | checked: 2026-12-28 | shelf: 30d | about: speech, open-weights, leaderboards, pricing
- **What it says:** On the seven public English sets of the Open ASR Leaderboard, Cohere reports 4.39% of words wrong for its 2-billion-parameter model, 3.45 points fewer than Whisper large-v3. A 450-million-parameter Nano version gets 5.22%. Both are free to use under Apache 2.0 and cover 14 languages, including Chinese, Japanese, Korean and Arabic. Through OpenRouter they cost $0.000025 and $0.00000833 per second of audio, or about $0.09 and $0.03 an hour. So run it yourself for privacy or because you already own the computer, not to save money. For other languages, OpenAI's Whisper large-v3-turbo lists 99, with a warning that it can write words nobody said.
- **Source:** Introducing Transcribe 2, https://cohere.com/blog/transcribe-2, takeaways and performance. And Whisper's model card, https://huggingface.co/openai/whisper-large-v3-turbo, limitations. Those sections read.
- **Kind:** measured by the maker on a public benchmark, and documented prices. The hourly sums and the advice are this file's.
- **Current?** Three weeks old. The public sets can be gamed ("Speech, voice and music", B2), and open models in general invent text on hard audio (B6 there), so check anything important against the recording.
- **Find on page:** "Transcribe 2 achieves a WER of 4.39%", "may include texts that are not actually spoken"

#### I8. Ollama, LM Studio, MLX and llama.cpp suit one person; vLLM is built to serve many at once
- **Track:** status: current | by: Ollama; LM Studio; vLLM project | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: inference, open-weights, apple, nvidia
- **What it says:** By default Ollama answers one request at a time per model, except on its Mac (MLX) engine, which picks a cautious number from the free memory. LM Studio is an app with a chat window for Mac, Windows and Linux; it runs models through llama.cpp or, on Apple chips, MLX. vLLM is mainly for Linux, with a separate version for Apple chips. A sensible sorting: LM Studio for a graphical app, Ollama for a quick start from the command line, MLX for Mac users who write Python, llama.cpp for the most control, and vLLM for a shared server.
- **Source:** Ollama FAQ, https://docs.ollama.com/faq, concurrent requests. LM Studio docs, https://lmstudio.ai/docs/app. vLLM quickstart, https://docs.vllm.ai/en/latest/getting_started/quickstart.html, prerequisites. Those parts read.
- **Kind:** documented, except the sorting, which is this file's opinion. The choice can also change a model's answers (F1).
- **Current?** Live pages read today.
- **Find on page:** "other backends default to 1", "LM Studio also supports running LLMs using Apple's MLX", "Apple Silicon GPU acceleration"

#### I9. On one small test model, an RTX 5090 writes about 2.4 times as fast as an M5 Max and 5 times as fast as a DGX Spark
- **Track:** status: current | by: llama.cpp project (Georgi Gerganov, Oleg Shulyakov and contributors) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: inference, apple, nvidia, chips, benchmarks
- **What it says:** With Llama 2 7B at 4 bits, tokens written per second were 290 on an RTX 5090, 186 on an RTX 4090, 158 on an RTX 3090, 179 on an M5 Ultra (80 graphics cores), 120 on an M5 Max (40), 66 on an M5 Pro (20), 57 on a DGX Spark and 32 on a plain M5. Reading the prompt differs more: about 14,000 tokens a second on the 5090, 3,200 on the M5 Max and 3,100 on the Spark. The catch is room. The 5090 has 32 GB and the Spark 128, and some of the Macs tested had 128 or 256.
- **Source:** Performance of llama.cpp on Apple Silicon M-series, https://github.com/ggml-org/llama.cpp/discussions/4167, table. Performance of llama.cpp on Nvidia CUDA, https://github.com/ggml-org/llama.cpp/discussions/15013, scoreboard without flash attention. Tables read.
- **Kind:** measured by users with a shared command but different software versions. The model is old and small, so a large one may rank the machines differently.
- **Current?** Live scoreboards read today.
- **Find on page:** "14073.41 ± 115.16", "3219.99"

#### I10. Local tools often start with a far shorter context than the model allows, which breaks long jobs
- **Track:** status: current | by: Ollama; Simon Willison | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: context, inference, open-weights, coding-agents
- **What it says:** Ollama's context page sets the default by graphics memory: 4,000 tokens below 24 GiB, 32,000 from 24 to 48, and 256,000 from 48 up. It says agents, web search and coding tools need at least 64,000. In August Willison found that Qwen3.8 27B used up LM Studio's default of 8,192 tokens just thinking, even on simple questions. Set the length yourself, and check it; `ollama ps` shows it.
- **Source:** Context length, https://docs.ollama.com/context-length. Read in full. And Qwen 3.8 27B is excellent, but it defaults to wildly overthinking things, https://simonwillison.net/2026/Aug/16/qwen-38-27b/. Read in full.
- **Kind:** documented, with one user's report.
- **Current?** Ollama's FAQ still gives a flat default of 4,096, so check your own copy. LM Studio's default may have changed since August.
- **Find on page:** "24 GiB VRAM: 4k context", "default context limit of 8,192 tokens"

#### I11. A thinking level left at its default turned a two-minute answer into a 21-minute one on a home machine
- **Track:** status: current | by: Simon Willison | from: outside | published: 2026-08-16 | checked: 2026-12-28 | shelf: 120d | about: open-weights, thinking, effort, qwen-3.8, meta
- **What it says:** Qwen3.8 27B defaults to its highest thinking level. One drawing took Willison 21 minutes and 22,276 thinking tokens; with thinking off it took 137 seconds. He got about 15 to 30 tokens a second on an M5 Max laptop and a DGX Spark. He advises starting at low or no thinking. There is a cost: he also had it build a small web tool, and the version made without thinking put boxes in the wrong place, while the one made with thinking worked.
- **Source:** Qwen 3.8 27B is excellent, but it defaults to wildly overthinking things, https://simonwillison.net/2026/Aug/16/qwen-38-27b/. Read in full.
- **Kind:** measured informally: one person, one try at each.
- **Current?** Unsloth says Muse Glimmer 1.5 also defaults to its highest level and suggests low or medium for quick questions (its guide is linked in I1).
- **Find on page:** "It took 21 minutes to generate"

#### I12. A downloaded model file can carry an outdated chat template, so a fix may mean downloading it again
- **Track:** status: current | by: Unsloth (Daniel Han) | from: outside | published: 2026-07-17 | checked: 2026-12-28 | shelf: 365d | about: gemma-4, open-weights, inference, google
- **What it says:** The chat template is the recipe that turns a conversation into the format the model was trained on. It is stored inside the model file. In July Google improved Gemma 4's template, and Unsloth replaced its Gemma 4 files. It said tool-call accuracy rose by up to 10% on some benchmarks. Users had to download again or supply the new template by hand; one still got errors either way. If tool calls fail or output looks odd, check the file's update notes and your software's version first.
- **Source:** Updated all with official Gemma chat template update, https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF/discussions/10. Read in full.
- **Kind:** reported, by the company that made the files, without test details. The last sentence is this file's advice.
- **Current?** The case is from July; the mechanism is general.
- **Find on page:** "increased tool call accuracy by up to 10%"

#### I13. Local model servers ask for no password by default, so putting one on a network takes deliberate protection
- **Track:** status: current | by: Ollama; LM Studio; llama.cpp project; vLLM project | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: security, inference, mcp, agents
- **What it says:** Ollama's local address needs no sign-in. LM Studio's needs none until you switch it on, which it recommends for any use beyond your own computer. llama.cpp's server has no key by default and answers only its own machine. It can also give a model tools that read and write files and run commands. Those are off by default, and it warns against them in untrusted settings. vLLM's key covers only some addresses; others still run the model without it. Keep a server on your own machine, or put a sign-in and a firewall in front of it.
- **Source:** Ollama, https://docs.ollama.com/api/authentication. LM Studio, https://lmstudio.ai/docs/developer/core/authentication and https://lmstudio.ai/docs/developer/core/server/serve-on-network. llama.cpp, https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md, options and tools. vLLM, https://docs.vllm.ai/en/latest/usage/security.html, API key limitations. Those parts read.
- **Kind:** documented, each maker on its own software. The last sentence is this file's advice.
- **Current?** Live docs read today.
- **Find on page:** "does not require authentication", "By default, LM Studio does not require authentication", "we recommend enabling authentication", "do not enable in untrusted environments", "but only for endpoints under the"

#### I14. Security researchers found serious holes in both Ollama and llama.cpp in 2026, so keep them updated and off the internet
- **Track:** status: current | by: Cyera Research (Vladimir Tokarev and others) | from: outside | published: 2026-05-05 | checked: 2026-12-28 | shelf: 120d | about: security, inference
- **What it says:** In May Cyera showed that three requests, with no password, could make an Ollama server copy parts of its memory into a file and send it out. That could include prompts and secret keys (CVE-2026-7482, severity 9.1 of 10). It counted about 300,000 Ollama servers open to the internet. In August it reported ten holes in llama.cpp, the engine inside many local tools, two of them rated 9.2. Five of the ten, including those two, were still unpatched when it last checked.
- **Source:** Bleeding Llama, https://www.cyera.com/blog/bleeding-llama-a-critical-memory-leak-in-the-worlds-most-popular-local-ai-platform. And Local AI Security Fragility, https://www.cyera.com/blog/local-ai-security-fragility-vulnerabilities-inside-the-engine-running-your-local-models. Both posts read, not the technical reports.
- **Kind:** reported, by the security company that found the holes and sells protection.
- **Current?** Ollama's hole has a fix. Whether llama.cpp's remaining ones have been closed since August was not checked. Cyera and Ollama disagree on whether Ollama is open to the network by default (see "Where sources disagree").
- **Find on page:** "Critical Unauthenticated Memory Leak", "five of the ten remained unpatched"

#### I15. Claude Code can run on a local model through Ollama, LM Studio or llama.cpp, but Anthropic does not support that
- **Track:** status: current | by: Anthropic; Ollama; LM Studio; Unsloth | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, open-weights, coding-agents, api
- **What it says:** Ollama offers `ollama launch claude`. LM Studio and llama.cpp also accept Claude Code's requests once the setting ANTHROPIC_BASE_URL points at them. Anthropic's page on gateways (servers that sit between Claude Code and a model) says it does not support using Claude Code with non-Claude models through any of them, and does not check other companies' gateways. So expect to fix problems yourself.
- **Source:** Other LLM gateways, https://code.claude.com/docs/en/llm-gateway. Claude Code, https://docs.ollama.com/integrations/claude-code. Use your LM Studio Models in Claude Code, https://lmstudio.ai/blog/claudecode (January 2026). How to Run Local LLMs with Claude Code, https://unsloth.ai/docs/basics/claude-code, for llama.cpp. Read.
- **Kind:** documented. The last sentence is this file's.
- **Current?** Live pages read today, except LM Studio's January post.
- **Find on page:** "support routing Claude Code to non-Claude models", "ollama launch claude", "Anthropic-compatible /v1/messages endpoint", "point Claude Code at llama-server"

#### I16. On a local model, Claude Code needs a context of about 64,000 tokens and must be told how long it is
- **Track:** status: current | by: Unsloth; Anthropic; Ollama | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, context, compaction, open-weights
- **What it says:** Unsloth says Claude Code sends about 23,000 tokens of instructions and tools before your first message. It recommends 65,536 or more; 40,960 works, but the chat is then shortened very often. Unsloth's own launcher has a `--lean` option that cuts the start to about 4,500 tokens and four tools. Ollama also says 64,000 or more. For a model name it does not know, Claude Code assumes a window of 1 million tokens, so it will not shorten the chat in time. Set CLAUDE_CODE_MAX_CONTEXT_TOKENS to the real length.
- **Source:** How to Run Local LLMs with Claude Code, https://unsloth.ai/docs/basics/claude-code, context section. And Model configuration, https://code.claude.com/docs/en/model-config, "Correct the window for a gateway or custom model ID". And https://docs.ollama.com/integrations/claude-code. Those parts read.
- **Kind:** documented. The token counts are Unsloth's and will vary with your plugins and CLAUDE.md.
- **Current?** Live pages read today. LM Studio's January advice to start at 25,000 looks too low now.
- **Find on page:** "about 23,000 tokens of its own instructions", "context assumed to be 1m tokens", "64k+ context window"

#### I17. The warning that Claude Code makes local models 90% slower applies to versions before 2.1.181
- **Track:** status: current | by: Anthropic; Unsloth | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, caching, inference
- **What it says:** Claude Code puts an identifying line at the very start of its instructions. Unsloth warns that the line changed with every request, so a local server could not reuse its stored work (C1) and ran 90% slower. Anthropic says this was so before version 2.1.181, and that the line now stays the same for the whole conversation when requests go to a custom address. Update Claude Code, or set CLAUDE_CODE_ATTRIBUTION_HEADER to 0.
- **Source:** Gateway compatibility guide, https://code.claude.com/docs/en/llm-gateway-protocol, "System prompt attribution block". And https://unsloth.ai/docs/basics/claude-code, "Fixing 90% slower inference". Those parts read.
- **Kind:** documented. The 90% is Unsloth's figure, with no test shown.
- **Current?** Unsloth's page still describes the old behavior.
- **Find on page:** "the block is stable for the lifetime of a conversation", "making inference 90% slower"

#### I18. Ollama's stand-in for the Claude API leaves out token counting, forced tool choice and cache markers
- **Track:** status: current | by: Ollama | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: api, claude-code, protocols, caching
- **What it says:** Ollama accepts requests written for Anthropic's Messages API. It lists as unsupported the token-counting address, `tool_choice`, `cache_control` markers, request metadata, batches, citations and PDF input. Images must be sent as data, not links. A thinking budget is accepted but not enforced. A program that relies on any of these may behave differently on a local model.
- **Source:** Anthropic compatibility, https://docs.ollama.com/api/anthropic-compatibility, "Not supported" and "Partial support". Those sections read.
- **Kind:** documented. The last sentence is this file's.
- **Current?** Live page read today. Ollama still reuses stored work by itself; only the markers that control it are missing.
- **Find on page:** "Forcing specific tool use or disabling tools"

#### I19. In one developer's trials, having Claude hand coding to a small local model passed less often and used more Claude than doing it directly
- **Track:** status: partly | by: Vaibhav Jain | from: expert | published: 2026-10 | checked: 2026-12-28 | shelf: 365d | about: coding-agents, subagents, delegation, open-weights, claude-code, opus-5.5, qwen, nvidia
- **What it says:** Claude Opus 5.5 led in every trial. On five small tasks run three times each, doing the work directly passed all 15 hidden checks. Handing it to a compressed Qwen3-Coder 30B passed 12 and 14 of 15 in two arrangements, a gap that could be chance. Each success cost $0.136 of Claude at list prices directly, against $0.199 to $0.214. On 15 other tasks with a strict output format, again run three times each, direct work passed 45 of 45, a Nemotron Cascade 2 helper 12 of 45 and Qwen3-Coder none. The format explains part of that: of 36 files rejected only for renamed parameters, 19 would have passed.
- **Source:** Beyond Benchmarks: Can Small Open-Weight Models Get Real Coding Work Done?, https://arxiv.org/html/2610.34241. Abstract, second study, cost and limits sections read.
- **Kind:** measured. Preprint by one independent author, on small made-up tasks written with AI help. In the second study, 16 sessions stopped by a spending limit were replaced; counted as failures, the scores are 37 and 8 of 45.
- **Current?** The local models tested are older than Muse Glimmer 1.5 and Qwen4, and no re-test was found.
- **Find on page:** "direct coding passed 15/15", "A Qwen3-Coder worker passed 0/45"

#### I20. In one company's case study, caching made Claude cheaper per token than its own servers, though the servers still won on total cost when shared
- **Track:** status: partly | by: Sheng-Wei Peng, Yi-Hsun Lin, Yi-Pei Lee | from: expert | published: 2026-07-13 | checked: 2026-12-28 | shelf: 365d | about: pricing, caching, coding-agents, opus-4.8, zhipu, open-weights
- **What it says:** One developer worked for 28 days with Claude Opus 4.7 and 4.8 in Claude Code, then 28 days with compressed GLM-5.1 and 5.2 in OpenCode on Nvidia servers. With 99.3% of input read from cache, Claude's real price was $0.57 per million tokens, against $2.83 for the shared servers. Counting labor and everything else, the servers still cost 40.1% less when shared with others, but 43.8% more when reserved for this work. With the local setup, 74.9% of code changes were fixes, against 45.9% with Claude.
- **Source:** Inference Economics of Enterprise Coding Agents, https://arxiv.org/abs/2607.13080. Abstract only.
- **Kind:** measured. Preprint: one developer, not randomized, with a different agent program in each period, and Taiwan costs. These are data-center servers, not a personal computer.
- **Current?** The models have been replaced and no re-test was found. The two lessons, that cache prices and how busy the hardware is decide the result, should last.
- **Find on page:** "effective \$0.57 per million tokens", "74.9% versus 45.9%"

#### I21. Ollama and LM Studio say prompts to local models stay on your machine, but both apps also offer cloud models
- **Track:** status: current | by: Ollama; LM Studio | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: privacy, inference
- **What it says:** Ollama says it does not see local prompts, may collect limited data such as app version and request counts, and does not keep cloud prompts after answering. A model name ending in `:cloud` runs on its servers, and some examples in its Claude Code guide use one. Setting OLLAMA_NO_CLOUD=1 turns the cloud off, along with web search. LM Studio says local chats and documents never leave the device. It does receive model searches, downloads and update checks, and says cloud requests are not kept.
- **Source:** Ollama privacy policy, https://ollama.com/privacy, FAQ, https://docs.ollama.com/faq, and Claude Code guide, https://docs.ollama.com/integrations/claude-code. LM Studio app privacy policy, https://lmstudio.ai/app-privacy. Relevant parts read.
- **Kind:** documented. The companies' own statements; no outside check of what the apps send was found.
- **Current?** Ollama's policy is dated March 2026 and LM Studio's 19 October 2026.
- **Find on page:** "We don’t see your prompts or data when you run locally", "OLLAMA_NO_CLOUD=1", "everything is saved locally on your device"

#### I22. Claude Code on a local model is not fully offline: before fetching a web page it still sends the site's name to Anthropic
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-code, privacy, open-weights
- **What it says:** The web fetch tool checks each site name (not the full address or the page) against a blocklist at api.anthropic.com, whichever company's model you use. The setting `skipWebFetchPreflight: true` turns this off, and the blocklist protection with it. CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC stops usage data, error reports and update checks, but not this check. For private work, use both settings and limit which sites Claude may fetch.
- **Source:** Data usage, https://code.claude.com/docs/en/data-usage, telemetry, default behaviors and WebFetch sections. And Environment variables, https://code.claude.com/docs/en/env-vars, that setting's row.
- **Kind:** documented. The page does not discuss local models by name; the advice is this file's and was not tested.
- **Current?** Live pages read today.
- **Find on page:** "Only the hostname is sent", "This check runs regardless of which model provider you use", "to disable nonessential network traffic"

## Not covered

- **How the closed labs serve their own models.** Anthropic, OpenAI and Google publish almost nothing on this. Anthropic says Opus 5.5 needs less computing to serve than Opus 5, without saying how.
- **How many people run AI on their own machines.** A search found small surveys and anecdotes, no sound measurement.
- **Today's fast modes, measured by outsiders,** and whether 4-bit versions of the very largest models hold up on long agent work. No good test of either was found.
- **Pruning and sparsity beyond G4,** models with weights near 1.58 bits, and the research on running models larger than a device's memory: papers were seen but not weighed. What the tools now offer is in I3.
- **Which small open model writes best,** and how the newest ones do on long coding jobs on a laptop. Beyond Epoch's one task (H3), only makers' scores and one reviewer's impressions were found.
- **When a personal computer pays for itself against an API.** No study with a stated method was found.
- **Whose compressed files are best.** Unsloth and the ISTA group dispute each other's tests. Only Unsloth's side was read.
- **How the local tools compare in speed today.** The one Mac test read, from March, used an Ollama engine that has since changed, so it was left out. No readable test of vLLM against Ollama with many users was found.
- **FlashAttention,** the 2022 method that made exact attention faster by moving less data, is under "Transformers, tokens and context windows", D1.
- **Several papers here were read only as abstracts;** each Source line says so.
