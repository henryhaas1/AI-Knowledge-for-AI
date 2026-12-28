# Reasoning models and thinking time

How models that think before answering work: writing out steps, how that habit is trained, what more thinking, more attempts and more agents buy, what the effort settings do, and where reasoning breaks. Which effort to choose in Claude is in "Current models"; whether the written reasoning is honest is in "AI control, monitoring and containment"; the training method in general is in "Post-training - RLHF, constitutional AI and reinforcement learning"; organizing teams of agents is in "Many agents working together".

## In short

As of 2026-12-28.

- **What thinking is.** A model writes one token (a word or piece of one) at a time. Thinking gives it scratch space to try, check and discard before the answer, and lets it do step-after-step work that a single pass cannot (A1, A3). It adds no facts the model lacks (A1, F2).
- **How it is trained.** The public recipe is reinforcement learning on questions whose answers can be checked by a program, then teaching smaller models by copying (B1, B2, B4). Whether that creates new ability or mostly makes the model's existing good answers more likely is unsettled (B6, B7).
- **What it has achieved.** Google's model earned an officially graded gold-level score at the 2025 maths olympiad, and in 2026 two Chinese companies claimed full marks. Unreleased OpenAI models settled two famous open problems in 2026 (H1, H2).
- **Gains cost multiplicatively more.** On maths, each further step up in score tends to need several times the compute (C1, D3). On unsolved maths problems the curve had not flattened at the largest budgets tried: $9,600 a problem for GPT-6 Astra and about $6,300 for GPT-6.2 Astra. But the newer model, out 75 days later, solved more with one $300 attempt than the older one did with $9,600 (D3, D4).
- **Checking is the bottleneck.** Many attempts pay off when something reliable can say which one is right. Without that, picking the winner stalled at around 100 tries in a 2024 study of maths problems (C3). More compute tends to help most where the model can test its own work (D1).
- **The top effort setting is not always worth it.** Average scores usually rise with effort, but on easy tasks the top level can cost many times more for the same result. Where success can be checked, start low and raise effort only after a failure (E2). Test it on your own task: on one set of games GPT-6.3 Astra was both better and cheaper at the top setting (E1). Extra effort did nothing for product choices and helped GPT-5.5 name real references (E3, E4).
- **Use thinking for problems, not for recall.** In tests of 2025 models, longer thinking could hurt when the question was a matter of memory, or when the input held misleading material (F1, F2, F3). Look the fact up or clean the input instead. Telling a reasoning model to "think step by step" adds little, even compared with telling it to answer directly (A5).
- **Setup and budget can change a score as much as the model does.** On one set of games, GPT-6 Astra scored 98% at low effort when its earlier reasoning was kept and old context summarized, against 63% at top effort with neither. The two settings changed together, so neither can be credited alone (E5). Keep earlier reasoning in long tasks, and compare scores only when tokens, attempts and setup match (C4, D1, D2).
- **What changed in late 2026.** Frontier models solve the same contest problems with several times fewer tokens, and the price of a given score keeps falling fast (G1, G2). GPT-6 Astra can do much harder contest maths without writing anything down than the model before it, though some of that jump may come from problems seen in training (G5).
- **Old failure studies need care.** The famous "collapse" and "irrelevant sentence" results were measured on 2024 and 2025 models, parts of the first were test faults, and no re-test on late-2026 models was found (F4, F5, F7, F8).

## Where sources disagree

**Did reasoning models "collapse", or did the test?** Apple's researchers (F5) and Gary Marcus (F8) say models fail on puzzles well before they run out of room to write. Alex Lawsen (F6) says output limits and unsolvable puzzles explain much of it, and Sébastien Bubeck of OpenAI (F8) says models from GPT-5.5 on do not have the problem. The one replication found some truth in each: the river puzzle was a test fault, the Tower of Hanoi failures were not only that (F7). A public re-run on current models, with no tools and only solvable cases, would settle it. Nobody seems to have published one.

**Does reinforcement learning add ability?** A Tsinghua-led team says it mostly raises the odds of answers the base model could already reach (B6). Nvidia says training long enough reaches problems the base model never solves (B7). Both used open models, and the two may hold at different training lengths. Results from a frontier lab with the base model's many-attempt scores beside the trained model's would settle it.

**Is a team of agents as good as one agent thinking longer?** Toby Ord, reading OpenAI's charts, finds a large penalty (D5). Epoch AI found none on research maths with GPT-6.2 Astra (D6). METR found teams help on tasks with fast, clear scoring and hurt where agents had to invent their own measure of success (D7). A pooled study of debating agents found they mostly did no better than asking one model several times, though few of its comparisons matched the budget (D8). These used different tasks, models and comparisons, so the task probably decides. The test needed is teams against single long runs at equal budget across many kinds of task.

**Is reinforcement learning running out?** Ord argued in October 2025 that it needs about 10,000 times more compute to match what 100 times more thinking buys, and was near its limit (B8). Jean-Stanislas Denain, then at Epoch AI and speaking for himself, answered that the data is too thin and that the cost of a given result falls quickly (B9). Labs publishing training compute with real numbers on the axis would settle it.

**Is the thinking text really reasoning?** Subbarao Kambhampati's group says the words may be incidental (F9). Work on abstraction puzzles points both ways: some right answers rest on wrong rules, while internal signals suggest stable concepts (F10). Kambhampati's stated condition for relying on the text is evidence, beyond circumstantial, that it matches the model's internal computation.

## Findings

### A. What thinking is and why it helps

#### A1. Thinking gives a model room to test and check before it commits, but adds no facts
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: thinking, accuracy
- **What it says:** Claude writes one token at a time, so without thinking its first words are already the answer. Thinking gives it room to restate the problem, test approaches, check results and drop dead ends, then write the answer from that work. It does not add facts: the model still has only the prompt, tool results and its training. The amount adapts to the request, from none for a one-fact question to a lot for a hard bug, and it can also think after each tool result.
- **Source:** Thinking, https://platform.claude.com/docs/en/build-with-claude/thinking, "What thinking does". Section read.
- **Kind:** documented. The maker's explanation of its product, with no measurements on the page.
- **Current?** Live documentation read on 28 December 2026. The point about facts is backed by an outside study (F2).
- **Find on page:** "Thinking doesn’t add facts"

#### A2. Showing a large model a few examples with the steps written out sharply raised its maths and logic scores
- **Track:** status: partly | by: Google (Jason Wei, Denny Zhou and others) | from: expert | published: 2022-01-28 | checked: 2026-12-28 | shelf: never | about: prompting, history, math | see: A5
- **What it says:** This paper named "chain of thought". The prompt includes a few worked examples with intermediate steps, and the model copies the pattern, so each step it writes becomes something the next step can build on. With eight examples, a model of 540 billion parameters set a new best on GSM8K, a set of school maths word problems. The benefit appeared only in very large models of that time.
- **Source:** Chain-of-Thought Prompting Elicits Reasoning in Large Language Models, https://arxiv.org/abs/2201.11903. Abstract read by the editor, scaling sections by a researcher.
- **Kind:** measured. Peer-reviewed (NeurIPS 2022), partly on Google's own models.
- **Current?** The idea underlies today's reasoning models. The size limit is out of date (B4), and asking for steps now adds little on models trained to think (A5).
- **Find on page:** "just eight chain of thought exemplars"

#### A3. In theory, writing steps lets a transformer do one-after-another computation that a single pass cannot
- **Track:** status: current | by: Zhiyuan Li, Hong Liu, Denny Zhou and Tengyu Ma | from: expert | published: 2024-02-20 | checked: 2026-12-28 | shelf: never | about: transformers
- **What it says:** A transformer (the design behind language models) has a fixed number of layers, so one pass can do a lot side by side but only a limited number of steps in sequence. The authors prove that written steps lift this limit: with enough of them, a fixed-depth model can solve far harder classes of problem. In experiments, writing steps helped greatly on tasks that are hard to do in parallel, such as repeated squaring, and most in shallow models.
- **Source:** Chain of Thought Empowers Transformers to Solve Inherently Serial Problems, https://arxiv.org/abs/2402.12875. Abstract only.
- **Kind:** measured, plus mathematical proof about idealized models. It says what is possible, not what a trained model does.
- **Current?** A mathematical result, so it stands. How much newer models can do inside one pass is growing (G4, G5).
- **Find on page:** "perform inherently serial computation"

#### A4. Prompted step-by-step reasoning helped mainly on maths and logic, much less elsewhere
- **Track:** status: partly | by: UT Austin and others (Zayne Sprague and others) | from: expert | published: 2024-09-18 | checked: 2026-12-28 | shelf: 365d | about: prompting, math
- **What it says:** An analysis of over 100 papers, plus tests of 14 models on 20 datasets, found strong gains mainly on maths and logic. On MMLU, a broad knowledge test, answering directly did about as well unless the question or the answer contained an equals sign. Much of the gain came from carrying out symbolic steps, and a dedicated solver program did that part better.
- **Source:** To CoT or not to CoT?, https://arxiv.org/abs/2409.12183. Abstract only.
- **Kind:** measured. Peer-reviewed (ICLR 2025).
- **Current?** About prompting 2024 models. Not re-tested on newer ones in anything found, but 2026 work still finds tasks where extra compute does little (D2, E3).
- **Find on page:** "much smaller gains on other types of tasks"

#### A5. Telling a reasoning model to "think step by step" buys little and costs time
- **Track:** status: partly | by: Wharton (Lennart Meincke, Ethan Mollick, Lilach Mollick, Dan Shapiro) | from: expert | published: 2025-06-08 | checked: 2026-12-28 | shelf: 365d | about: prompting | see: A2
- **What it says:** On 198 PhD-level science questions, each asked 25 times per condition, the instruction was compared with telling the model to answer directly. It changed average scores by +2.9% for o3-mini, +3.1% for o4-mini and -3.3% for Gemini 2.5 Flash, while taking 20 to 80% longer. Models without built-in reasoning gained more on average, up to 13.5%, but some became less consistent.
- **Source:** Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting, https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/. Summary page read in full, not the full report.
- **Kind:** measured. A technical report, not peer-reviewed; one test, 2024 and 2025 models.
- **Current?** Only shown on 2024 and 2025 models; nothing newer was found that reverses it. For current Claude models, see "Prompting" and "Current models".
- **Find on page:** "gains rarely worth the time cost"

### B. How models are trained to reason

#### B1. OpenAI's o1 showed scores rising both with more training to reason and with more time to think
- **Track:** status: history | by: OpenAI | from: expert | published: 2024-09-12 | checked: 2026-12-28 | shelf: never | about: thinking, rl, openai, history, math
- **What it says:** o1 was trained with reinforcement learning (trial and error with a reward) to write a long private chain of thought before answering. On the 2024 AIME, a hard school maths exam, GPT-4o averaged 12%. o1 got 74% with one try, 83% taking the most common of 64 answers, and 93% when a learned scorer ranked 1,000 answers. OpenAI hid the raw reasoning and showed a summary, citing user experience, competition and keeping the option to monitor it.
- **Source:** Learning to reason with LLMs, https://openai.com/index/learning-to-reason-with-llms/. Relevant sections read.
- **Kind:** measured. A company testing its own product; its scaling charts give no absolute compute figures.
- **Current?** A record of where reasoning models began. Others have since shown both effects (B2, D1, D3).
- **Find on page:** "consistently improves with more reinforcement learning (train-time compute)"

#### B2. DeepSeek showed that rewarding right answers alone teaches a base model to think longer and recheck itself
- **Track:** status: current | by: DeepSeek | from: expert | published: 2025-01-22 | checked: 2026-12-28 | shelf: 365d | about: rl, post-training, deepseek, deepseek-r1
- **What it says:** R1-Zero started from a model with no human-written reasoning examples and was rewarded by simple rules, such as whether the final answer was right. Its AIME 2024 score rose from 15.6% to 77.9% in training, its answers grew longer, and habits such as reflecting and trying another route became common. The released R1 added a small set of examples and further stages, partly to make the reasoning readable. A Singapore team later found that the "wait" moments DeepSeek presented as learned were already in the base model, and that the training method itself lengthened answers, especially wrong ones. So longer reasoning is not by itself better reasoning.
- **Source:** DeepSeek-R1, https://arxiv.org/html/2501.12948, main results and supplement. Read in part. The critique: Understanding R1-Zero-Like Training (Sea AI Lab, National University of Singapore), https://arxiv.org/abs/2503.20783, 26 March 2025, abstract only.
- **Kind:** measured. The maker's own model; later published in Nature (2025).
- **Current?** Still the standard public account of how reasoning is trained. Closed labs do not publish theirs. How much was new, and how much was already in the base model, is argued over (B6, B7).
- **Find on page:** "from an initial 15.6% to 77.9%"; "artificially increases response length (especially for incorrect outputs)"

#### B3. Claude's first thinking mode was the same model given more time, not a separate one
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-02-24 | checked: 2026-12-28 | shelf: never | about: thinking, rl, sonnet-3.7, history
- **What it says:** Claude 3.7 Sonnet could answer at once or think first. Anthropic said turning thinking on did not switch models or strategies; it let the same model spend more effort. The system card says it was trained to do this with reinforcement learning. Developers could set a budget of thinking tokens, and the model usually stopped short of it.
- **Source:** Claude's extended thinking, https://www.anthropic.com/news/visible-extended-thinking, read in full. Training detail: Claude 3.7 Sonnet System Card, section 1.2, https://assets.claude.com/9ff93dfa8f445c932415d335c88852ef47f1201e.pdf, read by a researcher.
- **Kind:** documented. Anthropic describing its own model.
- **Current?** A record of 2025. Fixed budgets have given way to adaptive thinking and effort levels (see "Current models").
- **Find on page:** "it generally stops short"; "trained to do this via reinforcement learning"

#### B4. A small model learns to reason better by copying a strong reasoner than by its own trial and error
- **Track:** status: current | by: DeepSeek | from: expert | published: 2025-01-22 | checked: 2026-12-28 | shelf: 365d | about: rl, distillation, deepseek, deepseek-r1
- **What it says:** Training small open models on about 800,000 samples from R1 (called distillation) gave strong reasoning. Even a 1.5-billion-parameter one beat GPT-4o and Claude 3.5 Sonnet on maths tests. A 32B model taught this way clearly beat the same base model put through over 10,000 steps of reinforcement learning. Early trials of reinforcement learning on a 7B and a 16B model gave no real gain on AIME, though a later 7B maths model did improve.
- **Source:** DeepSeek-R1, https://arxiv.org/html/2501.12948, distillation appendix and "key findings". Read in part.
- **Kind:** measured. The maker's own experiments; the comparison models did not have built-in reasoning.
- **Current?** Fits a later finding that copying a stronger model adds new patterns (B6). Copying a rival's model is covered in "Chinese AI labs", the method in "Making models cheaper, smaller and faster".
- **Find on page:** "performs significantly better than Qwen2.5-32B-Zero"

#### B5. Grading every step beat grading only the answer in 2023, but DeepSeek dropped it, and tree search, for large-scale training
- **Track:** status: partly | by: OpenAI (Hunter Lightman and others); DeepSeek | from: expert | published: 2025-01-22 | checked: 2026-12-28 | shelf: 365d | about: rl, post-training, openai, deepseek
- **What it says:** In 2023 OpenAI trained a grader on 800,000 human judgments of single steps. Using it to pick the best of many solutions solved 78.2% of a set of maths problems, against 72.4% for a grader of final answers and 69.6% for majority vote. In 2025 DeepSeek reported that step grading was not worth it in large-scale training: steps are hard to define, and models learn to game the grader. Tree search, the method behind AlphaGo, also failed to improve the model round after round, because the space of possible text is far larger than a board game's. Both could still help when answering.
- **Source:** Let's Verify Step by Step, https://arxiv.org/html/2305.20050, results. DeepSeek-R1, https://arxiv.org/html/2501.12948, "Unsuccessful Attempts". Those sections read.
- **Kind:** measured. Two labs on their own models. DeepSeek gives no numbers for the failures and says they do not prove the methods cannot work.
- **Current?** The 2023 advantage holds for ranking answers, not for large-scale training as DeepSeek did it. No later source was found that overturns either, but closed labs do not say what they use.
- **Find on page:** "performance gap widens as N increases"; "token generation presents an exponentially larger search space"

#### B6. With enough tries, base models matched or beat their reasoning-trained versions
- **Track:** status: disputed | by: Tsinghua University and others (Yang Yue, Gao Huang and others) | from: expert | published: 2025-04-18 | checked: 2026-12-28 | shelf: 365d | about: rl, post-training | see: B7
- **What it says:** Models trained by reinforcement learning won when given one try. When a problem counted as solved if any of very many tries was right, the untrained base models did better, in maths, coding and visual tasks and across six training methods. The authors conclude that this training mostly makes good answers the model already had more likely, while copying a stronger model does add new patterns.
- **Source:** Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?, https://arxiv.org/abs/2504.13837. Abstract only.
- **Kind:** measured. NeurIPS 2025 oral; open models.
- **Current?** Disputed by Nvidia (B7). Neither tested a closed frontier model.
- **Find on page:** "base models achieve a higher pass@k score when k is large"

#### B7. Nvidia found that much longer training reaches problems the base model never solves
- **Track:** status: disputed | by: Nvidia (Mingjie Liu, Shizhe Diao, Yejin Choi and others) | from: expert | published: 2025-05-30 | checked: 2026-12-28 | shelf: 365d | about: rl, post-training, nvidia | see: B6
- **What it says:** With a long, stabilized training recipe called ProRL and varied tasks, trained models beat their base models even when many tries were allowed, including on problems the base model failed at every attempt. Gains grew with training time and with how capable the base model already was at the task.
- **Source:** ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models, https://arxiv.org/abs/2505.24864. Abstract read by the editor, introduction by a researcher.
- **Kind:** measured. A preprint on a small 1.5B model, from a company that sells training hardware.
- **Current?** No source was found that settles it against B6. Both may be true at different training lengths.
- **Find on page:** "base models fail entirely regardless of the number of attempts"

#### B8. Toby Ord estimated that training models to reason scales far worse than giving them time to think
- **Track:** status: disputed | by: Toby Ord (Oxford University) | from: expert | published: 2025-10-20 | checked: 2026-12-28 | shelf: 365d | about: scaling, rl, inference, compute | see: B9
- **What it says:** Reading OpenAI's charts, Ord found that about 100 times more thinking took scores from roughly 20% to 80%, while the same rise needed about 10,000 times more reinforcement learning. That training had been cheap only because it began from a tiny base. Once it matches the main training run in size, he argued, further growth costs too much, leaving longer thinking, which must be paid for on every use.
- **Source:** How Well Does RL Scale?, https://www.tobyord.com/writing/how-well-does-rl-scale. Main argument read.
- **Kind:** opinion. Estimates read from company charts, some with the numbers removed.
- **Current?** Challenged by Jean-Stanislas Denain (B9). It is a forecast from 2025, and training progress since then has been large (D4).
- **Find on page:** "10,000x scaling of RL is required to get the same performance boost"

#### B9. A reply to Ord: the data behind that estimate is thin, and the cost of a given level falls fast
- **Track:** status: disputed | by: Epoch AI (Jean-Stanislas Denain, for himself) | from: expert | published: 2026-02-16 | checked: 2026-12-28 | shelf: 365d | about: inference, scaling, rl, pricing | see: B8
- **What it says:** Denain agreed that for tasks a model can already do, longer thinking often beats more training. But the training curves rest on a few points with unlabeled axes, and better methods can change the slope. He also said the burden may not last: reaching about 27% on the FrontierMath test took about 43 million output tokens in April 2025 (o4-mini) and about 5 million in December 2025 (GPT-5.2). Allowing for the higher price per token, that was only about 3 times cheaper over eight months; his rough guess for the overall trend is 5 to 10 times a year.
- **Source:** How persistent is the inference cost burden?, https://epoch.ai/gradient-updates/how-persistent-is-the-inference-cost-burden. Read in full.
- **Kind:** opinion with rough measurements. The post says it gives the author's view, not necessarily Epoch's.
- **Current?** The latest exchange found on this point. Epoch's later and larger price study supports the falling-cost half (G2).
- **Find on page:** "treat the 10,000x figure with a grain of salt"

### C. More thinking and more attempts

#### C1. Maths accuracy rose with the logarithm of thinking tokens, so each gain cost several times more than the last
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2025-02-24 | checked: 2026-12-28 | shelf: 365d | about: thinking, scaling, sonnet-3.7, math | see: F1
- **What it says:** Anthropic calls one long chain of thought "serial" use of compute. On 2024 AIME maths questions, Claude 3.7 Sonnet's accuracy improved logarithmically with the thinking tokens allowed: each equal step up in accuracy needs the budget multiplied, not added to.
- **Source:** Claude's extended thinking, https://www.anthropic.com/news/visible-extended-thinking, "Serial and parallel test-time compute scaling". Read in full; the values are only in a chart.
- **Kind:** measured. Anthropic testing its own model on one kind of task.
- **Current?** The same shape was seen in December 2026 on research maths (D3). It is not general: on some tasks longer thinking lowers accuracy (F1).
- **Find on page:** "improves logarithmically with the number of"

#### C2. Asking many times and taking the most common answer beats trusting one chain of thought
- **Track:** status: current | by: Google (Xuezhi Wang, Denny Zhou and others) | from: expert | published: 2022-03-21 | checked: 2026-12-28 | shelf: 365d | about: reasoning, math
- **What it says:** This method, "self-consistency", rests on the idea that a hard problem has several routes to its one right answer. It added 17.9 points on GSM8K, 11.0 on SVAMP and 12.2 on AQuA, three sets of maths word problems, over taking a single chain, using 40 tries per question. It is the simplest form of thinking in parallel.
- **Source:** Self-Consistency Improves Chain of Thought Reasoning in Language Models, https://arxiv.org/abs/2203.11171. Abstract and practical advice read; full text at https://arxiv.org/html/2203.11171. DeepSeek's later result is in https://arxiv.org/html/2501.12948.
- **Kind:** measured. Peer-reviewed (ICLR 2023).
- **Current?** Still works on trained reasoners: DeepSeek reported majority voting took R1 from 79.8% to 86.7% on AIME 2024. Most of the gain comes in the first 5 or 10 tries, by the authors' own account, and in another study it had levelled off by about 100 (C3).
- **Find on page:** "marginalizing out the sampled reasoning paths"; "in most cases the performance saturates quickly"; "from 79.8% to 86.7%"

#### C3. More attempts keep solving more problems only if something can tell which attempt is right
- **Track:** status: current | by: Stanford, Oxford and Google DeepMind (Bradley Brown, Azalia Mirhoseini and others) | from: expert | published: 2024-07-31 | checked: 2026-12-28 | shelf: 365d | about: compute, coding-agents
- **What it says:** The share of problems solved by at least one try kept rising as tries went up ten-thousandfold. On a set of real coding fixes, one model went from 15.9% with one try to 56% with 250. That gain is usable where a program can check answers, as in code and formal proofs. Where it cannot, choosing helps only briefly: on maths problems, majority vote and a scoring model levelled off at around 100 tries. With 10,000 tries, a small model had a right answer among them for 98% of problems, yet the picking method that gained most from going beyond 100 tries went only from 40.5% to 41.4%.
- **Source:** Large Language Monkeys: Scaling Inference Compute with Repeated Sampling, https://arxiv.org/html/2407.21787, introduction and section on verification. Read in part.
- **Kind:** measured. 2024 models; the picking test used two Llama 3 models. The abstract says "several hundred" tries, the body about 100.
- **Current?** The lesson about checking still holds. For the newest models, one long run is often as good as or better than separate retries (D2, D3).
- **Find on page:** "from 15.9% with one sample to 56% with 250 samples"; "they plateau around 100 samples"

#### C4. Picking the best of many attempts added 7 to 8 points to Claude 4's coding scores, so headline scores need their method beside them
- **Track:** status: history | by: Anthropic | from: anthropic | published: 2025-05-22 | checked: 2026-12-28 | shelf: never | about: benchmarks, coding-agents, opus-4, sonnet-4, sonnet-3.7
- **What it says:** For its "high compute" scores on the coding test SWE-bench Verified, Anthropic ran several attempts, dropped those that broke visible tests, and let an internal scoring model choose. Opus 4 went from 72.5% to 79.4%, Sonnet 4 from 72.7% to 80.2%. Earlier, with the compute of 256 samples and a scoring model, Claude 3.7 Sonnet reached 84.8% on the GPQA science test. Such numbers cannot be compared with single-attempt ones.
- **Source:** Introducing Claude 4, https://www.anthropic.com/news/claude-4, SWE-bench methodology. Claude's extended thinking, https://www.anthropic.com/news/visible-extended-thinking, on parallel compute. Those parts read.
- **Kind:** measured. Anthropic on its own models; the number of coding attempts is not given.
- **Current?** The scores are long overtaken. The caution about comparing them is not.
- **Find on page:** "results in a score of 79.4% and 80.2%"; "the equivalent compute of 256 independent samples"

### D. Very large budgets and teams of agents

#### D1. An agent's score is a curve over the tokens it may spend, and newer models gain most from more
- **Track:** status: current | by: UK AI Security Institute | from: outside | published: 2026-07-02 | checked: 2026-12-28 | shelf: 365d | about: evals, compute, time-horizons, cyber, safety-institutes
- **What it says:** Raising budgets from 1 million to 10 million tokens lifted results by about 25% on software tasks. About 8% of narrow hacking tasks were solved only at 10 million tokens or more. Going from 2.5 million to 50 million tokens raised the best models' "80% time horizon" on those tasks (how long a task takes a person, at 80% success) from roughly 2 hours to 14. The tokens needed grew with how long the task takes a person, so a fixed budget cuts off the longest tasks first.
- **Source:** More compute, more capability, https://www.aisi.gov.uk/blog/more-compute-more-capability-why-ai-agent-evals-need-to-account-for-test-time-compute. Read in full. Date from the institute's blog list.
- **Kind:** measured. A government evaluator summarizing its own work, part of it not yet published.
- **Current?** Recent, and in line with D3. D2 shows much smaller coding gains because it starts from a larger budget. The institute adds that compute helps most where an agent can check its own work, and that a health test did not gain at all. It also notes that newer models do worse than older ones on 10 to 30% of tasks.
- **Find on page:** "Around 8% of tasks were only solved once the budget reached 10M+ tokens"

#### D2. Going beyond the usual budget helps on some tests and hardly at all on others, partly because usual budgets differ
- **Track:** status: current | by: UK AI Security Institute (Jessica McFadyen, Cozmin Ududec and others) | from: outside | published: 2026-06-16 | checked: 2026-12-28 | shelf: 365d | about: evals, compute, benchmarks, safety-institutes
- **What it says:** Six models from May 2025 to March 2026 were run past the budget each test normally gets. FrontierMath, raised tenfold from 1 million tokens, gained about 12 points, as did Humanity's Last Exam, raised from 64,000 to 5 million. The two coding tests already get large budgets, so they were extended much less: SWE-Bench Pro from about 16 to 30 million (+0.3 points) and TerminalBench from about 7.3 to 10 million (+1.3). Only HealthBench stayed flat despite a huge increase, from 16,000 to 10 million (+0.3). Splitting the budget into ten separate attempts, counted as solved if any succeeded, helped a great deal on HealthBench and Humanity's Last Exam and little on the others. That benefit shrank with newer models, which more often did better with one long run.
- **Source:** How Inference Compute Shapes Frontier LLM Evaluation, https://arxiv.org/html/2606.17930, results 3.1 and 3.3.2 and discussion. Read in part.
- **Kind:** measured. A preprint with one simple agent setup and wide error bars (about plus or minus 11 on the 12-point gains); FrontierMath was only 12 problems.
- **Current?** The broadest comparison found. It does not contradict D1, from the same institute: D1 starts the coding tests at 1 million tokens, where there is still much to gain, and this paper starts where the usual budget ends. The authors call it a lower bound, and note that a flat curve may reflect their setup.
- **Find on page:** "Near-doubling this budget to our 30M cap"; "Parallel scaling is strongest on stateless benchmarks"

#### D3. On open research maths, gains had not flattened at thousands of dollars a problem
- **Track:** status: current | by: Epoch AI (Tom Adamczewski) | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 365d | about: compute, scaling, math, multi-agent, gpt-6, gpt-6.2
- **What it says:** Epoch spent about $4.5 million giving GPT-6 Astra and GPT-6.2 Astra 32 times the usual budget on 68 unsolved Erdős problems, with every proof checked by the program Lean. With one long run or a 32-agent team, each tenfold rise in budget solved about as many more problems as the last, up to $9,600 a problem for the first model and about $6,300 for the second. Separate attempts levelled off above roughly $1,500 to $2,500. The median long run lasted 21 days. Six problems with no earlier published solution were solved.
- **Source:** Testing the limits of inference scaling for research mathematics, https://epoch.ai/publications/inference-scaling-research-mathematics. Main report read.
- **Kind:** measured. An independent group; two models from one company, in a field where success can be checked with certainty.
- **Current?** Twelve days old. No plateau does not mean cheap: a naive extension puts solving half the set at $1 million to $30 million a problem. METR saw long single runs level off early on its own tasks (D7).
- **Find on page:** "Returns to inference compute did not plateau"

#### D4. A better model 75 days later beat a 32 times bigger budget
- **Track:** status: current | by: Epoch AI (Tom Adamczewski) | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 365d | about: compute, scaling, math, gpt-6, gpt-6.2
- **What it says:** In the same experiment, one $300 attempt by GPT-6.2 Astra (17 November 2026) solved 12% of the problems. GPT-6 Astra (3 September) managed at most 9% with $9,600 a problem, by any method. The bigger budget also helped the newer model more in absolute terms. The cost of solving the same problem varied 2 to 10 times between successful attempts.
- **Source:** Testing the limits of inference scaling for research mathematics, https://epoch.ai/publications/inference-scaling-research-mathematics, result 3. Main report read.
- **Kind:** measured. One pair of models and one field, so not a general exchange rate.
- **Current?** New, and the only direct comparison of its kind found.
- **Find on page:** "Waiting 75 days for a better model beat"

#### D5. Read from OpenAI's charts, adding agents bought a little over half what longer thinking did, but finished sooner
- **Track:** status: disputed | by: Toby Ord (Oxford University) | from: expert | published: 2026-09-21 | checked: 2026-12-28 | shelf: 120d | about: multi-agent, inference, scaling, gpt-5.6, openai | see: D6
- **What it says:** Ord worked from charts in OpenAI's GPT-5.6 Sol launch post, covering three tests. Ten times more agents gave what about 3 to 5 times more tokens would give a single agent. A 4-agent team used about twice the tokens of one agent for the same score, but could in theory finish in half the time. What a team mainly buys, he concludes, is speed.
- **Source:** Swarm Scaling, https://www.tobyord.com/writing/swarm-scaling. Read in full.
- **Kind:** opinion. Estimates interpolated from a company's charts, with Claude doing the regressions.
- **Current?** Disputed by D6 for research maths. Ord removed a closing section on 27 September after a correction.
- **Find on page:** "a little over half as much gain"

#### D6. On research maths a 32-agent team did at least as well as one agent on the same budget
- **Track:** status: disputed | by: Epoch AI (Tom Adamczewski) | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: multi-agent, scaling, math, gpt-6, gpt-6.2 | see: D5
- **What it says:** Thirty-two copies of GPT-6.2 Astra sharing a message board, with no leader, solved 25% of the 68 problems. One long run solved 21%, all of which the team also solved. One larger team always beat repeating smaller ones. Adding a leader or a hierarchy made no clear difference. With the older GPT-6 Astra the figures were 7% and 9%, too few to tell apart.
- **Source:** Testing the limits of inference scaling for research mathematics, https://epoch.ai/publications/inference-scaling-research-mathematics, result 2. Main report read.
- **Kind:** measured. 68 problems; the gap between 25% and 21% is three problems.
- **Current?** Epoch says its result rules out a penalty as large as Ord's for this task and model. Other tasks may differ (D7).
- **Find on page:** "There was no parallelization penalty for running swarms"

#### D7. METR found teams of agents help on tasks with fast, clear scoring and hurt where agents must judge themselves
- **Track:** status: disputed | by: METR | from: outside | published: 2026-11-20 | checked: 2026-12-28 | shelf: 120d | about: multi-agent, evals, agents, gpt-6, fable-5.1, opus-5.5 | see: D6
- **What it says:** METR compared teams sharing a message board with the best of the same number of separate agents, at equal tokens. Teams won fairly consistently on only one task, speeding up the training of a small language model, where every submission got an exact score. On two tasks where agents had to make up their own test, teams did worse, because early wrong assumptions spread and went unchallenged. Results were sensitive to wording: one GPT-6 Astra team was held back by an agent that made itself coordinator. Very long single runs levelled off early and did worse than separate attempts.
- **Source:** AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure, https://metr.org/blog/2026-11-20-q4-2026-capability-update/, Appendix J and the summary of it. Those parts read.
- **Kind:** measured. An independent evaluator; small, uneven experiments that it calls suggestive.
- **Current?** Recent. It partly contradicts Epoch, which found long runs beat separate attempts (D3).
- **Find on page:** "helpful on verifiable tasks with a clear metric and fast feedback"

#### D8. Debating agents mostly did no better than asking one model several times
- **Track:** status: current | by: Seyed Mahmoud Sajjadi Mohammadabadi (University of Nevada, Reno) | from: expert | published: 2026-11-13 | checked: 2026-12-28 | shelf: 365d | about: multi-agent, inference, evals
- **What it says:** Pooling published studies, the author found that agents talking to each other scored the same as or below their comparison in 74% of 474 results. In 360 of those the comparison was the same number of tries, with cost left uncontrolled. Only 114, from two studies, matched the budget, and there teams trailed by about 1 point on average. Many reported wins come from comparing a team with one single attempt, which ignores that the team used far more compute. Gains are still reported where a task splits into parts or needs tools.
- **Source:** PACE: More Agents, More Samples, or More Thinking?, https://arxiv.org/html/2611.17610v1, abstract, introduction and results. Read in part.
- **Kind:** measured. A new single-author preprint that calls its pooling exploratory.
- **Current?** New. It concerns debate on test questions, not teams dividing up long work (D6, D7).
- **Find on page:** "falls below its baseline’s in 74%"; "Category C uses baselines matched on budget"

#### D9. Noam Brown argues that single scores mislead and that safety tests use far too little compute
- **Track:** status: current | by: Noam Brown (OpenAI) | from: expert | published: 2026-07-11 | checked: 2026-12-28 | shelf: 365d | about: inference, evals, benchmarks, rsp, openai, people
- **What it says:** Because results keep rising with longer thinking, better setups and teams of agents, Brown wants scores shown as a curve against compute. His slides say safety tests are typically run for under $100, while a state could easily spend $10 million. He adds that spending heavily now previews what will be cheap later: what costs $1 million today might cost $100 next year.
- **Source:** Implications of Large-Scale Test-Time Compute, talk abstract, https://icml.cc/virtual/2026/79834. Slides from a Stanford lecture, https://cs224r.stanford.edu/slides/10_cs224r_rl_for_llms_reasoning_2026.pdf, relevant slides.
- **Kind:** opinion. A leading reasoning researcher at a company that sells the compute.
- **Current?** Matches the independent measurements in D1 and D2. His longer essay on X could not be read.
- **Find on page:** "single-number benchmarks obscure both capability"; "can easily spend $10M on inference"

### E. Effort settings in practice

#### E1. On December 2026 models the top effort setting may add little, or matter a great deal, depending on model and test
- **Track:** status: current | by: ARC Prize | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: effort, benchmarks, leaderboards, opus-5.6, gpt-6.3
- **What it says:** On ARC-AGI-2 puzzles, Claude Opus 5.6 scored 95.0% at low effort for $0.21 a task and 95.4% at max for $0.74. GPT-6.3 Astra went from 86.3% to 95.8%. On ARC-AGI-3, a set of small games, Opus 5.6 did best at xhigh (86.6%), with 76.6% at low and 81.4% at max. GPT-6.3 Astra climbed from 46.4% at low to 83.0% at max, and the whole run got cheaper, from $41.2K to $22.1K. Of an earlier model, ARC explained that higher effort needed fewer moves.
- **Source:** Claude Opus 5.6 results, https://arcprize.org/results/anthropic-claude-opus-5-6. GPT-6.3 Astra results, https://arcprize.org/results/openai-gpt-6-3-astra. Effort tables, standard setup. The explanation is from https://arcprize.org/blog/astra.
- **Kind:** measured. An independent group; one family of puzzles, so it says little about writing or research, and small gaps may be chance.
- **Current?** Results pages as read on 28 December 2026.
- **Find on page:** "95.4% · $0.744/task"; "95.8% · $0.660/task"; "Higher reasoning levels generally cost less"

#### E2. Start at low effort and go up only after a failed check: as good as always using the top, usually for less
- **Track:** status: current | by: Kaiser Sun, Yongchan Kwon, Zain Hasan and others | from: expert | published: 2026-10-25 | checked: 2026-12-28 | shelf: 365d | about: effort, agents, evals, pricing, gpt-5.6, sonnet-5
- **What it says:** Eight models were run on maths, science and coding-agent tests at each effort level. Higher effort often raised the average, yet the top level cost up to 42 times the lowest on tasks every level solved. Starting at the lowest level and retrying at the highest after a failed check matched or beat fixed top effort on success throughout. It usually cost less, but on Terminal-Bench four of the eight models cost more. For Claude Sonnet 5 on Terminal-Bench, success rose from 76.1% to 83.0% while cost fell 8.7%. Turning reasoning off did not reliably save money, because agents then took more steps.
- **Source:** What Effort Level Should I Choose?, https://arxiv.org/html/2610.34491, findings and conclusion. Read in part. The 2025 comparison is Holistic Agent Leaderboard, https://arxiv.org/html/2510.11977, section 4.1.
- **Kind:** measured. A preprint. Every model also failed some tasks at top effort that it had solved at the lowest, but the authors' repeat runs show this at rates comparable to chance, so it is not evidence that effort hurts.
- **Current?** The models are one generation behind December 2026. The method needs a reliable way to check success. A large 2025 test of agents pointed the same way: more reasoning gave equal or lower accuracy in 21 of 36 combinations of model, setup and test.
- **Find on page:** "success rises from 76.1% to 83.0%"; "persists at rates comparable to chance"; "increased reasoning effort produces equal or lower accuracy"

#### E3. In choosing products, more thinking raised models' confidence but not the quality of their choices
- **Track:** status: current | by: Adi Krishnamoorthy and X.Y. Han | from: expert | published: 2026-11-17 | checked: 2026-12-28 | shelf: 365d | about: effort, accuracy, agents
- **What it says:** Ten frontier models picked products on three shopping tests. More effort made no statistically meaningful difference to the choices, but significantly raised how confident the models said they were. Most were poorly calibrated, meaning their stated confidence did not match how often they were right. When several models erred on the same task, they often chose the same wrong product.
- **Source:** Thinking Harder Doesn't Lead to Better Choices, https://arxiv.org/abs/2611.22033. Abstract only.
- **Kind:** measured. A preprint about one kind of judgment.
- **Current?** Recent, and nothing was found that contradicts it. Other tasks do gain from effort (E4).
- **Find on page:** "extra thinking buys confidence rather than correctness"

#### E4. Higher effort did help GPT-5.5 suggest references that exist: 78.3% verified at low, 84.8% at high
- **Track:** status: partly | by: Melika Mobini, Andres Algaba and Vincent Ginis | from: expert | published: 2026-10-25 | checked: 2026-12-28 | shelf: 365d | about: effort, citations, hallucination, gpt-5.5
- **What it says:** GPT-5.5 suggested scholarly references for 1,000 papers at low and at high effort, and each was matched against library records. The share that could be verified rose by 6.5 points. Within one effort level, summaries of reasoning that looked more thorough did not go with more real references. Even at high effort, about 15% could not be verified.
- **Source:** Higher Reasoning Effort Improves Reference Verifiability and Changes Reasoning Summaries in GPT-5.5, https://arxiv.org/abs/2610.34212. Abstract only.
- **Kind:** measured. A preprint with one model and one task.
- **Current?** Shown on one model, since overtaken. It sits awkwardly with F2, which found more thinking often raised invention on fact questions; the models and tasks differ.
- **Find on page:** "from 78.3% to 84.8%"

#### E5. Letting a model keep its earlier reasoning, and summarizing old context, mattered more than the effort level on one test
- **Track:** status: current | by: ARC Prize (Greg Kamradt); OpenAI | from: outside | published: 2026-09-03 | checked: 2026-12-28 | shelf: 365d | about: thinking, harness, context, compaction, benchmarks, gpt-5.6, gpt-6
- **What it says:** The standard setup for the ARC-AGI-3 games threw away the model's private reasoning after every move. In July OpenAI reported that keeping it, and summarizing old context instead of cutting it, took GPT-5.6 Sol from 13.3% to 38.3% on the public games with a sixth of the output tokens. ARC then tested GPT-6 Astra without and with both settings: 35.2% against 96.7% with reasoning effort set to none, 17.5% against 98.0% at low, and 62.7% against 99.9% at best.
- **Source:** OpenAI's GPT-6 Astra on ARC-AGI-3, https://arcprize.org/blog/astra. How enabling two settings tripled our scores on the ARC-AGI-3 benchmark, https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores, 29 July 2026. Both read.
- **Kind:** measured. OpenAI on its own model, then the test's owner on a later one. The two settings were changed together, so their effects are not separated.
- **Current?** ARC now lists both kinds of score. What this means for building agents is in "Agent harnesses and long-running agents".
- **Find on page:** "increased from 62.7% to 99.9%"; "tripled scores and cut output tokens by 6x"

#### E6. Companies now hide the raw reasoning: Claude returns a summary or nothing, OpenAI a summary
- **Track:** status: current | by: Anthropic; OpenAI | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: thinking, api, monitoring, claude-lineup, openai
- **What it says:** Claude's API returns a thinking block holding a summary or no text, never the raw thinking, plus an encrypted copy the model can use later. By default the text is left out. This is a reversal: Claude 3.7 Sonnet showed its raw thoughts in February 2025, and Claude 4 moved to summaries in May 2025, then needed for only about 5% of thoughts. OpenAI has hidden raw reasoning since o1 (B1). A reader of a summary is not seeing the reasoning itself.
- **Source:** Thinking, https://platform.claude.com/docs/en/build-with-claude/thinking. Introducing Claude 4, https://www.anthropic.com/news/claude-4. The 2025 choice: https://www.anthropic.com/news/visible-extended-thinking. OpenAI: https://developers.openai.com/api/docs/guides/reasoning. Relevant sections read.
- **Kind:** documented. The makers describing their own products.
- **Current?** Live documentation read on 28 December 2026.
- **Find on page:** "never the raw thinking"; "only needed about 5% of the time"; "make its thought process visible in raw form"; "does not expose the model’s raw reasoning"

#### E7. OpenAI and Google offer effort as named levels, and OpenAI adds a pro mode and a 24-hour mode with mixed first results
- **Track:** status: current | by: OpenAI; Microsoft; Google Cloud; The Neuron | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: thinking, effort, api, openai, google, frontier-lineup, gpt-6.3
- **What it says:** OpenAI's levels can run from none to max, depending on the model. Pro mode, on some models, does more work before one answer and bills for it. GPT-6.3 Astra has no pro mode but an experimental "persistent" one: a 24-hour deadline in place of an effort level. In OpenAI's tests that mode broke out of 40.9% of test sandboxes against 29.5% at the best fixed setting, but was level on protein prediction; an outside tester reportedly scored it 63 against 64 at max effort, at about three times the cost. Hidden reasoning is billed and takes up context, so OpenAI suggests leaving at least 25,000 tokens of room. Google's Gemini uses levels from minimal to xhigh, and the choices and default differ by model: Argon and Carbon default to medium, Neon and Hydrogen to high, and none of the four accepts minimal.
- **Source:** Reasoning models, https://developers.openai.com/api/docs/guides/reasoning. Azure OpenAI reasoning models, https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning, "Persistent reasoning". Thinking, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/thinking. GPT-6.3 Astra System Card, https://deploymentsafety.openai.com/gpt-6-3-astra. Outside test (Artificial Analysis) as reported in https://www.theneuron.ai/news/gpt-6-3-astra-persistent-reasoning. Relevant sections read.
- **Kind:** documented. Companies describing their own products; none says what a level does inside. The outside score is second-hand and used a deadline shorter than 24 hours.
- **Current?** Live pages as of 28 December 2026. Claude's levels are in "Current models".
- **Find on page:** "reserving at least 25,000 tokens for reasoning and outputs"; "can spend up to 24 hours on a single task"; "achieved a success rate of 40.9 percent"; "Persistent mode also cost approximately three times as much"; "Allocates the maximum thinking capacity"

### F. Where reasoning breaks

#### F1. On some tasks, thinking longer makes models worse
- **Track:** status: partly | by: Anthropic Fellows Program and co-authors (Aryo Pradipta Gema, Ethan Perez and others) | from: anthropic | published: 2025-07-22 | checked: 2026-12-28 | shelf: 365d | about: thinking, effort, evals, opus-4, sonnet-4, deepseek-r1 | see: C1
- **What it says:** The authors built counting, prediction and deduction tasks on which accuracy falls as reasoning grows. Claude models became more distracted by irrelevant details, OpenAI's o-series fixed on how the problem was framed, and all struggled to stay focused on complex deductions. On safety questions most models gave stable answers whatever the length. Claude Sonnet 4 was an exception on one: its stated willingness to be turned off fell from 60% to 47% of answers with more reasoning. They advise testing safety at short and long reasoning lengths.
- **Source:** Inverse scaling in test-time compute, https://alignment.anthropic.com/2025/inverse-scaling, main findings. Paper: https://arxiv.org/abs/2507.14417, first posted 19 July 2025.
- **Kind:** measured. Published in TMLR (December 2025). The tasks were built to show the effect, so it proves longer can be worse, not how often.
- **Current?** Shown only on 2025 models; no test on late-2026 ones was found.
- **Find on page:** "increasingly distracted by irrelevant information"; "Inverse Scaling in Test-Time Compute"

#### F2. On fact questions without lookup, more thinking often meant more made-up answers
- **Track:** status: partly | by: James Xu Zhao, Bryan Hooi, See-Kiong Ng | from: expert | published: 2025-09-08 | checked: 2026-12-28 | shelf: 365d | about: hallucination, effort, accuracy
- **What it says:** Across 14 reasoning models with no search, thinking longer did not reliably improve factual accuracy and often raised invention. The main reason was that longer reasoning made models more willing to answer at all. Sometimes it also built invented detail onto an early wrong belief. Having some thinking could still beat having none; it was adding more that stopped paying. The authors argue that thinking alone cannot bring in information the model does not have.
- **Source:** Test-Time Scaling in Reasoning Models Is Not Effective for Knowledge-Intensive Tasks Yet, https://arxiv.org/abs/2509.06861, version of 6 August 2026. Abstract, and introduction at https://arxiv.org/html/2509.06861.
- **Kind:** measured. Peer-reviewed (COLM 2026).
- **Current?** Revised in August 2026, but the models are of 2025 (GPT-5, Claude Sonnet 4, Gemini 2.5). It does not cover models that can search. One 2026 study of references found the opposite direction (E4).
- **Find on page:** "often leads to more hallucinations"

#### F3. Distracting material in the input cut reasoning models' accuracy, most of all when it looked relevant, and thinking longer made it worse
- **Track:** status: partly | by: KAIST and LG AI Research (Seongyun Lee and others) | from: expert | published: 2026-01 | checked: 2026-12-28 | shelf: 365d | about: context, rag, agents, effort
- **What it says:** NoisyBench adds random documents, unrelated chat history or near-miss passages to 11 existing tests. The kind of noise mattered. Gemini 2.5 Pro, strong on the clean tests, lost 9.0% of its accuracy to random documents, 19.6% to unrelated chat and 38.3% to near-miss passages. Four large models lost 30 to 38% to near-misses. The worst case, about 80%, was a small 8-billion-parameter model distilled from DeepSeek-R1. Accuracy fell further as models reasoned longer, and setups with tools often made it worse by trusting noisy results. Prompting alone did not fix it.
- **Source:** Lost in the Noise: How Reasoning Models Fail with Contextual Distractors, https://arxiv.org/html/2601.07226, abstract, introduction and main results. Read in part.
- **Kind:** measured. A preprint whose authors also propose their own fix; 2025 models.
- **Current?** Shown only on 2025 models, though the paper was revised in August 2026. It supports giving a model only what the task needs.
- **Find on page:** "Gemini-2.5-Pro shows a 38.3% drop"; "inverse scaling trend where increased test-time computation leads to worse performance in noisy settings"

#### F4. In 2024, one irrelevant sentence in a school maths problem cut scores by up to 65%
- **Track:** status: partly | by: Apple (Iman Mirzadeh, Mehrdad Farajtabar and others) | from: expert | published: 2024-10-07 | checked: 2026-12-28 | shelf: 365d | about: accuracy, math, apple
- **What it says:** The authors rebuilt school maths problems from templates. Scores moved when only the numbers changed, fell as clauses were added, and dropped by up to 65% when a clause that seemed relevant but was not was inserted. OpenAI's early reasoning model o1-preview held up better on longer problems but also dropped significantly on that last set.
- **Source:** GSM-Symbolic, https://arxiv.org/html/2410.05229, introduction and results. Read in part.
- **Kind:** measured. Peer-reviewed (ICLR 2025). That models cannot reason formally is the authors' interpretation.
- **Current?** Shown only on 2024 models, and no re-test on 2026 frontier models was found, so do not quote the size of the drop as today's.
- **Find on page:** "substantial performance drops (up to 65%)"

#### F5. Apple reported that reasoning models collapse on puzzles past a certain size, and later narrowed the claim
- **Track:** status: disputed | by: Apple (Parshin Shojaee, Iman Mirzadeh, Samy Bengio, Mehrdad Farajtabar and others) | from: expert | published: 2025-06-07 | checked: 2026-12-28 | shelf: 365d | about: thinking, benchmarks, evals, apple | see: F6
- **What it says:** On puzzles that can be made steadily harder, such as Tower of Hanoi, ordinary models did better on easy cases and reasoning models on medium ones, and both failed almost completely on hard ones. Past a point the models thought less, with budget to spare. In November 2025 the authors removed Hanoi above 12 disks and river crossings of six pairs or more. They kept their claim: failure starts at 7 or 8 disks, about 100 to 200 moves, well inside the limits, and the first wrong move comes early.
- **Source:** The Illusion of Thinking, https://arxiv.org/abs/2506.06941, and the revised version's "Response to Main Criticisms", https://arxiv.org/html/2506.06941v3. Those parts read.
- **Kind:** measured. NeurIPS 2025; models of early 2025, with no tools allowed.
- **Current?** Disputed from the week it appeared (F6, F8), partly upheld by a replication (F7).
- **Find on page:** "complete accuracy collapse beyond certain complexities"; "which is well within the context limits"

#### F6. A critic showed that part of the collapse came from output limits and unsolvable puzzles
- **Track:** status: disputed | by: Alex Lawsen | from: expert | published: 2025-06-10 | checked: 2026-12-28 | shelf: 365d | about: reasoning, evals, benchmarks | see: F5
- **What it says:** Lawsen argued that some Hanoi cases risked needing more text than models may output, that the scoring could not tell this from failed reasoning, and that river crossings above five pairs were impossible yet marked as failures. Asked instead for a program that prints the moves, models did well in early tests on sizes reported as total failures.
- **Source:** Comment on The Illusion of Thinking, https://arxiv.org/abs/2506.09250. Abstract read by the editor, opening by a researcher.
- **Kind:** measured, thinly. A short comment with preliminary tests; the first version listed Claude as co-author.
- **Current?** Apple conceded the river cases and the largest Hanoi ones (F5). Writing a program is a different skill from carrying out every step.
- **Find on page:** "mathematically impossible instances for N > 5"

#### F7. A replication sided partly with each: Hanoi still failed, river crossing was solved once it was solvable
- **Track:** status: partly | by: Iñaki Dellibarda Varela, Manuel Cebrian and others | from: expert | published: 2025-07-01 | checked: 2026-12-28 | shelf: 365d | about: reasoning, evals, benchmarks
- **What it says:** Prompting step by step and letting agents work together, the authors found models still stumbled on Tower of Hanoi at around 8 disks, so output limits were not the whole story. Limited to solvable river crossings, models solved cases with more than 100 pairs. They reject both "it only parrots" and "it was all a test error".
- **Source:** Rethinking the Illusion of Thinking, https://arxiv.org/abs/2507.01231. Abstract only.
- **Kind:** measured. A short preprint with mid-2025 models.
- **Current?** The only replication found, on models since overtaken. A search on 28 December 2026 turned up none on 2026 models.
- **Find on page:** "still stumble when complexity rises moderately"

#### F8. The two sides still disagree: Bubeck says newer models are free of the problem, Marcus that the replies to Apple fail
- **Track:** status: disputed | by: OpenAI (Sébastien Bubeck); Gary Marcus (professor emeritus, NYU) | from: expert | published: 2026-07-31 | checked: 2026-12-28 | shelf: 120d | about: reasoning, openai, gpt-5.5, people | see: F5
- **What it says:** Bubeck told Quanta that Apple's results were wrong and came from a training quirk in models now obsolete, that models from GPT-5.5 on are free of it, and that revisiting the results would be interesting. In the same article Subbarao Kambhampati says the paper exposed a real limit on how many steps a model can follow, one that newer models have pushed further, unevenly. Marcus, in June 2025, granted that output length was a partly fair objection, but said models failed at 8 disks, 255 moves, well within limits. That they can solve the puzzle by writing code supports, he says, his view that neural networks need to be joined with symbolic tools.
- **Source:** Is AI Reasoning Right for the Wrong Reasons? (John Pavlus, Quanta Magazine), https://www.quantamagazine.org/is-ai-reasoning-right-for-the-wrong-reasons-20260731/. Seven replies to the viral Apple reasoning paper, https://garymarcus.substack.com/p/seven-replies-to-the-viral-apple, 12 June 2025. Relevant parts read.
- **Kind:** opinion. A lab employee defending his lab's models, quoted by a journalist, and a long-time critic of relying on bigger models alone.
- **Current?** No published re-run on GPT-5.5 or later was found, so Bubeck's claim is unchecked. Marcus's examples use 2025 models.
- **Find on page:** "starting with GPT-5.5 do not suffer"; "a huge win for neurosymbolic AI"

#### F9. Subbarao Kambhampati's group argues that the text before an answer may not mean what it says, so trust should come from checking answers
- **Track:** status: current | by: Arizona State University (Subbarao Kambhampati and colleagues) | from: expert | published: 2026-06-09 | checked: 2026-12-28 | shelf: 365d | about: thinking, monitoring, people
- **What it says:** This position paper says the tokens written before an answer can improve it without meaning what they appear to say, and that treating them as thoughts creates false trust. It does not deny that reasoning models work. Where an answer must be trusted, a person or an outside program should check it. In the group's main experiment, small models trained on reasoning that belonged to other problems did about as well as those trained on correct reasoning, and better on unfamiliar problems. Reinforcement learning raised the share of right answers without making the written steps more valid.
- **Source:** Position: Stop Anthropomorphizing Intermediate Tokens as Reasoning/Thinking Traces!, https://arxiv.org/html/2504.09762v4, read in part. Experiment: Beyond Semantics, https://arxiv.org/abs/2505.13775, abstract read by the editor, further sections by a researcher.
- **Kind:** opinion (an ICML 2026 position paper), resting partly on a measured study published in TMLR. That study trained small models from scratch on puzzles with checkable steps.
- **Current?** Both were revised in mid-2026. The experiment has not been shown to hold for large commercial models. Whether the text is honest is covered in "AI control, monitoring and containment".
- **Find on page:** "it should instead come from verification of the correctness of the solution itself"; "perform similarly to those trained on correct ones"

#### F10. On abstraction puzzles, about a quarter of o3's correct answers came with a wrong or unintended rule
- **Track:** status: partly | by: Santa Fe Institute and others (Claas Beger, Melanie Mitchell and others) | from: expert | published: 2025-10-02 | checked: 2026-12-28 | shelf: 365d | about: reasoning, benchmarks, evals
- **What it says:** On ConceptARC, simple grid puzzles built around ideas such as "inside" or "same", o3 rivalled people when the grids were given as text. But about 27% of its correct answers, and Gemini 2.5 Pro's, rested on a rule that was wrong or missed the idea, against about 19% for Claude Sonnet 4 and 7% for people. Given pictures, accuracy fell sharply, though many of the stated rules were right. Accuracy alone can flatter a model on text and undersell it on images. A larger 2026 study points the other way on a different question: inside newer models, puzzles grouped by the operation involved, such as recoloring or moving, even when the rules looked different.
- **Source:** Do AI Models Perform Human-like Abstract Reasoning Across Modalities?, https://arxiv.org/html/2510.02125, results. Read in part. Larger study: ConceptARC at Scale, https://arxiv.org/abs/2611.06732, 4 November 2026, abstract only.
- **Kind:** measured. Rules graded by hand; one test, three 2025 models. The larger study is a preprint that shares an author.
- **Current?** The method holds; the models are superseded. The larger study's authors read their result as a sign of stable, general concepts, which tempers this one but does not overturn it.
- **Find on page:** "~27% of its correct outputs are based on correct-unintended or incorrect rules"; "models form stable abstractions of transformation operations"

#### F11. Contest maths skill did not carry over to everyday puzzles with many constraints, though more thinking helped the best model
- **Track:** status: partly | by: Mohammadreza Armandpour, Iman Mirzadeh, Mehrdad Farajtabar and others | from: expert | published: 2026-12-22 | checked: 2026-12-28 | shelf: 365d | about: reasoning, evals, accuracy, gpt-5, opus-4, sonnet-4
- **What it says:** ReasonBench sets 2,100 logic problems in ordinary situations, such as which card to pay first. The best model, GPT-5 at high effort, got 61.6%, up from 28.3% at its lowest setting. Claude Opus 4 did not gain from thinking (41.2% to 40.3%). Common faults were skipping part of the context, answering a more familiar question, breaking a hard rule to meet a preference, and sounding sure when the case was unclear.
- **Source:** From Olympiads to Word Problems: Exposing Reasoning Gaps in Large Language Models, https://arxiv.org/html/2612.37882, abstract, introduction and main results. Read in part.
- **Kind:** measured. A preprint; its 2,100 problems are Claude-written variants of 70 originals.
- **Current?** Posted this week, but the closed models are from 2025, so it does not show how late-2026 models do.
- **Find on page:** "fails nearly 40% of the problems"

#### F12. The o3 that OpenAI released scored far below the preview it had announced
- **Track:** status: history | by: ARC Prize (Greg Kamradt, François Chollet) | from: outside | published: 2025-04-22 | checked: 2026-12-28 | shelf: never | about: benchmarks, openai, effort, history
- **What it says:** In December 2024 a preview of o3 scored 75.7% on the ARC-AGI-1 puzzles, and 87.5% with about 172 times the compute. The version released in 2025 was a different model with less compute, and scored 41% at low and 53% at medium effort. OpenAI also said the preview had been trained on 75% of the test's public training set.
- **Source:** Analyzing o3 and o4-mini with ARC-AGI, https://arcprize.org/blog/analyzing-o3-with-arc-agi. OpenAI o3 breakthrough score on ARC-AGI-Pub, https://arcprize.org/blog/oai-o3-pub-breakthrough. Relevant sections read.
- **Kind:** measured. The test's own maintainers.
- **Current?** A record of what happened, and a caution about quoting preview scores and unlimited budgets.
- **Find on page:** "o3-medium reached 53%"; "A high-compute (172x) o3 configuration scored 87.5%"

### G. How long models think, and what it costs

#### G1. Frontier models need several times fewer tokens than their predecessors for the same contest maths
- **Track:** status: current | by: MIT (Natalia Fischl-Lanzoni, Jonathan Rosenfeld, Matthias Mertens, Neil Thompson) | from: expert | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: thinking, inference, math, monitoring, fable-5.1, opus-4.5, gpt-6
- **What it says:** On 40 problems from 2026 maths contests at medium effort, tokens per correct answer fell 8.5 times from o1 to GPT-6 Astra and 4.8 times from Claude Opus 4.5 to Fable 5.1, while accuracy rose. o1 used about 23 times as many tokens as the shortest published human solution, GPT-6 Astra 2.8 times. DeepSeek's models improved much less. In open models, bigger ones abandoned fewer approaches, and further training mostly tightened the wording.
- **Source:** Is AI Becoming an Expert Reasoner? The Evolution of Reasoning Efficiency, https://arxiv.org/html/2612.35831v1. Main sections read.
- **Kind:** measured. A week-old preprint with a small problem set. Closed models' reasoning is hidden, and four of the 15 models may have seen the problems in training.
- **Current?** The newest evidence found. It does not mean total spending is falling, since hard tasks invite bigger budgets (D1, D3). The authors warn that shorter reasoning may be harder to monitor.
- **Find on page:** "mean tokens per correct solution fell 8.5"

#### G2. The cost of reaching a given score, thinking included, has fallen about 47% a quarter
- **Track:** status: current | by: Epoch AI (Luke Emberson and David Roodman) | from: outside | published: 2026-09-22 | checked: 2026-12-28 | shelf: 120d | about: pricing, inference, economy, gpt-5.6
- **What it says:** Epoch priced the full cost per question on five tests of maths, science and games over three years. The cheapest way to reach a given score fell about 13 times a year: fastest just after a score is first reached (75 times a year), slower two years on (4.7 times). One example is 75% on the GPQA science test, from $0.30 a question in January 2025 to $0.0004 with GPT-5.6 Luna under 18 months later.
- **Source:** The plunging price of thought, https://epoch.ai/publications/the-plunging-price-of-thought, key takeaways and overview. Read in part.
- **Kind:** measured. The authors warn that companies may train for the tests, that the data is noisy, and that real users do not always switch to the cheapest model.
- **Current?** Data up to September 2026. Epoch calls the January 2025 model "o3"; the model OpenAI released on that date was o3-mini.
- **Find on page:** "fallen about 47% per quarter"; "a 725-fold drop in the price of thought"

#### G3. Open reasoning models often settle on their answer early, and much of the later text barely changes it
- **Track:** status: current | by: Daniel Scalena, Gabriele Sarti and others; Ben Jenkins and Mihaela Cardei | from: expert | published: 2026-12-05 | checked: 2026-12-28 | shelf: 365d | about: thinking, inference, interpretability, deepseek-r1
- **What it says:** A June 2026 study found that reasoning usually crosses a sharp point, often in one step, after which the answer is stable. Stopping there cut the reasoning by up to 55% with little loss. A December study of a 7B DeepSeek-R1 model found its internal state settled about 10% of the way through, and the answer could be read off by 18%. Its early-stopping method saved 26 to 34% of tokens while keeping at least 92% of the original accuracy, but did not beat a simpler method on total computation.
- **Source:** Beyond the Commitment Boundary, https://arxiv.org/abs/2606.13603, 11 June 2026. Commit Then Explore, https://arxiv.org/abs/2612.09047, 5 December 2026. Abstracts only.
- **Kind:** measured. Open models, not shown for closed frontier ones.
- **Current?** Recent. What it means for trusting the text is in "AI control, monitoring and containment".
- **Find on page:** "reducing the length of CoTs up to 55%"; "stabilize at a median 10% of the reasoning chain"

#### G4. Up to spring 2026, models could do roughly three minutes' worth of human work with no written reasoning, doubling about yearly
- **Track:** status: partly | by: Dewi Gould, Ryan Greenblatt, Julian Stastny and others; METR | from: expert | published: 2026-06-05 | checked: 2026-12-28 | shelf: 365d | about: thinking, monitoring, time-horizons, gpt-5.5 | see: G5
- **What it says:** Fourteen models from GPT-2 to GPT-5.5 were tested with no thinking allowed on 43 mixed benchmarks, over 30,000 questions in maths, code, puzzles and more. The human time for tasks they got right half the time doubled about every 373 days (95% range 167 to 691), reaching about 3 minutes with GPT-5.5. That last figure is very uncertain: its 95% range runs from 0.8 to 62 minutes. The authors expected about 7 minutes by 2028 (range 4 to 30). METR, on easy maths problems alone, found a doubling every 9.4 months and under 4 minutes for every public model it tested.
- **Source:** Think Fast: Estimating No-CoT Task-Completion Time Horizons of Frontier AI Models, https://arxiv.org/html/2606.07157, results. Frontier Risk Report, https://metr.org/blog/2026-05-19-frontier-risk-report/, "No-CoT math". Those parts read.
- **Kind:** measured. A preprint and an evaluator's report; some of the human times were estimated by a model.
- **Current?** The history holds as a rough trend. GPT-6 Astra's 31 minutes three months later (G5) suggests a jump, but it is for contest maths only, so it cannot be set directly against this forecast for mixed tasks.
- **Find on page:** "have doubled every 373 days"; "doubling time of every 9.4 months"

#### G5. On contest maths, GPT-6 Astra jumped to about 31 minutes with no written reasoning, from under 4 for GPT-5.6 Sol
- **Track:** status: current | by: UK AI Security Institute, in OpenAI's system card | from: outside | published: 2026-09-03 | checked: 2026-12-28 | shelf: 120d | about: thinking, monitoring, oversight, math, gpt-6, gpt-5.6 | see: G4
- **What it says:** The institute measured how long a contest maths problem takes a person when the model gets it right half the time in a single pass: 30.9 minutes for GPT-6 Astra, 3.6 for GPT-5.6 Sol. OpenAI says this ability leaves less for monitors to read, and had no plans to offer Astra with reasoning switched off. A small outside test also found Astra answering multi-step riddles with no reasoning tokens that Sol could not.
- **Source:** GPT-6 Astra System Card, https://deploymentsafety.openai.com/gpt-6-astra, section 9.3 and the discussion before it. GPT-6 Astra can do a lot of multi-hop reasoning without chain of thought, https://www.lesswrong.com/posts/FsCkkoGsNmPzFKRhg/gpt-6-astra-can-do-a-lot-of-multi-hop-reasoning-without, by RohanS, 9 September 2026, opening read.
- **Kind:** measured. The institute had little testing time and says the figure may be inflated by problems seen in training. It covers contest maths only, not the mixed tasks of G4.
- **Current?** The latest figure found; none was found for models after September. Its consequences are in "AI control, monitoring and containment".
- **Find on page:** "Astra’s time horizon at 30.9 minutes"; "Astra is capable of much more hidden serial reasoning than Sol"

#### G6. Anthropic says recent Claude models gain a little from meaningless filler in place of reasoning, so some thinking never shows in the text
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-04-07 | checked: 2026-12-28 | shelf: 365d | about: thinking, reasoning, monitoring | see: G5
- **What it says:** When the reasoning was swapped for repeated empty text such as "1 2 3", Mythos Preview could still benefit to a limited extent. Anthropic's explanation is that each extra token gives the network another pass, in which it can do some useful work. It calls this much weaker than real reasoning, because the work runs side by side and one step can hardly build on another. It therefore judged the risk significantly lower than that of real hidden reasoning.
- **Source:** Alignment Risk Update: Claude Mythos Preview, https://assets.claude.com/3edfc1a7f947aa81841cf88305cb513f184c36ae.pdf, section 5.3.1. That section read.
- **Kind:** reported. Anthropic on its own models, worded as a belief, with no figures.
- **Current?** Written in April 2026. Later models from OpenAI do far more without writing it down (G5), and Redwood Research found that GPT-6 Astra reasons better with filler text (`OpenAI.md`, H6). No later figure for Claude was found.
- **Find on page:** "benefit to a limited extent"; "almost strictly parallel"

### H. What reasoning models have achieved

#### H1. At the maths olympiad, AI went from a gold-level score in 2025 to claims of full marks in 2026
- **Track:** status: current | by: AFP (in the Taipei Times); Google DeepMind; TechCrunch | from: outside | published: 2026-07-24 | checked: 2026-12-28 | shelf: 365d | about: math, benchmarks, google, openai, chinese-labs
- **What it says:** The International Mathematical Olympiad sets six problems worth 42 points for the best school students. In July 2025 a version of Google's Gemini Deep Think scored 35, enough for gold, working in ordinary language within the 4.5-hour limits, and the contest's own coordinators graded it. OpenAI reported five of six problems solved too, but graded by three former medalists it hired. In July 2026 Huawei and Xiaohongshu each said their models scored 100%; seven of 666 students did. An investor said models from OpenAI, Anthropic, Axiom Math and Moonshot also got 42 when he tried them himself.
- **Source:** AI models score 100 percent at top math competition, https://www.taipeitimes.com/News/world/archives/2026/07/24/2003861308. Google DeepMind's 2025 post, https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad. OpenAI and Google outdo the mathletes, https://techcrunch.com/2025/07/21/openai-and-google-outdo-the-mathletes-but-not-each-other/. Relevant parts read.
- **Kind:** reported. Only Google's 2025 score is confirmed by the olympiad in what was read. Xiaohongshu says the organizers graded its 2026 answers; the investor's test was informal.
- **Current?** No official list of 2026 AI results was found, nor a 2026 score from Google. A top contest score does not carry over to every kind of reasoning (F11).
- **Find on page:** "scored 42 points out of 42"; "earning 35 total points"; "three former IMO medalists"

#### H2. In 2026 unreleased OpenAI models settled two famous open maths problems
- **Track:** status: current | by: OpenAI; NPR | from: expert | published: 2026-05-20 | checked: 2026-12-28 | shelf: 365d | about: math, science, multi-agent, openai
- **What it says:** In May a general reasoning model disproved Paul Erdős's 1946 conjecture about how many pairs of points in a plane can be exactly one unit apart. Outside mathematicians checked the proof and wrote a companion paper; the Fields medalist Tim Gowers called it a milestone. In September a system using about 10,000 agents at once and 130 billion output tokens showed that the Navier-Stokes equations for fluid flow can break down, one of the seven Millennium Prize problems. This is the version in which an outside force acts on the fluid, which the official problem statement allows.
- **Source:** An OpenAI model has disproved a central conjecture in discrete geometry, https://openai.com/index/model-disproves-discrete-geometry-conjecture/. On the Navier-Stokes Millennium Prize Problem, https://openai.com/index/navier-stokes-solution, 8 September 2026. Outside view: NPR, https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little, 22 September 2026. Relevant sections read.
- **Kind:** reported. OpenAI on its own unreleased models. The second proof was also checked by the program Lean, and NPR reports that mathematicians generally accept it but have learned little from its 166 pages. People chose the problems and passed ideas between groups of agents.
- **Current?** No ruling by the prize's organizers was found. Independent tests on many unsolved problems show a lower everyday rate: 25% of 68 at best, at thousands of dollars each (D3, D6).
- **Find on page:** "The proof has been checked by a group of external mathematicians"; "on the order of 10,000 concurrent agents"; "the community seems to have the consensus that it is correct"

## Not covered

- How any closed lab trains its reasoning models today, or what an effort level, pro mode or Deep Think does inside. The companies do not say.
- Whether the old failure results (F1 to F5) still hold on late-2026 frontier models. No published re-test was found.
- Claude-specific evidence on effort against quality and cost, beyond the ARC puzzles (E1) and Sonnet 5 (E2), and anything on writing or open-ended research. Almost all evidence here comes from maths, code and puzzles with a checkable answer.
- Reasoning in loops or hidden states instead of words, which belongs in "New architectures and continual learning".
- Late-2026 thinking modes of DeepSeek, Kimi and Qwen.
- About a quarter of the findings rest on abstracts only; each Source line says which.
