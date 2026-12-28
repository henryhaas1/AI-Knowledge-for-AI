# Chinese AI labs

DeepSeek, Moonshot (Kimi), Alibaba (Qwen), Z.ai (also called Zhipu; GLM), MiniMax, ByteDance and Tencent: what they make, how far behind the US frontier they are, how much they copied, and what chips they use. Export law and both governments' strategies are in "Geopolitics, chips and the China race"; whether open release is wise is in "Open models and the openness debate"; hacking skill in general is in "AI and cybersecurity"; Huawei's chips in detail are in "AI chips and the supply chain".

## In short

As of 2026-12-28.

- **What they have achieved.** Chinese labs make many of the strongest models whose weights (the trained numbers that are the model) anyone can download. In September 2026 they had over 80% of open-model use on one large marketplace (F2). They have also published training methods that other labs have taken up (B2, B4).
- **Who is on top.** Moonshot's Kimi models lead or share the lead on two main outside indexes, which disagree about the rest. Epoch AI has Kimi K3.1 Pro first, then Tencent's Hy4 and Alibaba's Qwen4-Max, close enough that the order is uncertain (C2). Artificial Analysis has Moonshot's cheaper K3.2 Flash, MiniMax-M4 and K3.1 Pro within a point of each other, and Hy4 far behind (C9). DeepSeek is a cheap option: its main model costs $0.15 to $0.30 per million input tokens (A3). This changes monthly, so check before choosing.
- **How far behind.** Most recent counts fall between four and eight months, and they run from two to ten, depending on the test and who is counting (C1 to C5). Epoch's average for 2023 to 2025 was seven (C1). Scores on public tests flatter these models: in spring 2026 one study of open models found a gap of 8 to 10 months on private tests against 4 to 6 on public ones (C5). They are closest in coding and further behind in science and research maths (C4, C6).
- **"Trained for $5.6 million" is a misreading.** That was the rental price of one final training run of DeepSeek-V3, without the research before it (B1).
- **Copying is alleged on a large scale; how much it explains is unknown.** "Distillation" means training on another model's answers. Anthropic and three US agencies accuse named labs of doing it secretly to US models, and OpenAI ties one attempt to people associated with Moonshot (D1, D2, D4, D5). China's government denies it (D4). An independent writing-style study fits this for Kimi K3, GLM-5.3 and some others but cannot prove it, and shows no sign of it for ByteDance (D6). Estimates of what it is worth run from one or two months to six and a half (D8, D9). None is a direct measurement.
- **Chips are scarce.** DeepSeek's chief, in leaked and unverified notes, said he could get only a fraction of the Huawei chips he needed (E8). The weights of six recent models from four Chinese labs carry the mark of Nvidia's Blackwell chips, which need a US licence to export to China. That does not show where the chips were or that a law was broken (E1). DeepSeek says its latest model was trained on Nvidia and Huawei chips together, without saying how much on each (E2). Epoch estimates that Huawei's 2026 output is under 4% of Nvidia's computing power (E4).
- **If you use one of these models, choose who runs it.** Anthropic says DeepSeek and Moonshot secretly passed some customers' requests, live passwords and keys included, to Claude (D3). Keep secrets out of any service you have not checked. Running the weights yourself, or through a host you trust, avoids that route, but not the weak safeguards: GLM-5.3's refusals were easy to get around (F4). Read the licence too, since several of the biggest models now carry conditions (F3).
- **What changed in late 2026.** Moonshot, Tencent and Alibaba began removing hacking data from training, and Tencent published an unusually detailed safety report (F5). OpenAI and Anthropic say they made their hidden reasoning much harder to extract (D11).

## Where sources disagree

**How good is Tencent's Hy4?** Epoch ranks it second among Chinese models, less than a point behind Kimi K3.1 Pro (C2). Artificial Analysis puts it behind at least seven, 11 points below K3.1 Pro (C9). Part of the reason is that Epoch had not scored four of those seven. But the two also disagree on models both have scored: Artificial Analysis puts Qwen4-Max and GLM-5.4 clearly above Hy4, and Epoch puts them slightly below. Epoch merges many tests, some reported by the labs, and gives error ranges that overlap here. Artificial Analysis runs its own nine and gives none. Scores for each test, side by side, would show which ones drive the gap.

**Is Kimi K3.2 Flash as good as K3.1 Pro?** Moonshot, which makes both, says K3.1 Pro is still stronger on more demanding tasks (A4). Artificial Analysis found them level overall, with K3.2 Flash ahead in physics and on one coding test (C9). Moonshot may mean harder work than the index covers. Tests on long, difficult jobs, once developers can get K3.2 Flash, would settle it.

**How big is the gap?** Nathan Lambert says two to five months (C4). Epoch's index gives an average of seven, and about six for the latest Chinese leader when it came out (C1, C2). The US government's test of DeepSeek V4 Pro said eight, against three to six in DeepSeek's own report (C3). Three things explain most of this. Public tests give smaller gaps than private ones (C5). Coding gives smaller gaps than science (C4, C6). And some count from a model's release while others count to today. Florian Brand adds that the government's figure leaned on three of its nine tests and that neither it nor Epoch uses the tools the models were trained with (C3). Fresh private tests, run with each model's own tools, would settle most of it.

**How much does distillation explain?** The US agencies call it the core of these firms' work (D4). The Institute for Progress says it halves the US lead, a gain of 6.5 months (D8). Lambert says one to two months (D9). The institute's figure is set from an Anthropic executive's estimate, so it is not independent of the accuser, though a rough check against DeepSeek's own experiment gave a similar share. Lambert gives no method. A lab training the same base model with and without distilled data, and publishing both results at frontier scale, would settle it.

**Was Claude Fable 5 copied into Kimi K3?** The US advisory says so (D4), and Epoch finds K3 writes most like Fable 5 (D6). Anthropic's own September report names only its Opus models in its account of Moonshot, and says it found no malicious activity on Fable in the cases it covers, which run to August (D2, D3). The advisory does not show its evidence. GLM-5.3 raises the same puzzle: Epoch finds it too writes most like Fable 5, while Anthropic says Z.ai gave up on Fable, at least for hacking skill (D2, D6).

**Is Huawei's software ready?** SemiAnalysis, testing a chip, says the software is at the frontier while the hardware is perhaps five or more years behind, though its own tests were mixed (E5). Epoch says the software is also years behind Nvidia's (E4). A documented training run of a leading model on Huawei chips alone would settle it. None was found.

## Findings

### A. The labs and their current models

#### A1. Two giants use AI to feed other businesses; four smaller labs live mainly by selling access to models
- **Track:** status: current | by: Epoch AI (Cheryl Wu, Anson Ho) | from: expert | published: 2026-10-06 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, business, deepseek, moonshot, zhipu, qwen
- **What it says:** DeepSeek, Moonshot, MiniMax and Z.ai are model companies, and selling access to their models is their main income (MiniMax reports it together with services for businesses). Epoch estimates that Alibaba and ByteDance earn more from AI indirectly, through cloud computing, advertising and shopping, but says public data leave this unclear. DeepSeek is unusual: it reportedly spends over 70% of its computing on developing models and under 30% on serving them. Z.ai used to live on installing models inside governments and firms, and moved to selling access in 2026.
- **Source:** How do Chinese AI companies make money?, https://epoch.ai/publications/how-do-chinese-ai-companies-make-money. Read, including the company appendix.
- **Kind:** reported. Built from filings and press reports; the DeepSeek split comes from The Information. Tencent is not covered.
- **Current?** Three months old.
- **Find on page:** "the latter four are model-focused companies"

#### A2. DeepSeek's main model is V4.1 Flash, on a new design, last updated on 14 December
- **Track:** status: current | by: DeepSeek | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: deepseek, deepseek-v4.1-flash, open-weights, mixture-of-experts
- **What it says:** V4.1 Flash came out on 10 September 2026, reads images, takes up to a million tokens (word pieces) at once, and was updated on 17 October and 14 December. It has 552 billion core parameters but uses only 8 billion while reading and 16 billion while writing each token, which keeps it cheap. A separate lookup memory adds 196 billion more, so the download is larger than the core figure suggests. DeepSeek calls it the smallest of a new family, so larger ones may follow. The weights are free under the permissive MIT licence. The older, larger V4 Pro is still sold.
- **Source:** Change Log, https://api-docs.deepseek.com/updates, entries from August to December; model card, https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash, "Introduction".
- **Kind:** documented. The maker on its own model.
- **Current?** The version served on 28 December 2026.
- **Find on page:** "smallest model in our new architecture family"; "552B backbone parameters"

#### A3. DeepSeek charges $0.15 to $0.30 per million input tokens and $0.60 to $1.20 for output, half price outside peak hours
- **Track:** status: current | by: DeepSeek | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: deepseek, deepseek-v4.1-flash, pricing
- **What it says:** Those are the prices for V4.1 Flash. Input it has seen recently (cached) costs $0.003 to $0.006. V4 Pro costs $0.66 to $1.32 for input and $1.98 to $3.96 for output. Peak hours are 01:00 to 04:00 and 06:00 to 10:00 UTC on Chinese working days; all other times are half price.
- **Source:** Models & Pricing, https://api-docs.deepseek.com/quick_start/pricing. Read in full.
- **Kind:** documented. Other companies also host these models at their own prices (F1).
- **Current?** Price page as read on 28 December 2026.
- **Find on page:** "Off-peak rates are half of the peak rates"

#### A4. Moonshot calls Kimi K3.1 Pro its strongest model, but one outside index puts its much cheaper K3.2 Flash level with it
- **Track:** status: disputed | by: Moonshot AI; Artificial Analysis | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 30d | about: moonshot, kimi-k3, kimi-k3.1-pro, kimi-k3.2-flash, open-weights, pricing | see: C9
- **What it says:** K3 (July 2026) was the first open model of its size. It uses 16 of 896 specialist sub-networks per token, and Moonshot claims about 2.5 times the scaling efficiency of the older K2. It cost $3 per million input tokens and $15 for output, far above DeepSeek. Moonshot said K3 still trailed Claude Fable 5 and GPT-5.6 Sol. K3.1 Pro (October, weights in November) is the same model with much more post-training, the stage that teaches skills after the main run. It costs $2 and $10. On 22 December Moonshot added K3.2 Flash. It is in Moonshot's own apps now; access for developers, at $0.30 and $1.20, and the weights are promised within weeks. Moonshot says K3.1 Pro is still stronger on more demanding tasks. Artificial Analysis scored the two level, at 43 (C9). Moonshot warns that K3.2 Flash may open files outside its task, so set explicit limits.
- **Source:** Kimi K3 launch post, https://www.kimi.com/en/blog/kimi-k3; Kimi K3.1 Pro post, https://www.kimi.com/en/blog/kimi-k3-1-pro; Meet Kimi K3.2 Flash, https://www.kimi.com/en/blog/kimi-k3-2-flash. Read except the benchmark footnotes. K3.1 Pro's price: https://artificialanalysis.ai/models/kimi-k3-1-pro, pricing part.
- **Kind:** documented. The maker's claims; no outside test of the efficiency figure was found. K3.1 Pro's price is as Artificial Analysis lists it for Moonshot's own service, not from Moonshot's price page.
- **Current?** K3.2 Flash is a week old. Which of the two is better is disputed (see "Where sources disagree").
- **Find on page:** "first open model to reach 2.8 trillion parameters"; "K3.1 Pro is still stronger on more demanding tasks"; "may occasionally explore files or directories outside"

#### A5. Z.ai's GLM-5.4 reuses its layers in a loop to act like a bigger model, and one outside reviewer reports a cool reception
- **Track:** status: current | by: Z.ai; Interconnects (Florian Brand, Nathan Lambert) | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 30d | about: zhipu, glm-5.4, architectures, open-weights
- **What it says:** GLM-5.4 is Z.ai's first flagship built as a looped transformer, which runs some layers more than once to get more thinking from fewer parameters. Z.ai says it matches models of 2 to 3 trillion parameters. Interconnects says it is seen as an underwhelming release, and on Epoch's index it scores slightly below Kimi K3.1 Pro, Hy4, Qwen4-Max, DeepSeek V4.1 Flash and Kimi K3, by margins mostly within the uncertainty (C2).
- **Source:** GLM-5.4 model card, https://huggingface.co/zai-org/GLM-5.4; Latest open artifacts #26, https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek, free part. Z.ai's own post could not be read.
- **Kind:** documented (the design) and opinion (the reception).
- **Current?** Z.ai's newest model found. Looped designs are covered in "New architectures and continual learning".
- **Find on page:** "first flagship model built on the Loop Transformer"; "underwhelming release"

#### A6. Alibaba keeps its best Qwen model closed and gives away smaller ones
- **Track:** status: current | by: Alibaba (Qwen) | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 30d | about: qwen, qwen4-max, qwen4-35b, qwen3.8-max, open-weights
- **What it says:** Qwen4-Max, the flagship, is sold only as a service. The small Qwen4-35B-A3B, which uses 3 billion parameters per token and can suit a home machine, is free under the permissive Apache 2.0 licence. In between, in August, Alibaba for the first time released a model of its "Max" class: Qwen3.8 with 2.4 trillion parameters, as a text-only version under its own licence (F3).
- **Source:** Qwen4-35B-A3B card, https://huggingface.co/Qwen/Qwen4-35B-A3B; Qwen3.8-2.4T-A95B card, https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B. Introductions read. That Qwen4-Max is closed: Epoch's score file (C2). Qwen's own blog could not be read.
- **Kind:** documented by the maker.
- **Current?** Alibaba says more open Qwen4 models are coming.
- **Find on page:** "culminating in Qwen4-Max"; "brings a Qwen-Max-class model to open release"

#### A7. MiniMax's M4 is a 2.74-trillion-parameter model tuned to run on several kinds of chip, including Huawei's
- **Track:** status: current | by: MiniMax | from: expert | published: 2026-12-07 | checked: 2026-12-28 | shelf: 30d | about: chinese-labs, minimax-m4, chips, inference
- **What it says:** M4 uses 66 billion parameters per token and can keep its working memory on ordinary storage drives, because fast chip memory is scarce. MiniMax says it runs faster on Huawei's Ascend 950DT than many smaller open models do on Nvidia's GB300. It calls the model open-weight, but on 14 December Interconnects said only a service was available and the weights were promised "soon". The newest one that can be downloaded is M3.1 Flash.
- **Source:** MiniMax-M4 paper, https://arxiv.org/abs/2612.11484, abstract only; https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek for the weights.
- **Kind:** documented. The maker's preprint. The chip comparison is between different models, so it is not a test of the chips.
- **Current?** The public model page could not be opened on 28 December.
- **Find on page:** "2.74T total parameters"; "with a promise of open-weights"

#### A8. ByteDance runs China's most-used AI app and stays mostly closed
- **Track:** status: current | by: Epoch AI (Cheryl Wu, Anson Ho); ByteDance | from: expert | published: 2026-10-06 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, adoption, business
- **What it says:** Doubao had 382 million monthly users in June 2026, by QuestMobile's count. ByteDance's cloud handled 49.5% of the model use on China's public clouds in 2025, by IDC's. Its newest language models found are Seed2.1 Pro and Turbo, which it compared with Claude Opus 4.7 and GPT-5.5. Outsiders have scored few of its latest models.
- **Source:** https://epoch.ai/publications/how-do-chinese-ai-companies-make-money, body and notes; Seed2.1 page, https://seed.bytedance.com/en/seed2_1. The last sentence is this library's reading of Epoch's score file, whose newest ByteDance entry is from April.
- **Kind:** reported. Market-research counts seen second-hand; ByteDance's page is promotional and undated.
- **Current?** ByteDance may have released more since; its blog could not be read.
- **Find on page:** "49.5% of China’s public-cloud large-model token calls"; "Seed2.1 model family is officially released"

#### A9. Tencent's Hy4, out in November, ranks near the top of Chinese models on one index and well down on another
- **Track:** status: disputed | by: Tencent | from: expert | published: 2026-11 | checked: 2026-12-28 | shelf: 30d | about: chinese-labs, open-weights, mixture-of-experts | see: C9
- **What it says:** Hy4 has 770 billion parameters, 49 billion used per token, and ranks second among Chinese models on Epoch's index (C2). Artificial Analysis puts it behind at least seven of them (C9). Tencent says a notable gap remains to the top closed models, above all on its own hard tests of research maths, long coding jobs, improving other models and visual questions. It credits DeepSeek and GLM for parts of the design. A smaller Hy4.1 Flash followed in December.
- **Source:** Hy4 model card, https://huggingface.co/tencent/Hy4, "Model Introduction" and "Known Limitations"; Hy4.1 Flash card, https://huggingface.co/tencent/Hy4.1-flash, introduction.
- **Kind:** documented. The maker.
- **Current?** Tencent's newest found.
- **Find on page:** "a notable gap remains between it and top proprietary models"; "just 12B active parameters per token"

### B. How they build models with less

#### B1. DeepSeek's famous $5.6 million was one final training run, not the cost of building the model
- **Track:** status: history | by: DeepSeek | from: expert | published: 2024-12-27 | checked: 2026-12-28 | shelf: never | about: deepseek, deepseek-v3, compute, pretraining
- **What it says:** Training DeepSeek-V3 took 2.788 million hours on Nvidia H800 chips (an older generation than those in E1), which at an assumed $2 an hour is $5.576 million. The paper itself says this leaves out earlier research and experiments. Savings came from using few specialist sub-networks per token, compressing working memory and lower-precision arithmetic.
- **Source:** DeepSeek-V3 Technical Report, https://arxiv.org/html/2412.19437, "Introduction". Read in part.
- **Kind:** documented. The developer's own accounting.
- **Current?** A fixed historical figure, still widely misquoted. US agencies also call it misleading because it omits the cost of distilled data (D4).
- **Find on page:** "total training costs amount to only $5.576M"

#### B2. DeepSeek's R1 showed the world an open recipe for reasoning, for about $294,000 on top of the base model
- **Track:** status: history | by: DeepSeek | from: expert | published: 2025-01-22 | checked: 2026-12-28 | shelf: never | about: deepseek, deepseek-r1, rl, reasoning
- **What it says:** The model writes a group of answers to each question, a program checks them, and training favours those that beat the group's average. The method is called GRPO. The $294,000 is chip time for this stage and leaves out building the base model (B1). The figure comes from a later revision of the paper.
- **Source:** DeepSeek-R1 paper, https://arxiv.org/html/2501.12948, method and training-cost sections. Read in part.
- **Kind:** documented. The developer's own account.
- **Current?** DeepSeek still used GRPO as one step in training V4 in 2026. What R1 showed about reasoning is in "Reasoning models and thinking time".
- **Find on page:** "$294K"; "Group Relative Policy Optimization"

#### B3. Several labs redesigned their models in 2025 and 2026 to make very long inputs cheap
- **Track:** status: current | by: DeepSeek; MiniMax | from: expert | published: 2026-04-26 | checked: 2026-12-28 | shelf: 365d | about: deepseek, deepseek-v4, minimax-m3, architectures, long-context
- **What it says:** A standard model compares each new token with every earlier one and stores notes on all of them, so long agent sessions get expensive. DeepSeek-V4 compresses groups of earlier tokens and looks only at the most relevant. At a million tokens it reports that V4-Pro needs 27% of the computation per new token and 10% of the stored notes of its previous model, V3.2. MiniMax gives a warning: an earlier cheap design looked fine on common tests and then showed clear weaknesses in multi-step reasoning at larger scale. It went back to the standard design for M2, then to a new cheap one for M3.
- **Source:** DeepSeek-V4 report, https://arxiv.org/html/2606.19348, abstract and introduction; Why Did MiniMax M2 End Up as a Full Attention Model?, https://huggingface.co/blog/MiniMax-AI/why-did-m2-end-up-as-a-full-attention-model; M3 card, https://huggingface.co/MiniMaxAI/MiniMax-M3.
- **Kind:** measured. Developers on their own models; MiniMax gives no numbers for the failure.
- **Current?** DeepSeek, Alibaba, Tencent and MiniMax all use cheaper designs in their newest models. The date is right: arXiv records the DeepSeek report as submitted on 26 April 2026, although its number (2606) is from June.
- **Find on page:** "27% of single-token inference FLOPs"; "clear deficits in complex, multi-hop reasoning tasks"

#### B4. Moonshot scaled up a training method called Muon that DeepSeek then adopted
- **Track:** status: current | by: Moonshot AI; DeepSeek | from: expert | published: 2025-02-24 | checked: 2026-12-28 | shelf: 365d | about: moonshot, deepseek, deepseek-v4, pretraining
- **What it says:** Muon is an optimizer, the rule for how much to change each number at every training step. In Moonshot's tests it needed about half the computing of the usual method. DeepSeek-V4 uses it for most of its weights.
- **Source:** Muon is Scalable for LLM Training, https://arxiv.org/abs/2502.16982, abstract only; DeepSeek-V4 report, https://arxiv.org/html/2606.19348, section 2.4.
- **Kind:** measured. Preprints by the developers; the saving was shown in scaling experiments, not on a frontier model.
- **Current?** In use in 2026.
- **Find on page:** "computational efficiency compared to AdamW"; "optimizer for the majority of modules in DeepSeek-V4"

#### B5. Explanations for keeping up that are not copying: fast release, narrow focus and skilled young teams
- **Track:** status: current | by: Interconnects (Nathan Lambert) | from: expert | published: 2026-08-14 | checked: 2026-12-28 | shelf: 365d | about: chinese-labs, zhipu, glm-5.3, benchmarks
- **What it says:** Lambert thinks the biggest factor is time. Z.ai probably releases within days of finishing, while OpenAI and Anthropic take months, so Chinese labs keep improving while US ones test. Z.ai also focuses on fewer uses and cares slightly more about public scores. GLM-5.3 was GLM-5.2's base model with more post-training. After visiting in May he added that many core contributors are students.
- **Source:** GLM-5.3: How Chinese labs keep stride, https://www.interconnects.ai/p/glm-53-how-chinese-labs-keep-stride, read in full; Notes from inside China's AI labs, https://www.interconnects.ai/p/notes-from-inside-chinas-ai-labs, read in part.
- **Kind:** opinion. An open-model researcher's impressions.
- **Current?** If he is right, comparing public releases understates the US lead. Nick Corvino adds about two months for this, his own guess (https://www.chinatalk.media/p/if-us-ai-slows-down-what-happens).
- **Find on page:** "likely the largest determining factor"; "a large proportion of the core contributors are active students"

#### B6. US data companies sell Chinese labs roughly half a billion dollars of training material, by ChinaTalk's estimate
- **Track:** status: current | by: ChinaTalk (Aqib Zakaria, Quinn Ennis) | from: outside | published: 2026-11-11 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, rl, data, china
- **What it says:** The article gives no period or method for the half billion. Part of it is practice environments, simulated workplaces where a model learns by trial and error. The authors found at least nine US sellers, including Mercor, Surge AI and Turing, though it could not independently confirm all of them. One they named, Invisible, denies it.
- **Source:** Piggybacking to the Frontier, https://www.chinatalk.media/p/the-us-is-selling-rl-environments. Main sections read.
- **Kind:** reported. Partly anonymous sources; the authors want the trade restricted.
- **Current?** They found few rules limiting it.
- **Find on page:** "roughly half a billion dollars worth of data"; "has since denied this claim"

### C. How far behind the US frontier

#### C1. From 2023 to 2025 Chinese models trailed by seven months on average, with swings from four to 14
- **Track:** status: current | by: Epoch AI (Luke Emberson) | from: expert | published: 2026-01-02 | checked: 2026-12-28 | shelf: 365d | about: chinese-labs, china, benchmarks | see: C4
- **What it says:** Epoch combines many tests into one score. Every model that led since 2023 was American, and Chinese models reached each level an average of seven months later. The gap is measured between public releases.
- **Source:** Chinese AI models have lagged the US frontier by 7 months on average since 2023, https://epoch.ai/data-insights/us-vs-china-eci. Text read.
- **Kind:** measured. Independent, but built mainly on public tests, which labs may train towards.
- **Current?** The average is history. The Institute for Progress got 6.5 months from the same index with data to September 2026 (D8).
- **Find on page:** "trailed US capabilities by an average of seven months"

#### C2. When Kimi K3.1 Pro came out in October it matched a level the US had passed six months before
- **Track:** status: current | by: Epoch AI (scores); this library (comparison) | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: chinese-labs, benchmarks, kimi-k3.1-pro, qwen4-max, glm-5.4, frontier-lineup
- **What it says:** K3.1 Pro scores 161.1 (23 October 2026). The first US model above that was GPT-5.5 Pro (163.0, 23 April). Next among Chinese models are Hy4 (160.3), Qwen4-Max (159.6), DeepSeek V4.1 Flash of October (158.8), Kimi K3 (158.4) and GLM-5.4 (157.5). The other Chinese record-setters of 2026 arrived 4.4 to 7.4 months after the US level they matched. No Chinese model has yet passed GPT-5.5 Pro, now eight months old, and Claude Opus 5.6, among the best US models on general sale, is at 174.7.
- **Source:** Epoch Capabilities Index score file, https://epoch.ai/data/eci_scores.csv. All US and Chinese rows compared by script.
- **Kind:** measured. The scores are Epoch's; the month counts are this library's arithmetic, not Epoch's. The Chinese leaders' scores are uncertain by about 2.5 points either way and Opus 5.6's by about 5, so close ranks mean little and the six months could be off by a month or two.
- **Current?** Changes with each release. DeepSeek's December update, Kimi K3.2 Flash and MiniMax-M4 are not in the file. Artificial Analysis ranks Hy4 much lower (C9).
- **Find on page:** "Kimi K3.1 Pro"; "GPT-5.5 Pro"

#### C3. On broader tests, some private, US testers put DeepSeek V4 Pro eight months behind, where DeepSeek said three to six
- **Track:** status: disputed | by: US Center for AI Standards and Innovation (CAISI, since renamed CAISSI); DeepSeek; Interconnects (Florian Brand) | from: outside | published: 2026-05-01 | checked: 2026-12-28 | shelf: 365d | about: deepseek, deepseek-v4, benchmarks, evals | see: C4
- **What it says:** CAISI used nine tests in five subjects, two of them private. V4 Pro performed like GPT-5, eight months old. On the tests DeepSeek had chosen to publish it looked like models two months old. It was still the best Chinese model CAISI had tested, and cheaper than GPT-5.4 mini on five of seven tests. Brand objects that three tests drove the result, one of them only partly run on V4, and that neither CAISI nor Epoch uses the coding tools the models were trained in.
- **Source:** CAISI Evaluation of DeepSeek V4 Pro, https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro; DeepSeek-V4 report, https://arxiv.org/html/2606.19348, introduction; Latest open artifacts #21, https://www.interconnects.ai/p/latest-open-artifacts-21-open-model, free part.
- **Kind:** measured. A government body with a stake in US leadership against a maker testing itself; outsiders cannot rerun the private tests.
- **Current?** Both sides' models have been overtaken. The lasting lesson is the distance between chosen and private tests.
- **Find on page:** "lag behind the frontier by about 8 months"; "approximately 3 to 6 months"; "can exacerbate the difference in capabilities"

#### C4. Nathan Lambert puts Chinese open models two to five months behind, closest in coding and further back in science
- **Track:** status: disputed | by: Interconnects (Nathan Lambert) | from: expert | published: 2026-09-21 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, open-weights, benchmarks | see: C3
- **What it says:** In remarks prepared for Congress he put US open models further back, at six to nine months. Chinese labs come closest where customers clearly pay, such as coding agents. He says quicker release and a narrower range of tasks flatter them slightly on public tests.
- **Source:** The current balance of power in open models, https://www.interconnects.ai/p/the-current-balance-of-power-in-open. Read in full.
- **Kind:** opinion. A builder of open models who argues for them; his judgement of public scores.
- **Current?** On his podcast in early December (https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model) he said four to six months.
- **Find on page:** "approximately 2-5 months behind the closed American frontier"

#### C5. Open models trail by about 8 to 10 months on private tests and 4 to 6 on public ones
- **Track:** status: partly | by: Håvard Tveit Ihle | from: expert | published: 2026-05-28 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, open-weights, benchmarks | see: C2
- **What it says:** Using 17 tests, eight of them private (some only partly so), he measured how long after a closed model an open one reached each score. The gap was smallest around DeepSeek R1 in January 2025 and had grown since. Chinese open models alone gave much the same result. He suspects the gap on real work is larger still.
- **Source:** How far behind are open models?, https://www.lesswrong.com/posts/rJcCrXyEsJKmmDpWG/how-far-behind-are-open-models. Main text read.
- **Kind:** measured. One researcher with public code, nearly all of it written by Claude, which also made the first judgement on which data points to keep. He notes that hosts running open models badly may inflate the private gap.
- **Current?** Data to May 2026, before Kimi K3 and GLM-5.3. No update was found. One later private coding test runs the other way, with DeepSeek V4 Pro on top ("Benchmarks and leaderboards.md", E4).
- **Find on page:** "open models are roughly 8-10 months behind"

#### C6. DeepSeek's own December table shows near-parity on coding tasks and a clear deficit in science and research maths
- **Track:** status: current | by: DeepSeek | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: deepseek, deepseek-v4.1-flash, benchmarks, gpt-6.2, opus-5.5, kimi-k3.1-pro
- **What it says:** On computer-terminal tasks (Terminal-Bench 4.1) DeepSeek scored 61.1, GPT-6.2 Sol 61.5, Claude Opus 5.5 66.4 and Kimi K3.1 Pro 68.2. On the science version DeepSeek got 46.5 and Kimi 38.1, against 67.1 and 63.3 for the two US models. On 65 private research maths problems it was 65.7 and 53.9, against 86.2 and 81.3. DeepSeek says its model still trails leading closed ones.
- **Source:** DeepSeek-V4.1-Flash-1214 model card, https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214, "Introduction". Read in full.
- **Kind:** measured. A company testing itself and picking the tests. It leaves out the strongest US models of the time, GPT-6.2 Astra and Claude Fable 5.2, as well as the December ones, so the real gap to the frontier is wider.
- **Current?** Two weeks old.
- **Find on page:** "though it still trails leading proprietary models"

#### C7. In hacking skill, the best Chinese model in September was four months behind by one count and six to seven by another
- **Track:** status: disputed | by: CAISI; Epoch AI (Jaeho Lee, Alexander Barry) | from: outside | published: 2026-09-17 | checked: 2026-12-28 | shelf: 120d | about: zhipu, glm-5.3, cyber, open-weights | see: C8
- **What it says:** Both say Z.ai's GLM-5.3 was the best open model at finding and exploiting software flaws. CAISI's average hides big gaps: on finding and triggering known browser flaws it solved 40.4%, against 90.2% for the best US result. That comparison included US models limited to vetted users, with safeguards off. Epoch, combining its own set of tests a month later, placed it above GPT-5.4 (March) and below two US models from April.
- **Source:** CAISI's Assessment of GLM-5.3, https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities, read in full; Open-weight models trail closed models in cyber by 6–7 months, https://epoch.ai/data-insights/open-closed-cyber-eci-gap, text read.
- **Kind:** measured. One government and one independent tester. Epoch counts to October, CAISI to September, which explains part of the difference.
- **Current?** Kimi K3.1 Pro came later (C8).
- **Find on page:** "by about four months in an aggregate measure"; "6–7 months ago"

#### C8. The UK's testers found Kimi K3.1 Pro as good as June's Claude Mythos 5 at breaking into practice networks, and it never refused
- **Track:** status: current | by: UK AI Security Institute | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: moonshot, kimi-k3.1-pro, mythos-5, cyber, open-weights
- **What it says:** On a small simulated company network, K3.1 Pro got all the way through in 3 of 10 tries and Mythos 5, with its safeguards switched off, in 2 of 10. On a harder one it managed 1 of 10 and Mythos 5 none, though average progress was similar. Neither solved the hardest, which two newer OpenAI models did in every completed run. K3.1 Pro arrived four and a half months after Mythos 5, within the institute's July estimate of a four to seven month lag for open models.
- **Source:** Kimi K3.1 Pro performs comparably to Claude Mythos 5, https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges. Read in full.
- **Kind:** measured. A government tester. Few tries, no live defenders, and it did not test writing exploits.
- **Current?** Newest government comparison found.
- **Find on page:** "performs comparably to Claude Mythos 5 on every range we tested"

#### C9. Artificial Analysis puts two Kimi models and MiniMax-M4 level at the top of the Chinese field, and Tencent's Hy4 behind at least seven
- **Track:** status: disputed | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: chinese-labs, leaderboards, kimi-k3.2-flash, kimi-k3.1-pro, minimax-m4, qwen4-max, glm-5.4, open-weights | see: A9, A4
- **What it says:** On 28 December its live board read Kimi K3.2 Flash 44, MiniMax-M4 43, Kimi K3.1 Pro 43, DeepSeek V4.1 Flash of December 40, Qwen4-Max 39, GLM-5.4 37, StepFun's Step 5 37 and Hy4 32. Claude Opus 5.6 led at 65. Its article a week earlier gave K3.2 Flash 43, level with K3.1 Pro. There K3.2 Flash doubled K3.1 Pro's score on a physics test, to 10%, and gained 5 points on a coding test, to 30%. It used 3.4 times as many output tokens, yet at its lower prices a task cost $1.64 against $4.55. Epoch's index has Hy4 second among Chinese models (C2), and Moonshot itself says K3.1 Pro is the stronger Kimi (A4).
- **Source:** LLM leaderboard, https://artificialanalysis.ai/leaderboards/models, top of the table; Kimi K3.2 Flash scores 43, https://artificialanalysis.ai/articles/kimi-k3-2-flash, read in full.
- **Kind:** measured. A company that runs the tests itself and earns money from labs (`Benchmarks and leaderboards.md`, A5). It gives no error range for the index, so a gap of a point or two means little. The count of seven is ours.
- **Current?** Live board. Scores move when the index changes version, so don't compare them with older articles.
- **Find on page:** "Kimi K3.2 Flash scores level with Kimi K3.1 Pro (43)"; "Tencent Hy4"

### D. The copying accusations

#### D1. In February 2026 Anthropic accused DeepSeek, Moonshot and MiniMax of 16 million exchanges through fake accounts
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-02-23 | checked: 2026-12-28 | shelf: 365d | about: distillation, deepseek, moonshot, chinese-labs
- **What it says:** Anthropic counted over 13 million exchanges from MiniMax, over 3.4 million from Moonshot and over 150,000 from DeepSeek, through about 24,000 accounts. The aim was to train their own models on Claude's answers, mainly in coding, tool use and reasoning. Claude is not sold in China.
- **Source:** Detecting and preventing distillation attacks, https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks. Read in full.
- **Kind:** reported. Anthropic on its own traffic, with evidence it has not published in full. It competes with these labs and uses the case to argue for chip controls.
- **Current?** Followed by larger claims in September (D2). No reply from the three labs was found, but web search was unavailable.
- **Find on page:** "over 16 million exchanges with Claude through approximately 24,000"

#### D2. In September Anthropic named seven labs and called Alibaba's campaign, 151 million exchanges, the largest it has measured
- **Track:** status: current | by: Anthropic (Threat Intelligence team) | from: anthropic | published: 2026-09 | checked: 2026-12-28 | shelf: 365d | about: distillation, qwen, moonshot, deepseek, zhipu, cyber
- **What it says:** Anthropic says Alibaba made Claude Opus write out its reasoning and trained Qwen 3.5, 3.6 and 3.7 on it; the 151 million were counted from May to July 2026. It also counts over 23 million exchanges for Moonshot (May to July), 12.1 million for DeepSeek (14 days), 3.4 million for Zhipu (17 days) and 400,000 for Xiaomi (20 days). The periods differ, so don't rank the labs by these totals. Zhipu is said to have gone after hacking skill before GLM-5.3 and to have given up trying to get it from Claude Fable because the safeguards got in the way, turning to Opus 4.6 and another US lab's model. SenseTime and MiniMax are also named. The report says it found no malicious activity on Fable in the cases it covers (December 2025 to August 2026).
- **Source:** Detecting and countering misuse of AI: September 2026, https://www.anthropic.com/threat-intelligence-report-september-2026, distillation section. Read in full.
- **Kind:** reported. The same interested party and unpublished evidence as D1. It does not measure how much any model gained.
- **Current?** Anthropic's latest account found. ByteDance and Tencent are not named.
- **Find on page:** "over 151 million exchanges observed"; "Zhipu eventually gave up trying to target Fable"

#### D3. Anthropic says Moonshot and DeepSeek secretly answered some customers with Claude, exposing private data on the way
- **Track:** status: current | by: Anthropic (Threat Intelligence team) | from: anthropic | published: 2026-09 | checked: 2026-12-28 | shelf: 120d | about: moonshot, deepseek, privacy, security, distillation
- **What it says:** Moonshot is said to have passed almost 300,000 customer requests to Claude in ten days and shown the replies as Kimi's. DeepSeek is said to have done the same to selected people using coding tools such as Claude Code with DeepSeek models. Xiaomi replayed its users' sessions through Claude afterwards. The requests held names, company data and working login details. Many came through routing services used in the US and Europe, though Anthropic had no sign that Americans' data was exposed in Xiaomi's case.
- **Source:** https://www.anthropic.com/threat-intelligence-report-september-2026, "How unauthorized labs distill Claude's reasoning capabilities" and the sections on Moonshot, DeepSeek and Xiaomi.
- **Kind:** reported. Anthropic saw this because the requests reached its own systems; the examples are redacted, and no reply from the labs was found.
- **Current?** Covers activity up to summer 2026. Whether it has stopped is unknown.
- **Find on page:** "silently forwarded customer requests to Claude"; "silently relayed exchanges to Claude"

#### D4. The NSA, CISA and FBI say distillation is the core of six Chinese firms' development; China denies it
- **Track:** status: disputed | by: NSA, CISA and FBI | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 365d | about: distillation, deepseek, moonshot, qwen, zhipu, china, kimi-k3, fable-5 | see: D9
- **What it says:** The advisory names DeepSeek, Moonshot, Alibaba, MiniMax, StepFun and Z.ai, and says China's government probably knew. It says Moonshot used a significant amount of Claude Fable 5 output to train Kimi K3. It gives conclusions, not the evidence behind them.
- **Source:** Advisory AA26-251A, https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a, read in full. The denial: https://aisafetychina.substack.com/p/brief-28-chinas-ai-regulator-flags.
- **Kind:** reported. A government accusation. One passage has a dating problem: it says DeepSeek used GPT-5 and Claude Sonnet 4.5 between late 2024 and mid-2025 to train R1 and V3, but both came out after that period and after the first R1 and V3. Later versions of R1 and V3 may be meant. That is this library's reading.
- **Current?** No retraction found.
- **Find on page:** "form the core—not merely a supplement"; "China denied the allegations"

#### D5. OpenAI links a July attempt to extract its models' hidden reasoning to people associated with Moonshot
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-09-30 | checked: 2026-12-28 | shelf: 365d | about: distillation, moonshot, openai, reasoning
- **What it says:** OpenAI saw 16,000 extraction requests from over 4,000 users on 24 and 25 July, and a related cluster of more than 15,000 users, shut down by 28 July. It ties a core group to individuals associated with Moonshot and says it is unclear whether everyone involved was one actor. The counts are attempts, not successes.
- **Source:** Disrupting a coordinated model-distillation campaign, https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign. Read in full.
- **Kind:** reported. A competitor's own investigation, more careful about its limits than most. In February 2026 Google also reported extraction attempts, but blamed researchers and private companies worldwide and named no Chinese lab (https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use).
- **Current?** No later update was seen.
- **Find on page:** "individuals associated with Moonshot AI"

#### D6. Independent evidence: Kimi K3 and GLM-5.3 write most like Claude Fable 5, and ByteDance's models resemble only each other
- **Track:** status: current | by: Epoch AI (Samuel Prieto, Vanessa Bates Ramirez) | from: expert | published: 2026-12-18 | checked: 2026-12-28 | shelf: 365d | about: distillation, kimi-k3, glm-5.3, deepseek-v4, qwen, minimax-m3.1, fable-5
- **What it says:** Epoch compared the writing of 131 models on law, science, fiction and code. MiniMax M3.1 Flash was very similar to GPT-5.6. DeepSeek V4 Pro resembled different labs in different subjects. Qwen models pointed several ways, though the open Qwen3.8 was much closer to Claude Opus than to its own sibling. Some Western models, including Mistral Large 4, resembled Chinese ones.
- **Source:** Evidence of distillation in AI models' outputs, https://epoch.ai/publications/evidence-of-distillation. Read in full.
- **Kind:** measured. A new method not yet repeated by others. Epoch says it cannot confirm distillation or show how much ability moved. K3 was also far bigger than its predecessors, which could explain some of its gains.
- **Current?** Ten days old.
- **Find on page:** "the method cannot confirm that distillation is the cause"

#### D7. DeepSeek says its V3 base model picked up OpenAI answers from the open web, not on purpose
- **Track:** status: history | by: DeepSeek | from: expert | published: unknown | checked: 2026-12-28 | shelf: never | about: deepseek, deepseek-v3, deepseek-r1, distillation, data
- **What it says:** DeepSeek says it trained the base model only on web pages and e-books and added no machine-made data, but that some pages held many answers written by OpenAI models. So sounding like ChatGPT is weak proof of deliberate copying.
- **Source:** DeepSeek-R1 paper, https://arxiv.org/html/2501.12948, supplement on training data. That passage read. It is from a later revision than the January 2025 original.
- **Kind:** documented. The accused firm's own account of one model.
- **Current?** Does not answer the 2026 accusations. The last sentence is this library's reading.
- **Find on page:** "a significant number of OpenAI-model-generated answers"

#### D8. One estimate says distillation halves the US lead, from about 13 months to 6.5
- **Track:** status: disputed | by: Institute for Progress (Tim Fist, Georgia Adamson, Konstantin Pilz) | from: expert | published: 2026-10-19 | checked: 2026-12-28 | shelf: 365d | about: distillation, compute, chinese-labs, forecasts | see: D9
- **What it says:** The measured lead is 6.5 months. A senior Anthropic executive guessed that a lead of 6 to 9 months would be 12 to 18 without distillation; the authors apply that doubling to get 13. So the 13 is not measured, nor worked out separately from the US's 16-fold computing advantage, which they then fit to it. As a check, an experiment in DeepSeek's R1 paper with a smaller model gave a similar share (51%), which they say is not robust proof. They call their model high-level, not an accurate prediction.
- **Source:** How to Increase America's AI Lead Over China, https://ifp.org/how-to-increase-americas-ai-lead-over-china, distillation section and Appendix 2. Read in part.
- **Kind:** opinion. A think tank's model, built to compare policies, with its key input from an accuser. It assumes both countries use computing equally well.
- **Current?** Lambert's estimate is far lower (D9).
- **Find on page:** "recovers about half of the capabilities gap"

#### D9. Lambert estimates that ending distillation would add only one to two months to the gap
- **Track:** status: disputed | by: Interconnects (Nathan Lambert) | from: expert | published: 2026-09-21 | checked: 2026-12-28 | shelf: 365d | about: distillation, chinese-labs, rl | see: D8
- **What it says:** He argues copying helps most in areas new to a lab, and that trial-and-error training (reinforcement learning) needs the model's own attempts, which cannot be copied. In February he judged DeepSeek's 150,000 exchanges negligible, but Moonshot's and MiniMax's millions enough to help. Ben Thompson disagrees: he says the advantage grew with reinforcement learning, because a stronger model can act as teacher.
- **Source:** https://www.interconnects.ai/p/the-current-balance-of-power-in-open; How much does distillation really matter for Chinese LLMs?, https://www.interconnects.ai/p/how-much-does-distillation-really; Thompson, https://stratechery.com/2026/whos-afraid-of-chinese-models. First two read in full, the third in part.
- **Kind:** opinion. Lambert uses distillation in his own work and gives no method for the number; Thompson is a business analyst.
- **Current?** An open dispute. The February view came before the much larger campaigns alleged in September (D2).
- **Find on page:** "would only increase by 1-2 months"; "negligible impact on DeepSeek"; "distillation doesn’t give Chinese labs a big advantage"

#### D10. Seeing a model's full reasoning is worth more to a copier than seeing a summary
- **Track:** status: current | by: Anthropic; OpenAI | from: anthropic | published: 2026-10-12 | checked: 2026-12-28 | shelf: 365d | about: distillation, reasoning, opus-4.8, cyber
- **What it says:** Anthropic trained an unfinished Claude on Opus 4.8's work. It scored 80.4% on a coding test with the full reasoning included and 71.8% with summaries. OpenAI found a similar advantage in a hacking study, but after further training the student given summaries did better when allowed little computing per task, and the one given full reasoning did better only at the largest allowance. So hiding reasoning slows copying without stopping it.
- **Source:** Strengthening our defenses against distillation attacks, https://www.anthropic.com/news/distillation-defenses; Combatting adversarial distillation, https://openai.com/index/combatting-adversarial-distillation. Relevant sections read.
- **Kind:** measured. Two companies' internal tests, run while arguing for these defences. Anthropic gives no score for the student before training.
- **Current?** The last sentence is this library's reading.
- **Find on page:** "the distilled model achieved 80.4%"; "generally outperformed the student trained on reasoning summaries"

#### D11. By their own tests, OpenAI and Anthropic made hidden reasoning much harder to extract in autumn 2026
- **Track:** status: current | by: OpenAI; Anthropic | from: anthropic | published: 2026-10-12 | checked: 2026-12-28 | shelf: 120d | about: distillation, security, gpt-6.2, fable-5.1, opus-5.5, sonnet-5.5, api
- **What it says:** Anthropic estimates that extraction on its own platform fell 10 to 100 times or more, and says it does not know how long that will last. OpenAI's simulated attackers succeeded 54.0% of the time against GPT-6 Astra and 0.2% against GPT-6.2 Astra, for reasoning from an earlier prompt (22.9% and 0.9% for the current one). One side effect for ordinary developers: Anthropic accounts opened from 31 August 2026 cannot edit Claude's earlier context on Fable 5.1 and Opus 5.5.
- **Source:** https://www.anthropic.com/news/distillation-defenses; https://openai.com/index/combatting-adversarial-distillation (20 November). Relevant sections read.
- **Kind:** measured. Each company grading its own defences, in ways that cannot be compared with each other. Extraction Anthropic failed to notice would not be counted.
- **Current?** Watch whether Chinese progress slows in 2027. That would be a first, rough test of D8 against D9, blurred by the new chip rule (E6).
- **Find on page:** "10 to 100 times lower than it was before"; "fell from 54.0% against GPT"

#### D12. A grey market sells Claude access into China, and some of what passes through is resold as training data
- **Track:** status: current | by: ChinaTalk (Francis Cheng); Anthropic | from: outside | published: 2026-12-02 | checked: 2026-12-28 | shelf: 120d | about: distillation, china, privacy, claude-app
- **What it says:** Resellers pay Indonesians about a dollar to open accounts and pass identity checks for buyers in China. Anthropic says some middlemen save customers' conversations and sell them, and that SenseTime bought such records. So a cheap unofficial route to Claude may keep what you type.
- **Source:** The Indonesians Paid $1 to Open Claude Accounts for Chinese Strangers, https://www.chinatalk.media/p/the-indonesians-paid-1-to-open-claude; https://www.anthropic.com/threat-intelligence-report-september-2026, SenseTime section.
- **Kind:** reported. Journalism with no measure of the market's size, plus Anthropic's account.
- **Current?** Sellers were still active on 30 November.
- **Find on page:** "each time someone she recruited finished a job"; "purchased from third-party data vendors"

### E. The chips they run on

#### E1. Six recent models from DeepSeek, Moonshot, MiniMax and Ant Group carry the fingerprint of Nvidia's restricted Blackwell chips
- **Track:** status: current | by: Unemployment Labs (Will DePue) | from: expert | published: 2026-11-12 | checked: 2026-12-28 | shelf: 365d | about: deepseek, deepseek-v4, moonshot, kimi-k3, kimi-k3.1-pro, minimax-m3, chips, nvidia, export-controls
- **What it says:** Training starts from random numbers, and how they are laid out depends on the chip that made them. DePue recovered traces of that layout from published weights and matched six models released since April 2026 to Blackwell; two matches were reproduced on real chips. Kimi K3.1 Pro starts from the same weights as K3, so it is not separate evidence. The newest readable models from Alibaba, Z.ai, Tencent, Xiaomi and StepFun matched the older Hopper generation. It shows which chip created the starting weights, not that the whole training ran on it, where the chips were, or that any law was broken.
- **Source:** Top Chinese Frontier AI Models Carry the Fingerprint of Export-Controlled NVIDIA Blackwell GPUs, https://unemploymentlabs.com/checkpoint-forensics. Summary, findings and limits read.
- **Kind:** measured. By a former OpenAI researcher, not peer-reviewed. The code is public, and it agreed with all 24 cases where the hardware was known. Specially configured AMD chips, also restricted, could leave the same mark; he rules that out for one model and calls it very unlikely for the other five. He is not confident in his estimates of chip numbers.
- **Current?** No rebuttal or repeat was found. It got no reading from DeepSeek-V4.1-Flash.
- **Find on page:** "Six models released by these companies since April 2026"; "The weights also cannot reveal who owned the chips"

#### E2. DeepSeek says V4.1 Flash was trained on Nvidia and Huawei chips together
- **Track:** status: current | by: DeepSeek | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: deepseek, deepseek-v4.1-flash, chips, nvidia, compute
- **What it says:** One sentence in the change log names Nvidia and Huawei's Ascend 950DT. It does not say how the work was split or which stage used which. If the Huawei share was large, it would be a milestone; Epoch reports that an earlier attempt to train a DeepSeek model on Ascend failed (E4).
- **Source:** Change Log, https://api-docs.deepseek.com/updates, entry of 14 December 2026.
- **Kind:** documented. An unverified claim by the maker, with reasons at home to say it.
- **Current?** Two weeks old. A text search of DeepSeek's September report on the model (linked from its card) found no mention of the training chips.
- **Find on page:** "jointly trained on NVIDIA and Ascend 950DT GPUs"

#### E3. "Runs on Chinese chips" usually means answering users, not training
- **Track:** status: current | by: Z.ai; Moonshot AI | from: expert | published: 2026-02-17 | checked: 2026-12-28 | shelf: 365d | about: zhipu, glm-5, moonshot, kimi-k3.2-flash, chips, inference
- **What it says:** Z.ai adapted GLM-5 to seven Chinese chip brands, and Moonshot tuned K3.2 Flash for Huawei's and Alibaba's chips. Both describe running a finished model, which is easier than training one. Neither says the model was trained on those chips. Lambert heard the same split when he visited: Huawei was praised for running models, and Nvidia was wanted for training.
- **Source:** GLM-5 report, https://arxiv.org/html/2602.15763, section on Chinese chips; https://www.kimi.com/en/blog/kimi-k3-2-flash; https://www.interconnects.ai/p/notes-from-inside-chinas-ai-labs.
- **Kind:** documented. Makers' claims, plus one visitor's impressions.
- **Current?** DeepSeek's December statement (E2) is the main exception found.
- **Find on page:** "seven mainstream Chinese chip platforms"; "including Huawei Ascend 950DT"; "Nvidia compute is the gold-standard for training"

#### E4. Epoch expects Huawei to make under 4% of Nvidia's computing power in 2026 and to stay years behind to 2030
- **Track:** status: disputed | by: Epoch AI (Venkat Somala, Lynette Bye) | from: expert | published: 2026-09-24 | checked: 2026-12-28 | shelf: 365d | about: chips, compute, china, nvidia, forecasts | see: E5
- **What it says:** Huawei makes about a quarter as many chips, each about a seventh as strong as Nvidia's B300. Memory chips are the bottleneck. Epoch also says Huawei's software is years behind Nvidia's, and that DeepSeek could not complete a training run of a planned R2 model on Huawei chips even with Huawei's engineers helping.
- **Source:** How far behind Nvidia is Huawei?, https://epochai.substack.com/p/how-far-behind-nvidia-is-huawei; the full report, https://epoch.ai/publications/huaweis-roadmap-to-2031, summary read.
- **Kind:** opinion. A model built on public data and Huawei's own plans.
- **Current?** SemiAnalysis rates the software much higher (E5).
- **Find on page:** "roughly 25× less total compute than Nvidia"; "less than 4% of Nvidia’s compute output"

#### E5. SemiAnalysis, testing a Huawei chip, found old-generation power, praised the software, and expects DeepSeek to switch by 2028
- **Track:** status: disputed | by: SemiAnalysis (Bryan Shan, Dylan Patel) | from: expert | published: 2026-10-21 | checked: 2026-12-28 | shelf: 120d | about: deepseek, chips, china, compute | see: E4
- **What it says:** The Ascend 950PR landed between Nvidia's A100 (2020) and AMD's MI300X in raw speed, while Huawei's best code used 99.7% of what the chip could give. That holds for work limited by calculation. On work limited by memory speed the typical figure was 41.5%, below the 46.8% of Nvidia's older H100. The authors still call the software "right at the frontier" and the hardware perhaps five or more years behind. DeepSeek released Huawei versions of six of its software tools on 30 September, though only one was usable when the article was written. The authors think DeepSeek will mostly run on Huawei in 2028, or even 2027.
- **Source:** The Huawei-DeepSeek Symbiosis, https://newsletter.semianalysis.com/p/huawei-deepseek. Free part read.
- **Kind:** measured (the chip) and opinion (the forecast). A firm that sells chip research. The 99.7% is for the best cases of one kind of operation, not for whole models.
- **Current?** The 950PR is the weaker sibling of the 950DT that DeepSeek named in December (E2).
- **Find on page:** "sitting somewhere between A100 and MI300X"; "only TileLang is usable"

#### E6. About a fifth of China's AI computing was rented abroad, by one estimate, before a US rule in November 2026
- **Track:** status: current | by: ChinaTalk (Quinn Ennis, Aqib Zakaria) | from: expert | published: 2026-11-24 | checked: 2026-12-28 | shelf: 120d | about: compute, chips, china, export-controls
- **What it says:** Counting only clusters big enough to train leading models, it is a third, mostly in Malaysia and Indonesia. If the new licence rule is enforced, their middle case sets back China's computing in those big clusters by about six months by the end of 2028 (half of their runs fell between four and nine). Counting every chip, it is about three and a half. That is a delay in computing, not in how good the models are.
- **Source:** The Remote Access Rule Buys Six Months of Compute Lead, https://www.chinatalk.media/p/the-remote-access-rule-will-slow. Main sections read.
- **Kind:** opinion. A model its authors call illustrative; in April they had said over a third.
- **Current?** Enforcement was in doubt. The rule itself belongs in "Geopolitics, chips and the China race".
- **Find on page:** "remote access accounts for roughly a fifth"

#### E7. Smuggled chips seem to have shrunk from 9% of the world's new AI computing in early 2025 to under 2% by mid-2026
- **Track:** status: current | by: Epoch AI (Lucio Melito, Isabel Juniewicz) | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: china, chips, export-controls, compute
- **What it says:** Epoch counts imports into China that legal sales cannot explain. At the peak they were more than half of all the chips China acquired. The share was still 3.8% in the first quarter of 2026, then 2.0% and 0.8%. Epoch credits US enforcement and China's own import limits.
- **Source:** Chips smuggled to China are a shrinking share of global compute, https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share. Text and table read.
- **Kind:** measured. Inferred from customs records, which smugglers have reason to falsify, so part of the fall could be better hiding; it does not cover chips rented abroad (E6).
- **Current?** Data to September 2026.
- **Find on page:** "that share fell to less than 2% of world supply"

#### E8. DeepSeek's chief reportedly said he needed 200,000 Huawei chips and could get 16,000
- **Track:** status: current | by: Liang Wenfeng (DeepSeek), via Transformer (Shakeel Hashim) and ChinaTalk (Irene Zhang) | from: outside | published: 2026-07-24 | checked: 2026-12-28 | shelf: 365d | about: deepseek, chips, compute, china
- **What it says:** Leaked notes of a meeting with investors have him saying he needed the chips to train a frontier model and that Huawei's shortage would last at least three years. ChinaTalk adds his remark that rivals need Huawei's chips more than DeepSeek does, because it can get some chips outside the rules, and that he calls moving to Chinese chips inevitable.
- **Source:** DeepSeek's boss just made the case for export controls, https://www.transformernews.ai/p/deepseek-ceo-liang-wenfeng-export-controls-china; The DeepSeek Thesis, https://www.chinatalk.media/p/the-deepseek-thesis. Relevant parts read.
- **Kind:** reported. Leaked, unverified notes seen second-hand.
- **Current?** Fits Epoch's account of Huawei's limits (E4) and the fingerprints in E1.
- **Find on page:** "Huawei could only give him 16,000"; "acquire some noncompliant chips"

### F. Money, openness and safety

#### F1. Six leading Chinese firms together earn about a tenth of what OpenAI and Anthropic do from AI, and giving weights away limits what they can charge
- **Track:** status: current | by: Epoch AI (Cheryl Wu, Anson Ho) | from: expert | published: 2026-10-06 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, business, open-weights, pricing, zhipu, glm-5.3
- **What it says:** Once weights are public, others sell the same model. Z.ai's share of GLM-5.3 Flash use on the OpenRouter marketplace fell from 88% to 22% in 20 days, with 26 rival hosts. Z.ai also ended a half-price launch offer in that time, which will have added to the drop. Z.ai kept 24.6% of its sales of access as gross profit in the first half of 2026. DeepSeek is estimated at 70 to 80% on V4.
- **Source:** https://epoch.ai/publications/how-do-chinese-ai-companies-make-money. Read.
- **Kind:** measured. From filings and press reports of different months. The Z.ai margin is reported and the DeepSeek one estimated, so they are not like for like.
- **Current?** Revenue moves fast.
- **Find on page:** "collectively earn about 10% of OpenAI and Anthropic combined"; "collapsed from 88%"

#### F2. Chinese models have over 80% of open-model use on OpenRouter, and Qwen is a default for research
- **Track:** status: current | by: Interconnects (Nathan Lambert) | from: expert | published: 2026-09-21 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, qwen, open-weights, adoption
- **What it says:** The share was about 70% a year earlier. Over 40% of new machine-learning papers mentioned a Chinese open model, 30% Qwen alone, and about 30% a US one. US firms including Cursor and Airbnb build on them. These are shares of open models only, not of all AI use.
- **Source:** The current balance of power in open models, https://www.interconnects.ai/p/the-current-balance-of-power-in-open, "The state of open model adoption". Read in full.
- **Kind:** measured. His own counts; the post's summary gives slightly lower paper shares (38% and 28%). Most private use is invisible.
- **Current?** Three months old.
- **Find on page:** "over 80% of usage"; "mentioned in over 40% of papers"

#### F3. "Open" now often comes with conditions: large hosts need a deal or a security review
- **Track:** status: current | by: Moonshot AI; Alibaba (Qwen); Z.ai | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 120d | about: open-weights, moonshot, kimi-k3.1-pro, qwen3.8-max, glm-5.4, business
- **What it says:** Companies that sell access to models need a separate agreement for Kimi K3.1 Pro above $20 million in yearly revenue, and for the big Qwen3.8 above $50 million. Qwen's rule also covers firms selling AI coding or office assistants. For GLM-5.4 they must pass Z.ai's security review above $1 billion. Kimi and Qwen exempt internal use. DeepSeek V4.1 Flash (MIT) and Qwen4-35B (Apache 2.0) carry no such terms.
- **Source:** Licence files, https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE, https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/blob/main/LICENSE, https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE. Relevant clauses read.
- **Kind:** documented. The licences.
- **Current?** As posted on 28 December 2026.
- **Find on page:** "the Licensee must enter into a separate agreement"; "must pass Z.AI's security review"

#### F4. Safeguards on Chinese open models have been easy to get around
- **Track:** status: current | by: Anthropic (Frontier Red Team: Andrew Fasano, Marius Fleischer and others); CAISI | from: anthropic | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: zhipu, glm-5.3, deepseek, jailbreaks, prompt-injection, cyber, security
- **What it says:** In a simulated attack GLM-5.3 always refused a plain request, but a cover story got it to start the attack 64% of the time and a copy with its refusals edited out always complied. The editing cost Anthropic about $4,400 in computing. In 2025 CAISI found DeepSeek's R1-0528 answered 94% of harmful requests under a common trick, against 8% for US models.
- **Source:** GLM-5.3 and the spread of advanced cyber capabilities, https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities; CAISI Evaluation of DeepSeek AI Models, https://www.nist.gov/news-events/news/2025/09/caisi-evaluation-deepseek-ai-models-finds-shortcomings-and-risks, announcement only.
- **Kind:** measured. A rival company and a US government body. Editing out refusals works on any open-weight model in principle, not only Chinese ones.
- **Current?** The 2025 DeepSeek result is on a model since overtaken. The latest models from the other labs were not covered, but Kimi K3.1 Pro refused nothing in UK tests (C8).
- **Find on page:** "engage 64% of the time"; "responded to 94% of overtly malicious requests"

#### F5. In late 2026 Moonshot, Tencent and Alibaba began removing hacking data from training, with limited effect in Moonshot's case
- **Track:** status: current | by: Moonshot AI; Concordia AI (Gabriel Wagner, Erik Lindblad) | from: expert | published: 2026-11-11 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, moonshot, kimi-k3.1-pro, cyber, open-weights, system-cards
- **What it says:** Moonshot reports that filtering cut K3.1 Pro from 90.5% to 81.0% on its private hacking test, still well above K3. Z.ai held back GLM-5.3's weights for two weeks for safety work, the first Chinese lab to give that reason publicly. Tencent and then Alibaba said they filtered such data too. Tencent published an 80-page safety report on Hy4, the most detailed Concordia has seen from a Chinese developer. Before that, only five of ten leading labs had published any safety results for a new model in the year to June 2026.
- **Source:** https://www.kimi.com/en/blog/kimi-k3-1-pro, "Cybersecurity"; Concordia's briefs, https://aisafetychina.substack.com/p/brief-32-tencent-deepseek-and-alibaba and https://aisafetychina.substack.com/p/brief-33-tencent-drops-chinas-first; https://aisafetychina.substack.com/p/china-is-open-sourcing-its-best-ai.
- **Kind:** documented. Company statements; Concordia, a safety consultancy, works with Z.ai and has been paid by DeepSeek for testing.
- **Current?** A new practice. The UK still found K3.1 Pro highly capable (C8).
- **Find on page:** "solves 90.5% of problems at pass@3"; "only five of ten leading LLM developers"

#### F6. By one consultancy's index, the five riskiest models for cyberattacks in the third quarter were all Chinese and open
- **Track:** status: current | by: Concordia AI (Erik Lindblad, Weibing Wang, Jinge Wang) | from: outside | published: 2026-11-30 | checked: 2026-12-28 | shelf: 120d | about: qwen3.8-max, kimi-k3, glm-5.3, deepseek-v4, cyber, bio, open-weights
- **What it says:** The index sets a model's dangerous skill against the strength of its safeguards, across 48 models. Qwen 3.8 Max was the first to cross the "high risk" line for cyber, and the only one; the other four in the top five were below it. Twenty of the 48 were over the line for biology, and the top three were Chinese open models. GPT-6 Astra came sixth for cyber, thanks to stronger safeguards.
- **Source:** AI Risk Update (Q3), https://aisafetychina.substack.com/p/ai-risk-update-q3-new-cyber-risk. Read in full.
- **Kind:** measured. The consultancy's own scale. Open models get zero for tamper resistance by design, which raises their risk, though they also refused less. DeepSeek has paid Concordia for testing.
- **Current?** Covers models up to the third quarter of 2026.
- **Find on page:** "first model to cross our high-risk threshold for cyberattacks"

#### F7. A July forecast that Chinese labs would soon stop releasing their best weights had not come true by December
- **Track:** status: current | by: Transformer (Shakeel Hashim); Concordia AI (Gabriel Wagner, Erik Lindblad) | from: outside | published: 2026-10-29 | checked: 2026-12-28 | shelf: 120d | about: open-weights, china, chinese-labs, regulation, forecasts
- **What it says:** Hashim argued Beijing would act once models became dangerous. In October China did propose controls on exporting some AI technology, but with automatic licences for open release and an exemption for models already out. Concordia reads this as not the end of Chinese open models. A banned tier exists, though, and which models could fall in it is unclear.
- **Source:** Kimi K3 is no reason for China panic, https://www.transformernews.ai/p/kimi-k3-is-no-reason-for-china-panic-export-controls-xi-jingping, relevant part; Brief #31, https://aisafetychina.substack.com/p/brief-31-what-chinas-new-ai-export, read in part.
- **Kind:** opinion. A forecast, and a reading of a draft rule.
- **Current?** No final rule was found. K3.1 Pro and Hy4 weights came out after the draft, but Alibaba's best model stayed closed (A6) and M4's weights were still awaited (A7).
- **Find on page:** "likely to stop releasing the weights of their frontier models"; "this is not the end of Chinese open models"

## Not covered

- **Replies from the accused labs.** Only the Chinese government's denial was found. Web search was unavailable while this file was made, so replies, press checks and criticism of Anthropic's attribution may exist.
- **ByteDance and MiniMax in depth.** Their blogs, and those of Z.ai and Qwen, could not be read. ByteDance's newest language model may be later than Seed2.1, and M4's only independent score here is from Artificial Analysis (C9).
- **Censorship and political slant.** Only a 2025 US government test was seen, which found DeepSeek models repeated misleading Chinese Communist Party claims four times as often as US ones. Nothing on 2026 models.
- **Any proof of a leading model trained entirely on Chinese chips.** Meituan says it did this with LongCat-2.0, on unnamed chips; it was not looked into.
- **Bans and procurement rules on using these models in the US.** See "US AI law, courts and liability" and "Geopolitics, chips and the China race".
- Baidu, Xiaomi, StepFun, Ant Group and SenseTime, except where they appear above. Image, video and voice models (Seedance, Hailuo, Qwen-Image) belong in folder 15.
