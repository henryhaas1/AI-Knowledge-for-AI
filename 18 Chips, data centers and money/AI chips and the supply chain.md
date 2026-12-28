# AI chips and the supply chain

How AI chips work, who makes them, how they compare in tests, what limits how many can be built, and who has promised to buy them. Export controls, smuggling and Taiwan are in "Geopolitics, chips and the China race"; buildings and electricity in "Data centers, energy and the environment"; whether the spending is a bubble in "AI business, funding and the bubble question"; the detail of Anthropic's contracts in "Anthropic the company"; what Chinese labs run on in "Chinese AI labs".

## In short

As of 2026-12-28.

- **Moving data is often the limit, not arithmetic.** Reading a prompt is mostly limited by arithmetic. Writing the answer is mostly limited by how fast memory can feed the chip (A1, A2). Over 20 years chip arithmetic grew far faster than memory speed (A3). So a chip's headline speed says little about what an answer will cost.
- **Nvidia leads, but no longer alone.** Epoch AI estimates Nvidia supplied 63% of new AI computing power in spring 2026 and Google 25%, counted on paper speed (B1). New computing power sold each quarter is growing about 2.5 times a year (B2).
- **No chip is cheapest at everything.** In one analyst firm's public tests, Amazon's chip beat Nvidia's 2025 generation on the one model tried. Google's mostly won only when both sides used 8-bit numbers; with cheaper, slightly less accurate 4-bit numbers Nvidia usually led. Software updates change the order within weeks (C4, C5, C8). Before choosing, test your own model, number format and speed, and check the date of any comparison.
- **Nvidia's new Rubin chips look much better, but the numbers are early.** In the first outside test, on one model, Rubin gave 1.4 to 3 times the output per dollar of the previous generation at ordinary serving speeds. The famous "67 times" was measured at one high speed, against a software setup near its limit. Nvidia helped with the runs, and most Rubin results since are still marked as previews (C2).
- **Big buyers are designing their own chips,** mostly for running models. OpenAI has one working in tests, and Anthropic is forming a chip team (C7). Anthropic also says its AI wrote, in three days, the code for one model to read prompts on AMD chips. If that holds up more widely, Nvidia's software advantage shrinks (C9).
- **Memory is the tightest part.** High-bandwidth memory was about two-thirds of what a leading US AI chip's parts cost by late 2025 (D3). Micron has sold all its 2027 high-bandwidth memory, and SK hynix is reported to call its output effectively sold out through 2029, counting deals still being negotiated (D4). Nvidia is reported to be cutting memory per chip in response (D6). Advanced chip factories and the machines inside them are also short (D7, D9).
- **When the shortage ends is disputed.** Memory makers see it lasting through 2028 or longer. The research firm TrendForce expects ordinary memory prices to fall from early 2028 (D4, D5). Analysts also disagree on whether chips or electricity will run short next (D11).
- **China's Huawei is far behind on volume.** Epoch puts its 2026 output under 4% of Nvidia's computing power, held back mainly by memory (E1).
- **Read announced gigawatts as ceilings.** They mix options, letters of intent and overlapping deals (F1). Suppliers increasingly back their own customers: Nvidia's guarantees could cost up to $118 billion, though it had paid nothing by its last report (F3).

## Where sources disagree

**How long will memory stay short?** Micron and SK hynix, who sell it, say through 2028 or beyond (D4). TrendForce, which sells market data, expects ordinary memory prices to fall from early 2028, or late 2027 if demand weakens (D5). Part of the gap is about products: high-bandwidth memory is sold on long contracts, while ordinary memory is repriced often. But on ordinary memory in 2028 Micron and TrendForce contradict each other. Contract prices in the second half of 2027 will be the first real test.

**What runs short next, chips or power?** BloombergNEF says energy limits will keep the US from building enough data centers by 2033 for all the chips in a high-end sales scenario. SemiAnalysis says generating power is broadly solved and that chips may become the main limit in 2027 and 2028 (D11). Dylan Patel of SemiAnalysis goes further and names ASML's machines as the ceiling by 2028 or 2029 (D10). The forecasts cover different years, so both could be right in turn. Watch for chips sitting unused for lack of power.

**Is a TPU cheaper than an Nvidia chip?** A SemiAnalysis estimate quoted by CNBC says Google's 2025 TPU costs about 44% less to own and run than Nvidia's GB200 server (C6). In the same firm's tests the TPU often wins when both use 8-bit numbers, and usually loses when Nvidia uses 4-bit, once by 3.6 times (C4). Both can hold: the first is cost per chip, the second is cost per unit of work.

**Do old chips hold their value?** Skeptics such as Michael Burry say a chip's useful life is three years or less. Patel said in March that shortage and better models made Nvidia's 2022 chip worth more than it had been three years earlier (F6). Rental prices are still well above his cost figure, but two price indexes disagree on the recent trend (F5). An end to the shortage would settle it.

**Is the demand real?** Ed Zitron says it is mostly two labs spending their suppliers' money (F7). Chipmakers say demand is far above supply (D7). That does not answer his point about where the money comes from. Revenue from ordinary customers would.

**Is Huawei's software ready?** Epoch says it is far less mature than Nvidia's (E1). SemiAnalysis, after low-level tests of one chip, calls it "right at the frontier" (E3). `Chinese AI labs.md`, E4 and E5, has both sides.

## Findings

### A. How an AI chip works and what holds it back

#### A1. A model runs at the speed of whichever is slower: doing the arithmetic or moving the data
- **Track:** status: current | by: Google DeepMind (Jacob Austin and others) | from: expert | published: 2025-02-04 | checked: 2026-12-28 | shelf: 365d | about: chips, inference, google
- **What it says:** Every chip has a peak arithmetic speed and a peak speed for loading data from memory. Divide one by the other and you get a crossover point. Work that does less arithmetic per byte loaded leaves the chip waiting for memory. For Google's TPU v5e the crossover is about 240 operations per byte. In practice, a common transformer step keeps that chip busy only when at least about 240 tokens are processed together, or roughly 300 on GPUs. This is why serving many users at once is cheaper. The same sum applies to the links between chips.
- **Source:** How To Scale Your Model, Part 1: All About Rooflines, https://jax-ml.github.io/scaling-book/roofline/. Main sections read.
- **Kind:** documented. A textbook-style guide by Google researchers.
- **Current?** The method holds for any chip. The thresholds change with each generation and number format.
- **Find on page:** "the peak arithmetic intensity"

#### A2. Reading a prompt is limited mostly by arithmetic; writing the answer is limited mostly by memory speed
- **Track:** status: current | by: SemiAnalysis (Kimbo Chen, Bryan Shan and others) | from: expert | published: 2026-11-27 | checked: 2026-12-28 | shelf: 365d | about: chips, inference, amazon, nvidia
- **What it says:** The two stages are called prefill and decode. A chip can be weak at one and strong at the other. Amazon's Trainium3 has 17% of the 4-bit arithmetic of Nvidia's GB300 chip but 61% of its memory speed, at about 30% of the estimated cost of ownership. So it lags on time to the first word and competes on the rest. Many serving systems now run the two stages on separate machines.
- **Source:** AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive, https://newsletter.semianalysis.com/p/trainium3-inferencex. Free part only. OpenAI describes the same split: https://openai.com/index/jalapeno-first-results/.
- **Kind:** measured. An analyst firm that sells chip research; Amazon staff helped validate the tests, and the cost figure is the firm's own model.
- **Current?** The split comes from how language models work, so it should outlast these chips.
- **Find on page:** "decode is memory bound"

#### A3. Chip arithmetic has grown much faster than the memory that feeds it, a gap called the memory wall
- **Track:** status: current | by: UC Berkeley, ICSI and LBNL (Amir Gholami and others) | from: expert | published: 2024-03-21 | checked: 2026-12-28 | shelf: 365d | about: chips, inference, transformers
- **What it says:** Over 20 years, peak arithmetic in servers grew about 3 times every two years. Memory speed grew 1.6 times and the links between chips 1.4 times. The authors conclude that memory had become the main bottleneck, above all when running language models.
- **Source:** AI and Memory Wall, https://arxiv.org/abs/2403.14123. Abstract and introduction read. Newer trend: https://epoch.ai/trends.
- **Kind:** measured. Academic analysis of published hardware specifications.
- **Current?** Yes. Epoch AI's dashboard puts growth in GPU memory speed at 28% a year since 2008, which is about 1.6 times every two years.
- **Find on page:** "scaling at 3.0x/2yrs" ; "growing by 28% per year since 2008"

#### A4. High-bandwidth memory is stacks of memory chips wired tightly beside the processor, and taller stacks add room but not speed
- **Track:** status: current | by: Epoch AI (Venkat Somala); SemiAnalysis (Myron Xie and others) | from: expert | published: 2026-09-13 | checked: 2026-12-28 | shelf: 365d | about: chips, inference
- **What it says:** High-bandwidth memory (HBM) piles thin memory dies on top of one another. The stacks sit next to the processor on a slice of silicon full of fine wiring, which allows thousands of short connections. SemiAnalysis points out that a stack's speed is the same whether it is 4 or 12 dies high, because all of its connections are already in use at 4. Price follows capacity. So shorter stacks can be the better buy for writing answers, where speed matters most, as long as the model still fits.
- **Source:** Long Live the Short King: Why 4-hi HBM Wins, https://newsletter.semianalysis.com/p/long-live-the-short-king-why-4-hi, free part read. How HBM is built: https://epoch.ai/publications/huaweis-roadmap-to-2031, "Anatomy of an AI chip".
- **Kind:** documented for the design; the case for short stacks is one firm's argument.
- **Current?** Yes, for HBM4 and HBM4E.
- **Find on page:** "Bandwidth available per cube of HBM is the same" ; "HBM is memory built by stacking DRAM dies"

#### A5. Some chips keep the model in on-chip memory, which makes them very fast and expensive to fill
- **Track:** status: current | by: SemiAnalysis (Myron Xie and others); Cerebras | from: expert | published: 2026-12-04 | checked: 2026-12-28 | shelf: 120d | about: chips, inference, amazon, nvidia, openai
- **What it says:** SRAM, the memory built into a processor, is far faster than HBM but holds little. Cerebras uses a whole silicon wafer as one chip with 44 GB of it, and says OpenAI's GPT-5.6 Sol runs there at up to 750 tokens a second. Nvidia paid $20 billion to license Groq's design and hire most of its team. In December 2026 Amazon announced Trainium3SR, with 4 GB per chip. A trillion-parameter model needs about two of its 128-chip racks. SemiAnalysis's view is that ordinary GPUs still win on cost and total output, so these chips are for speed that customers pay extra for, usually alongside HBM chips.
- **Source:** The Everything Store Now Sells Annapurna Silicon, https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna; Nvidia – The Inference Kingdom Expands, https://newsletter.semianalysis.com/p/nvidia-the-inference-kingdom-expands (free parts); Cerebras, https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second.
- **Kind:** documented for the designs; the speeds are the makers' own. No independent cost test was found.
- **Current?** Yes, and moving fast. One benefit is that these chips avoid the HBM shortage (D4).
- **Find on page:** "sets the record for most SRAM except for wafer scale Cerebras" ; "Nvidia paid Groq $20B" ; "distributes 44 GB of SRAM"

#### A6. Google's first TPU showed what a chip built only for neural networks can gain: 15 to 30 times the speed of its rivals
- **Track:** status: history | by: Google (Norman Jouppi, David Patterson and others) | from: expert | published: 2017-04-16 | checked: 2026-12-28 | shelf: never | about: chips, google, inference, history
- **What it says:** In use from 2015 for running models, not training them, the TPU was a grid of 65,536 small multiply-and-add units with a large on-chip memory. It left out much of what a general processor needs. On Google's own work it averaged 15 to 30 times the speed of an Intel Haswell processor or Nvidia K80, and did 30 to 80 times more per watt. Even then, better memory would have made it faster still.
- **Source:** In-Datacenter Performance Analysis of a Tensor Processing Unit, https://arxiv.org/pdf/1704.04760, abstract and section 4.
- **Kind:** measured. Google testing its own chip.
- **Current?** A landmark, not a guide to today. Nvidia's chips have since added similar units.
- **Find on page:** "15X - 30X faster"

#### A7. At large scale the network is part of the computer
- **Track:** status: history | by: Google (Norman Jouppi and others) | from: expert | published: 2023-04-04 | checked: 2026-12-28 | shelf: never | about: chips, google, data-centers
- **What it says:** Google joined 4,096 TPU v4 chips with optical switches that can rewire the machine, to route around failures or suit a particular job. The switches cost under 5% of the system and used under 3% of its power. Without them, a few broken machines could idle much of the system.
- **Source:** TPU v4: An Optically Reconfigurable Supercomputer, https://arxiv.org/pdf/2304.01433, abstract and section 2. Used again in 2026: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/.
- **Kind:** measured. Google on its own system.
- **Current?** The chip is old. The idea is standard: Google's 2026 training chip still uses optical switches, and Nvidia and Huawei now sell whole racks or larger units instead of single chips (C1, E2).
- **Find on page:** "of system cost and <3% of system power"

#### A8. The same model can behave differently on different chips: a compiler bug on Google's TPUs once degraded Claude's answers
- **Track:** status: history | by: Anthropic (Sam McAllister and others) | from: anthropic | published: 2025-09-17 | checked: 2026-12-28 | shelf: never | about: chips, inference, google, anthropic-company, nondeterminism
- **What it says:** Three faults hurt some Claude replies in August and early September 2025. Requests went to the wrong servers, a bad setting on TPU servers produced stray characters, and a hidden error in the TPU compiler could drop the likeliest next word. Anthropic runs Claude on Amazon, Nvidia and Google chips and must check each one. Its usual tests missed the problem.
- **Source:** A postmortem of three recent issues, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues. Read in full.
- **Kind:** documented. A company explaining its own failure.
- **Current?** Fixed. The lesson stands: when you change chips, test the quality of answers, not just speed.
- **Find on page:** "three infrastructure bugs intermittently degraded"

### B. How much computing power there is, and who has it

#### B1. Nvidia supplied about 63% of new AI computing power in spring 2026, and Google's TPUs 25%
- **Track:** status: current | by: Epoch AI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: chips, compute, nvidia, google, amazon, china
- **What it says:** From April to June 2026 Amazon had 5%, AMD 4%, Huawei 3% and Cambricon under 1%. Epoch counts in "H100-equivalents": each chip's peak 8-bit speed on paper compared with Nvidia's 2022 H100. That ignores memory, networking and software. Most of its ranges span about a factor of two, and it is least sure about Amazon.
- **Source:** AI chip market share by designer, https://epoch.ai/graphs/ai-chip-market-share-by-designer. Read in full. Method: https://epoch.ai/data/ai-chip-sales.
- **Kind:** measured. Estimates from filings, analysts and press, not counts. Meta's, Microsoft's and smaller firms' chips are left out, so every share is slightly high.
- **Current?** The page was updated on 23 December 2026. Spring is its latest quarter.
- **Find on page:** "Nvidia held the largest share of AI chip supply" ; "least confident in our Amazon Trainium"

#### B2. The computing power added each quarter is growing about 2.5 times a year, down from about 6 times in 2023
- **Track:** status: current | by: Epoch AI (Isabel Juniewicz and Josh You) | from: expert | published: 2026-10-29 | checked: 2026-12-28 | shelf: 120d | about: chips, compute, scaling
- **What it says:** Quarterly sales rose from 0.8 million H100-equivalents in early 2024 to 6.3 million in spring 2026, doubling about every nine months. There are hints of further slowing, but too weak to be sure. These are chips sold; they can take months to be switched on.
- **Source:** New global AI computing capacity is doubling every 9 months, https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling. Read in full.
- **Kind:** measured. A trend fitted to ten quarters of estimates. The published range (2.3 to 2.7) covers the fit, not errors in the sales estimates.
- **Current?** Yes. It replaces Epoch's January figure, which used the running total and so overstated today's pace.
- **Find on page:** "2.5× per year (90% CI: 2.3× to 2.7×)"

#### B3. A dollar spent on AI chips has bought about 49% more performance each year since 2023, in jumps
- **Track:** status: current | by: Epoch AI | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: chips, compute, nvidia
- **What it says:** This averages over what buyers actually spent, allowing for inflation (90% range 36% to 66%). Value for money barely moved until mid-2024, then roughly doubled as Nvidia's Blackwell chips took over.
- **Source:** Trends in AI, https://epoch.ai/trends, "Chip performance per dollar".
- **Kind:** measured. Uses paper performance and estimated prices.
- **Current?** Yes. It is a useful check on makers' claims of tenfold gains, which are for their best case (C1).
- **Find on page:** "49% more performance each year"

#### B4. Five American companies owned over 70% of the world's AI computing power at the end of 2025, Google the most
- **Track:** status: current | by: Epoch AI (Josh You and Venkat Somala) | from: expert | published: 2026-04-06 | checked: 2026-12-28 | shelf: 120d | about: chips, compute, google, china, data-centers
- **What it says:** At the end of 2025 the five were Amazon, Google, Meta, Microsoft and Oracle. Google held about 5 million H100-equivalents, roughly a quarter of the world's total, mostly its own TPUs. Chinese companies held just over 5%, not counting smuggled chips or computers rented abroad. OpenAI and Anthropic own little and rent almost everything.
- **Source:** Introducing the AI Chip Owners Explorer, https://epoch.ai/latest/introducing-the-ai-chip-owners-explorer. Read in full.
- **Kind:** measured. Estimates from company statements and analysts.
- **Current?** The data stop at the end of 2025.
- **Find on page:** "over 70% of global AI compute"

### C. The chips and how they compare

#### C1. Nvidia's Rubin racks are shipping; Nvidia claims up to ten times cheaper output than its last generation
- **Track:** status: current | by: Nvidia; MLCommons | from: outside | published: 2026-01-05 | checked: 2026-12-28 | shelf: 120d | about: chips, nvidia, inference, benchmarks
- **What it says:** Rubin is sold mainly as a rack of 72 GPUs, the Vera Rubin NVL72. In January Nvidia claimed up to 10 times lower cost per token than Blackwell, and a quarter of the chips to train a mixture-of-experts model. By November racks were running at cloud companies. In MLPerf, an industry benchmark, Nvidia's preview entry produced up to 3.7 times the output of its last-generation rack on one model and up to 2.5 times on another. A newer MLPerf test of agent-style work showed 5 to 10 times more output per unit of power, but those Rubin results were still provisional.
- **Source:** Rubin launch, https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer; MLPerf Inference, https://blogs.nvidia.com/blog/vera-rubin-nvl72-mlperf-inference; MLPerf Endpoints, https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-leads-agentic-inference-performance-on-mlperf-endpoints-v1-0/; shipping, https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027.
- **Kind:** documented. The maker's own claims and benchmark entries. "Up to" means the best case.
- **Current?** Yes. The tenfold cost claim was not confirmed by an independent test in anything read here; see C2.
- **Find on page:** "up to 10x reduction in inference token cost" ; "up to 3.7x better throughput" ; "over 10x the throughput per kilowatt" ; "Ramped production and began shipping"

#### C2. The first outside test put Rubin at 1.4 to 3 times the last generation's output per dollar at normal speeds, and the "67 times" headline is a special case
- **Track:** status: current | by: SemiAnalysis (Bryan Shan, Alec Ibarra, Cam Quilici and others) | from: expert | published: 2026-09-14 | checked: 2026-12-28 | shelf: 30d | about: chips, nvidia, inference, benchmarks, deepseek
- **What it says:** The test replays coding-agent sessions on DeepSeek V4 Pro. At 60 to 100 tokens a second per user, where most providers would run, Rubin gave 1.4 to 3 times the tokens per dollar of Nvidia's best GB300 rack setup, using the firm's estimate of what a very large buyer pays to own them. At three-year rental prices and 80 tokens a second the gain was 62%. At 170 it gave about 67 times, because one GB300 software setup was near its top speed. Against a different GB300 setup, the gain in output per unit of power at that same speed was 5.6 times, not 63.
- **Source:** Vera Rubin NVL72 Agentic Inference, https://newsletter.semianalysis.com/p/vera-rubin-nvl72-agentic-inference, free part. Caveat from https://newsletter.semianalysis.com/p/tpu-strikes-the-king.
- **Kind:** measured, with help. Nvidia staff helped set up and check the runs. In November the firm still called Rubin's results previews and was waiting for direct access to reproduce them. Costs are its own model.
- **Current?** Early software, so the figures move. By 18 December the firm's log showed automated tests on Rubin machines and one model's results out of preview; most others are still previews. On 21 December a preview with code written by an OpenAI model put the older GB300 rack about 2 times ahead of Rubin per dollar at 400 to 500 tokens a second on Kimi K3.1 Pro: https://inferencex.semianalysis.com/news.
- **Find on page:** "between 1.4x and 3x the throughput per TCO" ; "the multiplier is 5.56x" ; "Rubin’s results remain preview submissions"

#### C3. Google now makes two TPUs, one for training and one for running models
- **Track:** status: current | by: Google (Amin Vahdat) | from: outside | published: 2026-04-22 | checked: 2026-12-28 | shelf: 120d | about: chips, google, inference
- **What it says:** TPU 8t is for training. It links 9,600 chips and claims nearly 3 times the computing per group of the last generation. TPU 8i is for running models: it has 288 GB of HBM, three times more on-chip memory than before, and a claimed 80% better performance per dollar.
- **Source:** Our eighth generation TPUs, https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/. Read in full.
- **Kind:** documented. Google comparing its chips with its own older ones.
- **Current?** Yes. `Google and Google DeepMind.md`, H1, covers November's additions. No independent test of the eighth generation was found; the tests in C4 use the seventh.
- **Find on page:** "80% better performance-per-dollar"

#### C4. Google's 2025 TPU often beat Nvidia per dollar when both used 8-bit numbers, and usually lost when Nvidia used 4-bit
- **Track:** status: current | by: SemiAnalysis (Bryan Shan, Alec Ibarra, Cam Quilici and others) | from: expert | published: 2026-11-05 | checked: 2026-12-28 | shelf: 30d | about: chips, google, nvidia, inference, benchmarks, quantization
- **What it says:** All figures are tokens per dollar in agent-style work, for the seventh-generation TPU, which has no built-in 4-bit support. 4-bit numbers are cheaper to run and can cost a little accuracy. On GLM-5.2, with both sides at 8-bit and 60 to 300 tokens a second per user, the TPU beat Nvidia's B200 and B300 and AMD's MI355X by 1.2 to 2.7 times; Nvidia at 4-bit was still cheaper. On GLM-5.3 at 100 tokens a second, Nvidia's GB300 rack at 4-bit was 3.6 times better. The exception was Qwen3.5 397B, where the 8-bit TPU beat even the 4-bit GB300 by 1.67 times. On Kimi K3 the TPU began slightly behind GB300 at most speeds, and after four Nvidia software updates trailed by 1.5 to 2.6 times.
- **Source:** The Iron(wood) Throne, https://newsletter.semianalysis.com/p/tpu-strikes-the-king. Free part only. December updates: https://inferencex.semianalysis.com/news.
- **Kind:** measured. A public benchmark run by a firm that sells chip research. Entries come from vendors and software developers, who tune for it.
- **Current?** The numbers are from early November and the TPU's software has improved a lot since, but the pattern held in December. On GLM-5.3 Flash the TPU led GB300 by 2.3 to 3 times at 8-bit and trailed by 1.2 to 2.2 times when Nvidia used 4-bit. The firm expects 4-bit support in the next TPU in early 2027.
- **Find on page:** "1.2x to 2.7x the tokens per dollar" ; "deliver 3.6x and 3.5x the tokens per dollar" ; "leads by 1.5x to 2.6x after four NVIDIA refreshes" ; "TPU7x on SGLang beats GB300 NVL72 FP8"

#### C5. Amazon's Trainium3 beat every chip tested except Rubin on cost, in one test on one model
- **Track:** status: current | by: SemiAnalysis (Kimbo Chen, Bryan Shan, Dylan Patel and others) | from: expert | published: 2026-11-27 | checked: 2026-12-28 | shelf: 120d | about: chips, amazon, nvidia, inference, anthropic-company, benchmarks
- **What it says:** In the same agent test, running the open model GLM-5.3, Trainium3 gave more output per dollar than everything but Rubin at every speed. It was sometimes slower to the first word. The firm says Anthropic runs Claude in production on Trainium2 and 3. For training, Trainium now works with ordinary PyTorch code, but the software is "nowhere close" to the maturity of Nvidia's. One small training job took 27 minutes just to compile.
- **Source:** Trainium3 inference, https://newsletter.semianalysis.com/p/trainium3-inferencex; training, https://newsletter.semianalysis.com/p/amazons-trainium-takes-a-strike-at. Free parts only.
- **Kind:** measured. Amazon's chip team helped validate the tests. The result depends on the firm's estimate that Trainium3 costs about 30% as much to own as a GB300.
- **Current?** Yes, as of late November; rivals' software has changed since. Amazon's second entry on 4 December was up to 1.8 times faster per chip. Amazon plans to sell Trainium3 outside its own cloud in 2027 (A5's first source).
- **Find on page:** "better than every other accelerator besides Vera Rubin" ; "nowhere close to the maturity of the CUDA"

#### C6. Google has begun selling TPUs to others, turning an in-house chip into a direct rival to Nvidia
- **Track:** status: current | by: CNBC (MacKenzie Sigalos, Jordan Novet) | from: outside | published: 2026-10-28 | checked: 2026-12-28 | shelf: 120d | about: chips, google, nvidia, compute, openai
- **What it says:** Sales to outside data centers began in spring 2026. In October Google said Oracle's cloud will offer TPUs, and CNBC confirmed that OpenAI plans to buy some. Analysts' guesses for 2027 sales run from $62.5 billion to $99 billion. A SemiAnalysis estimate says Google's Ironwood TPU, from 2025, costs about 44% less to own and run than Nvidia's GB200 server.
- **Source:** Google alters its cloud playbook, https://www.cnbc.com/amp/2026/10/28/google-alters-cloud-playbook-turning-to-partners-to-sell-more-ai-chips.html. Read in full.
- **Kind:** reported. The sales figures are forecasts. The 44% is cost per chip, not per unit of work (compare C4).
- **Current?** Yes. Nothing newer on outside sales was found; most of the revenue is due in 2027, so the forecasts are still untested.
- **Find on page:** "about 44% less to own and operate"

#### C7. Big AI companies are designing their own chips, and Broadcom builds many of them
- **Track:** status: current | by: OpenAI; SiliconANGLE; Sulat (JP Caparas) on Broadcom's results | from: outside | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: chips, openai, anthropic-company, meta, microsoft, google, inference, nvidia, benchmarks
- **What it says:** Broadcom turns customers' designs into working chips and names Google, Anthropic, OpenAI and Meta as customers. It sold $22.3 billion of AI chips in the quarter to 1 November, up 245%, and forecasts $125 billion for the next fiscal year. OpenAI's Jalapeño is built only for running models. In August OpenAI said it did 1.5 to 1.9 times more work per watt at peak than the Nvidia Blackwell systems it was compared with. In December SemiAnalysis listed a preview result 17 times better than Nvidia's Rubin per unit of power, but only at one matched delay: Jalapeño was serving 24 users at once and Rubin one, and power was assumed, not measured. Real volumes are due in 2027. Microsoft makes its own Maia chips. In August Anthropic said it is forming a team to design a chip, with no date given.
- **Source:** Broadcom, https://news.sulat.com/2026/12/14/broadcom-custom-ai-chips/ (second-hand; its author is a paid-perks ambassador for OpenAI); Jalapeño, https://openai.com/index/jalapeno-first-results/ and https://techcrunch.com/2026/08/25/openais-jalapeno-chip-is-built-for-fast-inference-at-scale-benchmarks-show/; the December preview, https://inferencex.semianalysis.com/news, with its conditions second-hand from https://www.neoteo.com/en/openai-jalapenos-agentx-benchmark-what-171-means; Anthropic, https://siliconangle.com/2026/08/05/confirming-rumors-anthropic-reveals-plan-develop-custom-chip/.
- **Kind:** reported. OpenAI's August results are its own, use rated and not measured power, and leave out Rubin. SemiAnalysis watched those runs in the lab.
- **Current?** Yes. Broadcom's figures are from its December results. No later news of Anthropic's chip was found.
- **Find on page:** "to US$125 billion from US$115 billion" ; "1.5 to 1.9 times more AI work per watt" ; "in very small volumes" ; "up to 17x Rubin’s performance per watt" ; "24 concurrent agent clients" ; "disclosed that it plans to develop a custom artificial intelligence chip"

#### C8. AMD is a distant but growing third force, and its weak point in tests was software
- **Track:** status: current | by: 24/7 Wall St. on AMD's results; SemiAnalysis (Cam Quilici, Bryan Shan and others) | from: outside | published: 2026-11-03 | checked: 2026-12-28 | shelf: 30d | about: chips, nvidia, inference, benchmarks, anthropic-company, openai
- **What it says:** AMD's data center sales nearly doubled in a year to $8.55 billion in the third quarter, as its MI450 chips began shipping. That figure includes ordinary server processors. OpenAI, Anthropic, Meta, Microsoft and Oracle are running work on its first Helios racks. In August tests of the older MI355X, results swung widely. With the open software SGLang on GLM-5.3, Nvidia was up to 5 times more cost-efficient, at 150 tokens a second per user. With AMD's own software, AMD was ahead for part of the range.
- **Source:** AMD Data Center Revenue Nearly Doubles, https://247wallst.com/cards/amd-q3-2026-earnings-amd-01m6hmj4zqap5g5ben7dy2zv78; AgentX, https://newsletter.semianalysis.com/p/agentx-inferencexv3-does-cuda-moat, AMD and GLM 5.3 sections; December results, https://inferencex.semianalysis.com/news.
- **Kind:** reported for the results, measured for the test.
- **Current?** The test covers AMD's previous chips, and their software is catching up. By 20 December the same benchmark had the MI355X ahead of Nvidia's similar B300 on GLM-5.3, by 1.12 to 1.58 times per dollar, using newer software. On DeepSeek V4.1 Flash it beat the B300 but trailed Nvidia's GB300 rack by about 2 times. No independent test of the MI450 series was found.
- **Find on page:** "Data Center revenue nearly doubled to $8.55 billion" ; "Nvidia has up to 5x better cost efficiency" ; "1.12x to 1.58x the tokens per dollar"

#### C9. Anthropic says its AI did in three days the software work that used to take six to twelve months to start using a new chip
- **Track:** status: current | by: Anthropic (Tom Brown), reported by Tom's Hardware (Shane Downing) | from: outside | published: 2026-11-16 | checked: 2026-12-28 | shelf: 120d | about: chips, anthropic-company, nvidia, coding-agents
- **What it says:** Nvidia's strongest protection has been CUDA, nearly 20 years of software that ties programs to its chips. Anthropic told investors that Claude Mythos Preview wrote or converted almost all the low-level code needed for one Claude model to read prompts on AMD's MI355X chips. It covers that one stage "at a useful level of performance", not parity with Nvidia.
- **Source:** Anthropic says Claude Mythos slashed software work to onboard AMD GPUs, https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-says-claude-mythos-slashed-software-work-to-onboard-amd-gpus-from-up-to-12-months-to-around-three-days-writing-almost-100-percent-of-kernels-autonomously-chips-away-at-nvidias-cuda-moat. Opening part read.
- **Kind:** reported. A company praising its own product to investors; not checked by anyone outside.
- **Current?** Yes. Nvidia uses AI for the same work, and C4 shows it can answer rivals within weeks, so AI-written code may help everyone.
- **Find on page:** "almost 100% of the kernels"

### D. Making them: the bottlenecks

#### D1. The finest chip features are printed with extreme ultraviolet light, from machines only one company makes
- **Track:** status: current | by: ASML | from: outside | published: undated | checked: 2026-12-28 | shelf: 365d | about: chips
- **What it says:** Shorter light prints smaller features. Extreme ultraviolet (EUV) light has a wavelength of 13.5 nanometers, more than 14 times shorter than the older kind. To make it, lasers hit tiny drops of molten tin, turning each into glowing plasma, 50,000 times a second. ASML, in the Netherlands, is the only maker.
- **Source:** Light and lasers, https://www.asml.com/en/technology/lithography-principles/light-and-lasers. Read in full.
- **Kind:** documented. The maker's explanation. Epoch AI also describes ASML as the only maker (D10).
- **Current?** Yes. The method has been the same for years, and no other maker was found.
- **Find on page:** "repeated 50,000 times every second"

#### D2. In 2025 AI chips were held back by packaging and memory, not by making the processors
- **Track:** status: current | by: Epoch AI (Venkat Somala) | from: expert | published: 2026-03-12 | checked: 2026-12-28 | shelf: 365d | about: chips, compute, nvidia
- **What it says:** An AI chip needs a processor, HBM, and "CoWoS" packaging that joins them. In 2025 Nvidia, Google, AMD and Amazon used about 90% of the world's CoWoS and HBM, but only 12% of advanced processor output. They could outbid phone makers for processors; more packaging and memory needed new factories. Packaging was tightest from late 2024 to early 2025, then memory.
- **Source:** Advanced packaging and HBM, not logic dies, were the bottlenecks, https://epoch.ai/data-insights/ai-chip-supply-chain-constraints; order of shortages, https://epoch.ai/latest/introducing-the-ai-chip-components-explorer. Both read in full.
- **Kind:** measured. A simulation from estimated volumes. Epoch's later post puts the four firms' share of CoWoS at 80 to 85% by the end of 2025, as packaging grew.
- **Current?** True of 2025. Processor factories have tightened since, as AI chips move to the newest 3-nanometer process (D7, D8).
- **Find on page:** "consuming only 12% of advanced logic die production" ; "Memory became the bottleneck in 2025"

#### D3. Memory grew to about two-thirds of the cost of an AI chip's parts, and close to half of big cloud companies' spending
- **Track:** status: current | by: Epoch AI (Venkat Somala); TrendForce | from: expert | published: 2026-08-25 | checked: 2026-12-28 | shelf: 120d | about: chips, compute, investment, data-centers
- **What it says:** Epoch estimates HBM went from about half of the parts cost in early 2024 to two-thirds by late 2025, for the four leading US designers. Counting every kind of memory in the whole data center, TrendForce estimates 47% of large cloud companies' investment in 2026 and forecasts 68% in 2027. It expected server memory contract prices to rise about 270% during 2026.
- **Source:** Introducing the AI Chip Components Explorer, https://epoch.ai/latest/introducing-the-ai-chip-components-explorer; Memory Prices Soar, https://www.trendforce.com/presscenter/news/20260825-13198.html. Both read in full.
- **Kind:** measured (Epoch, estimates) and opinion (TrendForce, a forecast by a firm that sells market data).
- **Current?** The two shares measure different things and should not be compared.
- **Find on page:** "about two-thirds by the end of 2025" ; "account for 47% of CSPs’ total CapEx in 2026"

#### D4. Memory makers say they are sold out: Micron for 2027, SK hynix effectively through 2029
- **Track:** status: disputed | by: Micron (Sanjay Mehrotra); SK hynix, reported by TrendForce | from: outside | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: chips, investment, forecasts | see: D5
- **What it says:** Micron has sold all its 2027 HBM at fixed prices. It expects ordinary memory to be scarcer in 2027 and 2028 than in 2026. SK hynix, the largest HBM maker, said in October that contracts cover over half its 2027 and 2028 capacity. Korean press report it as saying that, counting deals still being negotiated, output is effectively sold out through 2029, and that it expects shortages through 2030. One cause is physical. Today's HBM needs about three times the silicon of ordinary memory for the same capacity, and Micron expects over five times for a later generation, HBM5. So every HBM order shrinks the supply for phones and PCs. Micron's first New York factory will not produce until 2030.
- **Source:** Micron prepared remarks, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1FY27-Prepared-Remarks.pdf; SK hynix, https://trendforce.com/news/2026/10/28/news-sk-hynix-3q26-opm-hits-record-80-says-dram-hbm-effectively-sold-out-to-2029-14-lta-customers-signed.
- **Kind:** documented (Micron) and reported from Korean press (SK hynix). Sellers describing their own market at record profits: SK hynix kept 80% of its revenue as operating profit.
- **Current?** Micron's 2027 sell-out is settled: prices and volumes are agreed. How long the shortage lasts is disputed (D5).
- **Find on page:** "sold out of HBM for calendar 2027" ; "effectively sold out through 2029"

#### D5. TrendForce expects ordinary memory prices to fall from early 2028, or late 2027 if demand weakens
- **Track:** status: disputed | by: TrendForce | from: outside | published: 2026-11-27 | checked: 2026-12-28 | shelf: 120d | about: chips, data-centers, forecasts | see: D4
- **What it says:** In its main case, price rises shrink during 2027 and prices fall from the first quarter of 2028 as new factories open and server growth slows. In its gloomier case they fall from the last quarter of 2027. Its reasons include weak sales of consumer devices, power limits, doubt over US data center policy after the midterm elections, possible cuts to Nvidia's support for smaller cloud firms, and new US export rules.
- **Source:** Limited Demand Visibility and Growing Supply Chain Caution, https://www.trendforce.com/presscenter/news/20261127-13327.html. Read in full.
- **Kind:** opinion. Two scenarios from a firm that sells market data. About ordinary memory (DRAM), not HBM.
- **Current?** Newer than SK hynix's statement and older than Micron's, which disagrees (D4).
- **Find on page:** "declining across all product categories beginning in 1Q28"

#### D6. HBM prices are forecast to more than double in 2027, and chip designers are planning less memory per chip
- **Track:** status: current | by: TrendForce; SemiAnalysis (Myron Xie and others) | from: expert | published: 2026-09-29 | checked: 2026-12-28 | shelf: 120d | about: chips, nvidia, forecasts
- **What it says:** TrendForce projects a 121% rise in the average HBM price. It says designers are weighing stacks of 8 dies instead of 12, so the same supply covers more chips. SemiAnalysis reports that Nvidia's next chip, Rubin Ultra, will have 192 GB, down from 288 GB on today's Rubin. A year earlier 1 TB had been expected, though for a version with twice as many processor dies. This reverses years of growth in memory per chip.
- **Source:** HBM Supply Constraints Persist, https://www.trendforce.com/presscenter/news/20260929-13255.html, read in full; Long Live the Short King, https://newsletter.semianalysis.com/p/long-live-the-short-king-why-4-hi, free part.
- **Kind:** reported. A price forecast and an analyst's report of an unannounced design.
- **Current?** Micron confirmed 2027 prices are much higher. Nvidia had not announced the 192 GB figure in anything read here. Memory per rack still matters for very large models, so check a system's total, not the chip's.
- **Find on page:** "projected to jump 121%" ; "downgrade to 192GB from 288GB per GPU"

#### D7. TSMC, which makes most advanced processors, says AI demand is still far above what it can supply
- **Track:** status: current | by: TSMC (C.C. Wei, Wendell Huang) | from: outside | published: 2026-10-15 | checked: 2026-12-28 | shelf: 120d | about: chips, compute, investment
- **What it says:** TSMC makes about 90% of the world's most advanced chips. In October it said the gap between supply and demand was "still quite big", though it now sends its own people to check that customers' data centers are really being built. It is spending $60 to $64 billion in 2026. New 3-nanometer factories open in Taiwan in the first half of 2027 and 2028, in Arizona in the third quarter of 2027 and in Japan in 2028.
- **Source:** TSMC Q3 2026 earnings call transcript, https://www.fool.com/earnings/call-transcripts/2026/10/15/tsmc-tsm-q3-2026-earnings-call-transcript/; 90% share, https://epoch.ai/data-insights/ai-chip-supply-chain-constraints.
- **Kind:** documented, through a third-party transcript with small errors. A supplier on its own market.
- **Current?** Newest quarterly statement. It was made before the November sell-off.
- **Find on page:** "gap between demand and supply are still quite big"

#### D8. AI was forecast to take about 60% of TSMC's 3-nanometer output in 2026 and 86% in 2027, squeezing out phones and PCs
- **Track:** status: current | by: SemiAnalysis (Ivan Chiam, Myron Xie and others) | from: expert | published: 2026-03-12 | checked: 2026-12-28 | shelf: 120d | about: chips, compute, forecasts, nvidia, google
- **What it says:** Nvidia, Google, Amazon and AMD all moved to the same process at about the same time. New factory space takes years, so growth for one buyer means less for another. If a quarter of the phone makers' 2026 share were handed over, it would make about 0.7 million more Rubin chips, provided there was memory and packaging to go with them.
- **Source:** The Great AI Silicon Shortage, https://newsletter.semianalysis.com/p/the-great-ai-silicon-shortage. Free part only.
- **Kind:** opinion. One firm's model.
- **Current?** A March forecast, not checked against actual output. Weak phone and PC sales, reported by Micron and TSMC, point the same way.
- **Find on page:** "just under 60% of N3 output"

#### D9. ASML says the machines it plans to build will not meet demand in 2027 or 2028
- **Track:** status: current | by: ASML (Christophe Fouquet), via StorageNewsletter and Unite.AI | from: outside | published: 2026-10-14 | checked: 2026-12-28 | shelf: 120d | about: chips, investment, forecasts
- **What it says:** ASML expects to ship about 65 standard EUV machines in 2026, over 50% more than in 2025. It plans capacity for 30% more in 2027 and is studying another 30% for 2028, or more. By simple multiplication that is about 85, then 110. Some customers already want to order for 2029 and 2030.
- **Source:** ASML release, https://www.storagenewsletter.com/2026/10/27/asml-fiscal-3q26-financial-results/; volumes, https://unite.ai/asml-warns-2027-2028-chip-tool-output-will-fall-short-of-ai-demand (written by an AI agent from ASML's release and video). ASML's own filing refused to load.
- **Kind:** documented for the statement, reported for the volumes.
- **Current?** Yes. If it delivers, ASML would reach about 100 machines a year sooner than Patel assumed in March (D10).
- **Find on page:** "will not fully meet the demand" ; "low-NA EUV capacity of around 65 systems"

#### D10. AI chips are taking a growing slice of the world's EUV capacity, which Dylan Patel expects to become the hard ceiling by 2028 or 2029
- **Track:** status: current | by: Epoch AI (Luukas Heydemann); SemiAnalysis (Dylan Patel) | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 365d | about: chips, compute, nvidia, forecasts
- **What it says:** Epoch estimates Nvidia's AI chips used 6 to 9% of EUV capacity in 2026, up from about 1% in 2023. Their use grew 1.7 times in 2026 while capacity grew 1.25 times, and most of the rise since 2023 came from memory. Patel's sum in March: a gigawatt of Rubin chips needs about 3.5 machines' work, and roughly 700 machines may exist by 2030. That would allow 200 gigawatts of AI chips a year if nothing else were made, which will not happen. His point is that factories take two to three years to build and data centers can take less than one.
- **Source:** Nvidia's AI chips and EUV, https://epoch.ai/data-insights/nvidia-euv-capacity-share, main text; Dylan Patel on the Dwarkesh Podcast, https://www.dwarkesh.com/p/dylan-patel, "ASML will be the #1 constraint".
- **Kind:** measured (Epoch, a model with many estimated inputs; late 2026 is a forecast) and opinion (Patel, a rough sum in conversation).
- **Current?** The share is still small enough that AI could grow by outbidding others for years. The date of any ceiling is untested.
- **Find on page:** "used 6–9% of the world’s EUV capacity" ; "three and a half EUV tools satisfies a gigawatt"

#### D11. Analysts disagree on whether chips or electricity will run short next
- **Track:** status: disputed | by: BloombergNEF; SemiAnalysis (Jeremie Eliahou Ontiveros and others) | from: outside | published: 2026-10-19 | checked: 2026-12-28 | shelf: 120d | about: chips, data-centers, energy, forecasts | see: D10
- **What it says:** In July BloombergNEF compared its US data center forecast for 2033 with a high-end scenario based on chip sales alone. Because of energy limits, the forecast was 63 gigawatts lower. In October SemiAnalysis forecast over 50 gigawatts of new data centers worldwide in 2027 alone. It called the problem of generating power broadly solved and said memory and processors could become the main limit in 2027 and 2028.
- **Source:** Six Things to Know About BNEF's New US Data Center Capacity Outlook, https://about.bnef.com/insights/data-centers/six-things-to-know-about-bnefs-new-us-data-center-capacity-outlook/; Datacenters 2027, https://newsletter.semianalysis.com/p/datacenters-2027-the-year-of-acceleration, free part.
- **Kind:** opinion. Two firms that sell these forecasts, over different years and areas.
- **Current?** Both came before the US midterm elections in November, which TrendForce says could slow building (D5). See "Data centers, energy and the environment".
- **Find on page:** "63GW gap in capacity" ; "power generation problem has broadly been solved"

### E. China's chips

#### E1. Epoch estimates Huawei will make under 4% as much AI computing power as Nvidia in 2026
- **Track:** status: current | by: Epoch AI (Venkat Somala) | from: expert | published: 2026-09-04 | checked: 2026-12-28 | shelf: 365d | about: chips, china, nvidia, export-controls, forecasts
- **What it says:** Its middle estimate is 1.5 million Huawei chips against 5.9 million from Nvidia, each far weaker. Huawei's Ascend 950 has about half the 8-bit speed of Nvidia's 2022 H100. HBM is the main limit. With only Chinese-made HBM, Huawei's output could stay around 1% of Nvidia's through 2028. Epoch expects its chips to trail by three to four years until at least 2030.
- **Source:** Will Huawei catch up to Nvidia by 2030?, https://epoch.ai/publications/huaweis-roadmap-to-2031, key takeaways and production sections.
- **Kind:** measured. A model with wide uncertainty over China's memory supply and smuggling; at the edge of its range Huawei reaches 6%.
- **Current?** Yes; it was revised on 24 September, after Huawei's new roadmap. The comparison is on paper, and Epoch thinks real performance is lower because of weaker software. More in `Chinese AI labs.md`, E4.
- **Find on page:** "less than 4% as much AI compute" ; "could stay around 1% of Nvidia’s through 2028"

#### E2. Huawei's answer to weaker chips is to connect more of them and release a new one every year
- **Track:** status: current | by: Huawei (David Wang) | from: outside | published: 2026-09-17 | checked: 2026-12-28 | shelf: 120d | about: chips, china
- **What it says:** Huawei says its Ascend 960DT will arrive in the first quarter of 2027, three quarters early, with the 970 in 2028 and the 980 in 2029. Its new Atlas 960E joins up to 4,096 chips with optical links into one system. Nvidia's standard rack joins 72. Huawei says a cluster can grow to a million chips. It also designs its own HBM, announced in 2025.
- **Source:** Huawei Connect 2026 keynote, https://www.huawei.com/en/news/2026/9/hc-wang-keynote, read in full; memory, https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech.
- **Kind:** documented. A maker's roadmap; dates and speeds are promises.
- **Current?** The latest roadmap found. A 2025 plan for a 15,488-chip Atlas 960 was not mentioned; it may be a separate product. Large systems need more chips and power, which is why low output (E1) matters.
- **Find on page:** "three quarters ahead of the company's original roadmap" ; "two proprietary HBMs for the Ascend 950"

#### E3. SemiAnalysis expects DeepSeek to rely mainly on Huawei chips by 2028, or even 2027
- **Track:** status: disputed | by: SemiAnalysis | from: expert | published: 2026-10-21 | checked: 2026-12-28 | shelf: 120d | about: chips, china, deepseek, forecasts | see: E1
- **What it says:** After testing an Ascend 950PR chip, the firm called Huawei's software "right at the frontier" while putting the hardware perhaps five or more years behind. DeepSeek released Huawei versions of six of its software tools on 30 September, though only one was usable when the firm wrote.
- **Source:** The Huawei-DeepSeek Symbiosis, https://newsletter.semianalysis.com/p/huawei-deepseek. Free part only.
- **Kind:** opinion, resting partly on low-level tests, not on running whole models.
- **Current?** Disputed. Epoch says the software is much less mature and that DeepSeek once failed to finish a training run on Huawei chips. The detail and both sides are in `Chinese AI labs.md`, E2, E4 and E5.
- **Find on page:** "DeepSeek will likely be primarily using Huawei" ; "the software is right at the frontier"

### F. Deals, prices and the argument over paying for it

#### F1. Announced gigawatts are ceilings that mix options, letters of intent and overlapping deals
- **Track:** status: current | by: Air Street Capital (Nathan Benaich) | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: chips, compute, anthropic-company, openai, data-centers
- **What it says:** Deals are quoted in gigawatts of electricity because power is the easiest common measure. This tracker warns that its totals cannot show what is running or owed. OpenAI's list includes a letter of intent with Nvidia for at least 10 GW, a 10 GW target with Broadcom, and up to 6 GW from AMD, of which 1 was binding at signing. Anthropic's 12 GW ceiling is 5 from Google and Broadcom, up to 5 from Amazon and up to 2 from AMD. A further 2.6 GW of Nvidia chips is listed apart, because it may overlap with other deals.
- **Source:** State of AI Report Compute Index, https://www.stateof.ai/compute, "Frontier-lab compute plans". That section read.
- **Kind:** reported. An investment firm's tracker.
- **Current?** Data to 16 December 2026. Trackers differ: a report on Broadcom's results says Anthropic has also committed to a further 10 GW of Google's chips in 2028 (C7's first source).
- **Find on page:** "letters of intent, conditional orders and options"

#### F2. Anthropic spreads Claude across four chip families, and in 2026 signed for far more of each
- **Track:** status: current | by: Anthropic; AMD | from: anthropic | published: 2026-07-22 | checked: 2026-12-28 | shelf: 120d | about: chips, anthropic-company, compute, google, amazon, nvidia
- **What it says:** In April it committed over $100 billion across ten years to Amazon for up to 5 GW, and said it already used over a million Trainium2 chips. It already used Google's TPUs, and a much larger supply through Google and Broadcom starts in 2027. In May it took all of SpaceX's Colossus 1 site, with over 220,000 Nvidia chips. In July AMD agreed to supply up to 2 GW from 2027 and to invest up to $5 billion. Using several kinds of chip lets it buy whatever is available, at the price of checking quality on each (A8).
- **Source:** Amazon, https://www.anthropic.com/news/anthropic-amazon-compute; SpaceX, https://www.anthropic.com/news/higher-limits-spacex; AMD, https://ir.amd.com/news-events/press-releases/detail/1292. All read.
- **Kind:** documented. The parties' own announcements.
- **Current?** Whether Amazon's promised near-gigawatt arrived by the end of 2026 was not confirmed. `Anthropic the company.md`, D1 to D6, has the totals (about $895 billion in the November filing), exit clauses and later deals.
- **Find on page:** "over one million Trainium2 chips" ; "over 220,000 NVIDIA GPUs" ; "up to 2 gigawatts of AMD Instinct"

#### F3. Chip sellers now back their own customers' debts: Nvidia's guarantees could cost up to $118 billion
- **Track:** status: current | by: 24/7 Wall St. (Omor Ibne Ehsan) on Nvidia's filing; IBTimes; Sulat on Broadcom | from: outside | published: 2026-12-10 | checked: 2026-12-28 | shelf: 120d | about: nvidia, chips, investment, openai, anthropic-company, data-centers
- **What it says:** Of the $118 billion, $105 billion covers one Ohio campus leased to OpenAI, and takes effect building by building, the first expected in Nvidia's fiscal 2029. Nvidia had paid nothing on its guarantees so far. It also has $390 billion of supply and capacity commitments, and has agreed to spend up to $32 billion on smaller cloud firms' computing, mostly not yet in force. Broadcom's similar guarantees are about $1.5 billion now and expected near $50 billion by late 2027, partly for Anthropic. If demand fell, these bills would arrive just as sales slowed.
- **Source:** Nvidia's 10-Q, https://247wallst.com/investing/2026/12/10/nvidias-10-q-shows-up-to-9-5-billion-of-guarantees-for-its-ai-cloud-partners/; terms, https://www.ibtimes.com/nvidia-ai-infrastructure-guarantees-reach-118-billion-3809904; Broadcom, https://news.sulat.com/2026/12/14/broadcom-custom-ai-chips/. The filing itself refused to load.
- **Kind:** reported from filings. These are maximums, not expected losses.
- **Current?** As of 25 October 2026. The wider argument is in "AI business, funding and the bubble question".
- **Find on page:** "for a total of $118.0 billion" ; "supply and capacity commitments reached $390 billion" ; "about US$50 billion by the end of fiscal 2027"

#### F4. Nvidia's sales doubled in a year to $115.8 billion a quarter, and its chief left and returned within 11 days
- **Track:** status: current | by: Nvidia; CNBC (Ashley Capoot, Seema Mody) | from: outside | published: 2026-11-23 | checked: 2026-12-28 | shelf: 120d | about: nvidia, chips, business, people, china, export-controls
- **What it says:** Data centers brought in $107.6 billion of the quarter to 25 October. Nvidia forecast $130 billion for the next quarter, with none from data center chips in China, and a gross margin of 71 to 72%, down from about 75%. Jensen Huang resigned on 12 November after reports of affairs, one with a woman alleged to be a Chinese spy. The board reinstated him on 23 November and said there was no national security risk. An independent investigation continues. SemiAnalysis argued on 12 November that the real cause was chip smuggling to China; that is its own reading.
- **Source:** Results, https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027; resignation, https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition; return, https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html; the other view, https://newsletter.semianalysis.com/p/nvidia-and-the-world-without-jensen, free part.
- **Kind:** documented (results, resignation) and reported (the rest). CNBC dates the resignation 13 November; Nvidia's own notice is dated the 12th.
- **Current?** He was chief executive in late December. No finding from the investigation was seen.
- **Find on page:** "not assuming any Data Center compute revenue" ; "Jensen Huang has resigned as President" ; "poses no national security risk"

#### F5. A four-year-old Nvidia H100 still rented for about $2.70 to $3.10 an hour in late December 2026
- **Track:** status: current | by: Ornn; Silicon Data | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: chips, compute, pricing, nvidia
- **What it says:** On 27 December one index stood at $2.66 per chip per hour, down 13% in a month. The other stood at $3.14 and had stayed between $3.04 and $3.21 since late November. Four cloud companies' posted prices, last read in October, were higher, from $3.49.
- **Source:** Ornn, https://data.ornn.com/markets/h100-sxm; Silicon Data, https://www.silicondata.com/products/silicon-index/h100. Free data read.
- **Kind:** measured. Two commercial indexes with different methods and sellers.
- **Current?** Changes daily; open the pages. One month and two conflicting indexes are too little to call a trend.
- **Find on page:** "within a 30-day range" ; "drawn from observations across neo-cloud providers"

#### F6. Whether old chips keep their value is disputed, and it decides how profitable AI data centers really are
- **Track:** status: disputed | by: SemiAnalysis (Dylan Patel); Rillor | from: expert | published: 2026-11-10 | checked: 2026-12-28 | shelf: 120d | about: chips, compute, investment, finance | see: F5
- **What it says:** Companies spread the cost of a chip over the years they expect to use it. A longer life means higher profits on paper now. A review of nine companies' filings found lives of up to six years; six of seven recent changes made them longer, while Amazon cut some from six to five, citing faster technology change. Skeptics such as Michael Burry say three years or less is realistic. Patel answered in March that an H100, Nvidia's 2022 chip, was worth more than it had been three years earlier, because computing is scarce and better models earn more from each chip. He put its cost at $1.40 an hour over five years, with some new deals as high as $2.40.
- **Source:** Dylan Patel on the Dwarkesh Podcast, https://www.dwarkesh.com/p/dylan-patel, first section; Rillor's review, https://rillor.com/insights/gpu-depreciation-and-useful-life/report, summary.
- **Kind:** opinion (Patel) and measured (the review of filings). Burry's view is as Patel and the host describe it.
- **Current?** Rents support Patel so far (F5), but that depends on the shortage lasting. The review found no verified resale price for data center GPUs.
- **Find on page:** "an H100 is worth more today than" ; "Amazon shortened a subset of servers"

#### F7. A leading critic argues that demand for AI chips is mostly two loss-making labs spending their suppliers' money
- **Track:** status: disputed | by: Ed Zitron | from: outside | published: 2026-05-04 | checked: 2026-12-28 | shelf: 120d | about: compute, chips, investment, business, openai, anthropic-company | see: D7
- **What it says:** Google, Amazon and Microsoft invest in OpenAI and Anthropic, which spend the money renting those companies' computers. Leaving out the two labs, Meta and the cloud companies that serve them, he estimates under $1 billion of real demand. Suppliers report far more orders than they can fill (D7), but that does not show who ends up paying.
- **Source:** The AI Compute Demand Story Is A Lie, https://www.wheresyoured.at/premium-the-ai-compute-demand-story-is-a-lie/. Free part only.
- **Kind:** opinion. A prominent critic; the demand figure is his own estimate.
- **Current?** Partly overtaken by events. Anthropic later reported about $17 billion of revenue in a single quarter (`Anthropic the company.md`), against the $18 billion he quoted as its plan for all of 2026. The circular financing he describes has grown (F3).
- **Find on page:** "less than $1 billion of actual AI compute"

#### F8. Dario Amodei says a lab that buys computing power on too hopeful a forecast could go bankrupt
- **Track:** status: current | by: Anthropic (Dario Amodei) | from: anthropic-person | published: 2026-02-13 | checked: 2026-12-28 | shelf: 365d | about: compute, anthropic-company, investment, forecasts
- **What it says:** Data centers must be reserved a year or two ahead, so labs buy on a guess. He said that if he bought for $1 trillion of revenue and got $800 billion, nothing could save the company. The other risk is having too little to serve customers. He guessed the industry was adding 10 to 15 GW in 2026 and tripling each year.
- **Source:** Dwarkesh Podcast, https://www.dwarkesh.com/p/dario-amodei-2, section on buying compute.
- **Kind:** opinion. A chief executive explaining his own choices.
- **Current?** Said before Anthropic's large deals of April to July (F2). It explains both why labs run short and why they want deals they can leave. The tripling is faster than Epoch's measured growth (B2), though the two count different things.
- **Find on page:** "no hedge on earth that could stop me"

### G. An older forecast, checked

#### G1. A 2024 forecast named the right bottlenecks: packaging and memory first
- **Track:** status: partly | by: Epoch AI (Jaime Sevilla and others) | from: expert | published: 2024-08-20 | checked: 2026-12-28 | shelf: 365d | about: chips, compute, scaling, forecasts | see: D8
- **What it says:** Epoch asked whether training runs 10,000 times bigger than GPT-4's would be possible by 2030, and said probably, with electricity and chip-making as the tightest limits. For chips it expected packaging and HBM to set the pace, and processor factories not to be the main limit.
- **Source:** Can AI scaling continue through 2030?, https://epoch.ai/blog/can-ai-scaling-continue-through-2030, summary and "Chip manufacturing capacity".
- **Kind:** opinion. A careful forecast with wide ranges.
- **Current?** Partly. Packaging and memory were the limits in 2025 (D2). Processor factories have tightened sooner than it suggested (D7, D8). The 2030 answer is still open; see `Pretraining, data and scaling laws.md`.
- **Find on page:** "2e29 FLOP will likely be feasible"

## Not covered

- **Independent tests of the newest chips.** None was found for Google's eighth-generation TPU or AMD's MI450 series. OpenAI's Jalapeño has only previews (C7), and most of Rubin's figures still lean on Nvidia. Nearly all public comparisons come from one firm, SemiAnalysis, whose fuller data is behind a paywall.
- **Training comparisons.** The tests here are mostly about running models. MLPerf Training's November results include Rubin and Google's seventh-generation TPU for the first time, but the result tables were not analyzed: https://mlcommons.org/2026/11/mlperf-training-v6-1-results/.
- **Other makers.** Samsung's and Intel's chip factories, Samsung's memory, Meta's and Microsoft's chips, and Chinese makers other than Huawei are only touched on.
- **Raw materials and smaller parts.** Helium, circuit boards, lasers and networking parts were reported tight and not researched.
- **Filings that would not load.** Nvidia's, Anthropic's and ASML's US filings were read only through others.
- **Investment advice.** Prices and forecasts here describe the industry. They are not a guide to buying shares.
