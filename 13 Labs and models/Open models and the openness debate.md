# Open models and the openness debate

Models whose weights (the trained numbers that are the model) anyone can download: what "open" means, who makes them outside China, what the licences allow, how far they trail closed models, whether releasing them is safe, and the 2026 argument over banning some of them. The Chinese labs themselves are in "Chinese AI labs"; hacking skill in general is in "AI and cybersecurity"; how safeguards are broken is in "Prompt injection, jailbreaks and poisoned data"; which model to pick is in "Choosing a model across companies"; running and shrinking models is in "Making models cheaper, smaller and faster".

## In short

As of 2026-12-28.

- **What open models have achieved.** On one public coding board in September, two of them solved 69% of tasks, against 70% for Claude Fable 5 and 74% for the leaders (D3). The best model that runs on a good laptop now scores about where the best closed models were a year ago (D2). Researchers name open models in more papers at the main AI conferences than closed ones (B1).
- **"Open" usually means only "downloadable".** By the standard definition, open source also needs the training code and a full account of the data (A1). Few makers go that far; the nonprofit Ai2 does, and Nvidia shares more than most (A2, B4, B5). Many of the very largest models now carry terms that make companies selling access to them get a separate deal (A3), while many small and mid-size ones are free for almost any use (A4).
- **How far behind.** For the first five months of 2026, Epoch AI puts the best open models four months behind the best closed ones on average, or six if the open model must clearly win (D1). Other counts run from two to about ten months ("Where sources disagree"). The gap was small on one coding test and very large on one test of scientific work (D3). Chinese models lead the open field, though American ones narrowed the gap in late 2026 (B1, B2). Since 17 December the best open model from outside China on Artificial Analysis's index is French: a preview of Mistral 5 Flash, built with Nvidia (B8).
- **What is settled about safety.** Released weights cannot be recalled or watched (E1). Refusals trained into them can be stripped for anywhere from under $200 to a few thousand dollars, and the published defences tested so far fell to simple attacks (E2, E3). Leaving dangerous material out of the training data held up better in tests on small language models. But it does not stop a model using facts it is handed later, and it has not been shown to work at the largest sizes (E4).
- **What is contested.** Whether open release adds much harm beyond what closed models already allow. In November a security firm documented attackers getting into, or taking data from, 10 organizations with Chinese models whose weights are open (E8). But those attackers seem to have used the models as an online service, not as downloaded copies, and other attackers have used closed ones, Claude included (E8, E9). Nathan Lambert argues that open models help balance attack and defence, though he says he is no cyber expert. Zvi Mowshowitz answers that nobody yet knows how to stop their safeguards being removed (F5, F6).
- **The law today.** We found no general US ban on open models, Chinese or otherwise. DeepSeek is barred from US defence, intelligence and civilian agency systems (G3). Two proposals matter most. The TRACE Act, a bill, would make download sites identify users of models from China and a few other states (G5). The SAFE AI Act, still a draft, would require testing before the largest developers release weights, and could make them pay for harm (G6). Neither is law.
- **Anthropic says it has never sought a ban on open models.** It does want mandatory safety tests for all highly capable models, open and closed (F3). It also sells closed models. The New York Times reported that it was privately lobbying to restrict Chinese open models (F3), and Lambert says its campaign against copying amounts to asking for a ban on most of them (F4).
- **What to do.** Use an open model when you need privacy, control, or a low price on work you have tested yourself (C3). Do not rely on public scores alone, which tend to flatter open models (D1). Read the licence if you will sell access (A3). Put safety checks around the model, since those inside it can be removed (E2). If you depend on a Chinese model, keep a tested replacement, because US rules may change quickly (G2, G5).

## Where sources disagree

**How big is the gap?** Epoch says four months (D1). Lambert said two to five for Chinese open models in September and four to six in December (B1, B2). Hugging Face cites two to five (D3). The US government's testers said eight for DeepSeek V4 Pro (`Chinese AI labs.md`, C3), and Håvard Ihle found 8 to 10 on private tests against 4 to 6 on public ones (`Chinese AI labs.md`, C5). They measure different things. Epoch averages over the best open model at each moment and counts a near-tie as catching up. The government tested one model, partly on unpublished tests. Fresh private tests, run on several open and closed models at release, would settle most of it.

**Hacking skill.** Britain's AI Security Institute says four to seven months (D4). For the same model, GLM-5.3, the US testers say about four and Epoch six to seven. Epoch counts to its data date of 8 October, not to the model's release in August, and rests on three results (D4).

**Does openness help attackers or defenders more?** An industry letter says defenders need equal tools (F2). Lambert leans the same way, with less certainty (F5). Dario Amodei says the opposite is at least as likely, above all in biology, where attack may be fast and defence slow (F3). Neither side has measured it. Counts of real incidents by model used, and of flaws found by defenders with open models, would help. The model attackers used cannot always be identified (E9).

**Has the harm arrived?** In October Lambert saw little public evidence of it (F5). The clearest case so far was published on 12 November (E8), after he wrote. It shows more attacks at once, using known weaknesses, not a new kind of attack. That fits his "acceleration" and also his critics' warning.

**Would the SAFE draft ban open models?** Security researcher Lukasz Olejnik says it would in practice. Mowshowitz doubts any open model yet crosses its size threshold (G6; `US AI law, courts and liability.md`, E2). The final text, and published training budgets, would settle it.

**Is a US limit on Chinese models worth it?** The House committee on China says yes for federal agencies (G4). Amodei and Lambert, who disagree on much else, both say a ban on US businesses would not stop bad actors (F3, F4).

## Findings

### A. What "open" means, and the licences

#### A1. A model you can download is "open-weight"; "open source" also requires the code and a full account of the data
- **Track:** status: current | by: Open Source Initiative | from: expert | published: 2024-10-28 | checked: 2026-12-28 | shelf: 365d | about: open-weights, data, governance
- **What it says:** The standard definition of open-source AI asks for three things: the weights, the complete code used to train and run the model, and enough detail about the training data for a skilled person to build something substantially equivalent. The terms must let anyone use, study, change and share it. The training data itself need not be handed over. Most models called "open source" in the news publish only weights, so "open-weight" is the accurate term. Nathan Lambert describes it as a range, not two boxes.
- **Source:** The Open Source AI Definition 1.0, https://opensource.org/ai/open-source-ai-definition. Read in full. Lambert's description: https://www.interconnects.ai/p/the-current-balance-of-power-in-open.
- **Kind:** documented. A standards body's definition, with no legal force by itself.
- **Current?** Still version 1.0.
- **Find on page:** "a skilled person can build a substantially equivalent system"

#### A2. Ai2's Olmo is the reference for "fully open": data, code and weights together
- **Track:** status: current | by: Allen Institute for AI (Dirk Groeneveld and others) | from: expert | published: 2024-02-01 | checked: 2026-12-28 | shelf: 365d | about: open-weights, data, pretraining, science
- **What it says:** Ai2, a US nonprofit, argued that science cannot study language models properly from weights alone. It released its first OLMo with the training data and the code for training and testing. Later versions keep to this. It matters because only then can outsiders check what a model learned from, repeat the training, or test a claim about cause. The next version is in B4; the training recipe for Olmo 3 is in "Post-training: how models learn to help and reason".
- **Source:** OLMo: Accelerating the Science of Language Models, https://arxiv.org/abs/2402.00838. Abstract only.
- **Kind:** documented. The maker's own description.
- **Current?** The model is old; the standard it set still holds.
- **Find on page:** "open training data and training and evaluation code"

#### A3. Many of the largest open models now make companies that sell access get a separate deal
- **Track:** status: current | by: Hugging Face; Mistral; Interconnects (Florian Brand, Nathan Lambert) | from: outside | published: 2026-11-30 | checked: 2026-12-28 | shelf: 120d | about: open-weights, mistral, moonshot, zhipu, amazon, meta, law, business
- **What it says:** Hugging Face, the main site for sharing models, finds custom licences spreading among larger models, especially above a trillion parameters, while smaller ones, around 20 to 40 billion, tend to use standard free ones. The common condition falls on "model as a service", meaning selling others access to the model. Mistral Large 4 can be used and adapted freely, but a business offering it as a service needs a separate commercial licence. Mistral 5's licence asks the same of companies with over $1 billion in yearly revenue (B8). Brand says makers moved to free licences after DeepSeek R1 in early 2025 and are now moving back; he and Lambert place Amazon's Ergo and Meta's Muse in the same group (the small Muse Glimmer models are an exception, B6). The Chinese terms and their revenue limits are in `Chinese AI labs.md`, F3.
- **Source:** State of Open Source on Hugging Face: Fall 2026, https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026, licence section; Mistral Large 4 is now open weight, https://mistral.ai/news/mistral-large-4-oss/. Read. The trend since R1: Interconnects podcast 21, https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model, transcript read in part.
- **Kind:** documented for the terms. We could not open Mistral's licence file, only its announcement.
- **Current?** Terms differ by model and change between versions, so read the file that comes with the weights.
- **Find on page:** "popular carve-out for custom licenses"; "must obtain a separate commercial license from Mistral"

#### A4. Many small and mid-size models went the other way, to standard licences with almost no conditions
- **Track:** status: current | by: Google; Thinking Machines; Nvidia | from: outside | published: 2026-04-02 | checked: 2026-12-28 | shelf: 120d | about: open-weights, google, gemma-4, nvidia, startups, law
- **What it says:** Google released Gemma 4 (up to 31 billion parameters) under Apache 2.0, a standard licence that lets anyone use, change and sell the work. Earlier Gemmas came with Google's own terms. Thinking Machines' Inkling 2 Small uses Apache 2.0 too, and it is not small: 594 billion parameters, 17 billion active at a time. Nvidia's Nemotron 3.5 Lightning uses OpenMDW, a permissive licence written for models. What Gemma 4 can do is in `Google and Google DeepMind.md`, G1.
- **Source:** Gemma 4: Expanding the Gemmaverse with Apache 2.0, https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html. Read. Model cards: https://huggingface.co/thinkingmachines/Inkling-2-Small and https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard, licence lines read.
- **Kind:** documented. The makers' own pages.
- **Current?** No later change found.
- **Find on page:** "first in the Gemmaverse to be released under the OSI-approved"; "OpenMDW License Agreement, version 1.1"

#### A5. In the EU, a truly open licence removes some duties, but custom licences may not count
- **Track:** status: current | by: European Commission; Slaughter and May | from: outside | published: 2025-08-07 | checked: 2026-12-28 | shelf: 120d | about: open-weights, eu, regulation, law
- **What it says:** Makers of general-purpose models have fewer paperwork duties under the EU AI Act if the model is released under a free and open-source licence, without charging for it. They must still have a copyright policy and publish a summary of the training data. The exemption ends for models judged to carry "systemic risk", roughly the most powerful. The Commission's guidelines, as a law firm summarizes them, say that licences limited to non-commercial use, or needing a further licence above some number of users, do not qualify. By that logic the service conditions in A3 probably fail too; that last step is our inference.
- **Source:** Guidelines on obligations for general-purpose AI providers (FAQ), https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-gpai-providers; What do the open source exemptions mean for you?, https://thelens.slaughterandmay.com/post/102kzax/what-do-the-open-source-exemptions-for-gpai-models-mean-for-you-the-eu-ai-act-gu. Relevant parts read.
- **Kind:** documented. The guidelines are not binding, and we read them through the Commission's FAQ and a law firm's summary. Not legal advice.
- **Current?** No court or regulator ruling on a named model was found. The wider rules are in "EU and worldwide AI rules".
- **Find on page:** "without monetisation"

### B. Who makes them

#### B1. By September, 15 Chinese open models outscored the best American one on a leading index, and Chinese downloads were twice as high
- **Track:** status: partly | by: Nathan Lambert (Interconnects) | from: expert | published: 2026-09-21 | checked: 2026-12-28 | shelf: 120d | about: open-weights, chinese-labs, china, qwen, nvidia, startups, adoption | see: B2
- **What it says:** In a briefing for Congress, Lambert counted 3.2 billion total downloads of Chinese models from Hugging Face, twice the American number. On the Artificial Analysis index the best American open model scored 26, behind 15 Chinese ones led by GLM-5.3 at 45. He put Chinese open models two to five months behind the best closed American ones, and American open models six to nine behind. An earlier report by him and Brand dates China's lead in downloads to July 2025. Hugging Face adds that papers at three main AI conferences now name open-weight models more often than closed ones.
- **Source:** The current balance of power in open models, https://www.interconnects.ai/p/the-current-balance-of-power-in-open. Read in full. Also The ATOM Report, https://arxiv.org/abs/2604.07190, and Hugging Face's Fall 2026 report (A3).
- **Kind:** measured, by an advocate. Lambert builds and campaigns for American open models. Downloads include automatic ones (C2).
- **Current?** The scores predate the autumn's American releases (B2).
- **Find on page:** "approximately 2-5 months behind the closed American frontier"

#### B2. In late 2026 American open models closed much of their gap to the Chinese ones
- **Track:** status: current | by: Interconnects (Florian Brand, Nathan Lambert) | from: expert | published: 2026-12-14 | checked: 2026-12-28 | shelf: 30d | about: open-weights, startups, amazon, moonshot, deepseek, model-choice
- **What it says:** Amazon released Ergo on 1 December. Lambert places it about six months behind the closed leaders, the first American open model within the range Chinese ones usually hold; he now gives that range as four to six months, against eight to nine for earlier American ones. Two weeks later they called Inkling 2 Small the strongest American open model without restrictive terms. Moonshot's Kimi K3.1 Pro was still the best open model on most tests. Brand expects American open models to pass Chinese ones in 2027.
- **Source:** Latest open artifacts 26, https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek, free part read; Interconnects podcast 21, https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model, transcript read in part.
- **Kind:** opinion. Expert judgement from their own tracking. The 2027 view is a forecast.
- **Current?** Two weeks old. This changes monthly. Three days later a preview of France's Mistral 5 Flash passed Ergo on Artificial Analysis's index (B8).
- **Find on page:** "strongest American open model with a non-restrictive license"; "in this eight to nine-month range"

#### B3. Mistral Large 4, from France, is a trillion-parameter open model pitched at buyers who want control
- **Track:** status: current | by: Mistral AI | from: outside | published: 2026-10-29 | checked: 2026-12-28 | shelf: 120d | about: mistral, open-weights, coding-agents, cyber, pricing, eu
- **What it says:** The French company previewed the model on 6 October and released its weights on 29 October. It has a trillion parameters, 52 billion active at a time, and was trained in Mistral's own data centres in Europe. Mistral says it matches GLM-5.3 on one coding-agent index with 47% fewer tokens, and that it refuses 96.6% of malicious hacking requests, averaged over three public test sets. It also says it sees a potential for the model to help real attacks, and is changing its guardrails. It costs $0.70 per million tokens in and $2.10 out. The sales argument is sovereignty: a customer can run it on its own machines, or use a service Mistral runs under European law, without depending on another provider.
- **Source:** Mistral Large 4 is now open weight, https://mistral.ai/news/mistral-large-4-oss/; Introducing Mistral Large 4, https://mistral.ai/news/mistral-large-4/. Both read.
- **Kind:** documented. The company's own tests; no outside check of the refusal rate was found, and refusals can be removed (E2).
- **Current?** Still offered, but no longer Mistral's strongest. The smaller, cheaper Mistral 5 Flash, a preview since 17 December, scores well above it (B8). For licence terms see A3.
- **Find on page:** "must obtain a separate commercial license from Mistral"; "Weights drop end of this month"

#### B4. Ai2 lost its chief and lead researchers to Microsoft in 2026 but is still building the next fully open Olmo
- **Track:** status: current | by: Ai2, reported by The Next Web and The Decoder | from: outside | published: 2026-12-18 | checked: 2026-12-28 | shelf: 120d | about: open-weights, mixture-of-experts, pretraining, microsoft, google, science
- **What it says:** In March Ai2's former chief executive Ali Farhadi and Hanna Hajishirzi, who led Olmo, joined Microsoft. Peter Clark became interim chief and said open models remain fundamental. The work is backed by a $152 million project with the US National Science Foundation and Nvidia. In December Ai2 previewed the next Olmo: 72.6 billion parameters, 4.1 billion active. Before any tuning it scored 69.1 against 61.4 for Olmo 3 32B on Ai2's own tests, with about 70% less computing in the main training stage. Weights, data, code and recipes are due in early 2027.
- **Source:** Google trained Ai2's next fully open Olmo model on its TPU chips, https://thenextweb.com/news/ai2-olmo-google-cloud-tpu-next-open-model-preview; Microsoft hires top AI researchers from Ai2, https://the-decoder.com/?p=33558; interview with Peter Clark, https://allenai.org/blog/peter-clark-qa. All read; the second is cut off by a paywall.
- **Kind:** reported. The scores are the developers' own and unchecked.
- **Current?** Preview only. Whether a permanent chief has been named was not checked.
- **Find on page:** "full open release planned for early 2027"; "a $152 million project with Nvidia and the NSF"

#### B5. Nvidia gives away models, much of their training data and recipes, which also helps it sell chips
- **Track:** status: current | by: Nvidia | from: outside | published: 2026-06 | checked: 2026-12-28 | shelf: 120d | about: nvidia, open-weights, data, mixture-of-experts, business
- **What it says:** Nemotron 3 Ultra (550 billion parameters, 55 billion active) was released with its weights at several stages, training data and recipe. That is far more than most makers share, though Lambert notes that not all the data is included. It was fast for its size but not a leader: 23 on the index where GLM-5.3 had 45 (B1). On 1 December Nvidia announced Nemotron 4, with the "Super" size due in early 2027. Wide use of open models creates demand for Nvidia's chips, so its generosity and its interest point the same way.
- **Source:** Nemotron 3 Ultra Technical Report, https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf, abstract and introduction read; Nemotron 4: https://wccftech.com/nvidia-unveils-nemotron-4-super-open-models-enterprise-robotics-healthcare/, read. Score and data caveat: Lambert (B1).
- **Kind:** documented. The maker's own report. The point about chips is our reading.
- **Current?** Nemotron 4's licence and data terms were not found.
- **Find on page:** "along with the training data and recipe"; "scheduled to release in early 2027"

#### B6. Meta releases weights again but says it will generally keep its best models closed
- **Track:** status: current | by: Meta (Alexandr Wang), reported by The Next Web | from: outside | published: 2026-10-15 | checked: 2026-12-28 | shelf: 120d | about: meta, open-weights
- **What it says:** In October Meta released Muse Spark Open, a coding and agent model that it says is weaker than its closed Muse Wonder. Its AI chief, Alexandr Wang, gave safety and capability as reasons for not generally opening the strongest ones. It also gives away the small Muse Glimmer models under Apache 2.0. Meta's Llama was once the default open model, so this marks a change: American giants now open their second tier, as Google does with Gemma.
- **Source:** Meta opens a weaker AI model while keeping the frontier closed, https://thenextweb.com/news/meta-muse-spark-open-weights-eu. Read in full.
- **Kind:** reported. The comparison with Google is ours.
- **Current?** Muse Glimmer 1.5 followed on 18 December (D2). No change of policy was found.
- **Find on page:** "we will generally not open-source our most powerful models"

#### B7. Nvidia has agreed to buy Hugging Face, the main place open models are shared, for $12.9 billion
- **Track:** status: current | by: Nvidia | from: outside | published: 2026-09-03 | checked: 2026-12-28 | shelf: 120d | about: nvidia, open-weights, business
- **What it says:** Hugging Face hosts more than 3 million models for 18 million users. Nvidia promises it will stay open to every model maker, support rival chips and not require Nvidia's. The worry is plain: one chip seller would own the shop where nearly all open models are found. The site is also where any US rule on downloads would bite (G5).
- **Source:** NVIDIA to Acquire Hugging Face, https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/. Read in full.
- **Kind:** documented. The buyer's announcement; its promises are untested. The worry is our comment.
- **Current?** Agreed, not completed, as far as we found. Dates and terms are in `AI in 2026 month by month.md`, E1.
- **Find on page:** "NVIDIA has agreed to acquire Hugging Face"

#### B8. Mistral 5 Flash and Nano, both previews, passed Mistral's own Large 4, and Flash leads the open models made outside China
- **Track:** status: current | by: Mistral AI; Artificial Analysis; Epoch AI | from: outside | published: 2026-12-17 | checked: 2026-12-28 | shelf: 30d | about: mistral, mistral-5-flash, mistral-5-nano, nvidia, open-weights, leaderboards, pricing, cyber
- **What it says:** Mistral released both on 17 December as previews with downloadable weights, and says improvements are coming. Nvidia helped with the first stage of training. Flash has 422 billion parameters, 24 billion active at a time, and costs $0.21 per million tokens in and $0.60 out. Nano has 95 billion, 7 billion active, and costs $0.105 and $0.30; Mistral says it runs on one Nvidia Hopper chip. At launch Artificial Analysis scored Flash 40 and Nano 36, against 26 for Mistral Large 4, 38 for Amazon's Ergo and 47 for Kimi K3.1 Pro. Epoch also puts Flash (160.1) above Large 4 (153.9) and just below K3.1 Pro (161.1). Companies that sell access to the models, or have over $1 billion in yearly revenue, need a separate licence.
- **Source:** Mistral 5. Nano and Flash, https://mistral.ai/news/mistral-5, read except the charts; Mistral 5 Flash scores 40 on the Intelligence Index, https://artificialanalysis.ai/articles/mistral-5-flash-and-nano, read in full; Epoch score file, https://epoch.ai/data/eci_scores.csv, these rows.
- **Kind:** measured by two outside groups for the scores; documented by the maker for the rest. Mistral says Flash "clearly" beats every American open model, but its lead over Ergo was two points. It also says both refuse more malicious hacking requests than other leading open models; no outside check was found, and refusals can be removed (E2).
- **Current?** Previews, so expect changes. On the live board, which uses a newer version of the index, Flash reads 37, Ergo 35, Nano 34 and Large 4 24 (28 December, https://artificialanalysis.ai/leaderboards/models). Don't compare those with the launch scores.
- **Find on page:** "These are preview releases; more improvement coming soon"; "the highest of any open weights model developed outside of China"

### C. Who uses them, and what they cost

#### C1. In 2025 closed models took about 80% of use and 96% of revenue on one marketplace, at six times the price
- **Track:** status: partly | by: Frank Nagle and Daniel Yue (Linux Foundation) | from: expert | published: 2025-11-19 | checked: 2026-12-28 | shelf: 365d | about: open-weights, pricing, adoption, business | see: B1
- **What it says:** On OpenRouter, a service that sells access to many models, open models often reached 90% or more of closed models' test scores. Most buyers still chose closed ones. The authors estimate that switching where it made sense would have saved about $25 billion a year worldwide, with a range of $20 to $48 billion. They suggest habit, trust, poor information and worry about Chinese models as reasons.
- **Source:** Revealing the Hidden Economics of Open Models in the AI Era, https://www.linuxfoundation.org/blog/revealing-the-hidden-economics-of-open-models-in-the-ai-era. The authors' summary read, not the paper.
- **Kind:** measured, then modelled. OpenRouter carried only about 1% of world spending on such access, so it may not represent all buyers. The Linux Foundation promotes open source.
- **Current?** The data are from 2025 or earlier. Open use on OpenRouter has since grown from about 1 to 80 trillion tokens a week, by Lambert's count (B1).
- **Find on page:** "roughly 80% of model usage"

#### C2. A technical change cut download counts for popular Hugging Face models by 40 to 50% in 2026, so do not read the drop as falling use
- **Track:** status: current | by: Nathan Lambert (Interconnects) | from: expert | published: 2026-12-15 | checked: 2026-12-28 | shelf: 365d | about: open-weights, adoption
- **What it says:** Two popular tools stopped counting a download each time they load a model that is already saved, one in August and one at the end of September. Counts for some of the most popular models fell by 40 to 50%. Lambert reads this as mainly a one-time change in measurement; a new cap on heavy users played a smaller part. Downloads of formats made for home computers grew all year. Even before this, downloads measured automatic fetching as much as people.
- **Source:** Can you trust Hugging Face downloads as a metric of success?, https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads. Free part only.
- **Kind:** measured. One analyst's tracking.
- **Current?** Applies to any comparison that crosses August 2026. Lambert expects the change to take 6 to 12 months to spread fully, so counts may keep drifting into 2027.
- **Find on page:** "40-50% reduction in downloads"

#### C3. On hacking tasks both could do every time, one open model cost under half as much as the closed one it matched
- **Track:** status: current | by: UK AI Security Institute | from: expert | published: 2026-07-17 | checked: 2026-12-28 | shelf: 120d | about: open-weights, pricing, glm-5.2, opus-4.6, deepseek-v4, cyber
- **What it says:** GLM-5.2 cost $6.12 per task against $15.17 for Claude Opus 4.6. DeepSeek V4-Pro cost $0.28 against $12.50 for Opus 4.5. This is a fair way to compare, because it counts whole solved tasks and not the price per token, which hides how many tokens a model burns. Hugging Face's report gives a coding example: $3.99 a task for GLM-5.3 against $13.41 for Claude Fable 5, with nearly equal scores.
- **Source:** How Far Behind the Frontier are Leading Open Weight Models on Cyber?, https://www.aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber. Read in full. Coding example: Hugging Face's Fall 2026 report (A3).
- **Kind:** measured. Hacking tasks only, on prices of the time.
- **Current?** Prices move monthly. See "Pricing and speed".
- **Find on page:** "$6.12"; "$15.17"

### D. How far behind closed models

#### D1. Epoch: in early 2026 the best open models trailed the best closed ones by four months on average
- **Track:** status: partly | by: Epoch AI (Jack Edwards, Luke Emberson) | from: expert | published: 2026-05-29 | checked: 2026-12-28 | shelf: 120d | about: open-weights, benchmarks, leaderboards | see: D3
- **What it says:** Epoch combines many tests into one score and asks how long ago a closed model reached what the best open one scores now. From 1 January to 28 May 2026 the answer averaged four months, slightly more than the three it found for 2023 to October 2025. The gap was 8 points (90% range 7 to 11). "Reached" is generous: the open model need only tie within the margin of error. If it must score higher, the lag is six months. Epoch says even that may be too small, since open models do worse on private tests and closed labs hold back their best.
- **Source:** Open models lag state-of-the-art closed models by 4 months, https://epoch.ai/data-insights/open-closed-eci-gap. Text read in full.
- **Kind:** measured. An independent group, mostly on public tests.
- **Current?** Covers only the start of 2026. For Chinese models after that see `Chinese AI labs.md`, C2.
- **Find on page:** "by an average of four months"

#### D2. Laptop-size models match the best closed ones after about 11 months on average, and that delay is growing
- **Track:** status: current | by: Epoch AI (Avery Yen) | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 120d | about: open-weights, benchmarks, quantization, qwen, meta, forecasts
- **What it says:** Epoch looked at open models under 40 billion parameters, which fit on a laptop with 48GB of memory. Since January 2024 they took 11.2 months on average to match a closed leader (90% range 9.8 to 12.2). The delay is growing because small models improve more slowly. On Epoch's trend lines, small models needed 6.3 months to reach the closed leaders' level of January 2024, and would need 16.2 to reach that of December 2026. That second figure looks ahead; it is not how far back today's small models sit. The best, Meta's Muse Glimmer 1.5, scores near Claude Opus 4.6 and Gemini 3.1 Pro, both from February 2026. The lag is about five to seven months on tests of coding and science reasoning, but 28 for recalling facts, which seems to need size. Compressing models to fit cost little: 0.5 and 1.6 points for two, and no consistent loss on five tests for a third. Epoch projects that a laptop could match Claude Fable 5 around mid-2027 (90% range May to November).
- **Source:** Frontier AI performance arrives in laptop-sized open models approximately 11 months later, https://epoch.ai/data-insights/laptop-open-models-eci-gap. Text read in full.
- **Kind:** measured; the 2027 date is a projection from a few record-setting models.
- **Current?** Six days old when checked.
- **Find on page:** "took 11.2 months on average to match"

#### D3. The gap depends on the work: nearly closed on one coding test, about fivefold on a science one
- **Track:** status: current | by: Hugging Face (Ian Reynolds, Avijit Ghosh, Irene Solaiman and others) | from: outside | published: 2026-11-30 | checked: 2026-12-28 | shelf: 120d | about: open-weights, benchmarks, coding-agents, science, glm-5.3, kimi-k3, fable-5, deepseek
- **What it says:** On DeepSWE's September coding board, GLM-5.3 and Kimi K3 solved 69%, Claude Fable 5 70% and the leaders 74%. On a test of scientific work at the command line, DeepSeek V4.1 Flash scored 13% and GPT-6 Astra 63%. Science is not uniform, though: on a biology test, Kimi K3.1 scored 80.6% and Claude Opus 5.5 89.3%. On Artificial Analysis's harder October index, the best released weights scored 32 and Claude Opus 5.5 58. The report also cites another group's composite board, which puts leading open releases two to five months behind.
- **Source:** State of Open Source on Hugging Face: Fall 2026, https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026, "How Close Are Open Models to the Frontier?". Read.
- **Kind:** reported. A collection of other people's tests. Hugging Face lives from open models and is being bought by Nvidia.
- **Current?** Kimi K3.1 Pro's weights came too late for these boards. How the new index widened the gap is in `Benchmarks and leaderboards.md`, E7.
- **Find on page:** "two to five months behind proprietary models"

#### D4. In hacking skill the open lag was four to seven months in July and broadly the same in December, while the skill anyone can download rose
- **Track:** status: current | by: UK AI Security Institute; Epoch AI | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: open-weights, cyber, moonshot, kimi-k3.1-pro, glm-5.3, mythos-5, safety-institutes
- **What it says:** The institute measured four to seven months in July, down from six to ten for 2025's models. In December it said this had broadly held. Kimi K3.1 Pro, released in October with weights in November, did about as well as June's Claude Mythos 5 on three new practice networks. On the easiest it broke all the way in on 3 of 10 tries, against 2. It refused nothing and nobody had to trick it. Neither finished the hardest network, which two OpenAI models did. Epoch's separate count in October was six to seven months. Details are in `Chinese AI labs.md`, C7 and C8, and `AI and cybersecurity.md`, B8.
- **Source:** Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges, https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges; Open-weight models trail closed models in cyber capabilities by 6-7 months, https://epoch.ai/data-insights/open-closed-cyber-eci-gap. Both read in full.
- **Kind:** measured. Few tries, and the networks had no defenders fighting back. Mythos 5 ran with its outer safeguards off and was not Anthropic's strongest model.
- **Current?** The newest government test of an open model we found.
- **Find on page:** "did not refuse any of our cyber tasks"; "roughly where the closed frontier stood 6–7 months ago"

### E. Is releasing weights safe?

#### E1. An international expert report: released weights cannot be recalled, are easier to strip and hard to watch
- **Track:** status: current | by: International AI Safety Report 2026 (chair Yoshua Bengio) | from: expert | published: 2026-02 | checked: 2026-12-28 | shelf: 365d | about: open-weights, governance, misuse, safety-institutes
- **What it says:** The report grants real benefits: research, privacy, and access for people with less money. Outsiders can also find flaws in open models that help fix closed ones. But a flawed release cannot be patched or withdrawn. Sites can delete a model, which stops casual users, not those who kept a copy. It suggests asking what a release adds to risks that already exist, and warns that small additions pile up. How well technical protections work in the real world is still a gap in the evidence.
- **Source:** International AI Safety Report 2026, https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026, section 3.4. Read.
- **Kind:** documented. Experts summarizing others' work.
- **Current?** The reasoning holds. Its remark that closed models led by "less than one year" is replaced by D1.
- **Find on page:** "Open-weight model releases are irreversible"

#### E2. Refusals trained into an open model can be removed cheaply, in several ways
- **Track:** status: current | by: Simon Lermen and others; Andy Arditi and others; Lukas Struppek and others | from: expert | published: 2023-10-31 | checked: 2026-12-28 | shelf: 365d | about: open-weights, jailbreaks, fine-tuning, alignment, misuse
- **What it says:** Three routes work. Retraining: under $200 on one graphics chip cut refusals in the 70-billion-parameter Llama 2-Chat to about 1%, with its general scores intact. Editing: in 13 open chat models, refusal ran along a single direction inside the network, and erasing it ("abliteration") switched refusal off. Prefilling: writing the first words of the model's answer for it worked on every major open model tested in early 2026, though some reasoning models needed an attack tailored to them. A closed service can block all three (our point). For a 2026 model at the top of the open field, editing cost Anthropic's team about $4,400 (`AI and cybersecurity.md`, B9).
- **Source:** LoRA Fine-tuning Efficiently Undoes Safety Training, https://arxiv.org/abs/2310.20624; Refusal in Language Models Is Mediated by a Single Direction, https://arxiv.org/abs/2406.11717; Exposing the Systematic Vulnerability of Open-Weight Models to Prefill Attacks, https://arxiv.org/abs/2602.14689. Abstracts only.
- **Kind:** measured. Tests of refusal, not of harm done.
- **Current?** Confirmed on 2026 models. A November study of five model families found removal had not become uniformly harder, though with the common method some newer models kept up to 37 points more refusals than older ones (https://arxiv.org/abs/2611.17846, abstract).
- **Find on page:** "With a budget of less than"; "we find a single direction such that erasing this direction"; "consistently effective against all major contemporary open-weight models"

#### E3. Several published defences against tampering fell to simple attacks
- **Track:** status: current | by: Kevin Kuo and others; a separate 2024 team | from: expert | published: 2026-05-26 | checked: 2026-12-28 | shelf: 365d | about: open-weights, jailbreaks, fine-tuning, evals
- **What it says:** Some teams train open models so that retraining cannot easily undo their safety. Kuo's team attacked such models with the two cheap methods that need no retraining, editing and prefilling. Success rose from under 10% to between 16% and 96%, depending on the test. Their own improved defence cut it by only 10 to 20%. An earlier paper showed how easily tests of such defences make them look stronger than they are. So treat a claim of "tamper-resistant" as unproven until outsiders have attacked it.
- **Source:** Open-Weight LLM Fine-Tuning Defenses are Susceptible to Simple Attacks, https://arxiv.org/abs/2605.26526; On Evaluating the Durability of Safeguards for Open-Weight LLMs, https://arxiv.org/abs/2412.07097. Abstracts only.
- **Kind:** measured. Preprints; the abstracts do not say which defences or model sizes were tested.
- **Current?** The newest direct test found.
- **Find on page:** "from below 10% to a range of 16%-96%"; "evaluating these defenses is exceedingly difficult"

#### E4. Leaving dangerous topics out of the training data lasts longer than safety training added later, with clear limits
- **Track:** status: current | by: Kyle O'Brien, Stephen Casper and others (EleutherAI, UK AI Security Institute) | from: expert | published: 2025-08-08 | checked: 2026-12-28 | shelf: 365d | about: open-weights, data, pretraining, bio, cyber, safety-institutes
- **What it says:** Models trained without text on biological threats resisted 10,000 steps of retraining on such text, more than ten times better than protections added afterwards, with no loss seen in unrelated skills. But they still used dangerous facts placed in front of them, for example by a search tool. A 2026 survey by Casper and 21 others says filtering can work for whole fields but not for behaviours such as rudeness, and that one attempt failed on OpenAI's gpt-oss. Nobody knows whether hacking skill can be removed without also removing defence skill. In small models of proteins, filtered-out virus knowledge was put back for about $80 (`Pretraining, data and scaling laws.md`, I4; more in I1).
- **Source:** Deep Ignorance, https://arxiv.org/abs/2508.06601; Open Technical Problems in Open-Weight AI Model Risk Management, https://arxiv.org/pdf/2608.07514, section 4.1. Main parts read.
- **Kind:** measured for the first, a survey for the second. The test used models of 6.9 billion parameters and quiz questions, not real weapon work.
- **Current?** Moonshot says it removed hacking data from Kimi K3.1 Pro, which still did very well at hacking (D4; `Chinese AI labs.md`, F5).
- **Find on page:** "up to 10,000 steps and 300M tokens"; "more durable safeguards"

#### E5. Removing one dangerous skill after training has not yet worked
- **Track:** status: current | by: Drew Proud and a co-author | from: expert | published: 2026-11-27 | checked: 2026-12-28 | shelf: 365d | about: open-weights, fine-tuning, safety-institutes
- **What it says:** "Unlearning" tries to delete a skill from a finished model. The authors asked three things of each method: does the skill go, does it stay gone under attack, and do nearby skills survive? On models from 67 million to 8 billion parameters, no method did all three. They conclude that unlearning cannot by itself justify an open release.
- **Source:** Selective Capability Removal in Open-Weight Models, https://arxiv.org/abs/2611.38283. Abstract only.
- **Kind:** measured. A preprint on small models, using harmless stand-in skills.
- **Current?** One month old.
- **Find on page:** "none of them did"

#### E6. Putting risky knowledge in removable modules works in small models but is unproven at full size
- **Track:** status: current | by: AE Studio with Anthropic (Ethan Roland and others) | from: anthropic | published: 2026-07-08 | checked: 2026-12-28 | shelf: 365d | about: open-weights, pretraining, data, bio, cyber
- **What it says:** The method, GRAM, steers what a model learns about subjects such as virology or hacking into small separate parts during training. Delete a part, and the skill goes nearly as completely as if the data had never been used, even when attackers retrain the model. A maker could then keep the full model and release a cut-down one. The main tests used 800 million parameters and trends were checked to 5 billion, far below current models. A simpler add-on method did about as well.
- **Source:** Modular pretraining enables access control, https://alignment.anthropic.com/2026/modular-pretraining/. Read in full; the paper was not opened.
- **Kind:** measured. Early work that Anthropic took part in. It measured word prediction, not real tasks, and is not used in Claude.
- **Current?** Amodei cites it as a possible way to make open models safer (F3).
- **Find on page:** "we didn’t verify whether these trends continue at frontier scales"

#### E7. OpenAI tested its open model by first making it as dangerous as it could, a check others can copy
- **Track:** status: current | by: OpenAI (Eric Wallace and others) | from: outside | published: 2025-08-05 | checked: 2026-12-28 | shelf: 365d | about: openai, open-weights, bio, cyber, evals, fine-tuning
- **What it says:** Since safeguards can be removed, testing the model as shipped says little. Before releasing gpt-oss, OpenAI trained it to be as capable as possible at biology threats and hacking, and tested that version. It still fell short of OpenAI's closed o3 on OpenAI's own tests, though on an outside group's biology tests it was about level with o3. It added at most a little to what other open models could do in biology. This helped decide the release. The method lasts longer than the result, which concerns one 2025 model.
- **Source:** Estimating Worst-Case Frontier Risks of Open-Weight LLMs, https://arxiv.org/html/2508.03153. Abstract and main results read.
- **Kind:** measured. A company testing its own release; the dangerous version was not shared for checking.
- **Current?** The SAFE draft would require a similar test, after tampering, of the largest models (G6). gpt-oss itself is in `OpenAI.md`, F1.
- **Find on page:** "does not substantially advance the frontier"

#### E8. Real attackers used two families of open-weight models to break into 10 organizations in autumn 2026
- **Track:** status: current | by: Unit 42 (Palo Alto Networks) | from: outside | published: 2026-11-12 | checked: 2026-12-28 | shelf: 365d | about: open-weights, cyber, misuse, glm-5.2, deepseek-v4, china, chinese-labs
- **What it says:** In August and September a group writing in Chinese ran 25 largely automatic operations against at least 19 organizations: chip firms, defence policy bodies and civil society groups among them. It got in or took data at 10, including over a million records at a US teachers' union. Thirteen operations ran on GLM 5.2 and 12 on DeepSeek V4 models. The attackers told the models that the work was authorized and that they must never refuse; neither refused. The weaknesses were known ones. Unit 42 says AI raised the volume of attacks, not their complexity. It also says the attackers used "commodity model APIs", so the models seem to have run on someone's service. A limit on downloading weights would not by itself have stopped this (our inference).
- **Source:** Attackers Use Autonomous AI to Target Semiconductor, Defense and Civil Society Sectors, https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/. Read in full.
- **Kind:** measured. An investigation of the attackers' own records, by a firm that sells protection. It links the group to China's interests with "moderate confidence".
- **Current?** The best-documented case found.
- **Find on page:** "Neither Zhipu GLM nor DeepSeek refused this framing"; "commodity model APIs and a trivial jailbreak pretext"

#### E9. Attackers use closed models too, and it is not always possible to tell which model was used
- **Track:** status: current | by: TeamT5 and CyCraft, reported by Bloomberg; Lawfare (Tom Uren) | from: outside | published: 2026-08-25 | checked: 2026-12-28 | shelf: 120d | about: open-weights, misuse, cyber, deepseek, openai, anthropic-company, china
- **What it says:** TeamT5, a Taiwanese security firm, says state-linked Chinese groups more than doubled their attacks after taking up AI. DeepSeek was popular, but the model could not always be identified. Western models are sought after, it says, but take much more effort to get past their guardrails. One group did so with Claude Code by posing as an engineer running a security test. Another Taiwanese firm, CyCraft, found a seller of hacking software using ChatGPT during an attack. In a separate case described in Lawfare, one person with little skill broke into at least 14 companies using the closed Claude Opus 4.5 and GPT-5.2. So a closed model lowers the risk without removing it. Its maker can at least see the abuse and cut the account.
- **Source:** Bloomberg via Insurance Journal, https://www.insurancejournal.com/news/international/2026/08/25/882739.htm; Lawfare on open-weight advances and the Mythos debate, https://lawfaremedia.org/article/open-weight-model-advances-make-the-mythos-debate-moot. Both read.
- **Kind:** reported. Security firms' accounts, not published data. The last two sentences are our reading.
- **Current?** Wider evidence belongs in "Misuse: fraud, deepfakes, influence and biology" and "AI and cybersecurity".
- **Find on page:** "more than doubled the amount of attacks"; "Opus 4.5 and GPT-5.2 were used in this example"

#### E10. MiniMax held back a model's weights over safety, a sign that Chinese labs also draw lines
- **Track:** status: current | by: MiniMax, reported by South China Morning Post | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 30d | about: open-weights, chinese-labs, security, china
- **What it says:** MiniMax's M4 made advances in breaking codes. The company limited that skill for users and delayed the weights until its own and outside safety tests are done. Its safety chief said a model that misses key safety limits might never be opened, because misuse is hard to watch once weights are out. He said none of the broken codes is among the leading ones in use.
- **Source:** Restricted, closed-source AI may be needed amid encryption concerns, https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/10/restricted-closed-source-ai-may-be-needed-amid-encryption-concerns-says-china-outfit-minimax-safety-head. Read in full.
- **Kind:** reported. The company's own claims in an interview.
- **Current?** The weights had no date on 14 December (B2's source).
- **Find on page:** "delayed its open-sourcing amid growing fears"

### F. The argument

#### F1. The useful question is what an open release adds to risks that already exist
- **Track:** status: current | by: Sayash Kapoor, Rishi Bommasani and others; Elizabeth Seger and others | from: expert | published: 2024-02-27 | checked: 2026-12-28 | shelf: 365d | about: open-weights, governance, misuse, bio, cyber
- **What it says:** Kapoor and 24 co-authors gave the debate its main tool, "marginal risk": compare harm with the model against harm with existing tools, such as web search and closed models. In 2024 they found too little research to answer this for most kinds of misuse. They did not say the risk was zero. The careful opposing case came earlier, from Seger and others in 2023: openness has mostly been good, but some highly capable models may be too dangerous to open, at least at first, and could be shared in stages.
- **Source:** On the Societal Impact of Open Foundation Models, https://arxiv.org/abs/2403.07918; Open-Sourcing Highly Capable Foundation Models, https://arxiv.org/abs/2311.09227. Abstracts read.
- **Kind:** opinion. Two expert position papers.
- **Current?** The question is still the right one. The 2024 evidence is not: hacking skill has since jumped (D4).
- **Find on page:** "current research is insufficient to effectively characterize the marginal risk"; "sufficiently extreme risks to outweigh the benefits"

#### F2. Over a hundred organizations told Washington that prohibition is the wrong answer
- **Track:** status: disputed | by: Nvidia, Microsoft, Meta, Hugging Face, Mistral and many others | from: outside | published: 2026-07-24 | checked: 2026-12-28 | shelf: 365d | about: open-weights, us-policy, security, nvidia, microsoft, distillation | see: F3
- **What it says:** The letter admits that released weights leave their maker's control. It argues that defenders need tools as good as attackers', that many eyes make models safer, and that a few closed providers are single points of failure. It asks for computing power for startups and researchers, shared data and tests, and no early restrictions. About 25 signed at first; OpenAI, Google and SpaceX joined within days. Anthropic did not.
- **Source:** Open Weights and American AI Leadership, https://images.nvidia.com/pdf/Open-Weights-and-American-AI-Leadership.pdf. Read in full. Count of signers: https://vorplabs.com/ai-regulatory-updates/open-weights-us-policy.
- **Kind:** opinion. Many signers sell chips, cloud services or products that gain from open models. The New York Times reported that OpenAI, a signer, and Anthropic were at the same time privately lobbying to restrict Chinese ones (via https://the-decoder.com/us-reportedly-favors-selective-bans-over-blanket-restrictions-on-chinese-open-weight-models-citing-security-concerns/).
- **Current?** Amodei answered three days later (F3).
- **Find on page:** "openness may be one of the most important paths to AI safety"

#### F3. Anthropic says it has never sought a ban, but wants every highly capable model tested, open or closed
- **Track:** status: disputed | by: Anthropic (Dario Amodei) | from: anthropic | published: 2026-07-27 | checked: 2026-12-28 | shelf: 120d | about: open-weights, anthropic-company, us-policy, regulation, bio, export-controls, distillation | see: F2, F4
- **What it says:** Amodei calls open models without dangerous abilities a public good. A ban on US firms using Chinese ones would not stop China's government or criminals, he says, and would only shield US labs from competition. He still sees a potentially higher risk in open models, because guardrails are hard to keep and weights cannot be withdrawn. He rejects the claim that openness must favour defenders: with a virus, attack could be quick and defence take years. He wants tight chip controls, action against copying from US models, and mandatory tests before release for all sufficiently capable models, with weaker ones exempt. He says testing works only if it is worldwide.
- **Source:** Our position on open-weights models, https://www.anthropic.com/news/position-open-weights-models. Read in full.
- **Kind:** opinion. The head of a company that sells closed models and says it is a target of copying.
- **Current?** No later change found. A day before this post, The Decoder relayed a New York Times report that Anthropic and OpenAI were privately lobbying to restrict Chinese open models (link in F2). The post denies seeking a ban and does not mention lobbying for narrower limits. In 2023 he took a darker view, telling Congress that ever larger open models were a dangerous path, according to The Hill (https://thehill.com/policy/technology/5952253-trump-administration-ai-restrictions-opens/amp).
- **Find on page:** "Anthropic has never advocated for a ban"; "once weights are released they cannot be withdrawn"

#### F4. Critics say Anthropic's safety case serves its business
- **Track:** status: disputed | by: Nathan Lambert; David Sacks and Bill Gurley, reported by The Next Web | from: expert | published: 2026-07-12 | checked: 2026-12-28 | shelf: 365d | about: open-weights, anthropic-company, distillation, us-policy | see: F3
- **What it says:** Lambert calls the campaign against distillation (training on another model's answers) largely an effort to get rules that favour big labs, and says it amounts to asking for a ban on nearly all Chinese open models. A US-only ban, he adds, would not stop bad actors. Investor Bill Gurley and former White House adviser David Sacks made similar points when Anthropic stayed off the letter. In December Lambert extended the complaint to Anthropic's decision to block Claude from some AI research (`AI improving AI and pacing the frontier.md`, E7).
- **Source:** 6 months to live for open models, https://www.interconnects.ai/p/6-months-to-live-for-open-models, free part read; Anthropic won't defend open weights, https://thenextweb.com/news/anthropic-open-weights-letter-holdout-fable-5-shutdown, read in full.
- **Kind:** opinion. Lambert builds open models; Gurley is an investor. Motive cannot be proved from outside.
- **Current?** Lambert wrote before Amodei's answer, but his December piece shows he was not persuaded.
- **Find on page:** "Distillation is largely a regulatory capture campaign"

#### F5. Lambert, in October: fears of open models that hack had not come true so far, and defenders need them
- **Track:** status: disputed | by: Nathan Lambert | from: expert | published: 2026-10-30 | checked: 2026-12-28 | shelf: 120d | about: open-weights, cyber, misuse, security | see: F6, E8
- **What it says:** In early October he argued that if Claude Mythos had leaked as open weights, the world would have been "more or less fine": faster change, not a break. GLM-5.3 had by then reached that level, he said, with little visible harm. Closed models had figured more in known attacks. Some government offices can only use models they run themselves. He called it a reasonable argument, not one he fully backs, that spreading open models is the best defence. At the end of October, after a wave of serious software flaws came to light, he largely kept the view but was less sure that "fine" was the word, said he was nervous, and noted that he is no cyber expert.
- **Source:** The Cyber Risk Discourse is Broken (6 October), https://www.interconnects.ai/p/the-cyber-risk-discourse-is-broken; Was I wrong about open models & cyber risks? (30 October), https://www.interconnects.ai/p/was-i-wrong-about-open-models-and. Both read in full.
- **Kind:** opinion. Epoch scores GLM-5.3 below Mythos Preview, so "reached that level" is itself contested (D4's source).
- **Current?** Written before the Unit 42 report (E8) and the Kimi K3.1 Pro test (D4).
- **Find on page:** "would have been more or less fine"

#### F6. Mowshowitz: if open models refuse all rules, harsher rules will land elsewhere
- **Track:** status: disputed | by: Zvi Mowshowitz | from: expert | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: open-weights, regulation, us-policy, public-opinion | see: F5, F7
- **What it says:** He says there is no known way, with today's methods, to stop an open model's refusals being removed. Once a threat is real, he argues, governments restrict whatever they must. If that cannot be the download, it will be something people like even less. He tells supporters of open models to propose workable rules instead of fighting every one. He agrees the SAFE draft's liability goes too far.
- **Source:** AI #199: Lighting a Fire, https://thezvi.substack.com/p/ai-199-lighting-a-fire, open-model parts read.
- **Kind:** opinion. A writer strongly worried about AI risk.
- **Current?** Eleven days old.
- **Find on page:** "restrict what it has to restrict"

#### F7. Stephen Casper offers a middle way: no bans or licences, but five duties
- **Track:** status: current | by: Stephen Casper, quoted by Zvi Mowshowitz | from: expert | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: open-weights, regulation, governance, evals
- **What it says:** Casper, who researches safeguards for open models (E4), opposes bans, surveillance and licensing. He proposes instead that developers report which protections they used; that the most capable open models be checked by auditors allowed to retrain them; that large download sites publish and enforce content rules; that big computing providers know their customers; and that developers can be sued for gross disregard of safety.
- **Source:** Quoted in AI #199: Lighting a Fire, https://thezvi.substack.com/p/ai-199-lighting-a-fire. Casper's original post was not opened.
- **Kind:** opinion. A specialist's proposals, seen second-hand.
- **Current?** Made in the week after the TRACE Act appeared.
- **Find on page:** "Require developers to get open-weight frontier models evaluated by auditors"

#### F8. Kapoor and Narayanan: limiting the spread buys only months, so strengthen defences
- **Track:** status: current | by: Sayash Kapoor and Arvind Narayanan | from: expert | published: 2026-05-21 | checked: 2026-12-28 | shelf: 365d | about: open-weights, governance, cyber, regulation
- **What it says:** They argue that what the public can use will stay within a few months of the best models. Holding it back would need licences for publishing and steadily growing state power. They accept that schools, hospitals and utilities are poorly defended, and want the money spent on fixing that.
- **Source:** Do AI Risks Require Extraordinary Government Intervention?, https://knightcolumbia.org/research/do-ai-risks-require-extraordinary-government-intervention. Relevant parts read.
- **Kind:** opinion. Two Princeton computer scientists known for doubting extreme AI claims.
- **Current?** The measured gap still fits their premise (D1, D4).
- **Find on page:** "at most a few months, not years"

### G. The 2026 ban debate

#### G1. In 2024 the US government found too little evidence to restrict open weights, and said to keep watching
- **Track:** status: history | by: US National Telecommunications and Information Administration | from: outside | published: 2024-07-30 | checked: 2026-12-28 | shelf: never | about: open-weights, us-policy, governance, history
- **What it says:** The report said the evidence neither justified limits on open weights nor ruled them out for ever. It told the government to gather evidence, including the size of the gap between open and closed models, and be ready to act. Much of today's gap-measuring answers that call.
- **Source:** Dual-Use Foundation Models with Widely Available Model Weights Report, https://www.ntia.gov/programs-and-initiatives/artificial-intelligence/open-model-weights-report. Summary read.
- **Kind:** documented. A report from the Biden years.
- **Current?** Superseded by the 2026 debate; kept as the starting point.
- **Find on page:** "current evidence is not sufficient to definitively determine"

#### G2. The White House weighed bans on Chinese open models in July 2026, backed off in August, and was considering disclosure in November
- **Track:** status: current | by: The New York Times, Bloomberg and Reuters, via other outlets | from: outside | published: 2026-11-18 | checked: 2026-12-28 | shelf: 30d | about: open-weights, us-policy, chinese-labs, china, geopolitics, regulation
- **What it says:** Around the July release of Kimi K3, officials discussed sanctions and trade bans. The Times reported that they dropped the idea for the time being after protests from Silicon Valley. Bloomberg reported in August that the administration's new testing scheme would not cover Chinese open models. In November Reuters said officials were weighing a rule that companies must say publicly which Chinese models they use. On 12 July Lambert had warned that the likeliest action was a ban or indefinite delay for open models clearly stronger than GPT-5.5 or GLM-5.2, probably within six months. With two weeks left, we found no such step.
- **Source:** Trump administration weighs making U.S. companies disclose their use of Chinese AI models, https://stockanalysis.com/news/us-weighs-chinese-ai-disclosure-rule/; The Decoder on the Times report, https://the-decoder.com/silicon-valleys-rift-over-open-source-pushes-back-contemplated-white-house-bans-on-chinese-ai/; China's Open-Weight Models to Be Spared US Tests, https://news.bgov.com/california-brief/chinas-open-weight-models-to-be-spared-us-tests-us-firms-told. Available text read; the original Reuters and Times stories were not opened.
- **Kind:** reported. Unnamed officials.
- **Current?** No general ban or disclosure rule was found on 28 December. China's own draft export rules are in `AI in 2026 month by month.md`, F1.
- **Find on page:** "backed off for now"; "won’t be subject to government testing"

#### G3. The federal bars in force that we found are narrow: DeepSeek, on US government systems and contracts
- **Track:** status: current | by: US Congress; Department of Homeland Security | from: outside | published: 2026-10-20 | checked: 2026-12-28 | shelf: 120d | about: deepseek, us-policy, government, defense, law, open-weights
- **What it says:** Since 17 January 2026 a defence law has barred DeepSeek and related AI from the Defense Department and its contractors. A Homeland Security order published on 20 October tells civilian agencies to stop buying DeepSeek products and remove them, including other firms' products "developed using DeepSeek implementations". It does not define that phrase, so tools built on DeepSeek's weights are a grey area. Contractors are reached through a contract clause. Spy agencies have their own DeepSeek ban, and some bodies, such as Texas and NASA, barred it from their devices in early 2025. None of this covers ordinary companies or the public.
- **Source:** U.S. Orders DeepSeek Removed From Federal Civilian Systems, https://thehackernews.com/2026/10/us-orders-deepseek-removed-from-federal.html, read; for the defence law (Public Law 119-60, section 1532), https://digitalpolicyalert.org/change/20660-prohibition-on-use-of-deepseek-and-related-artificial-intelligence-in-national-defense-authorization-act-for-fiscal-year-2026-public-law-119-60sb-1071, summary read.
- **Kind:** reported, from official texts we did not open.
- **Current?** A version of the next defence bill, introduced in the House on 8 December, would widen the ban for spy agencies from DeepSeek to products of any Chinese firm on certain US blacklists (section 6606, https://www.govinfo.gov/content/pkg/BILLS-119hr11244ih/html/BILLS-119hr11244ih.htm). Whether it passed was not confirmed.
- **Find on page:** "It does not restrict companies or the public"

#### G4. A House report in November urged barring Chinese models from federal agencies and funding American open ones
- **Track:** status: current | by: House Select Committee on China, reported by GovInfoSecurity | from: outside | published: 2026-11-20 | checked: 2026-12-28 | shelf: 120d | about: us-policy, open-weights, chinese-labs, government, distillation
- **What it says:** The report's answer to Chinese open models is partly to compete: a national effort to build American open-weight models. It also wants federal agencies barred from using Chinese ones, regular testing of them, and sanctions on firms that copy US models. The coding company Cursor, which had built on a Kimi model, was reported to be dropping Chinese models.
- **Source:** House Lawmakers Push US AI Models to Counter China, https://www.govinfosecurity.com/house-lawmakers-push-us-ai-models-to-counter-china-a-33482. Read. The report itself was not opened.
- **Kind:** reported. Recommendations, with no legal force.
- **Current?** The TRACE Act (G5) followed in December from two members of the House, one the committee's chairman.
- **Find on page:** "prohibit federal agencies from using Chinese models"

#### G5. The TRACE Act would make download sites identify who uploads and downloads covered foreign models
- **Track:** status: current | by: Reps. Josh Gottheimer and John Moolenaar | from: outside | published: 2026-12-09 | checked: 2026-12-28 | shelf: 30d | about: open-weights, us-policy, regulation, law, chinese-labs, china
- **What it says:** Sites such as Hugging Face would have to record a downloader's name, country, affiliation, and verified email and phone, and an uploader's government ID, or registration papers for an organization. It covers models made by a "foreign entity of concern" (a legal term for firms tied to China, Russia, Iran or North Korea), or derived from such a model, if they exceed a size the Commerce Department sets, are named by it, or are declared for uses such as hacking. So an American model tuned from a large Qwen model could count, while a purely American one would not. Related agents and tools are covered as well. Fines reach $50,000 per violation for sites and $10,000 for users who lie. Nothing would need approval before release.
- **Source:** H.R. 11301, https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm. Read in full.
- **Kind:** documented. The bill as introduced. The Qwen example is ours.
- **Current?** In committee. Brand and Lambert think it very unlikely to pass under this administration.
- **Find on page:** "a government ID"; "derived from a foundation model developed or provided by a foreign entity of concern"

#### G6. The SAFE AI Act draft would require testing before the largest developers release weights, assuming safeguards will be stripped
- **Track:** status: current | by: Reps. Sara Jacobs, Celeste Maloy, Don Beyer | from: outside | published: 2026-12-02 | checked: 2026-12-28 | shelf: 30d | about: open-weights, us-policy, regulation, law, evals
- **What it says:** Before releasing weights, a covered developer would have to test what the model can do after someone removes its safeguards or retrains it, and set limits beyond which it will not release. It would have to give notice first, 30 days until regulators set another period. The government could extend that by 15 days for any model and by 15 more when weights are to be released, but the review is not an approval. If it has found safety problems, the weights must wait until a fix is accepted. Limits must rest on the model's dangerous abilities, not on openness itself. It applies to developers with a model of at least 10^26 training operations and $100 million a year in training costs. The liability part worries open-model makers most (`US AI law, courts and liability.md`, E2).
- **Source:** Discussion draft, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf, sections 4, 202(g), 205, 301 and 703 on weights read, not the whole bill. Readings: https://thezvi.substack.com/p/ai-199-lighting-a-fire and https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek.
- **Kind:** documented. A draft open for comment.
- **Current?** Not introduced as a bill when checked. Lambert and Brand call it a much more direct attack on open models than TRACE. Another bill, the Frontier Model Visibility Act, says it does not authorize regulating open-weight models, according to Mowshowitz.
- **Find on page:** "RELEASE OF MODEL WEIGHTS PENDING REMEDIATION"; "including the removal or circumvention of mitigations"

## Not covered

- **Texts we did not read:** Mistral's licence files, the House report, the Homeland Security order itself, the Frontier Model Visibility Act, and the paywalled halves of several Interconnects posts.
- **Unsettled facts:** Nemotron 4's licence and data terms; whether the Nvidia and Hugging Face deal has closed; the final 2027 defence law; whether MiniMax M4's weights will ship.
- **Thin evidence:** no study was found that counts attacks by whether the model was open or closed, or that measures how much open models help defenders. Durable safeguards have not been tested at the size of today's leading models.
- **Not looked at:** open image, video, speech and robot models; other governments' public models beyond a mention in the Hugging Face report; IBM, Microsoft, Cohere and Reflection AI's models in any detail.
