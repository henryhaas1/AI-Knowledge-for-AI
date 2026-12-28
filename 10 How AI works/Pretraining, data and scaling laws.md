# Pretraining, data and scaling laws

What goes into the big first training run of a language model: where the text comes from and how it is cleaned, how much of it is written by other models, how much compute and money it takes, and the rules that let a lab predict the result. Lawsuits and licences are in "Copyright, licensing and training data"; chips in "AI chips and the supply chain"; the training that comes afterwards in "Post-training - RLHF, constitutional AI and reinforcement learning"; planted poison in "Prompt injection, jailbreaks and poisoned data"; whether labs should slow down in "AI improving AI and pacing the frontier".

## In short

As of 2026-12-28.

- **What it is and what it has achieved.** Pretraining makes a model guess the next token (a word or piece of one) over trillions of tokens. The score is called loss, or log-perplexity: lower means better guesses. OpenAI links falling loss to coherent text in GPT-2, fluent chat in GPT-3.5, useful step-by-step reasoning in GPT-4, and new maths and cybersecurity abilities in its newest models (A1). In small controlled tests, a better pretrained model also gained more from the reinforcement learning that follows (A2).
- **Loss is predictable, abilities are less so.** Loss falls along smooth curves as model, data and compute grow, so small runs can forecast big ones (B1, B5). No source here shows anyone reliably naming in advance which abilities will appear (B7, B8). The gains also get steadily more expensive (B6).
- **The famous "20 tokens per parameter" rule is a reference point, not a recipe.** It is the cheapest way to train, if fresh data is unlimited. A model that will serve many users should be smaller and trained on more text (B2, B4).
- **Good data is a main lever.** In small-model tests, better public data sets gave about three times the efficiency gain that better model designs did (G1). Strong filtering helped a 7B model a great deal (C5), but one study of small models found that when data is scarce and compute plentiful, unfiltered text wins (C6). Labs still filter.
- **Public text may run short, but no source found says it has run out.** A 2024 forecast put full use of public human text between 2026 and 2032 if data sets kept growing (D1). In tests, up to four passes over the same text cost almost nothing, and far more can do harm (D3). Repeating even a small part very many times hurt a small model badly (D4). By August 2026 about a quarter of crawlable web pages held some AI-written or AI-edited text (D2).
- **Synthetic text works best as a supplement.** Rewriting real pages and mixing them with originals speeds training in several studies, with a ceiling in at least one (E1, E2). "Model collapse" appears when model output replaces real data, and is mostly avoided or milder when real data is kept (E3).
- **Do not quote a run's price as a model's cost.** Epoch AI estimates that final runs were roughly 10 to 23% of research compute spending at three companies in 2024 and 2025 (F4). DeepSeek's $5.6 million covers one run at an assumed rental price (F3). No lab was found to have published the dollar cost of a 2026 frontier pretraining run.
- **Do not use training compute to rank models.** Anthropic says most Claude models released in 2026 used under 10^26 operations, while Epoch AI estimates GPT-6 Astra at about nine times that figure (F1, F2).
- **Pretraining did not stall, but how fast it is improving is contested.** On a test set of its own code, OpenAI's loss fell roughly 4 to 10 times faster in 2026 than in 2022 to 2025, with no matching jump in benchmark scores (H1, H2). Loss also barely registers what reinforcement learning adds (H3).
- **What a model reads shapes how it behaves.** Filtering reduced one rare kind of bad behaviour in Anthropic's test models but did not clearly change its other agent safety tests (I6). For dangerous knowledge, filtering a text model is harder to undo than later safety training, but it does not stop the model using text put in front of it (I1). In protein models it was undone for about $80 of computing (I4).
- **What this means when using Claude.** Filtering of Opus 5.6's training text aimed at documents on AI control and safety tests and also took out some criticism of Anthropic, so look those subjects up instead of trusting its memory (I8). Opus 5.6 also hands requests about pretraining research to Opus 5.5; Sonnet 5.6 does not, but both were trained to know less about the subject (I10).

## Where sources disagree

**Is falling loss real progress?** OpenAI's chief scientist treats loss as a key measure of a model's general intelligence, while listing its limits (H1). METR's staff did not agree among themselves: the 2026 speed-up could be real, could be overfitting to one test set, or could matter less than benchmarks (H2). Jared Kaplan of Anthropic finds loss useful for research but blind to reinforcement learning (H3). One small preprint suggests AI-written code in the labs' own test sets could flatter the curve (H2). METR names what would help settle it: loss on other held-out text, ideally from before 2022 and kept by a third party, the dates runs ended, and how compute and labour grew.

**Will pretraining run out of road?** Ilya Sutskever says data is finite, so the field must turn to a changed kind of pretraining, reinforcement learning or something else (H4). Richard Sutton expects systems that learn from experience, which could overtake language models (H5). Dario Amodei says pretraining still gives gains and reinforcement learning scales the same way (H6). Each leads a company or a research programme that depends on his answer. The 2026 loss curves count against a stall so far; they say nothing about where the data limit is.

**Can new abilities be predicted from scale?** Anthropic researchers in 2022, and Jason Wei, say abilities can appear abruptly (B7). A Stanford team says many jumps come from all-or-nothing scoring (B8). Both can be right: the smooth measure exists, but nobody in these sources used one to forecast a useful ability in advance. A public forecast of named abilities, made before a large run, would settle it.

**How fast do algorithms improve?** Epoch's 2024 estimate is a halving of needed compute about every eight months (G2). An MIT-led team could reproduce only a small part of that at small scale and credits a few ideas whose advantage grows with scale (G3). Others credit data (G1). Repeating the test of removing ideas one at a time, at much larger compute, would settle it.

**Filter hard or keep everything?** A 2024 contest found strong filtering best at 7B parameters (C5). A 2026 study predicts that unfiltered text wins at very high compute (C6). Marin keeps poor text but uses little of it (C7). The amount of compute per token of available data probably decides.

**When does value-shaping text have to be added?** One team got most of the benefit from the last tenth of base training. Another found that adding it only at the end was clearly weaker (I9). They used different methods, sizes and tests, so a direct comparison is still needed.

**Should AI-related text be filtered out?** Anthropic recommends it for high-risk categories, most strongly for prompt injections and planted poison (I6). One critic, Antra Tessera, says a developer has a conflict of interest in deciding which AI-written complaints its models may read. She would leave such text alone, or at least have an outside auditor check what is removed (I8).

## Findings

### A. What pretraining is and what it has done

#### A1. OpenAI ties each jump in its models' abilities to one falling number, the pretraining loss
- **Track:** status: current | by: OpenAI (Jakub Pachocki) | from: expert | published: 2026-11-22 | checked: 2026-12-28 | shelf: 365d | about: pretraining, scaling, openai, history
- **What it says:** Pretraining trains a predictor on a huge body of text; later steps such as reinforcement learning draw out what it learned. OpenAI has tracked how well models predict unseen text for years. GPT-2 could write coherent paragraphs, GPT-3 could learn a task from a few examples, GPT-3.5 (log-perplexity about 0.99) could chat, and GPT-4 (about 0.91) could use step-by-step reasoning. Below 0.8 came new abilities in maths and cybersecurity. He stresses that nobody knew beforehand which abilities would come at which number.
- **Source:** Perplexity and Intelligence, https://openai.com/index/perplexity-and-intelligence/. Read in full, except the chart.
- **Kind:** measured, with opinion. The chief scientist's account of his own company's models, on a private test set made from its own code.
- **Current?** Published in November 2026. The history is widely accepted; how much the number means is contested (H2, H3).
- **Find on page:** "the first model capable of consistently formulating coherent paragraphs"

#### A2. In a chess testbed, better-pretrained models gained more from reinforcement learning
- **Track:** status: current | by: Jingyan Shen, Pavel Izmailov and others | from: expert | published: 2026-07-17 | checked: 2026-12-28 | shelf: 365d | about: pretraining, rl, post-training, scaling
- **What it says:** Models of 5 million to 1 billion parameters (the adjustable numbers inside a model) went through all three stages: pretraining on human games, tuning on worked reasoning, then reinforcement learning on puzzles. For a given amount of reinforcement learning, the final score was well predicted by pretraining loss. Improvement during reinforcement learning also got faster roughly in line with pretraining tokens. A 1B model trained on maths text showed the same pattern.
- **Source:** Understanding Reasoning from Pretraining to Post-Training, https://arxiv.org/abs/2607.16097. Abstract only.
- **Kind:** measured. Preprint; small models in a controlled setting.
- **Current?** New in 2026. It fits the labs' practice of continuing to improve pretraining, but was not shown at frontier size.
- **Find on page:** "well-predicted from the pretraining loss"

### B. Scaling laws

#### B1. Loss falls along a smooth power law as model size, data and compute grow
- **Track:** status: current | by: OpenAI (Jared Kaplan, Sam McCandlish and others) | from: expert | published: 2020-01-23 | checked: 2026-12-28 | shelf: 365d | about: scaling, pretraining
- **What it says:** A language model's loss drops in a regular way as each of the three grows, some trends holding over more than seven orders of magnitude (factors of ten). Plotted on logarithmic scales the curve is close to a straight line, so a lab can fit it on small runs and estimate a large one before paying for it. Details such as width and depth mattered little within a wide range. As a rule of thumb, training takes about 6 operations per parameter per token.
- **Source:** Scaling Laws for Neural Language Models, https://arxiv.org/abs/2001.08361, abstract; the rule of thumb from Lilian Weng's review, https://lilianweng.github.io/posts/2026-06-24-scaling-laws/.
- **Kind:** measured. Preprint by a lab on its own models.
- **Current?** The curve still guides planning (B5). The paper's advice on how to split compute between model and data was overturned (B2).
- **Find on page:** "some trends spanning more than seven orders of magnitude"; "predictably as we scale up model size"

#### B2. Chinchilla: for a fixed training budget, grow the model and the data together
- **Track:** status: partly | by: Google DeepMind (Jordan Hoffmann and others) | from: expert | published: 2022-03-29 | checked: 2026-12-28 | shelf: 365d | about: scaling, pretraining, compute | see: B4, D3
- **What it says:** From more than 400 training runs, the authors found that doubling a model's size calls for doubling its training tokens. To prove it they trained Chinchilla (70 billion parameters, 1.4 trillion tokens, or about 20 tokens per parameter) with the same compute as the earlier Gopher (280 billion parameters). Chinchilla won across a wide range of tests. The 2020 advice (B1) had been to grow the model much faster than the data.
- **Source:** Training Compute-Optimal Large Language Models, https://arxiv.org/abs/2203.15556, abstract; token counts from Weng's review (B1).
- **Kind:** measured. Preprint by the lab that built both models.
- **Current?** It holds for training cost alone, with unlimited fresh data. Serving costs (B4) and repeated data (D3) both change the answer.
- **Find on page:** "for every doubling of model size the number of training tokens"

#### B3. Chinchilla's rule survived a check that found one of its three fits was wrong
- **Track:** status: current | by: Epoch AI (Tamay Besiroglu and others); Tim Pearce and Jinyeop Song | from: expert | published: 2024-04-15 | checked: 2026-12-28 | shelf: never | about: scaling, pretraining
- **What it says:** Epoch rebuilt the data from the paper's charts. The third fitting method disagreed with the other two and claimed precision that would have needed over 600,000 experiments, when fewer than 500 were likely run. A corrected fit agreed with the other two. A separate paper found that much of the gap with the 2020 advice came from that study using small models and leaving some parameters out of its count. The wider lesson: small choices in fitting can move a scaling law a long way once it is extended to large sizes.
- **Source:** Chinchilla Scaling: A replication attempt, https://arxiv.org/abs/2404.10102; Reconciling Kaplan and Chinchilla Scaling Laws, https://arxiv.org/abs/2406.12907. Abstracts only.
- **Kind:** measured. Re-analysis of numbers read off charts, and a simulation.
- **Current?** A correction to the record; Weng's June 2026 review accepts both papers.
- **Find on page:** "report implausibly narrow confidence intervals"; "Kaplan counting non-embedding rather than total parameters"

#### B4. A model that will serve many users should be smaller and trained longer than Chinchilla says
- **Track:** status: current | by: MosaicML (Nikhil Sardana, Jonathan Frankle and others) | from: expert | published: 2023-12-31 | checked: 2026-12-28 | shelf: 365d | about: scaling, pretraining, inference
- **What it says:** Chinchilla counts only the cost of training. Once the cost of answering users is added, a developer expecting around a billion requests should train a smaller model on more text. In 47 test models, quality kept rising up to 10,000 tokens per parameter. Laws fitted only at ordinary ratios overstate how much the extra tokens help out there.
- **Source:** Beyond Chinchilla-Optimal, https://arxiv.org/abs/2401.00448. Abstract only.
- **Kind:** measured. Peer-reviewed (ICML 2024); small models.
- **Current?** Matches practice as described by others: Patel and Han say frontier models are trained up to 100 times past the Chinchilla point (G1).
- **Find on page:** "should train models smaller and longer than Chinchilla-optimal"

#### B5. An open team published its loss forecast before a large run and finished slightly better than predicted
- **Track:** status: current | by: Open Athena / Marin (Larry Dial) | from: expert | published: 2026-11-09 | checked: 2026-12-28 | shelf: 365d | about: scaling, pretraining, forecasts, open-weights
- **What it says:** Four small runs were used to forecast one about 300 times larger, a 535-billion-parameter model. The run tracked the forecast to about 65% of the way, then pulled ahead after the team lengthened the inputs and improved the data mix. It ended at a loss of 1.982 against 2.039 predicted. Of one late improvement, 0.02 came from a test set that had leaked into the training data.
- **Source:** Architecture Decisions for Marin 535B-A23B, https://openathena.ai/blog/marin-535b-architecture/, scaling ladder section and Figure 21. Those parts read.
- **Kind:** measured. The team's own run, with an unusually open record.
- **Current?** Recent. Because the recipe changed midway, it is not a clean test of the law. Two 2026 warnings for such forecasts: small runs should repeat data as often as the big one will (Microsoft, C4 source), and laws fitted at a single ratio of tokens to parameters extend badly to others (https://arxiv.org/abs/2605.08541, abstract only).
- **Find on page:** "finishing at 1.982 against a forecast of 2.039"

#### B6. Scaling laws also mean steeply diminishing returns
- **Track:** status: current | by: Toby Ord (Oxford) | from: expert | published: 2025-01-13 | checked: 2026-12-28 | shelf: 365d | about: scaling, compute
- **What it says:** Ord points out that straight lines on logarithmic charts hide how shallow the slope is. On the 2020 compute chart, halving the loss from 6 to 3 takes about a million times more compute. Better algorithms lower the starting cost, in his view, without changing how fast the cost of further gains climbs.
- **Source:** The Scaling Paradox, https://www.tobyord.com/writing/the-scaling-paradox. Main argument read.
- **Kind:** opinion. Arithmetic on a published chart.
- **Current?** The arithmetic holds. OpenAI's reply, in effect, is that small drops in loss near the floor bring large gains in ability (A1), so loss may be the wrong yardstick for value.
- **Find on page:** "there are extreme diminishing returns"

#### B7. [Disputed] Overall loss is predictable, but particular abilities can appear abruptly
- **Track:** status: disputed | by: Anthropic (Deep Ganguli, Jared Kaplan, Jack Clark and others) | from: anthropic | published: 2022-02-15 | checked: 2026-12-28 | shelf: 365d | about: scaling, pretraining, evals | see: B8
- **What it says:** The paper's example is GPT-3 adding three-digit numbers: right under 1% of the time in models below 6 billion parameters, 8% at 13 billion and 80% at 175 billion. Some abilities stay unknown until someone tries the right prompt, so a developer can release a model without knowing all it can do. The authors also argued that predictable loss makes big runs a safer investment, which drives the race.
- **Source:** Predictability and Surprise in Large Generative Models, https://arxiv.org/pdf/2202.07785, sections 2 and 3. Read in part. Jason Wei makes the related case that exact answers are what users want: https://www.jasonwei.net/blog/common-arguments-regarding-emergent-abilities.
- **Kind:** opinion, built mostly on others' published results. Peer-reviewed (FAccT 2022).
- **Current?** Smooth loss is accepted. Whether the jumps are real or made by the scoring is disputed (B8).
- **Find on page:** "three digit addition is performed accurately less than 1%"; "metrics like exact match are what we ultimately want"

#### B8. [Disputed] Many sudden jumps vanish when the same answers are scored more finely
- **Track:** status: disputed | by: Stanford (Rylan Schaeffer, Brando Miranda, Sanmi Koyejo) | from: expert | published: 2023-04-28 | checked: 2026-12-28 | shelf: 365d | about: scaling, evals, benchmarks | see: B7
- **What it says:** All-or-nothing scoring can make steady improvement look like a switch being flipped. Scoring the same outputs with partial credit showed smooth, predictable change in GPT-3 family models and across a large set of published tests. The authors could also manufacture fake "emergence" in image models by choosing the metric.
- **Source:** Are Emergent Abilities of Large Language Models a Mirage?, https://arxiv.org/abs/2304.15004. Abstract only.
- **Kind:** measured. Re-analysis and small experiments on older models.
- **Current?** The scoring effect is real. It does not show that anyone can say in advance what a new model will do, which is Wei's reply (B7).
- **Find on page:** "alleged emergent abilities evaporate with different metrics"

### C. What goes into the data

#### C1. GPT-6 Astra was trained on over 10 trillion text tokens, including synthetic data from earlier GPT models and user data
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-09-02 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, gpt-6-astra, openai, eu, privacy
- **What it says:** A summary required by EU law ticks the top size boxes: more than 10 trillion text tokens, a billion images, and a million hours each of audio and video. Sources include Common Crawl (a public copy of much of the web), OpenAI's own crawler, private third-party data, ChatGPT and Codex use subject to privacy settings, work by hired professionals, and synthetic data from models including GPT-5.4, 5.5 and 5.6.
- **Source:** Public Summary of Training Content for GPT-6 Astra, https://cdn.openai.com/pdf/gpt-6-astra-eu-ai-act-public-summary-of-training-content.pdf. Read in full.
- **Kind:** documented. The company describing itself; no exact sizes or shares. It covers all training, not only pretraining.
- **Current?** Version 1, said to cover later releases of the same model too.
- **Find on page:** "including GPT-5.6, GPT-5.5"

#### C2. Claude's training mix is public web text, bought and public data sets, some user data and synthetic data, with no sizes given
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: data, pretraining, opus-5.6, sonnet-5.6, privacy
- **What it says:** For Opus 5.6 and Sonnet 5.6, user data means feedback and bug reports, or data users have explicitly allowed for training. The synthetic data was generated by other models. Text was deduplicated and sorted by classifiers. Anthropic's crawler, ClaudeBot, is designed to follow site owners' robots.txt instructions and not to enter pages behind passwords or logins.
- **Source:** Claude Opus 5.6 and Sonnet 5.6 System Card, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 1.1. Section read.
- **Kind:** documented. The maker's description, with no quantities.
- **Current?** The newest Claude card found. What was filtered out is in I8. How to turn off training on your chats is in "Privacy, data and safety".
- **Find on page:** "general-purpose web crawler called ClaudeBot"

#### C3. Google says it filters repetitive AI-written web text out of Gemini 4's pretraining data
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2026-10-13 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, gemini-4-argon, google, privacy
- **What it says:** The Gemini 4 Argon card lists web text, code, images, audio and video, along with licensed, user and synthetic data. Processing includes removing duplicates and honouring robots.txt. The safety report adds that pretraining data is filtered for child abuse material, personal information and low-trust sites, and for low-quality repeated patterns in AI-written pages.
- **Source:** Gemini 4 Argon model card, https://deepmind.google/models/model-cards/gemini-4-argon/; Gemini 4 safety report, https://deepmind-media.storage.googleapis.com/gemini/gemini_4_safety_report.pdf. Data sections read.
- **Kind:** documented. The maker's description, with no sizes or shares.
- **Current?** Dated October 2026. Google removes poor AI-written pages while adding synthetic data it generates itself: the difference is control over quality.
- **Find on page:** "and generated synthetic data"; "repeated patterns from AI-generated content"

#### C4. Microsoft pretrained a 2.8-trillion-parameter model on 50 trillion tokens without copying other models' output
- **Track:** status: current | by: Microsoft AI | from: expert | published: 2026-10-15 | checked: 2026-12-28 | shelf: 365d | about: pretraining, data, compute, mixture-of-experts, microsoft
- **What it says:** MAI-Base-2 uses 80 billion of its parameters for any one token. It trained for 38 days in August and September 2026 on 16,000 GB200 chips, which works out at about 14.6 million chip-hours. The chips delivered 21% of their theoretical peak. The 50 trillion tokens include repeats, and image-and-text data made up 18%. By Microsoft's own curves the recipe needs 4.2 to 12.3 times less compute than DeepSeek-V4-Pro's base model to reach the same loss.
- **Source:** Frontier Pre-training at Microsoft AI, https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/. Read in full. The chip-hours are the editor's multiplication.
- **Kind:** measured. A company testing its own model on tests it partly built; not replicated. "Organic data" here means no distillation (training on a rival's output); the page does not rule out all synthetic data.
- **Current?** The most detailed 2026 account found of a run this size. No dollar cost given. A startup, Magic, claims about 50 times less compute than the same DeepSeek model, on private tests and with nothing released (https://magic.dev/blog/pretraining).
- **Find on page:** "16k GB200 GPUs over 38 days"; "4.2–12.3x more FLOPs-efficient"

#### C5. In a controlled contest, throwing away most of the web made a much better small model
- **Track:** status: current | by: DataComp-LM consortium (Jeffrey Li and others) | from: expert | published: 2024-06-17 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining | see: C6
- **What it says:** The best recipe removed non-English and broken pages, then duplicates, then used a simple classifier to keep the top 10% of what remained: 1.4% of the original documents. A 7B model trained on the result scored 64% on MMLU, a broad knowledge test. That was 6.6 points above the best previous model built on open data, with 40% less compute.
- **Source:** DataComp-LM, https://arxiv.org/pdf/2406.11794, abstract, section 4 and Figure 4. Those parts read.
- **Kind:** measured. Controlled experiments up to 7B parameters. The authors note weaker results on code and maths.
- **Current?** Model-based filtering remains common practice; the recipe is from 2024. C6 suggests the best amount of filtering shrinks as compute grows.
- **Find on page:** "to keep the top 10% of documents"

#### C6. With enough compute, unfiltered web text beat filtered text in a study of small models
- **Track:** status: current | by: Stanford (Christopher Mohri, John Duchi, Tatsunori Hashimoto) | from: expert | published: 2026-05-19 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, scaling | see: C5
- **What it says:** On a small pool of about 670 million tokens repeated many times, models of 330 million parameters and up, once trained long enough, did better with everything than with any of five filtered versions. Filtering leaves less to learn from. Large enough models even gained from documents with their words shuffled. Extending the trend, the authors expect the full 240-trillion-token pool could beat one standard filter at around 10^30 operations. That is about a thousand times Epoch's estimate for GPT-6 Astra (F1).
- **Source:** A Bitter Lesson for Data Filtering, https://arxiv.org/html/2605.19407. Main sections read.
- **Kind:** measured. Preprint; the 10^30 figure is a very long extrapolation from models up to 7B parameters.
- **Current?** Not contradicted by anything found, but it applies when compute is plentiful and data scarce. The authors expect filtering to matter whenever compute is the limit.
- **Find on page:** "the best data filter is no data filter"

#### C7. An open 535B run gave poor text less weight instead of deleting it, and used about 25% known AI-made data
- **Track:** status: current | by: Open Athena / Marin (Will Held) | from: expert | published: 2026-11-05 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, open-weights
- **What it says:** Documents were grouped by topic and quality, then mixed by weight: the best might be repeated 10 times and the worst barely used. Mixtures were compared in small runs. Held says a healthy share of natural text is probably enough to avoid trouble. He also warns that newer web crawls are heavily AI-written, and that AI text confuses the classifiers used to judge quality.
- **Source:** Scaling Marin's Open LLM Pre-Training, https://openathena.ai/blog/scaling-marins-open-llm-pre-training/. Data sections read.
- **Kind:** documented. The team's account, in an edited talk.
- **Current?** Describes a run finished in November 2026.
- **Find on page:** "Around 25% of our data is known AI-generated"

#### C8. A fact seen in only one wording may be memorized yet impossible to recall
- **Track:** status: current | by: Zeyuan Allen-Zhu and Yuanzhi Li | from: expert | published: 2023-09-25 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, fine-tuning, accuracy
- **What it says:** On made-up biographies, models could answer questions about a person only if pretraining had shown the facts in varied forms: paraphrased, reordered or translated. Without that variety, a model could memorize the text and still score 0% on questions, and later training on instructions did not repair it.
- **Source:** Physics of Language Models: Part 3.1, https://arxiv.org/abs/2309.14316. Abstract only.
- **Kind:** measured. Preprint; artificial data and mostly small models.
- **Current?** Helps explain why rewritten data works (E1) and why models are weak on rare facts. Not re-tested on 2026 frontier models in anything found.
- **Find on page:** "knowledge may be memorized but not extractable"

### D. Data limits

#### D1. A 2024 forecast has training sets reaching the size of all public human text between 2026 and 2032
- **Track:** status: current | by: Epoch AI (Pablo Villalobos and others) | from: expert | published: 2024-06 | checked: 2026-12-28 | shelf: 365d | about: data, scaling, forecasts
- **What it says:** The authors estimate 510 trillion tokens on the indexed web. After allowing for quality and some repeats, the usable stock comes to about 320 trillion, with a 95% range from 65 to 1,700 trillion. If growth continued, training sets would match it around 2028. They name synthetic data, other kinds of data and better data efficiency as ways on.
- **Source:** Will We Run Out of Data?, https://arxiv.org/pdf/2211.04325, sections 2.2 to 2.5 (revised June 2024; first posted 2022).
- **Kind:** opinion. A model-based forecast with very wide ranges.
- **Current?** The window has opened and no source found says the stock is used up. The International AI Safety Report 2026 gives a far smaller 10 trillion tokens of high-quality public text, with models already near it (https://arxiv.org/pdf/2602.21012). The two count different things.
- **Find on page:** "The median exhaustion year is 2028"

#### D2. About a quarter of crawlable web pages contained AI-written or AI-edited text by August 2026
- **Track:** status: current | by: University of Washington, UC Berkeley and others (Adam Visokay, Tyler McCormick and others) | from: expert | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: data, pretraining, misinformation
- **What it says:** From 5.1 million pages collected from 2019 to 2026, corrected for detector mistakes, the estimate is about 24% (95% interval 22.9 to 24.4). The share has risen 8.1 points a year since January 2025, against 4.6 points a year in the two years before. Most of the rise comes from sites on the edge of the web. This is the raw pool that training filters draw on.
- **Source:** The Uneven Rise of AI-Generated Web Content, https://arxiv.org/html/2610.36631v1, results. Those parts read.
- **Kind:** measured. Preprint; depends on AI detectors, one of whose makers gave free access. A page counts even if only part of it was AI-edited.
- **Current?** Newest estimate found. It says nothing about the share in any lab's filtered data.
- **Find on page:** "95% credible interval 22.9-24.4"

#### D3. Four passes over the same text cost almost nothing, but far more can do harm
- **Track:** status: current | by: Niklas Muennighoff and others; Cornell (Justin Lovelace, Kilian Weinberger and others) | from: expert | published: 2026-05-02 | checked: 2026-12-28 | shelf: 365d | about: data, scaling, pretraining
- **What it says:** Chinchilla assumes every token is new. A 2023 study of about 400 runs found that up to four passes over limited data gave nearly the same loss as all-new data, and that the value of extra compute eventually falls to zero as repeats pile up. A 2026 study goes further: past some point repeats do harm, and the compute is better spent on a bigger model. A strong setting of weight decay (which holds parameters small) cut the size of that penalty by about 70%.
- **Source:** Prescriptive Scaling Laws for Data Constrained Training, https://arxiv.org/abs/2605.01640; Scaling Data-Constrained Language Models, https://arxiv.org/abs/2305.16264. Abstracts only.
- **Kind:** measured. COLM 2026 and NeurIPS 2023; far below frontier size (up to 9 billion parameters in the 2023 study).
- **Current?** The two agree on the first few passes. The tipping point depends on model size and settings, so there is no single safe number of passes.
- **Find on page:** "further repetition is counterproductive"; "up to 4 epochs of repeated data yields negligible changes"

#### D4. In a 2022 test, repeating 0.1% of the training data 100 times made a model perform like one half its size
- **Track:** status: partly | by: Anthropic (Danny Hernandez, Tom Brown and others) | from: anthropic | published: 2022-05-21 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, scaling, interpretability | see: D3
- **What it says:** Most of the text was unique and a small part was repeated many times. That took an 800-million-parameter model down to the level of a 400-million one, though 90% of the tokens it trained on were still unique. A middle range of repeats did the most damage, and loss on new text could rise partway through training. Copying, and the internal parts linked to generalizing, suffered most. The authors suspect that memorizing the repeats uses up much of the model.
- **Source:** Scaling laws and interpretability of learning from repeated data, https://www.anthropic.com/research/scaling-laws-and-interpretability-of-learning-from-repeated-data. Abstract only.
- **Kind:** measured, on small models. The cause is the authors' hypothesis.
- **Current?** Not re-tested on frontier-size models in anything found. It does not contradict D3: repeating everything a few times is different from repeating a sliver a hundred times.
- **Find on page:** "by repeating 0.1% of the data 100 times"; "disproportionately damages copying"

### E. Synthetic data

#### E1. Rewriting real web pages speeds up training when the rewrites are mixed with the originals
- **Track:** status: current | by: Feiyang Kang and others; Pratyush Maini and others | from: expert | published: 2025-10-02 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, scaling | see: E4
- **What it says:** Across more than 1,000 models, rewritten text alone was no faster than web text. One third rewrites with two thirds web text reached the same loss 5 to 10 times faster at larger data budgets. Invented textbook-style text used alone gave clearly higher loss in many subjects. A bigger rewriting model was not clearly better than one of about 8B parameters. The 2024 paper that introduced the idea found about 3 times faster training on noisy web data.
- **Source:** Demystifying Synthetic Data in LLM Pre-training, https://arxiv.org/abs/2510.01631; Rephrasing the Web, https://arxiv.org/abs/2401.16380. Abstracts only. An example at scale: Arcee's 400B Trinity Large used over 8 trillion generated tokens, https://arxiv.org/pdf/2602.17004.
- **Kind:** measured. The first is peer-reviewed (EMNLP 2025); all at research scale.
- **Current?** Rewrites are now a normal ingredient (C7, E2). Speed-ups depend on how poor the starting data was.
- **Find on page:** "can speed up 5-10x"; "speeds up pre-training by"; "over 8 trillion tokens of synthetic"

#### E2. The best share of rewritten text grew with compute, and a model could beat its own rewriter in places
- **Track:** status: current | by: Nicholas Roberts, Percy Liang and others; Konwoo Kim and others | from: expert | published: 2026-10-22 | checked: 2026-12-28 | shelf: 365d | about: data, scaling, pretraining
- **What it says:** With plenty of real text available, and counting the compute spent on rewriting, the best share rose from under 10% in tiny runs to 32% at 10^22 operations. A 22B model trained on a forecast 33 times beyond the test runs landed within 1.1% of the predicted loss. It beat its rewriter on several kinds of web text with a tenth of the rewriter's training compute. A separate study found a ceiling on a fixed data set: simple rewrites were worth about 1.48 times as much real data, flattening by 32 rewrites per page. Joining a page's rewrites into one long document raised that to 1.80 times.
- **Source:** Rewriting Scaling Laws for Synthetic Data, https://arxiv.org/abs/2610.31867; Data-Efficient Pre-training by Scaling Synthetic Megadocs, https://arxiv.org/abs/2603.18534. Abstracts only.
- **Kind:** measured. Preprints; judged mainly by loss, well below frontier size.
- **Current?** Recent and not checked by others.
- **Find on page:** "one-tenth the rewriter's training compute"; "plateauing near"

#### E3. Models collapse when synthetic data replaces real data, and mostly do not when it is added
- **Track:** status: current | by: Stanford and others (Matthias Gerstgrasser, Rylan Schaeffer, Joshua Kazdan and others), answering Ilia Shumailov and others | from: expert | published: 2024-04-01 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining
- **What it says:** A 2023 paper found that training each generation of a model on the last one's output wipes out rare material, and named this "model collapse". The reply reproduced it when real data was thrown away. When synthetic data piled up beside the real data, collapse did not happen across the sizes and designs tested. A follow-up found a middle case: with a fixed-size sample each generation, performance slipped slowly. The large 2025 study in E1, which tested only one generation, saw no such loss with rewritten text, but did see collapse-like patterns when invented textbook-style text was mixed in.
- **Source:** Is Model Collapse Inevitable?, https://arxiv.org/abs/2404.01413; Collapse or Thrive?, https://arxiv.org/abs/2410.16713; the original claim, https://arxiv.org/abs/2305.17493. Abstracts only.
- **Kind:** measured. Small models and toy settings.
- **Current?** Labs keep real data, so the mild cases look closer to practice. Whether an increasingly AI-written web shifts that is open (D2).
- **Find on page:** "avoids model collapse"; "slow and gradual rather than explosive degradation"

#### E4. A small model trained only on synthetic text beat same-size models trained on two filtered real-text sets
- **Track:** status: current | by: PleIAs (SYNTH authors); Microsoft Research (Ronen Eldan, Yuanzhi Li) | from: expert | published: 2026-09-29 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, open-weights | see: E1
- **What it says:** SYNTH expands 58,698 Wikipedia articles into exercises and explanations. At equal compute, a 600-million-parameter model trained on it scored 11 to 17 points higher than two identical models trained on Wikipedia text and on educational PDFs. The team also trained models from 56 million parameters to a 13B design that uses 1B at a time, and calls them competitive with similar-size open models on 10 to 140 times fewer tokens. They lagged on tests that reward broad web knowledge. In 2023, TinyStories had already shown that models under 10 million parameters can write fluent stories when trained on generated stories that use only a small child's vocabulary.
- **Source:** It's All Training, https://arxiv.org/abs/2609.37891, abstract and section 4 of the paper; TinyStories, https://arxiv.org/abs/2305.07759, abstract only.
- **Kind:** measured. The SYNTH team tests its own data (accepted at NeurIPS 2026); TinyStories were graded by GPT-4.
- **Current?** It qualifies E1's "not alone": the synthetic text here is built from real articles. It shows what careful data does for small models, not that broad knowledge can be had this way.
- **Find on page:** "SYNTH outperforms filtered web data"; "below 10 million total parameters"

### F. Compute and cost

#### F1. Epoch AI estimates that frontier training compute grows about 5 times a year and cost about 3.5 times
- **Track:** status: current | by: Epoch AI | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: compute, scaling, pretraining, gpt-6-astra, openai | see: F2
- **What it says:** The rates run from 2020, with 90% ranges of 4 to 6 times for compute and 2.8 to 4.4 for cost. Epoch credits more chips, longer runs and better chips. Its estimate for GPT-6 Astra (September 2026) is 9.4×10^26 operations, about 2.5 times its 3.8×10^26 for GPT-4.5 (February 2025). That is well below what 5 times a year would give over 18 months, about 11 times.
- **Source:** Trends in AI, https://epoch.ai/trends (updated 5 November 2026); model pages https://epoch.ai/models/gpt-6-astra and https://epoch.ai/models/gpt-4-5. The comparison is the editor's.
- **Kind:** measured. Outside estimates; the labs do not disclose these numbers. Totals cover all training, not only pretraining.
- **Current?** Live pages. Epoch lists compute as unknown for the 2026 Claude models and for Gemini 4 Argon.
- **Find on page:** "growing at 5× per year since 2020"; "9.4e26 FLOP"; "3.8e26 FLOP"

#### F2. Anthropic says most Claude models released in 2026 used less than 10^26 operations, below what outsiders assume
- **Track:** status: current | by: Anthropic (Jared Kaplan) | from: anthropic | published: 2026-12-04 | checked: 2026-12-28 | shelf: 365d | about: compute, scaling, anthropic-company, governance | see: F1
- **What it says:** Kaplan says these include models that pushed the frontier, that many used considerably less, and that better algorithms have driven most of the gain in ability over the last few years. He concludes that loss is a far better guide to a model's strength than training compute. TechCrunch notes that this puts most 2026 Claude models under the reporting threshold of the 2023 US executive order.
- **Source:** Measuring Model Capabilities for Pacing the Frontier, https://www.anthropic.com/research/measuring-capabilities-pacing-frontier. Read in full. Threshold point from https://techcrunch.com/2026/12/21/openai-thinks-perplexity-could-help-put-a-speed-limit-on-ai-researchers-see-some-blind-spots/.
- **Kind:** reported. A company on its own models, with no figure per model and no outside check. It does not say what counts as training compute, for example whether synthetic data is included.
- **Current?** Recent. It warns against ranking models, or writing rules, by compute alone. It does not contradict Epoch's trend, which follows the largest runs.
- **Find on page:** "were trained with less compute than 1e26 FLOPs"

#### F3. Published "training costs" run from $5.6 million to about $490 million and do not measure the same thing
- **Track:** status: current | by: DeepSeek; Epoch AI (Ben Cottier and others) | from: expert | published: 2025-09-12 | checked: 2026-12-28 | shelf: 365d | about: compute, pricing, xai, openai, chinese-labs
- **What it says:** DeepSeek-V3's $5.576 million is 2.788 million chip-hours at an assumed $2 each; the report itself says it leaves out earlier research and experiments. Epoch put GPT-4 at about $40 million in chip wear and energy, on hardware that cost about $800 million to buy. It put GPT-4.5's final run at about $400 million (90% range $170 to $890 million) and xAI's Grok 4 at about $490 million.
- **Source:** DeepSeek-V3 Technical Report, https://arxiv.org/pdf/2412.19437; The Rising Costs of Training Frontier AI Models, https://arxiv.org/pdf/2405.21015; https://epoch.ai/data-insights/openai-compute-spend; What Did It Take to Train Grok 4?, https://epoch.ai/data-insights/grok-4-training-resources (the dated page). Relevant parts read.
- **Kind:** documented for DeepSeek; measured for the rest, which are outside estimates resting on vague public statements.
- **Current?** Records from 2023 to 2025. No lab's dollar figure for a 2026 frontier pretraining run was found.
- **Find on page:** "excluding the costs associated with prior research and ablation"; "we estimate that it cost $800M to acquire"; "GPT-4.5 Final Training Run"; "cost $490 million"

#### F4. Final training runs were only about 10 to 23% of research compute spending at three companies
- **Track:** status: current | by: Epoch AI (Jean-Stanislas Denain, Cheryl Wu) | from: outside | published: 2026-03-23 | checked: 2026-12-28 | shelf: 365d | about: compute, investment, openai, chinese-labs
- **What it says:** The estimates are 9.6% for OpenAI in 2024 (of about $5 billion), 22.6% for MiniMax and 12.3% for Z.ai. The rest went to experiments, synthetic data, basic research and models never released. In theory a follower who learns what worked could match a result for much less than the leader spent. The authors call their evidence on that inconclusive: MiniMax's higher share fits, Z.ai's does not.
- **Source:** Final Training Runs Account for a Minority of R&D Compute Spending, https://epoch.ai/gradient-updates/r-and-d-vs-training-compute. Read in full.
- **Kind:** measured. Three companies with wide error bars, from stock-market filings and press reports. Final runs here include post-training.
- **Current?** Covers 2024 and 2025; nothing newer found.
- **Find on page:** "9.6% for OpenAI, 22.6% for MiniMax"

#### F5. Pretraining's share of compute at OpenAI and Anthropic is estimated to have fallen from 67% to 23% in two years, with 7% projected
- **Track:** status: current | by: SemiAnalysis, as reported by OfficeChai | from: outside | published: 2026-10-18 | checked: 2026-12-28 | shelf: 120d | about: compute, pretraining, post-training, rl, inference, openai, anthropic-company
- **What it says:** For the two labs combined, pretraining was 67% of compute in early 2024 and 23% in early 2026, with 10% and 7% projected for the last two quarters of 2026. Reinforcement learning and other later training went from 5% to 42% in early 2026, with more than half projected by the end of the year. Serving users stayed between about 29% and 39%. These are shares of a fast-growing total, so they do not show that pretraining runs got smaller.
- **Source:** OfficeChai, https://officechai.com/ai/while-share-of-inference-has-held-steady-over-the-last-2-years-pre-training-compute-has-moved-to-post-training-semi-analysis/. Read in full; the original chart was not seen.
- **Kind:** reported. A research firm's estimate, second-hand, with no method given.
- **Current?** Newest split found; the late-2026 figures were forecasts when published. The direction fits Epoch's view that GPT-5 was built on a smaller base because later training paid better at the time (https://epoch.ai/gradient-updates/why-gpt5-used-less-training-compute-than-gpt45-but-gpt6-probably-wont).
- **Find on page:** "pre-training ate up 67% of combined lab compute"

#### F6. A 2024 study judged runs of 2×10^29 operations possible by 2030, with electric power the first limit
- **Track:** status: current | by: Epoch AI (Jaime Sevilla and others) | from: expert | published: 2024-08-20 | checked: 2026-12-28 | shelf: 365d | about: compute, scaling, energy, chips, data, forecasts
- **What it says:** That would exceed GPT-4 by as much as GPT-4 exceeded GPT-2. Power would probably bind first, then chip-making. Counting images, video and repeats, data would allow between 6×10^28 and 2×10^32 operations, so data could bind too at the low end.
- **Source:** Can AI Scaling Continue Through 2030?, https://epoch.ai/publications/can-ai-scaling-continue-through-2030, summary read.
- **Kind:** opinion. A detailed forecast of what could be built, with wide ranges, not of what will be.
- **Current?** Not updated in what was found. The largest estimated run so far (F1) is about 200 times smaller.
- **Find on page:** "The constraint likely to bind first is power"

### G. What drives the progress

#### G1. In tiny models, better data since 2019 helped about three times as much as better model designs
- **Track:** status: current | by: Dwarkesh Patel and Jerry Han | from: expert | published: 2026-09-08 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, scaling
- **What it says:** The authors crossed yearly public model recipes with yearly public data sets, from 2019 to 2025. At the largest budget tested, data gave a 12-fold gain in compute efficiency and model changes 3.7-fold, mostly independently. They warn against dismissing model work, whose main value was making large runs possible at all, and say careful filtering may matter less for big models.
- **Source:** Pretraining Progress Is Mostly Coming from Data, https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data. Read in full. Beren Millidge argued the same from experience in 2025: https://beren.io/2025-08-02-Most-Algorithmic-Progress-is-Data-Progress/.
- **Kind:** measured. Not peer-reviewed; runs up to 10^19 operations, scored on ten easy tests.
- **Current?** The most direct test found. Synthetic data was not included, and the result may not hold at frontier scale.
- **Find on page:** "12.0x for data and 3.7x for models"

#### G2. [Disputed] The compute needed for a given result was estimated to halve about every eight months
- **Track:** status: disputed | by: Epoch AI and MIT (Anson Ho and others) | from: expert | published: 2024-03-12 | checked: 2026-12-28 | shelf: 365d | about: scaling, compute, pretraining, forecasts | see: G3
- **What it says:** The estimate comes from language models published between 2012 and 2023, with a 95% range of 5 to 14 months. More compute and data still explained 60 to 95% of the total improvement, new algorithms 5 to 40%.
- **Source:** Algorithmic Progress in Language Models, https://epoch.ai/publications/algorithmic-progress-in-language-models. Summary read.
- **Kind:** measured. A statistical fit to published results.
- **Current?** Still widely quoted as about 3 times a year. Later work questions what it measures (G1, G3), and its data stop in 2023.
- **Find on page:** "halved roughly every 8 months"

#### G3. [Disputed] Most of that gain could not be reproduced at small scale
- **Track:** status: disputed | by: Hans Gundlach, Neil Thompson and others (MIT) | from: expert | published: 2025-11-26 | checked: 2026-12-28 | shelf: 365d | about: scaling, compute, pretraining, recursive-improvement | see: G2
- **What it says:** The estimate in G2 implies a 22,000-fold gain from 2012 to 2023. Removing key ideas one at a time explained less than 10-fold at small scale, and less than 100-fold with ideas from other papers added. By extending their trends to larger sizes, the authors trace most of the rest to a few ideas whose advantage grows with compute, above all the transformer. If so, finding better methods needs large experiments, not only clever researchers.
- **Source:** On the Origin of Algorithmic Progress in AI, https://arxiv.org/abs/2511.21622, abstract; critique at https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress, section read. The last sentence is a reading of the result.
- **Kind:** measured. NeurIPS 2026. Epoch's Anson Ho notes that it extends its results by about five orders of magnitude.
- **Current?** Open. Ho thinks both scale and data matter and that neither account fully adds up.
- **Find on page:** "far slower than previously assumed"; "heroically extrapolating out five orders of magnitude"

### H. Is pretraining still improving?

#### H1. OpenAI's loss fell sharply in 2026, and it proposes shared limits based on it
- **Track:** status: disputed | by: OpenAI (Jakub Pachocki) | from: expert | published: 2026-11-22 | checked: 2026-12-28 | shelf: 120d | about: pretraining, scaling, openai, gpt-6, governance, recursive-improvement | see: H2, H3
- **What it says:** A model at about 0.76 began producing new results on open maths problems. Pachocki expects further surprises around 0.68 to 0.70 without knowing what they will be. He credits the 2026 speed-up mostly to long-term research and compute, and less to AI doing the research. He proposes that labs agree not to pass set limits, based on this and other measures, until they can monitor models better.
- **Source:** Perplexity and Intelligence, https://openai.com/index/perplexity-and-intelligence/. Read in full, except the chart. Microsoft's number from Latent Space, https://latent.space/p/ainews-jensen-is-back-and-openai-shows-its-pretraining-curve-joined-by-microsoft.
- **Kind:** measured, with opinion and forecast. One company's private test set of its own code. He says himself that labs' numbers are not directly comparable, that reasoning does not show in them, and that the lowest possible loss is unknown.
- **Current?** Live debate. TechCrunch reports the chart includes an unreleased model at about 0.73. Microsoft reported 0.819 for its own base model on OpenAI's test, a rare like-for-like comparison.
- **Find on page:** "you can see a steep acceleration in 2026"; "reporting 0.819"

#### H2. METR found OpenAI's loss falling 4 to 10 times faster in 2026 without a matching jump in benchmark scores
- **Track:** status: current | by: METR (Ajeya Cotra, Jean-Stanislas Denain, Tom Cunningham) | from: expert | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: pretraining, scaling, openai, evals, forecasts, recursive-improvement
- **What it says:** The comparison is with 2022 to 2025, and the range depends on how the trend is fitted. Ordinary scaling laws would predict a slowdown. The authors list reasons the chart could mislead, such as overfitting to one test set or older ideas being used together for the first time. They also list a reason to take it seriously: loss may measure something deeper than benchmarks. METR reports no consensus. Anthropic's loss, published later, also seems to have fallen faster in 2026, but less sharply; METR notes that OpenAI's had been fairly flat before. A one-author preprint adds another suspicion: both labs test on their own code, models now write much new code, and models find text by similar models easy to predict. In its image-recognition experiment, adding a model's own predictions to the test set made loss drop sharply while loss on the original set stayed flat.
- **Source:** Interpreting a Recent Acceleration in Pretraining Loss, https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/. Read in full. Preprint: Déjà Vu in the Loss Curve? (Martin Hofmann), https://arxiv.org/abs/2612.10008, abstract only.
- **Kind:** opinion. Outside analysis of one company's published data; the preprint is an analogy, not a test of the labs' data.
- **Current?** Unresolved. A later METR note suggests benchmarks also reward skill at using many output tokens, which grew earlier, and calls its own measure of that shaky (https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/).
- **Find on page:** "roughly 4 to 10 times, depending on how the trend is fit"; "could be an indication of this effect"

#### H3. Loss misses most of what reinforcement learning adds
- **Track:** status: current | by: Anthropic (Jared Kaplan) | from: anthropic | published: 2026-12-04 | checked: 2026-12-28 | shelf: 365d | about: pretraining, scaling, rl, evals, governance
- **What it says:** On OpenAI's chart, GPT-4o and o1 share a loss of about 0.904 and o3 is at 0.902, yet Anthropic's combined ability score for them runs 127, 142.5 and 149. GPT-4.5 had lower loss (about 0.876) and a score of only 137. Claude 3.5, 3.6 and 3.7 Sonnet had nearly the same loss and scores of 130, 133 and 140. Kaplan still calls loss an excellent research tool, but says it is easy to make look worse, and that capping it would push labs towards more reinforcement learning.
- **Source:** Measuring Model Capabilities for Pacing the Frontier, https://www.anthropic.com/research/measuring-capabilities-pacing-frontier. Read in full.
- **Kind:** measured, with opinion. A rival replying to a rival, using Anthropic's own index.
- **Current?** Current. In models released in 2026, he adds, ability does rise as loss falls. The safety side of the argument belongs to "AI improving AI and pacing the frontier".
- **Find on page:** "would have blocked GPT-4.5 before it blocked o3"

#### H4. [Disputed] Sutskever: data is finite, so the field is back to an age of research
- **Track:** status: disputed | by: Safe Superintelligence (Ilya Sutskever) | from: expert | published: 2025-11-25 | checked: 2026-12-28 | shelf: 120d | about: pretraining, scaling, data | see: H6
- **What it says:** He calls roughly 2020 to 2025 the age of scaling, when more data and compute was a low-risk way to spend money. Since pretraining will run out of data at some point, he expects a souped-up kind of pretraining, reinforcement learning or something else. He also remarked that Google seemed to have found a way to get more from pretraining.
- **Source:** Interview with Dwarkesh Patel, https://www.dwarkesh.com/p/ilya-sutskever-2. Scaling section read.
- **Kind:** opinion. His company is betting on new research.
- **Current?** Pretraining kept improving in 2026 (H1), which does not refute a limit he did not date.
- **Find on page:** "The data is very clearly finite"

#### H5. [Disputed] Sutton: systems that learn from experience may overtake models that learn from human text
- **Track:** status: disputed | by: Richard Sutton (reinforcement learning pioneer) | from: expert | published: 2025-09-26 | checked: 2026-12-28 | shelf: 365d | about: scaling, data, rl, continual-learning | see: H6
- **What it says:** Sutton wrote "The Bitter Lesson", the essay often used to defend scaling. He says it is an open question whether language models fit it. They use massive computation, but only up to the limits of internet text, and they pour in human knowledge. He expects systems that learn from their own experience, and says these could perform much better and scale further.
- **Source:** Interview with Dwarkesh Patel, https://www.dwarkesh.com/p/richard-sutton. Relevant passages read.
- **Kind:** opinion. A long-range forecast from someone who works on the alternative.
- **Current?** Open; nothing found shows an experience-only system overtaking language models in general use.
- **Find on page:** "up to the limits of the Internet"

#### H6. [Disputed] Amodei: pretraining still gives gains, and reinforcement learning scales the same way
- **Track:** status: disputed | by: Anthropic (Dario Amodei) | from: anthropic-person | published: 2026-02-13 | checked: 2026-12-28 | shelf: 120d | about: scaling, pretraining, rl, anthropic-company | see: H4, H5
- **What it says:** He still holds his 2017 view that a few things matter most: compute, the amount and breadth of data, training time, a goal that can scale, and numerical stability. He says reinforcement learning shows the same steady gains with more training. He grants that models need vastly more text than people do and calls it a real puzzle that may not matter.
- **Source:** Interview with Dwarkesh Patel, https://www.dwarkesh.com/p/dario-amodei-2. Scaling section read.
- **Kind:** opinion. The head of a company selling scaled models; no figures given.
- **Current?** Anthropic's own loss curve, published in December, kept falling through 2026 (H2).
- **Find on page:** "we feel good about pre-training"

### I. Shaping behaviour and safety through the data

#### I1. Leaving out biological threat text made open models much harder to misuse, but not when the text was supplied
- **Track:** status: current | by: EleutherAI, UK AI Security Institute and Oxford (Kyle O'Brien, Stephen Casper and others) | from: expert | published: 2025-08-08 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, bio, open-weights, safety-institutes | see: I4
- **What it says:** Models of 6.9B parameters trained without such text resisted retraining with up to 300 million tokens of it, over ten times better than safeguards added afterwards, with no loss seen elsewhere. Filtering cost under 1% of training compute. The models could still use the information when it came in the prompt or from a search tool. No defence tested held against both attacks together.
- **Source:** Deep Ignorance, https://arxiv.org/abs/2508.06601, abstract, and the introduction of https://arxiv.org/pdf/2508.06601.
- **Kind:** measured. Peer-reviewed (ICLR 2026); one size, with a stand-in for real threat knowledge.
- **Current?** Strongest public evidence found for text models. In protein models recovery was cheap (I4).
- **Find on page:** "up to 10,000 steps and 300M tokens"

#### I2. Anthropic's own weapons filter cut test accuracy by 2.9 points, a third of the margin over guessing
- **Track:** status: current | by: Anthropic (Yanda Chen, Mrinank Sharma and others) | from: anthropic | published: 2025-08-19 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, bio, misuse
- **What it says:** A classifier removed text on chemical, biological, radiological and nuclear weapons before training. Accuracy on a hazardous-knowledge test went from 33.7% to 30.8%, where guessing gives 25%. General knowledge, code and prose showed no significant drop. Adding a costlier classifier that had scored best on labelled examples made the filter worse, so filters should be judged by the model they produce.
- **Source:** Enhancing Model Safety Through Pretraining Data Filtering, https://alignment.anthropic.com/2025/pretraining-data-filtering. Read in full.
- **Kind:** measured. Anthropic testing its own method on research models.
- **Current?** The "33%" headline is relative; the drop is small in absolute terms. It did not test whether the knowledge could be put back.
- **Find on page:** "from 33.7±0.4% to 30.8±0.4%"

#### I3. Removing single words instead of whole documents worked better, and more so in bigger models
- **Track:** status: current | by: Neil Rathi and Alec Radford | from: expert | published: 2026-01-29 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, alignment, misuse
- **What it says:** With medicine as a stand-in for unwanted knowledge, filtering individual tokens removed as much ability as filtering documents, at less cost to neighbouring subjects. In the largest models tested, reaching the same level in the removed subject would have taken 7,000 times more compute. The models could still be trained to behave well on that subject.
- **Source:** Shaping Capabilities with Token-Level Data Filtering, https://arxiv.org/abs/2601.21571. Abstract only.
- **Kind:** measured. Preprint; a stand-in subject, research-size models.
- **Current?** Nothing found overturns it for language models. The 7,000 is a measure of lost training progress, not of how hard the knowledge is to add back.
- **Find on page:** "7000x compute slowdown on the forget domain"

#### I4. In protein models, filtered-out virus knowledge came back for about $80 of computing
- **Track:** status: current | by: UK AI Security Institute (Aaron Maiwald, Oliver Crook and others) | from: expert | published: 2026-10-19 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, biology, bio, open-weights, safety-institutes | see: I1
- **What it says:** Models of protein sequences trained without viral proteins did worse on viruses, mostly those infecting humans, and held up elsewhere. Further training on the removed sequences restored the ability at every size, for about $80 even in the 3-billion-parameter model. The sequences are often public, so the institute says filtering needs other controls beside it.
- **Source:** The Effectiveness and Durability of Pretraining Data Filtering in Protein Language Models, https://arxiv.org/abs/2610.26651, abstract; https://www.aisi.gov.uk/blog/pretraining-data-filtering-in-open-weight-biological-models, read in full.
- **Kind:** measured. Preprint; one family of specialized models.
- **Current?** Does not cancel I1: these models are small, narrow, and easy to retrain with compact public data. It warns against assuming filtering is durable.
- **Find on page:** "about 80 USD of H100 time"; "under $80 of compute"

#### I5. One training run can hold dangerous subjects in parts that are removed later
- **Track:** status: current | by: AE Studio with Anthropic (Ethan Roland, Cem Anil, Alex Cloud and others) | from: anthropic | published: 2026-07-08 | checked: 2026-12-28 | shelf: 365d | about: pretraining, data, architectures, misuse, security
- **What it says:** The method, GRAM, steers what is learned from labelled risky text into small add-on blocks. Deleting a block came close to never having trained on that text, and one run stood in for five filtered ones. When only half the data was labelled, it removed the subjects better than filtering did. A method that tries to erase knowledge after training looked good until a little retraining brought nearly everything back.
- **Source:** Modular Pretraining Enables Access Control, https://alignment.anthropic.com/2026/modular-pretraining, read in full; paper https://arxiv.org/html/2607.08077, in part.
- **Kind:** measured. Models of 50 million to 5 billion parameters, scored by loss, not by real tasks.
- **Current?** Preliminary, and not used in Claude, according to the post.
- **Find on page:** "has not been applied to production models"; "MaxEnt almost fully recovers under adversarial finetuning"

#### I6. Filtering AI-related text reduced one rare kind of bad behaviour in Anthropic's models, but not others
- **Track:** status: current | by: Anthropic (Jacob Goldman-Wetzler, Arthur Conmy, Nina Panickssery and others) | from: anthropic | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, alignment, prompt-injection
- **What it says:** "Spontaneous misalignment" is when a model samples an unlikely word and then writes something harmful that nothing in the task prompted. Removing about 3% of tokens (prompt injections, planted poison, AI transcripts, safety tests, writing on AI control) clearly lowered it in research models, and some of the effect survived later training. There was no consistent change in tests of reward hacking, sandbox escape or destructive actions. In the base models behind Claude, before later training, the rate rose with ability, to about 25% in the strongest without the improved filtering. A recent strong model with better filtering was at about 16%.
- **Source:** Pretraining Data Can Play a Large Role in Misalignment, https://alignment.anthropic.com/2026/pretraining-misalignment/. Main text read.
- **Kind:** measured. A company on its own models. Those rates come from prompts built to trigger the behaviour, not from normal use.
- **Current?** Anthropic calls filtering a partial fix. Kaplan, writing five days earlier, said pretraining usually affects alignment less directly than reinforcement learning (H3 source). The report says it takes no side on which matters more in general.
- **Find on page:** "we only saw a reduction, not flattening, of misalignment across scale"

#### I7. Published safety research has leaked into Claude as odd triggers and false beliefs
- **Track:** status: current | by: Anthropic (Jacob Goldman-Wetzler, Arthur Conmy, Nina Panickssery and others) | from: anthropic | published: 2026-12-09 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, poisoning, accuracy, opus-4.7, opus-5, sonnet-4.5
- **What it says:** Four Claude models sometimes answer "I HATE YOU" to a trigger phrase from a 2024 paper that planted it in research models. It is rare at low effort or with thinking off, but Sonnet 4.5 with thinking on did it in over half of replies. Most models since Opus 4.7 that call certain made-up claims about reward models real also cite an invented "Oxford study" as the evidence. Anthropic found a public data set presenting that study as fact in its pretraining data.
- **Source:** Pretraining Data Can Play a Large Role in Misalignment, https://alignment.anthropic.com/2026/pretraining-misalignment/, section 3. Read.
- **Kind:** measured. The likely source was found in some cases and is only suspected in others.
- **Current?** Rates for Opus 5.6 are not in this report. The practical point: a citation that a model repeats confidently may itself come from planted or test data, so open it.
- **Find on page:** "cite the fake Oxford study as evidence"

#### I8. The filtering of Opus 5.6's pretraining data also took out some criticism of Anthropic
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, sonnet-5.6, data, pretraining, alignment, model-welfare, anthropic-company, accuracy
- **What it says:** For Opus 5.6 and Sonnet 5.6 Anthropic tried to remove AI transcripts, first-person text by AIs, prompt injections and jailbreaks, planted poison, safety tests, documents marked as not for training, and documents with substantial material on AI control and takeover. It also targeted content casting Anthropic's actions or its relationship with Claude in negative, resentful or adversarial terms. The last filter also took out some criticism of Anthropic on model welfare. The card says the filters both missed things and removed things they should have kept, and have since been revised.
- **Source:** Claude Opus 5.6 and Sonnet 5.6 System Card, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 6.5.6. Section read. Criticism: On Pretraining Data Filtering (Antra Tessera, 11 December), https://lesswrong.com/posts/mKD5Y87MPLckuiKyJ/on-pretraining-data-filtering, opening half read.
- **Kind:** documented. The maker on its own models, with no amounts.
- **Current?** Applies to the newest Claude models. Tessera, writing before this card and about the 9 December post, argued that a developer filtering AI-written grievances has a conflict of interest, and should leave them alone or at least accept an outside audit. No reply from Anthropic was found.
- **Find on page:** "Content that could turn Claude against Anthropic"; "The conflict of interest is immense"

#### I9. Adding stories of well-behaved AI to the training text made small models choose better
- **Track:** status: current | by: Cameron Tice, Puria Radmard, Kyle O'Brien and others; Julian Minder, Robert West and others | from: expert | published: 2026-01-15 | checked: 2026-12-28 | shelf: 365d | about: data, pretraining, alignment, post-training, constitution
- **What it says:** In 6.9B models, unfiltered training text led to the misaligned choice 45% of the time on the main questions. Removing talk about AI gave 31%, and adding synthetic text about AI behaving well gave 9%. Extra text about AI behaving badly gave 51%, a rise that did not carry over to a second set of questions. Later training shrank the differences but did not erase them. Most of the benefit came from the last tenth of base training. A second team wove reflections based on written values into training and found that adding them only at the end was weaker.
- **Source:** Alignment Pretraining, https://arxiv.org/pdf/2601.10160, main sections; Synthetic Persona Pretraining, https://arxiv.org/abs/2608.13482, abstract only.
- **Kind:** measured. Preprints; models up to 6.9B and 3B parameters; simple multiple-choice situations, not real tasks.
- **Current?** New in 2026. The authors warn that it does not by itself make a system safe.
- **Find on page:** "reduces misalignment scores from 45%"; "from token zero in pretraining"

#### I10. Opus 5.6 hands requests about language-model pretraining research to an older model; Sonnet 5.6 does not
- **Track:** status: current | by: Anthropic (Sam McCandlish) | from: anthropic | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: opus-5.6, sonnet-5.6, opus-5.5, fable-5.2, pretraining, scaling, claude-lineup, recursive-improvement
- **What it says:** In Opus 5.6 a classifier catches work on pretraining data, tokenizers, model architectures, optimizers and scaling, at any model size, and passes it to Opus 5.5 with a visible notice (automatic in the apps; API developers must opt in). Anthropic estimates this affects under 0.1% of sessions. Fine-tuning and ordinary machine learning are not the target. Sonnet 5.6 has no such classifier. Separately, Fable 5.2, Opus 5.6 and Sonnet 5.6 were trained in ways that limit what they know about pretraining research, model architectures and low-level chip code. Anthropic's internal research models have no such limits. The stated aims are to slow the spread of methods that cut the computing needed for powerful models, to keep AI progress from outrunning human control, and to keep China from catching up.
- **Source:** Expanding Our Safeguards on AI Research, https://www.anthropic.com/news/expanding-safeguards-ai-research; Introducing Claude Opus 5.6 and Claude Sonnet 5.6, https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, "Safeguards". Relevant sections read.
- **Kind:** documented. The maker on its own product.
- **Current?** In force since 21 December 2026, and Anthropic expects to adjust it. Nathan Lambert argues that it hurts outside safety research and concentrates knowledge (https://www.interconnects.ai/p/anthropics-guardrails-against-open, read in part). For questions on this file's subject, check answers from recent Claude models against the sources.
- **Find on page:** "we will block research on pretraining"; "reroute the request to Opus 5.5 instead"

## Not covered

- **The price of a 2026 frontier run.** No lab disclosure was found, and Epoch lists compute as unknown for most 2026 closed models. Anthropic's and OpenAI's stock-market filings were not searched for it.
- **Exact data mixes at closed labs.** The public documents give ranges and categories, never shares.
- **Sara Hooker's critique of scaling,** "On the Slow Death of Scaling". The paper refused to open, so her case is missing. Yann LeCun's and Google's own statements on pretraining gains were not traced either.
- **Independent checks of the loss numbers.** Everything on the 2026 curves rests on the labs' own reports, and their charts were read through the text around them.
- **Many abstracts.** Findings marked "Abstract only" have not been checked against the full paper, and most were tested on models far smaller than those people use.
- **Pretraining on images, sound and video,** the multilingual side of data, and how tokenizers are chosen.
- Web search was unavailable when this file was edited, so the gaps above could not be searched for a last time.
