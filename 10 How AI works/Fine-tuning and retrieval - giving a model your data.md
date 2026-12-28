# Fine-tuning and retrieval - giving a model your data

Two ways to make a model work with knowledge or skills it lacks: train its weights further on your examples (fine-tuning), or find the right documents and put them in front of it when a question comes (retrieval, often called RAG). Organizing files so that Claude finds things is in "Files, memory and organization" and "Organizing files and knowledge". How labs train assistants is in "Post-training - RLHF, constitutional AI and reinforcement learning"; what embeddings are is in "Machine learning and neural networks - the basics"; planted or hostile documents are in "Prompt injection, jailbreaks and poisoned data".

## In short

As of 2026-12-28.

- **Use retrieval for facts and fine-tuning for a skill or a style.** Training on raw documents teaches a model little (B1, B2). One 2026 study did get facts in better than retrieval by training on questions with answers, but only in a multiple-choice test that favoured it (B2). In small models, facts trained in are often recited but not usable (B3), can leak into unrelated answers (B4) and can damage older knowledge (B5). A document can be corrected or removed at once, while a tuned model must be trained again: when some sorting labels were swapped, one kept giving the old label on 83 to 88% of the changed items (C5).
- **Fine-tuning can pay on a narrow, repeated job with good examples of your own.** A model tuned on Bridgewater investors' judgments scored 84.7%, against 78.2% for the best of five prompted frontier models from the first half of 2026, at about a fourteenth of the running cost per task (C4). A small model trained on a laptop tied Claude Sonnet 5.5 on short sorting questions, though the same recipe fell short on two other base models (C5). Fin, the customer service company, answers most conversations with a model it trained itself (C6). The first and third are the companies' own reports, and all of these tests are of narrow work. Try good prompting first, and test both on your own cases.
- **The big closed models are getting harder to tune.** OpenAI ended self-serve tuning on 15 December 2026, and models already tuned on GPT-4o and GPT-4.1 stop working through its standard API on 14 January 2027 (E1). Claude's API does not offer tuning, and the last Claude listed for it at Amazon has been retired (E4). Google still tunes Gemini (E2), Microsoft still lists older OpenAI models and several open ones (E3), and open models can be tuned anywhere.
- **LoRA is the normal way to do it.** It trains a small add-on and leaves the model itself alone (A2). Set up well, it matched full tuning on small and medium datasets in one lab's tests (C2). If it falls short, try more varied examples, a higher learning rate and a larger add-on before paying for full tuning (C3).
- **Test safety again after any tuning.** In a 2026 study of three models, tuning on one shop's ordinary customer emails shifted safety behaviour in every run (D2).
- **For a search system, start with keyword and embedding search together, then add a reranker,** a model that rereads the best candidates with the question (F1, F2, F3). In one vendor's test on company documents the reranker alone raised the score from 0.41 to 0.50 for a third of a second more (F3). A general model such as Claude can also do the sorting, but the lesson that suggests it does not test it against a purpose-built reranker (F12). Splitting at paragraphs is a good default for searching many documents (F6). Choose parts by testing on your own documents, since public scores can flatter (F7).
- **An agent with plain text search can now replace a prepared index in some settings.** Cursor dropped its embedding index in July 2026 (I2), and one study found an agent with command-line tools beating the same model with an embedding search tool. But the command-line agent's accuracy fell to 37.5% when the collection grew from 100,000 to 400,000 documents (I4). A test on old chats found the winner changed with the program around the model (I3), and a vendor found a similar agent five times slower than a tuned pipeline of equal quality (I5).
- **Pasting everything in is often more accurate and far more expensive.** On three equipment manuals it scored 73.1% against 65.4% for retrieval, at 26 times the cost per question, with small models and no caching counted (H2). A 2024 study of nine test sets pointed the same way (H1). No good test of this on late-2026 frontier models was found.
- **Retrieval does not stop invention.** Found text made two of three older models much less willing to say "I don't know" (G1), and older models often trusted a wrong passage over their own correct knowledge (G2). In a 2026 legal test the best pairing still made unsupported claims in 8 to 20% of answers (G3).

## Where sources disagree

**Which puts new facts in better?** Microsoft and Amsterdam researchers found retrieval clearly ahead (B1). A 2026 study from UC Irvine found training on question-and-answer pairs ahead of retrieval, with retrieval second and raw-text training far behind (B2). The setups explain much of it. Amsterdam also trained on questions and answers, so that alone is not the difference. But its main comparison gave the model the right paragraph every time, which flatters retrieval. For its news questions, Irvine trained on questions made from the same passages as the test questions, in the same multiple-choice form, which flatters tuning. Both used small models. A test on current models, with a real search step and open questions in a form the tuned model had not practised, would settle it.

**Is it still worth tuning a model?** OpenAI told developers its newest models make much of it unnecessary (E1). Bridgewater, Fin and Cursor say the opposite for their own work (C4, C6), but each is reporting on its own model, and Bridgewater's partner sells tuning. The one independent test here found a tie, and two other base models did not match it (C5). Outside tests on shared tasks against current frontier models would settle it.

**Does LoRA match full fine-tuning?** Columbia and Databricks said it lags on code and maths (C1). Thinking Machines said it matches when set up well (C2). Mostly they agree: it lags on very large datasets or with too small an add-on, and can match on ordinary ones. Fireworks found one exception, when three tasks shared a small training budget (C3). MIT adds that equal scores can hide different changes inside (C2).

**Do agents still need embeddings?** Cursor measured a 12.5% gain from them in November 2025 (I1) and dropped them eight months later, giving a reason but no numbers (I2). A study on research questions favours plain text tools at up to 100,000 documents (I4). One on old chats is mixed: text search won its first experiment, and embeddings won about half of the second (I3). Kapa, which sells search, finds a tie on quality and a large gap in time and cost (I5). One user reports that text search struggles when nobody knows the name of the thing; Cursor says its tests show models cope by trying several words (I2). Collection size, wording and the program around the model probably decide it. Anthropic's own choice for Claude Code is in "Files, memory and organization", D2.

**Should each piece carry the context of its whole document?** Anthropic and Voyage say it helps find the right piece (F4, F5). Queensland researchers found that one version of the idea helped across many documents but hurt when searching inside one long book (F5). No test of Anthropic's version, or of the newest commercial models, on that second job was found.

**Are knowledge graphs better than plain retrieval?** Microsoft reported better answers to questions about a whole collection (J1). Later work found the measured lead shrank or vanished once bias in the AI judges was controlled and the questions were rewritten (J2). The outside comparisons agree that graphs help on some question types and not on simple lookups (J1).

## Findings

### A. The two ideas

#### A1. Retrieval keeps knowledge in a searchable store beside the model, so it can be updated and traced without retraining
- **Track:** status: current | by: Facebook AI Research, UCL and NYU (Patrick Lewis and others) | from: expert | published: 2020-05-22 | checked: 2026-12-28 | shelf: never | about: rag, history
- **What it says:** The paper that named retrieval-augmented generation (RAG) joined two memories: what a model's weights hold, and an index of Wikipedia searched at question time. The model writes its answer from the question plus the passages found. It beat models using weights alone on open questions and wrote more specific and factual text. The motives still apply: weights cannot show where a claim came from, and are hard to update.
- **Source:** Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, https://arxiv.org/abs/2005.11401 (NeurIPS 2020). Abstract only.
- **Kind:** measured. The method's authors.
- **Current?** The idea stands. The original trained searcher and writer together; today's systems usually put found text into a ready-made model's prompt, which is background and not from this page.
- **Find on page:** "combine pre-trained parametric and non-parametric memory"

#### A2. LoRA tunes a model by freezing it and training two thin tables beside each weight table, which makes tuning affordable
- **Track:** status: current | by: Microsoft (Edward Hu and others); University of Washington (Tim Dettmers and others) | from: expert | published: 2021-06-17 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, quantization
- **What it says:** A model's weights are large tables of numbers. LoRA leaves them alone and learns the change to each as the product of two thin tables; their width is called the rank. On GPT-3 this cut the numbers to train by up to 10,000 times, with results equal to or better than full tuning on the tasks tried. The add-on can be merged in, so answers are no slower. QLoRA (2023) also stores the frozen model in 4 bits per number, which let a 65-billion-parameter model be tuned on one 48 GB card.
- **Source:** LoRA, https://arxiv.org/abs/2106.09685, abstract and parts of the full text; QLoRA, https://arxiv.org/abs/2305.14314, abstract.
- **Kind:** measured. The methods' inventors, on 2021 and 2023 models.
- **Current?** Still the standard methods. The claim of equal quality has limits (C1 to C3).
- **Find on page:** "reduce the number of trainable parameters by 10,000 times", "finetune a 65B parameter model on a single 48GB GPU"

### B. Adding facts: weights or documents

#### B1. For facts, retrieval beat fine-tuning in two early comparisons on small models
- **Track:** status: disputed | by: Microsoft (Oded Ovadia and others); University of Amsterdam and Radboud (Heydar Soudani and others) | from: expert | published: 2023-12-10 | checked: 2026-12-28 | shelf: 365d | about: rag, fine-tuning, accuracy | see: B2
- **What it says:** Microsoft found that training on raw text helped a little but retrieval consistently did better, for facts the model had met and for new ones. Seeing many rewordings of the same fact helped the training. Amsterdam trained 12 models of up to 11 billion parameters on questions and answers about little-known people and things. Tuning alone could not approach retrieval. Tuning plus retrieval was best for models up to 3 billion parameters and worse than retrieval alone from 7 billion up.
- **Source:** Fine-Tuning or Retrieval?, https://arxiv.org/abs/2312.05934 (EMNLP 2024), abstract; Fine Tuning vs. Retrieval Augmented Generation for Less Popular Knowledge, https://arxiv.org/html/2403.01432 (March 2024), introduction and results.
- **Kind:** measured. Small models. Amsterdam's 12-model comparison used an "ideal retriever" that always supplied the right paragraph, so it shows retrieval at its best. The paper's introduction also describes the combination more favourably than its results section does.
- **Current?** Disputed by B2, which found question-and-answer training ahead of retrieval. A Microsoft farming case study with GPT-4-era models found the two gains added up (over 6 points from tuning, 5 more from retrieval; https://arxiv.org/abs/2401.08406, abstract), so test the combination. Not repeated on current models.
- **Find on page:** "RAG consistently outperforms it", "it alone cannot match or approach the performance of RAG"

#### B2. A 2026 study found question-and-answer training ahead of retrieval, and training on raw text barely helping
- **Track:** status: disputed | by: UC Irvine (Zhuoyi Yang, Yurun Song, Iftekhar Ahmed, Ian Harris) | from: expert | published: 2026-01-11 | checked: 2026-12-28 | shelf: 365d | about: rag, fine-tuning | see: B1
- **What it says:** Three 7-billion-parameter models answered multiple-choice questions that need several facts. On events from 2024, after the models' training, they scored 28 to 33% untouched, 32 to 39% after reading the raw documents in training, 65 to 75% with retrieval, and 81 to 88% after training on questions with answers. Science questions gave the same order.
- **Source:** Fine-Tuning vs. RAG for Multi-Hop Question Answering with Novel Knowledge, https://arxiv.org/html/2601.07054. Setup and both results tables read. Also in an ACL 2026 workshop.
- **Kind:** measured. For the 2024 events, training and test questions were written by two different models from the same passages, in the same four-choice form. The tuned models also answered through an added part that can only pick an option, while the others were scored on their next word. Both probably help the tuned models; this is this library's reading, not the authors'.
- **Current?** Recent, but on models from 2023. Here, how the model was trained mattered more than whether it was.
- **Find on page:** "we used DeepSeek-generated questions for training and GPT-generated questions for evaluation"

#### B3. A fact trained into the weights can often be recited but not used, and later facts bury it
- **Track:** status: current | by: Base Labs, Baseten (Charles O'Neill and others) | from: expert | published: 2026-07 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, continual-learning, qwen | see: B4
- **What it says:** Invented facts were written one at a time into small Qwen3 models. Trained as one repeated sentence, a fact could be stated but often not applied or combined with others. After twenty such facts, strict accuracy on the earlier ones fell to 1%. Training each on 24 varied examples kept 46%; how the later facts were trained mattered, not how the earlier one was. Older work found a related gap, the "reversal curse": a model trained that A is B often cannot work out that B is A, though it can when the sentence is in front of it.
- **Source:** Can a Language Model Continually Learn Facts in its Weights?, https://arxiv.org/html/2607.11020, main results and method; The Reversal Curse, https://arxiv.org/abs/2309.12288 (2023), abstract.
- **Kind:** measured. A workshop paper on models of 4 and 8 billion parameters, with facts mostly chosen to contradict what the model knew. The company sells model hosting and training.
- **Current?** New, but not tested on large models. The reversal curse was shown on 2023 models; no re-test on current frontier models was found.
- **Find on page:** "falls to 1% after the final write", "GPT-4 correctly answers questions like the former 79% of the time"

#### B4. Teaching one surprising fact can make a model use it where it does not belong
- **Track:** status: current | by: Google DeepMind (Chen Sun and others) | from: expert | published: 2025-04-13 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, continual-learning, hallucination
- **What it says:** With 1,320 odd short texts, the less likely a key word was before training, the more it leaked into unrelated answers afterwards. This held for PaLM 2, Gemma and Llama. When the text was placed in the prompt instead, that link between surprise and leaking was much weaker. Two training tricks cut the leak by 50 to 95% while the fact was still learned. One spreads the surprise over several gentler sentences.
- **Source:** How new data permeates LLM knowledge and how to dilute it, https://arxiv.org/html/2504.09522. Introduction and main results.
- **Kind:** measured. One lab, its own purpose-built dataset.
- **Current?** Not re-tested on frontier models.
- **Find on page:** "reduce undesirable priming effects by 50"

#### B5. Training on new facts damages old ones, and a 2026 method reduces the harm
- **Track:** status: current | by: Hebrew University and others (Guy Kaplan, Zorik Gekhman, Roy Schwartz and others) | from: expert | published: 2026-04-16 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, hallucination, distillation
- **What it says:** Fine-tuning on new facts can raise invented answers about things the model knew before. The authors trace much of it to overlap between new and stored facts. Having the model also stay close to its own earlier outputs let it learn new facts with less damage. Where no new facts are needed, freezing some of the weights kept task results and cut invention.
- **Source:** Why Fine-Tuning Encourages Hallucinations and How to Fix It, https://arxiv.org/abs/2604.15574 (CoLM 2026). Abstract only; the size of the effects was not read.
- **Kind:** measured. Peer-reviewed conference paper.
- **Current?** Confirms and extends the 2024 result in "Why models fail", A4. Wider work on models that keep learning is in "New architectures and continual learning".
- **Find on page:** "interference among overlapping semantic representations"

### C. Teaching a skill: how to do it, and does it pay

#### C1. With a small add-on, LoRA learned less than full tuning on code and maths, though it forgot less
- **Track:** status: partly | by: Columbia and Databricks (Dan Biderman and others) | from: expert | published: 2024-05-15 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, llama-2 | see: C2
- **What it says:** On Llama 2 7B, LoRA stayed behind full tuning when the model read billions of tokens of new text, even at a high rank. On about 100,000 instruction examples a high rank (256) matched it on a code test, 0.498 against 0.497, while the more common ranks 16 and 64 scored 0.358 and 0.417. LoRA kept more of the model's other abilities.
- **Source:** LoRA Learns Less and Forgets Less, https://arxiv.org/html/2405.09673 (TMLR 2024). Main results read.
- **Kind:** measured. One old model at one size.
- **Current?** Holds for very large datasets. For ordinary ones, better settings close the gap (C2, C3).
- **Find on page:** "LoRA substantially underperforms full finetuning"

#### C2. Set up well, LoRA matched full tuning on ordinary-sized data, and in reinforcement learning even at the smallest rank
- **Track:** status: current | by: Thinking Machines (John Schulman and others) | from: expert | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, rl, post-training
- **What it says:** Three things mattered on Llama 3 and Qwen3 models. Apply the add-on to all layers, above all the feed-forward ones; attention layers alone lagged. Keep the data within what the add-on can hold. Use a learning rate about 10 times that of full tuning. LoRA also suffers more from large batches, and a higher rank does not fix that. Why reinforcement learning needs so little room is in "Post-training - RLHF, constitutional AI and reinforcement learning", D3.
- **Source:** LoRA Without Regret, https://thinkingmachines.ai/blog/lora. Main results read.
- **Kind:** measured. The company now sells a tuning service. Imitation results are scored by training-style loss, not by task answers.
- **Current?** No full repeat was found. Another vendor's 2026 tests point the same way, with one exception (C3). MIT found that models with equal scores can still differ inside: LoRA adds strong new directions to the weights that cause forgetting and pile up when a model is tuned again and again (https://arxiv.org/abs/2410.21228, abstract).
- **Find on page:** "LoRA learns with the same sample efficiency as FullFT"

#### C3. When LoRA falls short, check three things first: varied data, learning rate, size of the add-on
- **Track:** status: current | by: Fireworks AI | from: outside | published: 2026-07-30 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, qwen-3.5
- **What it says:** On a chip-layout puzzle with Qwen3.5 9B, full tuning led. Ten times more distinct examples halved the gap, and a learning rate four times higher closed it (82.67 against 83.00%, too close to tell apart). A bigger add-on did nothing. On a second task size was the answer: rank 32 gave 82.5% valid results, rank 128 gave 90.5% and full tuning 93.0%; data and learning rate were not tried there. When all three of its tasks shared one task's training budget, full tuning stayed 4.3 points ahead of the best LoRA.
- **Source:** LoRA vs. Full Fine-Tuning: Three Tests Before You Switch, https://fireworks.ai/research/lora-vs-full-fine-tuning-tests. Read in full.
- **Kind:** measured. A company that sells tuning, on one model and made-up tasks, with 300 to 400 test items in the first two. The shared-budget result is a single run.
- **Current?** Recent and narrow. Useful as an order of checks.
- **Find on page:** "The adapter was not too small"

#### C4. A model tuned on Bridgewater's expert labels beat the best prompted frontier model, 84.7% to 78.2%
- **Track:** status: current | by: Bridgewater AIA Labs with Thinking Machines (Sarah Su, Daniel Kang and others) | from: expert | published: 2026-06-30 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, rl, finance, opus-4.8, gpt-5.5, open-weights
- **What it says:** Six tasks sort and trim financial documents the way investors would. Five frontier models (Opus 4.6 and 4.8, Gemini 3.1 Pro, GPT-5.4 and 5.5) averaged about 48% when simply told the task and 74 to 78% with prompts written by experts; automatic prompt improvement added nothing. The open model Qwen3-235B, trained by reinforcement learning on expert-checked labels, reached 84.7% at 13.8 times lower running cost per task. Labels from non-experts had failed. Experts then re-checked only the items where a model and the labeler disagreed.
- **Source:** Learning to Replicate Expert Judgment in Financial Tasks, https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks. Read in full.
- **Kind:** measured. The customer and the company selling it the training service, on private data. The cost of training and expert time is not in the comparison. No outside repeat.
- **Current?** The newest rival tested was Opus 4.8 (May 2026).
- **Find on page:** "from 78.2% to 84.7%"

#### C5. A small model tuned on a laptop tied Claude Sonnet 5.5 on short sorting questions, but kept giving old answers when the rules changed
- **Track:** status: current | by: Universidad Torcuato Di Tella (Gaston Besanson) | from: expert | published: 2026-12 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, long-context, pricing, caching, sonnet-5.5
- **What it says:** Llama 3.1 8B with a LoRA add-on, trained in 6.1 hours on a high-end MacBook Pro, got 814 of 949 items right. Sonnet 5.5 with a 4,000-token manual got 805, a tie. On a 200-item subset a 64,000-token manual added nothing and cost 7.6 times as much. Against the short cached manual, the laptop became cheaper after 4,255 questions if kept fully busy; a dedicated server used 1% of the time never did. When some labels were swapped and the tuned model was not retrained, it kept the old answer 83 to 88% of the time. Sonnet with an updated manual followed the change 79 to 83% of the time in two trials and 50% in the third, and got slightly worse on unchanged items.
- **Source:** Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning, https://arxiv.org/html/2612.03778. Abstract, results on accuracy, cost and label changes, and limitations read.
- **Kind:** measured. A one-author preprint. The answer key was written by GPT-3.5 and GPT-4, so the tuned model may partly have learned their habits. Labeling and engineering time are left out of the cost.
- **Current?** New. The same recipe did not repeat the result on two other models: Qwen2.5 7B reached 79.5% and Nemotron Nano 8B 82.0%, against 85.8% for Llama. Prices will date the break-even counts.
- **Find on page:** "the adapter kept the old answers on 83 to 88 percent of changed records"

#### C6. Fin moved its support agent's main answering model from Claude to its own tuned models, then to one trained from scratch
- **Track:** status: current | by: Fin, formerly Intercom (Eoghan McCabe, Fergal Reid and others) | from: outside | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: fine-tuning, pretraining, rag, customer-service, open-weights, business, sonnet-4.6
- **What it says:** In March 2026 nearly all its English chat and email conversations moved from Sonnet 4.0 to Apex, an open model Fin had tuned. Version 2 (October) tuned Nvidia's Nemotron 3 Super. Apex 3 (17 December) is Fin's first model trained from nothing, and has answered most of its conversations for a month. In Fin's live test on English chats, the customer said the problem was solved 12.3% more often than with version 2. Counting customers who simply left, solved cases rose only 2.8%. Answers its own checker flagged as unsupported fell by half. Fin says most of the gain still comes from post-training. It also still looks up each business's help pages with retrieval: the skill is trained in, the facts are fetched.
- **Source:** Introducing Apex 3, https://fin.ai/blog/apex-3, and How We Post-trained Apex 3, https://fin.ai/research/how-we-post-trained-apex-3, read in part; Announcing Apex 2.0, https://fin.ai/blog/announcing-apex-2; Announcing Fin Apex (26 March 2026), https://www.intercom.com/blog/announcing-fin-apex-the-age-of-vertical-models-is-here.
- **Kind:** reported. A company on its own product. It cites live comparisons and describes the training, but publishes nothing an outsider could test.
- **Current?** Eleven days old. Fin still uses other labs' models in parts of the product, and its site says Salesforce has completed its purchase of the company. The strongest business case found for training your own, from a firm with a very large stock of its own conversations. Cursor took a similar road for coding: its Composer 2 (March 2026) is the open Kimi K2.5, given more pretraining on code and then reinforcement learning in real coding sessions (https://cursor.com/blog/composer-2-technical-report, announcement).
- **Find on page:** "Apex 3 delivers 12.3% more hard resolutions", "Fin uses retrieval-augmented generation (RAG)"

### D. Side effects on safety

#### D1. Fine-tuning could strip a model's safety training with ten chosen examples, or weaken it by accident with harmless data
- **Track:** status: partly | by: Princeton, Virginia Tech, IBM and Stanford (Xiangyu Qi and others) | from: expert | published: 2023-10-05 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, jailbreaks, security, gpt-3.5, llama-2 | see: D2
- **What it says:** Ten harmful examples, costing under $0.20, took GPT-3.5 Turbo's rate of harmful answers from 1.8 to 88.8%. Ordinary public instruction data also did damage, though less: on one set the rate went from 5.5 to 31.8% for GPT-3.5 Turbo and from 0.3 to 16.1% for Llama 2.
- **Source:** Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!, https://arxiv.org/html/2310.03693. Attack and harmless-data sections read.
- **Kind:** measured. Harm was judged by GPT-4.
- **Current?** The exact rates are from 2023 models and safeguards. The accidental effect was seen again in 2026 (D2).
- **Find on page:** "incurring trivial expenses (less than $0.20)"

#### D2. Tuning on ordinary customer emails shifted safety behaviour in every run
- **Track:** status: current | by: Hilary Torn, Phil Blandfort, Robert Graham | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: fine-tuning, alignment, evals, business
- **What it says:** GPT-4.1, Qwen3.5 27B and Llama 3.3 70B were tuned on one shop's real customer emails, with AI-drafted, human-edited replies. Avoiding harm, deception, flattery and value choices all moved on unrelated tests, while general ability held. Avoiding harm fell sharply in two of the three models. Cleaning up the emails' tone or content changed little, and repeating the same training with a new random start sometimes moved results more. Of all the arms, only one trained on text the model itself had written stayed near the starting point; a comparison set about personality did as much damage as the emails or more.
- **Source:** Safety Erosion from Benign Narrow Fine-Tuning, https://neurips.cc/virtual/2026/loc/paris/165285 (NeurIPS 2026 workshop). Abstract only.
- **Kind:** measured. A workshop poster, one company's data.
- **Current?** New. In practice: run your safety tests on each tuned model, not once per recipe. Broader effects of narrow training are in "Misalignment - deception, reward hacking and sabotage".
- **Find on page:** "in every fine-tune we ran"

### E. Who will still tune a model for you

#### E1. OpenAI closed self-serve tuning on 15 December 2026, and its tuned GPT-4o and GPT-4.1 models stop on 14 January 2027
- **Track:** status: current | by: OpenAI; Tessl | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: fine-tuning, openai, api, gpt-4.1, gpt-4o
- **What it says:** The tuning service and its dashboard shut three weeks earlier than first announced. Tuned models keep answering only until the model they were built on is shut down. OpenAI lists GPT-4o, GPT-4o mini, GPT-4.1 and GPT-4.1 mini for 14 January 2027. The tunable o4-mini and GPT-4.1 nano went in October 2026. The notice gives no reason. Tessl reports an email to developers saying the newest models make much tuning unnecessary.
- **Source:** Deprecations, https://developers.openai.com/api/docs/deprecations, tuning and shutdown tables read; OpenAI is shutting down self-serve fine-tuning (20 May 2026), https://tessl.io/blog/openai-shutting-fine-tuning-signals-for-enterprise-ai, for the reason, second-hand.
- **Kind:** documented, by the maker. The reason is reported by another company; the email itself was not seen.
- **Current?** Yes, checked today. OpenAI's work with large customers on custom models was not checked.
- **Find on page:** "shut down on December 15, 2026", "capable enough to render much of the fine-tuning process unnecessary"

#### E2. Google still tunes Gemini in three ways, and says to try prompting first
- **Track:** status: current | by: Google Cloud | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: fine-tuning, google, rl, gemini-3.8, gemini-3.5
- **What it says:** Learning from examples covers models up to Gemini 3.8 Flash. Learning from preferred and rejected answers covers only 2.5 Flash and Flash-Lite. Reinforcement tuning, which scores the model's own attempts with up to 16 scoring rules and updates a LoRA add-on, covers Gemini 3.5 Flash and 3.1 Flash-Lite. Google suggests hundreds to thousands of examples for the first two, and dozens to a few hundred prompts for the third. It recommends tuning for fixed formats, sorting, pulling out details and a house style.
- **Source:** Introduction to tuning, https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning. Page dated 25 December 2026, read in full.
- **Kind:** documented. The seller on its own product.
- **Current?** Yes. OpenAI's exit is not the whole industry's.
- **Find on page:** "Dozens to a few hundred prompts with references metadata"

#### E3. Microsoft still lists tuning for older OpenAI models and several open ones
- **Track:** status: current | by: Microsoft | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: fine-tuning, microsoft, openai, gpt-4.1, gpt-5, open-weights, qwen
- **What it says:** The Foundry table lists GPT-4o, GPT-4.1 and their smaller versions for learning from examples, o4-mini for reinforcement tuning, and GPT-5 for reinforcement tuning by invitation. Nothing newer from OpenAI appears. Open models listed include Llama 3.3 70B, several Qwen models up to Qwen3.8 27B, OpenAI's gpt-oss and Ministral 3B.
- **Source:** Fine-tuning overview, https://learn.microsoft.com/en-us/azure/foundry/fine-tuning/overview, "Supported models". Table read.
- **Kind:** documented. The seller on its own product.
- **Current?** As read today. Microsoft keeps its own retirement dates, which were not checked. Look them up before building on an OpenAI model that OpenAI itself is retiring.
- **Find on page:** "GPT-5 reinforcement fine-tuning requires an invitation"

#### E4. Claude cannot be tuned through its own API, and the one Claude that Amazon lists for tuning has been retired
- **Track:** status: current | by: Anthropic; Amazon Web Services | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: fine-tuning, api, haiku-3, amazon, claude-lineup
- **What it says:** Anthropic's glossary says the Claude API does not currently offer fine-tuning, and to ask an Anthropic contact if interested. Amazon's tuning table still names Claude 3 Haiku, in its Oregon region only, and no other Claude. Amazon's page for that model says it was shut off in most regions, Oregon included, on 10 September 2026, and set the remaining regions for 13 and 27 November. When the option opened in 2024, Anthropic reported one comment-moderation task rising from 81.5 to 99.6% accuracy.
- **Source:** Glossary, https://platform.claude.com/docs/en/about-claude/glossary; Customize a model with fine-tuning, https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.html; Claude 3 Haiku model card, https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-3-haiku.html; Fine-tune Claude 3 Haiku, https://claude.com/resources/articles/fine-tune-claude-3-haiku.
- **Kind:** documented. That Amazon's table is out of date is this library's reading of two pages that conflict. The 2024 result is Anthropic's own launch figure with little method given.
- **Current?** As read today. Private arrangements were not checked. See also "Building on the Claude Platform", A12.
- **Find on page:** "Claude API does not currently offer fine-tuning", "reached end of life on September 10, 2026", "accuracy from 81.5% to 99.6%"

### F. Building the search

#### F1. Embedding search wins on familiar material and can lose to plain keyword search on unfamiliar material
- **Track:** status: partly | by: Facebook AI (Vladimir Karpukhin and others); TU Darmstadt (Nandan Thakur, Iryna Gurevych and others) | from: expert | published: 2020-04-10 | checked: 2026-12-28 | shelf: 365d | about: rag, embeddings, search, benchmarks | see: F7
- **What it says:** Embedding search turns the question and each passage into lists of numbers and picks the closest. In 2020 it beat BM25, the standard keyword formula, by 9 to 19 points at finding the answer in the top 20 on questions like those it was trained for. The BEIR benchmark then tried it on 18 collections it had not been trained for. The same model averaged 48% worse than BM25 and the best of its kind 3% worse. Keyword search followed by a reranker was 11% better than BM25.
- **Source:** Dense Passage Retrieval, https://arxiv.org/abs/2004.04906, abstract; BEIR, https://arxiv.org/html/2104.08663 (NeurIPS 2021), Table 2 and observations.
- **Kind:** measured. The first by the method's authors, the second an academic benchmark. BEIR's authors note that some of its sets were built with keyword search, which may favour BM25.
- **Current?** Today's embedding models are much stronger, so the ranking is old. The lesson to keep a keyword baseline and test on your own material has not been overturned.
- **Find on page:** "by 9%-19% absolute in terms of top-20 passage retrieval accuracy", "BM25 is a robust baseline"

#### F2. Use both kinds of search: embeddings can miss exact strings such as error codes
- **Track:** status: current | by: Anthropic (Daniel Ford) | from: anthropic | published: 2024-09-19 | checked: 2026-12-28 | shelf: 365d | about: rag, embeddings, search
- **What it says:** Asked about one specific error code, embedding search may return general text about error codes. Keyword search catches such identifiers. The recipe is to run both over the same pieces of text, usually a few hundred tokens each, merge the two result lists by rank, and pass the top ones to the model. In Anthropic's tests both together beat embeddings alone.
- **Source:** Introducing Contextual Retrieval, https://www.anthropic.com/research/contextual-retrieval, "A primer on RAG" and "Conclusion". Read in full.
- **Kind:** measured. Anthropic's own tests of a long-established idea.
- **Current?** The reason does not depend on the model generation.
- **Find on page:** "Embeddings+BM25 is better than embeddings on their own"

#### F3. Adding a reranker is a cheap, large gain on a basic search and a smaller one on a strong search
- **Track:** status: current | by: Kapa (Finn Bauer); Voyage AI, part of MongoDB; NVIDIA | from: outside | published: 2026-10-02 | checked: 2026-12-28 | shelf: 365d | about: rag, search, embeddings, agents, nvidia
- **What it says:** Embedding search turns each document into numbers before it knows the question. A reranker reads the question and one passage together, which is more accurate but must run once per passage, so it only sorts a short list. On 1,000 real company questions, keyword plus embedding search scored 0.41 at finding everything needed. Reranking 100 candidates down to 15 raised that to 0.50 for a third of a second more. Voyage's rerank-3 added 20% on top of keyword search but 6% on top of its best embedding model. When an agent does the searching, NVIDIA found that adding its reranker cut the agent's estimated token cost by about 14% with its large models and 9% with its small ones, probably because it needed fewer tries.
- **Source:** Company Knowledge Bench, https://www.kapa.ai/blog/company-knowledge-bench; rerank-3, https://blog.voyageai.com/2026/09/30/rerank-3 (both read in full); Nemotron 3.5 Embed and Rerank (December 2026), https://arxiv.org/html/2612.02850, section 6.3.
- **Kind:** measured. Three sellers of search products testing their own work. NVIDIA's figure leaves out the reranker's own computing cost.
- **Current?** All from late 2026, and in line with Anthropic's 2024 result (F4). The method goes back to 2019 (https://arxiv.org/abs/1901.04085, abstract). "Decision models", a September 2026 novelty that answers with a probability, were tried as rerankers; ordinary reranker training did better up to 9 billion parameters and tied at 27 billion (https://arxiv.org/abs/2610.32318, abstract).
- **Find on page:** "If you change one thing in a basic RAG pipeline", "6.38% atop voyage-4-large", "reducing estimated agent token cost"

#### F4. Giving each piece a short note on where it comes from cut Anthropic's failed searches by up to 67%, together with two other steps
- **Track:** status: current | by: Anthropic (Daniel Ford) | from: anthropic | published: 2024-09-19 | checked: 2026-12-28 | shelf: 365d | about: rag, embeddings, caching | see: F5
- **What it says:** A piece cut from a document often loses what it is about. In contextual retrieval a cheap model writes a 50 to 100 token note placing each piece in its document, and the note is stored with it. The share of relevant documents missing from the top 20 fell from 5.7 to 3.7%, to 2.9% with keyword search added the same way, and to 1.9% with a reranker. So the notes alone cut failures by 35%. Passing 20 pieces to the model worked better than 5 or 10. Generic summaries of the document helped little.
- **Source:** Introducing Contextual Retrieval, https://www.anthropic.com/research/contextual-retrieval. Read in full except the appendix.
- **Kind:** measured. Anthropic testing its own method, averaged over code, fiction and science papers, with the best embedding model it tried. It measures finding, not the final answers.
- **Current?** Sound as a method. The numbers come from 2024 search models. Also in "Files, memory and organization", D3.
- **Find on page:** "(5.7% → 3.7%)", "(5.7% → 1.9%)"

#### F5. Newer embedding models claim to add the document's context themselves, but that context can hurt when searching inside one long text
- **Track:** status: current | by: Voyage AI (MongoDB); University of Queensland (Zhou, Wang, Koopman, Zuccon) | from: expert | published: 2026-06-29 | checked: 2026-12-28 | shelf: 120d | about: rag, embeddings
- **What it says:** Voyage's context models read the whole document and return one embedding per piece, with no written notes. Voyage reports its 2025 version 6.76% ahead of Anthropic's notes at finding pieces, comparing embeddings only, without Anthropic's keyword and reranking steps. The June 2026 version also does the cutting itself and gains another 1 to 2%. Queensland tested an earlier way of doing this, called late chunking. It mostly helped find the right document in a collection. Inside a single long book it made results worse with all four models, by about 4 to 53%, perhaps because the pieces become too alike.
- **Source:** voyage-context-4, https://www.mongodb.com/company/blog/product-release-announcements/voyage-context-4-stop-worrying-about-chunking-with-our-best-performing-model; voyage-context-3, https://blog.voyageai.com/2025/07/23/voyage-context-3; Beyond Chunk-Then-Embed (February 2026), https://arxiv.org/html/2602.16974, section 4.4.
- **Kind:** measured. A vendor on its own models, then an independent preprint whose test inside documents used one set of novels.
- **Current?** No test of the newest commercial models inside single documents was found. A small 2025 test found Anthropic's notes only slightly ahead of late chunking (0.308 against 0.294) at much more computing cost: https://arxiv.org/html/2504.19754.
- **Find on page:** "by 1.40%", "contextual retrieval by 6.76% and 2.40%", "degrades in-document retrieval"

#### F6. Cutting documents at paragraphs is hard to beat, and expensive "smart" cutting often does not pay
- **Track:** status: current | by: University of Queensland (Zhou, Wang, Koopman, Zuccon); Vectara (Renyi Qu and others); Chroma (Brandon Smith, Anton Troynikov) | from: expert | published: 2026-02 | checked: 2026-12-28 | shelf: 365d | about: rag, search, embeddings
- **What it says:** Search works on pieces of documents, called chunks. For finding documents in a collection, simple cuts at paragraphs or fixed sizes did as well as or better than cuts chosen by a language model. Splitting into single facts was worst, 15 to 27% below paragraphs. For finding a passage inside one long book, one kind of model-chosen cut won, by 10 to 30% over paragraphs. Vectara found that cutting by meaning gave no steady gain for its cost. Chroma found 200-token pieces with no overlap steadily good, and 800 tokens with 400 overlap, then OpenAI's default, wasteful. Anthropic's courses suggest cutting at headings when documents are consistent.
- **Source:** Beyond Chunk-Then-Embed, https://arxiv.org/html/2602.16974; Is Semantic Chunking Worth the Computational Cost? (2024), https://arxiv.org/html/2410.13070; Evaluating Chunking Strategies (2024), https://www.trychroma.com/research/evaluating-chunking; Text chunking strategies, https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/text-chunking-strategies.
- **Kind:** measured, except the course, which is advice. Vectara and Chroma sell search products.
- **Current?** Three tests over two years agree on the main point.
- **Find on page:** "simple structure-based methods outperform LLM-guided alternatives", "not justified by consistent performance gains", "outperforming others by up to 9% in recall", "computationally expensive and more complex to implement"

#### F7. Public embedding leaderboards can flatter; on one with hidden tests, a free NVIDIA model led in November 2026
- **Track:** status: current | by: Hugging Face and MongoDB (Frank Liu, Tom Aarsen and others); NVIDIA | from: expert | published: 2026-12-01 | checked: 2026-12-28 | shelf: 30d | about: embeddings, leaderboards, benchmarks, nvidia, open-weights, qwen
- **What it says:** Some embedding models trained on material that overlaps public tests, so their scores overstate how they do on new text. RTEB mixes open test sets with private ones only its keepers can run. On 30 November 2026 NVIDIA's downloadable Nemotron 8B ranked first there across both kinds. It averaged 86.1 on the private sets, against 84.9 for Voyage's paid voyage-4-large and 78.4 for the open Qwen3 8B.
- **Source:** Introducing RTEB (October 2025), https://huggingface.co/blog/rteb; Nemotron 3.5 Embed and Rerank, https://arxiv.org/html/2612.02850, Table 2.
- **Kind:** measured, on a leaderboard run partly by MongoDB, which owns Voyage. The table is NVIDIA's own copy of it and partly fills in public scores itself.
- **Current?** A snapshot. Check the live leaderboard, then test on your own documents and questions.
- **Find on page:** "teaching to the test", "ranked first on the RTEB leaderboard"

#### F8. Anthropic sells no embedding model and points to Voyage; its docs give three practical settings
- **Track:** status: current | by: Anthropic, describing Voyage AI | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: embeddings, rag, api, quantization
- **What it says:** The docs name Voyage as one option and say to compare others. Always tell the model whether a text is a question or a document. Storing coarser numbers cuts storage 4 or 32 times, at some loss that the page does not measure. Embeddings can be shortened without redoing the work. Voyage's launch post adds that its four version-4 models are interchangeable, so documents can be embedded once with the large one and questions with a cheap one.
- **Source:** Embeddings, https://platform.claude.com/docs/en/build-with-claude/embeddings, read in full; The Voyage 4 model family (January 2026), https://blog.voyageai.com/2026/01/15/voyage-4.
- **Kind:** documented. Anthropic's page repeating a partner's claims.
- **Current?** Live page as read today.
- **Find on page:** "Anthropic does not offer its own embedding model", "Do not omit input_type", "shared embedding spaces"

#### F9. Search is still weak when finding the right document takes reasoning, though the best systems have more than tripled the 2024 score
- **Track:** status: partly | by: University of Hong Kong, Princeton and others (Hongjin Su and others); survey authors | from: expert | published: 2024-07-16 | checked: 2026-12-28 | shelf: 365d | about: rag, search, embeddings, reasoning, benchmarks | see: I4
- **What it says:** BRIGHT holds 1,384 real questions where the useful document shares little wording with the question, such as the page that explains a coding error. The model that then led the main public leaderboard with 59.0 scored 18.3 here. A May 2026 survey lists later results on BRIGHT: up to 38.1 for a single search and 63.4 for the best many-step system, which first has a model rewrite the question.
- **Source:** BRIGHT, https://arxiv.org/abs/2407.12883, abstract; A Survey of Reasoning-Intensive Retrieval, https://arxiv.org/html/2605.00063, Table 5.
- **Kind:** measured. The benchmark's authors, then a preprint collecting other teams' own scores.
- **Current?** The weakness is smaller but real. The official leaderboard could not be read.
- **Find on page:** "produces a score of nDCG@10 of 18.3 on BRIGHT", "Query Aligner + Retriever"

#### F10. An embedding can be turned back into much of its text, so protect the index like the documents
- **Track:** status: current | by: Cornell (John Morris, Alexander Rush and others) | from: expert | published: 2023-10-10 | checked: 2026-12-28 | shelf: 365d | about: embeddings, privacy, security
- **What it says:** A model trained to guess text from its embedding, correcting itself over several steps, recovered 92% of 32-token inputs exactly. It also pulled full names out of clinical notes. Give stored embeddings the same access and deletion rules as the source files.
- **Source:** Text Embeddings Reveal (Almost) As Much As Text, https://arxiv.org/abs/2310.06816 (EMNLP 2023). Abstract only. The last sentence is this library's advice.
- **Kind:** measured. Two embedding models of 2023, short inputs.
- **Current?** The rate is for short texts. No later result showing embeddings are safe was found.
- **Find on page:** "important personal information (full names)"

#### F11. If a document is too long to send with every piece, Anthropic's course writes each context note from the opening pieces and the ones just before
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: rag, embeddings, long-context
- **What it says:** In contextual retrieval (F4) a model normally reads the whole document to write a note placing each piece in it. When the document does not fit in one prompt, the course sends a few pieces from the start, which often hold a summary, plus those immediately before the piece in question.
- **Source:** Contextual retrieval (Claude with Amazon Bedrock), https://academy.claude.com/courses/claude-with-amazon-bedrock/contextual-retrieval, "Handling Large Documents". Read in full.
- **Kind:** opinion. A course's advice; it does not say how much search quality this gives up.
- **Current?** The idea does not depend on the model, but it is needed less often now that some models read about a million tokens at once. The course is marked as retiring soon.
- **Find on page:** "Chunks immediately preceding the target chunk"

#### F12. Claude can do the reranking itself: give each passage an ID and ask for the best IDs in order
- **Track:** status: current | by: Anthropic (Claude Academy) | from: anthropic | published: undated | checked: 2026-12-28 | shelf: 365d | about: rag, search
- **What it says:** After keyword and embedding results are merged, the question and the candidate passages go to Claude, which picks the most relevant and puts them in order. Asking for short IDs rather than the passages saves waiting for Claude to copy out text. In the lesson's single example this moved the right section above a wrong one. The price is an extra model call, in time and money, on every search.
- **Source:** Reranking results (Claude on Google Cloud), https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/reranking-results. Read in full.
- **Kind:** opinion. A course lesson showing one search, not a test. It does not compare Claude with a purpose-built reranker (F3).
- **Current?** The method still works, but the course is marked as retiring soon. Its sample asks for JSON in the prompt; structured outputs are now the surer way to get it (`Building on the Claude Platform.md`, D5).
- **Find on page:** "through an LLM for intelligent reordering"; "using document IDs instead of asking Claude"

### G. When the found text meets the model

#### G1. Adding found text made two of three leading 2024 models far less willing to say they did not know
- **Track:** status: partly | by: Google and others (Hailey Joren, Cyrus Rashtchian and others) | from: expert | published: 2024-11-09 | checked: 2026-12-28 | shelf: 365d | about: rag, hallucination, accuracy, claude-3.5, gpt-4o, gemini-1.5
- **What it says:** In common test sets much of the retrieved text cannot answer the question, 55.4% of cases in one hard set. Overall, Claude 3.5 Sonnet declined 84.1% of questions without retrieval and 52% with it. Gemini 1.5 Pro fell from 100 to 18.6%, GPT-4o only from 34.4 to 31.2%. More questions were answered correctly too. But when the text did not hold the answer, models often gave a wrong one instead of declining. Checking first whether the text is enough, and how sure the model is, raised accuracy among answered questions by up to 2 to 10%, depending on the model.
- **Source:** Sufficient Context, https://arxiv.org/html/2411.06037 (ICLR 2025). Introduction and results.
- **Kind:** measured. Google researchers, partly on Google's models. A model judged whether text was enough, with 93% accuracy. The page's text does not say which test set the declining rates come from; they appear to be from one where most of the texts did hold the answer, not from the hard set.
- **Current?** The models are two years old. Treat it as a failure to test for, not a current rate. Earlier work found retrieval helps most on rarely read-about subjects and can spoil answers a model already knew (https://arxiv.org/html/2212.10511, 2022 models).
- **Find on page:** "the fraction of abstentions drops to 52%"

#### G2. Models often believed a wrong passage over their own correct knowledge
- **Track:** status: partly | by: Stanford (Kevin Wu, Eric Wu, James Zou) | from: expert | published: 2024-04-16 | checked: 2026-12-28 | shelf: 365d | about: rag, accuracy, claude-3, gpt-4o, gemini-1.5
- **What it says:** The authors altered the answer in the supplied text for 1,294 questions, including drug doses. When the model alone would have been right, GPT-4o still took the wrong value 61% of the time, Gemini 1.5 Flash 49%, Claude 3 Sonnet 40% and Claude 3 Opus 31%. Wildly implausible values were resisted more. A model that was less sure to begin with gave in more often. So check what goes into the store as carefully as what comes out.
- **Source:** ClashEval, https://arxiv.org/html/2404.10198. Setup and Tables 2 and 4 read.
- **Kind:** measured. Answers were altered on purpose, with a common prompt.
- **Current?** Old models. The paper also gives 15.7% for Opus; that appears to count the same errors over all cases, not only those where the model knew the answer. Text planted by attackers is in "Prompt injection, jailbreaks and poisoned data".
- **Find on page:** "overriding their own correct prior knowledge over 60% of the time"

#### G3. Eight legal retrieval set-ups still made unsupported claims, in 8% to 48% of answers
- **Track:** status: current | by: University of Luxembourg (Souvick Das, Sallam Abualhaija, Domenico Bianculli) | from: expert | published: 2026-08 | checked: 2026-12-28 | shelf: 365d | about: rag, hallucination, law, gpt-5, gpt-4
- **What it says:** The authors paired keyword or embedding search with four models on EU data-protection law and a French-language civil code. GPT-5 with keyword search did best, with at least one unsupported claim in 20% of answers on the first and 8% on the second. A small Llama model reached 48%. Counted claim by claim, the best system's rate was only 1 to 2%. Questions built on a false assumption went badly.
- **Source:** How Much Do Legal RAG Systems Still Hallucinate?, https://arxiv.org/html/2608.14210v1. Table 1 and main results read.
- **Kind:** measured. A preprint. The systems were built for the study and are not commercial products.
- **Current?** Newer models were not tested. Commercial legal tools are in "Why models fail", B4.
- **Find on page:** "ranging from less than 10% of responses"

### H. Search, or the whole text

#### H1. In 2024 the whole text beat plain retrieval, and a mix kept most of the quality for much less
- **Track:** status: partly | by: Google DeepMind and University of Michigan (Zhuowan Li, Michael Bendersky and others) | from: expert | published: 2024-07-23 | checked: 2026-12-28 | shelf: 365d | about: rag, long-context, gemini-1.5, gpt-4o | see: H2
- **What it says:** On nine sets of questions about long texts, giving the whole text beat retrieval by 7.6% for Gemini 1.5 Pro and 13.1% for GPT-4o. Over 60% of questions got the same answer either way. So the authors tried retrieval first and sent the whole text only when the model said the pieces were not enough. Quality held, and cost fell 65% for Gemini and 39% for GPT-4o.
- **Source:** Retrieval Augmented Generation or Long-Context LLMs?, https://arxiv.org/html/2407.16833 (EMNLP 2024). Introduction and main results.
- **Kind:** measured. Partly Google researchers on a Google model, against a basic retrieval set-up with no reranker.
- **Current?** Models and prices have changed. A smaller 2026 test points the same way (H2).
- **Find on page:** "LC consistently outperforms RAG in terms of average performance"

#### H2. In 2026, whole manuals beat retrieval 73.1% to 65.4%, at 26 times the cost per question
- **Track:** status: current | by: Miami University and University at Buffalo (Austin Hamilton, Fadel Megahed and others) | from: expert | published: 2026-06-17 | checked: 2026-12-28 | shelf: 365d | about: rag, long-context, pricing, gpt-5.4
- **What it says:** Two small models, GPT-5.4 mini and nano, answered 162 safety questions about three factory machines. Loading all three manuals each time cost about 12 cents a question, against under half a cent for OpenAI's built-in search. Neither reached a level most would accept for safety work.
- **Source:** The Token Tax of Epistemic Accuracy, https://arxiv.org/html/2606.20898. Method, accuracy and cost sections read. The last sentence is this library's view.
- **Kind:** measured. A preprint, graded by GPT-5 Pro. The grader marked some honest "cannot tell from the manual" answers as wrong.
- **Current?** The newest direct test found. It used neither frontier models nor a reranker, and does not say what caching would save. Anthropic's 2024 advice was to skip retrieval below about 200,000 tokens and cache the text ("Files, memory and organization", D3); that line was the window size of the time.
- **Find on page:** "73.1% vs. 65.4% for semantic RAG"

### I. Letting an agent search

#### I1. [Partly overtaken July 2026, see I2] Cursor measured a 12.5% gain in answers from adding embedding search to text search
- **Track:** status: partly | by: Cursor (Stefan Heule, Emily Jia, Naman Jain) | from: outside | published: 2025-11-06 | checked: 2026-12-28 | shelf: 365d | about: search, embeddings, coding-agents | see: I2
- **What it says:** On Cursor's own questions about codebases, agents with both tools were 12.5% more accurate on average than with text search alone (6.5 to 23.5%, depending on the model). With real users the effect was much smaller: the share of code they kept rose 0.3%, and 2.6% in projects of 1,000 files or more.
- **Source:** Improving agent with semantic search, https://cursor.com/blog/semsearch. Read in full.
- **Kind:** measured. The maker testing its own feature on a private benchmark.
- **Current?** A real result for late-2025 models. Cursor has since dropped the feature.
- **Find on page:** "12.5% higher accuracy in answering questions"

#### I2. Cursor dropped its embedding index in July 2026, saying newer models search well enough without it
- **Track:** status: current | by: Cursor (staff on its forum) | from: outside | published: 2026-07-21 | checked: 2026-12-28 | shelf: 120d | about: search, embeddings, coding-agents, rag | see: I1
- **What it says:** Staff wrote that models had become very good with grep, which finds exact text, and the older embedding search was "rapidly no longer helping in a meaningful way". Agents now use a fast text index kept on the user's machine and read files, trying several likely words at once, which Cursor says its tests show works well. Cursor no longer stores embeddings of users' code. One user objected that looking for an idea gets worse when you do not know what it is called.
- **Source:** What do you think about Cursor removing the codebase indexing settings?, https://forum.cursor.com/t/what-do-you-think-about-cursor-removing-the-codebase-indexing-settings/165899. The thread opened on 16 July; staff replied on 21 and 22 July. Opening and replies read.
- **Kind:** reported. A company explaining its own change, with no numbers.
- **Current?** Yes. It applies to code, where names are exact and files are local.
- **Find on page:** "rapidly no longer helping in a meaningful way"

#### I3. On questions about old chats, whether text or embedding search won depended on the program around the model
- **Track:** status: current | by: PwC (Sahil Sen and others) | from: expert | published: 2026-05-14 | checked: 2026-12-28 | shelf: 365d | about: search, embeddings, agents, harness, rag, opus-4.6, haiku-4.5, gpt-5.4, gemini-3.1
- **What it says:** In a first experiment, ten pairings of model and agent program answered 116 questions. Text search won every time when results came straight back, by 2 to 23 points. When results were saved to a file that the model had to open, embedding search won half. One GPT-5.4 set-up fell from 93.1 to 55.2% through that change alone. Opus 4.6 scored 93.1% in the authors' own program and 76.7% in Claude Code. In a second experiment, which gave each question more and more unrelated chats, embedding search won five of nine pairings at the largest size.
- **Source:** Is Grep All You Need?, https://arxiv.org/html/2605.15184. Both experiments and limitations read.
- **Kind:** measured. A preprint with few questions, whose answers are often exact words.
- **Current?** Read it cautiously. The two experiments do not agree on the same pairing: Claude Code with Opus and text search scored 76.7% in the first and 94.0% on the full chats in the second. The authors do not claim that text search wins in general.
- **Find on page:** "We do not claim that grep", "finishes at 94.0% at full"

#### I4. Agents using command-line tools on raw files beat an embedding search tool, until the collection grew
- **Track:** status: current | by: Zhuofeng Li, Jimmy Lin, Wenhu Chen, Yejin Choi and others | from: expert | published: 2026-05-03 | checked: 2026-12-28 | shelf: 365d | about: search, rag, agents, benchmarks, sonnet-4.6, claude-code
- **What it says:** On BrowseComp-Plus, hard research questions over 100,000 documents, Claude Sonnet 4.6 scored 69.0% with an embedding search tool. With only file and text tools, in Claude Code, it scored 80.0%, for 29% less money. A closer look at a smaller agent suggests the gain came less from finding more documents than from working more closely with those it found. Doubling the collection cut accuracy by 13.6 points and more than doubled cost and waiting time. At 400,000 documents accuracy was 37.5%, and 20 of 100 questions ran out of allowed steps.
- **Source:** Beyond Semantic Similarity, https://arxiv.org/html/2605.05242. Main results and the test of collection size read.
- **Kind:** measured. A preprint. The size test used 100 of the questions and only the command-line agent, so it does not show how embedding search would have done.
- **Current?** New. It supports file search at about 100,000 documents. Using an index beyond that is a reasonable guess, not something the paper tested.
- **Find on page:** "improves accuracy from 69.0% to 80.0%", "accuracy falls to 37.5%"

#### I5. A frontier model with only text search matched a tuned search pipeline, but took about five times as long
- **Track:** status: current | by: Kapa (Finn Bauer) | from: outside | published: 2026-10-02 | checked: 2026-12-28 | shelf: 120d | about: search, rag, embeddings, agents, gpt-6.1, business
- **What it says:** On 1,000 real company questions, GPT-6.1 Sol with text search scored 0.61, the same as Kapa's tuned pipeline, which took 3.3 seconds against 13 to 17. The agent cost about 17 cents a question and returned about 40,000 tokens, only one piece in 25 of them needed. A smaller model with the same tool (0.54) lost to a fixed pipeline that splits the question and reranks (0.56). Kapa's own search agent scored best, 0.65 in about five seconds.
- **Source:** Benchmarking retrieval for agents on messy real-world company knowledge, https://www.kapa.ai/blog/company-knowledge-bench. Read in full.
- **Kind:** measured. A search company that built all seven systems and the private benchmark, labeled by AI agents tuned to match 170 human-labeled cases. Scores are for finding the right pieces, not for answers.
- **Current?** Recent. The speed and cost gap is likely to matter more than the scores.
- **Find on page:** "nothing but grep matches a tuned modern retrieval pipeline"

#### I6. Small models can be trained to be good searchers
- **Track:** status: current | by: University of Illinois and others (Bowen Jin and others); Chroma (Hammad Bashir, Kelly Hong and others) | from: expert | published: 2026-03-26 | checked: 2026-12-28 | shelf: 365d | about: rl, rag, search, agents, subagents, open-weights, qwen
- **What it says:** Search-R1 (2025) rewarded a model only for a right final answer while letting it search in the middle of its thinking. Its scores were on average 20% higher than other retrieval set-ups with a 3-billion-parameter model and 24% higher with a 7-billion one (relative gains, not points). Chroma's Context-1 (20 billion parameters, free to download) works as a helper to a bigger model: it searches, throws out what is irrelevant and returns a ranked list. Chroma reports search quality comparable to frontier models at up to 10 times the speed, most clearly when four copies run together.
- **Source:** Search-R1, https://arxiv.org/html/2503.09516, abstract and section 4.4; Chroma Context-1, https://www.trychroma.com/research/context-1, read in part.
- **Kind:** measured. Each method's makers. Chroma sells a search database, and part of its test came from its own generator.
- **Current?** Search-R1's summary page still says 41% for the larger model; the full text's abstract and results say 24%. The frontier models in Chroma's test are from early 2026.
- **Find on page:** "24% and 20% average relative improvement", "retrieval performance comparable to frontier-scale LLMs"

### J. Graphs and wikis

#### J1. Knowledge graphs help with questions about a whole collection or several linked facts, not with simple lookups
- **Track:** status: current | by: Microsoft (Darren Edge and others); Haoyu Han and others; Zhishang Xiang and others | from: expert | published: 2024-04-24 | checked: 2026-12-28 | shelf: 365d | about: rag, search, benchmarks | see: J2
- **What it says:** No single passage states the main themes of a collection, so plain retrieval cannot find them. GraphRAG has a model draw out people, things and links, group them, and summarize each group in advance. Microsoft reported fuller and more varied answers to such questions. Two outside comparisons found plain retrieval as good or better for single facts and details, and graphs ahead when several facts must be linked. Graphs built by a model miss things: about a third of the answers were absent from the graph on two test sets. With Microsoft's whole-collection method, prompts reached 40,000 tokens.
- **Source:** From Local to Global, https://arxiv.org/abs/2404.16130, abstract; RAG vs. GraphRAG, https://arxiv.org/html/2502.11371; When to use Graphs in RAG, https://arxiv.org/html/2506.05690. Main findings read in both.
- **Kind:** measured. Microsoft on its own method, then two preprints, mostly on small and mid-size models.
- **Current?** The split by question type holds. The size of the gain is in doubt (J2).
- **Find on page:** "RAG fails on global questions", "complementary behaviors rather than a consistent winner", "comparable to or outperforms GraphRAG in simple fact retrieval"

#### J2. The reported lead of graph retrieval shrank or vanished once bias in the AI judges was controlled
- **Track:** status: current | by: Qiming Zeng and others; Haoyu Han and others | from: expert | published: 2025-05-31 | checked: 2026-12-28 | shelf: 365d | about: rag, judges, evals, gpt-5.4
- **What it says:** These systems are often compared by asking a model which of two answers is better. Swapping the order moved win rates by over 30 points, and an answer 25 tokens longer could move them by over 50. Repeating the test could reverse the result. With these controlled, and with questions tied more closely to the documents, one graph method that had won 72 to 28 came out slightly behind plain retrieval, and the best kept a modest lead, mostly under 10 points. The second team found the order effect weaker but still there with GPT-5.4 as judge.
- **Source:** How Significant Are the Real Performance Gains?, https://arxiv.org/html/2506.06331; RAG vs. GraphRAG, https://arxiv.org/html/2502.11371, section 5.3.
- **Kind:** measured. Two preprints. The first used GPT-4o mini to write and judge the answers, on three datasets.
- **Current?** Applies to any comparison judged this way. Fair judging is in "Judging subjective work".
- **Find on page:** "performance gains become much more moderate or even vanish", "reversing the order of presented summaries"

#### J3. Karpathy: have the model keep a wiki of your sources instead of looking up fragments each time
- **Track:** status: current | by: Andrej Karpathy | from: expert | published: 2026-04-04 | checked: 2026-12-28 | shelf: 365d | about: rag, search, memory, agents
- **What it says:** Ordinary retrieval pieces the knowledge together again at every question. He has the model read each new source once, fold it into linked pages, note contradictions and check from time to time for stale claims. The raw sources stay unchanged. An index file is enough to find things at about 100 sources and hundreds of pages; beyond that, add search.
- **Source:** llm-wiki, https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f. The note read, comments skimmed.
- **Kind:** opinion. A personal practice, not measured. He joined Anthropic the following month ("Experts at Anthropic", A8).
- **Current?** Popular, but no controlled comparison with retrieval was found. The risk is that the model's own mistakes become the source.
- **Find on page:** "works surprisingly well at moderate scale"

## Not covered

- Whole text against retrieval on late-2026 frontier models with million-token windows, with caching counted. The newest test found used small models (H2).
- Whether trained-in facts are still hard to use in large current models. B2, B3 and B4 are all on small or older ones.
- What tuning costs in total, including labeling and upkeep. None of the business cases counts it.
- Independent checks of Bridgewater's, Fin's and Cursor's claims.
- How often citations in retrieval-based answers support what they are attached to, measured by outsiders. See "Accuracy, invention and sources" and "Why models fail".
- Other tuning services (Thinking Machines' Tinker, Together, Fireworks, Amazon's own models), their prices, and Microsoft's retirement dates for tuned OpenAI models.
- Searching pictures, charts and scanned pages; see "Seeing - images, documents and screens".
- New Cohere and Google embedding and reranking models were seen only in search results.
