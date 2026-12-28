# Transformers, tokens and context windows

How a language model reads and writes: how text is cut into tokens, how attention lets tokens use each other, how the next token is picked, how much text fits, and why long inputs go wrong. Managing a long chat with Claude is in "Long chats and context"; what the circuits inside are doing is in "Anthropic interpretability research"; designs that may replace the transformer are in "New architectures and continual learning"; making models cheaper to run is in "Making models cheaper, smaller and faster".

## In short

As of 2026-12-28.

- **One design did it.** The transformer (2017) first beat the best translation systems at a fraction of their training cost, because it reads all positions at once instead of one after another (A1). Its core idea, attention, lets each token fetch information from other tokens (A2). A chat is the same thing underneath: one long run of tokens that the model keeps continuing (A3).
- **Models see tokens, not words or letters.** A token is a word or piece of one, chosen by how often it appears in training text (B1). Cost, speed and room are all counted in tokens, so recount when you change models: Claude models from Opus 4.7 on use about 30% more tokens for the same text than earlier ones (B2). Many other languages take more tokens than English: Swedish took 32 to 68% more on twelve recent models from nine labs (B3).
- **"It can't count letters because of tokens" is only partly true.** In the largest test found, how words are cut into tokens was linked to trouble saying where a letter sits inside a word, but explained little about counting errors (B5).
- **Setting temperature to 0 is no longer the way to get repeatable answers.** Claude's newest API version rejects the setting, Claude 4.7 and later models accept only the default of 1 on the older version, and Google's Interactions API ignores it for its newer models (C3). Even where it works, the same prompt can give different answers because of how servers group requests (C4). Give clear rules in the prompt, and test on several runs.
- **Million-token windows are now normal, but not free.** Claude, GPT-6 and Gemini 4 all offer about 1M tokens. Long prompts cost more per token on Haiku 5.5 (over 100,000 tokens) and on OpenAI's GPT-6 models (over 272,000) (D3). To make long inputs cheaper, the newest open models in one expert's gallery use full attention in only some layers, or in none (D5). Whether that costs ability is an open question (D7).
- **The best models can find one planted fact in a long input almost every time. Working through connected facts is harder, and results vary widely by model.** In Google's own tests, GPT-6 Astra fell from 98.7% on graph problems up to 128K tokens to 71.8% on ones from 256K to 1M; Claude Opus 5.5 fell from 90.6% to 66.8%. Google's own best model, Gemini 4 Carbon, later scored 96.2% on the long set (E1). The longer problems may also be harder, so length is not proven to be the only cause. Progress is fast: Anthropic's score on its 1M version of this test went from 16.3% to 79.4% between Opus 4.6 and Mythos 5 (E2).
- **Ignore "needle in a haystack" scores.** Fetching one planted sentence says little about real use (E4, E5). Two things make a long input harder: evidence that is spread out, though the measured effect was small (E6), and text that looks relevant but is wrong (E7).
- **What to do.** Put in what the task needs and leave out look-alike material; in a test of three open models, most of the harm came from the first 10% of misleading passages (E7). But don't cut blindly: chopping the middle out of a prompt often deletes the answer (E8). For long jobs, have the model keep summaries and look things up in files. In one 2026 study, two strong models stayed within about 4 points of their full-history scores that way with 48K tokens of room or less, though many of its tasks were not very long to begin with (E13). For advice on where to put documents and when to start fresh, see "Long chats and context".
- **Nobody has shown why long inputs hurt.** Stretched attention, few long training examples, distraction and distance itself are all proposed (E9, E10, and "Long chats and context", 2). Old rules such as "the middle gets lost" come from 2023 models and have not always been reproduced, though a 2026 Anthropic paper still saw the effect in one task (E11, E12).

## Where sources disagree

**Is the million-token window solved?** Anthropic's March 2026 launch post said Opus 4.6 and Sonnet 4.6 keep their accuracy across the whole window ("Long chats and context", 5). Its live documentation says accuracy falls as tokens grow ("Long chats and context", 1), and its own system card shows Opus 4.6 at 61.1% on one 256K test and 16.3% on the 1M version (E2). OpenAI reports GPT-6 Astra at 96.3% on inputs of 512K to 1M tokens on picking out one passage among look-alikes (E3), while Google measured the same model at 71.8% on tracing links through a graph of 256K to 1M tokens (E1). These can all be true: they are different tasks, run by different companies. An outside group running the same tasks at every length on current models would settle it. None was found.

**Why do long inputs hurt?** Anthropic points to attention stretched over too many pairs, few long examples in training, and stretched position signals. It did not test these causes in that post ("Long chats and context", 2). Yufeng Du and co-authors found losses even when the filler was hidden from attention, which suggests distance itself matters (E10). Others blame misleading text (E7) or scattered evidence (E6). Chroma, which popularized the term "context rot", says it cannot explain it (E9). The causes may add up. Repeating the hidden-filler test on a current large model would help most.

**Is the middle of the input a weak spot?** Nelson Liu and co-authors said yes in 2023 (E11). Blerta Veseli and co-authors found it holds mainly while the window is under half full. A 2026 reproduction on two small models, and Chroma's test, did not find it (E12). All used models since overtaken. A May 2026 Anthropic paper did find detection weakest in the middle of very long transcripts, on a different task ("Long chats and context", 3).

**Should you keep the whole history or shorten it?** Peter Belcak and co-authors found strong models lose little when they repeatedly summarize and start again (E13). Shubhra Mittal found that shortening the context made things worse (E14). The setups differ: in the first, strong 2025 and 2026 models wrote their own summaries and could reread files; in the second, nine models, including three small older commercial ones, had their history cut for them in artificial tasks. How it is shortened probably decides.

**Do efficient forms of attention lose something?** Youlong Ding proves a limit for sparse attention on an artificial function, and suggests it is why open models stalled (D7). MiniMax first rejected one cheaper kind of attention, partly on test results, then used a different kind in every layer of a later model (D6). Head-to-head training runs at large scale, scored on real tasks, would settle it.

**Should tokenizers go?** Albert Gu says yes: hand-built steps tend to lose to learned ones. He reports that most people he asked call tokenizers ugly but a "necessary evil" (B6). Research models without them have matched token-based ones up to 8 billion parameters. A test at frontier size would settle it.

**Do clever sampling methods help?** The authors of min-p said it beat older methods. Rylan Schaeffer and co-authors re-analyzed the data and found no advantage once each method was tuned equally, while saying more research is needed (C2). It matters only for open models you run yourself.

## Findings

### A. The design: how a model reads and writes

#### A1. The transformer beat the best translation systems of 2017 at a small fraction of their training cost
- **Track:** status: history | by: Google (Ashish Vaswani and others) | from: expert | published: 2017-06-12 | checked: 2026-12-28 | shelf: never | about: transformers, history
- **What it says:** Earlier models read text one word after another, which made training slow. This paper dropped that and used only attention, so all positions can be processed side by side. On a standard English-to-German test it scored 28.4 BLEU (a measure of closeness to human translations), more than 2 points above the previous best. The large model trained in 3.5 days on eight graphics chips. Models built on this design now write, code and solve research problems; see "Timeline of AI".
- **Source:** Attention Is All You Need, https://arxiv.org/abs/1706.03762. Abstract and results read.
- **Kind:** measured. The founding paper, testing its own design on translation and sentence parsing.
- **Current?** A true record. The layout has changed since: today's chat models keep only the half that generates text.
- **Find on page:** "training for 3.5 days on eight GPUs"

#### A2. Attention works by matching what one token is looking for against what every other token offers
- **Track:** status: current | by: Google (Ashish Vaswani and others) | from: expert | published: 2017-06-12 | checked: 2026-12-28 | shelf: never | about: transformers, neural-networks
- **What it says:** Each token gets three lists of numbers: a query (what it is looking for), a key (what it offers) and a value (what it passes on). The query is compared with every key. The matches are turned into weights that add up to one, and the values are mixed in those proportions. Several of these "heads" run side by side, eight in the original. When a model writes, a mask stops each position from seeing later ones, so it can only use what came before.
- **Source:** Attention Is All You Need, https://arxiv.org/html/1706.03762v7, section 3.2. Read the method sections.
- **Kind:** documented. The authors describing their design.
- **Current?** Still the core idea in large language models, though many now look at only part of the text in some layers (D5).
- **Find on page:** "prevent positions from attending to subsequent positions"

#### A3. A chat model does not hold a conversation; it continues one sequence of tokens with markers for who spoke
- **Track:** status: current | by: Hugging Face | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: transformers, tokens, prompting
- **What it says:** All models of this type do one thing: continue a sequence of tokens. A chat is turned into a single sequence, often with special control tokens that mark the user, the assistant and the end of a message. Further training on data in that format teaches the model to behave like an assistant. Each model has its own format, and two models made from the same base can use different ones.
- **Source:** Chat templates, https://huggingface.co/docs/transformers/chat_templating. Opening sections read.
- **Kind:** documented. The maker of a widely used open library, describing open models.
- **Current?** Live documentation read on 28 December 2026. Closed labs do not publish their formats in full, but the principle is the same.
- **Find on page:** "The chat is still just a sequence of tokens"

#### A4. Layers share a running record for each token: attention moves information between tokens, and other layers add patterns learned in training
- **Track:** status: current | by: Anthropic (Nelson Elhage, Neel Nanda, Catherine Olsson, Chris Olah and others) | from: anthropic | published: 2021-12-22 | checked: 2026-12-28 | shelf: never | about: transformers, interpretability
- **What it says:** Every layer reads from a running list of numbers kept for each token, called the residual stream, and adds its result back. An attention head copies information from one token's record to another's. It does two mostly separate jobs: deciding where to look, and deciding what to move. Between attention layers sit feed-forward layers, which hold about two-thirds of the parameters in a standard transformer. A 2020 study found that they act like a memory: each unit responds to a kind of text pattern and pushes the prediction toward words that tend to follow it.
- **Source:** A Mathematical Framework for Transformer Circuits, https://transformer-circuits.pub/2021/framework/index.html. Read in part. Also Transformer Feed-Forward Layers Are Key-Value Memories (Mor Geva and others), https://arxiv.org/abs/2012.14913. Abstract only.
- **Kind:** measured. Anthropic worked with toy models of two layers or fewer, without feed-forward layers; the second paper dates from 2020.
- **Current?** The description of the arithmetic holds for standard transformers. What real, large models do with it belongs to folder 11.
- **Find on page:** "The fundamental action of attention heads is moving information", "operate as key-value memories"

#### A5. Models learn from their own prompt partly through heads that spot a repeat and copy what came next
- **Track:** status: partly | by: Anthropic (Catherine Olsson and others) | from: anthropic | published: 2022-03-08 | checked: 2026-12-28 | shelf: 365d | about: transformers, interpretability
- **What it says:** An "induction head" finds an earlier appearance of the current token, looks at what followed it, and predicts that again. After "A B ... A" it guesses "B". Across 34 models, these heads formed in a short phase early in training, just as the ability to learn from the prompt appeared. Removing them from small attention-only models took away much of that ability.
- **Source:** In-context Learning and Induction Heads, https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html. Arguments and evidence table read.
- **Kind:** measured. Anthropic on its own research models.
- **Current?** Strong evidence for small models. The authors call their case for large models circumstantial, and later work was not checked. Follow-ups belong to folder 11.
- **Find on page:** "induction heads might constitute the mechanism for the actual majority"

#### A6. Attention ignores word order unless position is added, and most models now do that by rotating queries and keys
- **Track:** status: current | by: Zhuiyi Technology (Jianlin Su and others); survey by Sebastian Raschka | from: expert | published: 2021-04-20 | checked: 2026-12-28 | shelf: 365d | about: transformers, long-context, architectures
- **What it says:** The 2017 design added a fixed pattern of waves to each token so the model could tell positions apart. Rotary position embedding (RoPE) instead turns each query and key by an angle that depends on its position, so a match depends on how far apart two tokens are. A November 2026 count of open models found RoPE in every standard attention layer is still the most common choice. A growing number leave it out of some layers, and most that use it now rotate only part of each query and key.
- **Source:** RoFormer, https://arxiv.org/abs/2104.09864. Abstract only. Survey: Understanding Positional Embeddings in Modern LLMs (15 November 2026), https://magazine.sebastianraschka.com/p/understanding-positional-embeddings, section 6.4. Read in part.
- **Kind:** measured by the method's authors; the survey is one expert's count of open models.
- **Current?** Raschka expects RoPE to stay the main method in 2027. Closed labs do not say what they use.
- **Find on page:** "encodes the absolute position with a rotation matrix", "using RoPE in every softmax attention layer is still the most common"

#### A7. Models park spare attention on the first few tokens, and throwing those away breaks them
- **Track:** status: partly | by: MIT, Meta and others (Guangxuan Xiao, Song Han and others) | from: expert | published: 2023-09-29 | checked: 2026-12-28 | shelf: 365d | about: transformers, long-context
- **What it says:** Attention weights must add up to one, so when nothing earlier is useful the weight still has to go somewhere. It tends to land on the first tokens, whatever they say. A model that keeps only recent text falls apart once those first tokens are dropped. Keeping just four of them plus the recent text let several models run steadily over 4 million tokens. Steady here means fluent, not remembering what was dropped.
- **Source:** Efficient Streaming Language Models with Attention Sinks, https://arxiv.org/html/2309.17453v4. Introduction and section 3 read.
- **Kind:** measured. The method's authors, on open models of 2023.
- **Current?** Shown on 2023 models with full attention. Not checked on the mixed designs of 2026 (D5).
- **Find on page:** "requires attention scores to sum up to one"

### B. Tokens: how text gets in

#### B1. Tokens are word pieces found by repeatedly gluing together the pair that appears most often
- **Track:** status: current | by: University of Edinburgh (Rico Sennrich, Barry Haddow, Alexandra Birch) | from: expert | published: 2015-08-31 | checked: 2026-12-28 | shelf: never | about: tokens, history
- **What it says:** The method, byte pair encoding, starts from single characters. It finds the two neighbours that occur together most often in a large text, merges them into one new piece, and repeats until the list is long enough. Common words end up as one piece and rare words as several, so no word is ever unknown. The list is fixed before the model is trained, and the text it is built from decides which languages and kinds of text get short codes.
- **Source:** Neural Machine Translation of Rare Words with Subword Units, https://arxiv.org/pdf/1508.07909, section 3.2. The last point is from The Nordic token tax (B3).
- **Kind:** measured. The paper that brought the method to language models, tested on translation.
- **Current?** Still the usual family of methods. Designs that skip it are at the research stage (B6).
- **Find on page:** "open-vocabulary translation"

#### B2. Claude models since Opus 4.7 count about 30% more tokens for the same text, so old estimates are wrong
- **Track:** status: current | by: Anthropic; outside measurement by Simon Willison | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: tokens, pricing, limits, api, claude-lineup, opus-4.7
- **What it says:** Claude 4.7 and later models use a newer tokenizer. The same text gives roughly 30% more tokens than before, depending on content. Anthropic puts 1M tokens at about 555,000 words now, against 750,000 on older models. Its Opus 5.6 migration guide says up to about 35% more. Comparing Opus 4.7 with 4.6, Willison measured 46% more on one long system prompt but 8% more on a text-heavy PDF. So compare models by cost per document, not price per token, and recount before assuming something fits.
- **Source:** Token counting, https://platform.claude.com/docs/en/build-with-claude/token-counting.md; Models overview, https://platform.claude.com/docs/en/models/overview.md; Opus 5.6 migration guide, https://platform.claude.com/docs/en/models/opus-5-6/migration-guide.md; Claude Token Counter (20 April 2026), https://simonwillison.net/2026/Apr/20/claude-token-counts/. Relevant sections read.
- **Kind:** documented, plus one person's small test.
- **Current?** In the live documentation on 28 December 2026. How to count tokens is in "Building on the Claude Platform", C10.
- **Find on page:** "approximately 30 percent more tokens", "1M tokens is roughly 555k words", "1.46x the number of tokens"

#### B3. The newest models still charge 30% or more extra for Nordic languages and French
- **Track:** status: current | by: Klang (Niklas Silfverström); Thomas Serval | from: outside | published: 2026-11-02 | checked: 2026-12-28 | shelf: 120d | about: tokens, pricing, frontier-lineup, inequality
- **What it says:** Klang sent the same 3,000 sentences to twelve models from nine labs, including Claude Opus 5.5, GPT-6.1 and Gemini 4, and counted billed tokens. On encyclopedia-style text, Swedish took 32 to 68% more than English and Finnish 56 to 100% more. The Swedish text had about the same number of letters, so the study puts that gap down to the tokenizers. One built for Nordic text needed only about 5% more for Swedish. A separate study of seven tokenizers, including Claude's current one and some from older open models, found French took 31 to 58% more. Not every language pays: Simplified Chinese ranged from 5% fewer to 40% more.
- **Source:** The Nordic token tax, https://research.klang.ai/papers/the-nordic-token-tax. Read in full. Also The Invisible Language Tax (30 September 2026), https://arxiv.org/abs/2609.39001. Abstract only.
- **Kind:** measured. A company's own study; it argues for local AI models. The French paper presents its author's own tokenizer.
- **Current?** Covers the models of autumn 2026. Token counts are not prices: a model with more tokens can still be cheaper per page.
- **Find on page:** "charges 30% or more extra", "French requires 31% to 58% more tokens"

#### B4. For some languages and scripts the same content takes 5 to 15 times as many tokens
- **Track:** status: partly | by: University of Oxford (Aleksandar Petrov and others); Johin Johny Arimbur and others | from: expert | published: 2023-05-17 | checked: 2026-12-28 | shelf: 365d | about: tokens, pricing, inequality, bias
- **What it says:** A 2023 study found token counts for the same text differing by up to 15 times between languages. A November 2026 study of nine public tokenizers looked at 25 languages of India. With GPT-4o's tokenizer, Hindi took 1.57 times the tokens of English, Odia 5.01 times, and Santali in its own script 13.7 times. An Indian-built tokenizer stayed under 2.6 times for all of them. Speakers of these languages pay more, wait longer and fit less in.
- **Source:** Language Model Tokenizers Introduce Unfairness Between Languages, https://arxiv.org/abs/2305.15425; The Indic Token Tax in 2026, https://arxiv.org/abs/2611.13058. Abstracts only.
- **Kind:** measured. Two academic papers; the high figures are worst cases, not averages.
- **Current?** The tokenizers named in the 2026 abstract are public ones, several from older models. Claude's is not among them. Klang says OpenAI's newest models still use the 2024 tokenizer (B3).
- **Find on page:** "differences up to 15 times in some cases", "13.7 times for Santali"

#### B5. Tokens explain some spelling and arithmetic slips, but not most counting mistakes
- **Track:** status: partly | by: Omri Uzan and Yuval Pinter; Iyad Ait Hou and others | from: expert | published: 2025-08-04 | checked: 2026-12-28 | shelf: 365d | about: tokens, accuracy
- **What it says:** The popular view, put well by Andrej Karpathy, is that many odd failures come from models seeing chunks instead of letters. The evidence is mixed. On a large set of letter tasks, how a word was split barely predicted counting errors; word length and the true count mattered more. Tokens did matter for finding where a letter sits in a word: the longer the token holding the letter, the worse models did. In a 2026 test of seven open models counting list items, words split into more pieces were no harder, and the right count could usually still be read from the model's internal state when its answer was wrong. For arithmetic, older GPT models did much better when commas grouped digits from the right.
- **Source:** CharBench, https://arxiv.org/abs/2508.02591; List Counting Failures Are Not One Phenomenon, https://arxiv.org/abs/2609.22230; Tokenization counts, https://arxiv.org/abs/2402.14903. Mostly abstracts. Karpathy's notes, https://raw.githubusercontent.com/karpathy/minbpe/master/lecture.md, read in part.
- **Kind:** measured. CharBench is peer reviewed and covers open and commercial models of 2025; the list-counting paper is a preprint on open models; the arithmetic paper used GPT-3.5 and GPT-4. One 2026 preprint (https://arxiv.org/abs/2601.09089) still calls letter failures rooted in tokens.
- **Current?** No test of late-2026 frontier models was found. For exact counts, have the model run code.
- **Find on page:** "tokenization properties are weakly correlated with correctness", "does not make counting harder on our benchmark"

#### B6. Models that read raw bytes have matched token-based ones in research, but nobody has shown it at frontier size
- **Track:** status: current | by: Meta (Byte Latent Transformer); Carnegie Mellon and Cartesia (Sukjun Hwang, Brandon Wang, Albert Gu) | from: expert | published: 2024-12-13 | checked: 2026-12-28 | shelf: 365d | about: tokens, architectures
- **What it says:** Meta's model groups bytes into larger patches where the next byte is easy to guess. It reported matching token-based models in studies up to 8 billion parameters. H-Net learns for itself where to cut the text. Given the same computing and data, it beat a strong token-based transformer, with bigger gains for Chinese, code and DNA. Gu wants tokenizers gone, while noting that they shorten text about fivefold and "just work, for the most part".
- **Source:** Byte Latent Transformer, https://arxiv.org/abs/2412.09871; Dynamic Chunking for End-to-End Hierarchical Sequence Modeling, https://arxiv.org/abs/2507.07955. Abstracts only. Gu's view: https://goombalab.github.io/blog/2025/tradeoffs, read in part.
- **Kind:** measured, by the designs' own authors. Gu builds a rival to the standard transformer.
- **Current?** No frontier model without tokens was found.
- **Find on page:** "matches tokenization-based LLM performance at scale", "outperforms a strong Transformer language model operating over BPE tokens"

### C. How the next token is picked

#### C1. Always taking the likeliest word gives dull, looping text, so models draw at random from the likely ones
- **Track:** status: partly | by: University of Washington and Allen Institute (Ari Holtzman and others) | from: expert | published: 2019-04-22 | checked: 2026-12-28 | shelf: 365d | about: transformers, inference
- **What it says:** A model gives every possible next token a probability, and a separate rule picks one. Hunting for the most probable text gave bland repetition. Drawing from the whole list gave nonsense, because the long tail of unlikely tokens is unreliable. The paper's fix, top-p, draws only from the smallest group of tokens whose probabilities add up to p. A second common control, temperature, sets how far the draw strays from the likeliest token.
- **Source:** The Curious Case of Neural Text Degeneration, https://arxiv.org/html/1904.09751v2. Introduction and section 3 read.
- **Kind:** measured, on GPT-2.
- **Current?** Drawing at random is still standard. The size of the looping problem was measured on a 2019 model, and big labs are removing these controls (C3).
- **Find on page:** "maximization is an inappropriate decoding objective for open-ended text generation"

#### C2. On open models, high temperature can cost 17 to 38 points, and no clever sampling rule clearly beats the rest
- **Track:** status: partly | by: Francesco La Rosa; Rylan Schaeffer, Joshua Kazdan and Yegor Denisov-Blanch | from: expert | published: 2026-09-14 | checked: 2026-12-28 | shelf: 365d | about: inference, evals, open-weights
- **What it says:** Raising temperature from 0.7 to 1.3 cost six of thirteen open models 17 to 38 points on a hard knowledge test. The other seven lost at most 10. The losses came from answers that never ended or never stated a result. Rules that drop unlikely tokens helped mainly where heat already did harm. A 2025 re-analysis of one such rule, min-p, found that a third of the human ratings had been left out of the original paper, and that it had no edge once each method was tuned equally. The original authors added the missing ratings and ran a new human study; the critics say that also shows no advantage, and that more research is needed.
- **Source:** Temperature Fragility, https://arxiv.org/abs/2609.15476. Abstract only. Min-p, Max Exaggeration, https://arxiv.org/html/2506.13681v2. Main sections read.
- **Kind:** measured. The min-p dispute was read only from the critics' side.
- **Current?** The temperature result is recent, but covers open models only. The min-p authors' own reply was not read. If answers ramble, lower the temperature before trying anything clever.
- **Find on page:** "lose 17 to 38 accuracy points", "all samplers perform roughly the same once given the same amount"

#### C3. Claude and Gemini have taken temperature and top-p away from developers
- **Track:** status: current | by: Anthropic; Google | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: api, claude-lineup, google, nondeterminism, prompting
- **What it says:** In Claude's API version 2026-10-21, sending temperature, top_p or top_k returns an error on every model. On the older version, Claude 4.7 and later models accept only the default values, while Opus 4.6 and some other older models still take others. Google deprecated the same settings from Gemini 3.5 Flash through all Gemini 4 models. Its Interactions API accepts normal temperature and top_p values and silently ignores them, so old code can seem to work while the setting does nothing; top_k or out-of-range values return an error. Google says to write explicit rules in the system instruction instead. Anthropic says no other setting replaces a lowered temperature.
- **Source:** Thinking configuration, https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration.md, "Sampling parameters"; Migrating to API version 2026-10-21, https://platform.claude.com/docs/en/api/migration-2026-10-21.md; What's new in Gemini 3.6 Flash, https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.6.md.txt. Sections read.
- **Kind:** documented. Each company on its own product.
- **Current?** Live on 28 December 2026. Rules for older Claude API versions are in "Building on the Claude Platform", B9.
- **Find on page:** "Not accepted in API version", "silently ignores in-range"

#### C4. Even at temperature 0, one prompt gave 80 different answers, because results depend on how busy the server is
- **Track:** status: current | by: Thinking Machines Lab (Horace He and others) | from: expert | published: 2025-09-10 | checked: 2026-12-28 | shelf: 365d | about: nondeterminism, inference, evals
- **What it says:** Computers round numbers, so adding them in a different order gives slightly different results. On a server, the order depends on how many requests are handled together. Asking a large Qwen model the same question 1,000 times at temperature 0 gave 80 different answers, all identical for the first 102 tokens. With code rewritten to ignore the group size, all 1,000 matched. In a separate small speed test, the fixed version took 42 seconds against 26, after some tuning (55 before). A 2026 paper adds that different graphics chips can also give different answers.
- **Source:** Defeating Nondeterminism in LLM Inference, https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/. Argument and results read. Also https://arxiv.org/abs/2609.25624. Abstract only.
- **Kind:** measured. An AI company's engineering post, with code.
- **Current?** The cause is general, but a provider can fix it, so ask yours. A single run is weak evidence that a prompt works.
- **Find on page:** "we generate 80 unique completions", "produce different outputs on different GPUs"

#### C5. A bug in the picking step made some Claude answers worse in 2025
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-09-17 | checked: 2026-12-28 | shelf: never | about: inference, history
- **What it says:** Anthropic described three overlapping faults in August and September 2025. One shortcut for finding the likeliest tokens sometimes returned completely wrong results, but only under certain server settings. Another fault gave high probability to tokens that should be rare, such as Thai characters in an English reply. A third sent some requests to the wrong servers, reaching 16% of Sonnet 4 requests in the worst hour. Its own tests had missed the problem. Anthropic said it never lowers quality because of demand.
- **Source:** A postmortem of three recent issues, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues. Read in full.
- **Kind:** documented. The company on its own fault.
- **Current?** Reported fixed. It shows that a model can get worse without the model itself changing.
- **Find on page:** "approximation sometimes returned completely wrong results"

#### C6. The hidden text watermark for new Claude models replaces the random draw between equally good words with a secret pattern
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-08-14 | checked: 2026-12-28 | shelf: 120d | about: tokens, eu, misinformation
- **What it says:** In August 2026 Anthropic said future Claude models would write text with a watermark. When several next words are about equally good, a random number usually settles it. The watermark takes that number from a secret key and the preceding words, so someone with the key can later detect the pattern. Nothing visible is added. It is not applied where there is only one right answer, such as a sum, so code carries less of it. Anthropic reports no effect on quality in its own tests, and introduced it to comply with the EU AI Act.
- **Source:** How Claude's text watermark works, https://www.anthropic.com/news/claude-text-watermark. Read in full.
- **Kind:** documented. The company on its own method. A researcher noted that critics dispute the no-loss claim; that criticism was not opened here.
- **Current?** Updated by Anthropic on 1 September 2026. Detection and law belong in "Misinformation, deepfakes and elections".
- **Find on page:** "only changes the source of the randomness"

### D. How much fits, and what length costs

#### D1. Comparing every token with every other makes cost grow with the square of length
- **Track:** status: current | by: Stanford (Tri Dao and others) | from: expert | published: 2022-05-27 | checked: 2026-12-28 | shelf: never | about: transformers, long-context, inference
- **What it says:** Twice the text means about four times the comparisons, which is why long windows were rare at first. Many shortcuts reduced the arithmetic but were not faster in practice. FlashAttention kept the exact result and instead cut slow trips to memory. It trained GPT-2 3 times faster and another model 15% faster, and allowed longer inputs.
- **Source:** FlashAttention, https://arxiv.org/abs/2205.14135. Abstract only.
- **Kind:** measured. The method's authors, on 2022 hardware.
- **Current?** The growth is arithmetic and holds for full attention. Newer designs avoid part of it (D5).
- **Find on page:** "quadratic in sequence length"

#### D2. While writing, a model stores notes on every earlier token, and that memory grows with the conversation
- **Track:** status: current | by: Hugging Face | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: transformers, inference, long-context, caching
- **What it says:** To avoid rereading everything for each new token, the model keeps the keys and values (A2) of all earlier tokens. This is the KV cache. With it, the work for each new token grows in step with length instead of with its square, but the memory grows too. That store is a main reason long contexts are expensive to serve, and it is what prompt caching reuses.
- **Source:** How caching works, https://huggingface.co/docs/transformers/cache_explanation. Opening sections read. The link to prompt caching is the editor's.
- **Kind:** documented. The maker of a widely used open library.
- **Current?** A property of standard attention. Shrinking this store is a main aim of new designs (D5). Prices for cached prompts are in "Building on the Claude Platform", B4.
- **Find on page:** "attention cost per step is linear with sequence length"

#### D3. About 1M tokens is now the standard window at Anthropic, OpenAI and Google, with different surcharges for long prompts
- **Track:** status: current | by: Anthropic; OpenAI; Google | from: anthropic | published: live | checked: 2026-12-28 | shelf: 30d | about: long-context, pricing, limits, claude-lineup, haiku-5.5, openai, google
- **What it says:** Current Claude models take 1M tokens at one flat rate, except Haiku 5.5: a prompt over 100,000 tokens pays five times the price for the whole request. OpenAI's current GPT-6 models have a 1.05M window that input and output share; GPT-6.3 Astra accepts at most 922,000 tokens of input. Above 272,000 input tokens, input costs double and output half as much again, for the whole request. Gemini 4 models share 1M tokens between input, thinking and answer. They write up to 64K tokens by default, and developers can raise that toward the full window.
- **Source:** Pricing, https://platform.claude.com/docs/en/about-claude/pricing.md, "Long context pricing"; OpenAI pricing, https://developers.openai.com/api/docs/pricing, and models, https://developers.openai.com/api/docs/models; Long decode, https://ai.google.dev/gemini-api/docs/long-decode.md.txt. Sections read.
- **Kind:** documented. Each company on its own products. Google's long-prompt prices were not checked.
- **Current?** As of 28 December 2026. Windows inside the Claude apps differ by model; see "Long chats and context", 7.
- **Find on page:** "a request whose prompt is over 100,000 tokens", "Above 272,000 input tokens, Long rates apply", "unified 1M-token context window"

#### D4. A model's window can be stretched after training by squeezing new positions into the range it already knows
- **Track:** status: current | by: Meta (Shouyuan Chen, Yuandong Tian and others) | from: expert | published: 2023-06-27 | checked: 2026-12-28 | shelf: 365d | about: long-context, transformers
- **What it says:** A model using rotary positions (A6) fails badly on text longer than it was trained on. Scaling the position numbers down to fit the old range, plus fewer than 1,000 steps of extra training, took LLaMA models to 32,768 tokens. A later method, YaRN, needed fewer steps still. So an advertised window can be much longer than most of the text a model learned from. Dropping position signals does not remove the problem: a November 2026 preprint found such a model can still pick up habits tied to its training length.
- **Source:** Extending Context Window of Large Language Models via Positional Interpolation, https://arxiv.org/abs/2306.15595; YaRN, https://arxiv.org/abs/2309.00071; Explaining Length Extrapolation Across Attention Architectures, https://arxiv.org/abs/2611.40623. Abstracts only.
- **Kind:** measured, by the methods' own authors, on open models.
- **Current?** Labs still extend windows late in training: DeepSeek trained V4.1 Flash's sparse attention on 64K-token text and went to 1M after 34 of 45 trillion tokens (D5).
- **Find on page:** "linearly down-scales the input position indices", "overfit to absolute-position patterns learned within"

#### D5. By late 2026, new open models no longer used full attention in every layer
- **Track:** status: current | by: Sebastian Raschka; DeepSeek | from: expert | published: 2026-11-10 | checked: 2026-12-28 | shelf: 120d | about: transformers, architectures, long-context, open-weights, deepseek, inference
- **What it says:** In Raschka's gallery, open models released in the second half of 2026 split about evenly. Half mix some full-attention layers with cheaper kinds, and half have no full-attention layers. In 2025 many still used it everywhere. Some cheaper kinds look at only nearby or selected tokens. Others keep a fixed-size summary, which saves memory but makes exact recall harder. DeepSeek says its V4.1 Flash stores 890 bytes per token, about a quarter of V4 Flash.
- **Source:** From Full to Hybrid Attention in LLMs, https://sebastianraschka.com/blog/2026/full-to-hybrid-attention.html. Read in full. DeepSeek-V4.1-Flash model card (September 2026), https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash. Relevant sections read.
- **Kind:** reported. One expert's sorting of the models he collects, plus a maker on its own model.
- **Current?** Newest count found. It says nothing about Claude, GPT or Gemini, whose designs are not public.
- **Find on page:** "there are also no full attention models anymore", "890 bytes per token"

#### D6. MiniMax rejected cheaper attention for its M2 models, then used it in every layer of M4
- **Track:** status: history | by: MiniMax; M2 report as read by Sebastian Raschka | from: expert | published: 2026-05-27 | checked: 2026-12-28 | shelf: never | about: architectures, long-context, chinese-labs, minimax-m2, minimax-m4
- **What it says:** For M2, MiniMax tried having some layers look only at nearby tokens. At 32K tokens both versions scored 99 on two tests. At 128K, full attention scored 90 and the cheaper version 72 on one task; other tests were mixed. It kept full attention in all 62 layers, also because cheaper kinds were harder to serve. By December 2026 the company had built its own form of sparse attention, which picks which tokens to look at. It uses it in every layer of M4, with a store per token and layer four times smaller than M3's.
- **Source:** MiniMax M2 Technical Report Notes, https://sebastianraschka.com/blog/2026/minimax-m2-technical-report.html. Read in full. MiniMax Sparse Attention 2 (4 December 2026), https://arxiv.org/abs/2612.07395. Abstract only.
- **Kind:** reported. The company's own tests. The M2 report was not opened, and the new abstract gives speed, not quality.
- **Current?** A record of a change of mind. The two cheaper methods are different, so M4 does not show the M2 test was wrong.
- **Find on page:** "ultimately retained full attention in every layer", "Deployed in every attention layer of MiniMax-M4"

#### D7. A proof says sparse attention cannot do some things full attention can; whether that matters in practice is a guess
- **Track:** status: disputed | by: Youlong Ding | from: expert | published: 2026-11-28 | checked: 2026-12-28 | shelf: 365d | about: architectures, long-context, open-weights | see: D5
- **What it says:** Sparse attention lets each token look at only a chosen few earlier ones. The paper builds an artificial logic problem that a two-layer model with full attention solves perfectly. It proves that a sparse model of fixed depth does barely better than guessing, under set limits on its memory. The author suggests this is why open models fell further behind closed ones from mid-2026.
- **Source:** Average-Case Lower Bounds For Sparse-Attention LLMs, https://arxiv.org/abs/2611.39147. Abstract only.
- **Kind:** opinion on the real-world claim, resting on a proof about a narrow one. One author, not peer reviewed.
- **Current?** No test of the link to real tasks was found. It also assumes closed models use full attention, which is not known.
- **Find on page:** "sparse attention imposes a fundamental representational bottleneck"

#### D8. A startup's 12-million-token claim was tested at that length only with a planted sentence
- **Track:** status: partly | by: MIT Technology Review, on Subquadratic | from: outside | published: 2026-06-19 | checked: 2026-12-28 | shelf: 120d | about: long-context, architectures, startups
- **What it says:** Subquadratic says its SubQ model reads up to 12 million tokens cheaply by choosing which tokens to compare. Appen, a testing firm it hired, reported 98% on finding a planted sentence at 6 and 12 million tokens. It also found high speed and a good coding score, but those do not test very long inputs. Few people had been given access, and the model was started from the weights of a Chinese open model. Will Depue, formerly of OpenAI, said the company may have built something useful, but the public evidence did not yet show the cost problem was solved.
- **Source:** A startup claims it broke through a bottleneck that's holding back LLMs, https://www.technologyreview.com/2026/06/19/1139313/a-startup-claims-it-broke-through-a-bottleneck-thats-holding-back-llms/. Read in full.
- **Kind:** reported. The tests were ordered by the company.
- **Current?** Nothing later was found, and only one search was made. Finding a planted sentence is a weak test (E5).
- **Find on page:** "the public evidence does not yet justify the stronger claim"

### E. Why long inputs go wrong, and by how much

#### E1. In Google's tests, all four frontier models measured at both lengths scored much lower on very long problems
- **Track:** status: current | by: Google | from: expert | published: 2026-10-13 | checked: 2026-12-28 | shelf: 120d | about: long-context, benchmarks, frontier-lineup, gemini-4, gpt-6, opus-5.5, fable-5.1
- **What it says:** GraphWalks fills the input with a network of linked codes and asks the model to trace outward from one of them. Going from problems of up to 128K tokens to ones of 256K to 1M, scores fell as follows: Gemini 4 Argon 99.7 to 84.2%, GPT-6 Astra 98.7 to 71.8%, Claude Opus 5.5 90.6 to 66.8%, Claude Fable 5.1 91.4 to 65.0%. On the long set, Gemini 4 Carbon later scored 96.2%, and Gemini Helium 86.8%, beside 77.9% for Claude Sonnet 5.5, 76.0% for GPT-6.1 Terra and 58.5% for Google's own Gemini Hydrogen.
- **Source:** Gemini 4 Argon model card, https://deepmind.google/models/model-cards/gemini-4-argon/; Carbon (10 November 2026), https://deepmind.google/models/model-cards/gemini-4-carbon/; Helium (18 December 2026), https://deepmind.google/models/model-cards/gemini-helium/; and their methodology pages. Results tables read.
- **Kind:** measured. Google ran all the models itself, including rivals, and its top model led each table. 650 problems in the short set, 200 in the long one.
- **Current?** The only comparison across companies on late-2026 models that was found. Opus 5.6 and GPT-6.3 are not in it. The long problems may also be harder in other ways.
- **Find on page:** "99.7% | 98.7% | 91.4% | 90.6%", "96.2% | 84.2% | 71.8%", "86.8% | 58.5% | 76.0% | 77.9%"

#### E2. Claude's score on million-token graph problems rose from 16% with Opus 4.6 to 79% with Mythos 5; later Claude Opus cards leave the test out
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-06-09 | checked: 2026-12-28 | shelf: 120d | about: long-context, benchmarks, system-cards, opus-4.6, opus-4.7, opus-4.8, mythos-5 | see: E1
- **What it says:** On the same kind of test as E1, Opus 4.6, 4.7, 4.8 and Mythos 5 scored 61.1, 76.9, 85.9 and 91.1% on the 256K set, and 16.3, 40.3, 68.1 and 79.4% on the 1M set. On a related task, naming the codes that link to a given one, Mythos 5 reached 97.5% on the 1M set. Cards from Opus 5 to Opus 5.6 report only ProgramBench, a long coding job, instead. That test showed something different: Opus 5.6 often ran out of room unless told how much was left ("Long chats and context", 28).
- **Source:** Claude Fable 5 and Mythos 5 System Card, https://www.anthropic.com/claude-fable-5-system-card, section 8.13; Claude Opus 4.8 System Card, https://www-cdn.anthropic.com/0b4915911bb0d19eca5b5ee635c80fef830a37ea/Claude%20Opus%204.8%20System%20Card.pdf, section 8.9. Sections read; the later cards were searched.
- **Kind:** measured. Anthropic on its own models, with its own fixes to the scoring. Outsiders cannot repeat the 1M set, which is too big for the public API.
- **Current?** All four models have successors. Do not set these numbers beside Google's in E1: the problem sets and scoring differ.
- **Find on page:** "Claude Mythos 5 scored 79.4% on the BFS 1M subset", "Claude Opus 4.8 scored 68.1% on"

#### E3. Picking the right one of several look-alike passages has improved sharply at OpenAI, but a new model can also get worse at it
- **Track:** status: partly | by: OpenAI; Zvi Mowshowitz on Anthropic's system card | from: expert | published: 2026-09-03 | checked: 2026-12-28 | shelf: 120d | about: long-context, benchmarks, openai, gpt-6, gpt-5.6, opus-4.7, opus-4.6
- **What it says:** The MRCR test asks for, say, the fourth of eight near-identical items in a very long chat. OpenAI reports GPT-6 Astra at 96.3% on inputs of 512K to 1M tokens, up from 73.8% for GPT-5.6 Sol. Going the other way, Claude Opus 4.7 scored 59.2% at 256K where Opus 4.6 had scored 91.9%, even though it improved on graph problems (E2). Mowshowitz's understanding is that Opus 4.6 got there with a very large thinking budget that 4.7 does not support, so the drop may not be a like-for-like loss. So "good at long contexts" is not one ability. If your work has look-alike passages, such as drafts or contract versions, test for it when you change models.
- **Source:** GPT-6 Astra, https://openai.com/index/gpt-6-astra/, "Long Context". Table read. Opus 4.7 Part 2, https://thezvi.substack.com/p/opus-47-part-2-capabilities-and-reactions. Relevant passage read; the system card shows these scores only as a picture.
- **Kind:** measured. OpenAI on its own model and its own test, using the best score at any effort. The Claude figures are second-hand.
- **Current?** No figure was found for GPT-6.3 or for any Claude model after Opus 4.7. Date from a write-up of 3 September 2026.
- **Find on page:** "MRCR v2 8-needle 512K-1M", "Only 59.2% on OpenAI MRCR v2 @ 256K"

#### E4. At a million tokens, three top models found every single planted fact, but two of them slipped when three facts had to be linked
- **Track:** status: partly | by: Eric H. C. Chow | from: expert | published: 2026-05-04 | checked: 2026-12-28 | shelf: 120d | about: long-context, benchmarks, opus-4.7, gpt-5.5, gemini-3.1-pro
- **What it says:** The text was classical Chinese. Gemini 3.1 Pro, Claude Opus 4.7 and GPT-5.5 each found a planted fact in all 18 tries at 1M tokens. When three planted facts had to be chained, Gemini still got 5 of 5 at 1M, Claude 3 of 5 and GPT-5.5 2 of 5. At 512K, Claude had 5 and GPT-5.5 had 4; at 256K, 4 and 5, so one chain either way may be chance. Two Chinese models did worse on both tests. When a planted fact contradicted what it had learned in training, DeepSeek V4 Pro sometimes answered from memory instead of from the text.
- **Source:** Retrieval and Multi-Hop Reasoning in 1M-Token Context Windows, https://arxiv.org/html/2605.02173v1. Results and limitations read.
- **Kind:** measured. One author, who calls it a pilot; five chains per length, each asked once.
- **Current?** The pattern matters more than the scores: all these models have successors.
- **Find on page:** "achieve perfect retrieval across all 18 cells"

#### E5. "Needle in a haystack" scores overstate what a model can do with a long input
- **Track:** status: partly | by: NVIDIA (Cheng-Ping Hsieh and others); Ali Modarressi and others | from: expert | published: 2024-04-09 | checked: 2026-12-28 | shelf: 365d | about: long-context, benchmarks, evals
- **What it says:** The usual test hides one sentence in filler and asks for it. RULER added several hidden items, linked facts and counting. Models that were near perfect on the simple test dropped a lot, and only half of 17 held up at 32K tokens. NoLiMa made the question share few words with the hidden sentence. At 32K tokens, 11 of 13 models scored less than half of what they did on short inputs.
- **Source:** RULER, https://arxiv.org/abs/2404.06654; NoLiMa, https://arxiv.org/abs/2502.05167. Abstracts only.
- **Kind:** measured. Two academic benchmarks.
- **Current?** The criticism stands and E4 shows the same pattern in 2026. The scores are from 2024 and early 2025 models.
- **Find on page:** "only half of them can maintain satisfactory performance", "11 models drop below 50%"

#### E6. Extra length hurts more when the evidence is spread out, but the measured effects are small
- **Track:** status: current | by: Shiwen Qin, Mirella Lapata and others | from: expert | published: 2026-10-15 | checked: 2026-12-28 | shelf: 365d | about: long-context, benchmarks, evals
- **What it says:** A set of 6,550 questions was scored for how much evidence each needs, how scattered it is, and how many steps it takes. Inputs ran from 32K to 256K tokens. At the same length, questions high on any of the three scored lower. Going from shorter to longer inputs cost about 2 points when evidence was widely scattered and about 1 when it was not. The authors call that a sharp drop against a stable result, but both are small. Moving from an easy to a hard quarter on any one of them cost about 1 to 2 points, much like length did. They add up when a question is hard in several ways.
- **Source:** Beyond Context Length, https://arxiv.org/html/2610.22067. Abstract and main results read.
- **Kind:** measured. Preprint; four models (GPT-5.6 Luna, Gemini 3.8 Flash and two Qwen models). One model did slightly better with more evidence.
- **Current?** Recent, but the largest frontier models were not tested.
- **Find on page:** "degrades sharply on samples with dispersed evidence"

#### E7. The first small dose of convincing but wrong material does most of the damage
- **Track:** status: current | by: Muhan Gao, Zih-Ching Chen, Kuan-Hao Huang | from: expert | published: 2026-05-11 | checked: 2026-12-28 | shelf: 365d | about: long-context, context, rag
- **What it says:** The input length was held at up to 128K tokens while the share of misleading passages (related to the question but wrong) was raised. Accuracy fell steeply within the first 10% and only slightly after that. Removing some of them helped mainly by making the input shorter. Real recovery needed almost none left. So it is worth more to fetch the right material than to trim a messy pile.
- **Source:** The First Drop of Ink, https://arxiv.org/html/2605.10828. Abstract and main figure read.
- **Kind:** measured. Three open models (Llama 3.1 8B, Qwen2.5 7B, Qwen3-Next 80B).
- **Current?** Not shown on frontier models, which may resist better.
- **Find on page:** "performance drops sharply within the first small fraction"

#### E8. Cutting the middle out of a prompt often deletes the answer, which can look like a length effect
- **Track:** status: current | by: Mohsen Arjmandi | from: expert | published: 2026-08-04 | checked: 2026-12-28 | shelf: 365d | about: long-context, evals, context
- **What it says:** Cutting prompts to a quarter by dropping the middle badly hurt Claude Haiku 4.5, Sonnet 4.6, Opus 4.7 and GPT-5.5 on both main tests. Removing only text that did not bear on the answer showed no clear harm there, and helped Haiku and Sonnet a little on one test. After blind cutting, the answer could still be worked out in only 26% of the graph problems. The author says this shows a flaw in such tests, not that shorter is better.
- **Source:** Distractor-Aware Truncation, https://arxiv.org/html/2608.03297. Results read.
- **Kind:** measured. One author; the arXiv page lists it as accepted for Findings of EACL 2027. All four tests are synthetic. The "no harm" tests are too small to rule out losses of around 10 points on the graph problems, and those prompts were also cut less on average.
- **Current?** Revised 20 December 2026. Applies to any study, or any tool, that shortens text by position.
- **Find on page:** "naive truncation to 25% significantly harms"

#### E9. All 18 models Chroma tested in 2025 got less reliable as input grew, even on simple tasks
- **Track:** status: partly | by: Chroma (Kelly Hong, Anton Troynikov, Jeff Huber) | from: outside | published: 2025-07-14 | checked: 2026-12-28 | shelf: 365d | about: long-context, context
- **What it says:** The task stayed the same and only the length changed. Results fell faster when the question shared few words with the answer, and when misleading near-matches were added. Oddly, models did better when the filler's sentences were shuffled than when they read naturally. On questions about past chats, a trimmed input of about 300 tokens beat the full 113,000. When unsure, Claude Opus 4 and Sonnet 4 tended to say so, while GPT models more often gave a confident wrong answer. Not every model was in every experiment.
- **Source:** Context Rot, https://www.trychroma.com/research/context-rot. Method, main results and limitations read.
- **Kind:** measured. Chroma sells search tools, which look better if long inputs look bad. Not peer reviewed.
- **Current?** Models of mid-2025; newer ones do better (E2, E3) but still fall (E1). The authors say they cannot explain the cause.
- **Find on page:** "performance grows increasingly unreliable as input length grows", "We also do not explain the mechanisms"

#### E10. In small models, length alone hurt even when the filler was hidden from attention
- **Track:** status: partly | by: Yufeng Du, Hao Peng and others | from: expert | published: 2025-10-06 | checked: 2026-12-28 | shelf: 365d | about: long-context, context
- **What it says:** Two small open models could repeat the needed evidence word for word but still solved fewer problems as the input grew. The loss remained when the filler was blank space, and even when it was masked so the model could not attend to it; only the distance was left. GPT-4o, Claude and Gemini held up better in the blank-space test, though not on every task. Asking GPT-4o to write out the evidence first and then solve from that alone gained up to 4 points.
- **Source:** Context Length Alone Hurts LLM Performance Despite Perfect Retrieval, https://arxiv.org/html/2510.05381. Sections 3 to 5 read.
- **Kind:** measured. The table of closed models repeats the same numbers for Claude on two different tasks and disagrees with the text on which Claude was used, so its Claude figures are left out here.
- **Current?** The hidden-filler test covers two small models of 2024. Not repeated on newer ones.
- **Find on page:** "the sheer length of the input alone can hurt"

#### E11. "Lost in the middle": in 2023, models used facts best at the start or end of the input
- **Track:** status: partly | by: Stanford and others (Nelson Liu, Percy Liang and others) | from: expert | published: 2023-07-06 | checked: 2026-12-28 | shelf: 365d | about: long-context, context, prompting | see: E12
- **What it says:** Models had to answer from a set of documents, or look up a value in a list. They did best when the needed text came first or last and clearly worse when it sat in the middle. GPT-3.5 sometimes did worse with the answer in the middle than with no documents at all. Much prompt advice still rests on this result.
- **Source:** Lost in the Middle, https://arxiv.org/html/2307.03172. Abstract and introduction read.
- **Kind:** measured. Peer reviewed; models such as GPT-3.5 and Claude 1.3.
- **Current?** Results since then are mixed (E12). An Anthropic paper of May 2026 still found detection weakest in the middle of very long transcripts ("Long chats and context", 3).
- **Find on page:** "significantly degrades when models must access relevant information in the middle"

#### E12. The weak middle shows up mainly when the window is under half full, and one 2026 repeat did not find it
- **Track:** status: disputed | by: Blerta Veseli and others; Jorge Gabín and others | from: expert | published: 2025-08-10 | checked: 2026-12-28 | shelf: 365d | about: long-context, context, rag | see: E11
- **What it says:** Veseli's team measured length as a share of each model's window. The weak middle was strongest up to 50% full. Past that, the start lost its advantage, and facts nearer the end were used best. Gabín's team repeated the 2023 test with two small newer models and got a nearly flat line. They did find that when an answer needs several passages, putting the strongest last helped more as the input grew. The safest reading: keep key material near the end, close to the question.
- **Source:** Positional Biases Shift as Inputs Approach Context Window Limits, https://arxiv.org/html/2508.07479v1; Lost in the Evidence? (26 May 2026), https://arxiv.org/html/2605.27105. Main results read.
- **Kind:** measured, on open models. The second team could not match the original setup exactly. The last sentence is the editor's.
- **Current?** Neither tested a frontier model of late 2026.
- **Find on page:** "the LiM effect is strongest when inputs occupy up to 50%", "we do not recover a clear U-shaped curve"

#### E13. Two strong models kept nearly all their accuracy with very short contexts, by summarizing often and reading files on demand
- **Track:** status: current | by: Peter Belcak, Pavlo Molchanov and others | from: expert | published: 2026-11-03 | checked: 2026-12-28 | shelf: 365d | about: long-context, compaction, context, inference, agents, opus-4.5, gpt-5.6 | see: E14
- **What it says:** Claude Opus 4.5 and GPT-5.6 Sol did coding, search and tool-use jobs with room for only 8K to 48K tokens, writing a summary and starting again each time it filled. Scores stayed within about 4 points below and 6 above the full-history runs. Many tasks were not long to begin with: on one coding test the typical full-history run peaked at 22K to 32K tokens, so the 48K limit was rarely reached. With long documents kept as files to look through, scores matched or beat pasting everything in on almost all tests. On rented chips, serving three open models with a 256K window cost 3.6 to 7 times more per written token than with 16K.
- **Source:** You don't need long context, https://arxiv.org/html/2611.05306. Methods and main results read.
- **Kind:** measured. A technical report, not peer reviewed. The savings are the authors' estimates of running cost, not what an API customer is billed.
- **Current?** Recent. The authors grant that details lost in a summary can matter, so the full record should stay readable.
- **Find on page:** "sacrifice little to no task accuracy", "no more than 5 out of 22 threshold configurations"

#### E14. Some long jobs fail because small errors pile up over many steps, not because the context is long
- **Track:** status: partly | by: Shubhra Mittal (works at Microsoft AI, writing independently) | from: expert | published: 2026-08-31 | checked: 2026-12-28 | shelf: 365d | about: agents, long-context, context | see: E13
- **What it says:** Nine models did artificial tasks of 2 to 32 linked steps. Success fell with the number of steps. Putting every step in one prompt started lower but fell at about the same rate, and cutting the history made it fall faster. On a task that needed tool calls, success at sixteen steps was between 0 and 33%. Once a model made an error it rarely recovered. The lesson that carries over: check work at each step, because a wrong early step ruins the rest.
- **Source:** How Fast Do Agents Rot?, https://arxiv.org/pdf/2609.01660. Method and results read.
- **Kind:** measured. One author, not peer reviewed. Six open models of 1.2 to 671 billion parameters and three commercial ones. The commercial models were small old ones: GPT-4o mini, Gemini 2.5 Flash-Lite and Claude 3 Haiku.
- **Current?** The failure rates do not describe today's coding agents, which run for hundreds of steps; see "Measuring agents and how long they can work".
- **Find on page:** "driven by step count rather than context length"

#### E15. In long searches, open models give up or guess well before they run out of room
- **Track:** status: current | by: Shijie Xia, Yikun Wang, Zhen Huang, Pengfei Liu | from: expert | published: 2026-06-29 | checked: 2026-12-28 | shelf: 365d | about: long-context, agents, search, compaction
- **What it says:** Four large open models worked on three hard web-search tests. As the record of their work grew, they more and more often stopped or gave an answer they said they were unsure of. A pile of failed attempts in the context made this more likely, and telling them to keep going barely helped. Summarizing or trimming the record did help, by keeping the context shorter.
- **Source:** Diagnosing and Mitigating Context Rot in Long-horizon Search, https://arxiv.org/html/2606.29718. Findings and limitations read in part.
- **Kind:** measured. Preprint; closed models were left out because their reasoning is hidden.
- **Current?** Models of early 2026 (GLM-4.7, GLM-5.0, Qwen3.5, MiniMax-M2.5). Not shown for Claude or GPT.
- **Find on page:** "long before exhausting the context window"

## Not covered

- Independent long-context tests of Claude Opus 5.6, GPT-6.3 or any other December 2026 model. The best recent comparison is Google's own (E1). The run's web search allowance was used up before this file was written, so a last search for one was not possible.
- How closed labs build their attention, positions and tokenizers. They do not publish it.
- Long contexts for writing, reading for meaning and ordinary documents. Nearly all the evidence is planted facts, graphs, question sets and code.
- How a model misses dangerous actions late in a long transcript: "Long chats and context", 3, and "AI control, monitoring and containment".
- Images, sound and video as tokens: "Seeing - images, documents and screens" and "Speech, voice and music".
- The public bet on whether transformers will still lead on 1 January 2027 (https://www.isattentionallyouneed.com) and rivals such as state space models: "New architectures and continual learning".
- About a third of the findings rest wholly or partly on abstracts; each Source line says which.
