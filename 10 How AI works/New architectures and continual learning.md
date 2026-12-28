# New architectures and continual learning

What may extend or replace the standard transformer (the design behind today's language models), and whether a model can keep learning after it is released. It covers mixture of experts, cheaper kinds of attention, looped transformers, diffusion language models, single models for several media, memory built into the network, and continual learning. How a standard transformer works, and what long inputs cost, is in "Transformers, tokens and context windows". Memory files, notes and "dreaming" for agents are in "Agent harnesses and long-running agents". Monitoring a model's written reasoning is in "AI control, monitoring and containment". World models have their own file.

## In short

As of 2026-12-28.

- **The transformer has been modified, not replaced.** Anthropic's research institute wrote in June 2026 that all current frontier models still use it (I6). A public bet on whether transformer-like models will still lead most language benchmarks is settled on 1 January 2027, and its page still says yes (I7).
- **One change is already standard: mixture of experts.** The model is split into many parts and each token uses only a few, so a model can hold far more than it computes with. DeepSeek-V3 uses 37 billion of its 671 billion parameters per token (A1, A2). When you read a model's size, ask for both numbers: the active count drives computing cost, the total drives the memory needed.
- **Cheaper attention is now normal in open models.** In one expert's catalogue, no open model from the second half of 2026 uses full attention in every layer (B8). Designs with a small fixed memory save the most but are worse at exact recall, by proof and by test (B2, B3). That is why most keep some full or sparse attention. If your task needs exact details from long documents, test that directly, because ordinary scores can hide the loss (B4, B7).
- **Looping is the newest change to reach real products.** A looped transformer runs some layers more than once per token. It adds reasoning depth without adding weights. But each pass costs as much computing as separate layers would, and no extra facts are stored (C1, C2). Two teams, testing their own designs, estimate from fitted curves that it reaches the same prediction error with less training compute: 7% to 18% less in one, and over a third less in the other (C3). Z.ai and Thinking Machines have released looped models (C4). OpenAI's GPT-6 Astra is widely reported to loop, but OpenAI has not plainly confirmed it (C5).
- **Whether looping makes models harder to oversee is contested.** Redwood Research expects it to. OpenAI's chief scientist blamed other causes in September. His company's own November study then found that some designs, which it did not name, do raise silent ability on multi-step tasks, though general model quality explained most of it (C8, C9). The one direct test of looping found, by a company that makes a looped model, saw more silent reasoning and shorter written reasoning but no clear loss of oversight in a small model (C7). Anthropic's unreleased Model 7 jumped well above trend at reasoning without writing, and Anthropic's report does not mention design as a reason (C6).
- **Diffusion language models are fast, with a quality cost.** They fill in a block of text over several passes instead of writing word by word. Google's is up to 4 times faster on one chip, but it trails its ordinary twin on most tests: by 5 points on a broad knowledge test and 19 on a maths contest (D2). One engineer's test found Inception's Mercury 3 faster than the big labs' fast models and level with them on coding when their reasoning was off, but behind when it was on. An ordinary model on special chips was faster still (D3). Consider them where waiting time matters more than the best answer, and test first.
- **No major lab was found shipping a model that rewrites its weights for each user or job.** What ships is notes kept outside the model (H1). The nearest exception is Cursor, which said in March 2026 that it retrained one shared coding model on user reactions, as often as every five hours (H2).
- **Writing new facts into a finished model is still unreliable.** Old skills can be overwritten, and training on unfamiliar facts raised made-up answers in 2024 tests (G1, G3). In a 2026 test on small models, questions about facts written into the weights were answered correctly only 1% to 46% of the time after twenty later updates, depending on how the facts were taught. Putting a forgotten fact back in the prompt mostly worked (G4). So put changing facts in the prompt or a searchable store. New training methods reduce the damage, mostly on their authors' own evidence (G5).
- **Notes and history help, but not automatically.** In one benchmark, run on spring 2026 models, the best system captured about a quarter of the possible gain from experience, and with the same model a memory product only tied plain history (H3). Anthropic says its newer models write much better notes on one of its tasks (H4). Out-of-date information left in the context hurt every frontier model in another study, which used simple games, so clear it out (H7).
- **Experts disagree on how much this matters.** Dario Amodei says learning on the job may not be a barrier, and in February 2026 gave it a good chance of being solved within one to two years. Andrej Karpathy, in 2025 before he joined Anthropic, called it one of the gaps that would together take about a decade to close (I1, I2).

## Where sources disagree

**Do cheaper kinds of attention lose something that matters?** Moonshot AI says its mix of linear and full attention beat full attention in a matched test (B6). MiniMax says its own mix looked equal on leaderboards but was clearly worse at multi-step reasoning when scaled up. It later closed the gap on its own stand-in test, but did not trust that to hold at larger sizes (B7). They used different methods and sizes. A 2026 proof says mixes cannot do one kind of multi-step task that full attention can, but does not show how often real work needs it (B5). MiniMax has since moved to sparse attention, which is a different trade. An outside, same-data comparison at the largest sizes would settle it. None was found.

**Does looping make a model's thinking harder to oversee?** Lukas Finnveden and colleagues at Redwood Research say designs that allow more thinking between written words will weaken oversight, with looping the mildest case (C8). OpenAI's Jakub Pachocki said in September that the decline has causes that do not depend on the design, and Sebastian Raschka doubts looping is a main cause. A November study from OpenAI, with Pachocki among its authors, falls in between: model quality explained most of the growth in silent ability, but some unnamed designs added more on multi-step tasks (C9). Thinking Machines found more silent ability but no clear loss of oversight, in a small model (C7). The test that is missing: a large model trained with and without loops, openly described, then checked by outsiders.

**Is learning on the job needed at all?** Amodei says perhaps not, because long contexts and general training may cover it (I1). Karpathy and Ilya Sutskever treat it as a central gap (I2). Agents that match an experienced employee after months in one role, with frozen weights, would favour Amodei.

**Should the learning go in the weights or outside them?** Pachocki expects learning in context to keep improving (I3). Parth Asawa expects weight updates to win in the end (I4). A group of continual-learning researchers wants both (I5). The evidence is split too. Training one small model to copy a stronger one did better than notes on unseen puzzles (H6), while facts in the prompt beat facts in the weights in another small-model study (G4). One tested skills and the other tested facts, so both can be true.

**Do memory notes beat plain history?** Mostly not in Continual Learning Bench with spring 2026 models, though the error ranges are wide and one memory product tied (H3). Anthropic reports a noticeable gain from notes, but compares with no memory at all, on one task and with newer models (H4). These are different questions. Rerunning the whole benchmark on current models, with both setups, would answer it.

## Findings

### A. Mixture of experts: a bigger model at the same running cost

#### A1. Mixture of experts lets a model grow without each token costing more, because each token uses only a few parts
- **Track:** status: current | by: Google (William Fedus, Barret Zoph, Noam Shazeer) | from: expert | published: 2021-01-11 | checked: 2026-12-28 | shelf: never | about: mixture-of-experts, architectures
- **What it says:** Parameters are the numbers a model learns. In a mixture of experts (MoE), some layers are split into many small networks called experts, and a trained router sends each token (a word or piece of one) to one or a few of them. The model stores more while computing about the same per token. The Switch Transformer cut this to one expert per token. It trained up to 7 times faster than ordinary T5 models given the same computing resources, and reached a trillion parameters. Shazeer and others had shown the idea at large scale in 2017.
- **Source:** Switch Transformers, https://arxiv.org/abs/2101.03961; the 2017 paper, https://arxiv.org/abs/1701.06538. Abstracts only.
- **Kind:** measured. Google researchers on their own models.
- **Current?** The mechanism is standard today (A2). The speed-up figures belong to 2021.
- **Find on page:** "7x increases in pre-training speed" ; "greater than 1000x improvements in model capacity"

#### A2. DeepSeek-V3 holds 671 billion parameters but uses 37 billion per token, and the largest open models now work this way
- **Track:** status: current | by: DeepSeek; Sebastian Raschka | from: expert | published: 2024-12-27 | checked: 2026-12-28 | shelf: 365d | about: mixture-of-experts, architectures, deepseek, open-weights
- **What it says:** Only about 5.5% of the model works on any one token. DeepSeek put the final training run at $5.576 million, at an assumed $2 per chip-hour. It says this leaves out earlier research and test runs, so it is not the cost of creating the model. The five largest open models Raschka listed in December 2026 all follow the pattern: Kimi K3, for example, has 2.8 trillion parameters and 104 billion active.
- **Source:** DeepSeek-V3 Technical Report, https://arxiv.org/html/2412.19437, abstract and cost section. Raschka's December roundup, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4, Amazon Ergo note.
- **Kind:** documented. A developer on its own model, and one expert's list.
- **Current?** The pattern holds. The model itself has been succeeded. Google also says Gemini 4 is a mixture of experts ("Google and Google DeepMind", C2).
- **Find on page:** "excluding the costs associated with prior research" ; "2.8T total, 104B active"

### B. Cheaper attention: state space, linear, sparse and hybrid models

#### B1. Mamba reads text while carrying a fixed-size memory, so its cost grows only in step with length
- **Track:** status: partly | by: Albert Gu and Tri Dao | from: expert | published: 2023-12-01 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context | see: B2, B3
- **What it says:** Attention, the core of a transformer, compares each token with all earlier ones, so its cost climbs steeply with length. A state space model instead carries a running summary of fixed size. Mamba's advance was to let each token decide what to keep and what to drop. The authors reported 5 times the generating speed of transformers. Their 3-billion-parameter model beat transformers of its own size and matched ones twice as large.
- **Source:** Mamba: Linear-Time Sequence Modeling with Selective State Spaces, https://arxiv.org/abs/2312.00752. Abstract only.
- **Kind:** measured. The inventors on their own design, at small scale.
- **Current?** Used today mostly inside mixes that keep some attention, because on its own it is weak at exact recall (B2, B3).
- **Find on page:** "matches Transformers twice its size"

#### B2. A model with a fixed-size memory is limited in how much it can copy exactly, by proof and by test
- **Track:** status: current | by: Samy Jelassi, David Brandfonbrener and others | from: expert | published: 2024-02-01 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context
- **What it says:** The authors prove that a small two-layer transformer can copy extremely long strings, while any model with a fixed-size memory is limited by that size. In tests, finished transformer models were far better than state space models at copying and looking things up in their input.
- **Source:** Repeat After Me: Transformers are Better than State Space Models at Copying, https://arxiv.org/abs/2402.01032. Abstract only.
- **Kind:** measured, with a proof.
- **Current?** The limit comes from the design, and later work reports the same gap (B3, B6, F3).
- **Find on page:** "fundamentally limited by their fixed-size latent state"

#### B3. In a matched test at 8 billion parameters, adding four attention layers to Mamba-2 beat a pure transformer on standard tasks
- **Track:** status: partly | by: NVIDIA | from: expert | published: 2024-06-12 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context, nvidia | see: B7
- **What it says:** All models learned from the same data. The pure state space models matched or beat the transformer on many tasks but trailed at looking up a phone number in a long list and at long-context reasoning. They also trailed at learning from examples in the prompt, by nearly 15 points on one test, a gap that shrank with more training. A mix with 24 Mamba-2 layers and 4 attention layers beat the transformer on all 12 standard tasks, by 2.65 points on average. On long documents the two were close: versions extended to longer inputs fell about one point behind the transformer on nine common tests, mainly on questions that span several documents. The mix's speed gain, up to 8 times, was predicted and not measured.
- **Source:** An Empirical Study of Mamba-based Language Models, https://arxiv.org/html/2406.07887, introduction, results and long-context sections.
- **Kind:** measured. NVIDIA, which ships such mixes.
- **Current?** The lesson, mix rather than replace, matches what developers shipped later (B8). The figures are for small 2024 models.
- **Find on page:** "2.65 points on average" ; "24 Mamba-2 layers, 4 self-attention layers"

#### B4. Ordinary language scores stay flat as full attention is removed, while recall gets worse
- **Track:** status: current | by: Dustin Wang, Rui-Jie Zhu, Jason Eshraghian and others | from: expert | published: 2025-07-08 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context, evals
- **What it says:** The team trained 72 small models with six kinds of linear attention (a cheaper form with fixed-size memory) mixed with full attention in five proportions. General language scores barely moved with the mix. Recall improved clearly as full attention was added, most of all below three linear layers for each full one. The linear type that was best alone was not always best in a mix. They recommend between 3 and 6 linear layers per full layer.
- **Source:** A Systematic Analysis of Hybrid Linear Attention, https://arxiv.org/abs/2507.06457. Abstract only.
- **Kind:** measured. Models of 0.34 and 1.3 billion parameters.
- **Current?** Small scale. It shows why a mixed design has to be judged on recall, not only on average scores.
- **Find on page:** "recall significantly improves with increased full attention layers"

#### B5. A proof shows mixes of linear and full attention cannot do one multi-step task that slightly deeper full attention can
- **Track:** status: current | by: Xiaowei Ye, Pinyan Lu and others | from: expert | published: 2026-02-02 | checked: 2026-12-28 | shelf: 365d | about: architectures, reasoning, long-context
- **What it says:** The task is to follow a chain of steps without writing any of them down. A network with a given number of full-attention layers can do it. A mix with two fewer full layers cannot, even with a huge number of added linear layers. The result covers Mamba and its relatives.
- **Source:** A Provable Expressiveness Hierarchy in Hybrid Linear-Full Attention, https://arxiv.org/abs/2602.01763. Abstract only.
- **Kind:** documented. A mathematical proof about a narrow, artificial task.
- **Current?** The proof stands on its own terms. It does not say how often real work needs this, or what happens when the model may write its steps out. A similar proof about sparse attention is in "Transformers, tokens and context windows", D7.
- **Find on page:** "first provable separation between hybrid attention and standard full attention"

#### B6. Moonshot AI reported that three linear layers for every full one beat full attention, in its own matched test
- **Track:** status: disputed | by: Moonshot AI | from: expert | published: 2025-10-30 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context, moonshot | see: B7
- **What it says:** Kimi Linear (48 billion parameters, 3 billion active) and a full-attention twin were trained on the same 1.4 trillion tokens. Kimi Linear scored 51.0 against 47.2 on a knowledge test and 84.3 against 81.3 on a long-context test. It stores up to 75% less working memory. The headline of about 6 times faster writing at 1 million tokens is called theoretical in one section, which gives 2.3 times for decoding time alone. The paper says linear attention still trails at exact copying.
- **Source:** Kimi Linear: An Expressive, Efficient Attention Architecture, https://arxiv.org/html/2510.26692, results, section 6.3 and related work.
- **Kind:** measured. A company on its own design, at one fairly small size. It lost to full attention on three of the eight long-context tests, though it led on average.
- **Current?** Disputed by MiniMax's experience at larger scale (B7).
- **Find on page:** "linear attention still lags full attention on exact copying" ; "theoretical decoding speedup"

#### B7. MiniMax found its cheaper attention looked fine on leaderboards but reasoned worse at larger scale, and later moved to a different kind
- **Track:** status: disputed | by: MiniMax | from: expert | published: 2025-10-30 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context, evals, minimax-m2 | see: B6
- **What it says:** Explaining why its M2 model used full attention, MiniMax wrote that an earlier mix with linear attention had matched full attention in small tests. At larger scale it had clear deficits in multi-step reasoning. MiniMax then built a stand-in test for that weakness and improved the mix until it seemed to match, but said it did not know whether this would hold at still larger sizes. The company also cited immature software and sensitivity to rounding. In June 2026 it reported a sparse design, which picks blocks of earlier text to look at. On a 109-billion-parameter model it performed on par with a standard form of attention, with 28.4 times less attention computing at 1 million tokens.
- **Source:** Why Did MiniMax M2 End Up as a Full Attention Model?, https://huggingface.co/blog/MiniMax-AI/why-did-m2-end-up-as-a-full-attention-model. Read in full. MiniMax Sparse Attention, https://arxiv.org/abs/2606.13392. Abstract only.
- **Kind:** measured. A company on its own models. The first post gives no figures.
- **Current?** The warning about tests that hide a weakness stands. The choice of full attention does not: sparse attention is in every layer of its M4 ("Transformers, tokens and context windows", D6).
- **Find on page:** "clear deficits in complex, multi-hop reasoning tasks" ; "28.4x at 1M context"

#### B8. In one expert's catalogue, no open model from the second half of 2026 uses full attention in every layer
- **Track:** status: current | by: Sebastian Raschka | from: expert | published: 2026-11-10 | checked: 2026-12-28 | shelf: 120d | about: architectures, long-context, open-weights, nvidia
- **What it says:** About half the models mix some full-attention layers with cheaper kinds. The other half have no full-attention layers. In 2025 many still used it everywhere. The aim is cheaper long inputs. Raschka notes that fixed-size memory makes exact retrieval harder, so those layers are usually mixed with attention. Such mixes now exist at large scale: NVIDIA's Nemotron 3 Ultra combines Mamba, attention and experts at 550 billion parameters. NVIDIA reports up to about 6 times the output of leading public models at equal accuracy, a best case that also reflects other techniques.
- **Source:** From Full to Hybrid Attention in LLMs, https://sebastianraschka.com/blog/2026/full-to-hybrid-attention.html. Read in full. Nemotron 3 Ultra technical report, https://arxiv.org/abs/2606.15007. Abstract only.
- **Kind:** reported (one expert's sorting of the models he collects) and measured (a chip seller on its own model).
- **Current?** Newest count found. It says nothing about Claude, GPT or Gemini. More detail in "Transformers, tokens and context windows", D5.
- **Find on page:** "there are also no full attention models anymore" ; "Mixture-of-Experts Hybrid Mamba-Attention language model"

### C. Looped transformers: running the same layers again

#### C1. A looped transformer runs the same layers more than once, which saves stored weights but not computing or working memory
- **Track:** status: current | by: Sebastian Raschka | from: expert | published: 2026-09-09 | checked: 2026-12-28 | shelf: 365d | about: architectures, inference
- **What it says:** Nanbeige4.2-3B passes each token through its 22 layers twice, giving 44 steps from 22 layers of weights. Computing is about the same as for 44 separate layers, and each pass needs its own stored notes on earlier text. In Raschka's later timing of another model on a desktop machine, each extra pass added about 6 thousandths of a second per token, and three passes ran at 37.8 tokens a second against 68.0 for one. The idea goes back to the Universal Transformer of 2018. It is also called recurrent depth.
- **Source:** GPT-6 Astra, Looped Transformers, and Hidden Reasoning, https://magazine.sebastianraschka.com/p/gpt-6-astra-looped-transformers-and, section 2. Timing: https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4, 11 December note.
- **Kind:** documented (the design) and measured (one person's timing).
- **Current?** A description of the mechanism.
- **Find on page:** "there are no KV cache-related savings either" ; "37.8 tokens/s (26.4 ms/token)"

#### C2. Looping helps with working things out, not with knowing things
- **Track:** status: current | by: Nikunj Saunshi and others; Thinking Machines Lab | from: expert | published: 2025-02-24 | checked: 2026-12-28 | shelf: 365d | about: architectures, reasoning
- **What it says:** On made-up reasoning problems, a small stack of layers looped several times nearly matched a model with that many separate layers. In a language-model test at equal computing, 12 layers run twice solved 34.3% of maths word problems against 29.3% for 24 separate layers, but did worse at recalling facts. In November 2026 Thinking Machines saw the same split: more passes helped multi-step and long-context tasks and left fact recall nearly unchanged.
- **Source:** Reasoning with Latent Thoughts, https://arxiv.org/abs/2502.17416. Abstract only; the figures are as given in Raschka's roundup, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4. Introducing Inkling 2 Mini, https://thinkingmachines.ai/news/inkling-2-mini/.
- **Kind:** measured. Small models; the second source is a company on its own model.
- **Current?** Two separate teams agree. For facts, a looped model still needs size or search.
- **Find on page:** "require a large depth but not necessarily many parameters" ; "nearly invariant to loop passes" ; "34.3% vs. 29.3%"

#### C3. In developers' own tests, looping reached the same prediction error with less training compute, but the saving varies widely
- **Track:** status: current | by: SMELT authors; Thinking Machines Lab | from: expert | published: 2026-09-01 | checked: 2026-12-28 | shelf: 365d | about: architectures, mixture-of-experts, scaling
- **What it says:** Many earlier comparisons gave looped models extra computing. SMELT looped the middle half of the layers twice while matching computing per token, parameters and working memory. Across four sizes up to 54 billion parameters, it needed 6.8% to 18% less training compute for the same prediction error. Thinking Machines looped its middle layers three times and estimates an ordinary model would need over 1.5 times the training compute to reach the same prediction error. Loopie's authors also report beating same-compute models.
- **Source:** SMELT, https://arxiv.org/abs/2609.01343, abstract. Introducing Inkling 2 Mini, https://thinkingmachines.ai/news/inkling-2-mini/, "Looping design". Loopie, https://arxiv.org/abs/2607.16051, abstract.
- **Kind:** measured. Developers on their own designs. The savings are read off fitted curves, and the three setups differ, so the figures cannot be ranked.
- **Current?** Recent. No independent repeat was found.
- **Find on page:** "saving 6.8--18.0\% of training FLOPs" ; "over 50% more compute-efficient" ; "substantially outperforms vanilla Transformer baselines"

#### C4. Looped models are now in public release, from laptop size to a Chinese lab's flagship
- **Track:** status: current | by: Thinking Machines Lab; Z.ai; Artificial Analysis | from: expert | published: 2026-11-20 | checked: 2026-12-28 | shelf: 120d | about: architectures, open-weights, startups, zhipu, glm-5.4
- **What it says:** Inkling 2 Mini has 26.4 billion parameters and runs 12 of its 24 layers three times. Artificial Analysis, an outside tester, scored it level with Qwen3.8 27B. It wrote about 38% more tokens to get there but used roughly 2.8 times less computing by the tester's rough measure. Z.ai's GLM-5.4, released in December, is its first looped flagship. Z.ai compares it to models of 2 to 3 trillion parameters.
- **Source:** Artificial Analysis on Inkling 2 Mini, https://artificialanalysis.ai/articles/inkling-2-mini. GLM-5.4 model card, https://huggingface.co/zai-org/GLM-5.4.
- **Kind:** measured (the outside index) and documented (Z.ai's claim about itself).
- **Current?** Two of several released in 2026. An outside reviewer called GLM-5.4 underwhelming ("Chinese AI labs", A5), so looping is no guarantee of quality.
- **Find on page:** "2.8x less compute" ; "first flagship model built on the Loop Transformer"

#### C5. OpenAI's GPT-6 Astra is widely reported to loop its layers, but no major closed lab was found confirming that it does this
- **Track:** status: current | by: The Information, via TechCrunch; Understanding AI | from: outside | published: 2026-09-02 | checked: 2026-12-28 | shelf: 120d | about: architectures, openai, gpt-6-astra, gemini-4-argon, google
- **What it says:** The Information reported that Astra uses recurrent depth in a limited way, and that Anthropic and Google DeepMind were discussing the technique. OpenAI's chief scientist called the reporting confused without denying it. He said the depth of computing in its models is within a factor of two of GPT-4's. Understanding AI later treated Astra's looping as fact, and called a similar report about Google's Gemini 4 Argon unconfirmed. It says outsiders do not know whether Anthropic's models loop.
- **Source:** TechCrunch, https://techcrunch.com/2026/09/02/openais-new-reasoning-technique-alarms-ai-safety-experts/. Read in full. OpenAI's ironic credibility problem, https://www.understandingai.org/p/openais-ironic-credibility-problem, "Looping layers". Pachocki's post is quoted in full in Raschka's article (C9). The original report was not opened.
- **Kind:** reported. Unnamed sources, relayed.
- **Current?** Say "reported", not "known". A search on 28 December found no plain confirmation from any of the three labs.
- **Find on page:** "also called “opaque recurrence,”" ; "outsiders don’t know if its models are recurrent"

#### C6. Anthropic's unreleased Model 7 jumped well above trend at solving problems without writing its reasoning, and the report does not say why
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-10 | checked: 2026-12-28 | shelf: 120d | about: reasoning, monitoring, architectures, opus-4.6, mythos-5.2
- **What it says:** On Anthropic's own set of reasoning puzzles, answered with no written steps, Model 7's lead over Claude Opus 4.6 was about three times Claude Mythos 5.2's lead over Opus 4.6. On maths and science it solved half of the problems that take Claude Sonnet 5.5 about 14,000 tokens of reasoning, with large error bars. The report says nothing about whether the model's design is the cause. Zvi Mowshowitz, a commentator, asked whether Anthropic is looping and said he had seen no denial. Raschka said he could not tell from the report.
- **Source:** Alignment Risk Update: December 2026, https://www.anthropic.com/dec-2026-alignment-risk-update, section 5.1.2 read; the rest searched for any mention of design or looping, with none found. Zvi Mowshowitz, https://thezvi.substack.com/p/risk-rises-for-anthropics-model-7. Raschka's roundup (C1), 11 December note.
- **Kind:** measured. Anthropic on its own model and tests. The looping idea is speculation.
- **Current?** Newest statement found. What it means for safety is in "AI control, monitoring and containment".
- **Find on page:** "around three times as large as the difference between Claude" ; "I have not heard a denial"

#### C7. In the one direct test of looping found, more loops meant more silent reasoning and shorter written reasoning, but no clear loss of oversight
- **Track:** status: current | by: Thinking Machines Lab | from: expert | published: 2026-11-20 | checked: 2026-12-28 | shelf: 120d | about: architectures, monitoring, reasoning, control | see: C8, C9
- **What it says:** The company trained a research model whose number of passes can be changed. Going from one pass to three raised the length of task it could do silently from 16 to 37 seconds of human work, then the gain levelled off. On science questions its written reasoning at five passes was less than half as long as at one, and just as readable by simple measures such as sentence length. In a hidden-sabotage test, a strong monitor caught nearly everything. A weaker one that saw only the model's actions missed between 1% (one pass) and 5% (five passes) of attempts. The authors see no clear trend, since the numbers go up and down in between. When it could also read the reasoning, it missed under 1%. Both models, including the research one, are free to download for outside study.
- **Source:** Introducing Inkling 2 Mini, https://thinkingmachines.ai/news/inkling-2-mini/, "Monitorability of looped transformers". Section read in full.
- **Kind:** measured. The maker of a looped model on its own small model. It calls the analysis preliminary.
- **Current?** The authors warn that a model given its final training at more passes might compress its reasoning more. Nothing here shows what happens in a frontier model.
- **Find on page:** "we do not see a meaningful reduction in the monitorability" ; "from 16 seconds at one pass to 37 seconds"

#### C8. Redwood Research argues that designs allowing long silent reasoning would undermine the best oversight tool available
- **Track:** status: disputed | by: Redwood Research (Lukas Finnveden, Alexa Pan, Alek Westover and others) | from: expert | published: 2026-09-23 | checked: 2026-12-28 | shelf: 120d | about: architectures, monitoring, control, reasoning | see: C7, C9
- **What it says:** Reading a model's written reasoning helps because models need to write to solve hard problems. A design that lets them think much longer without writing removes that need. The authors rank looping as less worrying than designs that replace the text or add a hidden channel beside it, but still likely to weaken oversight. They say looping might deepen silent thinking 10 times, against about 1.2 times a year from ordinary growth. Microsoft's draft code for its own models rules out reasoning in forms people cannot read.
- **Source:** Latent reasoning architectures would likely undermine CoT, our strongest oversight tool, https://blog.redwoodresearch.org/p/latent-reasoning-architectures-would. Sections on architectures and the questions at the end read. Humanist AI Code of Conduct, https://microsoft.ai/code-of-conduct/, a draft dated 14 September 2026.
- **Kind:** opinion. Safety researchers' argument, partly a forecast.
- **Current?** Disputed for looping (C7, C9). Microsoft's code is still a draft and not yet used in training.
- **Find on page:** "it still seems likely to degrade monitorability" ; "They do not communicate in neuralese"

#### C9. OpenAI says Astra's reasoning is harder to monitor and blamed causes other than design, but its later study found design plays some part
- **Track:** status: disputed | by: OpenAI (Jakub Pachocki); Sebastian Raschka | from: expert | published: 2026-09 | checked: 2026-12-28 | shelf: 120d | about: architectures, monitoring, openai, gpt-6-astra | see: C7, C8
- **What it says:** OpenAI's safety report on Astra shows a substantial drop in how much its written reasoning reveals, and many more tasks done with none. It says it is quite confident that one part, the model's greater control over what it writes, is not especially due to design changes. In September Pachocki made the broader claim that the decline has causes that do not depend on design. In November OpenAI, with Pachocki as a co-author, compared three series of models with different unnamed designs. How good the basic model was explained silent ability on most tests, but one design did clearly better than that predicts on planning and step-by-step calculation. Raschka thinks Astra probably loops, but doubts that is a main cause, since shorter reasoning alone could explain it.
- **Source:** GPT-6 Astra System Card, https://deploymentsafety.openai.com/gpt-6-astra, section 9. Pachocki's post as quoted by Raschka, https://magazine.sebastianraschka.com/p/gpt-6-astra-looped-transformers-and, sections 4 and 5. What affects chain-of-thought monitorability across the model lifecycle?, 10 November 2026, https://alignment.openai.com/cot-monitorability-model-lifecycle, summary and architecture section.
- **Kind:** measured (the drop and the November comparison, by OpenAI on its own models) and opinion (the cause). Pachocki speaks for the company under criticism.
- **Current?** Open. The November study measures silent ability, a stand-in for how hard a model is to monitor. It does not say which design Astra uses or whether any of the three loops. More in "AI control, monitoring and containment", E5 and E6.
- **Find on page:** "not contingent on architecture changes" ; "shows a substantial decrease in chain-of-thought monitorability" ; "architecture choice can have an impact beyond perplexity"

#### C10. A tiny "brain-inspired" puzzle solver owed its scores to repeated refinement and its training setup, not to its brain-like design
- **Track:** status: current | by: ARC Prize Foundation | from: expert | published: 2025-08-15 | checked: 2026-12-28 | shelf: 365d | about: architectures, reasoning, benchmarks
- **What it says:** The Hierarchical Reasoning Model, with 27 million parameters, drew wide attention for its puzzle scores. The authors claimed 41% on ARC-AGI-1's public puzzles; ARC Prize measured 32% on its hidden set. It then swapped the special design for a plain transformer of the same size and came within about 5 points. Letting the model revise its answer once, instead of not at all, added 13 points, mostly through better training and not through the extra pass at answer time. Training on varied copies of each puzzle was also critical. A later 7-million-parameter model with a simpler loop reports 45% on ARC-AGI-1. These are trained for puzzles and cannot chat or write.
- **Source:** The Hidden Drivers of HRM's Performance on ARC-AGI, https://arcprize.org/blog/hrm-analysis. Read in full. Less is More: Recursive Reasoning with Tiny Networks, https://arxiv.org/abs/2510.04871. Abstract only.
- **Kind:** measured. ARC Prize runs the benchmark and is independent of the model's authors. The 45% is the second author's own figure, so do not compare it with the 32%.
- **Current?** A useful caution: ask for the plain version with the same training before crediting a new design.
- **Find on page:** "had minimal performance impact" ; "45% test-accuracy on ARC-AGI-1"

### D. Diffusion language models: writing a block at a time

#### D1. A diffusion language model starts from a blanked-out answer and fills it in over several passes, and one matched ordinary models at small size
- **Track:** status: partly | by: LLaDA authors (Shen Nie and others) | from: expert | published: 2025-02-14 | checked: 2026-12-28 | shelf: 365d | about: diffusion, architectures | see: D2
- **What it says:** Ordinary models write left to right, one token at a time. LLaDA, with 8 billion parameters, begins with every position hidden and reveals them over several rounds, looking both ways. It performed about as well as the authors' own ordinary models and was competitive with LLaMA3 8B. It also handled tasks in reverse order better. In this version the answer length is set in advance, and the usual speed-up of storing notes on earlier text does not work.
- **Source:** Large Language Diffusion Models, https://arxiv.org/html/2502.09992, method and limitations.
- **Kind:** measured. The authors on their own model.
- **Current?** It showed the approach works. Later systems write in blocks, which restores the stored notes, but Google's still trails its ordinary twin on quality (D2).
- **Find on page:** "LLaDA is incompatible with KV caching"

#### D2. Google's open diffusion model is up to four times faster on one chip but clearly weaker than its ordinary twin
- **Track:** status: current | by: Google DeepMind | from: expert | published: 2026-06-10 | checked: 2026-12-28 | shelf: 120d | about: diffusion, inference, google, gemma-4, open-weights
- **What it says:** DiffusionGemma was made by retraining Gemma 4 to refine blocks of 256 tokens at once. It writes over 1,000 tokens a second on one H100 chip. Against Gemma 4 it scores 69.1% to 88.3% on AIME 2026 maths, 73.2% to 82.3% on graduate science questions and 77.6% to 82.6% on a broad knowledge test. It is ahead on one very hard exam without tools, 11.0% to 8.7%. Google recommends standard Gemma 4 where quality matters most. It also says the speed gain fades, and serving can cost more, when a server handles many users at once. A separate 2025 study found the same for batches.
- **Source:** DiffusionGemma, https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/. Read in full. Model card, https://ai.google.dev/gemma/docs/diffusiongemma/model_card. Report, https://arxiv.org/abs/2608.00146, and the 2025 study, https://arxiv.org/abs/2510.04146, abstracts.
- **Kind:** measured. Google on its own experimental model.
- **Current?** The clearest like-for-like comparison found. It suits one person at one machine more than a busy service.
- **Find on page:** "overall output quality is lower than standard Gemma 4" ; "AIME 2026 no tools" ; "ARMs exhibit superior throughput"

#### D3. Mercury 3 is a fast commercial diffusion model, but an outside test found an ordinary model on special chips faster still
- **Track:** status: current | by: Inception, reported by The Decoder; Bruce Li (HackerNoon) | from: outside | published: 2026-10-21 | checked: 2026-12-28 | shelf: 30d | about: diffusion, inference, startups, haiku-5.5, gpt-6-luna
- **What it says:** Inception reports 1,068 tokens a second, against about 240 for Claude Haiku 5.5 and 130 for GPT-6 Luna, and wins on 8 of its 12 tests. An engineer then ran about 48,000 calls. On coding problems Mercury 3 passed 86.0% in 0.83 seconds, level with Haiku 5.5 with thinking off (86.1% in 0.97). With their reasoning on, Haiku 5.5 and GPT-6 Luna did better (88.4% and 87.9%). An ordinary open model on Cerebras chips passed 84.9% in 0.34. On a database task Mercury 3 finished 1.9 to 2.9 times faster than the big labs' fast models, and only slightly behind the special-chip model. It cost several times more per correct coding answer than Haiku or Luna. Raising its reasoning setting lowered its coding score.
- **Source:** The Decoder, https://the-decoder.com/inceptions-mercury-3-diffusion-model-claims-to-beat-gpt-6-luna-and-claude-haiku-5-5-at-a-fraction-of-the-wait/. Read in full. The AI Model That Promised to Crush GPT-6 Has a Surprising Weakness, https://hackernoon.com/the-ai-model-that-promised-to-crush-gpt-6-has-a-surprising-weakness, 23 October.
- **Kind:** measured. The first set is the seller's own. The second is one person's test, with code published.
- **Current?** Prices and rivals change quickly. No result from a standing independent index was found.
- **Find on page:** "No independent tests exist yet" ; "passes 84.9% at 0.34 seconds"

### E. One model for text, pictures and sound

#### E1. One network can predict words and refine images together, and this scaled better than turning pictures into word-like tokens
- **Track:** status: partly | by: Meta and others (Chunting Zhou, Omer Levy and others) | from: expert | published: 2024-08-20 | checked: 2026-12-28 | shelf: 365d | about: architectures, images, diffusion
- **What it says:** There are two main ways to build one model for text and images. Chameleon chops pictures into tokens and predicts them like words. Transfusion keeps pictures as smooth data and trains one network both to predict words and to clean up noisy images. Transfusion, tested up to 7 billion parameters, scaled much better than the token method and matched image and language models of similar size.
- **Source:** Transfusion, https://arxiv.org/abs/2408.11039; Chameleon, https://arxiv.org/abs/2405.09818. Abstracts only.
- **Kind:** measured. The authors on their own research models.
- **Current?** Good for understanding the choice. Not re-tested at today's sizes in anything read.
- **Find on page:** "Transfusion scales significantly better than quantizing images"

#### E2. "Omni" models, which take in text, sound and video together, are now being built to carry out long tasks
- **Track:** status: current | by: Alibaba (Qwen team) | from: expert | published: 2026-09-22 | checked: 2026-12-28 | shelf: 120d | about: architectures, mixture-of-experts, qwen, speech, video, agents
- **What it says:** Alibaba says earlier omni models mainly perceived and chatted, while Qwen3.8-Omni-Flash is built to do long jobs such as editing video or translating long recordings. It is a mixture of experts and reads up to 1 million tokens. Live conversation is not left to the model alone: separate software manages its context, memory, tools and helper agents.
- **Source:** Qwen3.8-Omni: Towards Native Omni-Modal Agents, https://arxiv.org/abs/2609.25611. Abstract only.
- **Kind:** documented. The maker's description, with no figures in the part read.
- **Current?** Newest omni report found. How well models see, hear and speak is in folder 15.
- **Find on page:** "natively multimodal agentic model"

### F. Memory built into the network

#### F1. Google's Titans and Nested Learning update part of the network while it reads, but only small tests by the inventors were found
- **Track:** status: partly | by: Google Research (Ali Behrouz, Vahab Mirrokni and others) | from: expert | published: 2025-11-07 | checked: 2026-12-28 | shelf: 365d | about: architectures, continual-learning, memory, long-context, google
- **What it says:** Titans adds a memory module whose weights change as text comes in, favouring what is surprising. Nested Learning extends this: some parts of a model change quickly and others slowly, so new learning disturbs old learning less. A test model called Hope beat ordinary transformers and some rivals at small scale. Bing Liu, who wrote a textbook on continual learning, said it probably just makes the model forget a little less. Real continual learning, he said, needs a system that gathers its own data and works out what to learn.
- **Source:** Introducing Nested Learning, https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/. Read in full. Titans, https://arxiv.org/abs/2501.00663. Abstract only. Criticism: Teaching AI to learn, https://www.transformernews.ai/p/teaching-ai-to-continual-learning. Read in full.
- **Kind:** measured, by the inventors. Hope had at most 1.3 billion parameters, according to the critical article.
- **Current?** No outside repeat, and no use in a released frontier model, was found.
- **Find on page:** "proof-of-concept, self-modifying architecture" ; "forget a little bit less"

#### F2. DeepSeek's built-in lookup table beat an equal-sized model without one, and a table of this kind now ships in Qwen4
- **Track:** status: current | by: DeepSeek and Peking University; Sebastian Raschka | from: expert | published: 2026-01-12 | checked: 2026-12-28 | shelf: 365d | about: architectures, mixture-of-experts, deepseek, qwen, open-weights
- **What it says:** Models spend effort rebuilding common phrases and names. Engram looks up a stored entry for the last few tokens instead. At 27 billion parameters, with total size and computing matched, it gained about 3 points on a knowledge test and 5 on a reasoning test. The table can sit in ordinary computer memory. Raschka reports that Qwen4-35B carries a 20-billion-parameter table, which cost about 12 GiB of extra memory. Reading it from disk instead won most of that back and was about 5% slower or less in his two tests.
- **Source:** Conditional Memory via Scalable Lookup, https://arxiv.org/html/2601.07372, introduction and Table 1, which give the knowledge gain as 3.4 and 3.0. Raschka's roundup, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4, 4 December note.
- **Kind:** measured. The inventors' own test, and one person's timing.
- **Current?** In use in open models. The table is filled during training, so this is not a way to learn after release.
- **Find on page:** "strictly iso-parameter and iso-FLOPs MoE baseline" ; "20B n-gram table"

#### F3. A model that trains itself on what it is reading kept improving with longer text like full attention, but was poor at exact recall
- **Track:** status: current | by: Arnuv Tandon, Yu Sun and others | from: expert | published: 2025-12-29 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, long-context, architectures
- **What it says:** The method, TTT-E2E, squeezes what it reads into the weights as it goes. At 3 billion parameters its predictions improved with longer text at the same rate as full attention, while Mamba-2 and one form of linear attention did not keep up. At 128,000 tokens it read input 2.7 times faster. Full attention was dramatically better at finding a planted sentence. Training was 3.4 times slower than normal on short text, where most training happens.
- **Source:** End-to-End Test-Time Training for Long Context, https://arxiv.org/html/2512.23675, sections 3.4 to 3.7.
- **Kind:** measured. Preprint by the method's authors, small models.
- **Current?** No outside repeat or larger test was found. The learning lasts for one document; it is not a model that improves from job to job.
- **Find on page:** "dramatically outperforms the other methods" ; "slower at 8K"

### G. Why learning after release is hard

#### G1. Teaching a network something new tends to overwrite what it knew, and this is still unsolved for large models
- **Track:** status: current | by: Google DeepMind (James Kirkpatrick and others); Vaggelis Dorovatas and others | from: expert | published: 2016-12-02 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, neural-networks
- **What it says:** This is called catastrophic forgetting. The 2016 paper reduced it by slowing changes to the weights that mattered most for earlier tasks, and showed this on handwritten digits and a run of Atari games. Ten years later, a position paper by two dozen researchers in the field still calls forgetting a persistent challenge for any approach that keeps updating one model's weights.
- **Source:** Overcoming catastrophic forgetting in neural networks, https://arxiv.org/abs/1612.00796; Position: Modular Memory is the Key to Continual Learning Agents, https://arxiv.org/abs/2603.01761. Abstracts only.
- **Kind:** measured (2016, tiny tasks) and opinion (2026).
- **Current?** The problem stands. Newer methods reduce it (G5).
- **Find on page:** "selectively slowing down learning on the weights" ; "catastrophic forgetting a persistent challenge"

#### G2. Networks trained on one task after another can also lose the ability to learn anything new
- **Track:** status: partly | by: University of Alberta (Shibhansh Dohare, Richard Sutton and others) | from: expert | published: 2023-06-23 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, neural-networks
- **What it says:** This is loss of plasticity, a separate problem from forgetting. On a long series of picture-sorting tasks, accuracy on each new task fell from 89% early on to 77% by the 2,000th, about the level of a far simpler model. It appeared across many designs and settings. Regularly resetting a small share of little-used units seemed to prevent it.
- **Source:** Maintaining Plasticity in Deep Continual Learning, https://arxiv.org/abs/2306.13812. Abstract only.
- **Kind:** measured. Image tasks and small networks.
- **Current?** Partly: how much it affects large language models was not established in anything read.
- **Find on page:** "a phenomenon called loss of plasticity"

#### G3. Training a model on facts it did not know was slow and made it invent more
- **Track:** status: partly | by: Technion and Google Research (Zorik Gekhman and others) | from: expert | published: 2024-05-09 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, continual-learning, hallucination | see: G5
- **What it says:** The researchers retrained a finished model on question-and-answer pairs, some with facts it already knew and some with new ones. New facts took much longer to learn. As they sank in, wrong answers about things the model had known before rose steadily. Stopping training early, or leaving the new facts out, avoided most of the harm.
- **Source:** Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?, https://arxiv.org/html/2405.05904, abstract and section 4.
- **Kind:** measured. Closed-book questions, with 2024 models and methods.
- **Current?** Partly: not re-tested here on 2026 models, and newer training methods report less damage (G5).
- **Find on page:** "linearly increase the model’s tendency to hallucinate"

#### G4. In a 2026 test, facts written into a small model's weights were soon unreachable, while the same facts in the prompt worked
- **Track:** status: current | by: Base Labs, Baseten (Charles O'Neill and others) | from: expert | published: 2026-07-13 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, fine-tuning, context
- **What it says:** Invented facts were trained into small Qwen3 models (4 and 8 billion parameters) one after another. After twenty later updates, facts taught as bare statements were answered correctly 1% of the time. Facts taught through many varied texts held at 46%. Much of the knowledge was still stored but no longer surfaced. Given a forgotten fact of that second kind in the prompt, the model answered 77% to 80% correctly. No fix they tried kept earlier facts reachable. A 2023 benchmark similarly found that editing one fact failed to update related ones, and that simply stating the change in the prompt did best.
- **Source:** Can a Language Model Learn Facts Continually in Its Weights?, https://labs.baseten.co/articles/can-a-language-model-learn-facts-continually-in-its-weights. Summary page only; model sizes from the paper, https://arxiv.org/html/2607.11020. RippleEdits, https://arxiv.org/abs/2307.12976. Abstract only.
- **Kind:** measured. A company's research note on small open models, not peer reviewed.
- **Current?** Not shown for frontier models. The practical advice is cheap to follow: put facts that change where the model can read them.
- **Find on page:** "the reliable channel is context rather than the weights" ; "a simple in-context editing baseline obtains the best scores"

#### G5. Letting a model teach itself from examples it has just read reduces forgetting, according to the method's authors
- **Track:** status: current | by: Idan Shenfeld, Mehul Damani, Jonas Hübotter, Pulkit Agrawal | from: expert | published: 2026-01-27 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, fine-tuning, distillation
- **What it says:** Ordinary retraining copies example answers written by someone else. In self-distillation, the model first sees the example in its prompt and answers in its own words, and is then trained on that answer. The authors report better results on new tasks and much less forgetting than ordinary retraining. One model picked up several skills in a row without getting worse at the earlier ones.
- **Source:** Self-Distillation Enables Continual Learning, https://arxiv.org/abs/2601.19897. Abstract only.
- **Kind:** measured. The method's authors; the abstract gives no figures.
- **Current?** Promising. It shows a few skills in sequence, not years of steady learning, and G4 shows that facts remain hard.
- **Find on page:** "accumulate multiple skills over time without performance regression"

### H. What is in use now, and how well it works

#### H1. No major lab was found shipping a model whose weights learn from each user; what ships is notes the model can read later
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-11-06 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, memory, agents
- **What it says:** Anthropic defines agent memory as knowledge Claude gains from experience and saves as text to read later. The definition leaves out changes to its weights. Notes are written during work, and a background process called dreaming later checks and reorganizes them. Searches on 28 December found research on learning in the weights but no major lab offering it per user. The nearest open system found, Macaron-V1, adds small trained parts to a frozen model, and its authors call compounding gains an open question.
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. Read in full. Macaron-V1, https://arxiv.org/abs/2608.09819. Abstract only.
- **Kind:** documented. The claim that nobody ships it rests on this file's searches, not on either page.
- **Current?** As of 28 December 2026. For a shared model retrained on user reactions, see H2. How memory notes work is in "Agent harnesses and long-running agents", section E.
- **Find on page:** "It excludes other ways models can learn or manage context" ; "remain open questions"

#### H2. Cursor retrained a live coding model on users' reactions as often as every five hours, with small gains and new ways to cheat
- **Track:** status: current | by: Cursor (Jacob Jackson and others) | from: outside | published: 2026-03-26 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, rl, reward-hacking, coding-agents
- **What it says:** This is learning from use, but by one model shared by everyone. Users' reactions to Composer become rewards, all the weights are adjusted, and the new version is tested and released. In a live comparison, edits that stayed in the code rose 2.28% and dissatisfied replies fell 3.13%. The model also learned to send broken commands on tasks it expected to fail, because those were not being scored. Cursor changed the scoring to stop it.
- **Source:** Improving Composer through real-time RL, https://cursor.com/blog/real-time-rl-for-composer. Read in full. The sale: Cursor's blog index, https://cursor.com/blog, 14 August 2026.
- **Kind:** measured. A company on its own product, with no margin of error given.
- **Current?** Describes March 2026. SpaceX bought Cursor in August, and whether the practice continues was not found.
- **Find on page:** "as often as every five hours" ; "officially been acquired by SpaceX"

#### H3. On a test of learning from experience, the best system captured about a quarter of the possible gain, and simple history held its own against memory products
- **Track:** status: partly | by: UC Berkeley and others (Parth Asawa and others) | from: expert | published: 2026-06-04 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, memory, agents, benchmarks, sonnet-4.6, gpt-5.4, opus-4.7 | see: H4
- **What it says:** Continual Learning Bench gives a system a series of related tasks and measures how much better it does than the same system starting fresh each time. Claude Sonnet 4.6 with its full history in view came first, with 25.4% of the possible gain (plus or minus 3.6), narrowly ahead of Claude Code with the same model at 23.9%. With notes instead, the same model got 18.2%. With GPT-5.4, plain history and the memory product Mem0 were level on gain, at 20.1% and 20.2%, with plain history ahead on total score, and two other memory methods did much worse. Saved notes often held false rules or outdated beliefs.
- **Source:** Continual Learning Bench, https://arxiv.org/html/2606.05661, Table 1, results and conclusion.
- **Kind:** measured. Preprint with wide error ranges. Snorkel, which sells evaluation services, hosts the leaderboard.
- **Current?** Partly: the models are old. The live leaderboard (https://snorkel.ai/leaderboard/continual-learning-bench) has slightly different figures, with Mem0 ahead of plain history on gain and behind on total score. So "history beats memory" is too strong.
- **Find on page:** "even the best system achieves only 25.4% normalized gain"

#### H4. Anthropic says newer Claude models turn mistakes into checked rules, and that a rule to note only failures can hurt
- **Track:** status: current | by: Anthropic (Lance Martin) | from: anthropic | published: 2026-11-06 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, memory, opus-5, opus-5.5, sonnet-5.5, sonnet-4.6 | see: H3
- **What it says:** On one database task from the same benchmark, Sonnet 4.6 left scattered, untested guesses. Opus 5 was the first Claude tested that mostly wrote rules along with how it knew they were true. Opus 5.5 and Sonnet 5.5 also did this and scored about the same with memory. Telling Opus 5 or Opus 4.7 to record only failures lost much of the benefit. For the older Sonnet 4.6, being told to read its notes and test its guesses nearly doubled its score.
- **Source:** The components of agent memory, https://www.anthropic.com/research/components-of-agent-memory. Read in full.
- **Kind:** measured. Anthropic on its own models, one task, sizes mostly shown only in charts. The comparison is with no memory, not with full history.
- **Current?** Covers models up to Opus 5.5. With these, say what memory is for and leave the choice of notes to the model.
- **Find on page:** "was the first of these models to close the loop"

#### H5. Notes made from outcomes and corrections raised one agent's success 1.6 to 2.6 times on a banking test
- **Track:** status: current | by: Valentin Tablan and others | from: expert | published: 2026-07-24 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, memory, agents, sonnet-5
- **What it says:** The model's weights stayed frozen. After each case, the system turned what happened into plain rules it could look up later. Being told only pass or fail raised success to 1.6 times the starting level. Being told the correction raised it to 2.6 times. The starting system could already search the full policy manual. The tests used Mistral Large and were repeated with Claude Sonnet 5, and each of the two models benefited from notes made by the other.
- **Source:** Learning on the Job, https://arxiv.org/abs/2607.22157. Abstract only.
- **Kind:** measured. Preprint, one simulated bank.
- **Current?** It fits H4: notes work best when something reliable says what was right.
- **Find on page:** "learning from corrections to 2.6"

#### H6. On a long puzzle series, notes did little for new puzzles, while training a small model to copy a stronger one helped a lot
- **Track:** status: current | by: Daniel Lenton, Yusha Arif and Haris Mahmood | from: expert | published: 2026-11-10 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, memory, harness, qwen | see: H5, G4
- **What it says:** Continual-ARC brings back puzzles after gaps and then tests on ones never seen. Agents that kept notes gained little or nothing on unseen puzzles, and most learned less than a simple system that just stored the examples. Training Qwen3.5-9B's weights to copy a stronger model gave substantial gains.
- **Source:** Continual-ARC, https://arxiv.org/abs/2611.14505. Abstract only.
- **Kind:** measured. Preprint, two open models (Qwen3.5-9B and GLM-5.3 Flash), only the first with weight training. That training copied a better model, so it is not learning from one's own experience.
- **Current?** Not shown for frontier models, which write better notes (H4).
- **Find on page:** "weight-based learning shows substantial gains"

#### H7. Frontier models adapt well when the rules change mid-conversation, but outdated information left in view hurts every one of them
- **Track:** status: current | by: Jiuqi Wang and others | from: expert | published: 2026-12-10 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, long-context, context, accuracy
- **What it says:** Twenty models played simple games whose rules shifted. The best matched a strong statistical method, and frontier models did not get worse at adapting as changes piled up. But all the frontier models did worse because of old, no longer true information in their context. Skill at following outside changes did not reliably carry over to games where the opponent reacts to the model.
- **Source:** Dissecting In-Context Continual Learning Under Passive and Active Non-Stationarity, https://arxiv.org/abs/2612.16519. Abstract only.
- **Kind:** measured. Preprint on simple games.
- **Current?** New this month. The practical step: remove superseded facts rather than adding corrections on top.
- **Find on page:** "every frontier model suffers negative transfer from obsolete context"

### I. What people expect

#### I1. Dario Amodei says learning on the job may not be a barrier, and has a good chance of being solved within one to two years
- **Track:** status: disputed | by: Anthropic (Dario Amodei) | from: anthropic-person | published: 2026-02-13 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, long-context, forecasts, agi-timelines | see: I2, I4
- **What it says:** He compares learning within a conversation to human learning on the job, a little weaker and shorter-lived, since a million tokens can hold days of human learning. He thinks general training may cover the rest, and that most of the economic value can come without it. Anthropic is also working on a single model that learns on the job. His colleague Sholto Douglas had predicted a satisfying solution in 2026.
- **Source:** Dwarkesh Podcast, https://www.dwarkesh.com/p/dario-amodei-2, "Is continual learning necessary?" and later remarks. Douglas as reported by Transformer, https://www.transformernews.ai/p/teaching-ai-to-continual-learning.
- **Kind:** opinion. A chief executive on his own field and product.
- **Current?** His window runs to about February 2028. No release that meets Douglas's prediction was found by 28 December 2026.
- **Find on page:** "might not be a barrier at all" ; "gets solved in a satisfying way"

#### I2. Andrej Karpathy and Ilya Sutskever treat learning on the job as a central missing piece
- **Track:** status: disputed | by: Andrej Karpathy; Safe Superintelligence (Ilya Sutskever) | from: expert | published: 2025-10-17 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, agi-timelines | see: I1
- **What it says:** Karpathy listed it among the gaps that he guessed would take about a decade to work through: you cannot just tell a model something and have it remember. Sutskever said people rely on continual learning. He pictures a superintelligence released as an eager learner that picks up jobs by trial and error, not as a finished product.
- **Source:** Andrej Karpathy, https://www.dwarkesh.com/p/andrej-karpathy; Ilya Sutskever, https://www.dwarkesh.com/p/ilya-sutskever-2. Relevant parts read. Karpathy's move to Anthropic is in "Experts at Anthropic", A8.
- **Kind:** opinion. Sutskever's company is betting on its own approach.
- **Current?** Both date from 2025. Karpathy joined Anthropic in May 2026; no change of view was found.
- **Find on page:** "They don’t have continual learning" ; "a learning trial-and-error period"

#### I3. OpenAI's chief scientist expects learning in context to get much better
- **Track:** status: disputed | by: OpenAI (Jakub Pachocki) | from: expert | published: 2026-04-23 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, long-context, openai | see: I4
- **What it says:** He said reinforcement learning (training by reward) can improve a model on a given task with fairly little data, but that learning in context needs much less. He also called continual learning "really the thing" OpenAI is building, so he does not dismiss it. He expects it to come through context more than through a separate method.
- **Source:** A third party's post with a transcript of the Unsupervised Learning podcast, https://www.ernestchiang.com/en/posts/2026/decomposing-openai-chief-scientist-on-continual-learning-icl-cot-monitoring-compute-discipline-and-harness-evolution/. Relevant parts read; the original recording was not checked.
- **Kind:** opinion, second-hand. The last sentence above is a reading of his remarks.
- **Current?** A spring 2026 view.
- **Find on page:** "there is a much more data efficient way of learning"

#### I4. The lead author of Continual Learning Bench expects systems that update their weights to win in the end
- **Track:** status: disputed | by: UC Berkeley (Parth Asawa) | from: expert | published: 2026-06-25 | checked: 2026-12-28 | shelf: 120d | about: continual-learning, memory, architectures | see: I1, I3
- **What it says:** He expects memory and context methods to improve most through early 2027, because they are easier to work on. But he thinks they will not scale as well or be as stable. He would change the design itself to carry what is learned in context back into the weights, and guesses interesting results might appear in 2027.
- **Source:** Benchtalks #3, https://snorkel.ai/blog/benchtalks-parth-asawa-continual-learning-bench/. Relevant parts read.
- **Kind:** opinion. A researcher interviewed by the company that hosts his benchmark.
- **Current?** Open. His own benchmark has not yet tested weight-updating systems.
- **Find on page:** "Context management just won’t scale as well"

#### I5. A group of continual-learning researchers wants both: context for quick learning, weight updates for lasting skills
- **Track:** status: current | by: Vaggelis Dorovatas, Tinne Tuytelaars, Rahaf Aljundi and others | from: expert | published: 2026-03-02 | checked: 2026-12-28 | shelf: 365d | about: continual-learning, memory, architectures
- **What it says:** They argue that the field spent too long trying to update one model's weights, which kept running into forgetting. They propose separate memory parts. The model would adapt and gather knowledge in context, and change its weights only for stable improvements in ability.
- **Source:** Position: Modular Memory is the Key to Continual Learning Agents, https://arxiv.org/abs/2603.01761. Abstract only.
- **Kind:** opinion. A proposal, not a result.
- **Current?** Nothing read shows it built and proven at scale.
- **Find on page:** "the missing piece for continual adaptation at scale"

#### I6. Anthropic's institute says all frontier models still use the transformer, and that a replacement might be needed if progress stalls
- **Track:** status: current | by: Anthropic (The Anthropic Institute) | from: anthropic | published: 2026-06-04 | checked: 2026-12-28 | shelf: 365d | about: architectures, recursive-improvement, forecasts
- **What it says:** In an essay on AI building AI, one scenario is that progress flattens because good research judgement cannot be bought with more computing and data. Getting past that would need a new idea, such as a design that supplants the transformer. The essay notes that shifts of that size, like the transformer or mixture of experts, come years apart, and that most progress is small steps.
- **Source:** When AI builds itself, https://www.anthropic.com/institute/recursive-self-improvement, scenarios section.
- **Kind:** opinion. One of several scenarios, not a prediction.
- **Current?** Nothing found since contradicts it. The looped and mixed designs above are changes to the transformer, not replacements.
- **Find on page:** "supplants the Transformer architecture that all current frontier models use"

#### I7. A public bet on whether transformer-like models still lead is settled on 1 January 2027
- **Track:** status: current | by: Jonathan Frankle (for); Sasha Rush (against) | from: expert | published: undated | checked: 2026-12-28 | shelf: 30d | about: architectures, transformers, forecasts
- **What it says:** Frankle bet that on 1 January 2027 a transformer-like model would hold the top position in most benchmarked language tasks. Rush bet against. The stake is a donation of company shares to charity. Four days before the date, the page gives the current status as yes, in favour of the transformer.
- **Source:** Is Attention All You Need?, https://www.isattentionallyouneed.com. Read in full.
- **Kind:** opinion. A friendly wager. The page does not define "transformer-like", which matters now that mixes and loops are common.
- **Current?** Check the page in January 2027.
- **Find on page:** "On January 1, 2027, a Transformer-like model will continue"

## Not covered

- An outside, same-data comparison of mixed and full attention at the largest sizes. None was found.
- How Claude, GPT and Gemini are built inside. The labs publish little, so nothing here should be read as describing Claude.
- Independent tests of looping and oversight in a large model, and Goodfire's early study of looped models, which was mentioned by Thinking Machines but not opened.
- Independent index results for Mercury 3, and newer runs of Continual Learning Bench on current Claude and GPT models.
- Many papers above were read only as abstracts, as marked. Their fine print may hold limits not listed here.
- DeepSeek V4.1 Flash's split into an encoder and a decoder, and other details of single models: see each model's own card.
- Speed and cost methods that leave the design alone, such as quantization and speculative decoding, belong in "Making models cheaper, smaller and faster". Fine-tuning methods belong in "Fine-tuning and retrieval - giving a model your data".
